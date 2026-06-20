CREATE TABLE IF NOT EXISTS users(
    id  SERIAL PRIMARY KEY,
    username    VARCHAR(64) UNIQUE not NULL,
    password_hash   text not null,
    is_admin    boolean not null default false,
    created_at timestamptz not null default now()
);