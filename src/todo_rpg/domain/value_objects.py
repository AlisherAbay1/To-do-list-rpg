from dataclasses import dataclass


@dataclass(slots=True)
class TaskReward:
    xp: int
    gold: int


@dataclass(slots=True)
class UnmetRequirement:
    skill_title: str
    required_lvl: int
    current_lvl: int
