//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DAnimation/6.12.0/Qt3DAnimation/private/qchannelmapper_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DAnimation/private/qt3danimation_global_p.h>
#include <Qt3DAnimation/Qt3DAnimation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DAnimation/private/qchannelmapper_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DAnimation::QChannelMapperData::~QChannelMapperData()
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation18QChannelMapperDataD1Ev(
    Qt3DAnimation::QChannelMapperData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <Qt3DCore/qnodeid.h>
#include <QtCore/qlist.h>

//  Qt3DAnimation::QChannelMapperData::QChannelMapperData()
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QChannelMapperData *ritual_ZN13Qt3DAnimation18QChannelMapperDataC1Ev() {
  return new Qt3DAnimation::QChannelMapperData();
}

//  Qt3DAnimation::QChannelMapperData::QChannelMapperData(const
//      Qt3DAnimation::QChannelMapperData &other)
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QChannelMapperData *ritual_ZN13Qt3DAnimation18QChannelMapperDataC1ERKS0_(
    const Qt3DAnimation::QChannelMapperData *other) {
  return new Qt3DAnimation::QChannelMapperData(*other);
}

//  reads the data member QList<Qt3DCore::QNodeId>
//      Qt3DAnimation::QChannelMapperData::mappingIds
extern "C" Q_DECL_EXPORT
QList<Qt3DCore::QNodeId> *ritual_get_13Qt3DAnimation18QChannelMapperData10mappingIds(
    Qt3DAnimation::QChannelMapperData *self) {
  return &self->mappingIds;
}

//  writes the data member QList<Qt3DCore::QNodeId>
//      Qt3DAnimation::QChannelMapperData::mappingIds
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation18QChannelMapperData10mappingIds(
    Qt3DAnimation::QChannelMapperData *self,
    const QList<Qt3DCore::QNodeId> *value) {
  self->mappingIds = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DAnimation::QChannelMapperData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DAnimation_QChannelMapperData() {
  return new QMetaType(QMetaType::fromType<Qt3DAnimation::QChannelMapperData>());
}
