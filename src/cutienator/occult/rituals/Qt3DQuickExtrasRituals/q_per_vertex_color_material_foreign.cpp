//  Written by dev_tooling.RitualGenerator from the records of Qt3DQuickExtra
//  s/6.12.0/Qt3DQuickExtras/private/qt3dquick3dextrasforeign_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DQuickExtras/6.12.0/Qt3DQuickExtras/private/qt3dquickextras_global_p.h>
#include <Qt3DQuickExtras/Qt3DQuickExtras>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickExtras/6.12.0/Qt3DQuickExtras/private/qt3dquick3dextrasforeign_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QPerVertexColorMaterialForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QPerVertexColorMaterialForeign20qt_qmlMarker_foreignEv(
    QPerVertexColorMaterialForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QPerVertexColorMaterialForeign::~QPerVertexColorMaterialForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QPerVertexColorMaterialForeignD1Ev(
    QPerVertexColorMaterialForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QPerVertexColorMaterialForeign::QPerVertexColorMaterialForeign()
extern "C" Q_DECL_EXPORT
QPerVertexColorMaterialForeign *ritual_ZN30QPerVertexColorMaterialForeignC1Ev() {
  return new QPerVertexColorMaterialForeign();
}

//  QPerVertexColorMaterialForeign::QPerVertexColorMaterialForeign(const
//      QPerVertexColorMaterialForeign &other)
extern "C" Q_DECL_EXPORT
QPerVertexColorMaterialForeign *ritual_ZN30QPerVertexColorMaterialForeignC1ERKS_(
    const QPerVertexColorMaterialForeign *other) {
  return new QPerVertexColorMaterialForeign(*other);
}
