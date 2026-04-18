import json
import os
import dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.tools.tavily_search import TavilySearchResults
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import MemorySaver
from schema import ResearchState

dotenv.load_dotenv()
# --- Configuration ---
GEMINI_KEY = os.getenv("GOOGLE_API_KEY")
TAVILY_KEY = os.getenv("TAVILY_API_KEY")

llm = ChatGoogleGenerativeAI(model="gemini-flash-latest", google_api_key=GEMINI_KEY)
search_tool = TavilySearchResults(max_results=2, tavily_api_key=TAVILY_KEY)

# --- Nodes ---
def orchestrator(state: ResearchState):
    prompt = f"Break down '{state['topic']}' into 3 search queries. Return ONLY a JSON list of strings."
    response = llm.invoke(prompt)
    
    # Handle list vs string response from Gemini
    if isinstance(response.content, list):
        raw_text = "".join([p.get("text", "") if isinstance(p, dict) else str(p) for p in response.content])
    else:
        raw_text = response.content    
    
    content = raw_text.replace("```json", "").replace("```", "").strip()
    
    try:
        plan = json.loads(content)
    except:
        plan = [state['topic']]
    return {"plan": plan}

def researcher(state: ResearchState):
    new_results = []
    for query in state["plan"]:
        search_data = search_tool.invoke(query)
        content = "\n".join([d["content"] for d in search_data])
        new_results.append(f"Query: {query}\nFindings: {content}")
    return {"research_results": new_results}

def synthesizer(state: ResearchState):
    context = "\n\n".join(state["research_results"])
    prompt = f"Using these findings, write a Wikipedia-style report for '{state['topic']}':\n{context}"
    response = llm.invoke(prompt)

    if isinstance(response.content, list):
        final_text = "".join([p.get("text", "") if isinstance(p, dict) else str(p) for p in response.content])
    else:
        final_text = response.content
        
    return {"final_report": final_text}

# --- Graph Construction ---
def create_app():
    workflow = StateGraph(ResearchState)
    workflow.add_node("planner", orchestrator)
    workflow.add_node("researcher", researcher)
    workflow.add_node("writer", synthesizer)

    workflow.add_edge(START, "planner")
    workflow.add_edge("planner", "researcher")
    workflow.add_edge("researcher", "writer")
    workflow.add_edge("writer", END)

    return workflow.compile(checkpointer=MemorySaver())