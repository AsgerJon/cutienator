//  Written by dev_tooling.RitualGenerator from the records of Qt3DQuickExtra
//  s/6.12.0/Qt3DQuickExtras/private/qt3dquick3dextrasforeign_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DQuickExtras/6.12.0/Qt3DQuickExtras/private/qt3dquickextras_global_p.h>
#include <Qt3DQuickExtras/Qt3DQuickExtras>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickExtras/6.12.0/Qt3DQuickExtras/private/qt3dquick3dextrasforeign_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QTorusMeshForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QTorusMeshForeign20qt_qmlMarker_foreignEv(
    QTorusMeshForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QTorusMeshForeign::~QTorusMeshForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QTorusMeshForeignD1Ev(QTorusMeshForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QTorusMeshForeign::QTorusMeshForeign()
extern "C" Q_DECL_EXPORT
QTorusMeshForeign *ritual_ZN17QTorusMeshForeignC1Ev() {
  return new QTorusMeshForeign();
}

//  QTorusMeshForeign::QTorusMeshForeign(const QTorusMeshForeign &other)
extern "C" Q_DECL_EXPORT
QTorusMeshForeign *ritual_ZN17QTorusMeshForeignC1ERKS_(
    const QTorusMeshForeign *other) {
  return new QTorusMeshForeign(*other);
}
