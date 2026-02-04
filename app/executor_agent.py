# from app.llm import call_llm
# from app.retriever import retrieve_context

# def executor_step(memory: dict, plan: str):
#     print("\n[EXECUTOR] Executing plan:", plan)

#     if plan == "call_llm":
#         context = retrieve_context()
#         answer = call_llm(memory["goal"], context)
#         memory["results"].append(answer)
#         print("\n[EXECUTOR] RESULT:\n", answer)

#week-4-assignment
from app.llm import call_llm
from app.retriever import retrieve_context

def executor_step(memory: dict, plan: str):
    print("\n[EXECUTOR] Executing step:", plan)

    # Step 1: Call LLM
    if plan == "call_llm":
        context = retrieve_context()
        answer = call_llm(memory["goal"], context)
        memory["results"].append(answer)
        print("\n[EXECUTOR] LLM OUTPUT:\n", answer)

    # Step 2: Review result
    elif plan == "review_result":
        print("\n[EXECUTOR] REVIEWING RESULT")
        if memory["results"]:
            print(memory["results"][-1])
            memory["reviewed"] = True
            print("[EXECUTOR] Review marked as complete")
