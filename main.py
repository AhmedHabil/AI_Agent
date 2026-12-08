
import os

from dotenv import load_dotenv
from pydantic import BaseModel
from langchain_anthropic import ChatAnthropic
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from langchain_classic.agents import create_tool_calling_agent, AgentExecutor
from tool import save_output, search_tool, wiki_tool

load_dotenv()

# These tools are available to the agent when it needs external information.
tools = [search_tool, wiki_tool]


def create_llm():
    """Create the selected provider's chat model using LLM_PROVIDER."""
    provider = os.getenv("LLM_PROVIDER", "claude").strip().lower()

    if provider == "claude":
        return ChatAnthropic(model="claude-sonnet-5-5")
    if provider == "chatgpt":
        return ChatOpenAI(model="gpt-5.4-mini")
    if provider == "gemini":
        return ChatGoogleGenerativeAI(model="gemini-4-hydrogen")

    raise ValueError(
        "Unsupported LLM_PROVIDER. Choose 'claude', 'chatgpt', or 'gemini'."
    )


class BusinessAssistantResponse(BaseModel):
    """Define the fields in a practical small-business answer."""

    topic: str
    summary: str
    recommended_actions: list[str]
    sources: list[str]
    tools_used: list[str]


# Configure the provider selected in the .env file.
llm = create_llm()

# Convert model output into a structured business answer and share its schema.
parser = PydanticOutputParser(pydantic_object=BusinessAssistantResponse)

# Tell the agent how to respond and provide slots for conversation and tool activity.
prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are a practical assistant helping small-business owners with everyday work, "
            "including marketing, customer communication, pricing, operations, and market research. "
            "Give clear, concise advice in plain language. Put the direct answer in summary and "
            "list a few realistic, prioritized next steps in recommended_actions. "
            "For questions about current markets, regulations, or other changing facts, search "
            "for up-to-date information. Wikipedia may provide background, but do not treat it "
            "as the sole authority for business decisions. Do not invent facts, sources, or tool "
            "usage; say when information could not be verified and list only sources and tools "
            "actually used. Return the answer in this format:\n{format_instructions}"
        ),
        ("placeholder", "{chat_history}"),
        ("human", "{input}"),
        ("placeholder", "{agent_scratchpad}"),
    ]
).partial(format_instructions=parser.get_format_instructions())

# Build an agent that can decide when to call the available search tools.
agent = create_tool_calling_agent(
    llm=llm,
    prompt=prompt,
    tools=tools,
)

# Wrap the agent with execution support for tool calls and verbose progress output.
agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True)
query = input(
    "What small-business task can I help with? "
    "(for example, improving a product description or researching competitors): "
)
# Run the agent with the user's question and an initially empty conversation history.
raw_response = agent_executor.invoke({
    "input": query,
    "chat_history": [],
})

# Save the generated text before parsing it, so the raw answer is preserved.
output_text = raw_response["output"]
saved_path = save_output(output_text)
print(f"Generated output saved to: {saved_path}")
# Validate and display the answer using the business response schema.
structured_response = parser.parse(output_text)
print(structured_response)
