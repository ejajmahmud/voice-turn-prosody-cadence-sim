"""CLI for Voice Turn Prosody Cadence Sim."""
import argparse
import json
from .core import VoiceTurn, analyze_voice_cadence


def main():
    parser = argparse.ArgumentParser(description="Analyze voice-agent turn-taking cadence")
    parser.add_argument("--dead-air-ms", type=float, default=800.0)
    args = parser.parse_args()

    turns = [
        VoiceTurn("user", 0.0, 1.5, 5),
        VoiceTurn("agent", 1.8, 3.8, 10),
        VoiceTurn("user", 3.6, 5.0, 4),
        VoiceTurn("agent", 6.1, 8.0, 8),
    ]
    print(json.dumps(analyze_voice_cadence(turns, dead_air_threshold_ms=args.dead_air_ms).__dict__, indent=2))


if __name__ == "__main__":
    main()
