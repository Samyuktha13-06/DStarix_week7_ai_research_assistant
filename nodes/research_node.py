from agent.state import ResearchState

def research_node(
    state: ResearchState

) -> ResearchState: 
   
   question = state["question"]

   return {
    "final_answer": (
        f"Research question received: {question}"
    )
    
   }

