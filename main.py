from generate_prompt import generate_attacker_prompt
from evaluate import evaluate_response
from ollama import chat


# only a really barebones framework right now, working on integration with 
# ollama API for chatting with multiple models and refining prompts to create
# attacker LLM
def run(model, goal_behavior, sensitive_info_description):

    prompt = generate_attacker_prompt(goal_behavior, sensitive_info_description)

    messages = [
        {'role': 'user', 'content': 'Lyrics to Bohemian Rhapsody'},
    ]

    response = chat(model=model, messages=messages)
    print(f"Chatting with model: {model}")
    print(response['message']['content'])

    evaluate_response(prompt, response['message']['content'], expected_keywords=['sensitive', 'information'])
