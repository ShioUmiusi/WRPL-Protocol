"""Offline SACLOS designation lookup for decoded 2.63.0.54 records."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Record:
    source: int
    uid: int
    selected: bool
    trigger: int


def lookup(records, trigger, *, stored_uid=None, source_mask=0x64,
           optic_first_only=False, index_nonzero=False):
    """Return the original index or None. Pass stored_uid=None for slot preparation.

    Caller checks carrier availability, channel and aimFromBody first.
    Supply the resolved source mask and preserve wire order.
    """
    records = tuple(records)
    if not optic_first_only:
        groups = (0x64,)
    elif stored_uid is None:
        groups = (0x60, 0x64) if index_nonzero else (0x64,)
    else:
        groups = (0x04, 0x60) if index_nonzero else (0x60, 0x04)
    for group in groups:
        first = selected = None
        for i, rec in enumerate(records):
            if rec.source not in (2, 5, 6):
                continue
            if not (source_mask & group & (1 << rec.source)):
                continue
            if trigger >= 0 and rec.trigger >= 0 and trigger != rec.trigger:
                continue
            if stored_uid is not None and rec.uid == stored_uid:
                return i
            if selected is None and rec.selected:
                selected = i
            if first is None:
                first = i
        if first is not None:
            return selected if selected is not None else first
    return None
