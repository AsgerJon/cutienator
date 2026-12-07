//  Written by dev_tooling.RitualGenerator from the records of
//  QtRemoteObjects/6.12.0/QtRemoteObjects/private/qremoteobjectpacket_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtRemoteObjects/QtRemoteObjects>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtRemoteObjects/private/qremoteobjectpacket_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qabstractitemmodel.h>
#include <QtCore/qbytearrayview.h>
#include <QtRemoteObjects/private/qremoteobjectcontainers_p.h>
#include <QtRemoteObjects/qremoteobjectpendingcall.h>
#include <QtRemoteObjects/qremoteobjectsource.h>
#include <QtRemoteObjects/private/qremoteobjectsource_p.h>
#include <QtRemoteObjects/private/qremoteobjectpacket_p.h>
#include <QtRemoteObjects/qconnectionfactories.h>
#include <QtRemoteObjects/private/qconnectionfactories_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtremoteobjects/src/remoteobjects/qremoteobjectpacket.cpp, line 1101, as _ZN20QRemoteObjectPackets16DataStreamPacketC1Et
namespace QRemoteObjectPackets {
using namespace QtRemoteObjects;
inline DataStreamPacket::DataStreamPacket(quint16 id)
    : QDataStream(&array, QIODevice::WriteOnly), baseAddress(0), size(0)
{
    this->setVersion(QtRemoteObjects::dataStreamVersion);
    this->setByteOrder(QDataStream::LittleEndian);
    *this << quint32(0);
    *this << id;
}
}  // namespace QRemoteObjectPackets
//  -----------------------------------------------------------------------

//  QRemoteObjectPackets::DataStreamPacket::DataStreamPacket(quint16 id)
extern "C" Q_DECL_EXPORT
QRemoteObjectPackets::DataStreamPacket *ritual_ZN20QRemoteObjectPackets16DataStreamPacketC1Et(
    quint16 id) {
  return new QRemoteObjectPackets::DataStreamPacket(id);
}

//  void QRemoteObjectPackets::DataStreamPacket::setId(quint16 id)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QRemoteObjectPackets16DataStreamPacket5setIdEt(
    QRemoteObjectPackets::DataStreamPacket *self,
    quint16 id) {
  self->setId(id);
}

//  void QRemoteObjectPackets::DataStreamPacket::finishPacket()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QRemoteObjectPackets16DataStreamPacket12finishPacketEv(
    QRemoteObjectPackets::DataStreamPacket *self) {
  self->finishPacket();
}

//  const QByteArray &QRemoteObjectPackets::DataStreamPacket::payload()
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN20QRemoteObjectPackets16DataStreamPacket7payloadEv(
    QRemoteObjectPackets::DataStreamPacket *self) {
  return new QByteArray(self->payload());
}

//  void QRemoteObjectPackets::DataStreamPacket::reset()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QRemoteObjectPackets16DataStreamPacket5resetEv(
    QRemoteObjectPackets::DataStreamPacket *self) {
  self->reset();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QByteArray
//      QRemoteObjectPackets::DataStreamPacket::array
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_20QRemoteObjectPackets16DataStreamPacket5array(
    QRemoteObjectPackets::DataStreamPacket *self) {
  return &self->array;
}

//  writes the data member QByteArray
//      QRemoteObjectPackets::DataStreamPacket::array
extern "C" Q_DECL_EXPORT
void ritual_set_20QRemoteObjectPackets16DataStreamPacket5array(
    QRemoteObjectPackets::DataStreamPacket *self,
    const QByteArray *value) {
  self->array = *value;
}

//  reads the data member int
//      QRemoteObjectPackets::DataStreamPacket::baseAddress
extern "C" Q_DECL_EXPORT
int ritual_get_20QRemoteObjectPackets16DataStreamPacket11baseAddress(
    QRemoteObjectPackets::DataStreamPacket *self) {
  return self->baseAddress;
}

//  writes the data member int
//      QRemoteObjectPackets::DataStreamPacket::baseAddress
extern "C" Q_DECL_EXPORT
void ritual_set_20QRemoteObjectPackets16DataStreamPacket11baseAddress(
    QRemoteObjectPackets::DataStreamPacket *self,
    int value) {
  self->baseAddress = value;
}

//  reads the data member int QRemoteObjectPackets::DataStreamPacket::size
extern "C" Q_DECL_EXPORT
int ritual_get_20QRemoteObjectPackets16DataStreamPacket4size(
    QRemoteObjectPackets::DataStreamPacket *self) {
  return self->size;
}

//  writes the data member int QRemoteObjectPackets::DataStreamPacket::size
extern "C" Q_DECL_EXPORT
void ritual_set_20QRemoteObjectPackets16DataStreamPacket4size(
    QRemoteObjectPackets::DataStreamPacket *self,
    int value) {
  self->size = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRemoteObjectPackets::DataStreamPacket, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRemoteObjectPackets_DataStreamPacket() {
  return new QMetaType(QMetaType::fromType<QRemoteObjectPackets::DataStreamPacket>());
}
