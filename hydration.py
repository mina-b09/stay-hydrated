"""
Hydrated Code
-------------
ngl there are days I'm looking at my code and I'm just like
"I'm not feeling hydrated".

Staring at 800 lines of regexes, RefreshError handlers, and defaultdict
resolvers will dry out anyone's soul. A hydrated codebase is the exact
opposite of industrial plumbing. It's cool, clear, low-friction, zero crust,
and generous whitespace.

This file is not imported anywhere. It doesn't solve a single ticket.
It exists strictly as a glass of water.

Stay cool. Stay hydrated.
"""

from dataclasses import dataclass
from datetime import datetime, timedelta


@dataclass
class Glass:
    ounces: float
    last_sip: datetime | None = None


def sip(glass: Glass, oz: float = 4.0) -> Glass:
    now = datetime.now()
    remaining = max(0.0, glass.ounces - oz)
    return Glass(ounces=remaining, last_sip=now)


def needs_refill(glass: Glass, cooldown_minutes: int = 45) -> bool:
    if glass.ounces <= 2.0 or glass.last_sip is None:
        return True
    return datetime.now() - glass.last_sip >= timedelta(minutes=cooldown_minutes)
