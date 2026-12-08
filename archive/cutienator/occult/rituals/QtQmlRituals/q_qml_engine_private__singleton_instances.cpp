//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlengine_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlengine_p.h>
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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QQmlEnginePrivate::SingletonInstances::~SingletonInstances()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQmlEnginePrivate18SingletonInstancesD1Ev(
    QQmlEnginePrivate::SingletonInstances *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlEnginePrivate::SingletonInstances, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlEnginePrivate_SingletonInstances() {
  return new QMetaType(QMetaType::fromType<QQmlEnginePrivate::SingletonInstances>());
}
