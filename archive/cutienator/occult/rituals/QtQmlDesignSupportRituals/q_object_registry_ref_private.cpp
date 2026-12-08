//  Written by dev_tooling.RitualGenerator from the records of QtQmlDesignSup
//  port/6.12.0/QtQmlDesignSupport/private/qobjectregistryref_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQmlDesignSupport/QtQmlDesignSupport>
#include <QtQmlDesignSupport/qobjectregistryref.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlDesignSupport/private/qobjectregistryref_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QObjectRegistryRef *QObjectRegistryRefPrivate::q_func()
extern "C" Q_DECL_EXPORT
QObjectRegistryRef *ritual_ZN25QObjectRegistryRefPrivate6q_funcEv(
    QObjectRegistryRefPrivate *self) {
  return self->q_func();
}

//  const QObjectRegistryRef *QObjectRegistryRefPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QObjectRegistryRef *ritual_ZNK25QObjectRegistryRefPrivate6q_funcEv(
    const QObjectRegistryRefPrivate *self) {
  return self->q_func();
}

//  QObjectRegistryRefPrivate::QObjectRegistryRefPrivate(QQmlEngine *engine)
extern "C" Q_DECL_EXPORT
QObjectRegistryRefPrivate *ritual_ZN25QObjectRegistryRefPrivateC1EP10QQmlEngine(
    QQmlEngine *engine) {
  return new QObjectRegistryRefPrivate(engine);
}

//  void QObjectRegistryRefPrivate::setObject(QObject *obj)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QObjectRegistryRefPrivate9setObjectEP7QObject(
    QObjectRegistryRefPrivate *self,
    QObject *obj) {
  self->setObject(obj);
}

//  void QObjectRegistryRefPrivate::printMultiWarning() const
extern "C" Q_DECL_EXPORT
void ritual_ZNK25QObjectRegistryRefPrivate17printMultiWarningEv(
    const QObjectRegistryRefPrivate *self) {
  self->printMultiWarning();
}

//  void QObjectRegistryRefPrivate::handleObjectAdded(QObject *obj)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QObjectRegistryRefPrivate17handleObjectAddedEP7QObject(
    QObjectRegistryRefPrivate *self,
    QObject *obj) {
  self->handleObjectAdded(obj);
}

//  void QObjectRegistryRefPrivate::handleObjectRemoved(QObject *obj)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QObjectRegistryRefPrivate19handleObjectRemovedEP7QObject(
    QObjectRegistryRefPrivate *self,
    QObject *obj) {
  self->handleObjectRemoved(obj);
}

//  void QObjectRegistryRefPrivate::handleInitialObjects()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QObjectRegistryRefPrivate20handleInitialObjectsEv(
    QObjectRegistryRefPrivate *self) {
  self->handleInitialObjects();
}

//  void QObjectRegistryRefPrivate::handleObjectAdded(QObject *obj)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN25QObjectRegistryRefPrivate17handleObjectAddedEP7QObject(
    QObjectRegistryRefPrivate *self,
    QObject *obj) {
  self->QObjectRegistryRefPrivate::handleObjectAdded(obj);
}

//  void QObjectRegistryRefPrivate::handleObjectRemoved(QObject *obj)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN25QObjectRegistryRefPrivate19handleObjectRemovedEP7QObject(
    QObjectRegistryRefPrivate *self,
    QObject *obj) {
  self->QObjectRegistryRefPrivate::handleObjectRemoved(obj);
}

//  void QObjectRegistryRefPrivate::handleInitialObjects()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN25QObjectRegistryRefPrivate20handleInitialObjectsEv(
    QObjectRegistryRefPrivate *self) {
  self->QObjectRegistryRefPrivate::handleInitialObjects();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QObject * QObjectRegistryRefPrivate::m_object
extern "C" Q_DECL_EXPORT
QObject *ritual_get_25QObjectRegistryRefPrivate8m_object(
    QObjectRegistryRefPrivate *self) {
  return self->m_object;
}

//  writes the data member QObject * QObjectRegistryRefPrivate::m_object
extern "C" Q_DECL_EXPORT
void ritual_set_25QObjectRegistryRefPrivate8m_object(
    QObjectRegistryRefPrivate *self,
    QObject *value) {
  self->m_object = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QObjectRegistryRefPrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QObjectRegistryRefPrivate() {
  return new QMetaType(QMetaType::fromType<QObjectRegistryRefPrivate>());
}
