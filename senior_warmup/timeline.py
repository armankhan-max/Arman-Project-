"""Timeline, music grid, move schedule and gameplay events for the
senior cardio warm-up video.  Everything is derived from the beat grid so
visuals, the guide character and the music stay locked together."""
import math

BPM = 110.0
BEAT = 60.0 / BPM
BAR = 4 * BEAT
FPS = 30
W, H = 1920, 1080
SPEED = 8.0          # metres per second the world flows toward the player

# --------------------------------------------------------------------------
# Moves: display name, length in bars
MOVES = {
    'IDLE':       ('GET READY', 1),
    'MARCH':      ('MARCH IN PLACE', 1),
    'SLOW_MARCH': ('SLOW MARCH', 1),
    'ARM_RAISE':  ('ARM RAISES', 1),
    'HEEL_DIG':   ('HEEL DIGS', 1),
    'PUNCH_SLOW': ('GENTLE PUNCHES', 1),
    'PUNCH_FAST': ('FRONT PUNCHES', 1),
    'PUNCH_UP':   ('OVERHEAD PUNCHES', 1),
    'STEP_TOUCH': ('SIDE STEP & CLAP', 1),
    'STEP_PUNCH': ('STEP & PUNCH', 1),
    'KNEE_LIFT':  ('KNEE LIFTS', 1),
    'SQUAT':      ('MINI SQUATS', 1),
    'LEAN_L':     ('LEAN LEFT', 1),
    'LEAN_R':     ('LEAN RIGHT', 1),
    'BREATHE':    ('DEEP BREATHING', 2),
    'STRETCH_L':  ('SIDE STRETCH', 2),
    'STRETCH_R':  ('SIDE STRETCH', 2),
    'WAVE':       ('', 1),
    'CHEER':      ('', 1),
}

# hit beat offsets (inside one repetition of the move) -> event kind, param
EVENT_SPECS = {
    'MARCH':      [(0, 'tile', 1), (1, 'tile', 2), (2, 'tile', 1), (3, 'tile', 2)],
    'SLOW_MARCH': [(0, 'tile', 1), (2, 'tile', 2)],
    'ARM_RAISE':  [(2, 'ring', 0)],
    'HEEL_DIG':   [(0, 'heel', 1), (2, 'heel', 2)],
    'PUNCH_SLOW': [(0, 'card', 'L'), (2, 'card', 'R')],
    'PUNCH_FAST': [(0, 'card', 'L'), (1, 'card', 'R'), (2, 'card', 'L'), (3, 'card', 'R')],
    'PUNCH_UP':   [(0, 'cardhi', 'L'), (1, 'cardhi', 'R'), (2, 'cardhi', 'L'), (3, 'cardhi', 'R')],
    'STEP_TOUCH': [(0, 'tile', 3), (2, 'tile', 0)],
    'STEP_PUNCH': [(0, 'tile', 3), (0, 'card', 'R'), (2, 'tile', 0), (2, 'card', 'L')],
    'KNEE_LIFT':  [(0, 'knee', 'L'), (2, 'knee', 'R')],
    'SQUAT':      [(1, 'bar', 0)],
    'LEAN_L':     [(1, 'wall', 'R')],
    'LEAN_R':     [(1, 'wall', 'L')],
    'BREATHE':    [(4, 'ring', 0)],
    'STRETCH_L':  [(4, 'wallsoft', 'R')],
    'STRETCH_R':  [(4, 'wallsoft', 'L')],
}

MIX = ['PUNCH_FAST', 'MARCH', 'PUNCH_UP', 'LEAN_L', 'PUNCH_FAST', 'MARCH', 'PUNCH_UP', 'LEAN_R']

LEVELS = [
    dict(name='LEVEL 1', sub='GENTLE START', theme='amber',
         moves=[(['IDLE'], 2), (['MARCH'], 10), (['ARM_RAISE'], 8), (['HEEL_DIG'], 8),
                (['PUNCH_SLOW'], 10), (['MARCH'], 8), (['IDLE'], 2)]),
    dict(name='LEVEL 2', sub='HEART PUMP', theme='teal',
         moves=[(['IDLE'], 2), (['STEP_TOUCH'], 10), (['PUNCH_FAST'], 10), (['LEAN_L', 'LEAN_R'], 5),
                (['STEP_PUNCH'], 10), (['KNEE_LIFT'], 8), (['MARCH'], 4), (['IDLE'], 2)]),
    dict(name='LEVEL 3', sub='POWER CARDIO', theme='sunset',
         moves=[(['IDLE'], 2), (['SQUAT'], 8), (['PUNCH_UP'], 8), (MIX, 2), (['KNEE_LIFT'], 8),
                (['STEP_PUNCH'], 8), (['SQUAT', 'ARM_RAISE'], 4), (['MARCH'], 4), (['IDLE'], 2)]),
    dict(name='COOL DOWN', sub='SLOW & EASY', theme='night',
         moves=[(['IDLE'], 1), (['SLOW_MARCH'], 7), (['BREATHE'], 4), (['STRETCH_L', 'STRETCH_R'], 2)]),
]


def _level_bars(lv):
    return sum(sum(MOVES[m][1] for m in grp) * reps for grp, reps in lv['moves'])


# --------------------------------------------------------------------------
# Sections of the video (in bars)
def _build_sections():
    secs = []
    b = 0

    def add(kind, n, **kw):
        nonlocal b
        secs.append(dict(kind=kind, start=b, n=n, **kw))
        b += n
    add('preview', 4)
    add('title', 4)
    add('tutorial', 3)
    add('safety', 4)
    add('letsgo', 2, title="NOW LET'S MOVE! :)", sub='FOLLOW THE GUIDE ON THE LEFT')
    for i, lv in enumerate(LEVELS):
        if i == 1:
            add('card', 2, title='GREAT START!', sub="LET'S GET THE HEART PUMPING")
        if i == 2:
            add('card', 2, title="YOU'RE DOING AMAZING!", sub='FINAL LEVEL')
        if i == 3:
            add('card', 2, title='FANTASTIC WORK!', sub='TIME TO COOL DOWN')
        add('level', _level_bars(lv), level=i)
    add('outro', 6)
    return secs, b


SECTIONS, TOTAL_BARS = _build_sections()
TOTAL_TIME = TOTAL_BARS * BAR
LEVEL_SEC = {s['level']: s for s in SECTIONS if s['kind'] == 'level'}

# preview shows level 3's mixed section
PREVIEW_OFFSET = (LEVEL_SEC[2]['start'] + 18) * BAR


def section_at(t):
    bar = t / BAR
    for s in SECTIONS:
        if s['start'] <= bar < s['start'] + s['n']:
            return s
    return SECTIONS[-1]


# --------------------------------------------------------------------------
# Move windows (global, in beats) – used by the guide character
def _build_windows():
    wins = []
    for s in SECTIONS:
        b0 = s['start'] * 4
        if s['kind'] == 'level':
            lv = LEVELS[s['level']]
            beat = b0
            for grp, reps in lv['moves']:
                for _ in range(reps):
                    for m in grp:
                        nb = MOVES[m][1] * 4
                        wins.append(dict(move=m, start=beat, n=nb, level=s['level']))
                        beat += nb
        else:
            mv = {'preview': 'IDLE', 'title': 'WAVE', 'tutorial': 'IDLE', 'safety': 'IDLE',
                  'letsgo': 'CHEER', 'card': 'CHEER', 'outro': 'WAVE'}[s['kind']]
            for k in range(s['n']):
                wins.append(dict(move=mv, start=b0 + 4 * k, n=4, level=-1))
    # segment ids: consecutive identical moves share one continuous phase
    seg = -1
    prev = None
    for w in wins:
        if w['move'] != prev:
            seg += 1
            seg_start = w['start']
        w['seg'] = seg
        w['seg_start'] = seg_start
        prev = w['move']
    # segment extents
    ends = {}
    for w in wins:
        ends[w['seg']] = w['start'] + w['n']
    for w in wins:
        w['seg_end'] = ends[w['seg']]
    return wins


WINDOWS = _build_windows()
WIN_STARTS = [w['start'] for w in WINDOWS]


def window_index_at_beat(beat):
    import bisect
    i = bisect.bisect_right(WIN_STARTS, beat) - 1
    return max(0, min(i, len(WINDOWS) - 1))


# --------------------------------------------------------------------------
# Gameplay events
def _build_events():
    evs = []
    for w in WINDOWS:
        if w['level'] < 0:
            continue
        for off, kind, p in EVENT_SPECS.get(w['move'], []):
            tb = w['start'] + off
            evs.append(dict(t=tb * BEAT, beat=tb, kind=kind, p=p, level=w['level'], move=w['move']))
    evs.sort(key=lambda e: e['t'])
    # combo counts per level
    cnt = {}
    for i, e in enumerate(evs):
        cnt[e['level']] = cnt.get(e['level'], 0) + 1
        e['combo'] = cnt[e['level']]
        e['id'] = i
    return evs


EVENTS = _build_events()
LEVEL_EVENTS = {i: [e for e in EVENTS if e['level'] == i] for i in range(len(LEVELS))}
TOTAL_MOVES = len(EVENTS)

if __name__ == '__main__':
    for s in SECTIONS:
        print(s['kind'], s['start'], s['n'], '%.1fs' % (s['start'] * BAR))
    print('total bars', TOTAL_BARS, 'time %.1f s' % TOTAL_TIME)
    print('events', len(EVENTS), {i: len(v) for i, v in LEVEL_EVENTS.items()})
    print('preview offset', PREVIEW_OFFSET)
