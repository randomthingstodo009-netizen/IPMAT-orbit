const {PGlite} = require('@electric-sql/pglite'), fs=require('node:fs'), assert=require('node:assert/strict');
(async()=>{const db=new PGlite();try{
 await db.exec('create role anon; create role authenticated; create role service_role;');
 for(const f of ['0010_site_catalog.sql','0011_site_mock_catalog.sql','0012_site_learning.sql']) await db.exec(fs.readFileSync('supabase/migrations/'+f,'utf8'));
 const name=n=>'site-assets/sha256-'+String(n).padStart(64,'0')+'.json';
 const add=(day,n)=>db.query("insert into public.orbit_site_catalog(asset,title,kind,metadata) values ($1,'test','daily',jsonb_build_object('day',$2::int))",[name(n),day]);
 await assert.rejects(add(62,2));await add(61,1);await assert.rejects(add(61,2));await add(62,2);
 await assert.rejects(db.query("update public.orbit_site_catalog set metadata = '{\"day\":63}' where asset=$1",[name(1)]));
 await db.query('delete from public.orbit_site_catalog where asset=$1',[name(1)]);
 await assert.rejects(add(61,3)); await add(61,1);
 await db.exec('set role anon');
 await assert.rejects(db.query('delete from public.orbit_daily_registry where day=61'));
 assert.equal((await db.query('select count(*)::int n from public.orbit_daily_registry')).rows[0].n,2);
 console.log('B2 Daily DB: sequential immutable day reservations and public read-only access passed.');
 }finally{await db.close()}})().catch(e=>{console.error(e);process.exitCode=1});
