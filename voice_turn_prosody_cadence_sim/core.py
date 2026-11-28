"""Computes turn-taking latency, barge-in overlap ratios, and speaking cadence."""
from dataclasses import dataclass
from typing import List


@dataclass
class VoiceTurn:
    speaker: str  # "user" or "agent"
    start_s: float
    end_s: float
    word_count: int = 0


@dataclass
class CadenceReport:
    turn_count: int
    avg_agent_response_ms: float
    p95_agent_response_ms: float
    barge_in_count: int
    dead_air_count: int
    agent_wpm: float


def analyze_voice_cadence(turns: List[VoiceTurn], dead_air_threshold_ms: float = 800.0) -> CadenceReport:
    if not turns:
        raise ValueError("turns cannot be empty")
    agent_gaps_ms: List[float] = []
    barge_ins = 0
    dead_air = 0
    agent_words = 0
    agent_dur_s = 0.0

    for prev, cur in zip(turns, turns[1:]):
        delta_ms = (cur.start_s - prev.end_s) * 1000.0
        if prev.speaker == "user" and cur.speaker == "agent":
            agent_gaps_ms.append(max(0.0, delta_ms))
            if delta_ms > dead_air_threshold_ms:
                dead_air += 1
        if prev.speaker == "agent" and cur.speaker == "user" and delta_ms < 0:
            barge_ins += 1

    for t in turns:
        if t.speaker == "agent":
            agent_words += max(0, t.word_count)
            agent_dur_s += max(0.0, t.end_s - t.start_s)

    avg_gap = sum(agent_gaps_ms) / len(agent_gaps_ms) if agent_gaps_ms else 0.0
    sorted_gaps = sorted(agent_gaps_ms)
    p95_idx = int(0.95 * (len(sorted_gaps) - 1)) if sorted_gaps else 0
    p95_gap = sorted_gaps[p95_idx] if sorted_gaps else 0.0
    wpm = (agent_words / (agent_dur_s / 60.0)) if agent_dur_s > 0 else 0.0

    return CadenceReport(
        turn_count=len(turns),
        avg_agent_response_ms=round(avg_gap, 2),
        p95_agent_response_ms=round(p95_gap, 2),
        barge_in_count=barge_ins,
        dead_air_count=dead_air,
        agent_wpm=round(wpm, 1),
    )
