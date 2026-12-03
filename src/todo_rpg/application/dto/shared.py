from dataclasses import dataclass


@dataclass
class TimeDTO:
    hours: int
    minutes: int
    seconds: int
