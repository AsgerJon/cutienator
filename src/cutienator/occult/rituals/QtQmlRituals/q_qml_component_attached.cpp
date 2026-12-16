//  Written by hand on 2026-12-16, whole, and kept by hand; see
//  bin/dev_tooling/by_hand.txt. Qt declares QQmlComponentAttached in
//  QtQml/private/qqmlcomponentattached_p.h. The public functions
//  QQmlComponent::qmlAttachedProperties and qmlAttachedPropertiesObject
//  hand its objects to a program: an eldritch class. Its two signals are
//  sent by their names, so nothing here needs that header.
#include <QtQml/QtQml>
#include <QtQml/qqml.h>
#include <QtQml/qqmlcomponent.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qobject.h>

//  QObject *qmlAttachedPropertiesObject<QQmlComponent>(const QObject *obj,
//      bool create): the template hands the function below on with the same
//      function of QQmlComponent, by which Qt finds the object again.
extern "C" Q_DECL_EXPORT
QObject *ritual_cute_qml_component_attached_of(QObject *obj, bool create) {
  return qmlAttachedPropertiesObject(
      obj,
      reinterpret_cast<QQmlAttachedPropertiesFunc>(
          &QQmlComponent::qmlAttachedProperties),
      create);
}

//  static QQmlComponentAttached *QQmlComponent::qmlAttachedProperties(
//      QObject *obj)
extern "C" Q_DECL_EXPORT
QQmlComponentAttached *ritual_cute_qml_component_attached_new(QObject *obj) {
  return QQmlComponent::qmlAttachedProperties(obj);
}

//  void QQmlComponentAttached::completed()
extern "C" Q_DECL_EXPORT
void ritual_cute_qml_component_attached_completed(QObject *self) {
  QMetaObject::invokeMethod(self, "completed", Qt::DirectConnection);
}

//  void QQmlComponentAttached::destruction()
extern "C" Q_DECL_EXPORT
void ritual_cute_qml_component_attached_destruction(QObject *self) {
  QMetaObject::invokeMethod(self, "destruction", Qt::DirectConnection);
}
