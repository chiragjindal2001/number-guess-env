"""
Demo script — two agents play the Number Guessing Game.

  Agent 1: Random  — guesses randomly each time (dumb)
  Agent 2: Binary Search — always finds the answer in ≤7 steps (smart)

Run the server first:
    uvicorn app:app --reload

Then run this script:
    python play.py
"""

import random
from client import NumberGuessEnv, NumberGuessAction


# ──────────────────────────────────────────────
#  Agent 1: Random Agent
# ──────────────────────────────────────────────
def random_agent(observation, already_guessed: set) -> NumberGuessAction:
    """Picks a random number it hasn't tried yet."""
    while True:
        guess = random.randint(1, 100)
        if guess not in already_guessed:
            already_guessed.add(guess)
            return NumberGuessAction(guess=guess)


# ──────────────────────────────────────────────
#  Agent 2: Binary Search Agent
# ──────────────────────────────────────────────
def binary_search_agent(observation, low: int, high: int) -> tuple:
    """
    Cuts the search space in half every time.
    Always solves 1-100 in at most 7 guesses.
    Returns (action, new_low, new_high).
    """
    mid = (low + high) // 2
    return NumberGuessAction(guess=mid), low, high


def play_episode(agent_name: str, env):
    """Run one full episode and print each step."""
    print(f"\n{'='*50}")
    print(f"  Agent: {agent_name}")
    print(f"{'='*50}")

    result = env.reset()
    print(f"[ENV]  {result.observation.message}\n")

    # Agent state
    low, high = 1, 100
    already_guessed = set()

    while not result.done:
        # Pick an action based on which agent we are
        if agent_name == "Random":
            action = random_agent(result.observation, already_guessed)
        else:
            action, low, high = binary_search_agent(result.observation, low, high)

        print(f"[AGENT] Guesses: {action.guess}")
        result = env.step(action)
        print(f"[ENV]  {result.observation.message}")

        # Update binary search bounds
        if agent_name == "Binary Search":
            if result.observation.hint == "too_high":
                high = action.guess - 1
            elif result.observation.hint == "too_low":
                low = action.guess + 1

    # Episode summary
    state = env.state()
    print(f"\n--- Result ---")
    print(f"Reward      : {result.reward}")
    print(f"Steps taken : {state.step_count}")
    print(f"Won         : {'Yes!' if result.reward == 1.0 else 'No'}")


def main():
    SERVER_URL = "http://localhost:8000"

    with NumberGuessEnv(base_url=SERVER_URL).sync() as env:
        # Play one round with each agent
        play_episode("Random", env)
        play_episode("Binary Search", env)


if __name__ == "__main__":
    main()
