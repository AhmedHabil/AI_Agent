from pathlib import Path

from langchain_community.tools import DuckDuckGoSearchRun, WikipediaQueryRun
from langchain_community.utilities import WikipediaAPIWrapper




def save_output(text, output_path="generated_output.txt"):
    path = Path(__file__).parent / output_path
    path.write_text(text, encoding="utf-8")
    return path

# Create the search tools that the agent can call.
search_tool = DuckDuckGoSearchRun()
wiki_tool = WikipediaQueryRun(
    api_wrapper=WikipediaAPIWrapper(top_k_results=3, doc_content_chars_max=100)
)