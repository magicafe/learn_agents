import os
import sys
import ast
from dotenv import load_dotenv

load_dotenv()

try:
    from client.llm_agent import AgentLLM
    from prompts.plan_sys_prompt import PLANNER_PROMPT_TEMPLATE
    from prompts.plan_sys_prompt import EXECUTOR_PROMPT_TEMPLATE
except ModuleNotFoundError:
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if base_dir not in sys.path:
        sys.path.insert(0, base_dir)
    from client.llm_agent import AgentLLM
    from prompts.plan_sys_prompt import PLANNER_PROMPT_TEMPLATE
    from prompts.plan_sys_prompt import EXECUTOR_PROMPT_TEMPLATE

class Planner:
    def __init__(self, llm_client: AgentLLM):
        self.llm_client = llm_client
    
    def plan(self, question: str) -> list[str]:
        prompt = PLANNER_PROMPT_TEMPLATE.format(question=question)

        messages = [
            {"role": "user", "content": prompt},
        ]

        print("----- Generating plans -----")
        response_text = self.llm_client.think(messages=messages) or ""
        print(f"✅ Generated plans: {response_text}")

        try:
            plan_str = response_text.split("```python")[1].split("```")[0].strip()
            plan = ast.literal_eval(plan_str)
            return plan if isinstance(plan, list) else []
        except (IndexError, ValueError, SyntaxError) as e:
            print(f"❌ Error parsing plan: {e}")
            return []
        except Exception as e:
            print(f"❌ Error: {e}")
            return []


class Executor:
    def __init__(self, llm_client: AgentLLM):
        self.llm_client = llm_client
    
    def execute(self, question: str, plan: list[str]) -> str:
        history = ""

        for i, step in enumerate(plan):
            print(f"\n-> Executing {i+1}/{len(plan)}: {step}")

            prompt = EXECUTOR_PROMPT_TEMPLATE.format(
                question=question, 
                plan=plan,
                current_step=step, 
                history=history if history else ""
                )
            
            messages = [
                {"role": "user", "content": prompt},
            ]

            response_text = self.llm_client.think(messages=messages) or ""

            history += f"Step {i+1}: {step}\nResponse: {response_text}\n\n"
            print(f"✅ Completed {i+1}. Response: {response_text}")
        
        final_answer = response_text
        return final_answer


class PlanAndSolveAgent:
    def __init__(self, llm_client: AgentLLM):
        self.llm_client = llm_client
        self.planner = Planner(self.llm_client)
        self.executor = Executor(self.llm_client)
    
    def run(self, question: str):
        plan = self.planner.plan(question)
        if not plan:
            print("❌ Failed to generate a valid plan.")
            return
        
        answer = self.executor.execute(question, plan)
        print(f"\n✅ Final Answer: {answer}")


if __name__ == "__main__":
    question = "一个水果店周一卖出了15个苹果。周二卖出的苹果数量是周一的两倍。周三卖出的数量比周二少了5个。请问这三天总共卖出了多少个苹果？"
    llm_client = AgentLLM("glm-4.6", os.getenv("Z_API_KEY"), "https://open.bigmodel.cn/api/paas/v4/")
    agent = PlanAndSolveAgent(llm_client)
    agent.run(question)
