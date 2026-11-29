//  Written by dev_tooling.RitualGenerator from the records of Qt3DQuickAnima
//  tion/6.12.0/Qt3DQuickAnimation/private/qt3dquickanimationforeign_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DQuickAnimation/6.12.0/Qt3DQuickAnimation/private/qt3dquickanimation_global_p.h>
#include <Qt3DQuickAnimation/Qt3DQuickAnimation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickAnimation/6.12.0/Qt3DQuickAnimation/private/qt3dquickanimationforeign_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QAnimationClipLoaderForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QAnimationClipLoaderForeign20qt_qmlMarker_foreignEv(
    QAnimationClipLoaderForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QAnimationClipLoaderForeign::~QAnimationClipLoaderForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QAnimationClipLoaderForeignD1Ev(
    QAnimationClipLoaderForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QAnimationClipLoaderForeign::QAnimationClipLoaderForeign()
extern "C" Q_DECL_EXPORT
QAnimationClipLoaderForeign *ritual_ZN27QAnimationClipLoaderForeignC1Ev() {
  return new QAnimationClipLoaderForeign();
}

//  QAnimationClipLoaderForeign::QAnimationClipLoaderForeign(const
//      QAnimationClipLoaderForeign &other)
extern "C" Q_DECL_EXPORT
QAnimationClipLoaderForeign *ritual_ZN27QAnimationClipLoaderForeignC1ERKS_(
    const QAnimationClipLoaderForeign *other) {
  return new QAnimationClipLoaderForeign(*other);
}
