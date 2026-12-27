import json
import unittest
from datetime import datetime, timedelta, timezone
from research import FixtureAccount, FixturePost, make_plan, build_fixture_query, research_fixture

NOW = datetime(2026, 12, 28, 0, 0, tzinfo=timezone.utc)
START = NOW - timedelta(days=1)
A = FixtureAccount("fixture-user-a", "fixture_a", False)
B = FixtureAccount("fixture-user-b", "fixture_b", True)
C = FixtureAccount("fixture-user-c", "fixture_c", False)


class ResearchTests(unittest.TestCase):
    def plan(self, terms=("AI", "开源"), **kw):
        return make_plan(terms, START, NOW, now=NOW, **({"budget_cents": 21} | kw))

    def post(self, name, author=A, text="AI 开源", when=START, **kw):
        return FixturePost("fixture-post-" + name, author.id, text, when, **kw)

    def research(self, posts, accounts=(A, B), **kw):
        return research_fixture(self.plan(), accounts, posts, **({"more_follows": True, "more_posts": False} | kw))

    def test_zero_and_insufficient_budget(self):
        for budget in (0, 20):
            with self.subTest(budget=budget), self.assertRaisesRegex(ValueError, "Budget"):
                self.plan(budget_cents=budget)
        self.assertEqual(self.plan().estimated_max_micros, 210_000)

    def test_bounds_and_window(self):
        for kw in ({"following_limit": 16}, {"following_limit": True},
                   {"post_limit": 9}, {"post_limit": 21}, {"budget_cents": 1.0}):
            with self.subTest(kw=kw), self.assertRaises(ValueError):
                self.plan(**kw)
        for start, end in ((NOW - timedelta(days=8), NOW), (NOW, NOW),
                           (START, NOW + timedelta(seconds=1)), (START.replace(tzinfo=None), NOW)):
            with self.subTest(start=start, end=end), self.assertRaises(ValueError):
                make_plan(["AI"], start, end, now=NOW, budget_cents=21)

    def test_literal_terms_only(self):
        for terms in ("AI", ["from:someone"], ['" OR is:retweet'], ["-is:reply"], [""], [42]):
            with self.subTest(terms=terms), self.assertRaises(ValueError):
                self.plan(terms)

    def test_query_only_verified_public_fixture_members(self):
        q = build_fixture_query(self.plan(), [A, B, C])
        self.assertIn('("AI" OR "开源")', q)
        self.assertIn("(from:fixture_a OR from:fixture_c)", q)
        self.assertNotIn("fixture_b", q)
        self.assertIsNone(build_fixture_query(self.plan(), [B]))
        with self.assertRaises(ValueError):
            build_fixture_query(self.plan(), [FixtureAccount("fixture-user-x", "bad OR", False)])
        with self.assertRaises(ValueError):
            build_fixture_query(self.plan(), [A, FixtureAccount("fixture-user-x", "FIXTURE_A", False)])
        with self.assertRaises(ValueError):
            build_fixture_query(self.plan(), [FixtureAccount("12345", "normal", False)])

    def test_membership_visibility_types_time_and_topic(self):
        valid = self.post("valid")
        input_posts = [
            valid, valid, self.post("outsider", C), self.post("protected", B),
            self.post("hidden", public=False), self.post("repost", kind="repost"),
            self.post("quote", kind="quote"), self.post("reply", kind="reply"),
            self.post("old", when=START-timedelta(seconds=1)),
            self.post("end", when=NOW), self.post("substring", text="said unrelated"),
            self.post("other", text="other subject"),
        ]
        result = self.research(input_posts)
        self.assertEqual(result["post_ids"], ["fixture-post-valid"])
        self.assertEqual(result["coverage"]["posts_received"], len(input_posts))
        self.assertEqual(result["coverage"]["eligible_authors"], 1)
        self.assertTrue(result["coverage"]["more_follows"])
        self.assertFalse(result["coverage"]["exhaustive"])
        self.assertFalse(result["actual_billing_verified"])
        self.assertNotIn("fixture_a", json.dumps(result))
        self.assertNotIn("开源", json.dumps(result, ensure_ascii=False))

    def test_rank_multilingual_and_no_text_export(self):
        posts = [self.post("one", text="AI", when=START+timedelta(hours=2)),
                 self.post("two", text="AI 开源", when=START),
                 self.post("three", text="开源", when=START+timedelta(hours=3))]
        result = self.research(posts)
        self.assertEqual(result["post_ids"], ["fixture-post-two", "fixture-post-three", "fixture-post-one"])
        self.assertEqual(result["mode"], "synthetic_fixture_only")
        self.assertNotIn("text", result)

    def test_empty_never_global_search(self):
        self.assertEqual(self.research([], accounts=(B,))["post_ids"], [])
        with self.assertRaises(ValueError):
            self.research([self.post("unexpected")], accounts=(B,))

    def test_page_overrun_and_conflicting_id_fail_closed(self):
        with self.assertRaises(ValueError):
            self.research([self.post(str(i)) for i in range(21)])
        with self.assertRaises(ValueError):
            self.research([], accounts=tuple(A for _ in range(11)))
        with self.assertRaises(ValueError):
            self.research([self.post("same"), self.post("same", text="different")])
        with self.assertRaises(ValueError):
            self.research([FixturePost("1234", A.id, "AI", START)])
        with self.assertRaises(ValueError):
            self.research([], more_posts=None)

    def test_conservative_utf8_limit(self):
        terms = ("开" * 40, "源" * 40)
        plan = self.plan(terms, following_limit=15, budget_cents=26)
        accounts = [FixtureAccount(f"fixture-user-{i}", f"fixture_{i:07d}", False) for i in range(15)]
        with self.assertRaisesRegex(ValueError, "query-length"):
            build_fixture_query(plan, accounts)


if __name__ == "__main__":
    unittest.main()
