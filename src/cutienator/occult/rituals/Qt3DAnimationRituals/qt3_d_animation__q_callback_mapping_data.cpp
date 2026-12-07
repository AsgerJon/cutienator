//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DAnimation/6.12.0/Qt3DAnimation/private/qcallbackmapping_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DAnimation/private/qt3danimation_global_p.h>
#include <Qt3DAnimation/Qt3DAnimation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DAnimation/private/qcallbackmapping_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DAnimation::QCallbackMappingData::~QCallbackMappingData()
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation20QCallbackMappingDataD1Ev(
    Qt3DAnimation::QCallbackMappingData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>

//  Qt3DAnimation::QCallbackMappingData::QCallbackMappingData()
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QCallbackMappingData *ritual_ZN13Qt3DAnimation20QCallbackMappingDataC1Ev() {
  return new Qt3DAnimation::QCallbackMappingData();
}

//  Qt3DAnimation::QCallbackMappingData::QCallbackMappingData(const
//      Qt3DAnimation::QCallbackMappingData &other)
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QCallbackMappingData *ritual_ZN13Qt3DAnimation20QCallbackMappingDataC1ERKS0_(
    const Qt3DAnimation::QCallbackMappingData *other) {
  return new Qt3DAnimation::QCallbackMappingData(*other);
}

//  reads the data member QString
//      Qt3DAnimation::QCallbackMappingData::channelName
extern "C" Q_DECL_EXPORT
QString *ritual_get_13Qt3DAnimation20QCallbackMappingData11channelName(
    Qt3DAnimation::QCallbackMappingData *self) {
  return new QString(self->channelName);
}

//  writes the data member QString
//      Qt3DAnimation::QCallbackMappingData::channelName
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation20QCallbackMappingData11channelName(
    Qt3DAnimation::QCallbackMappingData *self,
    const QString *value) {
  self->channelName = *value;
}

//  reads the data member int Qt3DAnimation::QCallbackMappingData::type
extern "C" Q_DECL_EXPORT
int ritual_get_13Qt3DAnimation20QCallbackMappingData4type(
    Qt3DAnimation::QCallbackMappingData *self) {
  return self->type;
}

//  writes the data member int Qt3DAnimation::QCallbackMappingData::type
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation20QCallbackMappingData4type(
    Qt3DAnimation::QCallbackMappingData *self,
    int value) {
  self->type = value;
}

//  reads the data member QAnimationCallback *
//      Qt3DAnimation::QCallbackMappingData::callback
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QAnimationCallback *ritual_get_13Qt3DAnimation20QCallbackMappingData8callback(
    Qt3DAnimation::QCallbackMappingData *self) {
  return self->callback;
}

//  writes the data member QAnimationCallback *
//      Qt3DAnimation::QCallbackMappingData::callback
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation20QCallbackMappingData8callback(
    Qt3DAnimation::QCallbackMappingData *self,
    Qt3DAnimation::QAnimationCallback *value) {
  self->callback = value;
}

//  reads the data member QAnimationCallback::Flags
//      Qt3DAnimation::QCallbackMappingData::callbackFlags
extern "C" Q_DECL_EXPORT
int ritual_get_13Qt3DAnimation20QCallbackMappingData13callbackFlags(
    Qt3DAnimation::QCallbackMappingData *self) {
  return static_cast<int>(self->callbackFlags.toInt());
}

//  writes the data member QAnimationCallback::Flags
//      Qt3DAnimation::QCallbackMappingData::callbackFlags
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation20QCallbackMappingData13callbackFlags(
    Qt3DAnimation::QCallbackMappingData *self,
    int value) {
  self->callbackFlags = QFlags<Qt3DAnimation::QAnimationCallback::Flag>::fromInt(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DAnimation::QCallbackMappingData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DAnimation_QCallbackMappingData() {
  return new QMetaType(QMetaType::fromType<Qt3DAnimation::QCallbackMappingData>());
}
