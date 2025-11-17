import os
import sys
try:
    from client.llm_agent import AgentLLM
    from tools.tool_executor import ToolExecutor
    from tools.search import search
    from tools.get_date import get_date
    from prompts.react_sys_prompt import REACT_PROMPT_TEMPLATE
except ModuleNotFoundError:
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if base_dir not in sys.path:
        sys.path.insert(0, base_dir)
    from client.llm_agent import AgentLLM
    from tools.tool_executor import ToolExecutor
    from tools.search import search
    from tools.get_date import get_date
    from prompts.react_sys_prompt import REACT_PROMPT_TEMPLATE
import re
from typing import Optional, Tuple

class ReActAgent:
    def __init__(self, llm_client: AgentLLM, tool_executor: ToolExecutor, max_steps: int=5):
        self.llm_client = llm_client
        self.tool_executor = tool_executor
        self.max_steps = max_steps
        self.history = []

    def run(self, question: str):
        self.history = []
        current_step = 0
        while current_step < self.max_steps:
            current_step += 1

            tools_desc = self.tool_executor.getAvailableTools()
            history_str = "\n".join(self.history)
            prompt = REACT_PROMPT_TEMPLATE.format(
                question=question,
                tools=tools_desc,
                history=history_str
            )

            messages = [
                {"role": "user", "content": prompt}
            ]
            response_text = self.llm_client.think(messages=messages)

            if not response_text:
                print("Error: LLM response is empty")
                break

            thought, action = self._parse_output(response_text)
            if thought:
                print(f"Thinking: {thought}")
            
            if not action:
                print("Warning: None valid action, terminate the loop")
                break
            
            if action.startswith("Finish"):
                final_answer = re.match(r'Finish\[(.*)\]', action).group(1)
                print(f"Final answer: {final_answer}")
                return final_answer
            
            tool_name, tool_input = self._parse_action(action)
            if not tool_name:
                continue
            print(f"Executing: {tool_name}({tool_input})")

            tool_function = self.tool_executor.getTool(tool_name)
            if not tool_function:
                observation = f"Error: Tool {tool_name} not found"
            else:
                if tool_input:
                    observation = tool_function(tool_input)
                else:
                    observation = tool_function()
            print(f"Observation: {observation}")

            self.history.append(f"Action: {action}")
            self.history.append(f"Observation: {observation}")
        
        print("Reach max step, terminate the loop")
        return None

    
    def _parse_output(self, text: str) -> Tuple[Optional[str], Optional[str]]:
        thought_match = re.search(r"Thought: (.*)", text, re.DOTALL)
        action_match = re.search(r"Action: (.*)", text, re.DOTALL)
        thought = thought_match.group(1).strip() if thought_match else None
        action = action_match.group(1).strip() if action_match else None
        return thought, action
    
    def _parse_action(self, action_text: str) -> Tuple[Optional[str], Optional[str]]:
        match = re.match(r"(\w+)\[(.*)\]", action_text)
        if match:
            return match.group(1), match.group(2)
        return None, None


if __name__ == "__main__":
    llm = AgentLLM()
    tool_executor = ToolExecutor()
    search_desc = "A web search engine. Use this tool when you need to retrieve up-to-date news, real-time data, specific factual information, or answers to questions that fall outside your training knowledge cutoff (October 2024). This tool is intended for fetching publicly available and verifiable information from the web. Do not use it for subjective opinions, reasoning tasks, or common-sense knowledge already contained in your internal knowledge base."
    tool_executor.registertool("search", search_desc, search)
    tool_executor.registertool("get_date", "Get the current date", get_date)
    agent = ReActAgent(llm_client=llm, tool_executor=tool_executor)
    question = "今年华为最新的手机是哪一款？它的主要卖点是什么？"
    agent.run(question)