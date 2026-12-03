from todo_rpg.application.dto.shared import TimeDTO
from todo_rpg.application.exceptions import SessionNotFoundError
from todo_rpg.application.interfaces import SessionRepositoryProtocol


class GetSessionTimeInteractor:
    def __init__(self, session_repo: SessionRepositoryProtocol) -> None:
        self.session_repo = session_repo

    async def __call__(self, session_token: str) -> TimeDTO:
        session_time = await self.session_repo.get_session_time(session_token)
        if session_time is None:
            raise SessionNotFoundError()
        hours = session_time // 3600
        minutes = (session_time % 3600) // 60
        seconds = session_time % 60
        return TimeDTO(hours=hours, minutes=minutes, seconds=seconds)
