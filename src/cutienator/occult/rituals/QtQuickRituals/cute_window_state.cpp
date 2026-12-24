//  Written by hand on 2026-12-24, whole, and kept by hand (the ledger's
//  P271): whether a QQuickWindow can be grabbed.
//
//  'close' and 'destroy' take the swap chain of a window that was shown away,
//  and Qt keeps the rest of what it draws by. 'grabWindow' then goes on to
//  draw a frame with no swap chain and ends the program, unless a
//  QQuickRenderControl draws the window, or a backend without a QRhi does.
#include <QtQuick/qquickwindow.h>
#include <QtQuick/private/qquickwindow_p.h>

extern "C" Q_DECL_EXPORT
bool ritual_cute_quick_window_can_grab(QQuickWindow *window) {
  const QQuickWindowPrivate *held = QQuickWindowPrivate::get(window);
  if (held->renderControl || !window->isSceneGraphInitialized())
    return true;
  return !window->rhi() || window->swapChain();
}
