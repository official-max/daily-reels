"""Which Pushpak Katha slot should be filled next? Standard library only (runs before anything is installed).

YouTube publishes 3 videos a day (09:00, 14:00, 20:00 IST), while up to 4 videos are created and scheduled each day
(+1 extra video/day into YouTube's scheduled stock, up to MAX_AHEAD_DAYS ahead). New videos are made at night (NIGHT);
in the day a run only makes today's free slots (night run skipped) or a slot less than 6 hours away.
    python engine/schedule.py            # "<date> <slot> <publish>" or "none"
    python engine/schedule.py --force    # manual run: the next free slot even if today's 4-video quota is done
"""
import os, sys, json, datetime as dt

SLOTS = ["09:00", "14:00", "20:00"]      # publish times, IST (Kanha Ki Paheli uses 12:00, 16:00, 19:00)
MAKE_PER_DAY = 4                         # videos created & scheduled per IST day (3 daily slots + 1 extra stock)
MAX_AHEAD_DAYS = 35                      # max buffer ahead on YouTube (~35 days / ~105 videos)
SOON = dt.timedelta(minutes=10)
NIGHT = range(0, 9)                       # IST hours when the stock is made (user rule: videos are made at night)
URGENT = dt.timedelta(hours=6)           # in the day, only today's free slots or a slot this close are made
IST = dt.timezone(dt.timedelta(hours=5, minutes=30))
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HISTORY = os.path.join(ROOT, "state", "history.json")


def slot_time(day, slot):
    hh, mm = map(int, slot.split(":")); return dt.datetime(day.year, day.month, day.day, hh, mm, tzinfo=IST)


def due_slot(history, now, force=False):
    """-> (date, slot, publish) with publish = the slot time or "now" (a missed slot), or None."""
    filled = {(h.get("date"), h.get("slot")) for h in history}
    today_s = str(now.date())
    made_today = sum(1 for h in history if h.get("made_on") == today_s)
    slots = [(str(d), s, slot_time(d, s)) for d in (now.date() + dt.timedelta(days=i) for i in range(MAX_AHEAD_DAYS + 1)) for s in SLOTS]
    past = [x for x in slots if x[2] <= now + SOON]; ahead = [x for x in slots if x[2] > now + SOON]
    last = max([i for i, x in enumerate(ahead) if x[:2] in filled], default=-1)
    if past and last < 0 and history and past[-1][:2] not in filled:
        return past[-1][0], past[-1][1], "now"
    for day, slot, at in ahead[last + 1:]:
        urgent = at.date() <= now.date() or (at - now <= URGENT)
        if force or urgent or (now.hour in NIGHT and made_today < MAKE_PER_DAY):
            return (day, slot, slot)
        return None
    return None


def load():
    try: return json.load(open(HISTORY, encoding="utf-8"))
    except (OSError, ValueError): return []


if __name__ == "__main__":
    due = due_slot(load(), dt.datetime.now(IST), force="--force" in sys.argv)
    print(" ".join(due) if due else "none")
