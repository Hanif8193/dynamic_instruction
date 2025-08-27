# Exercise 2: Airline Seat Preference Agent (Intermediate-Advanced)
# Requirement: Build a dynamic instructions system for an airline booking agent
#  that customizes responses based on seat_preference and travel_experience.
# Window + First-time: Explain window benefits, mention scenic views, reassure
# about flight experience Middle + Frequent: Acknowledge the compromise, suggest strategies,
# offer alternatives Any + Premium: Highlight luxury options, upgrades, priority boarding
# Context Fields: seat_preference (window/aisle/middle/any), 
# travel_experience (first_time/occasional/frequent/premium)
from agents import Agent, RunContextWrapper, Runner, function_tool, trace
from pydantic import BaseModel
from connection import config
import asyncio
from dotenv import load_dotenv
load_dotenv()

class Airline_Seat_Preference_Agent(BaseModel):
    name: str
    user_choice: str

personOne = Airline_Seat_Preference_Agent(
    name = "Hanif",
    user_choice="Any + Premium"
    )

async def my_dynamic_instructions(ctx: RunContextWrapper[Airline_Seat_Preference_Agent], agent: Agent):
    if ctx.context.user_choice == ' Window + First-time' or ctx.context.user_choice == 'Middle + Frequent'or ctx.context.user_choice == 'Any + Premium':
        return """
            Explain window benefits, mention scenic views, reassure about flight experience
        """
    elif ctx.context.user_choice == "Middle + Frequent":
        return """ Acknowledge the compromise, suggest strategies ,offer alternatives  """
    elif ctx.context.user_choice == "Any + Premium":
        return """ Highlight luxury options, upgrades, priority boarding."""
    
personal_agent = Agent(
    name = "Agent",
    instructions=my_dynamic_instructions,
)

async def main():
    with trace("Learn Dynamic Instructions"):
        result = await Runner.run(
            personal_agent, 
            'What is airplane travel?',
            run_config=config,
            context = personOne #Local context
        )
        print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())