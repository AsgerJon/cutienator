//  Written by hand on 2026-12-17, whole, and kept by hand; see
//  bin/dev_tooling/by_hand.txt. Qt declares
//  QQuickWebEngineAuthenticationDialogRequest in
//  QtWebEngineQuick/private/qquickwebenginedialogrequests_p.h. Its objects
//  are Qt's, and a QQuickWebEngineView hands them out: an eldritch class.
//  What it has is read, set and called by the names its meta object gives,
//  so nothing here needs that header.
#include <QtWebEngineQuick/QtWebEngineQuick>
#include <QtCore/qmetaobject.h>
#include <QtCore/qobject.h>
#include <QtCore/qstring.h>
#include <QtCore/qurl.h>
#include <QtCore/qvariant.h>

//  QUrl QQuickWebEngineAuthenticationDialogRequest::url() const
extern "C" Q_DECL_EXPORT
QUrl *ritual_cute_web_authentication_url(const QObject *self) {
  return new QUrl(self->property("url").value<QUrl>());
}

//  QString QQuickWebEngineAuthenticationDialogRequest::realm() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_web_authentication_realm(const QObject *self) {
  return new QString(self->property("realm").value<QString>());
}

//  QString QQuickWebEngineAuthenticationDialogRequest::proxyHost() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_web_authentication_proxy_host(const QObject *self) {
  return new QString(self->property("proxyHost").value<QString>());
}

//  QQuickWebEngineAuthenticationDialogRequest::AuthenticationType
//      QQuickWebEngineAuthenticationDialogRequest::type() const
extern "C" Q_DECL_EXPORT
int ritual_cute_web_authentication_type(const QObject *self) {
  return self->property("type").toInt();
}

//  bool QQuickWebEngineAuthenticationDialogRequest::isAccepted() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_web_authentication_is_accepted(const QObject *self) {
  return self->property("accepted").toBool();
}

//  void QQuickWebEngineAuthenticationDialogRequest::setAccepted(bool value)
extern "C" Q_DECL_EXPORT
void ritual_cute_web_authentication_set_accepted(QObject *self, bool value) {
  self->setProperty("accepted", value);
}

//  void QQuickWebEngineAuthenticationDialogRequest::dialogAccept(const
//      QString &user, const QString &password)
extern "C" Q_DECL_EXPORT
void ritual_cute_web_authentication_dialog_accept(
    QObject *self,
    const QString *user,
    const QString *password) {
  QMetaObject::invokeMethod(
      self, "dialogAccept", Qt::DirectConnection,
      Q_ARG(QString, *user), Q_ARG(QString, *password));
}

//  void QQuickWebEngineAuthenticationDialogRequest::dialogReject()
extern "C" Q_DECL_EXPORT
void ritual_cute_web_authentication_dialog_reject(QObject *self) {
  QMetaObject::invokeMethod(
      self, "dialogReject", Qt::DirectConnection);
}
