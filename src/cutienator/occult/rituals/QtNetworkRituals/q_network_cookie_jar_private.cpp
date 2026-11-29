//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/6.12.0/QtNetwork/private/qnetworkcookiejar_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtNetwork/6.12.0/QtNetwork/private/qtnetworkglobal_p.h>
#include <QtNetwork/qnetworkcookiejar.h>
#include <QtNetwork/QtNetwork>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/6.12.0/QtNetwork/private/qnetworkcookiejar_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QNetworkCookieJar *QNetworkCookieJarPrivate::q_func()
extern "C" Q_DECL_EXPORT
QNetworkCookieJar *ritual_ZN24QNetworkCookieJarPrivate6q_funcEv(
    QNetworkCookieJarPrivate *self) {
  return self->q_func();
}

//  const QNetworkCookieJar *QNetworkCookieJarPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QNetworkCookieJar *ritual_ZNK24QNetworkCookieJarPrivate6q_funcEv(
    const QNetworkCookieJarPrivate *self) {
  return self->q_func();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtNetwork/qnetworkcookie.h>
#include <QtCore/qlist.h>

//  QNetworkCookieJarPrivate::QNetworkCookieJarPrivate()
extern "C" Q_DECL_EXPORT
QNetworkCookieJarPrivate *ritual_ZN24QNetworkCookieJarPrivateC1Ev() {
  return new QNetworkCookieJarPrivate();
}

//  reads the data member QList<QNetworkCookie>
//      QNetworkCookieJarPrivate::allCookies
extern "C" Q_DECL_EXPORT
QList<QNetworkCookie> *ritual_get_24QNetworkCookieJarPrivate10allCookies(
    QNetworkCookieJarPrivate *self) {
  return &self->allCookies;
}

//  writes the data member QList<QNetworkCookie>
//      QNetworkCookieJarPrivate::allCookies
extern "C" Q_DECL_EXPORT
void ritual_set_24QNetworkCookieJarPrivate10allCookies(
    QNetworkCookieJarPrivate *self,
    const QList<QNetworkCookie> *value) {
  self->allCookies = *value;
}
