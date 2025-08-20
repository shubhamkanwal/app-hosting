# Simple Calculator API
# Objective:
# Create a FastAPI application that acts as a simple calculator and exposes endpoints to handle addition, subtraction, multiplication, and division.
# Instructions:
# 1.	Create a FastAPI application:
# o	Expose a POST method at /calculator to handle four operations: addition, subtraction, multiplication, and division.
# o	Accept two numbers and an operation type (add, subtract, multiply, divide) as JSON input.
# o	Return the result of the operation.
# 2.	Test the API using:
# o	Postman to test the calculator API.
# o	curl to test each operation (addition, subtraction, multiplication, and division).
# o	Python requests to send requests and receive responses.
# 3.	Bonus: Handle division by zero gracefully and return a custom error message.

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Calculator(BaseModel):
    a: int
    b: int
    operation: str

@app.post("/v1/calculator")
def cal(calc: Calculator):
    if calc.operation == "add":
        return calc.a + calc.b
    elif calc.operation == "subtract":
        return calc.a - calc.b
    elif calc.operation == "multiply":
        return calc.a * calc.b
    elif calc.operation == "divide":
        if calc.b == 0:
            return "Division by zero is not allowed"
        else:
            return calc.a / calc.b
    else:
        return "Invalid operation"
    
