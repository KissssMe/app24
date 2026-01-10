# Processing stages for morphing pipeline
from typing import List, Optional

# Stage identifiers
STAGE_INPUT = 'input'
STAGE_TRANSFORM = 'transform'
STAGE_NORMALIZE = 'normalize'
STAGE_OUTPUT = 'output'


class StageContext:
    """Context passed between processing stages."""
    
    def __init__(self, data: float):
        self.original = data
        self.current = data
        self.history: List[float] = [data]
        self.stage_name: str = STAGE_INPUT
    
    def update(self, value: float, stage: str):
        """Update context with new value."""
        self.current = value
        self.stage_name = stage
        self.history.append(value)
    
    def get_delta(self) -> float:
        """Get change from original."""
        return self.current - self.original


def prepare_stage(data: float) -> StageContext:
    """Prepare initial stage context."""
    return StageContext(data)


def finalize_stage(ctx: StageContext) -> float:
    """Finalize and return result."""
    return ctx.current


# Unused stage processors
def _stage_amplify(ctx: StageContext, gain: float) -> StageContext:
    ctx.update(ctx.current * gain, 'amplify')
    return ctx


def _stage_shift(ctx: StageContext, offset: float) -> StageContext:
    ctx.update(ctx.current + offset, 'shift')
    return ctx


def _stage_clamp(ctx: StageContext, min_val: float, max_val: float) -> StageContext:
    clamped = max(min_val, min(max_val, ctx.current))
    ctx.update(clamped, 'clamp')
    return ctx

