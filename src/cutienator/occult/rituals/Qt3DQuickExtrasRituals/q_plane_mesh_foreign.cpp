//  Written by dev_tooling.RitualGenerator from the records of Qt3DQuickExtra
//  s/6.12.0/Qt3DQuickExtras/private/qt3dquick3dextrasforeign_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DQuickExtras/6.12.0/Qt3DQuickExtras/private/qt3dquickextras_global_p.h>
#include <Qt3DQuickExtras/Qt3DQuickExtras>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickExtras/6.12.0/Qt3DQuickExtras/private/qt3dquick3dextrasforeign_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QPlaneMeshForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QPlaneMeshForeign20qt_qmlMarker_foreignEv(
    QPlaneMeshForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QPlaneMeshForeign::~QPlaneMeshForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QPlaneMeshForeignD1Ev(QPlaneMeshForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QPlaneMeshForeign::QPlaneMeshForeign()
extern "C" Q_DECL_EXPORT
QPlaneMeshForeign *ritual_ZN17QPlaneMeshForeignC1Ev() {
  return new QPlaneMeshForeign();
}

//  QPlaneMeshForeign::QPlaneMeshForeign(const QPlaneMeshForeign &other)
extern "C" Q_DECL_EXPORT
QPlaneMeshForeign *ritual_ZN17QPlaneMeshForeignC1ERKS_(
    const QPlaneMeshForeign *other) {
  return new QPlaneMeshForeign(*other);
}
