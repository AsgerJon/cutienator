//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DAnimation/6.12.0/Qt3DAnimation/private/qchannelmapping_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DAnimation/private/qt3danimation_global_p.h>
#include <Qt3DAnimation/Qt3DAnimation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DAnimation/private/qchannelmapping_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DAnimation::QChannelMappingData::~QChannelMappingData()
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation19QChannelMappingDataD1Ev(
    Qt3DAnimation::QChannelMappingData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <Qt3DCore/qnodeid.h>

//  Qt3DAnimation::QChannelMappingData::QChannelMappingData()
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QChannelMappingData *ritual_ZN13Qt3DAnimation19QChannelMappingDataC1Ev() {
  return new Qt3DAnimation::QChannelMappingData();
}

//  Qt3DAnimation::QChannelMappingData::QChannelMappingData(const
//      Qt3DAnimation::QChannelMappingData &other)
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QChannelMappingData *ritual_ZN13Qt3DAnimation19QChannelMappingDataC1ERKS0_(
    const Qt3DAnimation::QChannelMappingData *other) {
  return new Qt3DAnimation::QChannelMappingData(*other);
}

//  reads the data member QString
//      Qt3DAnimation::QChannelMappingData::channelName
extern "C" Q_DECL_EXPORT
QString *ritual_get_13Qt3DAnimation19QChannelMappingData11channelName(
    Qt3DAnimation::QChannelMappingData *self) {
  return new QString(self->channelName);
}

//  writes the data member QString
//      Qt3DAnimation::QChannelMappingData::channelName
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation19QChannelMappingData11channelName(
    Qt3DAnimation::QChannelMappingData *self,
    const QString *value) {
  self->channelName = *value;
}

//  reads the data member Qt3DCore::QNodeId
//      Qt3DAnimation::QChannelMappingData::targetId
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_get_13Qt3DAnimation19QChannelMappingData8targetId(
    Qt3DAnimation::QChannelMappingData *self) {
  return &self->targetId;
}

//  writes the data member Qt3DCore::QNodeId
//      Qt3DAnimation::QChannelMappingData::targetId
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation19QChannelMappingData8targetId(
    Qt3DAnimation::QChannelMappingData *self,
    const Qt3DCore::QNodeId *value) {
  self->targetId = *value;
}

//  reads the data member int Qt3DAnimation::QChannelMappingData::type
extern "C" Q_DECL_EXPORT
int ritual_get_13Qt3DAnimation19QChannelMappingData4type(
    Qt3DAnimation::QChannelMappingData *self) {
  return self->type;
}

//  writes the data member int Qt3DAnimation::QChannelMappingData::type
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation19QChannelMappingData4type(
    Qt3DAnimation::QChannelMappingData *self,
    int value) {
  self->type = value;
}

//  reads the data member int
//      Qt3DAnimation::QChannelMappingData::componentCount
extern "C" Q_DECL_EXPORT
int ritual_get_13Qt3DAnimation19QChannelMappingData14componentCount(
    Qt3DAnimation::QChannelMappingData *self) {
  return self->componentCount;
}

//  writes the data member int
//      Qt3DAnimation::QChannelMappingData::componentCount
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation19QChannelMappingData14componentCount(
    Qt3DAnimation::QChannelMappingData *self,
    int value) {
  self->componentCount = value;
}

//  reads the data member const char *
//      Qt3DAnimation::QChannelMappingData::propertyName
extern "C" Q_DECL_EXPORT
const char *ritual_get_13Qt3DAnimation19QChannelMappingData12propertyName(
    Qt3DAnimation::QChannelMappingData *self) {
  return self->propertyName;
}

//  writes the data member const char *
//      Qt3DAnimation::QChannelMappingData::propertyName
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation19QChannelMappingData12propertyName(
    Qt3DAnimation::QChannelMappingData *self,
    const char *value) {
  self->propertyName = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DAnimation::QChannelMappingData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DAnimation_QChannelMappingData() {
  return new QMetaType(QMetaType::fromType<Qt3DAnimation::QChannelMappingData>());
}
