# === Stage 14: Статусы записей ===
# Project: PotteryLog
import enum


class PotteryStatus(str, enum.Enum):
    RAW = "raw"
    WET = "wet"
    DRY = "bone_dry"
    BISEARLED = "bis fired"
    GLAZED = "glazed"
    GLAZE_CURED = "glaze cured"
    FINAL_FIRING = "final firing"
    FIRNISHED = "furnished"
    SPOILED = "spoiled"

    @classmethod
    def transitions(cls, from_status):
        allowed = {
            cls.RAW: {cls.WET, cls.SPOILED},
            cls.WET: {cls.DRY, cls.SPOILED},
            cls.DRY: {cls.BISEARLED, cls.SPOILED},
            cls.BISEARLED: {cls.GLAZED, cls.GLAZE_CURED, cls.FIRNISHED, cls.SPOILED},
            cls.GLAZED: {cls.GLAZE_CURED, cls.FIRNISHED, cls.SPOILED},
            cls.GLAZE_CURED: {cls.FINAL_FIRING, cls.SPOILED},
            cls.FINAL_FIRING: {cls.FIRNISHED, cls.SPOILED},
            cls.FIRNISHED: set(),
            cls.SPOILED: set(),
        }
        return allowed[from_status]

    def can_transition_to(self, to_status):
        return to_status in self.transitions(self)


class FiringResult(enum.Enum):
    SUCCESS = "success"
    PARTIAL = "partial"
    FAILED = "failed"


class FiringOutcome(enum.Enum):
    GOOD = "good"
    REWORK = "rework"
    SPOILED = "spoiled"
