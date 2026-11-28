import unittest
from voice_turn_prosody_cadence_sim import VoiceTurn, analyze_voice_cadence


class TestVoiceTurnProsodyCadenceSim(unittest.TestCase):
    def test_detects_barge_in_dead_air_and_wpm(self):
        turns = [
            VoiceTurn("user", 0.0, 2.0, 6),
            VoiceTurn("agent", 2.3, 4.3, 6),   # 300ms gap
            VoiceTurn("user", 4.1, 5.0, 3),    # barge-in (-200ms)
            VoiceTurn("agent", 6.2, 8.2, 6),   # 1200ms dead air
        ]
        rep = analyze_voice_cadence(turns, dead_air_threshold_ms=800.0)
        self.assertEqual(rep.barge_in_count, 1)
        self.assertEqual(rep.dead_air_count, 1)
        self.assertAlmostEqual(rep.avg_agent_response_ms, 750.0, places=1)
        self.assertGreater(rep.agent_wpm, 150.0)


if __name__ == "__main__":
    unittest.main()
