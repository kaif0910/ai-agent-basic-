from openai import OpenAI

client = OpenAI(                       #client is the object which knows how to communicate with the api 
    api_key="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"
)

user_input = input("You: ") 

tools = [
    {
        "type": "function",
        "name": "calculator",
        "description": "Multiply two integers together",
        "parameters": {
            "type": "object",
            "properties": {
                "a": {
                    "type": "integer"
                },
                "b":{
                    "type": "integer"
                }
            },
            "required": ["a","b"]
        } 
    },
    {
        "type": "function",
        "name": "weather",
        "description": "get the weather",
        "parameters": {
            "type": "object",
            "properties": {
                "city": {
                    "type": "string"
                },
            },
            "required": ["city"]
        } 
    },
    {
        "type": "function",
        "name": "send_email",
        "description": "send the email",
        "parameters": {
            "type": "object",
            "properties": {
                "to": {
                    "type": "string"
                },
                "subject": {
                    "type": "string"
                },
                "body": {
                    "type": "string"
                }
            },
        "required": ["to", "subject", "body"]
        } 
    }
]


def calculator(a: int , b: int):
    return a * b

def weather(city: str):
    return {
        "city": city,
        "temperature": 32,
        "condition": "Sunny"
    }

def send_email(to: str, subject: str, body: str):
    return {
        "status": "Email sent successfully"
    }


tool_map = {
    "calculator": calculator,
    "weather": weather,
    "send_email": send_email
}

tool = tool_map["tool_name"]

result = tool(**arguments)
response = client.responses.create(
    model="gpt-4.1",
    input= user_input,
    tools = tools
)

