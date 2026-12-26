from pydantic import BaseModel, Field
from pydantic_ai import Agent


class AgentQueryOutput(BaseModel):
    reply: str = Field(description="The reply to the user's query.")

async def get_reply(query: str, relevant_texts: list[str], model: str) -> str:
    query_agent = Agent(
        model=model,
        output_type=AgentQueryOutput,
        instructions=(
            'You are a support agent, answer the query with the relevant texts supplied'
        ),
        )

    result = await query_agent.run(
        (
            query,
            "Some relevant info:",
            *relevant_texts
        )
    )

    return result.output.reply