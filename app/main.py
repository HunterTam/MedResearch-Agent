def decide_next_action(question,observation):
    if len(observation)==0:
        return "search_papers"
    if len(observation)==1:
        return "check_evidence"
    return "finish"

def execute_tool(action):
    if action=="search_papers":
        return "已完成论文检索"
    if action=="check_evidence":
        return "已完成证据检查"
    return "未知工具"

def main():
    question = "研究 Scribble 弱监督肝肿瘤分割"
    observation = []
    max_steps = 5
    step = 0
    while step < max_steps:
        action = decide_next_action(question,observation)
        print("当前步骤:", step, "预期执行动作:", action)
        if action=="finish":
            print("已正常完成，结束")
            break
        result = execute_tool(action)
        print("已执行动作：", result)
        observation.append(result)
        step += 1

if __name__ == "__main__":
    main()

