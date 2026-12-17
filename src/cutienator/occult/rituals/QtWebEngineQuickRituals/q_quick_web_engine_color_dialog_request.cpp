//  Written by hand on 2026-12-17, whole, and kept by hand; see
//  bin/dev_tooling/by_hand.txt. Qt declares
//  QQuickWebEngineColorDialogRequest in
//  QtWebEngineQuick/private/qquickwebenginedialogrequests_p.h. Its objects
//  are Qt's, and a QQuickWebEngineView hands them out: an eldritch class.
//  What it has is read, set and called by the names its meta object gives,
//  so nothing here needs that header.
#include <QtWebEngineQuick/QtWebEngineQuick>
#include <QtCore/qmetaobject.h>
#include <QtCore/qobject.h>
#include <QtCore/qvariant.h>
#include <QtGui/qcolor.h>

//  QColor QQuickWebEngineColorDialogRequest::color() const
extern "C" Q_DECL_EXPORT
QColor *ritual_cute_web_color_dialog_color(const QObject *self) {
  return new QColor(self->property("color").value<QColor>());
}

//  bool QQuickWebEngineColorDialogRequest::isAccepted() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_web_color_dialog_is_accepted(const QObject *self) {
  return self->property("accepted").toBool();
}

//  void QQuickWebEngineColorDialogRequest::setAccepted(bool value)
extern "C" Q_DECL_EXPORT
void ritual_cute_web_color_dialog_set_accepted(QObject *self, bool value) {
  self->setProperty("accepted", value);
}

//  void QQuickWebEngineColorDialogRequest::dialogAccept(const QColor &color)
extern "C" Q_DECL_EXPORT
void ritual_cute_web_color_dialog_dialog_accept(
    QObject *self,
    const QColor *color) {
  QMetaObject::invokeMethod(
      self, "dialogAccept", Qt::DirectConnection,
      Q_ARG(QColor, *color));
}

//  void QQuickWebEngineColorDialogRequest::dialogReject()
extern "C" Q_DECL_EXPORT
void ritual_cute_web_color_dialog_dialog_reject(QObject *self) {
  QMetaObject::invokeMethod(
      self, "dialogReject", Qt::DirectConnection);
}
