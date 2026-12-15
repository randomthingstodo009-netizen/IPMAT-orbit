// Run the actual migration and quota/deletion functions in a local Postgres WASM.
const { PGlite } = require('@electric-sql/pglite');
const fs = require('node:fs');
const assert = require('node:assert/strict');
(async () => {
  const db = new PGlite();
  try {
    await db.exec('create role anon; create role authenticated; create role service_role; create schema auth; create table auth.users(id uuid primary key);');
    await db.exec(fs.readFileSync('supabase/migrations/0004_private_files.sql', 'utf8'));
    const u = 'aaaaaaaa-aaaa-4aaa-aaaa-aaaaaaaaaaaa';
    await db.query('insert into auth.users values ($1)', [u]);
    const reserve = async (key, size) => (await db.query('select public.orbit_reserve_private_file($1,$2,$3) as ok', [u, key, size])).rows[0].ok;
    assert.equal(await reserve(u + '/bad', 3145729), false);
    assert.equal(await reserve('bbbbbbbb-bbbb-4bbb-bbbb-bbbbbbbbbbbb/not-owned', 1), false);
    for (let i = 0; i < 10; i++) assert.equal(await reserve(u + '/' + i, 3145728), true);
    assert.equal(await reserve(u + '/overflow', 1), false, '30 MiB quota');
    await db.query('select public.orbit_release_private_file($1,$2)', [u, u + '/0']);
    assert.equal(await reserve(u + '/new', 1), true);
    await db.query('select public.orbit_set_private_file_state($1,$2,$3)', [u, u + '/new', 'stored']);
    await db.query('select public.orbit_set_private_file_state($1,$2,$3)', [u, u + '/new', 'deleting']);
    const snap = (await db.query('select updated_at from public.orbit_private_file_reservations where file_key=$1', [u + '/new'])).rows[0].updated_at;
    await db.query('select public.orbit_reconcile_private_file($1,$2,$3,$4)', [u, u + '/new', snap, false]);
    assert.equal((await db.query('select count(*)::int as n from public.orbit_private_file_reservations where file_key=$1', [u + '/new'])).rows[0].n, 0);
    await db.exec('delete from public.orbit_private_file_reservations');
    for (let i = 0; i < 25; i++) assert.equal(await reserve(u + '/tiny' + i, 1), true);
    assert.equal(await reserve(u + '/too-many', 1), false, '25 file quota');
    await db.query('delete from auth.users where id=$1', [u]);
    assert.equal((await db.query('select count(*)::int as n from public.orbit_private_file_deletions where user_id=$1', [u])).rows[0].n, 1);
    assert.equal(await reserve(u + '/after', 1), false);
    await db.query('select public.orbit_finish_private_file_deletion($1)', [u]);
    assert.equal((await db.query('select count(*)::int as n from public.orbit_private_file_reservations where user_id=$1', [u])).rows[0].n, 0);
    assert.equal((await db.query('select count(*)::int as n from public.orbit_private_file_deletions where user_id=$1', [u])).rows[0].n, 0);
    console.log('Private files DB: limits, ownership, reconciliation and deletion outbox passed.');
  } finally { await db.close(); }
})().catch((e) => { console.error(e); process.exitCode = 1; });
