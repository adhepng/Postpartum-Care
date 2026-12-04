// ============================================================
// POSTPARTUM CARE — ROUTE GUARD (loaded early in <head>)
// ============================================================
(function () {
  var PUBLIC_PAGES = ['index.html', 'login.html', 'register.html'];
  var AUTH_PAGES = ['login.html', 'register.html'];
  var ADMIN_PAGES = ['admin.html'];
  var PRO_PAGES = ['tenaga-medis.html'];
  var IBU_HOME = 'beranda.html';
  var page = window.location.pathname.split('/').pop() || 'index.html';
  var isPublic = PUBLIC_PAGES.indexOf(page) !== -1;
  var isAdminPage = ADMIN_PAGES.indexOf(page) !== -1;
  var isProPage = PRO_PAGES.indexOf(page) !== -1;
  var user = null;

  try {
    user = JSON.parse(localStorage.getItem('postpartumAuthUser'));
  } catch (e) {
    user = null;
  }

  // Landing (index.html) tetap bisa dibuka meski sudah login.
  // Hanya halaman login/register yang mengalihkan ke dashboard.
  if (user && AUTH_PAGES.indexOf(page) !== -1) {
    window.location.replace(
      user.role === 'admin' ? 'admin.html' : user.role === 'pro' ? 'tenaga-medis.html' : IBU_HOME
    );
    return;
  }

  if (!user && !isPublic) {
    window.location.replace('login.html');
    return;
  }

  if (isAdminPage && user.role !== 'admin') {
    window.location.replace(user.role === 'pro' ? 'tenaga-medis.html' : IBU_HOME);
    return;
  }

  if (isProPage && user.role !== 'pro') {
    window.location.replace(user.role === 'admin' ? 'admin.html' : IBU_HOME);
    return;
  }

  if (page === 'profile.html' && user.role === 'pro') {
    window.location.replace('tenaga-medis.html?tab=profil');
  }
})();
