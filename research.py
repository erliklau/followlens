"""Offline research contract: synthetic fixtures only, no credentials or network.

A future live adapter must pass provider-use and data-disclosure approval,
authenticate the user, and enforce reserved resource limits before API calls.
"""
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
import re
import unicodedata

# USD micros, conservative ordinary published rates; not a billing guarantee.
USER_READ = 10_000
FOLLOW_READ = 10_000
POST_READ = 5_000
MAX_FOLLOWING = 15
MAX_POSTS = 20
QUERY_LIMIT = 512


@dataclass(frozen=True)
class Plan:
    terms: tuple[str, ...]
    start: datetime
    end: datetime
    following_limit: int
    post_limit: int
    budget_cents: int
    estimated_max_micros: int


def _utc(value):
    if not isinstance(value, datetime) or value.tzinfo is None or value.utcoffset() is None:
        raise ValueError("Timezone-aware timestamps required")
    return value.astimezone(timezone.utc)


def _terms(values):
    if isinstance(values, str):
        raise ValueError("Supply individual literal terms, not an X search expression")
    if not isinstance(values, (list, tuple)) or not 1 <= len(values) <= 4:
        raise ValueError("Supply one to four literal search terms")
    normalized = []
    for term in values:
        if not isinstance(term, str):
            raise ValueError("Search terms must be strings")
        term = " ".join(unicodedata.normalize("NFKC", term).split())
        if not term or not all(c.isalnum() or c == " " for c in term):
            raise ValueError("Only letters, numbers and spaces in literal terms")
        if len(term) > 40:
            raise ValueError("Each literal term is limited to 40 characters")
        if term.casefold() not in {t.casefold() for t in normalized}:
            normalized.append(term)
    if sum(map(len, normalized)) > 80:
        raise ValueError("Combined literal terms are limited to 80 characters")
    return tuple(normalized)


def make_plan(terms, start, end, *, now, following_limit=10, post_limit=20, budget_cents=0):
    """Reserve one identity read, one following page, one recent-search page.

    This is a conservative planning estimate, not actual charged cost; live
    pricing, extra fields, retries and provider-side controls need validation.
    No automatic pagination, retries, discount assumptions, or expansions.
    """
    terms = _terms(terms)
    start, end, now = map(_utc, (start, end, now))
    if not now - timedelta(days=7) <= start < end <= now:
        raise ValueError("Choose a nonempty window within the last seven days")
    if type(following_limit) is not int or not 1 <= following_limit <= MAX_FOLLOWING:
        raise ValueError("Following sample limit must be 1–15")
    if type(post_limit) is not int or not 10 <= post_limit <= MAX_POSTS:
        raise ValueError("Recent search result limit must be 10–20")
    if type(budget_cents) is not int or budget_cents < 0:
        raise ValueError("Budget must be a nonnegative integer number of cents")
    estimate = USER_READ + following_limit * FOLLOW_READ + post_limit * POST_READ
    if estimate > budget_cents * 10_000:
        raise ValueError("Budget insufficient for the full bounded plan")
    return Plan(terms, start, end, following_limit, post_limit, budget_cents, estimate)


@dataclass(frozen=True)
class FixtureAccount:
    id: str
    handle: str
    protected: bool


@dataclass(frozen=True)
class FixturePost:
    id: str
    author_id: str
    text: str
    created_at: datetime
    kind: str = "original"
    public: bool = True


def _fixture_id(value, kind):
    if not isinstance(value, str) or not re.fullmatch(r"fixture-" + kind + r"-[a-z0-9-]{1,40}", value):
        raise ValueError("Only explicitly synthetic fixture identifiers are accepted")


def _eligible_accounts(accounts, plan):
    if not isinstance(accounts, (list, tuple)) or len(accounts) > plan.following_limit:
        raise ValueError("Following page exceeds the reserved sample")
    ids, handles, eligible = set(), set(), []
    for account in accounts:
        if not isinstance(account, FixtureAccount):
            raise ValueError("Fixture accounts required")
        _fixture_id(account.id, "user")
        if type(account.protected) is not bool or not re.fullmatch(r"[A-Za-z0-9_]{1,15}", account.handle):
            raise ValueError("Invalid or unverified fixture account")
        if account.id in ids or account.handle.lower() in handles:
            raise ValueError("Ambiguous following membership")
        ids.add(account.id)
        handles.add(account.handle.lower())
        if not account.protected:
            eligible.append(account)
    return eligible


def build_fixture_query(plan, accounts):
    """Build a constrained X recent-search expression from synthetic accounts.

    A real adapter must verify membership from its authenticated follow list;
    never permit a model-provided raw X query or arbitrary author handles.
    """
    eligible = _eligible_accounts(accounts, plan)
    if not eligible:
        return None  # never fall back to all-X search
    terms = "(" + " OR ".join('"' + t + '"' for t in _terms(plan.terms)) + ")"
    authors = "(" + " OR ".join("from:" + a.handle for a in eligible) + ")"
    expression = terms + " " + authors + " -is:retweet -is:reply"
    if len(expression.encode("utf-8")) > QUERY_LIMIT:
        raise ValueError("Constrained search exceeds the conservative query-length limit")
    return expression


def _matches(text, term):
    text = unicodedata.normalize("NFKC", text).casefold()
    term = term.casefold()
    # Avoid short English terms matching inside unrelated words. CJK may have
    # no intervening spaces, so use literal phrase matching there.
    if term.isascii():
        return bool(re.search(r"(?<![a-z0-9_])" + re.escape(term) + r"(?![a-z0-9_])", text))
    return term in text


def research_fixture(plan, accounts, posts, *, more_follows, more_posts):
    """Rank a single bounded synthetic result page; return no text or handles.

    IDs are synthetic and not X links. No real user data is authorized here.
    The result is never represented as a complete search or live integration.
    """
    if type(more_follows) is not bool or type(more_posts) is not bool:
        raise ValueError("Explicit pagination flags required")
    eligible = _eligible_accounts(accounts, plan)
    query = build_fixture_query(plan, accounts)
    if not isinstance(posts, (tuple, list)) or len(posts) > plan.post_limit:
        raise ValueError("Post page exceeds the reserved sample")
    if query is None and posts:
        raise ValueError("No eligible followed authors; no search permitted")
    allowed = {a.id for a in eligible}
    seen, ranked = {}, []
    for post in posts:
        if not isinstance(post, FixturePost):
            raise ValueError("Fixture posts required")
        _fixture_id(post.id, "post")
        _fixture_id(post.author_id, "user")
        if post.id in seen:
            if seen[post.id] != post:
                raise ValueError("Conflicting duplicate post")
            continue
        seen[post.id] = post
        created = _utc(post.created_at)
        if (post.author_id not in allowed or post.public is not True or
                post.kind != "original" or not plan.start <= created < plan.end):
            continue
        score = sum(_matches(post.text, term) for term in plan.terms)
        if score:
            ranked.append((score, created, post.id))
    ranked.sort(reverse=True)
    return {
        "mode": "synthetic_fixture_only",
        "post_ids": [post_id for _, _, post_id in ranked],
        "coverage": {
            "window_start": plan.start.isoformat(),
            "window_end": plan.end.isoformat(),
            "following_sample": len(accounts),
            "eligible_authors": len(eligible),
            "posts_received": len(posts),
            "more_follows": more_follows,
            "more_posts": more_posts,
            "exhaustive": False,
        },
        "reserved_estimate_usd_micros": plan.estimated_max_micros,
        "actual_billing_verified": False,
    }
