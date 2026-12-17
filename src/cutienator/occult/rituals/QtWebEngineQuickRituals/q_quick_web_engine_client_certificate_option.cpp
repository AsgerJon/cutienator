//  Written by hand on 2026-12-17, whole, and kept by hand; see
//  bin/dev_tooling/by_hand.txt. Qt declares
//  QQuickWebEngineClientCertificateOption in
//  QtWebEngineQuick/private/qquickwebengineclientcertificateselection_p.h.
//  Its objects are Qt's, and a QQuickWebEngineView hands them out: an
//  eldritch class. What it has is read, set and called by the names its meta
//  object gives, so nothing here needs that header.
#include <QtWebEngineQuick/QtWebEngineQuick>
#include <QtCore/qdatetime.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qobject.h>
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>

//  QString QQuickWebEngineClientCertificateOption::issuer() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_web_certificate_issuer(const QObject *self) {
  return new QString(self->property("issuer").value<QString>());
}

//  QString QQuickWebEngineClientCertificateOption::subject() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_web_certificate_subject(const QObject *self) {
  return new QString(self->property("subject").value<QString>());
}

//  QDateTime QQuickWebEngineClientCertificateOption::effectiveDate() const
extern "C" Q_DECL_EXPORT
QDateTime *ritual_cute_web_certificate_effective_date(const QObject *self) {
  return new QDateTime(self->property("effectiveDate").value<QDateTime>());
}

//  QDateTime QQuickWebEngineClientCertificateOption::expiryDate() const
extern "C" Q_DECL_EXPORT
QDateTime *ritual_cute_web_certificate_expiry_date(const QObject *self) {
  return new QDateTime(self->property("expiryDate").value<QDateTime>());
}

//  bool QQuickWebEngineClientCertificateOption::isSelfSigned() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_web_certificate_is_self_signed(const QObject *self) {
  return self->property("isSelfSigned").toBool();
}

//  void QQuickWebEngineClientCertificateOption::select()
extern "C" Q_DECL_EXPORT
void ritual_cute_web_certificate_select(QObject *self) {
  QMetaObject::invokeMethod(
      self, "select", Qt::DirectConnection);
}
