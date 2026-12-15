# Orbit website content on B2

Existing Orbit content remains in the Vercel deployment. New, explicitly
published resources can be stored in the separate private B2 website bucket;
this is independent of the private student-file bucket and credentials. Vercel
still hosts the website, and deployment storage may continue growing as builds
and retained deployments accumulate. No automatic 9 GB switch exists.

## What this implements

The `site-publish` function accepts validated JSON, PDF, PNG and JPEG files
(up to 3 MiB) from a trusted operator with the dedicated Vault token. It stores
assets under a SHA-256-addressed name. It is not a browser upload interface;
never expose the token to students. The B2 key is restricted to the website
bucket and is stored in Supabase Vault. `site-content` serves only assets
explicitly registered in `orbit_site_catalog`, with a 120-per-minute global
uncached-fetch budget. Monitor B2/Supabase usage and availability; this budget
is not a complete abuse-prevention or cost-control solution.

The website's **New resources** section appears only when the catalog contains
published entries. PDFs and images open separately. JSON resources may contain
`body` and `questions` (each question can contain `question`, `options` and
`explanation`); the page renders them as text. This is a resource viewer, **not**
the existing timed mock/practice engine. Adding B2 mocks to that engine would
require additional integration and testing. If the catalog is empty or offline,
the extra section is hidden and existing content remains available.

## Publishing workflow

1. Use the trusted `site-publish` function with the `orbit_site_publisher_token`
   stored in Supabase Vault; its response contains the asset name. Never put
   the Vault token, service-role key or B2 credentials in the browser, Git or
   chat. The service role is the only role allowed to verify this token.
2. Review the content. A trusted operator must insert the returned asset name,
   title and description into `public.orbit_site_catalog`. Anonymous and
   ordinary authenticated accounts have read-only access to this catalog.
   An upload alone does **not** publish it on the website.
3. Reload Orbit and verify the new resource and its contents. To unlist an item,
   remove its catalog row. Previously fetched immutable content can remain in
   browser/CDN caches for up to one year, so **never publish private content**.

The standalone `tools/b2_site_publish.py` is an alternative uploader requiring
separately supplied environment credentials; it cannot automatically retrieve
Vault secrets. It validates file formats and bucket separation but also requires
catalog registration. It supports files up to 20 MiB, while the deployed
`site-publish` function has the lower 3 MiB limit.

## Checks and limitations

```
python3 -m unittest discover -s tools -p test_b2_site_publish.py -v
node tools/site_publish_probe.cjs
node tools/site_content_probe.cjs
node tools/site_resources_probe.cjs
python3 build.py
```

The unit tests mock B2. Live publishing, catalog access and content download
must also be tested against the intended deployment. Direct browser access to
B2 remains disabled; the catalogued-content proxy retrieves from the private
site bucket. The existing student-file bucket must never be made public or
reused for site assets. Backblaze and Supabase traffic may incur costs.
