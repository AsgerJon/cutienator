//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/6.12.0/QtNetwork/private/qnetworkcookie_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtNetwork/6.12.0/QtNetwork/private/qtnetworkglobal_p.h>
#include <QtNetwork/QtNetwork>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/6.12.0/QtNetwork/private/qnetworkcookie_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QNetworkCookiePrivate::QNetworkCookiePrivate()
extern "C" Q_DECL_EXPORT
QNetworkCookiePrivate *ritual_ZN21QNetworkCookiePrivateC1Ev() {
  return new QNetworkCookiePrivate();
}

//  QNetworkCookiePrivate::~QNetworkCookiePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QNetworkCookiePrivateD1Ev(QNetworkCookiePrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qdatetime.h>
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>

//  QNetworkCookiePrivate::QNetworkCookiePrivate(const QNetworkCookiePrivate
//      &other)
extern "C" Q_DECL_EXPORT
QNetworkCookiePrivate *ritual_ZN21QNetworkCookiePrivateC1ERKS_(
    const QNetworkCookiePrivate *other) {
  return new QNetworkCookiePrivate(*other);
}

//  reads the data member QDateTime QNetworkCookiePrivate::expirationDate
extern "C" Q_DECL_EXPORT
QDateTime *ritual_get_21QNetworkCookiePrivate14expirationDate(
    QNetworkCookiePrivate *self) {
  return &self->expirationDate;
}

//  writes the data member QDateTime QNetworkCookiePrivate::expirationDate
extern "C" Q_DECL_EXPORT
void ritual_set_21QNetworkCookiePrivate14expirationDate(
    QNetworkCookiePrivate *self,
    const QDateTime *value) {
  self->expirationDate = *value;
}

//  reads the data member QString QNetworkCookiePrivate::domain
extern "C" Q_DECL_EXPORT
QString *ritual_get_21QNetworkCookiePrivate6domain(
    QNetworkCookiePrivate *self) {
  return new QString(self->domain);
}

//  writes the data member QString QNetworkCookiePrivate::domain
extern "C" Q_DECL_EXPORT
void ritual_set_21QNetworkCookiePrivate6domain(
    QNetworkCookiePrivate *self,
    const QString *value) {
  self->domain = *value;
}

//  reads the data member QString QNetworkCookiePrivate::path
extern "C" Q_DECL_EXPORT
QString *ritual_get_21QNetworkCookiePrivate4path(
    QNetworkCookiePrivate *self) {
  return new QString(self->path);
}

//  writes the data member QString QNetworkCookiePrivate::path
extern "C" Q_DECL_EXPORT
void ritual_set_21QNetworkCookiePrivate4path(
    QNetworkCookiePrivate *self,
    const QString *value) {
  self->path = *value;
}

//  reads the data member QString QNetworkCookiePrivate::comment
extern "C" Q_DECL_EXPORT
QString *ritual_get_21QNetworkCookiePrivate7comment(
    QNetworkCookiePrivate *self) {
  return new QString(self->comment);
}

//  writes the data member QString QNetworkCookiePrivate::comment
extern "C" Q_DECL_EXPORT
void ritual_set_21QNetworkCookiePrivate7comment(
    QNetworkCookiePrivate *self,
    const QString *value) {
  self->comment = *value;
}

//  reads the data member QByteArray QNetworkCookiePrivate::name
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_21QNetworkCookiePrivate4name(
    QNetworkCookiePrivate *self) {
  return &self->name;
}

//  writes the data member QByteArray QNetworkCookiePrivate::name
extern "C" Q_DECL_EXPORT
void ritual_set_21QNetworkCookiePrivate4name(
    QNetworkCookiePrivate *self,
    const QByteArray *value) {
  self->name = *value;
}

//  reads the data member QByteArray QNetworkCookiePrivate::value
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_21QNetworkCookiePrivate5value(
    QNetworkCookiePrivate *self) {
  return &self->value;
}

//  writes the data member QByteArray QNetworkCookiePrivate::value
extern "C" Q_DECL_EXPORT
void ritual_set_21QNetworkCookiePrivate5value(
    QNetworkCookiePrivate *self,
    const QByteArray *value) {
  self->value = *value;
}

//  reads the data member QNetworkCookie::SameSite
//      QNetworkCookiePrivate::sameSite
extern "C" Q_DECL_EXPORT
QNetworkCookie::SameSite ritual_get_21QNetworkCookiePrivate8sameSite(
    QNetworkCookiePrivate *self) {
  return self->sameSite;
}

//  writes the data member QNetworkCookie::SameSite
//      QNetworkCookiePrivate::sameSite
extern "C" Q_DECL_EXPORT
void ritual_set_21QNetworkCookiePrivate8sameSite(
    QNetworkCookiePrivate *self,
    QNetworkCookie::SameSite value) {
  self->sameSite = value;
}

//  reads the data member bool QNetworkCookiePrivate::secure
extern "C" Q_DECL_EXPORT
bool ritual_get_21QNetworkCookiePrivate6secure(QNetworkCookiePrivate *self) {
  return self->secure;
}

//  writes the data member bool QNetworkCookiePrivate::secure
extern "C" Q_DECL_EXPORT
void ritual_set_21QNetworkCookiePrivate6secure(
    QNetworkCookiePrivate *self,
    bool value) {
  self->secure = value;
}

//  reads the data member bool QNetworkCookiePrivate::httpOnly
extern "C" Q_DECL_EXPORT
bool ritual_get_21QNetworkCookiePrivate8httpOnly(
    QNetworkCookiePrivate *self) {
  return self->httpOnly;
}

//  writes the data member bool QNetworkCookiePrivate::httpOnly
extern "C" Q_DECL_EXPORT
void ritual_set_21QNetworkCookiePrivate8httpOnly(
    QNetworkCookiePrivate *self,
    bool value) {
  self->httpOnly = value;
}
