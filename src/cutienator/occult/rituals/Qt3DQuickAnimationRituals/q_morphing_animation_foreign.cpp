//  Written by dev_tooling.RitualGenerator from the records of Qt3DQuickAnima
//  tion/6.12.0/Qt3DQuickAnimation/private/qt3dquickanimationforeign_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DQuickAnimation/6.12.0/Qt3DQuickAnimation/private/qt3dquickanimation_global_p.h>
#include <Qt3DQuickAnimation/Qt3DQuickAnimation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickAnimation/6.12.0/Qt3DQuickAnimation/private/qt3dquickanimationforeign_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QMorphingAnimationForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QMorphingAnimationForeign20qt_qmlMarker_foreignEv(
    QMorphingAnimationForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  void QMorphingAnimationForeign::qt_qmlMarker_extended()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QMorphingAnimationForeign21qt_qmlMarker_extendedEv(
    QMorphingAnimationForeign *self) {
  self->qt_qmlMarker_extended();
}

//  QMorphingAnimationForeign::~QMorphingAnimationForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QMorphingAnimationForeignD1Ev(
    QMorphingAnimationForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QMorphingAnimationForeign::QMorphingAnimationForeign()
extern "C" Q_DECL_EXPORT
QMorphingAnimationForeign *ritual_ZN25QMorphingAnimationForeignC1Ev() {
  return new QMorphingAnimationForeign();
}

//  QMorphingAnimationForeign::QMorphingAnimationForeign(const
//      QMorphingAnimationForeign &other)
extern "C" Q_DECL_EXPORT
QMorphingAnimationForeign *ritual_ZN25QMorphingAnimationForeignC1ERKS_(
    const QMorphingAnimationForeign *other) {
  return new QMorphingAnimationForeign(*other);
}
