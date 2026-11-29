//  Written by dev_tooling.RitualGenerator from the records of Qt3DQuickExtra
//  s/6.12.0/Qt3DQuickExtras/private/qt3dquick3dextrasforeign_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DQuickExtras/6.12.0/Qt3DQuickExtras/private/qt3dquickextras_global_p.h>
#include <Qt3DQuickExtras/Qt3DQuickExtras>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickExtras/6.12.0/Qt3DQuickExtras/private/qt3dquick3dextrasforeign_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QText2DEntityForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QText2DEntityForeign20qt_qmlMarker_foreignEv(
    QText2DEntityForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QText2DEntityForeign::~QText2DEntityForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QText2DEntityForeignD1Ev(QText2DEntityForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QText2DEntityForeign::QText2DEntityForeign()
extern "C" Q_DECL_EXPORT
QText2DEntityForeign *ritual_ZN20QText2DEntityForeignC1Ev() {
  return new QText2DEntityForeign();
}

//  QText2DEntityForeign::QText2DEntityForeign(const QText2DEntityForeign
//      &other)
extern "C" Q_DECL_EXPORT
QText2DEntityForeign *ritual_ZN20QText2DEntityForeignC1ERKS_(
    const QText2DEntityForeign *other) {
  return new QText2DEntityForeign(*other);
}
