-- Run in the Supabase SQL editor (or via the CLI) to set up the demo tables.

-- Visitor tracking
create table if not exists visitors (
    id          bigint generated always as identity primary key,
    visited_at  timestamptz not null default now(),
    ip_hash     text,            -- hashed, never store raw IPs
    user_agent  text,
    path        text
);

-- Detection history (for a simple stats dashboard)
create table if not exists detections (
    id                bigint generated always as identity primary key,
    created_at        timestamptz not null default now(),
    media_type        text not null check (media_type in ('image', 'video')),
    model_name        text,
    prediction        text,      -- 'real' | 'ai-generated'
    confidence        double precision,
    explanation_path  text
);
