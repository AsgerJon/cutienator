//  Written by dev_tooling.RitualGenerator from the records of Qt3DQuickExtra
//  s/6.12.0/Qt3DQuickExtras/private/qt3dquick3dextrasforeign_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DQuickExtras/6.12.0/Qt3DQuickExtras/private/qt3dquickextras_global_p.h>
#include <Qt3DQuickExtras/Qt3DQuickExtras>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickExtras/6.12.0/Qt3DQuickExtras/private/qt3dquick3dextrasforeign_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QTorusGeometryForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QTorusGeometryForeign20qt_qmlMarker_foreignEv(
    QTorusGeometryForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QTorusGeometryForeign::~QTorusGeometryForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QTorusGeometryForeignD1Ev(QTorusGeometryForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QTorusGeometryForeign::QTorusGeometryForeign()
extern "C" Q_DECL_EXPORT
QTorusGeometryForeign *ritual_ZN21QTorusGeometryForeignC1Ev() {
  return new QTorusGeometryForeign();
}

//  QTorusGeometryForeign::QTorusGeometryForeign(const QTorusGeometryForeign
//      &other)
extern "C" Q_DECL_EXPORT
QTorusGeometryForeign *ritual_ZN21QTorusGeometryForeignC1ERKS_(
    const QTorusGeometryForeign *other) {
  return new QTorusGeometryForeign(*other);
}
