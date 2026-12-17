//  Written by hand on 2026-12-17, whole, and kept by hand; see
//  bin/dev_tooling/by_hand.txt. Qt declares
//  QQuickWebEngineJavaScriptDialogRequest in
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

//  QString QQuickWebEngineJavaScriptDialogRequest::message() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_web_java_script_dialog_message(const QObject *self) {
  return new QString(self->property("message").value<QString>());
}

//  QString QQuickWebEngineJavaScriptDialogRequest::defaultText() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_web_java_script_dialog_default_text(
    const QObject *self) {
  return new QString(self->property("defaultText").value<QString>());
}

//  QString QQuickWebEngineJavaScriptDialogRequest::title() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_web_java_script_dialog_title(const QObject *self) {
  return new QString(self->property("title").value<QString>());
}

//  QQuickWebEngineJavaScriptDialogRequest::DialogType
//      QQuickWebEngineJavaScriptDialogRequest::type() const
extern "C" Q_DECL_EXPORT
int ritual_cute_web_java_script_dialog_type(const QObject *self) {
  return self->property("type").toInt();
}

//  QUrl QQuickWebEngineJavaScriptDialogRequest::securityOrigin() const
extern "C" Q_DECL_EXPORT
QUrl *ritual_cute_web_java_script_dialog_security_origin(
    const QObject *self) {
  return new QUrl(self->property("securityOrigin").value<QUrl>());
}

//  bool QQuickWebEngineJavaScriptDialogRequest::isAccepted() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_web_java_script_dialog_is_accepted(const QObject *self) {
  return self->property("accepted").toBool();
}

//  void QQuickWebEngineJavaScriptDialogRequest::setAccepted(bool value)
extern "C" Q_DECL_EXPORT
void ritual_cute_web_java_script_dialog_set_accepted(
    QObject *self,
    bool value) {
  self->setProperty("accepted", value);
}

//  void QQuickWebEngineJavaScriptDialogRequest::dialogAccept(const QString
//      &text = QString())
extern "C" Q_DECL_EXPORT
void ritual_cute_web_java_script_dialog_dialog_accept(
    QObject *self,
    const QString *text) {
  QMetaObject::invokeMethod(
      self, "dialogAccept", Qt::DirectConnection,
      Q_ARG(QString, *text));
}

//  void QQuickWebEngineJavaScriptDialogRequest::dialogReject()
extern "C" Q_DECL_EXPORT
void ritual_cute_web_java_script_dialog_dialog_reject(QObject *self) {
  QMetaObject::invokeMethod(
      self, "dialogReject", Qt::DirectConnection);
}
