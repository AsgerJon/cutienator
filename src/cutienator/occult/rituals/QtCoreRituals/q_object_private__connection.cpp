//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qobject_p_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/6.12.0/QtCore/private/qobject_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QObjectPrivate::Connection::Connection()
extern "C" Q_DECL_EXPORT
QObjectPrivate::Connection *ritual_ZN14QObjectPrivate10ConnectionC1Ev() {
  return new QObjectPrivate::Connection();
}

//  int QObjectPrivate::Connection::method() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK14QObjectPrivate10Connection6methodEv(
    const QObjectPrivate::Connection *self) {
  return self->method();
}

//  void QObjectPrivate::Connection::ref()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QObjectPrivate10Connection3refEv(
    QObjectPrivate::Connection *self) {
  self->ref();
}

//  void QObjectPrivate::Connection::freeSlotObject()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QObjectPrivate10Connection14freeSlotObjectEv(
    QObjectPrivate::Connection *self) {
  self->freeSlotObject();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qatomic.h>

//  QObjectPrivate::Connection::Connection(const QObjectPrivate::Connection
//      &other)
extern "C" Q_DECL_EXPORT
QObjectPrivate::Connection *ritual_ZN14QObjectPrivate10ConnectionC1ERKS0_(
    const QObjectPrivate::Connection *other) {
  return new QObjectPrivate::Connection(*other);
}

//  reads the data member Connection ** QObjectPrivate::Connection::prev
extern "C" Q_DECL_EXPORT
QObjectPrivate::Connection **ritual_get_14QObjectPrivate10Connection4prev(
    QObjectPrivate::Connection *self) {
  return self->prev;
}

//  writes the data member Connection ** QObjectPrivate::Connection::prev
extern "C" Q_DECL_EXPORT
void ritual_set_14QObjectPrivate10Connection4prev(
    QObjectPrivate::Connection *self,
    QObjectPrivate::Connection **value) {
  self->prev = value;
}

//  reads the data member Connection *
//      QObjectPrivate::Connection::prevConnectionList
extern "C" Q_DECL_EXPORT
QObjectPrivate::Connection *ritual_get_14QObjectPrivate10Connection18prevConnectionList(
    QObjectPrivate::Connection *self) {
  return self->prevConnectionList;
}

//  writes the data member Connection *
//      QObjectPrivate::Connection::prevConnectionList
extern "C" Q_DECL_EXPORT
void ritual_set_14QObjectPrivate10Connection18prevConnectionList(
    QObjectPrivate::Connection *self,
    QObjectPrivate::Connection *value) {
  self->prevConnectionList = value;
}

//  reads the data member QObject * QObjectPrivate::Connection::sender
extern "C" Q_DECL_EXPORT
QObject *ritual_get_14QObjectPrivate10Connection6sender(
    QObjectPrivate::Connection *self) {
  return self->sender;
}

//  writes the data member QObject * QObjectPrivate::Connection::sender
extern "C" Q_DECL_EXPORT
void ritual_set_14QObjectPrivate10Connection6sender(
    QObjectPrivate::Connection *self,
    QObject *value) {
  self->sender = value;
}

//  reads the data member QAtomicInt QObjectPrivate::Connection::ref_
extern "C" Q_DECL_EXPORT
QAtomicInt *ritual_get_14QObjectPrivate10Connection4ref_(
    QObjectPrivate::Connection *self) {
  return &self->ref_;
}

//  writes the data member QAtomicInt QObjectPrivate::Connection::ref_
extern "C" Q_DECL_EXPORT
void ritual_set_14QObjectPrivate10Connection4ref_(
    QObjectPrivate::Connection *self,
    const QAtomicInt *value) {
  self->ref_ = *value;
}

//  reads the data member ushort QObjectPrivate::Connection::method_offset
extern "C" Q_DECL_EXPORT
ushort ritual_get_14QObjectPrivate10Connection13method_offset(
    QObjectPrivate::Connection *self) {
  return self->method_offset;
}

//  writes the data member ushort QObjectPrivate::Connection::method_offset
extern "C" Q_DECL_EXPORT
void ritual_set_14QObjectPrivate10Connection13method_offset(
    QObjectPrivate::Connection *self,
    ushort value) {
  self->method_offset = value;
}

//  reads the data member ushort QObjectPrivate::Connection::method_relative
extern "C" Q_DECL_EXPORT
ushort ritual_get_14QObjectPrivate10Connection15method_relative(
    QObjectPrivate::Connection *self) {
  return self->method_relative;
}

//  writes the data member ushort QObjectPrivate::Connection::method_relative
extern "C" Q_DECL_EXPORT
void ritual_set_14QObjectPrivate10Connection15method_relative(
    QObjectPrivate::Connection *self,
    ushort value) {
  self->method_relative = value;
}

//  reads the data member int QObjectPrivate::Connection::signal_index
extern "C" Q_DECL_EXPORT
int ritual_get_14QObjectPrivate10Connection12signal_index(
    QObjectPrivate::Connection *self) {
  return self->signal_index;
}

//  writes the data member int QObjectPrivate::Connection::signal_index
extern "C" Q_DECL_EXPORT
void ritual_set_14QObjectPrivate10Connection12signal_index(
    QObjectPrivate::Connection *self,
    int value) {
  self->signal_index = value;
}

//  reads the data member ushort QObjectPrivate::Connection::connectionType
extern "C" Q_DECL_EXPORT
ushort ritual_get_14QObjectPrivate10Connection14connectionType(
    QObjectPrivate::Connection *self) {
  return self->connectionType;
}

//  writes the data member ushort QObjectPrivate::Connection::connectionType
extern "C" Q_DECL_EXPORT
void ritual_set_14QObjectPrivate10Connection14connectionType(
    QObjectPrivate::Connection *self,
    ushort value) {
  self->connectionType = value;
}

//  reads the data member ushort QObjectPrivate::Connection::isSlotObject
extern "C" Q_DECL_EXPORT
ushort ritual_get_14QObjectPrivate10Connection12isSlotObject(
    QObjectPrivate::Connection *self) {
  return self->isSlotObject;
}

//  writes the data member ushort QObjectPrivate::Connection::isSlotObject
extern "C" Q_DECL_EXPORT
void ritual_set_14QObjectPrivate10Connection12isSlotObject(
    QObjectPrivate::Connection *self,
    ushort value) {
  self->isSlotObject = value;
}

//  reads the data member ushort QObjectPrivate::Connection::ownArgumentTypes
extern "C" Q_DECL_EXPORT
ushort ritual_get_14QObjectPrivate10Connection16ownArgumentTypes(
    QObjectPrivate::Connection *self) {
  return self->ownArgumentTypes;
}

//  writes the data member ushort
//      QObjectPrivate::Connection::ownArgumentTypes
extern "C" Q_DECL_EXPORT
void ritual_set_14QObjectPrivate10Connection16ownArgumentTypes(
    QObjectPrivate::Connection *self,
    ushort value) {
  self->ownArgumentTypes = value;
}

//  reads the data member ushort QObjectPrivate::Connection::isSingleShot
extern "C" Q_DECL_EXPORT
ushort ritual_get_14QObjectPrivate10Connection12isSingleShot(
    QObjectPrivate::Connection *self) {
  return self->isSingleShot;
}

//  writes the data member ushort QObjectPrivate::Connection::isSingleShot
extern "C" Q_DECL_EXPORT
void ritual_set_14QObjectPrivate10Connection12isSingleShot(
    QObjectPrivate::Connection *self,
    ushort value) {
  self->isSingleShot = value;
}
