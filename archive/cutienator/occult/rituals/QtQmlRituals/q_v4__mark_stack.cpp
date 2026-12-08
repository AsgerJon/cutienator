//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4mmdefs_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4mmdefs_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qdeadlinetimer.h>

//  QV4::MarkStack::MarkStack(ExecutionEngine *engine)
extern "C" Q_DECL_EXPORT
QV4::MarkStack *ritual_ZN3QV49MarkStackC1EPNS_15ExecutionEngineE(
    QV4::ExecutionEngine *engine) {
  return new QV4::MarkStack(engine);
}

//  QV4::MarkStack::~MarkStack()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV49MarkStackD1Ev(QV4::MarkStack *self) {
  delete self;
}

//  void QV4::MarkStack::push(Heap::Base *m)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV49MarkStack4pushEPNS_4Heap4BaseE(
    QV4::MarkStack *self,
    QV4::Heap::Base *m) {
  self->push(m);
}

//  bool QV4::MarkStack::isEmpty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK3QV49MarkStack7isEmptyEv(const QV4::MarkStack *self) {
  return self->isEmpty();
}

//  qptrdiff QV4::MarkStack::remainingBeforeSoftLimit() const
extern "C" Q_DECL_EXPORT
qptrdiff ritual_ZNK3QV49MarkStack24remainingBeforeSoftLimitEv(
    const QV4::MarkStack *self) {
  return self->remainingBeforeSoftLimit();
}

//  ExecutionEngine *QV4::MarkStack::engine() const
extern "C" Q_DECL_EXPORT
QV4::ExecutionEngine *ritual_ZNK3QV49MarkStack6engineEv(
    const QV4::MarkStack *self) {
  return self->engine();
}

//  void QV4::MarkStack::drain()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV49MarkStack5drainEv(QV4::MarkStack *self) {
  self->drain();
}

//  DrainState QV4::MarkStack::drain(QDeadlineTimer deadline)
extern "C" Q_DECL_EXPORT
QV4::MarkStack::DrainState ritual_ZN3QV49MarkStack5drainE14QDeadlineTimer(
    QV4::MarkStack *self,
    const QDeadlineTimer *deadline) {
  return self->drain(*deadline);
}

//  void QV4::MarkStack::setSoftLimit(size_t size)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV49MarkStack12setSoftLimitEm(
    QV4::MarkStack *self,
    size_t size) {
  self->setSoftLimit(size);
}

//  Heap::Base *QV4::MarkStack::pop()
extern "C" Q_DECL_EXPORT
QV4::Heap::Base *ritual_ZN3QV49MarkStack3popEv(QV4::MarkStack *self) {
  return self->pop();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::MarkStack::MarkStack(const QV4::MarkStack &other)
extern "C" Q_DECL_EXPORT
QV4::MarkStack *ritual_ZN3QV49MarkStackC1ERKS0_(
    const QV4::MarkStack *other) {
  return new QV4::MarkStack(*other);
}

//  reads the data member Heap::Base ** QV4::MarkStack::m_top
extern "C" Q_DECL_EXPORT
QV4::Heap::Base **ritual_get_3QV49MarkStack5m_top(QV4::MarkStack *self) {
  return self->m_top;
}

//  writes the data member Heap::Base ** QV4::MarkStack::m_top
extern "C" Q_DECL_EXPORT
void ritual_set_3QV49MarkStack5m_top(
    QV4::MarkStack *self,
    QV4::Heap::Base **value) {
  self->m_top = value;
}

//  reads the data member Heap::Base ** QV4::MarkStack::m_base
extern "C" Q_DECL_EXPORT
QV4::Heap::Base **ritual_get_3QV49MarkStack6m_base(QV4::MarkStack *self) {
  return self->m_base;
}

//  writes the data member Heap::Base ** QV4::MarkStack::m_base
extern "C" Q_DECL_EXPORT
void ritual_set_3QV49MarkStack6m_base(
    QV4::MarkStack *self,
    QV4::Heap::Base **value) {
  self->m_base = value;
}

//  reads the data member Heap::Base ** QV4::MarkStack::m_softLimit
extern "C" Q_DECL_EXPORT
QV4::Heap::Base **ritual_get_3QV49MarkStack11m_softLimit(
    QV4::MarkStack *self) {
  return self->m_softLimit;
}

//  writes the data member Heap::Base ** QV4::MarkStack::m_softLimit
extern "C" Q_DECL_EXPORT
void ritual_set_3QV49MarkStack11m_softLimit(
    QV4::MarkStack *self,
    QV4::Heap::Base **value) {
  self->m_softLimit = value;
}

//  reads the data member Heap::Base ** QV4::MarkStack::m_hardLimit
extern "C" Q_DECL_EXPORT
QV4::Heap::Base **ritual_get_3QV49MarkStack11m_hardLimit(
    QV4::MarkStack *self) {
  return self->m_hardLimit;
}

//  writes the data member Heap::Base ** QV4::MarkStack::m_hardLimit
extern "C" Q_DECL_EXPORT
void ritual_set_3QV49MarkStack11m_hardLimit(
    QV4::MarkStack *self,
    QV4::Heap::Base **value) {
  self->m_hardLimit = value;
}

//  reads the data member ExecutionEngine * QV4::MarkStack::m_engine
extern "C" Q_DECL_EXPORT
QV4::ExecutionEngine *ritual_get_3QV49MarkStack8m_engine(
    QV4::MarkStack *self) {
  return self->m_engine;
}

//  writes the data member ExecutionEngine * QV4::MarkStack::m_engine
extern "C" Q_DECL_EXPORT
void ritual_set_3QV49MarkStack8m_engine(
    QV4::MarkStack *self,
    QV4::ExecutionEngine *value) {
  self->m_engine = value;
}

//  reads the data member quintptr QV4::MarkStack::m_drainRecursion
extern "C" Q_DECL_EXPORT
quintptr ritual_get_3QV49MarkStack16m_drainRecursion(QV4::MarkStack *self) {
  return self->m_drainRecursion;
}

//  writes the data member quintptr QV4::MarkStack::m_drainRecursion
extern "C" Q_DECL_EXPORT
void ritual_set_3QV49MarkStack16m_drainRecursion(
    QV4::MarkStack *self,
    quintptr value) {
  self->m_drainRecursion = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::MarkStack, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_MarkStack() {
  return new QMetaType(QMetaType::fromType<QV4::MarkStack>());
}
