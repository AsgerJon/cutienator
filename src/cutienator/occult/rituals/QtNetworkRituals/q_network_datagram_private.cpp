//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/6.12.0/QtNetwork/private/qnetworkdatagram_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtNetwork/private/qtnetworkglobal_p.h>
#include <QtNetwork/QtNetwork>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/private/qnetworkdatagram_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <QtNetwork/qhostaddress.h>

//  QNetworkDatagramPrivate::QNetworkDatagramPrivate(const QByteArray &data,
//      const QHostAddress &dstAddr, quint16 port)
extern "C" Q_DECL_EXPORT
QNetworkDatagramPrivate *ritual_ZN23QNetworkDatagramPrivateC1ERK10QByteArrayRK12QHostAddresst(
    const QByteArray *data,
    const QHostAddress *dstAddr,
    quint16 port) {
  return new QNetworkDatagramPrivate(*data, *dstAddr, port);
}

//  QNetworkDatagramPrivate::QNetworkDatagramPrivate(const QByteArray &data,
//      const QIpPacketHeader &header)
extern "C" Q_DECL_EXPORT
QNetworkDatagramPrivate *ritual_ZN23QNetworkDatagramPrivateC1ERK10QByteArrayRK15QIpPacketHeader(
    const QByteArray *data,
    const QIpPacketHeader *header) {
  return new QNetworkDatagramPrivate(*data, *header);
}

//  QNetworkDatagramPrivate::~QNetworkDatagramPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QNetworkDatagramPrivateD1Ev(QNetworkDatagramPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QNetworkDatagramPrivate::QNetworkDatagramPrivate(const
//      QNetworkDatagramPrivate &other)
extern "C" Q_DECL_EXPORT
QNetworkDatagramPrivate *ritual_ZN23QNetworkDatagramPrivateC1ERKS_(
    const QNetworkDatagramPrivate *other) {
  return new QNetworkDatagramPrivate(*other);
}

//  reads the data member QByteArray QNetworkDatagramPrivate::data
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_23QNetworkDatagramPrivate4data(
    QNetworkDatagramPrivate *self) {
  return &self->data;
}

//  writes the data member QByteArray QNetworkDatagramPrivate::data
extern "C" Q_DECL_EXPORT
void ritual_set_23QNetworkDatagramPrivate4data(
    QNetworkDatagramPrivate *self,
    const QByteArray *value) {
  self->data = *value;
}

//  reads the data member QIpPacketHeader QNetworkDatagramPrivate::header
extern "C" Q_DECL_EXPORT
QIpPacketHeader *ritual_get_23QNetworkDatagramPrivate6header(
    QNetworkDatagramPrivate *self) {
  return &self->header;
}

//  writes the data member QIpPacketHeader QNetworkDatagramPrivate::header
extern "C" Q_DECL_EXPORT
void ritual_set_23QNetworkDatagramPrivate6header(
    QNetworkDatagramPrivate *self,
    const QIpPacketHeader *value) {
  self->header = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QNetworkDatagramPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QNetworkDatagramPrivate() {
  return new QMetaType(QMetaType::fromType<QNetworkDatagramPrivate>());
}
