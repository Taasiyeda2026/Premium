const ORIGIN = 'https://taasiyeda2026.github.io';
// Premium bridge page (dashboard_system). Until deployed, login remains gated by posterCloudConfig.enabled.
const BRIDGE = ORIGIN + '/dashboard_system/premium-bridge.html';

export function dashboardLogin(win = window) {
  const nonce = crypto.randomUUID();
  const url = new URL(BRIDGE);
  url.searchParams.set('state', nonce);
  url.searchParams.set('origin', win.location.origin);
  url.searchParams.set('return', win.location.pathname + win.location.search);
  const popup = win.open(url.href, 'premium-poster-dashboard-login', 'popup,width=580,height=760');
  if (!popup) return Promise.reject(new Error('popup_blocked'));
  return new Promise((resolve, reject) => {
    let settled = false;
    const finish = (error, token) => {
      if (settled) return;
      settled = true;
      win.removeEventListener('message', onMessage);
      clearInterval(closedWatch);
      clearTimeout(timer);
      try { popup.close(); } catch {}
      if (error) reject(error);
      else resolve(token);
    };
    const onMessage = (event) => {
      if (event.origin !== ORIGIN || event.source !== popup) return;
      if (event.data?.type !== 'premium:session' && event.data?.type !== 'spin-off:session') return;
      if (event.data?.state !== nonce) return;
      const token = event.data.access_token;
      if (!token) return finish(new Error('login'));
      finish(null, token);
    };
    win.addEventListener('message', onMessage);
    const closedWatch = setInterval(() => {
      if (popup.closed) finish(new Error('popup_closed'));
    }, 400);
    const timer = setTimeout(() => finish(new Error('popup_timeout')), 120000);
  });
}
