//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlengine_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qqmlengine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QQmlEnginePrivate::SingletonInstances::convertAndInsert(QV4::Executi
//      onEngine *engine, const QQmlType::SingletonInstanceInfo::ConstPtr
//      &type, QJSValue *value)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlEnginePrivate18SingletonInstances16convertAndInsertEPN3QV415ExecutionEngineERK14QQmlRefPointerIKN8QQmlType21SingletonInstanceInfoEEP8QJSValue(
    QQmlEnginePrivate::SingletonInstances *self,
    QV4::ExecutionEngine *engine,
    const QQmlType::SingletonInstanceInfo::ConstPtr *type,
    QJSValue *value) {
  self->convertAndInsert(engine, *type, value);
}

//  void QQmlEnginePrivate::SingletonInstances::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlEnginePrivate18SingletonInstances5clearEv(
    QQmlEnginePrivate::SingletonInstances *self) {
  self->clear();
}

//  QQmlEnginePrivate::SingletonInstances::SingletonInstances()
extern "C" Q_DECL_EXPORT
QQmlEnginePrivate::SingletonInstances *ritual_ZN17QQmlEnginePrivate18SingletonInstancesC1Ev() {
  return new QQmlEnginePrivate::SingletonInstances();
}
