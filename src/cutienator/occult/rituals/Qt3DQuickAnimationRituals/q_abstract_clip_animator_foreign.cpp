//  Written by dev_tooling.RitualGenerator from the records of Qt3DQuickAnima
//  tion/6.12.0/Qt3DQuickAnimation/private/qt3dquickanimationforeign_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DQuickAnimation/6.12.0/Qt3DQuickAnimation/private/qt3dquickanimation_global_p.h>
#include <Qt3DQuickAnimation/Qt3DQuickAnimation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickAnimation/6.12.0/Qt3DQuickAnimation/private/qt3dquickanimationforeign_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QAbstractClipAnimatorForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QAbstractClipAnimatorForeign20qt_qmlMarker_foreignEv(
    QAbstractClipAnimatorForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  void QAbstractClipAnimatorForeign::qt_qmlMarker_uncreatable()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QAbstractClipAnimatorForeign24qt_qmlMarker_uncreatableEv(
    QAbstractClipAnimatorForeign *self) {
  self->qt_qmlMarker_uncreatable();
}

//  QAbstractClipAnimatorForeign::~QAbstractClipAnimatorForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QAbstractClipAnimatorForeignD1Ev(
    QAbstractClipAnimatorForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QAbstractClipAnimatorForeign::QAbstractClipAnimatorForeign()
extern "C" Q_DECL_EXPORT
QAbstractClipAnimatorForeign *ritual_ZN28QAbstractClipAnimatorForeignC1Ev() {
  return new QAbstractClipAnimatorForeign();
}

//  QAbstractClipAnimatorForeign::QAbstractClipAnimatorForeign(const
//      QAbstractClipAnimatorForeign &other)
extern "C" Q_DECL_EXPORT
QAbstractClipAnimatorForeign *ritual_ZN28QAbstractClipAnimatorForeignC1ERKS_(
    const QAbstractClipAnimatorForeign *other) {
  return new QAbstractClipAnimatorForeign(*other);
}
