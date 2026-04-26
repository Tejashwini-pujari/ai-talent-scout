import random

def simulate_chat(candidate):
    # Simulated responses
    responses = [
        {"interest": 90},
        {"interest": 70},
        {"interest": 50}
    ]
    
    return random.choice(responses)["interest"]