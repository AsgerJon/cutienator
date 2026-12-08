//  Written by dev_tooling.RitualGenerator from the records of
//  QtRemoteObjects/6.12.0/QtRemoteObjects/private/qremoteobjectstructs_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtRemoteObjects/QtRemoteObjects>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtRemoteObjects/private/qremoteobjectstructs_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qmetaobjectbuilder_p.h>
#include <QtRemoteObjects/private/qremoteobjectcontainers_p.h>
#include <QtRemoteObjects/qremoteobjectnode.h>
#include <QtRemoteObjects/private/qremoteobjectnode_p.h>
#include <QtRemoteObjects/qremoteobjectregistry.h>
#include <QtRemoteObjects/qremoteobjectdynamicreplica.h>
#include <QtRemoteObjects/private/qremoteobjectpacket_p.h>
#include <QtRemoteObjects/private/qremoteobjectregistrysource_p.h>
#include <QtRemoteObjects/private/qremoteobjectreplica_p.h>
#include <QtRemoteObjects/private/qremoteobjectsource_p.h>
#include <QtRemoteObjects/private/qremoteobjectabstractitemmodelreplica_p.h>
#include <QtRemoteObjects/private/qremoteobjectabstractitemmodeladapter_p.h>
#include <QtCore/qabstractitemmodel.h>
#include <memory>
#include <algorithm>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

using namespace QRemoteObjectStringLiterals;

//  from ../qtremoteobjects/src/remoteobjects/qremoteobjectnode.cpp, line 242, as _ZN26QRemoteObjectInternalTypes9ClassDataC1Eb
namespace QRemoteObjectInternalTypes {
using namespace QtRemoteObjects;
using namespace QRemoteObjectStringLiterals;
inline ClassData::ClassData(bool _isSource) : isSource(_isSource)
{
    baseMeta = _isSource ? &QObject::staticMetaObject : &QRemoteObjectReplica::staticMetaObject;
}
}  // namespace QRemoteObjectInternalTypes
//  -----------------------------------------------------------------------

//  QRemoteObjectInternalTypes::ClassData::ClassData(bool _isSource)
extern "C" Q_DECL_EXPORT
QRemoteObjectInternalTypes::ClassData *ritual_ZN26QRemoteObjectInternalTypes9ClassDataC1Eb(
    bool _isSource) {
  return new QRemoteObjectInternalTypes::ClassData(_isSource);
}

//  QRemoteObjectInternalTypes::ClassData::~ClassData()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QRemoteObjectInternalTypes9ClassDataD1Ev(
    QRemoteObjectInternalTypes::ClassData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>
#include <QtCore/qlist.h>

//  QRemoteObjectInternalTypes::ClassData::ClassData(const
//      QRemoteObjectInternalTypes::ClassData &other)
extern "C" Q_DECL_EXPORT
QRemoteObjectInternalTypes::ClassData *ritual_ZN26QRemoteObjectInternalTypes9ClassDataC1ERKS0_(
    const QRemoteObjectInternalTypes::ClassData *other) {
  return new QRemoteObjectInternalTypes::ClassData(*other);
}

//  reads the data member QByteArray
//      QRemoteObjectInternalTypes::ClassData::type
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_26QRemoteObjectInternalTypes9ClassData4type(
    QRemoteObjectInternalTypes::ClassData *self) {
  return &self->type;
}

//  writes the data member QByteArray
//      QRemoteObjectInternalTypes::ClassData::type
extern "C" Q_DECL_EXPORT
void ritual_set_26QRemoteObjectInternalTypes9ClassData4type(
    QRemoteObjectInternalTypes::ClassData *self,
    const QByteArray *value) {
  self->type = *value;
}

//  reads the data member QList<ClassProperty>
//      QRemoteObjectInternalTypes::ClassData::properties
extern "C" Q_DECL_EXPORT
QList<QRemoteObjectInternalTypes::ClassProperty> *ritual_get_26QRemoteObjectInternalTypes9ClassData10properties(
    QRemoteObjectInternalTypes::ClassData *self) {
  return &self->properties;
}

//  writes the data member QList<ClassProperty>
//      QRemoteObjectInternalTypes::ClassData::properties
extern "C" Q_DECL_EXPORT
void ritual_set_26QRemoteObjectInternalTypes9ClassData10properties(
    QRemoteObjectInternalTypes::ClassData *self,
    const QList<QRemoteObjectInternalTypes::ClassProperty> *value) {
  self->properties = *value;
}

//  reads the data member QList<ClassSignal>
//      QRemoteObjectInternalTypes::ClassData::_signals
extern "C" Q_DECL_EXPORT
QList<QRemoteObjectInternalTypes::ClassSignal> *ritual_get_26QRemoteObjectInternalTypes9ClassData8_signals(
    QRemoteObjectInternalTypes::ClassData *self) {
  return &self->_signals;
}

//  writes the data member QList<ClassSignal>
//      QRemoteObjectInternalTypes::ClassData::_signals
extern "C" Q_DECL_EXPORT
void ritual_set_26QRemoteObjectInternalTypes9ClassData8_signals(
    QRemoteObjectInternalTypes::ClassData *self,
    const QList<QRemoteObjectInternalTypes::ClassSignal> *value) {
  self->_signals = *value;
}

//  reads the data member QList<ClassSlot>
//      QRemoteObjectInternalTypes::ClassData::_slots
extern "C" Q_DECL_EXPORT
QList<QRemoteObjectInternalTypes::ClassSlot> *ritual_get_26QRemoteObjectInternalTypes9ClassData6_slots(
    QRemoteObjectInternalTypes::ClassData *self) {
  return &self->_slots;
}

//  writes the data member QList<ClassSlot>
//      QRemoteObjectInternalTypes::ClassData::_slots
extern "C" Q_DECL_EXPORT
void ritual_set_26QRemoteObjectInternalTypes9ClassData6_slots(
    QRemoteObjectInternalTypes::ClassData *self,
    const QList<QRemoteObjectInternalTypes::ClassSlot> *value) {
  self->_slots = *value;
}

//  reads the data member QList<EnumData>
//      QRemoteObjectInternalTypes::ClassData::enums
extern "C" Q_DECL_EXPORT
QList<QRemoteObjectInternalTypes::EnumData> *ritual_get_26QRemoteObjectInternalTypes9ClassData5enums(
    QRemoteObjectInternalTypes::ClassData *self) {
  return &self->enums;
}

//  writes the data member QList<EnumData>
//      QRemoteObjectInternalTypes::ClassData::enums
extern "C" Q_DECL_EXPORT
void ritual_set_26QRemoteObjectInternalTypes9ClassData5enums(
    QRemoteObjectInternalTypes::ClassData *self,
    const QList<QRemoteObjectInternalTypes::EnumData> *value) {
  self->enums = *value;
}

//  reads the data member bool
//      QRemoteObjectInternalTypes::ClassData::isSource
extern "C" Q_DECL_EXPORT
bool ritual_get_26QRemoteObjectInternalTypes9ClassData8isSource(
    QRemoteObjectInternalTypes::ClassData *self) {
  return self->isSource;
}

//  writes the data member bool
//      QRemoteObjectInternalTypes::ClassData::isSource
extern "C" Q_DECL_EXPORT
void ritual_set_26QRemoteObjectInternalTypes9ClassData8isSource(
    QRemoteObjectInternalTypes::ClassData *self,
    bool value) {
  self->isSource = value;
}

//  reads the data member const QMetaObject *
//      QRemoteObjectInternalTypes::ClassData::baseMeta
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_get_26QRemoteObjectInternalTypes9ClassData8baseMeta(
    QRemoteObjectInternalTypes::ClassData *self) {
  return self->baseMeta;
}

//  writes the data member const QMetaObject *
//      QRemoteObjectInternalTypes::ClassData::baseMeta
extern "C" Q_DECL_EXPORT
void ritual_set_26QRemoteObjectInternalTypes9ClassData8baseMeta(
    QRemoteObjectInternalTypes::ClassData *self,
    const QMetaObject *value) {
  self->baseMeta = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRemoteObjectInternalTypes::ClassData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRemoteObjectInternalTypes_ClassData() {
  return new QMetaType(QMetaType::fromType<QRemoteObjectInternalTypes::ClassData>());
}
