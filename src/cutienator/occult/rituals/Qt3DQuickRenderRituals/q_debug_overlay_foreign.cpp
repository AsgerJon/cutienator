//  Written by dev_tooling.RitualGenerator from the records of Qt3DQuickRende
//  r/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquickrender_global_p.h>
#include <Qt3DQuickRender/Qt3DQuickRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QDebugOverlayForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QDebugOverlayForeign20qt_qmlMarker_foreignEv(
    QDebugOverlayForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QDebugOverlayForeign::~QDebugOverlayForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QDebugOverlayForeignD1Ev(QDebugOverlayForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QDebugOverlayForeign::QDebugOverlayForeign()
extern "C" Q_DECL_EXPORT
QDebugOverlayForeign *ritual_ZN20QDebugOverlayForeignC1Ev() {
  return new QDebugOverlayForeign();
}

//  QDebugOverlayForeign::QDebugOverlayForeign(const QDebugOverlayForeign
//      &other)
extern "C" Q_DECL_EXPORT
QDebugOverlayForeign *ritual_ZN20QDebugOverlayForeignC1ERKS_(
    const QDebugOverlayForeign *other) {
  return new QDebugOverlayForeign(*other);
}
