//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetworkAuth/6.12.0/QtNetworkAuth/private/qabstractoauth2_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtNetworkAuth/QtNetworkAuth>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetworkAuth/private/qabstractoauth2_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QAbstractOAuth2Private::RequestAndBody::~RequestAndBody()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QAbstractOAuth2Private14RequestAndBodyD1Ev(
    QAbstractOAuth2Private::RequestAndBody *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtNetwork/qnetworkrequest.h>
#include <QtCore/qbytearray.h>

//  QAbstractOAuth2Private::RequestAndBody::RequestAndBody()
extern "C" Q_DECL_EXPORT
QAbstractOAuth2Private::RequestAndBody *ritual_ZN22QAbstractOAuth2Private14RequestAndBodyC1Ev() {
  return new QAbstractOAuth2Private::RequestAndBody();
}

//  QAbstractOAuth2Private::RequestAndBody::RequestAndBody(const
//      QAbstractOAuth2Private::RequestAndBody &other)
extern "C" Q_DECL_EXPORT
QAbstractOAuth2Private::RequestAndBody *ritual_ZN22QAbstractOAuth2Private14RequestAndBodyC1ERKS0_(
    const QAbstractOAuth2Private::RequestAndBody *other) {
  return new QAbstractOAuth2Private::RequestAndBody(*other);
}

//  reads the data member QNetworkRequest
//      QAbstractOAuth2Private::RequestAndBody::request
extern "C" Q_DECL_EXPORT
QNetworkRequest *ritual_get_22QAbstractOAuth2Private14RequestAndBody7request(
    QAbstractOAuth2Private::RequestAndBody *self) {
  return &self->request;
}

//  writes the data member QNetworkRequest
//      QAbstractOAuth2Private::RequestAndBody::request
extern "C" Q_DECL_EXPORT
void ritual_set_22QAbstractOAuth2Private14RequestAndBody7request(
    QAbstractOAuth2Private::RequestAndBody *self,
    const QNetworkRequest *value) {
  self->request = *value;
}

//  reads the data member QByteArray
//      QAbstractOAuth2Private::RequestAndBody::body
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_22QAbstractOAuth2Private14RequestAndBody4body(
    QAbstractOAuth2Private::RequestAndBody *self) {
  return &self->body;
}

//  writes the data member QByteArray
//      QAbstractOAuth2Private::RequestAndBody::body
extern "C" Q_DECL_EXPORT
void ritual_set_22QAbstractOAuth2Private14RequestAndBody4body(
    QAbstractOAuth2Private::RequestAndBody *self,
    const QByteArray *value) {
  self->body = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QAbstractOAuth2Private::RequestAndBody, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAbstractOAuth2Private_RequestAndBody() {
  return new QMetaType(QMetaType::fromType<QAbstractOAuth2Private::RequestAndBody>());
}
