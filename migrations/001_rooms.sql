create table if not exists rooms (
  code text primary key,
  host_secret text not null,
  host_plays boolean not null default false,
  phase text not null default 'lobby',
  question jsonb,
  reveal jsonb,
  standings jsonb not null default '[]'::jsonb,
  round_index integer not null default 0,
  round_total integer not null default 0,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);

create table if not exists players (
  id text primary key,
  code text not null references rooms (code) on delete cascade,
  name text not null,
  locked boolean not null default false,
  score integer not null default 0,
  streak integer not null default 0,
  typed_points integer not null default 0,
  input text not null default '',
  mode text not null default 'type'
);

create index if not exists players_code_idx on players (code);
create index if not exists rooms_created_idx on rooms (created_at);
