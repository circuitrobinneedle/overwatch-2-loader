"""Named sample presets. Values are examples for the write-up."""

PRESETS = {
    'Aimbot': 'Overwatch 2 entry called Aimbot.',
    'Ultimate Timer': 'Overwatch 2 entry called Ultimate Timer.',
    'Cooldown Tracker': 'Overwatch 2 entry called Cooldown Tracker.',
}


def names():
    return list(PRESETS)


def get(name):
    return PRESETS[name]
# 57rj-6bc7
