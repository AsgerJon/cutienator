//  Written by dev_tooling.RitualGenerator from the records of Qt3DQuickRende
//  r/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquickrender_global_p.h>
#include <Qt3DQuickRender/Qt3DQuickRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QTexture3DForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QTexture3DForeign20qt_qmlMarker_foreignEv(
    QTexture3DForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  void QTexture3DForeign::qt_qmlMarker_extended()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QTexture3DForeign21qt_qmlMarker_extendedEv(
    QTexture3DForeign *self) {
  self->qt_qmlMarker_extended();
}

//  QTexture3DForeign::~QTexture3DForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QTexture3DForeignD1Ev(QTexture3DForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QTexture3DForeign::QTexture3DForeign()
extern "C" Q_DECL_EXPORT
QTexture3DForeign *ritual_ZN17QTexture3DForeignC1Ev() {
  return new QTexture3DForeign();
}

//  QTexture3DForeign::QTexture3DForeign(const QTexture3DForeign &other)
extern "C" Q_DECL_EXPORT
QTexture3DForeign *ritual_ZN17QTexture3DForeignC1ERKS_(
    const QTexture3DForeign *other) {
  return new QTexture3DForeign(*other);
}
