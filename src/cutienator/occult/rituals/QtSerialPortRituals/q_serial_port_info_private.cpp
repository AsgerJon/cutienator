//  Written by dev_tooling.RitualGenerator from the records of
//  QtSerialPort/6.12.0/QtSerialPort/private/qserialportinfo_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtSerialPort/QtSerialPort>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSerialPort/private/qserialportinfo_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSerialPortInfoPrivate::~QSerialPortInfoPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QSerialPortInfoPrivateD1Ev(QSerialPortInfoPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>

//  QSerialPortInfoPrivate::QSerialPortInfoPrivate()
extern "C" Q_DECL_EXPORT
QSerialPortInfoPrivate *ritual_ZN22QSerialPortInfoPrivateC1Ev() {
  return new QSerialPortInfoPrivate();
}

//  QSerialPortInfoPrivate::QSerialPortInfoPrivate(const
//      QSerialPortInfoPrivate &other)
extern "C" Q_DECL_EXPORT
QSerialPortInfoPrivate *ritual_ZN22QSerialPortInfoPrivateC1ERKS_(
    const QSerialPortInfoPrivate *other) {
  return new QSerialPortInfoPrivate(*other);
}

//  reads the data member QString QSerialPortInfoPrivate::portName
extern "C" Q_DECL_EXPORT
QString *ritual_get_22QSerialPortInfoPrivate8portName(
    QSerialPortInfoPrivate *self) {
  return new QString(self->portName);
}

//  writes the data member QString QSerialPortInfoPrivate::portName
extern "C" Q_DECL_EXPORT
void ritual_set_22QSerialPortInfoPrivate8portName(
    QSerialPortInfoPrivate *self,
    const QString *value) {
  self->portName = *value;
}

//  reads the data member QString QSerialPortInfoPrivate::device
extern "C" Q_DECL_EXPORT
QString *ritual_get_22QSerialPortInfoPrivate6device(
    QSerialPortInfoPrivate *self) {
  return new QString(self->device);
}

//  writes the data member QString QSerialPortInfoPrivate::device
extern "C" Q_DECL_EXPORT
void ritual_set_22QSerialPortInfoPrivate6device(
    QSerialPortInfoPrivate *self,
    const QString *value) {
  self->device = *value;
}

//  reads the data member QString QSerialPortInfoPrivate::description
extern "C" Q_DECL_EXPORT
QString *ritual_get_22QSerialPortInfoPrivate11description(
    QSerialPortInfoPrivate *self) {
  return new QString(self->description);
}

//  writes the data member QString QSerialPortInfoPrivate::description
extern "C" Q_DECL_EXPORT
void ritual_set_22QSerialPortInfoPrivate11description(
    QSerialPortInfoPrivate *self,
    const QString *value) {
  self->description = *value;
}

//  reads the data member QString QSerialPortInfoPrivate::manufacturer
extern "C" Q_DECL_EXPORT
QString *ritual_get_22QSerialPortInfoPrivate12manufacturer(
    QSerialPortInfoPrivate *self) {
  return new QString(self->manufacturer);
}

//  writes the data member QString QSerialPortInfoPrivate::manufacturer
extern "C" Q_DECL_EXPORT
void ritual_set_22QSerialPortInfoPrivate12manufacturer(
    QSerialPortInfoPrivate *self,
    const QString *value) {
  self->manufacturer = *value;
}

//  reads the data member QString QSerialPortInfoPrivate::serialNumber
extern "C" Q_DECL_EXPORT
QString *ritual_get_22QSerialPortInfoPrivate12serialNumber(
    QSerialPortInfoPrivate *self) {
  return new QString(self->serialNumber);
}

//  writes the data member QString QSerialPortInfoPrivate::serialNumber
extern "C" Q_DECL_EXPORT
void ritual_set_22QSerialPortInfoPrivate12serialNumber(
    QSerialPortInfoPrivate *self,
    const QString *value) {
  self->serialNumber = *value;
}

//  reads the data member quint16 QSerialPortInfoPrivate::vendorIdentifier
extern "C" Q_DECL_EXPORT
quint16 ritual_get_22QSerialPortInfoPrivate16vendorIdentifier(
    QSerialPortInfoPrivate *self) {
  return self->vendorIdentifier;
}

//  writes the data member quint16 QSerialPortInfoPrivate::vendorIdentifier
extern "C" Q_DECL_EXPORT
void ritual_set_22QSerialPortInfoPrivate16vendorIdentifier(
    QSerialPortInfoPrivate *self,
    quint16 value) {
  self->vendorIdentifier = value;
}

//  reads the data member quint16 QSerialPortInfoPrivate::productIdentifier
extern "C" Q_DECL_EXPORT
quint16 ritual_get_22QSerialPortInfoPrivate17productIdentifier(
    QSerialPortInfoPrivate *self) {
  return self->productIdentifier;
}

//  writes the data member quint16 QSerialPortInfoPrivate::productIdentifier
extern "C" Q_DECL_EXPORT
void ritual_set_22QSerialPortInfoPrivate17productIdentifier(
    QSerialPortInfoPrivate *self,
    quint16 value) {
  self->productIdentifier = value;
}

//  reads the data member bool QSerialPortInfoPrivate::hasVendorIdentifier
extern "C" Q_DECL_EXPORT
bool ritual_get_22QSerialPortInfoPrivate19hasVendorIdentifier(
    QSerialPortInfoPrivate *self) {
  return self->hasVendorIdentifier;
}

//  writes the data member bool QSerialPortInfoPrivate::hasVendorIdentifier
extern "C" Q_DECL_EXPORT
void ritual_set_22QSerialPortInfoPrivate19hasVendorIdentifier(
    QSerialPortInfoPrivate *self,
    bool value) {
  self->hasVendorIdentifier = value;
}

//  reads the data member bool QSerialPortInfoPrivate::hasProductIdentifier
extern "C" Q_DECL_EXPORT
bool ritual_get_22QSerialPortInfoPrivate20hasProductIdentifier(
    QSerialPortInfoPrivate *self) {
  return self->hasProductIdentifier;
}

//  writes the data member bool QSerialPortInfoPrivate::hasProductIdentifier
extern "C" Q_DECL_EXPORT
void ritual_set_22QSerialPortInfoPrivate20hasProductIdentifier(
    QSerialPortInfoPrivate *self,
    bool value) {
  self->hasProductIdentifier = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSerialPortInfoPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSerialPortInfoPrivate() {
  return new QMetaType(QMetaType::fromType<QSerialPortInfoPrivate>());
}
