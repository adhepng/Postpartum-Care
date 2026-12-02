// ============================================================
// POSTPARTUM CARE — ROUTE GUARD (loaded early in <head>)
// ============================================================
(function () {
  var PUBLIC_PAGES = ['login.html', 'register.html'];
  var ADMIN_PAGES = ['admin.html'];
  var page = window.location.pathname.split('/').pop() || 'index.html';
  var isPublic = PUBLIC_PAGES.indexOf(page) !== -1;
  var isAdminPage = ADMIN_PAGES.indexOf(page) !== -1;
  var user = null;

  try {
    user = JSON.parse(localStorage.getItem('postpartumAuthUser'));
  } catch (e) {
    user = null;
  }

  if (!user && !isPublic) {
    window.location.replace('login.html');
    return;
  }

  if (user && isPublic) {
    window.location.replace(user.role === 'admin' ? 'admin.html' : 'index.html');
    return;
  }

  if (isAdminPage && (!user || user.role !== 'admin')) {
    window.location.replace(user ? 'index.html' : 'login.html');
  }
})();
