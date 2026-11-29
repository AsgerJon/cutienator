//  Written by dev_tooling.RitualGenerator from the records of Qt3DQuickRende
//  r/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquickrender_global_p.h>
#include <Qt3DQuickRender/Qt3DQuickRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickRender/6.12.0/Qt3DQuickRender/private/qt3dquick3drenderforeign_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QObjectPickerForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QObjectPickerForeign20qt_qmlMarker_foreignEv(
    QObjectPickerForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QObjectPickerForeign::~QObjectPickerForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QObjectPickerForeignD1Ev(QObjectPickerForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QObjectPickerForeign::QObjectPickerForeign()
extern "C" Q_DECL_EXPORT
QObjectPickerForeign *ritual_ZN20QObjectPickerForeignC1Ev() {
  return new QObjectPickerForeign();
}

//  QObjectPickerForeign::QObjectPickerForeign(const QObjectPickerForeign
//      &other)
extern "C" Q_DECL_EXPORT
QObjectPickerForeign *ritual_ZN20QObjectPickerForeignC1ERKS_(
    const QObjectPickerForeign *other) {
  return new QObjectPickerForeign(*other);
}
