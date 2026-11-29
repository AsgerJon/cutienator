//  Written by dev_tooling.RitualGenerator from the records of Qt3DQuickAnima
//  tion/6.12.0/Qt3DQuickAnimation/private/qt3dquickanimationforeign_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DQuickAnimation/6.12.0/Qt3DQuickAnimation/private/qt3dquickanimation_global_p.h>
#include <Qt3DQuickAnimation/Qt3DQuickAnimation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickAnimation/6.12.0/Qt3DQuickAnimation/private/qt3dquickanimationforeign_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QMorphTargetForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QMorphTargetForeign20qt_qmlMarker_foreignEv(
    QMorphTargetForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  void QMorphTargetForeign::qt_qmlMarker_extended()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QMorphTargetForeign21qt_qmlMarker_extendedEv(
    QMorphTargetForeign *self) {
  self->qt_qmlMarker_extended();
}

//  QMorphTargetForeign::~QMorphTargetForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QMorphTargetForeignD1Ev(QMorphTargetForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QMorphTargetForeign::QMorphTargetForeign()
extern "C" Q_DECL_EXPORT
QMorphTargetForeign *ritual_ZN19QMorphTargetForeignC1Ev() {
  return new QMorphTargetForeign();
}

//  QMorphTargetForeign::QMorphTargetForeign(const QMorphTargetForeign
//      &other)
extern "C" Q_DECL_EXPORT
QMorphTargetForeign *ritual_ZN19QMorphTargetForeignC1ERKS_(
    const QMorphTargetForeign *other) {
  return new QMorphTargetForeign(*other);
}
