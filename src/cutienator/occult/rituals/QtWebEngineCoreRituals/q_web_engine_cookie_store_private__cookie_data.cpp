//  Written by dev_tooling.RitualGenerator from the records of
//  QtWebEngineCore/6.12.0/QtWebEngineCore/private/qwebenginecookiestore_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtWebEngineCore/6.12.0/QtWebEngineCore/private/qtwebenginecoreglobal_p.h>
#include <QtWebEngineCore/QtWebEngineCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWebEngineCore/6.12.0/QtWebEngineCore/private/qwebenginecookiestore_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/qnetworkcookie.h>
#include <QtCore/qurl.h>

//  QWebEngineCookieStorePrivate::CookieData::CookieData()
extern "C" Q_DECL_EXPORT
QWebEngineCookieStorePrivate::CookieData *ritual_ZN28QWebEngineCookieStorePrivate10CookieDataC1Ev() {
  return new QWebEngineCookieStorePrivate::CookieData();
}

//  reads the data member bool
//      QWebEngineCookieStorePrivate::CookieData::wasDelete
extern "C" Q_DECL_EXPORT
bool ritual_get_28QWebEngineCookieStorePrivate10CookieData9wasDelete(
    QWebEngineCookieStorePrivate::CookieData *self) {
  return self->wasDelete;
}

//  writes the data member bool
//      QWebEngineCookieStorePrivate::CookieData::wasDelete
extern "C" Q_DECL_EXPORT
void ritual_set_28QWebEngineCookieStorePrivate10CookieData9wasDelete(
    QWebEngineCookieStorePrivate::CookieData *self,
    bool value) {
  self->wasDelete = value;
}

//  reads the data member QNetworkCookie
//      QWebEngineCookieStorePrivate::CookieData::cookie
extern "C" Q_DECL_EXPORT
QNetworkCookie *ritual_get_28QWebEngineCookieStorePrivate10CookieData6cookie(
    QWebEngineCookieStorePrivate::CookieData *self) {
  return &self->cookie;
}

//  writes the data member QNetworkCookie
//      QWebEngineCookieStorePrivate::CookieData::cookie
extern "C" Q_DECL_EXPORT
void ritual_set_28QWebEngineCookieStorePrivate10CookieData6cookie(
    QWebEngineCookieStorePrivate::CookieData *self,
    const QNetworkCookie *value) {
  self->cookie = *value;
}

//  reads the data member QUrl
//      QWebEngineCookieStorePrivate::CookieData::origin
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_28QWebEngineCookieStorePrivate10CookieData6origin(
    QWebEngineCookieStorePrivate::CookieData *self) {
  return &self->origin;
}

//  writes the data member QUrl
//      QWebEngineCookieStorePrivate::CookieData::origin
extern "C" Q_DECL_EXPORT
void ritual_set_28QWebEngineCookieStorePrivate10CookieData6origin(
    QWebEngineCookieStorePrivate::CookieData *self,
    const QUrl *value) {
  self->origin = *value;
}
