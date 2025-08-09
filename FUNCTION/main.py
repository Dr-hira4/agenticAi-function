from agents import Agent, Runner
from main import config


agent = Agent(
    name='General Agent',
    instructions="You are a helpful assistant. Your task is to help the user with their queries"
)

result = Runner.run_sync(agent,
                         'show me the top 10 students of class 9?',
                         'what is USD to PKR today?',
                          run_config=config)

print(result.final_output)
