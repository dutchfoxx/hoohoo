alter table rooms add column if not exists host_viewer text;
create index if not exists rooms_host_viewer_created_idx on rooms (host_viewer, created_at);