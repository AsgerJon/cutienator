//  Written by hand on 2026-12-17, whole, and kept by hand; see
//  bin/dev_tooling/by_hand.txt. Qt declares
//  QQuickWebEngineClientCertificateSelection in
//  QtWebEngineQuick/private/qquickwebengineclientcertificateselection_p.h.
//  Its objects are Qt's, and a QQuickWebEngineView hands them out: an
//  eldritch class. What it has is read, set and called by the names its meta
//  object gives, so nothing here needs that header.
#include <QtWebEngineQuick/QtWebEngineQuick>
#include <QtCore/qmetaobject.h>
#include <QtCore/qobject.h>
#include <QtCore/qurl.h>
#include <QtCore/qvariant.h>
#include <QtQml/qqmllist.h>

//  QUrl QQuickWebEngineClientCertificateSelection::host() const
extern "C" Q_DECL_EXPORT
QUrl *ritual_cute_web_certificates_host(const QObject *self) {
  return new QUrl(self->property("host").value<QUrl>());
}

//  QQmlListProperty<QQuickWebEngineClientCertificateOption>
//      QQuickWebEngineClientCertificateSelection::certificates(): Qt's
//      private header alone declares the class, and a list of it is laid out
//      as any other
extern "C" Q_DECL_EXPORT
QQmlListProperty<QObject> *ritual_cute_web_certificates_certificates(
    const QObject *self) {
  const QVariant held = self->property("certificates");
  return new QQmlListProperty<QObject>(
      *static_cast<const QQmlListProperty<QObject> *>(held.constData()));
}

//  Removes a copy 'ritual_cute_web_certificates_certificates' made
extern "C" Q_DECL_EXPORT
void ritual_cute_web_certificates_drop_list(
    QQmlListProperty<QObject> *list) {
  delete list;
}

//  void QQuickWebEngineClientCertificateSelection::select(int idx)
extern "C" Q_DECL_EXPORT
void ritual_cute_web_certificates_select(QObject *self, int idx) {
  QMetaObject::invokeMethod(
      self, "select", Qt::DirectConnection, Q_ARG(int, idx));
}

//  void QQuickWebEngineClientCertificateSelection::select(const
//      QQuickWebEngineClientCertificateOption *certificate)
extern "C" Q_DECL_EXPORT
void ritual_cute_web_certificates_select_option(
    QObject *self,
    const QObject *certificate) {
  QMetaObject::invokeMethod(
      self, "select", Qt::DirectConnection,
      QGenericArgument(
          "const QQuickWebEngineClientCertificateOption*",
          &certificate));
}

//  void QQuickWebEngineClientCertificateSelection::selectNone()
extern "C" Q_DECL_EXPORT
void ritual_cute_web_certificates_select_none(QObject *self) {
  QMetaObject::invokeMethod(
      self, "selectNone", Qt::DirectConnection);
}
