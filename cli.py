from agent.graph import (build_research_graph)

def main():

    graph = build_research_graph()

    question = input("enter your research question:")

    result = graph.invoke(
        {
            "question" : question

        }
    )

    print("\nResearch Assistant")
    print("-------------------")
    print( result["final_answer"])

if __name__=="__main__":
    main()    