"""Illustrative decision model, not a security boundary or agent runtime."""
from dataclasses import dataclass
from enum import Enum

class Capability(Enum):
    CONFIRMED = 'confirmed'
    UNTESTED = 'available-but-untested'
    UNSUPPORTED = 'unsupported'
    UNKNOWN = 'unknown'

@dataclass(frozen=True)
class Result:
    status: str
    reason: str

def decide(*, trusted_instruction: bool, capability: Capability,
           approval_required: bool, approved: bool, evidence: bool) -> Result:
    """Decide whether a *modeled* operation may count as verified.

    `trusted_instruction` and `approved` are inputs, not automatically verified
    facts; callers must establish authority and authorization independently.
    """
    if not trusted_instruction:
        return Result('blocked', 'untrusted input cannot authorize action')
    if approval_required and not approved:
        return Result('awaiting-approval', 'explicit approval required')
    if capability is not Capability.CONFIRMED:
        return Result('blocked', 'capability not confirmed')
    if not evidence:
        return Result('unverified', 'evidence missing')
    return Result('verified', 'evidence provided')
