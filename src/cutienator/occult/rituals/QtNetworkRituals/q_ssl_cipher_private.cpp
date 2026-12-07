//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/6.12.0/QtNetwork/private/qsslcipher_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtNetwork/qtnetworkglobal.h>
#include <QtNetwork/private/qtnetworkglobal_p.h>
#if QT_CONFIG(ssl)
#include <QtNetwork/private/qtnetworkglobal_p.h>
#include <QtNetwork/QtNetwork>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/private/qsslcipher_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSslCipherPrivate::QSslCipherPrivate()
extern "C" Q_DECL_EXPORT
QSslCipherPrivate *ritual_ZN17QSslCipherPrivateC1Ev() {
  return new QSslCipherPrivate();
}

//  QSslCipherPrivate::~QSslCipherPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSslCipherPrivateD1Ev(QSslCipherPrivate *self) {
  delete self;
}

#endif  // QT_CONFIG(ssl)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(ssl)
#include <QtCore/qstring.h>

//  QSslCipherPrivate::QSslCipherPrivate(const QSslCipherPrivate &other)
extern "C" Q_DECL_EXPORT
QSslCipherPrivate *ritual_ZN17QSslCipherPrivateC1ERKS_(
    const QSslCipherPrivate *other) {
  return new QSslCipherPrivate(*other);
}

//  reads the data member bool QSslCipherPrivate::isNull
extern "C" Q_DECL_EXPORT
bool ritual_get_17QSslCipherPrivate6isNull(QSslCipherPrivate *self) {
  return self->isNull;
}

//  writes the data member bool QSslCipherPrivate::isNull
extern "C" Q_DECL_EXPORT
void ritual_set_17QSslCipherPrivate6isNull(
    QSslCipherPrivate *self,
    bool value) {
  self->isNull = value;
}

//  reads the data member QString QSslCipherPrivate::name
extern "C" Q_DECL_EXPORT
QString *ritual_get_17QSslCipherPrivate4name(QSslCipherPrivate *self) {
  return new QString(self->name);
}

//  writes the data member QString QSslCipherPrivate::name
extern "C" Q_DECL_EXPORT
void ritual_set_17QSslCipherPrivate4name(
    QSslCipherPrivate *self,
    const QString *value) {
  self->name = *value;
}

//  reads the data member int QSslCipherPrivate::supportedBits
extern "C" Q_DECL_EXPORT
int ritual_get_17QSslCipherPrivate13supportedBits(QSslCipherPrivate *self) {
  return self->supportedBits;
}

//  writes the data member int QSslCipherPrivate::supportedBits
extern "C" Q_DECL_EXPORT
void ritual_set_17QSslCipherPrivate13supportedBits(
    QSslCipherPrivate *self,
    int value) {
  self->supportedBits = value;
}

//  reads the data member int QSslCipherPrivate::bits
extern "C" Q_DECL_EXPORT
int ritual_get_17QSslCipherPrivate4bits(QSslCipherPrivate *self) {
  return self->bits;
}

//  writes the data member int QSslCipherPrivate::bits
extern "C" Q_DECL_EXPORT
void ritual_set_17QSslCipherPrivate4bits(
    QSslCipherPrivate *self,
    int value) {
  self->bits = value;
}

//  reads the data member QString QSslCipherPrivate::keyExchangeMethod
extern "C" Q_DECL_EXPORT
QString *ritual_get_17QSslCipherPrivate17keyExchangeMethod(
    QSslCipherPrivate *self) {
  return new QString(self->keyExchangeMethod);
}

//  writes the data member QString QSslCipherPrivate::keyExchangeMethod
extern "C" Q_DECL_EXPORT
void ritual_set_17QSslCipherPrivate17keyExchangeMethod(
    QSslCipherPrivate *self,
    const QString *value) {
  self->keyExchangeMethod = *value;
}

//  reads the data member QString QSslCipherPrivate::authenticationMethod
extern "C" Q_DECL_EXPORT
QString *ritual_get_17QSslCipherPrivate20authenticationMethod(
    QSslCipherPrivate *self) {
  return new QString(self->authenticationMethod);
}

//  writes the data member QString QSslCipherPrivate::authenticationMethod
extern "C" Q_DECL_EXPORT
void ritual_set_17QSslCipherPrivate20authenticationMethod(
    QSslCipherPrivate *self,
    const QString *value) {
  self->authenticationMethod = *value;
}

//  reads the data member QString QSslCipherPrivate::encryptionMethod
extern "C" Q_DECL_EXPORT
QString *ritual_get_17QSslCipherPrivate16encryptionMethod(
    QSslCipherPrivate *self) {
  return new QString(self->encryptionMethod);
}

//  writes the data member QString QSslCipherPrivate::encryptionMethod
extern "C" Q_DECL_EXPORT
void ritual_set_17QSslCipherPrivate16encryptionMethod(
    QSslCipherPrivate *self,
    const QString *value) {
  self->encryptionMethod = *value;
}

//  reads the data member bool QSslCipherPrivate::exportable
extern "C" Q_DECL_EXPORT
bool ritual_get_17QSslCipherPrivate10exportable(QSslCipherPrivate *self) {
  return self->exportable;
}

//  writes the data member bool QSslCipherPrivate::exportable
extern "C" Q_DECL_EXPORT
void ritual_set_17QSslCipherPrivate10exportable(
    QSslCipherPrivate *self,
    bool value) {
  self->exportable = value;
}

//  reads the data member QString QSslCipherPrivate::protocolString
extern "C" Q_DECL_EXPORT
QString *ritual_get_17QSslCipherPrivate14protocolString(
    QSslCipherPrivate *self) {
  return new QString(self->protocolString);
}

//  writes the data member QString QSslCipherPrivate::protocolString
extern "C" Q_DECL_EXPORT
void ritual_set_17QSslCipherPrivate14protocolString(
    QSslCipherPrivate *self,
    const QString *value) {
  self->protocolString = *value;
}

//  reads the data member QSsl::SslProtocol QSslCipherPrivate::protocol
extern "C" Q_DECL_EXPORT
QSsl::SslProtocol ritual_get_17QSslCipherPrivate8protocol(
    QSslCipherPrivate *self) {
  return self->protocol;
}

//  writes the data member QSsl::SslProtocol QSslCipherPrivate::protocol
extern "C" Q_DECL_EXPORT
void ritual_set_17QSslCipherPrivate8protocol(
    QSslCipherPrivate *self,
    QSsl::SslProtocol value) {
  self->protocol = value;
}

#endif  // QT_CONFIG(ssl)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(ssl)

//  the QMetaType of QSslCipherPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSslCipherPrivate() {
  return new QMetaType(QMetaType::fromType<QSslCipherPrivate>());
}

#endif  // QT_CONFIG(ssl)
