//  Written by dev_tooling.RitualGenerator from the records of Qt3DQuickRende
//  r/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquickrender_global_p.h>
#include <Qt3DQuickRender/Qt3DQuickRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QProximityFilterForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QProximityFilterForeign20qt_qmlMarker_foreignEv(
    QProximityFilterForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QProximityFilterForeign::~QProximityFilterForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QProximityFilterForeignD1Ev(QProximityFilterForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QProximityFilterForeign::QProximityFilterForeign()
extern "C" Q_DECL_EXPORT
QProximityFilterForeign *ritual_ZN23QProximityFilterForeignC1Ev() {
  return new QProximityFilterForeign();
}

//  QProximityFilterForeign::QProximityFilterForeign(const
//      QProximityFilterForeign &other)
extern "C" Q_DECL_EXPORT
QProximityFilterForeign *ritual_ZN23QProximityFilterForeignC1ERKS_(
    const QProximityFilterForeign *other) {
  return new QProximityFilterForeign(*other);
}
