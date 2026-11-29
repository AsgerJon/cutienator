//  Written by dev_tooling.RitualGenerator from the records of Qt3DQuickAnima
//  tion/6.12.0/Qt3DQuickAnimation/private/qt3dquickanimationforeign_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DQuickAnimation/6.12.0/Qt3DQuickAnimation/private/qt3dquickanimation_global_p.h>
#include <Qt3DQuickAnimation/Qt3DQuickAnimation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickAnimation/6.12.0/Qt3DQuickAnimation/private/qt3dquickanimationforeign_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QKeyframeAnimationForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QKeyframeAnimationForeign20qt_qmlMarker_foreignEv(
    QKeyframeAnimationForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  void QKeyframeAnimationForeign::qt_qmlMarker_extended()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QKeyframeAnimationForeign21qt_qmlMarker_extendedEv(
    QKeyframeAnimationForeign *self) {
  self->qt_qmlMarker_extended();
}

//  QKeyframeAnimationForeign::~QKeyframeAnimationForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QKeyframeAnimationForeignD1Ev(
    QKeyframeAnimationForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QKeyframeAnimationForeign::QKeyframeAnimationForeign()
extern "C" Q_DECL_EXPORT
QKeyframeAnimationForeign *ritual_ZN25QKeyframeAnimationForeignC1Ev() {
  return new QKeyframeAnimationForeign();
}

//  QKeyframeAnimationForeign::QKeyframeAnimationForeign(const
//      QKeyframeAnimationForeign &other)
extern "C" Q_DECL_EXPORT
QKeyframeAnimationForeign *ritual_ZN25QKeyframeAnimationForeignC1ERKS_(
    const QKeyframeAnimationForeign *other) {
  return new QKeyframeAnimationForeign(*other);
}
