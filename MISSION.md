# MISSION 2 — "To Infinity, and the Wrong Figure"

## The situation

This lab has changed hands more than a hot potato at Andy's birthday party.

- **Woody** founded the Tri-County Water lab and wrote the shared code
  (`src/simulate.py`, `src/utils.py`). Everyone builds on it.
- Three students inherited the lab, each on their **own branch**, each with
  their own study:
  - **`buzz/flexibility`** — Buzz Lightyear, energy **flexibility**
  - **`jessie/leaks`** — Jessie, **leak** detection
  - **`rex/resilience`** — Rex, **resilience** / tank drawdown
- Those branches were later **merged into `main`**. Along the way, Rex and
  Jessie also edited the *shared* simulator / tariff helpers.
- **You are Andy.** You inherited the whole lab from **Rex** last month.

And Buzz? Buzz is your best friend.

## The problem (starts... now)

Buzz is giving a talk in **20 minutes**: *"Load-Shifting Potential in Tri-County
Water."* Except Buzz just went completely unreachable — last seen strapped to a
rocket labeled **ACME**, phone left behind in Al's Toy Barn. Classic Buzz.

**You have to give his talk.** You do NOT have his data or his famous figure —
nobody tracked those (good git hygiene, terrible timing). But you have his
**code**, his **branch**, and the full **git history**. You just need to
recreate that one figure.

> **DO NOT** just run the code as it stands today on `main`. Since Buzz made his
> figure, **Rex narrowed the peak window** (on `rex/resilience`) and **Jessie
> retuned the simulator** (on `jessie/leaks`) — both got merged into `main`.
> Run it here and you'll present a confidently wrong chart. In front of the
> utility. With Buzz's name on it.

## What you remember from Buzz's slide

- He showed it **around Thanksgiving 2024**.
- The headline: **Pizza Planet** had the biggest load-shifting potential —
  its dinner rush, about **~6,200 kWh** of peak-window energy over 14 days.
- The peak window on his axis said **16:00–21:00** (the old 4pm–9pm block).

If your regenerated figure shows Pizza Planet near **6,180 kWh** with a
**16:00–21:00** title, you've got Buzz's figure. If it shows ~3,700 kWh over
**18:00–21:00**, you're looking at *today's* `main`, not Buzz's world.

## Your quest

```bash
pip install -r requirements.txt

# 1. Meet the cast — note the branches, not just the linear story
git branch -a
git log --oneline --graph --all --decorate

# 2. Who committed the flexibility figure, and when?
git log --author="Buzz" --oneline
git log --author="Buzz" --since=2024-11-01 --until=2024-12-01

# 3. Travel back to Buzz's world (either works)
git checkout buzz/flexibility
#    -- or --
git checkout <buzz-commit-hash>

# 4. Rebuild the (untracked) data, then his figure
python src/simulate.py
python src/buzz_flexibility.py
#    -> figures/buzz_flexibility.png   (screenshot this for the talk!)

# 5. Take your win back to the present
git checkout main
```

## You win when

`figures/buzz_flexibility.png` shows **Pizza Planet ≈ 6,180 kWh** with the title
**ToU peak 16:00–21:00** — the figure Buzz would have presented. Go save the talk.

*"You are a sad, strange little repo. You have my pity. ...but the figure's back."*
