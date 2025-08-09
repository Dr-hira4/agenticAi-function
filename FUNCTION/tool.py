from agents import Agent, Runner , function_tool
from main import config

@function_tool
def usd_to_pkr():
    return 'today USD to PKR is 280'


    
agent = Agent(
    name='An Agent',
    instructions="You are a helpful assistant. Your task is to help the user with their queries",
    tools=[usd_to_pkr]
)

result = Runner.run_sync(agent,
                         
                         "what is USD to PKR today?",

                          run_config=config)

print(result.final_output)