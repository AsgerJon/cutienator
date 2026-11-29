//  Written by dev_tooling.RitualGenerator from the records of Qt3DQuickRende
//  r/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquickrender_global_p.h>
#include <Qt3DQuickRender/Qt3DQuickRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QFrustumCullingForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QFrustumCullingForeign20qt_qmlMarker_foreignEv(
    QFrustumCullingForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QFrustumCullingForeign::~QFrustumCullingForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QFrustumCullingForeignD1Ev(QFrustumCullingForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QFrustumCullingForeign::QFrustumCullingForeign()
extern "C" Q_DECL_EXPORT
QFrustumCullingForeign *ritual_ZN22QFrustumCullingForeignC1Ev() {
  return new QFrustumCullingForeign();
}

//  QFrustumCullingForeign::QFrustumCullingForeign(const
//      QFrustumCullingForeign &other)
extern "C" Q_DECL_EXPORT
QFrustumCullingForeign *ritual_ZN22QFrustumCullingForeignC1ERKS_(
    const QFrustumCullingForeign *other) {
  return new QFrustumCullingForeign(*other);
}
