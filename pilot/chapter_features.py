from .capabilities import read_lesson, list_practice
from .delegation import TutorIn, TutorOut
from .lab_support import initialize
from .network_math import calculate_ipv4
from .schemas import ErrorOut
from .team_client import Supervisor, verify_team

MCP_TOOLS = [read_lesson, list_practice, calculate_ipv4]


def register(app, database, compare_handler, feature_tools):
    @app.post("/supervision/run", response_model=TutorOut, responses={503: {"model": ErrorOut}})
    async def supervise(request: TutorIn):
        """Delegate only admitted tasks; independently validate each returned operation and result."""
        output = await (feature_tools or Supervisor()).run(request)
        return verify_team(database(), request, output)
