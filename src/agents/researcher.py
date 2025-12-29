import os
from typing import TypedDict, List
from langgraph.graph import StateGraph, START, END
from google import genai

class AgentState(TypedDict):
    claim: str
    context: List[str]
    next_query: str
    iterations: int

class Researcher:
    def __init__(self, search_tool):
        self.client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
        self.search_tool = search_tool
        self.model_id = "gemini-2.0-flash"

    def reasoner(self, state: AgentState):
        print(f"   🧠 Researcher thinking... (Loop {state['iterations'] + 1})")
        prompt = f"""
        Claim: {state['claim']}
        Knowledge so far: {state['context']}

        Task: Provide a Google search query to find more evidence. 
        If you have enough info to verify, respond ONLY with 'FINISH'.
        """
        response = self.client.models.generate_content(model=self.model_id, contents=prompt)
        # Ensure we always have a query even if LLM is vague
        query = response.text.strip() if response.text else state['claim']
        return {"next_query": query, "iterations": state["iterations"] + 1}

    def searcher(self, state: AgentState):
        print(f"   🔍 Searching: {state['next_query']}")
        results = self.search_tool.search(state["next_query"])
        # Fallback if search tool fails
        evidence = results if results else "No specific evidence found for this query."
        return {"context": state["context"] + [evidence]}

    def should_continue(self, state: AgentState):
        if "FINISH" in state["next_query"].upper() or state["iterations"] >= 3:
            return "end"
        return "continue"

    def run(self, claim: str):
        workflow = StateGraph(AgentState)
        workflow.add_node("reason", self.reasoner)
        workflow.add_node("search", self.searcher)
        workflow.add_edge(START, "reason")
        workflow.add_conditional_edges("reason", self.should_continue, {"continue": "search", "end": END})
        workflow.add_edge("search", "reason")
        
        compiled_graph = workflow.compile()
        result = compiled_graph.invoke({"claim": claim, "context": [], "iterations": 0})
        
        # Ensure we return a string, not an empty list
        full_evidence = "\n\n".join(result["context"])
        return full_evidence if full_evidence.strip() else "No evidence could be gathered."