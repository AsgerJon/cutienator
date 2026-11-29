//  Written by dev_tooling.RitualGenerator from the records of Qt3DQuickRende
//  r/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquickrender_global_p.h>
#include <Qt3DQuickRender/Qt3DQuickRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QTexture1DForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QTexture1DForeign20qt_qmlMarker_foreignEv(
    QTexture1DForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  void QTexture1DForeign::qt_qmlMarker_extended()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QTexture1DForeign21qt_qmlMarker_extendedEv(
    QTexture1DForeign *self) {
  self->qt_qmlMarker_extended();
}

//  QTexture1DForeign::~QTexture1DForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QTexture1DForeignD1Ev(QTexture1DForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QTexture1DForeign::QTexture1DForeign()
extern "C" Q_DECL_EXPORT
QTexture1DForeign *ritual_ZN17QTexture1DForeignC1Ev() {
  return new QTexture1DForeign();
}

//  QTexture1DForeign::QTexture1DForeign(const QTexture1DForeign &other)
extern "C" Q_DECL_EXPORT
QTexture1DForeign *ritual_ZN17QTexture1DForeignC1ERKS_(
    const QTexture1DForeign *other) {
  return new QTexture1DForeign(*other);
}
