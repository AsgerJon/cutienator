//  Written by dev_tooling.RitualGenerator from the records of Qt3DQuickAnima
//  tion/6.12.0/Qt3DQuickAnimation/private/qt3dquickanimationforeign_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DQuickAnimation/6.12.0/Qt3DQuickAnimation/private/qt3dquickanimation_global_p.h>
#include <Qt3DQuickAnimation/Qt3DQuickAnimation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickAnimation/6.12.0/Qt3DQuickAnimation/private/qt3dquickanimationforeign_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QAnimationControllerForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QAnimationControllerForeign20qt_qmlMarker_foreignEv(
    QAnimationControllerForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  void QAnimationControllerForeign::qt_qmlMarker_extended()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QAnimationControllerForeign21qt_qmlMarker_extendedEv(
    QAnimationControllerForeign *self) {
  self->qt_qmlMarker_extended();
}

//  QAnimationControllerForeign::~QAnimationControllerForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QAnimationControllerForeignD1Ev(
    QAnimationControllerForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QAnimationControllerForeign::QAnimationControllerForeign()
extern "C" Q_DECL_EXPORT
QAnimationControllerForeign *ritual_ZN27QAnimationControllerForeignC1Ev() {
  return new QAnimationControllerForeign();
}

//  QAnimationControllerForeign::QAnimationControllerForeign(const
//      QAnimationControllerForeign &other)
extern "C" Q_DECL_EXPORT
QAnimationControllerForeign *ritual_ZN27QAnimationControllerForeignC1ERKS_(
    const QAnimationControllerForeign *other) {
  return new QAnimationControllerForeign(*other);
}
