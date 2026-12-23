//  Written by hand on 2026-12-22, whole, and kept by hand; see
//  bin/dev_tooling/by_hand.txt. Qt's function that belongs to no class, of
//  Qt3DExtras.
#include <Qt3DExtras/qt3dwindow.h>

//  void Qt3DExtras::setupWindowSurface(QWindow *window, Qt3DRender::API)
//      noexcept
extern "C" Q_DECL_EXPORT
void ritual_cute_setup_window_surface(QWindow *window, int api) {
  Qt3DExtras::setupWindowSurface(
      window, static_cast<Qt3DRender::API>(api));
}
