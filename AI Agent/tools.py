from langchain_core.tools import tool
from langchain_community.tools import DuckDuckGoSearchRun, WikipediaQueryRun
from langchain_community.utilities import WikipediaAPIWrapper
import datetime
@tool

def get_current_date():
    """
    Returns today's date in YYYY-MM-DD format.
    Use this when the user asks about today's date,
    or when you need to know the current date before searching.
    """
    return datetime.date.today().isoformat()

search = DuckDuckGoSearchRun(
    description="Search the web for real-time information. "
                "Use for current events, news, live prices, "
                "or anything published after 2024. Input: a search query string. "
                "Do NOT use for definitions, history, or background knowledge."
)


wiki = WikipediaQueryRun(
    api_wrapper=WikipediaAPIWrapper(top_k_results=2),
    description="Look up encyclopaedic information on Wikipedia. "
                "Best for: historical facts, scientific concepts, "
                "notable people, definitions, background context. "
                "Input: a topic or person name."
)
    

@tool 
def wikipedia_search(query: str)-> str:
    """
    Use this tool to search Wikipedia for information on a topic.
    Input: a topic or person name.
    Output: a summary of the most relevant Wikipedia articles.
    Use this for historical facts, scientific concepts, notable people, definitions, and background context.
    Do NOT use this for current events or real-time information.
    """
    print("Wikipedia called with:", query)
    return wiki.run(query)
@tool
def web_search(query: str)-> str:
    """
    Use this tool to search the web for real-time information.
    Input: a search query string.
    Output: a summary of the most relevant search results.
    Use this for current events, news, live prices, or anything published after 2024.
    """
    print("Web search called with:", query)
    return search.run(query)
tools = [get_current_date, web_search,wikipedia_search]