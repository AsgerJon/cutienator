//  Written by dev_tooling.RitualGenerator from the records of Qt3DQuickAnima
//  tion/6.12.0/Qt3DQuickAnimation/private/qt3dquickanimationforeign_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DQuickAnimation/6.12.0/Qt3DQuickAnimation/private/qt3dquickanimation_global_p.h>
#include <Qt3DQuickAnimation/Qt3DQuickAnimation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickAnimation/6.12.0/Qt3DQuickAnimation/private/qt3dquickanimationforeign_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QClockForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QClockForeign20qt_qmlMarker_foreignEv(QClockForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QClockForeign::~QClockForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QClockForeignD1Ev(QClockForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QClockForeign::QClockForeign()
extern "C" Q_DECL_EXPORT
QClockForeign *ritual_ZN13QClockForeignC1Ev() {
  return new QClockForeign();
}

//  QClockForeign::QClockForeign(const QClockForeign &other)
extern "C" Q_DECL_EXPORT
QClockForeign *ritual_ZN13QClockForeignC1ERKS_(const QClockForeign *other) {
  return new QClockForeign(*other);
}
