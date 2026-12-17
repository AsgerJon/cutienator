//  Written by hand on 2026-12-17, whole, and kept by hand; see
//  bin/dev_tooling/by_hand.txt. Qt declares QQuickWebEngineFileDialogRequest
//  in QtWebEngineQuick/private/qquickwebenginedialogrequests_p.h. Its
//  objects are Qt's, and a QQuickWebEngineView hands them out: an eldritch
//  class. What it has is read, set and called by the names its meta object
//  gives, so nothing here needs that header.
#include <QtWebEngineQuick/QtWebEngineQuick>
#include <QtCore/qmetaobject.h>
#include <QtCore/qobject.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringlist.h>
#include <QtCore/qvariant.h>

//  QStringList QQuickWebEngineFileDialogRequest::acceptedMimeTypes() const
extern "C" Q_DECL_EXPORT
QStringList *ritual_cute_web_file_dialog_accepted_mime_types(
    const QObject *self) {
  return new QStringList(
      self->property("acceptedMimeTypes").value<QStringList>());
}

//  QString QQuickWebEngineFileDialogRequest::defaultFileName() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_web_file_dialog_default_file_name(const QObject *self) {
  return new QString(self->property("defaultFileName").value<QString>());
}

//  QQuickWebEngineFileDialogRequest::FileMode
//      QQuickWebEngineFileDialogRequest::mode() const
extern "C" Q_DECL_EXPORT
int ritual_cute_web_file_dialog_mode(const QObject *self) {
  return self->property("mode").toInt();
}

//  bool QQuickWebEngineFileDialogRequest::isAccepted() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_web_file_dialog_is_accepted(const QObject *self) {
  return self->property("accepted").toBool();
}

//  void QQuickWebEngineFileDialogRequest::setAccepted(bool value)
extern "C" Q_DECL_EXPORT
void ritual_cute_web_file_dialog_set_accepted(QObject *self, bool value) {
  self->setProperty("accepted", value);
}

//  void QQuickWebEngineFileDialogRequest::dialogAccept(const QStringList
//      &files)
extern "C" Q_DECL_EXPORT
void ritual_cute_web_file_dialog_dialog_accept(
    QObject *self,
    const QStringList *files) {
  QMetaObject::invokeMethod(
      self, "dialogAccept", Qt::DirectConnection,
      Q_ARG(QStringList, *files));
}

//  void QQuickWebEngineFileDialogRequest::dialogReject()
extern "C" Q_DECL_EXPORT
void ritual_cute_web_file_dialog_dialog_reject(QObject *self) {
  QMetaObject::invokeMethod(
      self, "dialogReject", Qt::DirectConnection);
}
