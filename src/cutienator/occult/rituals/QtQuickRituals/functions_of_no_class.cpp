//  Written by hand on 2026-12-16, whole, and kept by hand; see
//  bin/dev_tooling/by_hand.txt. Qt's functions that belong to no class, of
//  QtQuick: one ritual for each form.
#include <QtQuick/qquickopenglutils.h>

//  void QQuickOpenGLUtils::resetOpenGLState()
#if QT_CONFIG(opengl)
extern "C" Q_DECL_EXPORT
void ritual_cute_reset_open_gl_state() {
  QQuickOpenGLUtils::resetOpenGLState();
}
#endif
