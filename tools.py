from langchain_core.tools import tool

@tool
def calculator(a: int, b: int) -> int:
    """ Multiply two integers."""                                #langchain automatically extracts function name, description , parameter names and types and builds tool schema for us 
    return a * b


