//  Written by dev_tooling.RitualGenerator from the records of Qt3DQuickRende
//  r/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquickrender_global_p.h>
#include <Qt3DQuickRender/Qt3DQuickRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QNoPickingForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QNoPickingForeign20qt_qmlMarker_foreignEv(
    QNoPickingForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QNoPickingForeign::~QNoPickingForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QNoPickingForeignD1Ev(QNoPickingForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QNoPickingForeign::QNoPickingForeign()
extern "C" Q_DECL_EXPORT
QNoPickingForeign *ritual_ZN17QNoPickingForeignC1Ev() {
  return new QNoPickingForeign();
}

//  QNoPickingForeign::QNoPickingForeign(const QNoPickingForeign &other)
extern "C" Q_DECL_EXPORT
QNoPickingForeign *ritual_ZN17QNoPickingForeignC1ERKS_(
    const QNoPickingForeign *other) {
  return new QNoPickingForeign(*other);
}
