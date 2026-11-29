from lc.agent import agent
from utils.make_output_md import write_output_md

question = "What's the status of order 1001, and who is the customer?"

result = agent.invoke({"messages": [{"role": "user", "content": question}]})





for message in result["messages"]:
    message.pretty_print()  


question = "Order 1000 reached the customer, please close it out."

result = agent.invoke({"messages": [{"role": "user", "content": question}]})


 
for message in result["messages"]:
    message.pretty_print() 




path = write_output_md(result['messages'])
print(f'\n Saved to {path}')
