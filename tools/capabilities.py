"""Evidence-labelled runtime capability records; not a runtime detector."""
from dataclasses import dataclass
from datetime import datetime, timedelta

STATUSES = frozenset({'confirmed', 'available-but-untested', 'unsupported', 'unknown'})

def aware(value):
    return isinstance(value, datetime) and value.tzinfo is not None and value.utcoffset() is not None

@dataclass(frozen=True)
class Capability:
    name: str
    state: str
    observed_at: datetime
    evidence: str

    def __post_init__(self):
        if not isinstance(self.name, str) or not self.name.strip():
            raise ValueError('name must be nonempty')
        if self.state not in STATUSES:
            raise ValueError('invalid capability state')
        if not aware(self.observed_at):
            raise ValueError('observation time must be timezone-aware')
        if not isinstance(self.evidence, str) or (self.state == 'confirmed' and not self.evidence.strip()):
            raise ValueError('confirmed capabilities require evidence')

class CapabilityRegistry:
    def __init__(self, capabilities):
        self._items = {}
        for item in capabilities:
            if not isinstance(item, Capability):
                raise ValueError('expected Capability')
            if item.name in self._items:
                raise ValueError('duplicate capability')
            self._items[item.name] = item

    def status(self, name, now, max_age):
        if not aware(now) or not isinstance(max_age, timedelta) or max_age < timedelta(0):
            raise ValueError('timezone-aware time and nonnegative age required')
        item = self._items.get(name)
        if item is None or item.observed_at > now or now - item.observed_at > max_age:
            return 'unknown'
        return item.state
