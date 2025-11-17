import os
import sys
import ast
try:
    from client.llm_agent import AgentLLM
    from memory.memory import Memory
    from prompts.reflection_sys_prompt import *
except ModuleNotFoundError:
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if base_dir not in sys.path:
        sys.path.insert(0, base_dir)
    from client.llm_agent import AgentLLM
    from memory.memory import Memory
    from prompts.reflection_sys_prompt import *


class ReflectionAgent:
    def __init__(self, llm_agent: AgentLLM, max_iterations = 3):
        self.llm_agent = llm_agent
        self.memory = Memory()
        self.max_iterations = max_iterations
    
    def run(self, task: str):
        initial_prompt = INITIAL_PROMPT_TEMPLATE.format(task=task)
        initial_code = self._get_llm_response(initial_prompt)
        self.memory.add_record("execution", initial_code)

        for i in range(self.max_iterations):
            print(f"\n--- Iteration {i+1}/{self.max_iterations} ---")

            last_code = self.memory.get_last_execution()
            reflect_prompt = REFLECT_PROMPT_TEMPLATE.format(
                task=task,
                code=last_code
            )
            feedback = self._get_llm_response(reflect_prompt)
            self.memory.add_record("reflection", feedback)

            if "No improvement needed" in feedback:
                print("No improvement needed, stopping iterations.")
                break
            
            refine_prompt = REFINE_PROMPT_TEMPLATE.format(
                task=task,
                last_code_attempt=last_code,
                feedback=feedback
            )
            refined_code = self._get_llm_response(refine_prompt)
            self.memory.add_record("execution", refined_code)
            
        final_code = self.memory.get_last_execution()
        print(f"\n--- Final Code ---\n```{final_code}\n```")
        
        return final_code
    
    def _get_llm_response(self, prompt: str) -> str:
        messages = [
            {"role": "user", "content": prompt}
        ]
        response = self.llm_agent.think(messages) or ""
        return response


if __name__ == "__main__":
    llm_agent = AgentLLM()
    reflection_agent = ReflectionAgent(llm_agent)
    task = "编写一个Python函数，找出1到n之间所有的素数 (prime numbers)。"
    reflection_agent.run(task)