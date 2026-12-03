/* ---------------------------------------------------------------------------
   Public runtime configuration.

   These two values are SAFE TO PUBLISH. The "publishable" (anon) key is the
   browser-side key by design: it identifies the project and nothing else.
   Every table is guarded by Row Level Security, so this key on its own can
   only ever read or write the signed-in student's own rows.

   NEVER put a service-role / secret key in this file, in index.html, or
   anywhere that reaches a browser. Service keys bypass RLS entirely.

   While the placeholders are still here the app runs in "local only" mode:
   guests get their capped trial, the sign-in screen explains that accounts
   are not switched on yet, and nothing is sent to any server.
   --------------------------------------------------------------------------- */
window.ORBIT_CONFIG = {
  supabaseUrl: '__SUPABASE_URL__',
  supabaseKey: '__SUPABASE_PUBLISHABLE_KEY__',
  // The official address of the site, used for the canonical link, the social
  // preview tags and the sitemap. Orbit is served from two places (Vercel and
  // GitHub Pages); without this the two copies look like duplicate content and
  // search engines have to guess which one is real. Vercel is the canonical
  // host; see vercel.json for the redirect that sends the Pages copy here.
  canonicalUrl: 'https://ipmatorbit1.vercel.app/',
  // Shown in the footer and on the legal pages. Change if you register a
  // different trading name or need a different contact address.
  legal: {
    productName: 'Orbit',
    contactEmail: 'orbit.ipmat@gmail.com',
    jurisdiction: 'India'
  },
  // An optional "say thanks" tip, offered in the profile and by one quiet link
  // in the footer. Nothing is owed and nothing is required; with `upiId` empty
  // the whole feature removes itself from the page.
  support: {
    upiId: '9981594647@fam',
    payeeName: 'Orbit',
    note: 'Thanks for the resources',
    // The number the UPI ID belongs to. Paytm and PhonePe offer "Pay via
    // Mobile Number" precisely when a link-opened payment is refused by their
    // risk policy, so showing the same number gives the student the route the
    // app is asking them to take. Shown as given, copied as digits only.
    payeeMobile: '9981594647'
  }
};
