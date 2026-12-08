//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DAnimation/6.12.0/Qt3DAnimation/private/qabstractchannelmapping_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <Qt3DAnimation/private/qt3danimation_global_p.h>
#include <Qt3DAnimation/Qt3DAnimation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DAnimation/private/qabstractchannelmapping_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DAnimation::QAbstractChannelMappingData::~QAbstractChannelMappingData(
//      )
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation27QAbstractChannelMappingDataD1Ev(
    Qt3DAnimation::QAbstractChannelMappingData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DAnimation::QAbstractChannelMappingData::QAbstractChannelMappingData()
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QAbstractChannelMappingData *ritual_ZN13Qt3DAnimation27QAbstractChannelMappingDataC1Ev() {
  return new Qt3DAnimation::QAbstractChannelMappingData();
}

//  Qt3DAnimation::QAbstractChannelMappingData::QAbstractChannelMappingData(c
//      onst Qt3DAnimation::QAbstractChannelMappingData &other)
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QAbstractChannelMappingData *ritual_ZN13Qt3DAnimation27QAbstractChannelMappingDataC1ERKS0_(
    const Qt3DAnimation::QAbstractChannelMappingData *other) {
  return new Qt3DAnimation::QAbstractChannelMappingData(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DAnimation::QAbstractChannelMappingData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DAnimation_QAbstractChannelMappingData() {
  return new QMetaType(QMetaType::fromType<Qt3DAnimation::QAbstractChannelMappingData>());
}
