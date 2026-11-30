-- Ice Swim: tabela zgłoszeń z formularza „Powiadom mnie / beta” (NIE jest uruchomiona — to propozycja do decyzji autora).
-- Użyj WŁASNEGO projektu Supabase; nie używaj tabeli ani kluczy z Cold Dip.
-- Strona wysyła POST z publicznym kluczem (publishable/anon). RLS pozwala TYLKO na INSERT — nikt nie odczyta wierszy przez API;
-- zgłoszenia czytasz w panelu Supabase (rola service/owner).
create table if not exists public.iceswim_notify (
  id         bigint generated always as identity primary key,
  created_at timestamptz not null default now(),
  email      text not null check (char_length(email) <= 254 and email ~ '^[^@\s]+@[^@\s]+\.[^@\s]+$'),
  family     text not null check (family in ('Venu','Forerunner','fenix','other')),
  want       text not null check (char_length(want) <= 20),   -- "notify", "beta" albo "notify,beta"
  model      text check (char_length(model) <= 120),
  message    text check (char_length(message) <= 2000),
  lang       text check (lang in ('pl','en')),
  utm        text check (char_length(utm) <= 300),
  page       text check (char_length(page) <= 200)
);
alter table public.iceswim_notify enable row level security;
create policy "insert only for anon" on public.iceswim_notify for insert to anon with check (true);
-- brak polityk select/update/delete => anon nie może nic odczytać ani zmienić
revoke all on public.iceswim_notify from anon;
grant insert on public.iceswim_notify to anon;
