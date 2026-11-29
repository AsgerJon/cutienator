//  Written by dev_tooling.RitualGenerator from the records of Qt3DQuickAnima
//  tion/6.12.0/Qt3DQuickAnimation/private/qt3dquickanimationforeign_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DQuickAnimation/6.12.0/Qt3DQuickAnimation/private/qt3dquickanimation_global_p.h>
#include <Qt3DQuickAnimation/Qt3DQuickAnimation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickAnimation/6.12.0/Qt3DQuickAnimation/private/qt3dquickanimationforeign_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QChannelMappingForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QChannelMappingForeign20qt_qmlMarker_foreignEv(
    QChannelMappingForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  QChannelMappingForeign::~QChannelMappingForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QChannelMappingForeignD1Ev(QChannelMappingForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QChannelMappingForeign::QChannelMappingForeign()
extern "C" Q_DECL_EXPORT
QChannelMappingForeign *ritual_ZN22QChannelMappingForeignC1Ev() {
  return new QChannelMappingForeign();
}

//  QChannelMappingForeign::QChannelMappingForeign(const
//      QChannelMappingForeign &other)
extern "C" Q_DECL_EXPORT
QChannelMappingForeign *ritual_ZN22QChannelMappingForeignC1ERKS_(
    const QChannelMappingForeign *other) {
  return new QChannelMappingForeign(*other);
}
