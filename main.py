from tools.search import search
from tool_executor import ToolExecutor

def main():
    tool_executor = ToolExecutor()
    tool_executor.registertool("search", "Search the web for information", search)

    print(tool_executor.getAvailableTools())

    tool_name = "search"
    tool_input = "英伟达最新的GPU型号是什么"

    tool_function = tool_executor.getTool(tool_name)
    if tool_function:
        observation = tool_function(tool_input)
        print(observation)
    else:
        print(f"Cannot find tool named {tool_name}")

if __name__ == "__main__":
    main()
