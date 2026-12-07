//  Written by dev_tooling.RitualGenerator from the records of
//  QtSerialBus/6.12.0/QtSerialBus/private/qmodbusclient_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtSerialBus/QtSerialBus>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSerialBus/private/qmodbusclient_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSerialBus/qmodbuspdu.h>
#include <QtSerialBus/qmodbusdataunit.h>

//  QModbusClientPrivate::QueueElement::QueueElement()
extern "C" Q_DECL_EXPORT
QModbusClientPrivate::QueueElement *ritual_ZN20QModbusClientPrivate12QueueElementC1Ev() {
  return new QModbusClientPrivate::QueueElement();
}

//  QModbusClientPrivate::QueueElement::QueueElement(QModbusReply *r, const
//      QModbusRequest &req, const QModbusDataUnit &u, int num, int timeout)
extern "C" Q_DECL_EXPORT
QModbusClientPrivate::QueueElement *ritual_ZN20QModbusClientPrivate12QueueElementC1EP12QModbusReplyRK14QModbusRequestRK15QModbusDataUnitii(
    QModbusReply *r,
    const QModbusRequest *req,
    const QModbusDataUnit *u,
    int num,
    int timeout) {
  return new QModbusClientPrivate::QueueElement(r, *req, *u, num, timeout);
}

//  bool QModbusClientPrivate::QueueElement::operator==(const QueueElement
//      &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK20QModbusClientPrivate12QueueElementeqERKS0_(
    const QModbusClientPrivate::QueueElement *self,
    const QModbusClientPrivate::QueueElement *other) {
  return self->operator==(*other);
}

//  QModbusClientPrivate::QueueElement::~QueueElement()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QModbusClientPrivate12QueueElementD1Ev(
    QModbusClientPrivate::QueueElement *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>

//  QModbusClientPrivate::QueueElement::QueueElement(const
//      QModbusClientPrivate::QueueElement &other)
extern "C" Q_DECL_EXPORT
QModbusClientPrivate::QueueElement *ritual_ZN20QModbusClientPrivate12QueueElementC1ERKS0_(
    const QModbusClientPrivate::QueueElement *other) {
  return new QModbusClientPrivate::QueueElement(*other);
}

//  reads the data member QModbusRequest
//      QModbusClientPrivate::QueueElement::requestPdu
extern "C" Q_DECL_EXPORT
QModbusRequest *ritual_get_20QModbusClientPrivate12QueueElement10requestPdu(
    QModbusClientPrivate::QueueElement *self) {
  return &self->requestPdu;
}

//  writes the data member QModbusRequest
//      QModbusClientPrivate::QueueElement::requestPdu
extern "C" Q_DECL_EXPORT
void ritual_set_20QModbusClientPrivate12QueueElement10requestPdu(
    QModbusClientPrivate::QueueElement *self,
    const QModbusRequest *value) {
  self->requestPdu = *value;
}

//  reads the data member QModbusDataUnit
//      QModbusClientPrivate::QueueElement::unit
extern "C" Q_DECL_EXPORT
QModbusDataUnit *ritual_get_20QModbusClientPrivate12QueueElement4unit(
    QModbusClientPrivate::QueueElement *self) {
  return &self->unit;
}

//  writes the data member QModbusDataUnit
//      QModbusClientPrivate::QueueElement::unit
extern "C" Q_DECL_EXPORT
void ritual_set_20QModbusClientPrivate12QueueElement4unit(
    QModbusClientPrivate::QueueElement *self,
    const QModbusDataUnit *value) {
  self->unit = *value;
}

//  reads the data member int
//      QModbusClientPrivate::QueueElement::numberOfRetries
extern "C" Q_DECL_EXPORT
int ritual_get_20QModbusClientPrivate12QueueElement15numberOfRetries(
    QModbusClientPrivate::QueueElement *self) {
  return self->numberOfRetries;
}

//  writes the data member int
//      QModbusClientPrivate::QueueElement::numberOfRetries
extern "C" Q_DECL_EXPORT
void ritual_set_20QModbusClientPrivate12QueueElement15numberOfRetries(
    QModbusClientPrivate::QueueElement *self,
    int value) {
  self->numberOfRetries = value;
}

//  reads the data member QByteArray QModbusClientPrivate::QueueElement::adu
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_20QModbusClientPrivate12QueueElement3adu(
    QModbusClientPrivate::QueueElement *self) {
  return &self->adu;
}

//  writes the data member QByteArray QModbusClientPrivate::QueueElement::adu
extern "C" Q_DECL_EXPORT
void ritual_set_20QModbusClientPrivate12QueueElement3adu(
    QModbusClientPrivate::QueueElement *self,
    const QByteArray *value) {
  self->adu = *value;
}

//  reads the data member qint64
//      QModbusClientPrivate::QueueElement::bytesWritten
extern "C" Q_DECL_EXPORT
qint64 ritual_get_20QModbusClientPrivate12QueueElement12bytesWritten(
    QModbusClientPrivate::QueueElement *self) {
  return self->bytesWritten;
}

//  writes the data member qint64
//      QModbusClientPrivate::QueueElement::bytesWritten
extern "C" Q_DECL_EXPORT
void ritual_set_20QModbusClientPrivate12QueueElement12bytesWritten(
    QModbusClientPrivate::QueueElement *self,
    qint64 value) {
  self->bytesWritten = value;
}

//  reads the data member qint32
//      QModbusClientPrivate::QueueElement::m_timerId
extern "C" Q_DECL_EXPORT
qint32 ritual_get_20QModbusClientPrivate12QueueElement9m_timerId(
    QModbusClientPrivate::QueueElement *self) {
  return self->m_timerId;
}

//  writes the data member qint32
//      QModbusClientPrivate::QueueElement::m_timerId
extern "C" Q_DECL_EXPORT
void ritual_set_20QModbusClientPrivate12QueueElement9m_timerId(
    QModbusClientPrivate::QueueElement *self,
    qint32 value) {
  self->m_timerId = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtSerialBus/qmodbusreply.h>
#include <QtCore/qtimer.h>

//  reads the data member QPointer<QModbusReply>
//      QModbusClientPrivate::QueueElement::reply
extern "C" Q_DECL_EXPORT
QModbusReply *ritual_get_20QModbusClientPrivate12QueueElement5reply(
    QModbusClientPrivate::QueueElement *self) {
  return (self->reply).data();
}

//  writes the data member QPointer<QModbusReply>
//      QModbusClientPrivate::QueueElement::reply
extern "C" Q_DECL_EXPORT
void ritual_set_20QModbusClientPrivate12QueueElement5reply(
    QModbusClientPrivate::QueueElement *self,
    QModbusReply *value) {
  self->reply = QPointer<QModbusReply>(value);
}

//  reads the data member QSharedPointer<QTimer>
//      QModbusClientPrivate::QueueElement::timer
extern "C" Q_DECL_EXPORT
QSharedPointer<QTimer> *ritual_get_20QModbusClientPrivate12QueueElement5timer(
    QModbusClientPrivate::QueueElement *self) {
  return new QSharedPointer<QTimer>(self->timer);
}

//  writes the data member QSharedPointer<QTimer>
//      QModbusClientPrivate::QueueElement::timer
extern "C" Q_DECL_EXPORT
void ritual_set_20QModbusClientPrivate12QueueElement5timer(
    QModbusClientPrivate::QueueElement *self,
    const QSharedPointer<QTimer> *value) {
  self->timer = value ? *value : QSharedPointer<QTimer>();
}

//  a QSharedPointer<QTimer> Python holds (get)
extern "C" Q_DECL_EXPORT
QTimer *ritual_get_QModbusClientPrivate_QueueElement__qsp_QTimer(
    QSharedPointer<QTimer> *self) {
  return self->get();
}

//  a QSharedPointer<QTimer> Python holds (share)
extern "C" Q_DECL_EXPORT
QSharedPointer<QTimer> *ritual_share_QModbusClientPrivate_QueueElement__qsp_QTimer(
    QTimer *self) {
  return new QSharedPointer<QTimer>(self);
}

//  a QSharedPointer<QTimer> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_QModbusClientPrivate_QueueElement__qsp_QTimer(
    QSharedPointer<QTimer> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QModbusClientPrivate::QueueElement, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QModbusClientPrivate_QueueElement() {
  return new QMetaType(QMetaType::fromType<QModbusClientPrivate::QueueElement>());
}
