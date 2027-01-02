(function () {
  var btn = document.getElementById('aboutBtn');
  var dlg = document.getElementById('aboutDlg');
  var closeBtn = document.getElementById('aboutClose');
  if (!btn || !dlg) return;
  btn.addEventListener('click', function () {
    if (typeof dlg.showModal === 'function') dlg.showModal();
  });
  if (closeBtn) {
    closeBtn.addEventListener('click', function () { dlg.close(); });
  }
  dlg.addEventListener('click', function (e) {
    if (e.target !== dlg) return;
    if (e.clientX === 0 && e.clientY === 0) return;
    var rect = dlg.getBoundingClientRect();
    if (e.clientX < rect.left || e.clientX > rect.right || e.clientY < rect.top || e.clientY > rect.bottom) {
      dlg.close();
    }
  });
})();
