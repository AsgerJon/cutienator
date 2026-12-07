//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/6.12.0/QtNetwork/private/qnetworkdatagram_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtNetwork/private/qtnetworkglobal_p.h>
#include <QtNetwork/QtNetwork>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/private/qnetworkdatagram_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/qhostaddress.h>

//  QIpPacketHeader::QIpPacketHeader(const QHostAddress &dstAddr, quint16
//      port)
extern "C" Q_DECL_EXPORT
QIpPacketHeader *ritual_ZN15QIpPacketHeaderC1ERK12QHostAddresst(
    const QHostAddress *dstAddr,
    quint16 port) {
  return new QIpPacketHeader(*dstAddr, port);
}

//  void QIpPacketHeader::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QIpPacketHeader5clearEv(QIpPacketHeader *self) {
  self->clear();
}

//  QIpPacketHeader::~QIpPacketHeader()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QIpPacketHeaderD1Ev(QIpPacketHeader *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QIpPacketHeader::QIpPacketHeader(const QIpPacketHeader &other)
extern "C" Q_DECL_EXPORT
QIpPacketHeader *ritual_ZN15QIpPacketHeaderC1ERKS_(
    const QIpPacketHeader *other) {
  return new QIpPacketHeader(*other);
}

//  reads the data member QHostAddress QIpPacketHeader::senderAddress
extern "C" Q_DECL_EXPORT
QHostAddress *ritual_get_15QIpPacketHeader13senderAddress(
    QIpPacketHeader *self) {
  return &self->senderAddress;
}

//  writes the data member QHostAddress QIpPacketHeader::senderAddress
extern "C" Q_DECL_EXPORT
void ritual_set_15QIpPacketHeader13senderAddress(
    QIpPacketHeader *self,
    const QHostAddress *value) {
  self->senderAddress = *value;
}

//  reads the data member QHostAddress QIpPacketHeader::destinationAddress
extern "C" Q_DECL_EXPORT
QHostAddress *ritual_get_15QIpPacketHeader18destinationAddress(
    QIpPacketHeader *self) {
  return &self->destinationAddress;
}

//  writes the data member QHostAddress QIpPacketHeader::destinationAddress
extern "C" Q_DECL_EXPORT
void ritual_set_15QIpPacketHeader18destinationAddress(
    QIpPacketHeader *self,
    const QHostAddress *value) {
  self->destinationAddress = *value;
}

//  reads the data member uint QIpPacketHeader::ifindex
extern "C" Q_DECL_EXPORT
uint ritual_get_15QIpPacketHeader7ifindex(QIpPacketHeader *self) {
  return self->ifindex;
}

//  writes the data member uint QIpPacketHeader::ifindex
extern "C" Q_DECL_EXPORT
void ritual_set_15QIpPacketHeader7ifindex(
    QIpPacketHeader *self,
    uint value) {
  self->ifindex = value;
}

//  reads the data member int QIpPacketHeader::hopLimit
extern "C" Q_DECL_EXPORT
int ritual_get_15QIpPacketHeader8hopLimit(QIpPacketHeader *self) {
  return self->hopLimit;
}

//  writes the data member int QIpPacketHeader::hopLimit
extern "C" Q_DECL_EXPORT
void ritual_set_15QIpPacketHeader8hopLimit(
    QIpPacketHeader *self,
    int value) {
  self->hopLimit = value;
}

//  reads the data member int QIpPacketHeader::streamNumber
extern "C" Q_DECL_EXPORT
int ritual_get_15QIpPacketHeader12streamNumber(QIpPacketHeader *self) {
  return self->streamNumber;
}

//  writes the data member int QIpPacketHeader::streamNumber
extern "C" Q_DECL_EXPORT
void ritual_set_15QIpPacketHeader12streamNumber(
    QIpPacketHeader *self,
    int value) {
  self->streamNumber = value;
}

//  reads the data member quint16 QIpPacketHeader::senderPort
extern "C" Q_DECL_EXPORT
quint16 ritual_get_15QIpPacketHeader10senderPort(QIpPacketHeader *self) {
  return self->senderPort;
}

//  writes the data member quint16 QIpPacketHeader::senderPort
extern "C" Q_DECL_EXPORT
void ritual_set_15QIpPacketHeader10senderPort(
    QIpPacketHeader *self,
    quint16 value) {
  self->senderPort = value;
}

//  reads the data member quint16 QIpPacketHeader::destinationPort
extern "C" Q_DECL_EXPORT
quint16 ritual_get_15QIpPacketHeader15destinationPort(
    QIpPacketHeader *self) {
  return self->destinationPort;
}

//  writes the data member quint16 QIpPacketHeader::destinationPort
extern "C" Q_DECL_EXPORT
void ritual_set_15QIpPacketHeader15destinationPort(
    QIpPacketHeader *self,
    quint16 value) {
  self->destinationPort = value;
}

//  reads the data member bool QIpPacketHeader::endOfRecord
extern "C" Q_DECL_EXPORT
bool ritual_get_15QIpPacketHeader11endOfRecord(QIpPacketHeader *self) {
  return self->endOfRecord;
}

//  writes the data member bool QIpPacketHeader::endOfRecord
extern "C" Q_DECL_EXPORT
void ritual_set_15QIpPacketHeader11endOfRecord(
    QIpPacketHeader *self,
    bool value) {
  self->endOfRecord = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QIpPacketHeader, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QIpPacketHeader() {
  return new QMetaType(QMetaType::fromType<QIpPacketHeader>());
}
