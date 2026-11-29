//  Written by dev_tooling.RitualGenerator from the records of Qt3DQuickExtra
//  s/6.12.0/Qt3DQuickExtras/private/qt3dquick3dextrasforeign_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DQuickExtras/6.12.0/Qt3DQuickExtras/private/qt3dquickextras_global_p.h>
#include <Qt3DQuickExtras/Qt3DQuickExtras>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickExtras/6.12.0/Qt3DQuickExtras/private/qt3dquick3dextrasforeign_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QExtrudedTextMeshForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QExtrudedTextMeshForeign20qt_qmlMarker_foreignEv(
    QExtrudedTextMeshForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QExtrudedTextMeshForeign::~QExtrudedTextMeshForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QExtrudedTextMeshForeignD1Ev(
    QExtrudedTextMeshForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QExtrudedTextMeshForeign::QExtrudedTextMeshForeign()
extern "C" Q_DECL_EXPORT
QExtrudedTextMeshForeign *ritual_ZN24QExtrudedTextMeshForeignC1Ev() {
  return new QExtrudedTextMeshForeign();
}

//  QExtrudedTextMeshForeign::QExtrudedTextMeshForeign(const
//      QExtrudedTextMeshForeign &other)
extern "C" Q_DECL_EXPORT
QExtrudedTextMeshForeign *ritual_ZN24QExtrudedTextMeshForeignC1ERKS_(
    const QExtrudedTextMeshForeign *other) {
  return new QExtrudedTextMeshForeign(*other);
}
