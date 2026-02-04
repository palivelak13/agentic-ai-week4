# def planner_step(memory: dict) -> str:
#     print("\n[PLANNER] Reviewing memory:", memory)

#     if not memory["plan"]:
#         step = "call_llm"
#         memory["plan"].append(step)
#         print("[PLANNER] Plan created:", step)
#         return step

#     memory["completed"] = True
#     print("[PLANNER] Plan complete → STOP")
#     return "stop"

#week-4-assignment
def planner_step(memory: dict) -> str:
    print("\n[PLANNER] Reviewing memory:", memory)

    # Step 1: decide to call LLM
    if not memory["plan"]:
        step = "call_llm"
        memory["plan"].append(step)
        print("[PLANNER] Added step:", step)
        return step

    # Step 2: decide to review result
    if memory["plan"] == ["call_llm"]:
        step = "review_result"
        memory["plan"].append(step)
        print("[PLANNER] Added step:", step)
        return step

    # Stop condition
    memory["completed"] = True
    print("[PLANNER] All steps completed → STOP")
    return "stop"
