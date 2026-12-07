//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DInput/6.12.0/Qt3DInput/private/qinputchord_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DInput/private/qt3dinput_global_p.h>
#include <Qt3DInput/Qt3DInput>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DInput/private/qinputchord_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DInput::QInputChordData::~QInputChordData()
extern "C" Q_DECL_EXPORT
void ritual_ZN9Qt3DInput15QInputChordDataD1Ev(
    Qt3DInput::QInputChordData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <Qt3DCore/qnodeid.h>
#include <QtCore/qlist.h>

//  Qt3DInput::QInputChordData::QInputChordData()
extern "C" Q_DECL_EXPORT
Qt3DInput::QInputChordData *ritual_ZN9Qt3DInput15QInputChordDataC1Ev() {
  return new Qt3DInput::QInputChordData();
}

//  Qt3DInput::QInputChordData::QInputChordData(const
//      Qt3DInput::QInputChordData &other)
extern "C" Q_DECL_EXPORT
Qt3DInput::QInputChordData *ritual_ZN9Qt3DInput15QInputChordDataC1ERKS0_(
    const Qt3DInput::QInputChordData *other) {
  return new Qt3DInput::QInputChordData(*other);
}

//  reads the data member Qt3DCore::QNodeIdVector
//      Qt3DInput::QInputChordData::chordIds
extern "C" Q_DECL_EXPORT
QList<Qt3DCore::QNodeId> *ritual_get_9Qt3DInput15QInputChordData8chordIds(
    Qt3DInput::QInputChordData *self) {
  return &self->chordIds;
}

//  writes the data member Qt3DCore::QNodeIdVector
//      Qt3DInput::QInputChordData::chordIds
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput15QInputChordData8chordIds(
    Qt3DInput::QInputChordData *self,
    const QList<Qt3DCore::QNodeId> *value) {
  self->chordIds = *value;
}

//  reads the data member int Qt3DInput::QInputChordData::timeout
extern "C" Q_DECL_EXPORT
int ritual_get_9Qt3DInput15QInputChordData7timeout(
    Qt3DInput::QInputChordData *self) {
  return self->timeout;
}

//  writes the data member int Qt3DInput::QInputChordData::timeout
extern "C" Q_DECL_EXPORT
void ritual_set_9Qt3DInput15QInputChordData7timeout(
    Qt3DInput::QInputChordData *self,
    int value) {
  self->timeout = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DInput::QInputChordData, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DInput_QInputChordData() {
  return new QMetaType(QMetaType::fromType<Qt3DInput::QInputChordData>());
}
