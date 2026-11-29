//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DQuickLogic/6.12.0/Qt3DQuickLogic/private/qt3dquick3dlogicforeign_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <Qt3DQuickLogic/Qt3DQuickLogic>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickLogic/6.12.0/Qt3DQuickLogic/private/qt3dquick3dlogicforeign_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QFrameActionForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QFrameActionForeign20qt_qmlMarker_foreignEv(
    QFrameActionForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QFrameActionForeign::~QFrameActionForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QFrameActionForeignD1Ev(QFrameActionForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QFrameActionForeign::QFrameActionForeign()
extern "C" Q_DECL_EXPORT
QFrameActionForeign *ritual_ZN19QFrameActionForeignC1Ev() {
  return new QFrameActionForeign();
}

//  QFrameActionForeign::QFrameActionForeign(const QFrameActionForeign
//      &other)
extern "C" Q_DECL_EXPORT
QFrameActionForeign *ritual_ZN19QFrameActionForeignC1ERKS_(
    const QFrameActionForeign *other) {
  return new QFrameActionForeign(*other);
}
