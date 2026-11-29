//  Written by dev_tooling.RitualGenerator from the records of Qt3DQuickAnima
//  tion/6.12.0/Qt3DQuickAnimation/private/qt3dquickanimationforeign_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DQuickAnimation/6.12.0/Qt3DQuickAnimation/private/qt3dquickanimation_global_p.h>
#include <Qt3DQuickAnimation/Qt3DQuickAnimation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickAnimation/6.12.0/Qt3DQuickAnimation/private/qt3dquickanimationforeign_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QAnimationGroupForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QAnimationGroupForeign20qt_qmlMarker_foreignEv(
    QAnimationGroupForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  void QAnimationGroupForeign::qt_qmlMarker_extended()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QAnimationGroupForeign21qt_qmlMarker_extendedEv(
    QAnimationGroupForeign *self) {
  self->qt_qmlMarker_extended();
}

//  QAnimationGroupForeign::~QAnimationGroupForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QAnimationGroupForeignD1Ev(QAnimationGroupForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QAnimationGroupForeign::QAnimationGroupForeign()
extern "C" Q_DECL_EXPORT
QAnimationGroupForeign *ritual_ZN22QAnimationGroupForeignC1Ev() {
  return new QAnimationGroupForeign();
}

//  QAnimationGroupForeign::QAnimationGroupForeign(const
//      QAnimationGroupForeign &other)
extern "C" Q_DECL_EXPORT
QAnimationGroupForeign *ritual_ZN22QAnimationGroupForeignC1ERKS_(
    const QAnimationGroupForeign *other) {
  return new QAnimationGroupForeign(*other);
}
