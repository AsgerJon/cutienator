//  Written by dev_tooling.RitualGenerator from the records of Qt3DQuickAnima
//  tion/6.12.0/Qt3DQuickAnimation/private/qt3dquickanimationforeign_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DQuickAnimation/6.12.0/Qt3DQuickAnimation/private/qt3dquickanimation_global_p.h>
#include <Qt3DQuickAnimation/Qt3DQuickAnimation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickAnimation/6.12.0/Qt3DQuickAnimation/private/qt3dquickanimationforeign_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QChannelMapperForeign::qt_qmlMarker_foreign()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QChannelMapperForeign20qt_qmlMarker_foreignEv(
    QChannelMapperForeign *self) {
  self->qt_qmlMarker_foreign();
}

//  void QChannelMapperForeign::qt_qmlMarker_extended()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QChannelMapperForeign21qt_qmlMarker_extendedEv(
    QChannelMapperForeign *self) {
  self->qt_qmlMarker_extended();
}

//  QChannelMapperForeign::~QChannelMapperForeign()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QChannelMapperForeignD1Ev(QChannelMapperForeign *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QChannelMapperForeign::QChannelMapperForeign()
extern "C" Q_DECL_EXPORT
QChannelMapperForeign *ritual_ZN21QChannelMapperForeignC1Ev() {
  return new QChannelMapperForeign();
}

//  QChannelMapperForeign::QChannelMapperForeign(const QChannelMapperForeign
//      &other)
extern "C" Q_DECL_EXPORT
QChannelMapperForeign *ritual_ZN21QChannelMapperForeignC1ERKS_(
    const QChannelMapperForeign *other) {
  return new QChannelMapperForeign(*other);
}
