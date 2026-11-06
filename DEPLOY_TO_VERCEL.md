# Put Orbit live on Vercel (static site)

This build is a self-contained static app. It does not currently use Supabase, so no Supabase URL/key or database setup is needed just to publish it.

## One-time setup

1. Download and extract `orbit-live-site.zip`.
2. On GitHub, create a repository (for example, `orbit-ipmat`). Choose **Private** if you want the source kept private.
3. In the new repository, choose **Add file → Upload files**. Upload `index.html` from the extracted folder and commit it to the `main` branch.
4. In Vercel, choose **Add New → Project**, connect GitHub if prompted, and import that repository.
5. For the project settings, choose **Other** / static site. Leave build and install commands empty; the published `index.html` is already built. Deploy.
6. Open the resulting `https://<project-name>.vercel.app` address in Chrome. In Chrome, use **Add to Home screen** if you want an app-like shortcut.

## Updating the live app later

A change made in this Arena workspace does not automatically sync to GitHub or Vercel. After we update Orbit here, download the new `index.html`, replace the file in the GitHub repository, and commit the change. Vercel will automatically build a new deployment from that commit; the same Vercel URL will then serve the new version. If Chrome shows an old version, refresh or clear that site's cache.

## Supabase

Supabase is optional for this current build. Add it only if you want backend features such as accounts, shared progress across devices, or cloud-saved results. Do not put a Supabase secret/service-role key in a browser app; browser code must only use a publishable/anon key with Row Level Security configured.
