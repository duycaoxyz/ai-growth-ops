import unittest
from docsend_crm_joiner import DeckVisit, join_deck_and_chat, parse_concatenated_duration
from room_classifier import RoomMessage, classify_room


class GrowthOpsTests(unittest.TestCase):
    def test_concatenated_docsend_duration_parser(self) -> None:
        secs, visits = parse_concatenated_duration("04:35:42136")
        self.assertEqual(secs, 4 * 3600 + 35 * 60 + 42)
        self.assertEqual(visits, 136)

    def test_join_and_rank_contacts(self) -> None:
        visits = [
            DeckVisit("a@fund1.example", "Fund One", 600, 3),
            DeckVisit("b@fund2.example", "Fund Two", 120, 1),
        ]
        joined = join_deck_and_chat(visits, {"fund one": "room-101"})
        self.assertEqual(joined[0].org, "Fund One")
        self.assertEqual(joined[0].chat_room_id, "room-101")
        self.assertGreater(joined[0].engagement_score, joined[1].engagement_score)

    def test_room_classifier_flags_stale_investor(self) -> None:
        msgs = [
            RoomMessage("r1", "Fund Alpha", "alice", "Reviewed your pre-seed deck and cap table", 30.0),
            RoomMessage("r2", "General", "bob", "hello everyone", 2.0),
        ]
        out = classify_room(msgs, stale_hours=24.0)
        self.assertEqual(out[0].category, "investor")
        self.assertEqual(out[0].priority, "high")
        self.assertTrue(out[0].needs_reply)
        self.assertEqual(out[1].priority, "low")


if __name__ == "__main__":
    unittest.main()
