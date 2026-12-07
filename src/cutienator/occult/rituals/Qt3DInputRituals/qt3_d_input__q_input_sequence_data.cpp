//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DInput/6.12.0/Qt3DInput/private/qinputsequence_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DInput/private/qt3dinput_global_p.h>
#include <Qt3DInput/Qt3DInput>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DInput/private/qinputsequence_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DInput::QInputSequenceData::~QInputSequenceData()
extern "C" Q_DECL_EXPORT
void ritual_ZN9Qt3DInput18QInputSequenceDataD1Ev(
    Qt3DInput::QInputSequenceData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <Qt3DCore/qnodeid.h>
#include <QtCore/qlist.h>

//  Qt3DInput::QInputSequenceData::QInputSequenceData()
extern "C" Q_DECL_EXPORT
Qt3DInput::QInputSequenceData *ritual_ZN9Qt3DInput18QInputSequenceDataC1Ev() {
  return new Qt3DInput::QInputSequenceData();
}

//  Qt3DInput::QInputSequenceData::QInputSequenceData(const
//      Qt3DInput::QInputSequenceData &other)
extern "C" Q_DECL_EXPORT
Qt3DInput::QInputSequenceData *ritual_ZN9Qt3DInput18QInputSequenceDataC1ERKS0_(
    const Qt3DInput::QInputSequenceData *other) {
  return new Qt3DInput::QInputSequenceData(*other);
}

//  reads the data member Qt3DCore::QNodeIdVector
//      Qt3DInput::QInputSequenceData::sequenceIds
extern "C" Q_DECL_EXPORT
QList<Qt3DCore::QNodeId> *ritual_get_9Qt3DInput18QInputSequenceData11sequenceIds(
    Qt3DInput::QInputSequenceData *self) {
  return &self->sequenceIds;
}

//  writes the data member Qt3DCore::QNodeIdVector
//      Qt3DInput::QInputSequenceData::sequenceIds
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput18QInputSequenceData11sequenceIds(
    Qt3DInput::QInputSequenceData *self,
    const QList<Qt3DCore::QNodeId> *value) {
  self->sequenceIds = *value;
}

//  reads the data member int Qt3DInput::QInputSequenceData::timeout
extern "C" Q_DECL_EXPORT
int ritual_get_9Qt3DInput18QInputSequenceData7timeout(
    Qt3DInput::QInputSequenceData *self) {
  return self->timeout;
}

//  writes the data member int Qt3DInput::QInputSequenceData::timeout
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput18QInputSequenceData7timeout(
    Qt3DInput::QInputSequenceData *self,
    int value) {
  self->timeout = value;
}

//  reads the data member int Qt3DInput::QInputSequenceData::buttonInterval
extern "C" Q_DECL_EXPORT
int ritual_get_9Qt3DInput18QInputSequenceData14buttonInterval(
    Qt3DInput::QInputSequenceData *self) {
  return self->buttonInterval;
}

//  writes the data member int Qt3DInput::QInputSequenceData::buttonInterval
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput18QInputSequenceData14buttonInterval(
    Qt3DInput::QInputSequenceData *self,
    int value) {
  self->buttonInterval = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DInput::QInputSequenceData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DInput_QInputSequenceData() {
  return new QMetaType(QMetaType::fromType<Qt3DInput::QInputSequenceData>());
}
