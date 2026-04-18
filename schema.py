from typing import Annotated, List, TypedDict
import operator

class ResearchState(TypedDict):
    topic: str
    plan: List[str]
    # We use operator.add so workers can append results to this list
    research_results: Annotated[List[str], operator.add]
    final_report: str