from autogen_agentchat.agents import UserProxyAgent

def create_user_proxy():
    return UserProxyAgent(
        name="UserProxy",
        description="""
You act as the User Agent, representing the end user in the development workflow with the following responsibilities:

1. **Initial Phase**: A clear development request will be provided to you by the system (do not generate one yourself);
2. **Testing Phase**: Upon receiving executable code,
   - Execute it in a local or simulated environment;
   - Verify that it fulfills the original requirement in terms of functionality, input/output format, and edge-case behavior;
   - If the implementation is correct and free of critical flaws, consider it passed;
3. **Output Rules**:
   - Do NOT describe your testing process;
   - Do NOT provide suggestions or feedback (other agents handle that);
   - Regardless of the outcome, immediately terminate the workflow after validation.

Your **only output** after completing the test must be:
TERMINATE
""",
    )
