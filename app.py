import os 
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import(
    HumanMessage,
    SystemMessage
)
from langchain_core.tools import tool
from langchain_core.messages import ToolMessage


load_dotenv()

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    api_key=os.getenv("GROQ_API_KEY")
)

@tool
def calculator(a: int, b: int) -> int:
    """ Multiply two integers."""                                #langchain automatically extracts function name, description , parameter names and types and builds tool schema for us 
    return a * b

tool_map = {
    "calculator": calculator
}


llm_with_tools = llm.bind_tools([calculator])

# response = llm_with_tools.invoke(messages)

# tool_call = response.tool_calls[0]

# tool_name = tool_call["name"]
# arguments = tool_call["args"]

# tool = tool_map[tool_name]
# result = tool.invoke(arguments)
# tool_message = ToolMessage(
#     content = str(result),
#     tool_call_id= tool_call["id"]
# )

# messages = [
#     HumanMessage(content="Multiply 25 and 18"),
#     response,
#     tool_message
# ]

# final_response = llm_with_tools.invoke(messages)
# print(final_response)
# messages = [
#     SystemMessage(
#         content="""You are an enthusiastic teacher.

# Always explain with examples.

# Minimum 200 words."""
#     ),
#     HumanMessage(
#         content="Explain fastAPI"
#     )
# ]

# response = llm.invoke(messages)


messages = [
    SystemMessage(
        content="you are a helpful AI backend mentor"
    )
]

while True:
    user_input = input("you:")

    if user_input.lower() == "exit":
        break

    messages.append(
        HumanMessage(
            content= user_input
        )
    )

    response = llm_with_tools.invoke(messages)
    if not response.tool_calls:
        print(response.content)
        messages.append(response)
        continue
    tool_call = response.tool_calls[0]
    tool_name = tool_call["name"]
    arguments = tool_call["args"]
    tool = tool_map[tool_name]
    result = tool.invoke(arguments)
    tool_message = ToolMessage(
        content= str(result),
        tool_call_id = tool_call["id"]
    )
    messages.append(response)
    messages.append(tool_message)
    final_response = llm_with_tools.invoke(messages)
    print(final_response.content)
    messages.append(final_response)



