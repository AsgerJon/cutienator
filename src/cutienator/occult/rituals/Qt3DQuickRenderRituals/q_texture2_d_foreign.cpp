//  Written by dev_tooling.RitualGenerator from the records of Qt3DQuickRende
//  r/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquickrender_global_p.h>
#include <Qt3DQuickRender/Qt3DQuickRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QTexture2DForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QTexture2DForeign20qt_qmlMarker_foreignEv(
    QTexture2DForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  void QTexture2DForeign::qt_qmlMarker_extended()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QTexture2DForeign21qt_qmlMarker_extendedEv(
    QTexture2DForeign *self) {
  self->qt_qmlMarker_extended();
}

//  QTexture2DForeign::~QTexture2DForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QTexture2DForeignD1Ev(QTexture2DForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QTexture2DForeign::QTexture2DForeign()
extern "C" Q_DECL_EXPORT
QTexture2DForeign *ritual_ZN17QTexture2DForeignC1Ev() {
  return new QTexture2DForeign();
}

//  QTexture2DForeign::QTexture2DForeign(const QTexture2DForeign &other)
extern "C" Q_DECL_EXPORT
QTexture2DForeign *ritual_ZN17QTexture2DForeignC1ERKS_(
    const QTexture2DForeign *other) {
  return new QTexture2DForeign(*other);
}
