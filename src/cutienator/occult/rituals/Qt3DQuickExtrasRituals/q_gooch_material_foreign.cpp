//  Written by dev_tooling.RitualGenerator from the records of Qt3DQuickExtra
//  s/6.12.0/Qt3DQuickExtras/private/qt3dquick3dextrasforeign_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DQuickExtras/6.12.0/Qt3DQuickExtras/private/qt3dquickextras_global_p.h>
#include <Qt3DQuickExtras/Qt3DQuickExtras>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickExtras/6.12.0/Qt3DQuickExtras/private/qt3dquick3dextrasforeign_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QGoochMaterialForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QGoochMaterialForeign20qt_qmlMarker_foreignEv(
    QGoochMaterialForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QGoochMaterialForeign::~QGoochMaterialForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QGoochMaterialForeignD1Ev(QGoochMaterialForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QGoochMaterialForeign::QGoochMaterialForeign()
extern "C" Q_DECL_EXPORT
QGoochMaterialForeign *ritual_ZN21QGoochMaterialForeignC1Ev() {
  return new QGoochMaterialForeign();
}

//  QGoochMaterialForeign::QGoochMaterialForeign(const QGoochMaterialForeign
//      &other)
extern "C" Q_DECL_EXPORT
QGoochMaterialForeign *ritual_ZN21QGoochMaterialForeignC1ERKS_(
    const QGoochMaterialForeign *other) {
  return new QGoochMaterialForeign(*other);
}
