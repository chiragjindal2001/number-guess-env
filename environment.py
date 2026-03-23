import random
import uuid

from openenv.core.env_server import Environment
from models import NumberGuessAction, NumberGuessObservation, NumberGuessState


class NumberGuessEnvironment(Environment):
    """
    A number guessing game environment.

    The environment picks a secret number between 1 and 100.
    The agent has 7 attempts to guess it.
    After each guess, the agent is told if it was too high, too low, or correct.
    Reward is 1.0 on a correct guess, 0.0 otherwise.
    """

    SUPPORTS_CONCURRENT_SESSIONS = True
    MAX_ATTEMPTS = 7

    def __init__(self):
        self._secret = 0
        self._remaining = self.MAX_ATTEMPTS
        self._state = NumberGuessState()

    def reset(self, seed=None, episode_id=None, **kwargs) -> NumberGuessObservation:
        """Start a new episode — pick a new secret number."""
        rng = random.Random(seed) if seed is not None else random
        self._secret = rng.randint(1, 100)
        self._remaining = self.MAX_ATTEMPTS

        self._state = NumberGuessState(
            episode_id=episode_id or str(uuid.uuid4()),
            step_count=0,
            secret_number=self._secret,
            max_attempts=self.MAX_ATTEMPTS,
        )

        return NumberGuessObservation(
            done=False,
            reward=None,
            hint="start",
            attempts_remaining=self._remaining,
            message=f"I'm thinking of a number between 1 and 100. You have {self.MAX_ATTEMPTS} attempts. Go!",
        )

    def step(self, action: NumberGuessAction, timeout_s=None, **kwargs) -> NumberGuessObservation:
        """Process one guess from the agent."""
        self._state.step_count += 1
        self._remaining -= 1
        guess = action.guess

        # --- Correct guess ---
        if guess == self._secret:
            return NumberGuessObservation(
                done=True,
                reward=1.0,
                hint="correct",
                attempts_remaining=self._remaining,
                message=f"Correct! The number was {self._secret}. Solved in {self._state.step_count} step(s)!",
            )

        # --- Out of attempts ---
        if self._remaining <= 0:
            hint = "too_high" if guess > self._secret else "too_low"
            return NumberGuessObservation(
                done=True,
                reward=0.0,
                hint=hint,
                attempts_remaining=0,
                message=f"Out of attempts! The number was {self._secret}. Better luck next time.",
            )

        # --- Wrong guess, still has attempts ---
        if guess > self._secret:
            hint = "too_high"
            direction = "lower"
        else:
            hint = "too_low"
            direction = "higher"

        # Give a closeness hint to make it more informative
        gap = abs(guess - self._secret)
        if gap <= 3:
            warmth = "Burning hot!"
        elif gap <= 10:
            warmth = "Very warm."
        elif gap <= 25:
            warmth = "Getting warmer."
        else:
            warmth = "Ice cold."

        return NumberGuessObservation(
            done=False,
            reward=0.0,
            hint=hint,
            attempts_remaining=self._remaining,
            message=f"{guess} is too {direction}. {warmth} {self._remaining} attempt(s) left.",
        )

    @property
    def state(self) -> NumberGuessState:
        return self._state
