//  Written by dev_tooling.RitualGenerator from the records of Qt3DQuickRende
//  r/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquickrender_global_p.h>
#include <Qt3DQuickRender/Qt3DQuickRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QCameraLensForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QCameraLensForeign20qt_qmlMarker_foreignEv(
    QCameraLensForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QCameraLensForeign::~QCameraLensForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QCameraLensForeignD1Ev(QCameraLensForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QCameraLensForeign::QCameraLensForeign()
extern "C" Q_DECL_EXPORT
QCameraLensForeign *ritual_ZN18QCameraLensForeignC1Ev() {
  return new QCameraLensForeign();
}

//  QCameraLensForeign::QCameraLensForeign(const QCameraLensForeign &other)
extern "C" Q_DECL_EXPORT
QCameraLensForeign *ritual_ZN18QCameraLensForeignC1ERKS_(
    const QCameraLensForeign *other) {
  return new QCameraLensForeign(*other);
}
