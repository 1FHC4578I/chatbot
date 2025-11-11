import random
import re

responses = {
    "hello": ["Hi there!", "Hello!", "Hey! How can I help you?"],
    "hi": ["Hi there!", "Hello!", "Hey! How can I help you?"],  
    "how are you": ["I'm good, thank you!", "Doing great! What about you?"],
    "what's your name": ["I'm ChatPy, your friendly chatbot."],
    "bye": ["Goodbye!", "See you later!", "Have a nice day!"],

    # Knowledge-based responses
    "what is technology": [
        "Technology refers to tools, systems, and machines created to solve problems or improve human life."
    ],
    "what is life": [
        "Life is a journey of experiences, learning, growth, emotions, and purpose that we create through our actions."
    ],

    "default": [
        "I'm sorry, I don't understand that.",
        "Could you please rephrase?",
    ]
}

# ✅ Math calculation support
def calculate_expression(user_input):
    # replace words with math operators
    user_input = user_input.lower()
    user_input = user_input.replace("plus", "+").replace("minus", "-")
    user_input = user_input.replace("multiply by", "*").replace("times", "*")
    user_input = user_input.replace("into", "*").replace("x", "*")
    user_input = user_input.replace("divide by", "/")

    # find numbers and operator in expression
    pattern = r"(\d+)\s*([\+\-\*\/])\s*(\d+)"
    match = re.search(pattern, user_input)

    if match:
        num1 = int(match.group(1))
        op = match.group(2)
        num2 = int(match.group(3))

        try:
            result = eval(f"{num1}{op}{num2}")
            return f"The answer is {result}."
        except:
            return "I couldn't calculate that, please try again."
    
    return None


def get_response(user_input):
    user_input = user_input.lower()

    # Check for math expressions first
    math_result = calculate_expression(user_input)
    if math_result:
        return math_result

    # Check for predefined responses
    for key in responses:
        if key in user_input:
            return random.choice(responses[key])

    # Default response
    return random.choice(responses["default"])