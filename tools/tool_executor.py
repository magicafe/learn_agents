from typing import Dict, Any

class ToolExecutor:
    def __init__(self):
        self.tools: Dict[str, Dict[str, Any]] = {}

    def registertool(self, name: str, description: str, func: callable):
        if name in self.tools:
            print(f"Tool {name} is already registered, will be overwritten")
        self.tools[name] = {
            "description": description,
            "func": func,
        }
        print(f"Tool {name} registered successfully")
    
    def getTool(self, name: str) -> callable:
        if name not in self.tools:
            print(f"Tool {name} is not registered")
            return None
        return self.tools[name]["func"]
    
    def getAvailableTools(self) -> str:
        return "\n".join([f"{name}: {tool['description']}" for name, tool in self.tools.items()])
