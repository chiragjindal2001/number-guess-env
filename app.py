from openenv.core.env_server import create_fastapi_app
from environment import NumberGuessEnvironment

# This single line wires up all 4 endpoints automatically:
#   POST /reset  → calls env.reset()
#   POST /step   → calls env.step(action)
#   GET  /state  → calls env.state
#   WS   /ws     → WebSocket version of the above
app = create_fastapi_app(NumberGuessEnvironment)
