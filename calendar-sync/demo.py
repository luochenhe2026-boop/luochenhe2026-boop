"""Replay fictional notices. Slots represent equal, one-hour blocks in UTC+8."""


def reconcile(events, key, slot):
    """Use a stable event ID across emails. None means cancellation."""
    if slot is None:
        return ("cancelled" if events.pop(key, None) else "unchanged"), []
    old = events.get(key)
    if old == slot:
        return "unchanged", []
    conflicts = [name for name, time in events.items() if time == slot and name != key]
    events[key] = slot
    return ("updated" if old else "created"), conflicts


def main():
    events = {"class": "Thu 15:00"}
    for slot, expected, conflicts in [
        ("Wed 14:00", "created", []),
        ("Wed 14:00", "unchanged", []),
        ("Thu 15:00", "updated", ["class"]),
        (None, "cancelled", []),
        (None, "unchanged", []),
    ]:
        result = reconcile(events, "workshop", slot)
        assert result == (expected, conflicts)
        assert events["class"] == "Thu 15:00"
        assert len(events) == 1 + int(slot is not None)
        assert events.get("workshop") == slot
        print(slot or "cancel", result, events)


if __name__ == "__main__":
    main()
