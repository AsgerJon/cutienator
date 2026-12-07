//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/6.12.0/QtNetwork/private/qhttpnetworkconnection_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtNetwork/qtnetworkglobal.h>
#include <QtNetwork/private/qtnetworkglobal_p.h>
#if QT_CONFIG(http)
#if QT_CONFIG(http)
#include <QtNetwork/private/qtnetworkglobal_p.h>
#include <QtNetwork/QtNetwork>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/private/qhttpnetworkconnection_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QHttpNetworkConnectionPrivate::ParseRedirectResult::~ParseRedirectResult(
//      )
extern "C" Q_DECL_EXPORT
void ritual_ZN29QHttpNetworkConnectionPrivate19ParseRedirectResultD1Ev(
    QHttpNetworkConnectionPrivate::ParseRedirectResult *self) {
  delete self;
}

#endif  // QT_CONFIG(http)
#endif  // QT_CONFIG(http)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(http)
#if QT_CONFIG(http)
#include <QtCore/qurl.h>

//  QHttpNetworkConnectionPrivate::ParseRedirectResult::ParseRedirectResult()
extern "C" Q_DECL_EXPORT
QHttpNetworkConnectionPrivate::ParseRedirectResult *ritual_ZN29QHttpNetworkConnectionPrivate19ParseRedirectResultC1Ev() {
  return new QHttpNetworkConnectionPrivate::ParseRedirectResult();
}

//  QHttpNetworkConnectionPrivate::ParseRedirectResult::ParseRedirectResult(c
//      onst QHttpNetworkConnectionPrivate::ParseRedirectResult &other)
extern "C" Q_DECL_EXPORT
QHttpNetworkConnectionPrivate::ParseRedirectResult *ritual_ZN29QHttpNetworkConnectionPrivate19ParseRedirectResultC1ERKS0_(
    const QHttpNetworkConnectionPrivate::ParseRedirectResult *other) {
  return new QHttpNetworkConnectionPrivate::ParseRedirectResult(*other);
}

//  reads the data member QUrl
//      QHttpNetworkConnectionPrivate::ParseRedirectResult::redirectUrl
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_29QHttpNetworkConnectionPrivate19ParseRedirectResult11redirectUrl(
    QHttpNetworkConnectionPrivate::ParseRedirectResult *self) {
  return &self->redirectUrl;
}

//  writes the data member QUrl
//      QHttpNetworkConnectionPrivate::ParseRedirectResult::redirectUrl
extern "C" Q_DECL_EXPORT
void ritual_set_29QHttpNetworkConnectionPrivate19ParseRedirectResult11redirectUrl(
    QHttpNetworkConnectionPrivate::ParseRedirectResult *self,
    const QUrl *value) {
  self->redirectUrl = *value;
}

//  reads the data member QNetworkReply::NetworkError
//      QHttpNetworkConnectionPrivate::ParseRedirectResult::errorCode
extern "C" Q_DECL_EXPORT
QNetworkReply::NetworkError ritual_get_29QHttpNetworkConnectionPrivate19ParseRedirectResult9errorCode(
    QHttpNetworkConnectionPrivate::ParseRedirectResult *self) {
  return self->errorCode;
}

//  writes the data member QNetworkReply::NetworkError
//      QHttpNetworkConnectionPrivate::ParseRedirectResult::errorCode
extern "C" Q_DECL_EXPORT
void ritual_set_29QHttpNetworkConnectionPrivate19ParseRedirectResult9errorCode(
    QHttpNetworkConnectionPrivate::ParseRedirectResult *self,
    QNetworkReply::NetworkError value) {
  self->errorCode = value;
}

#endif  // QT_CONFIG(http)
#endif  // QT_CONFIG(http)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(http)
#if QT_CONFIG(http)

//  the QMetaType of QHttpNetworkConnectionPrivate::ParseRedirectResult, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QHttpNetworkConnectionPrivate_ParseRedirectResult() {
  return new QMetaType(QMetaType::fromType<QHttpNetworkConnectionPrivate::ParseRedirectResult>());
}

#endif  // QT_CONFIG(http)
#endif  // QT_CONFIG(http)
