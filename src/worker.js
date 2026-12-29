// Crew Wear Custom — main US site on crewwearcustom.com, Dutch site on nl.crewwearcustom.com.
// The Dutch pages live in public/nl/ and are served at the root of the nl subdomain.
// Main site behaviour is unchanged.
const MAIN = 'crewwearcustom.com';
const NL = 'nl.' + MAIN;

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    const host = url.hostname;

    if (host.endsWith('.workers.dev') || host === 'www.' + MAIN) {
      url.protocol = 'https:';
      url.hostname = MAIN;
      url.port = '';
      return Response.redirect(url.toString(), 301);
    }

    if (host === NL) {
      // Shared assets stay at their main-site paths; everything else maps into /nl/.
      const shared = url.pathname.startsWith('/img/') || url.pathname === '/favicon.svg';
      if (!shared && !url.pathname.startsWith('/nl/')) {
        url.pathname = '/nl' + (url.pathname === '/' ? '/index.html' : url.pathname);
        if (!/\.[a-z0-9]+$/i.test(url.pathname)) url.pathname += '.html';
        const res = await env.ASSETS.fetch(new Request(url.toString(), request));
        if (res.status >= 300 && res.status < 400 && res.headers.get('location')) {
          const loc = new URL(res.headers.get('location'), url);
          return env.ASSETS.fetch(new Request(loc.toString(), request));
        }
        return res;
      }
    }

    return env.ASSETS.fetch(request);
  },
};
