"""Visitor / usage tracking backed by Supabase."""

from app.core.supabase_client import get_supabase


def record_visit(ip_hash: str | None, user_agent: str | None, path: str | None) -> None:
    # TODO: get_supabase().table("visitors").insert({...}).execute()
    raise NotImplementedError


def total_visitors() -> int:
    # TODO: count rows in the `visitors` table.
    raise NotImplementedError
