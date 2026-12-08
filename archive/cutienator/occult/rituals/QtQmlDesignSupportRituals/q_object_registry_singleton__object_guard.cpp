//  Written by dev_tooling.RitualGenerator from the records of QtQmlDesignSup
//  port/6.12.0/QtQmlDesignSupport/private/qobjectregistrysingleton_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQmlDesignSupport/QtQmlDesignSupport>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlDesignSupport/private/qobjectregistrysingleton_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  QObjectRegistrySingleton::ObjectGuard::ObjectGuard(QObjectRegistrySinglet
//      on *owner, const QString &key, QObject *obj)
extern "C" Q_DECL_EXPORT
QObjectRegistrySingleton::ObjectGuard *ritual_ZN24QObjectRegistrySingleton11ObjectGuardC1EPS_RK7QStringP7QObject(
    QObjectRegistrySingleton *owner,
    const QString *key,
    QObject *obj) {
  return new QObjectRegistrySingleton::ObjectGuard(owner, *key, obj);
}

//  void
//      QObjectRegistrySingleton::ObjectGuard::objectDestroyedImpl(QQmlGuardI
//      mpl *guard)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QObjectRegistrySingleton11ObjectGuard19objectDestroyedImplEP13QQmlGuardImpl(
    QQmlGuardImpl *guard) {
  QObjectRegistrySingleton::ObjectGuard::objectDestroyedImpl(guard);
}

//  reads the data member QObjectRegistrySingleton *
//      QObjectRegistrySingleton::ObjectGuard::m_owner
extern "C" Q_DECL_EXPORT
QObjectRegistrySingleton *ritual_get_24QObjectRegistrySingleton11ObjectGuard7m_owner(
    QObjectRegistrySingleton::ObjectGuard *self) {
  return self->m_owner;
}

//  writes the data member QObjectRegistrySingleton *
//      QObjectRegistrySingleton::ObjectGuard::m_owner
extern "C" Q_DECL_EXPORT
void ritual_set_24QObjectRegistrySingleton11ObjectGuard7m_owner(
    QObjectRegistrySingleton::ObjectGuard *self,
    QObjectRegistrySingleton *value) {
  self->m_owner = value;
}

//  reads the data member QString
//      QObjectRegistrySingleton::ObjectGuard::m_key
extern "C" Q_DECL_EXPORT
QString *ritual_get_24QObjectRegistrySingleton11ObjectGuard5m_key(
    QObjectRegistrySingleton::ObjectGuard *self) {
  return new QString(self->m_key);
}

//  writes the data member QString
//      QObjectRegistrySingleton::ObjectGuard::m_key
extern "C" Q_DECL_EXPORT
void ritual_set_24QObjectRegistrySingleton11ObjectGuard5m_key(
    QObjectRegistrySingleton::ObjectGuard *self,
    const QString *value) {
  self->m_key = *value;
}

//  reads the data member QObject *
//      QObjectRegistrySingleton::ObjectGuard::m_object
extern "C" Q_DECL_EXPORT
QObject *ritual_get_24QObjectRegistrySingleton11ObjectGuard8m_object(
    QObjectRegistrySingleton::ObjectGuard *self) {
  return self->m_object;
}

//  writes the data member QObject *
//      QObjectRegistrySingleton::ObjectGuard::m_object
extern "C" Q_DECL_EXPORT
void ritual_set_24QObjectRegistrySingleton11ObjectGuard8m_object(
    QObjectRegistrySingleton::ObjectGuard *self,
    QObject *value) {
  self->m_object = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QObjectRegistrySingleton::ObjectGuard::~ObjectGuard()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QObjectRegistrySingleton11ObjectGuardD1Ev(
    QObjectRegistrySingleton::ObjectGuard *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QObjectRegistrySingleton::ObjectGuard, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QObjectRegistrySingleton_ObjectGuard() {
  return new QMetaType(QMetaType::fromType<QObjectRegistrySingleton::ObjectGuard>());
}
