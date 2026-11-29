from langchain.agents import create_agent

from llm.config import model
from lc.tools import get_order, mark_delivered

agent = create_agent(
    model=model,
    tools=[get_order, mark_delivered],
    system_prompt=(
        "You are an order-support assistant for an e-commerce marketplace. "
        "Never guess order details. Always use the tools to look them up."
    ),
)