//  Written by dev_tooling.RitualGenerator from the records of
//  QtScxml/6.12.0/QtScxml/private/qscxmlstatemachine_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtScxml/private/qscxmlglobals_p.h>
#include <QtScxml/QtScxml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtScxml/private/qscxmlstatemachine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QScxmlStateMachinePrivate::Queue::Queue()
extern "C" Q_DECL_EXPORT
QScxmlStateMachinePrivate::Queue *ritual_ZN25QScxmlStateMachinePrivate5QueueC1Ev() {
  return new QScxmlStateMachinePrivate::Queue();
}

//  QScxmlStateMachinePrivate::Queue::~Queue()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QScxmlStateMachinePrivate5QueueD1Ev(
    QScxmlStateMachinePrivate::Queue *self) {
  delete self;
}

//  void QScxmlStateMachinePrivate::Queue::enqueue(QScxmlEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QScxmlStateMachinePrivate5Queue7enqueueEP11QScxmlEvent(
    QScxmlStateMachinePrivate::Queue *self,
    QScxmlEvent *e) {
  self->enqueue(e);
}

//  bool QScxmlStateMachinePrivate::Queue::isEmpty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK25QScxmlStateMachinePrivate5Queue7isEmptyEv(
    const QScxmlStateMachinePrivate::Queue *self) {
  return self->isEmpty();
}

//  QScxmlEvent *QScxmlStateMachinePrivate::Queue::dequeue()
extern "C" Q_DECL_EXPORT
QScxmlEvent *ritual_ZN25QScxmlStateMachinePrivate5Queue7dequeueEv(
    QScxmlStateMachinePrivate::Queue *self) {
  return self->dequeue();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtScxml/qscxmlevent.h>
#include <QtCore/qlist.h>

//  QScxmlStateMachinePrivate::Queue::Queue(const
//      QScxmlStateMachinePrivate::Queue &other)
extern "C" Q_DECL_EXPORT
QScxmlStateMachinePrivate::Queue *ritual_ZN25QScxmlStateMachinePrivate5QueueC1ERKS0_(
    const QScxmlStateMachinePrivate::Queue *other) {
  return new QScxmlStateMachinePrivate::Queue(*other);
}

//  reads the data member QList<QScxmlEvent *>
//      QScxmlStateMachinePrivate::Queue::storage
extern "C" Q_DECL_EXPORT
QList<QScxmlEvent *> *ritual_get_25QScxmlStateMachinePrivate5Queue7storage(
    QScxmlStateMachinePrivate::Queue *self) {
  return &self->storage;
}

//  writes the data member QList<QScxmlEvent *>
//      QScxmlStateMachinePrivate::Queue::storage
extern "C" Q_DECL_EXPORT
void ritual_set_25QScxmlStateMachinePrivate5Queue7storage(
    QScxmlStateMachinePrivate::Queue *self,
    const QList<QScxmlEvent *> *value) {
  self->storage = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QScxmlStateMachinePrivate::Queue, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QScxmlStateMachinePrivate_Queue() {
  return new QMetaType(QMetaType::fromType<QScxmlStateMachinePrivate::Queue>());
}
