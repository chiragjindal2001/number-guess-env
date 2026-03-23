# Number Guessing Game — OpenEnv Environment

A custom reinforcement learning environment built with the [OpenEnv](https://github.com/meta-pytorch/OpenEnv) framework for the **Meta PyTorch OpenEnv Hackathon x Scaler School of Technology**.

---

## What is this?

A number guessing game where an AI agent tries to guess a secret number between 1 and 100.

- The environment picks a random secret number each episode
- The agent has **7 attempts** to guess it
- After each guess, the agent receives a hint: `too_high`, `too_low`, or `correct`
- A warmth indicator tells the agent how close it is (`Ice cold` → `Burning hot!`)
- **Reward:** `1.0` for a correct guess, `0.0` otherwise

---

## Project Structure

```
number-guess-env/
├── models.py        # Action, Observation, State definitions
├── environment.py   # Game logic (reset, step, state)
├── app.py           # FastAPI server (1 line)
├── client.py        # Client to talk to the server
├── play.py          # Demo: Random agent vs Binary Search agent
└── requirements.txt # Dependencies
```

---

## Quickstart

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Start the environment server

```bash
uvicorn app:app --reload
```

The environment is now live at `http://localhost:8000`

### 3. Run the demo

Open a second terminal:

```bash
python play.py
```

---

## Demo Output

```
==================================================
  Agent: Random
==================================================
[ENV]  I'm thinking of a number between 1 and 100. You have 7 attempts. Go!

[AGENT] Guesses: 42
[ENV]  42 is too low. Ice cold. 6 attempt(s) left.
[AGENT] Guesses: 87
[ENV]  87 is too high. Getting warmer. 5 attempt(s) left.
...

--- Result ---
Reward      : 0.0
Steps taken : 7
Won         : No

==================================================
  Agent: Binary Search
==================================================
[ENV]  I'm thinking of a number between 1 and 100. You have 7 attempts. Go!

[AGENT] Guesses: 50
[ENV]  50 is too low. Ice cold. 6 attempt(s) left.
[AGENT] Guesses: 75
[ENV]  75 is too high. Getting warmer. 5 attempt(s) left.
[AGENT] Guesses: 62
[ENV]  62 is too low. Burning hot! 4 attempt(s) left.
[AGENT] Guesses: 63
[ENV]  Correct! The number was 63. Solved in 4 step(s)!

--- Result ---
Reward      : 1.0
Steps taken : 4
Won         : Yes!
```

---

## Environment Interface

### Action
```python
class NumberGuessAction(Action):
    guess: int   # A number between 1 and 100
```

### Observation
```python
class NumberGuessObservation(Observation):
    done: bool
    reward: Optional[float]
    hint: str              # "too_high" | "too_low" | "correct" | "start"
    attempts_remaining: int
    message: str           # Human-readable feedback
```

### State
```python
class NumberGuessState(State):
    episode_id: str
    step_count: int
    secret_number: int
    max_attempts: int      # 7
```

---

## API Endpoints

Once the server is running:

| Endpoint | Method | Description |
|---|---|---|
| `/reset` | POST | Start a new episode |
| `/step` | POST | Send a guess, get feedback |
| `/state` | GET | Get current episode metadata |
| `/ws` | WebSocket | Real-time version of the above |

---

## Using the Client

```python
from client import NumberGuessEnv, NumberGuessAction

with NumberGuessEnv(base_url="http://localhost:8000").sync() as env:
    result = env.reset()
    print(result.observation.message)

    while not result.done:
        result = env.step(NumberGuessAction(guess=50))
        print(result.observation.hint)
        print(result.observation.message)
```

---

## Built With

- [OpenEnv](https://github.com/meta-pytorch/OpenEnv) — RL environment framework
- [FastAPI](https://fastapi.tiangolo.com/) — Web server
- [Pydantic](https://docs.pydantic.dev/) — Type-safe data models
- [Uvicorn](https://www.uvicorn.org/) — ASGI server

---

## Hackathon

Built for the **Meta PyTorch OpenEnv Hackathon x SST — India AI Hackathon '26**
- Organized by Scaler School of Technology in partnership with Meta, HuggingFace, and PyTorch
- Round 1: March 28 – April 5, 2026
- Finale: April 25–26, 2026 (Bangalore)
