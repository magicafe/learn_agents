from tools import get_weather, get_attraction
from client.travel_client import OpenAICompatibleClient
from prompts.travel_sys_prompt import AGENT_SYSTEM_PROMPT
import re

BASE_URL = "http://localhost:11434/v1/"
# MODEL_ID = "gemma3:27b"
MODEL_ID = "qwen3-vl:235b-cloud"

available_tools = {
    "get_weather": get_weather.get_weather,
    "get_attraction": get_attraction.get_attraction
}

def main():
    llm = OpenAICompatibleClient(
        model=MODEL_ID, 
        api_key="ollama", 
        base_url=BASE_URL)
    
    user_prompt = "Hello, could you please check the weather in Beijing today and recommend a suitable tourist attraction based on the weather?"
    prompt_history = [f"User request: {user_prompt}"]

    print(f"User input: {user_prompt}\n" + "="*40)

    for i in range(5):
        print(f"--- Loop {i + 1} ---\n")

        full_prompt = "\n".join(prompt_history)

        llm_output = llm.generate(full_prompt, system_prompt=AGENT_SYSTEM_PROMPT)
        print(f"LLM output: {llm_output}\n" + "="*40)
        match = re.search(r'(Thought:.*?Action:.*?)(?=\n\s*(?:Thought:|Action:|Observation:)|\Z)', llm_output, re.DOTALL)
        if match:
            truncated = match.group(1).strip()
            if truncated != llm_output.strip():
                llm_output = truncated
        prompt_history.append(llm_output)

        action_match = re.search(r"Action: (.*)", llm_output, re.DOTALL)
        if not action_match:
            print("Parse failed: Action not found")
            break
        action_str = action_match.group(1).strip()

        if action_str.startswith("finish"):
            final_answer = re.search(r'finish\(answer="(.*)"\)', action_str).group(1)
            print(f"Final answer: {final_answer}")
            break

        tool_name = re.search(r"(\w+)\(", action_str).group(1)
        args_str = re.search(r"\((.*)\)", action_str).group(1)
        kwargs = dict(re.findall(r'(\w+)="([^"]*)', args_str))

        if tool_name in available_tools:
            observation = available_tools[tool_name](**kwargs)
        else:
            observation = f"Error: Tool {tool_name} not found"
        
        observation_str = f"Observation: {observation}"
        print(f"{observation_str}\n" + "="*40)
        prompt_history.append(observation_str)

if __name__ == "__main__":
    main()
