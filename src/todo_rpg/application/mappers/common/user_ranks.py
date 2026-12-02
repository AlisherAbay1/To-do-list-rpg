from collections.abc import Sequence

from todo_rpg.application.dto import UserRankDTO
from todo_rpg.domain import UserRank


class UserRankMapper:
    @staticmethod
    def to_dto(domain: UserRank) -> UserRankDTO:
        dto = UserRankDTO(id=domain.id, user_id=domain.user_id, title=domain.title)
        return dto

    @staticmethod
    def to_list_dto(domains: Sequence[UserRank]) -> list[UserRankDTO]:
        return [UserRankMapper.to_dto(domain) for domain in domains]
