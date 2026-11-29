//  Written by dev_tooling.RitualGenerator from the records of Qt3DQuickAnima
//  tion/6.12.0/Qt3DQuickAnimation/private/qt3dquickanimationforeign_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DQuickAnimation/6.12.0/Qt3DQuickAnimation/private/qt3dquickanimation_global_p.h>
#include <Qt3DQuickAnimation/Qt3DQuickAnimation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickAnimation/6.12.0/Qt3DQuickAnimation/private/qt3dquickanimationforeign_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QAbstractAnimationClipForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QAbstractAnimationClipForeign20qt_qmlMarker_foreignEv(
    QAbstractAnimationClipForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  void QAbstractAnimationClipForeign::qt_qmlMarker_uncreatable()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QAbstractAnimationClipForeign24qt_qmlMarker_uncreatableEv(
    QAbstractAnimationClipForeign *self) {
  self->qt_qmlMarker_uncreatable();
}

//  QAbstractAnimationClipForeign::~QAbstractAnimationClipForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QAbstractAnimationClipForeignD1Ev(
    QAbstractAnimationClipForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QAbstractAnimationClipForeign::QAbstractAnimationClipForeign()
extern "C" Q_DECL_EXPORT
QAbstractAnimationClipForeign *ritual_ZN29QAbstractAnimationClipForeignC1Ev() {
  return new QAbstractAnimationClipForeign();
}

//  QAbstractAnimationClipForeign::QAbstractAnimationClipForeign(const
//      QAbstractAnimationClipForeign &other)
extern "C" Q_DECL_EXPORT
QAbstractAnimationClipForeign *ritual_ZN29QAbstractAnimationClipForeignC1ERKS_(
    const QAbstractAnimationClipForeign *other) {
  return new QAbstractAnimationClipForeign(*other);
}
