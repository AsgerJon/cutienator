//  Written by dev_tooling.RitualGenerator from the records of Qt3DQuickAnima
//  tion/6.12.0/Qt3DQuickAnimation/private/qt3dquickanimationforeign_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DQuickAnimation/6.12.0/Qt3DQuickAnimation/private/qt3dquickanimation_global_p.h>
#include <Qt3DQuickAnimation/Qt3DQuickAnimation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickAnimation/6.12.0/Qt3DQuickAnimation/private/qt3dquickanimationforeign_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QClipAnimatorForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QClipAnimatorForeign20qt_qmlMarker_foreignEv(
    QClipAnimatorForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QClipAnimatorForeign::~QClipAnimatorForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QClipAnimatorForeignD1Ev(QClipAnimatorForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QClipAnimatorForeign::QClipAnimatorForeign()
extern "C" Q_DECL_EXPORT
QClipAnimatorForeign *ritual_ZN20QClipAnimatorForeignC1Ev() {
  return new QClipAnimatorForeign();
}

//  QClipAnimatorForeign::QClipAnimatorForeign(const QClipAnimatorForeign
//      &other)
extern "C" Q_DECL_EXPORT
QClipAnimatorForeign *ritual_ZN20QClipAnimatorForeignC1ERKS_(
    const QClipAnimatorForeign *other) {
  return new QClipAnimatorForeign(*other);
}
