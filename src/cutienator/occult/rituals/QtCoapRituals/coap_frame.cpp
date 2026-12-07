//  Written by dev_tooling.RitualGenerator from the records of
//  QtCoap/6.12.0/QtCoap/private/qcoapconnection_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCoap/QtCoap>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCoap/private/qcoapconnection_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <QtCore/qstring.h>

//  CoapFrame::CoapFrame(const QByteArray &pdu, const QString &hostName,
//      quint16 portNumber)
extern "C" Q_DECL_EXPORT
CoapFrame *ritual_ZN9CoapFrameC1ERK10QByteArrayRK7QStringt(
    const QByteArray *pdu,
    const QString *hostName,
    quint16 portNumber) {
  return new CoapFrame(*pdu, *hostName, portNumber);
}

//  CoapFrame::~CoapFrame()
extern "C" Q_DECL_EXPORT
void ritual_ZN9CoapFrameD1Ev(CoapFrame *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  CoapFrame::CoapFrame(const CoapFrame &other)
extern "C" Q_DECL_EXPORT
CoapFrame *ritual_ZN9CoapFrameC1ERKS_(const CoapFrame *other) {
  return new CoapFrame(*other);
}

//  reads the data member QByteArray CoapFrame::currentPdu
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_9CoapFrame10currentPdu(CoapFrame *self) {
  return &self->currentPdu;
}

//  writes the data member QByteArray CoapFrame::currentPdu
extern "C" Q_DECL_EXPORT
void ritual_set_9CoapFrame10currentPdu(
    CoapFrame *self,
    const QByteArray *value) {
  self->currentPdu = *value;
}

//  reads the data member QString CoapFrame::host
extern "C" Q_DECL_EXPORT
QString *ritual_get_9CoapFrame4host(CoapFrame *self) {
  return new QString(self->host);
}

//  writes the data member QString CoapFrame::host
extern "C" Q_DECL_EXPORT
void ritual_set_9CoapFrame4host(CoapFrame *self, const QString *value) {
  self->host = *value;
}

//  reads the data member quint16 CoapFrame::port
extern "C" Q_DECL_EXPORT
quint16 ritual_get_9CoapFrame4port(CoapFrame *self) {
  return self->port;
}

//  writes the data member quint16 CoapFrame::port
extern "C" Q_DECL_EXPORT
void ritual_set_9CoapFrame4port(CoapFrame *self, quint16 value) {
  self->port = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of CoapFrame, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_CoapFrame() {
  return new QMetaType(QMetaType::fromType<CoapFrame>());
}
