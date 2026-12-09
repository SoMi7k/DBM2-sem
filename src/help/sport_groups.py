"""Mapping of Olympic sports / events to analysis groups.

Summer Games (LOH): 10 groups. Winter Games (ZOH): 5 groups.

Only sports for which the Olympic Games are the pinnacle of the sport are
included. Sports whose main peak is elsewhere (World Cup, professional
leagues, Grand Slams, Tour de France, professional boxing, ...) get None and
are left out of the analysis - e.g. football, tennis, golf, basketball,
ice hockey, road cycling, boxing.

Groups are defined a priori by the physical demands of the sport (sport
physiology), NOT by measured height or BMI - otherwise testing differences
between groups would be circular.

Works for both datasets:
    Olympic_1  (Olympedia)  columns: sport, event
    Olympic_2  (Kaggle)     columns: Sport, Event

Usage:
    from sport_groups import add_sport_group
    df = add_sport_group(df, sport_col="Sport", event_col="Event")   # Olympic_2
    df = add_sport_group(df, sport_col="sport", event_col="event")   # Olympic_1

Adds two columns:
    sport_group   group key (e.g. "S_swimming", "W_sliding") or None
    games_type    "Summer" / "Winter" (by the group) or None
"""

import re

import pandas as pd

SUMMER_GROUPS = {
    "S_aesthetic": "Gymnastics & aesthetic sports",
    "S_speed_power": "Speed & power (sprints, jumps, track cycling)",
    "S_strength": "Strength (throws, weightlifting)",
    "S_endurance": "Endurance (distance running, triathlon, pentathlon)",
    "S_swimming": "Swimming",
    "S_rowing_canoe": "Rowing & canoe",
    "S_combat": "Combat sports with weight classes",
    "S_team": "Team sports with the Olympics as the peak",
    "S_racket_fencing": "Racket sports & fencing",
    "S_precision": "Precision sports (shooting, archery, sailing, equestrian)",
}

WINTER_GROUPS = {
    "W_endurance": "Nordic endurance (cross-country, biathlon, Nordic combined)",
    "W_speed_skating": "Speed skating (long track, short track)",
    "W_sliding": "Sliding sports (bobsleigh, luge, skeleton)",
    "W_alpine_freestyle": "Alpine, freestyle, snowboard & ski jumping",
    "W_figure_skating": "Figure skating",
}

GROUPS = {**SUMMER_GROUPS, **WINTER_GROUPS}

# Sport name -> group. Contains names from both Olympic_1 and Olympic_2.
# Athletics and cycling are split by event in assign_group().
SPORT_TO_GROUP = {
    # ---------------- Summer Games (LOH) ----------------
    # 1) Gymnastics & aesthetic
    "Gymnastics": "S_aesthetic",            # Olympic_2 (artistic + rhythmic)
    "Artistic Gymnastics": "S_aesthetic",
    "Rhythmic Gymnastics": "S_aesthetic",
    "Trampolining": "S_aesthetic",
    "Diving": "S_aesthetic",
    "Synchronized Swimming": "S_aesthetic",  # Olympic_2
    "Artistic Swimming": "S_aesthetic",      # Olympic_1
    # 2) Speed & power: athletics sprints/jumps (by event), track cycling, BMX
    "Cycling Track": "S_speed_power",        # Olympic_1
    "Cycling BMX Racing": "S_speed_power",   # Olympic_1
    # 3) Strength: athletics throws (by event), weightlifting
    "Weightlifting": "S_strength",
    # 4) Endurance: athletics 800 m+ (by event), triathlon, pentathlon, MTB
    "Triathlon": "S_endurance",
    "Modern Pentathlon": "S_endurance",
    "Cycling Mountain Bike": "S_endurance",  # Olympic_1
    # 5) Swimming
    "Swimming": "S_swimming",
    "Marathon Swimming": "S_swimming",
    # 6) Rowing & canoe
    "Rowing": "S_rowing_canoe",
    "Canoeing": "S_rowing_canoe",            # Olympic_2
    "Canoe Sprint": "S_rowing_canoe",        # Olympic_1
    "Canoe Slalom": "S_rowing_canoe",
    # 7) Combat sports with weight classes
    "Wrestling": "S_combat",
    "Judo": "S_combat",
    "Taekwondo": "S_combat",
    # 8) Team sports where the Olympics are the peak
    "Volleyball": "S_team",
    "Beach Volleyball": "S_team",
    "Handball": "S_team",
    "Water Polo": "S_team",
    "Hockey": "S_team",                      # field hockey
    # 9) Racket sports & fencing
    "Badminton": "S_racket_fencing",
    "Table Tennis": "S_racket_fencing",
    "Fencing": "S_racket_fencing",
    # 10) Precision sports
    "Shooting": "S_precision",
    "Archery": "S_precision",
    "Sailing": "S_precision",
    "Equestrianism": "S_precision",          # Olympic_2
    "Equestrian Jumping": "S_precision",     # Olympic_1
    "Equestrian Eventing": "S_precision",
    "Equestrian Dressage": "S_precision",
    # ---------------- Winter Games (ZOH) ----------------
    # 1) Nordic endurance
    "Cross Country Skiing": "W_endurance",
    "Biathlon": "W_endurance",
    "Nordic Combined": "W_endurance",
    # 2) Speed skating
    "Speed Skating": "W_speed_skating",
    "Short Track Speed Skating": "W_speed_skating",
    # 3) Sliding sports
    "Bobsleigh": "W_sliding",
    "Luge": "W_sliding",
    "Skeleton": "W_sliding",
    # 4) Alpine, freestyle, snowboard & ski jumping
    "Alpine Skiing": "W_alpine_freestyle",
    "Freestyle Skiing": "W_alpine_freestyle",
    "Snowboarding": "W_alpine_freestyle",
    "Ski Jumping": "W_alpine_freestyle",
    # 5) Figure skating
    "Figure Skating": "W_figure_skating",
}

# Not in SPORT_TO_GROUP on purpose (peak of the sport is not the Olympics):
#   Football, Tennis, Golf, Basketball, 3x3 Basketball, Baseball, Softball,
#   Rugby, Rugby Sevens, Boxing (professional boxing), road cycling
#   (Tour de France, classics), Ice Hockey (NHL / Stanley Cup), Curling
#   (very small sample, little physical profile).
# Also left out: art competitions, discontinued and demonstration sports, and
# sports new since 2020 (skateboarding, surfing, climbing, karate, ...).

# Athletics events: throws -> strength; 800 m and longer, walks, marathon,
# steeplechase, cross-country -> endurance; the rest (sprints, hurdles,
# relays, jumps, decathlon / heptathlon) -> speed & power.
_ATHLETICS_THROWS = re.compile(
    r"Shot Put|Discus|Hammer|Javelin|Stone Throw|Weight Throw|Baseball Throw"
    r"|Ball Throw",
    flags=re.IGNORECASE,
)
_ATHLETICS_ENDURANCE = re.compile(
    r"Walk|Marathon|Steeplechase|Cross-Country|6-hour"
    r"|\b800 metres|880 yards|1,500 metres|\d+,000 metres"
    r"|\bmiles?\b",
    flags=re.IGNORECASE,
)

# Olympic_2 has a single "Cycling" sport: road events are excluded, mountain
# bike is endurance, track and BMX events are speed & power.
_CYCLING_ROAD = re.compile(
    r"Road Race|Individual Time Trial|Team Time Trial", flags=re.IGNORECASE
)
_CYCLING_MTB = re.compile(r"Mountainbike", flags=re.IGNORECASE)


def assign_group(sport, event=None):
    """Return the group key for one sport (+ event), or None if excluded."""
    if not isinstance(sport, str):
        return None
    sport = sport.strip()
    event = event if isinstance(event, str) else ""
    if sport == "Athletics":
        if _ATHLETICS_THROWS.search(event):
            return "S_strength"
        # "1,600 metres Medley Relay" is a relay -> speed & power
        if "Relay" not in event and _ATHLETICS_ENDURANCE.search(event):
            return "S_endurance"
        return "S_speed_power"
    if sport == "Cycling":
        if _CYCLING_ROAD.search(event):
            return None
        if _CYCLING_MTB.search(event):
            return "S_endurance"
        return "S_speed_power"
    return SPORT_TO_GROUP.get(sport)


def add_sport_group(df, sport_col="Sport", event_col="Event", label=False):
    """Add 'sport_group' and 'games_type' columns.

    label=True puts the readable group name into 'sport_group' instead of
    the key.
    """
    pairs = df[[sport_col, event_col]].drop_duplicates()
    groups = [assign_group(s, e) for s, e in zip(pairs[sport_col], pairs[event_col])]
    pairs["games_type"] = [
        None if g is None else ("Summer" if g.startswith("S_") else "Winter")
        for g in groups
    ]
    pairs["sport_group"] = [GROUPS.get(g) for g in groups] if label else groups
    return df.merge(pairs, on=[sport_col, event_col], how="left")
