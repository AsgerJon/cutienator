//  Written by dev_tooling.RitualGenerator from the records of QtQmlDesignSup
//  port/6.12.0/QtQmlDesignSupport/private/qabstractobjectregistryref_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQmlDesignSupport/QtQmlDesignSupport>
#include <QtQmlDesignSupport/qabstractobjectregistryref.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlDesignSupport/private/qabstractobjectregistryref_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  QAbstractObjectRegistryRef *QAbstractObjectRegistryRefPrivate::q_func()
extern "C" Q_DECL_EXPORT
QAbstractObjectRegistryRef *ritual_ZN33QAbstractObjectRegistryRefPrivate6q_funcEv(
    QAbstractObjectRegistryRefPrivate *self) {
  return self->q_func();
}

//  const QAbstractObjectRegistryRef
//      *QAbstractObjectRegistryRefPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QAbstractObjectRegistryRef *ritual_ZNK33QAbstractObjectRegistryRefPrivate6q_funcEv(
    const QAbstractObjectRegistryRefPrivate *self) {
  return self->q_func();
}

//  void QAbstractObjectRegistryRefPrivate::handleObjectAdded(QObject *obj)
extern "C" Q_DECL_EXPORT
void ritual_ZN33QAbstractObjectRegistryRefPrivate17handleObjectAddedEP7QObject(
    QAbstractObjectRegistryRefPrivate *self,
    QObject *obj) {
  self->handleObjectAdded(obj);
}

//  void QAbstractObjectRegistryRefPrivate::handleObjectRemoved(QObject *obj)
extern "C" Q_DECL_EXPORT
void ritual_ZN33QAbstractObjectRegistryRefPrivate19handleObjectRemovedEP7QObject(
    QAbstractObjectRegistryRefPrivate *self,
    QObject *obj) {
  self->handleObjectRemoved(obj);
}

//  QString QAbstractObjectRegistryRefPrivate::key() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK33QAbstractObjectRegistryRefPrivate3keyEv(
    const QAbstractObjectRegistryRefPrivate *self) {
  return new QString(self->key());
}

//  void QAbstractObjectRegistryRefPrivate::handleInitialObjects()
extern "C" Q_DECL_EXPORT
void ritual_ZN33QAbstractObjectRegistryRefPrivate20handleInitialObjectsEv(
    QAbstractObjectRegistryRefPrivate *self) {
  self->handleInitialObjects();
}

//  QObjectRegistrySingleton *QAbstractObjectRegistryRefPrivate::registry()
//      const
extern "C" Q_DECL_EXPORT
QObjectRegistrySingleton *ritual_ZNK33QAbstractObjectRegistryRefPrivate8registryEv(
    const QAbstractObjectRegistryRefPrivate *self) {
  return self->registry();
}

//  void
//      QAbstractObjectRegistryRefPrivate::dataAppend(QQmlListProperty<QObjec
//      t> *l, QObject *o)
extern "C" Q_DECL_EXPORT
void ritual_ZN33QAbstractObjectRegistryRefPrivate10dataAppendEP16QQmlListPropertyI7QObjectEPS1_(
    QQmlListProperty<QObject> *l,
    QObject *o) {
  QAbstractObjectRegistryRefPrivate::dataAppend(l, o);
}

//  qsizetype
//      QAbstractObjectRegistryRefPrivate::dataCount(QQmlListProperty<QObject
//      > *l)
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZN33QAbstractObjectRegistryRefPrivate9dataCountEP16QQmlListPropertyI7QObjectE(
    QQmlListProperty<QObject> *l) {
  return QAbstractObjectRegistryRefPrivate::dataCount(l);
}

//  QObject
//      *QAbstractObjectRegistryRefPrivate::dataAt(QQmlListProperty<QObject>
//      *l, qsizetype i)
extern "C" Q_DECL_EXPORT
QObject *ritual_ZN33QAbstractObjectRegistryRefPrivate6dataAtEP16QQmlListPropertyI7QObjectEx(
    QQmlListProperty<QObject> *l,
    qsizetype i) {
  return QAbstractObjectRegistryRefPrivate::dataAt(l, i);
}

//  void
//      QAbstractObjectRegistryRefPrivate::dataClear(QQmlListProperty<QObject
//      > *l)
extern "C" Q_DECL_EXPORT
void ritual_ZN33QAbstractObjectRegistryRefPrivate9dataClearEP16QQmlListPropertyI7QObjectE(
    QQmlListProperty<QObject> *l) {
  QAbstractObjectRegistryRefPrivate::dataClear(l);
}

//  void
//      QAbstractObjectRegistryRefPrivate::dataReplace(QQmlListProperty<QObje
//      ct> *l, qsizetype i, QObject *o)
extern "C" Q_DECL_EXPORT
void ritual_ZN33QAbstractObjectRegistryRefPrivate11dataReplaceEP16QQmlListPropertyI7QObjectExPS1_(
    QQmlListProperty<QObject> *l,
    qsizetype i,
    QObject *o) {
  QAbstractObjectRegistryRefPrivate::dataReplace(l, i, o);
}

//  void QAbstractObjectRegistryRefPrivate::dataRemoveLast(QQmlListProperty<Q
//      Object> *l)
extern "C" Q_DECL_EXPORT
void ritual_ZN33QAbstractObjectRegistryRefPrivate14dataRemoveLastEP16QQmlListPropertyI7QObjectE(
    QQmlListProperty<QObject> *l) {
  QAbstractObjectRegistryRefPrivate::dataRemoveLast(l);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qobject.h>
#include <QtCore/qlist.h>

//  reads the data member QString QAbstractObjectRegistryRefPrivate::m_key
extern "C" Q_DECL_EXPORT
QString *ritual_get_33QAbstractObjectRegistryRefPrivate5m_key(
    QAbstractObjectRegistryRefPrivate *self) {
  return new QString(self->m_key);
}

//  writes the data member QString QAbstractObjectRegistryRefPrivate::m_key
extern "C" Q_DECL_EXPORT
void ritual_set_33QAbstractObjectRegistryRefPrivate5m_key(
    QAbstractObjectRegistryRefPrivate *self,
    const QString *value) {
  self->m_key = *value;
}

//  reads the data member QList<QObject *>
//      QAbstractObjectRegistryRefPrivate::m_data
extern "C" Q_DECL_EXPORT
QList<QObject *> *ritual_get_33QAbstractObjectRegistryRefPrivate6m_data(
    QAbstractObjectRegistryRefPrivate *self) {
  return &self->m_data;
}

//  writes the data member QList<QObject *>
//      QAbstractObjectRegistryRefPrivate::m_data
extern "C" Q_DECL_EXPORT
void ritual_set_33QAbstractObjectRegistryRefPrivate6m_data(
    QAbstractObjectRegistryRefPrivate *self,
    const QList<QObject *> *value) {
  self->m_data = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtQmlDesignSupport/private/qobjectregistrysingleton_p.h>

//  reads the data member QPointer<QObjectRegistrySingleton>
//      QAbstractObjectRegistryRefPrivate::m_registry
extern "C" Q_DECL_EXPORT
QObjectRegistrySingleton *ritual_get_33QAbstractObjectRegistryRefPrivate10m_registry(
    QAbstractObjectRegistryRefPrivate *self) {
  return (self->m_registry).data();
}

//  writes the data member QPointer<QObjectRegistrySingleton>
//      QAbstractObjectRegistryRefPrivate::m_registry
extern "C" Q_DECL_EXPORT
void ritual_set_33QAbstractObjectRegistryRefPrivate10m_registry(
    QAbstractObjectRegistryRefPrivate *self,
    QObjectRegistrySingleton *value) {
  self->m_registry = QPointer<QObjectRegistrySingleton>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QAbstractObjectRegistryRefPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAbstractObjectRegistryRefPrivate() {
  return new QMetaType(QMetaType::fromType<QAbstractObjectRegistryRefPrivate>());
}
