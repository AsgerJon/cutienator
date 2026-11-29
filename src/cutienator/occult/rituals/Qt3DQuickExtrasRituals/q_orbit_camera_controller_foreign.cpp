//  Written by dev_tooling.RitualGenerator from the records of Qt3DQuickExtra
//  s/6.12.0/Qt3DQuickExtras/private/qt3dquick3dextrasforeign_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DQuickExtras/6.12.0/Qt3DQuickExtras/private/qt3dquickextras_global_p.h>
#include <Qt3DQuickExtras/Qt3DQuickExtras>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickExtras/6.12.0/Qt3DQuickExtras/private/qt3dquick3dextrasforeign_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QOrbitCameraControllerForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QOrbitCameraControllerForeign20qt_qmlMarker_foreignEv(
    QOrbitCameraControllerForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QOrbitCameraControllerForeign::~QOrbitCameraControllerForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QOrbitCameraControllerForeignD1Ev(
    QOrbitCameraControllerForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QOrbitCameraControllerForeign::QOrbitCameraControllerForeign()
extern "C" Q_DECL_EXPORT
QOrbitCameraControllerForeign *ritual_ZN29QOrbitCameraControllerForeignC1Ev() {
  return new QOrbitCameraControllerForeign();
}

//  QOrbitCameraControllerForeign::QOrbitCameraControllerForeign(const
//      QOrbitCameraControllerForeign &other)
extern "C" Q_DECL_EXPORT
QOrbitCameraControllerForeign *ritual_ZN29QOrbitCameraControllerForeignC1ERKS_(
    const QOrbitCameraControllerForeign *other) {
  return new QOrbitCameraControllerForeign(*other);
}
