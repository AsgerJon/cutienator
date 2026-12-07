//  Written by dev_tooling.RitualGenerator from the records of
//  QtWebEngineCore/6.12.0/QtWebEngineCore/private/qwebenginecookiestore_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtWebEngineCore/private/qtwebenginecoreglobal_p.h>
#include <QtWebEngineCore/qwebenginecookiestore.h>
#include <QtWebEngineCore/QtWebEngineCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWebEngineCore/private/qwebenginecookiestore_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/qnetworkcookie.h>
#include <QtCore/qurl.h>

//  QWebEngineCookieStore *QWebEngineCookieStorePrivate::q_func()
extern "C" Q_DECL_EXPORT
QWebEngineCookieStore *ritual_ZN28QWebEngineCookieStorePrivate6q_funcEv(
    QWebEngineCookieStorePrivate *self) {
  return self->q_func();
}

//  const QWebEngineCookieStore *QWebEngineCookieStorePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QWebEngineCookieStore *ritual_ZNK28QWebEngineCookieStorePrivate6q_funcEv(
    const QWebEngineCookieStorePrivate *self) {
  return self->q_func();
}

//  QWebEngineCookieStorePrivate::QWebEngineCookieStorePrivate(QWebEngineCook
//      ieStore *q)
extern "C" Q_DECL_EXPORT
QWebEngineCookieStorePrivate *ritual_ZN28QWebEngineCookieStorePrivateC1EP21QWebEngineCookieStore(
    QWebEngineCookieStore *q) {
  return new QWebEngineCookieStorePrivate(q);
}

//  void QWebEngineCookieStorePrivate::processPendingUserCookies()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QWebEngineCookieStorePrivate25processPendingUserCookiesEv(
    QWebEngineCookieStorePrivate *self) {
  self->processPendingUserCookies();
}

//  void QWebEngineCookieStorePrivate::rejectPendingUserCookies()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QWebEngineCookieStorePrivate24rejectPendingUserCookiesEv(
    QWebEngineCookieStorePrivate *self) {
  self->rejectPendingUserCookies();
}

//  void QWebEngineCookieStorePrivate::setCookie(const QNetworkCookie
//      &cookie, const QUrl &origin)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QWebEngineCookieStorePrivate9setCookieERK14QNetworkCookieRK4QUrl(
    QWebEngineCookieStorePrivate *self,
    const QNetworkCookie *cookie,
    const QUrl *origin) {
  self->setCookie(*cookie, *origin);
}

//  void QWebEngineCookieStorePrivate::deleteCookie(const QNetworkCookie
//      &cookie, const QUrl &url)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QWebEngineCookieStorePrivate12deleteCookieERK14QNetworkCookieRK4QUrl(
    QWebEngineCookieStorePrivate *self,
    const QNetworkCookie *cookie,
    const QUrl *url) {
  self->deleteCookie(*cookie, *url);
}

//  void QWebEngineCookieStorePrivate::deleteSessionCookies()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QWebEngineCookieStorePrivate20deleteSessionCookiesEv(
    QWebEngineCookieStorePrivate *self) {
  self->deleteSessionCookies();
}

//  void QWebEngineCookieStorePrivate::deleteAllCookies()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QWebEngineCookieStorePrivate16deleteAllCookiesEv(
    QWebEngineCookieStorePrivate *self) {
  self->deleteAllCookies();
}

//  void QWebEngineCookieStorePrivate::getAllCookies()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QWebEngineCookieStorePrivate13getAllCookiesEv(
    QWebEngineCookieStorePrivate *self) {
  self->getAllCookies();
}

//  bool QWebEngineCookieStorePrivate::canAccessCookies(const QUrl
//      &firstPartyUrl, const QUrl &url) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK28QWebEngineCookieStorePrivate16canAccessCookiesERK4QUrlS2_(
    const QWebEngineCookieStorePrivate *self,
    const QUrl *firstPartyUrl,
    const QUrl *url) {
  return self->canAccessCookies(*firstPartyUrl, *url);
}

//  void QWebEngineCookieStorePrivate::onCookieChanged(const QNetworkCookie
//      &cookie, bool removed)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QWebEngineCookieStorePrivate15onCookieChangedERK14QNetworkCookieb(
    QWebEngineCookieStorePrivate *self,
    const QNetworkCookie *cookie,
    bool removed) {
  self->onCookieChanged(*cookie, removed);
}

//  QWebEngineCookieStorePrivate::~QWebEngineCookieStorePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QWebEngineCookieStorePrivateD1Ev(
    QWebEngineCookieStorePrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QWebEngineCookieStorePrivate::QWebEngineCookieStorePrivate(const
//      QWebEngineCookieStorePrivate &other)
extern "C" Q_DECL_EXPORT
QWebEngineCookieStorePrivate *ritual_ZN28QWebEngineCookieStorePrivateC1ERKS_(
    const QWebEngineCookieStorePrivate *other) {
  return new QWebEngineCookieStorePrivate(*other);
}

//  reads the data member QWebEngineCookieStore *
//      QWebEngineCookieStorePrivate::q_ptr
extern "C" Q_DECL_EXPORT
QWebEngineCookieStore *ritual_get_28QWebEngineCookieStorePrivate5q_ptr(
    QWebEngineCookieStorePrivate *self) {
  return self->q_ptr;
}

//  writes the data member QWebEngineCookieStore *
//      QWebEngineCookieStorePrivate::q_ptr
extern "C" Q_DECL_EXPORT
void ritual_set_28QWebEngineCookieStorePrivate5q_ptr(
    QWebEngineCookieStorePrivate *self,
    QWebEngineCookieStore *value) {
  self->q_ptr = value;
}

//  reads the data member bool
//      QWebEngineCookieStorePrivate::m_deleteSessionCookiesPending
extern "C" Q_DECL_EXPORT
bool ritual_get_28QWebEngineCookieStorePrivate29m_deleteSessionCookiesPending(
    QWebEngineCookieStorePrivate *self) {
  return self->m_deleteSessionCookiesPending;
}

//  writes the data member bool
//      QWebEngineCookieStorePrivate::m_deleteSessionCookiesPending
extern "C" Q_DECL_EXPORT
void ritual_set_28QWebEngineCookieStorePrivate29m_deleteSessionCookiesPending(
    QWebEngineCookieStorePrivate *self,
    bool value) {
  self->m_deleteSessionCookiesPending = value;
}

//  reads the data member bool
//      QWebEngineCookieStorePrivate::m_deleteAllCookiesPending
extern "C" Q_DECL_EXPORT
bool ritual_get_28QWebEngineCookieStorePrivate25m_deleteAllCookiesPending(
    QWebEngineCookieStorePrivate *self) {
  return self->m_deleteAllCookiesPending;
}

//  writes the data member bool
//      QWebEngineCookieStorePrivate::m_deleteAllCookiesPending
extern "C" Q_DECL_EXPORT
void ritual_set_28QWebEngineCookieStorePrivate25m_deleteAllCookiesPending(
    QWebEngineCookieStorePrivate *self,
    bool value) {
  self->m_deleteAllCookiesPending = value;
}

//  reads the data member bool
//      QWebEngineCookieStorePrivate::m_getAllCookiesPending
extern "C" Q_DECL_EXPORT
bool ritual_get_28QWebEngineCookieStorePrivate22m_getAllCookiesPending(
    QWebEngineCookieStorePrivate *self) {
  return self->m_getAllCookiesPending;
}

//  writes the data member bool
//      QWebEngineCookieStorePrivate::m_getAllCookiesPending
extern "C" Q_DECL_EXPORT
void ritual_set_28QWebEngineCookieStorePrivate22m_getAllCookiesPending(
    QWebEngineCookieStorePrivate *self,
    bool value) {
  self->m_getAllCookiesPending = value;
}

//  reads the data member QtWebEngineCore::CookieMonsterDelegateQt *
//      QWebEngineCookieStorePrivate::delegate
extern "C" Q_DECL_EXPORT
QtWebEngineCore::CookieMonsterDelegateQt *ritual_get_28QWebEngineCookieStorePrivate8delegate(
    QWebEngineCookieStorePrivate *self) {
  return self->delegate;
}

//  writes the data member QtWebEngineCore::CookieMonsterDelegateQt *
//      QWebEngineCookieStorePrivate::delegate
extern "C" Q_DECL_EXPORT
void ritual_set_28QWebEngineCookieStorePrivate8delegate(
    QWebEngineCookieStorePrivate *self,
    QtWebEngineCore::CookieMonsterDelegateQt *value) {
  self->delegate = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qlist.h>

//  reads the data member QList<CookieData>
//      QWebEngineCookieStorePrivate::m_pendingUserCookies
extern "C" Q_DECL_EXPORT
QList<QWebEngineCookieStorePrivate::CookieData> *ritual_get_28QWebEngineCookieStorePrivate20m_pendingUserCookies(
    QWebEngineCookieStorePrivate *self) {
  return &self->m_pendingUserCookies;
}

//  writes the data member QList<CookieData>
//      QWebEngineCookieStorePrivate::m_pendingUserCookies
extern "C" Q_DECL_EXPORT
void ritual_set_28QWebEngineCookieStorePrivate20m_pendingUserCookies(
    QWebEngineCookieStorePrivate *self,
    const QList<QWebEngineCookieStorePrivate::CookieData> *value) {
  self->m_pendingUserCookies = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QWebEngineCookieStorePrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWebEngineCookieStorePrivate() {
  return new QMetaType(QMetaType::fromType<QWebEngineCookieStorePrivate>());
}
