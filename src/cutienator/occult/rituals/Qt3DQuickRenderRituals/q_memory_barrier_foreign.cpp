//  Written by dev_tooling.RitualGenerator from the records of Qt3DQuickRende
//  r/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquickrender_global_p.h>
#include <Qt3DQuickRender/Qt3DQuickRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QMemoryBarrierForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QMemoryBarrierForeign20qt_qmlMarker_foreignEv(
    QMemoryBarrierForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  void QMemoryBarrierForeign::qt_qmlMarker_extended()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QMemoryBarrierForeign21qt_qmlMarker_extendedEv(
    QMemoryBarrierForeign *self) {
  self->qt_qmlMarker_extended();
}

//  QMemoryBarrierForeign::~QMemoryBarrierForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QMemoryBarrierForeignD1Ev(QMemoryBarrierForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QMemoryBarrierForeign::QMemoryBarrierForeign()
extern "C" Q_DECL_EXPORT
QMemoryBarrierForeign *ritual_ZN21QMemoryBarrierForeignC1Ev() {
  return new QMemoryBarrierForeign();
}

//  QMemoryBarrierForeign::QMemoryBarrierForeign(const QMemoryBarrierForeign
//      &other)
extern "C" Q_DECL_EXPORT
QMemoryBarrierForeign *ritual_ZN21QMemoryBarrierForeignC1ERKS_(
    const QMemoryBarrierForeign *other) {
  return new QMemoryBarrierForeign(*other);
}
