//  Written by dev_tooling.RitualGenerator from the records of Qt3DQuickAnima
//  tion/6.12.0/Qt3DQuickAnimation/private/qt3dquickanimationforeign_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DQuickAnimation/6.12.0/Qt3DQuickAnimation/private/qt3dquickanimation_global_p.h>
#include <Qt3DQuickAnimation/Qt3DQuickAnimation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickAnimation/6.12.0/Qt3DQuickAnimation/private/qt3dquickanimationforeign_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QAbstractAnimationForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QAbstractAnimationForeign20qt_qmlMarker_foreignEv(
    QAbstractAnimationForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  void QAbstractAnimationForeign::qt_qmlMarker_uncreatable()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QAbstractAnimationForeign24qt_qmlMarker_uncreatableEv(
    QAbstractAnimationForeign *self) {
  self->qt_qmlMarker_uncreatable();
}

//  QAbstractAnimationForeign::~QAbstractAnimationForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QAbstractAnimationForeignD1Ev(
    QAbstractAnimationForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QAbstractAnimationForeign::QAbstractAnimationForeign()
extern "C" Q_DECL_EXPORT
QAbstractAnimationForeign *ritual_ZN25QAbstractAnimationForeignC1Ev() {
  return new QAbstractAnimationForeign();
}

//  QAbstractAnimationForeign::QAbstractAnimationForeign(const
//      QAbstractAnimationForeign &other)
extern "C" Q_DECL_EXPORT
QAbstractAnimationForeign *ritual_ZN25QAbstractAnimationForeignC1ERKS_(
    const QAbstractAnimationForeign *other) {
  return new QAbstractAnimationForeign(*other);
}
