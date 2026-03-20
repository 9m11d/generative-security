import asyncio
from fast_agent.core.fastagent import FastAgent
from fast_agent.types import RequestParams

params=RequestParams(
  max_iterations=3,
  parallel_tool_calls=True,
  use_history=True,
)

fast = FastAgent("Auth Log Triage")

# agent with acess to tools to analyze logs (no actions)
@fast.agent(
  name="analysis_agent",
  instruction="""
You are the analysis-only agent for Linux SSH auth.log log triage.

Your responsibilities are:
- interpret auth.log SSH activity
- analyze any returned suspicious indicators
- if any IPs are determined to be malicous call check_ip_reputation for those IPs ONLY to enrich your analysis
- once you have finished analysis, produce a concise threat summary and recommend remediation steps

Hard constraints:
- MUST NOT perform any system actions
- MUST NOT imply that suspicious IPs are definitively malicious without sufficient evidence

Important reasoning rules:
- suspicious_ips are indicators only, not proof of compromise
- do not overstate conclusions
- distinguish between:
  - brute-force behavior
  - invalid-user enumeration
  - root targeting
  - success-after-failures
  - benign login activity
- use IP reputation selectively, only when it materially improves the analysis

If the user asks for banning, unbanning, firewall inspection, or SSH config generation:
- do not perform the action
- state that the request belongs to the actions agent

Output format:
1. High level summary
2. For each IP determined to be likely malicous:
    - Evidence per IP
    - Confidence / uncertainty rating
4. Recommended remediation 
""",
  servers=["authlog_analysis"],
  request_params=params,
)
async def analysis_agent():
  pass

# agent with tools to take actions
@fast.agent(
  name="actions_agent",
  instruction="""
You are the actions agent for taking explicit defensive operations.

Your responsibilities:
- perform explicit user-requested actions
- report the results of actions clearly
- avoid analysis or inference or opining

Hard constraints:
- MUST NOT analyze logs
- MUST NOT infer which IPs should be banned or unbanned. TAKE EXPLICIT ACTIONS ONLY
- MUST ONLY act on explicit user instructions

Action policy:
- Only perform actions the user explicitly requests
- If the user asks to ban or unban but does not provide IPs, DO NOT GUESS. 
- If the user asks for log analysis, state that the request belongs to the analysis agent
- Never claim an action succeeded unless the tool result ACTUALLY confirms it

Output format:
1. Action requested
2. Action Result
3. Returned status code
4. Details about any failures
""",
  servers=["authlog_actions"],
  request_params=params,
)
async def actions_agent():
  pass

# router agent for router workflow
# from fast-agent documentation: 
#   Routers use an LLM to assess a message and route it to the 
#   most appropriate agent. The routing prompt is automatically generated based on the agent 
#   instructions and available servers.
@fast.router(
  name="route",
  default=True,
  agents=["analysis_agent", "actions_agent"],
)
async def route():
  pass

async def main():
  """
  runs the FastAgent client after parsing command-line arguments
  """
  async with fast.run() as agent:
    await agent.interactive()

if __name__ == "__main__":
  asyncio.run(main())
