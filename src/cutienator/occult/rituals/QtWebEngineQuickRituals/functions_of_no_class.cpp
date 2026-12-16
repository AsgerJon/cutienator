//  Written by hand on 2026-12-16, whole, and kept by hand; see
//  bin/dev_tooling/by_hand.txt. Qt's functions that belong to no class, of
//  QtWebEngineQuick: one ritual for each form.
#include <QtWebEngineQuick/qtwebenginequickglobal.h>

//  void QtWebEngineQuick::initialize()
#if QT_DEPRECATED_SINCE(6, 12)
extern "C" Q_DECL_EXPORT
void ritual_cute_web_engine_quick_initialize() {
  QT_IGNORE_DEPRECATIONS(QtWebEngineQuick::initialize();)
}
#endif  // QT_DEPRECATED_SINCE(6, 12)
