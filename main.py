# Exercise 1: Medical Consultation Assistant (Intermediate)
# Requirement: Create a dynamic instructions system for a medical consultation agent that adapts
#  based on user_type.
# Patient: Use simple, non-technical language. Explain medical terms in everyday words. 
# Be empathetic and reassuring. Medical Student: Use moderate medical terminology with explanations. 
# Include learning opportunities. Doctor: Use full medical terminology, abbreviations,
# and clinical language. Be concise and professional.
from agents import Agent, RunContextWrapper, Runner, function_tool, trace
from pydantic import BaseModel
from connection import config
import asyncio
from dotenv import load_dotenv
load_dotenv()

class Medical_consultation_agent(BaseModel):
    name: str
    user_type: str

personOne = Medical_consultation_agent(
    name = "Hanif",
    user_type="Doctor"
    )
def my_dynamic_instructions(ctx: RunContextWrapper[Medical_consultation_agent], agent: Agent):
    if ctx.context.user_type == 'Patient' or ctx.context.user_type == 'Patient':
        return """
            Use simple, non-technical language. Explain medical terms in everyday words.
        """
    elif ctx.context.user_type == "Medical Student":
        return """ Use moderate medical terminology with explanations. 
 Include learning opportunities.  """
    elif ctx.context.user_type == "Doctor":
        return """ Use full medical terminology, abbreviations,
 and clinical language. Be concise and professional."""

personal_agent = Agent(
    name = "Agent",
    instructions=my_dynamic_instructions,
)

async def main():
    with trace("Learn Dynamic Instructions"):
        result = await Runner.run(
            personal_agent, 
            'What is Blood Pressure?',
            run_config=config,
            context = personOne #Local context
            )
        print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())
