from openenv.core.env_client import EnvClient
from openenv.core.client_types import StepResult
from models import NumberGuessAction, NumberGuessObservation, NumberGuessState


class NumberGuessEnv(EnvClient[NumberGuessAction, NumberGuessObservation, NumberGuessState]):
    """
    Client that talks to the NumberGuessEnvironment server.

    Usage:
        with NumberGuessEnv(base_url="http://localhost:8000").sync() as env:
            result = env.reset()
            result = env.step(NumberGuessAction(guess=50))
            print(result.observation.message)
    """

    def _step_payload(self, action: NumberGuessAction) -> dict:
        """Convert action → JSON to send to the server."""
        return {"guess": action.guess}

    def _parse_result(self, payload: dict) -> StepResult:
        """Convert JSON response from server → StepResult."""
        obs_data = payload.get("observation", payload)
        return StepResult(
            observation=NumberGuessObservation(
                done=payload.get("done", False),
                reward=payload.get("reward"),
                hint=obs_data.get("hint", ""),
                attempts_remaining=obs_data.get("attempts_remaining", 0),
                message=obs_data.get("message", ""),
            ),
            reward=payload.get("reward"),
            done=payload.get("done", False),
        )

    def _parse_state(self, payload: dict) -> NumberGuessState:
        """Convert JSON state response → NumberGuessState."""
        return NumberGuessState(
            episode_id=payload.get("episode_id"),
            step_count=payload.get("step_count", 0),
            secret_number=payload.get("secret_number", 0),
            max_attempts=payload.get("max_attempts", 7),
        )
