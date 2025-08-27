# Exercise 3: Travel Planning Assistant (Intermediate-Advanced)
# Requirement: Build a dynamic instructions system for a travel planning agent 
# that customizes recommendations based on trip_type and traveler_profile.
# Adventure + Solo: Suggest exciting activities, focus on safety tips,
# recommend social hostels and group tours for meeting people.
#  Cultural + Family: Focus on educational attractions, kid-friendly museums,
# interactive experiences, family accommodations.
# Business + Executive: Emphasize efficiency, airport proximity, business centers,
# reliable wifi, premium lounges. medical_student/doctor
from agents import Agent, RunContextWrapper, Runner, function_tool, trace
from pydantic import BaseModel
from connection import config
import asyncio
from dotenv import load_dotenv
load_dotenv()

class Travel_Planning_Assistant(BaseModel):
    name: str
    user_choice: str

personOne = Travel_Planning_Assistant(
    name = "Ali",
    user_choice="Cultural + Family"
    
    )
async def my_dynamic_instructions(ctx: RunContextWrapper[Travel_Planning_Assistant], agent: Agent):
    if ctx.context.user_choice == 'Adventure + Solo' or ctx.context.user_choice == 'Cultural + Family' or ctx.context.user_choice == 'Business + Executive':
        return """
            Suggest exciting activities, focus on safety tips,
 recommend social hostels and group tours for meeting people.
        """
    elif ctx.context.user_choice == "Cultural + Family":
        return """ Focus on educational attractions, kid-friendly museums,
  interactive experiences, family accommodations. """

    elif ctx.context.user_choice == "Business + Executive":
        return """  Emphasize efficiency, airport proximity, business centers,
  reliable wifi, premium lounges. medical_student/doctor """

personal_agent = Agent(
    name = "Agent",
    instructions=my_dynamic_instructions,
)

async def main():
    with trace("Learn Dynamic Instructions"):
        result = await Runner.run(
            personal_agent, 
            'What is Travel Planning?',
            run_config=config,
            context = personOne #Local context
            )
        print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())