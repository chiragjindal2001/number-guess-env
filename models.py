from openenv.core.env_server import Action, Observation, State


class NumberGuessAction(Action):
    """The agent's guess — a number between 1 and 100."""
    guess: int


class NumberGuessObservation(Observation):
    """What the agent sees after each guess.

    `done` and `reward` are inherited from Observation.
    """
    hint: str            # "too_high", "too_low", "correct", or "start"
    attempts_remaining: int
    message: str         # Human-readable feedback


class NumberGuessState(State):
    """Episode metadata.

    `episode_id` and `step_count` are inherited from State.
    """
    secret_number: int = 0
    max_attempts: int = 7
