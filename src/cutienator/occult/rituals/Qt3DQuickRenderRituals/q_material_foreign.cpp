//  Written by dev_tooling.RitualGenerator from the records of Qt3DQuickRende
//  r/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquickrender_global_p.h>
#include <Qt3DQuickRender/Qt3DQuickRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QMaterialForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QMaterialForeign20qt_qmlMarker_foreignEv(
    QMaterialForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  void QMaterialForeign::qt_qmlMarker_extended()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QMaterialForeign21qt_qmlMarker_extendedEv(
    QMaterialForeign *self) {
  self->qt_qmlMarker_extended();
}

//  QMaterialForeign::~QMaterialForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QMaterialForeignD1Ev(QMaterialForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QMaterialForeign::QMaterialForeign()
extern "C" Q_DECL_EXPORT
QMaterialForeign *ritual_ZN16QMaterialForeignC1Ev() {
  return new QMaterialForeign();
}

//  QMaterialForeign::QMaterialForeign(const QMaterialForeign &other)
extern "C" Q_DECL_EXPORT
QMaterialForeign *ritual_ZN16QMaterialForeignC1ERKS_(
    const QMaterialForeign *other) {
  return new QMaterialForeign(*other);
}
