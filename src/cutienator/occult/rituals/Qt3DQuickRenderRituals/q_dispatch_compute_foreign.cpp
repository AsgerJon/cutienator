//  Written by dev_tooling.RitualGenerator from the records of Qt3DQuickRende
//  r/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquickrender_global_p.h>
#include <Qt3DQuickRender/Qt3DQuickRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QDispatchComputeForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QDispatchComputeForeign20qt_qmlMarker_foreignEv(
    QDispatchComputeForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QDispatchComputeForeign::~QDispatchComputeForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QDispatchComputeForeignD1Ev(QDispatchComputeForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QDispatchComputeForeign::QDispatchComputeForeign()
extern "C" Q_DECL_EXPORT
QDispatchComputeForeign *ritual_ZN23QDispatchComputeForeignC1Ev() {
  return new QDispatchComputeForeign();
}

//  QDispatchComputeForeign::QDispatchComputeForeign(const
//      QDispatchComputeForeign &other)
extern "C" Q_DECL_EXPORT
QDispatchComputeForeign *ritual_ZN23QDispatchComputeForeignC1ERKS_(
    const QDispatchComputeForeign *other) {
  return new QDispatchComputeForeign(*other);
}
