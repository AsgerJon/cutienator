//  Written by hand on 2026-12-16, whole, and kept by hand; see
//  bin/dev_tooling/by_hand.txt. Qt declares QQmlWebChannelAttached in
//  QtWebChannelQuick/private/qqmlwebchannelattached_p.h. The public
//  functions QQmlWebChannel::qmlAttachedProperties and
//  qmlAttachedPropertiesObject hand its objects to a program: an eldritch
//  class. Its 'id' is read and set by the property of that name and its
//  signal is sent by its name, so nothing here needs that header.
#include <QtWebChannelQuick/QtWebChannelQuick>
#include <QtWebChannelQuick/qqmlwebchannel.h>
#include <QtQml/qqml.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qobject.h>
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>

//  QObject *qmlAttachedPropertiesObject<QQmlWebChannel>(const QObject *obj,
//      bool create): the template hands the function below on with the same
//      function of QQmlWebChannel, by which Qt finds the object again.
extern "C" Q_DECL_EXPORT
QObject *ritual_cute_qml_web_channel_attached_of(QObject *obj, bool create) {
  return qmlAttachedPropertiesObject(
      obj,
      reinterpret_cast<QQmlAttachedPropertiesFunc>(
          &QQmlWebChannel::qmlAttachedProperties),
      create);
}

//  static QQmlWebChannelAttached *QQmlWebChannel::qmlAttachedProperties(
//      QObject *obj)
extern "C" Q_DECL_EXPORT
QQmlWebChannelAttached *ritual_cute_qml_web_channel_attached_new(
    QObject *obj) {
  return QQmlWebChannel::qmlAttachedProperties(obj);
}

//  QString QQmlWebChannelAttached::id() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_qml_web_channel_attached_id(const QObject *self) {
  return new QString(self->property("id").toString());
}

//  void QQmlWebChannelAttached::setId(const QString &id)
extern "C" Q_DECL_EXPORT
void ritual_cute_qml_web_channel_attached_set_id(
    QObject *self,
    const QString *id) {
  self->setProperty("id", *id);
}

//  void QQmlWebChannelAttached::idChanged(const QString &id)
extern "C" Q_DECL_EXPORT
void ritual_cute_qml_web_channel_attached_id_changed(
    QObject *self,
    const QString *id) {
  QMetaObject::invokeMethod(
      self, "idChanged", Qt::DirectConnection, Q_ARG(QString, *id));
}
