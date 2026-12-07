//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4mm_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4mm_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QV4::GCStateMachine::step()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV414GCStateMachine4stepEv(QV4::GCStateMachine *self) {
  self->step();
}

//  bool QV4::GCStateMachine::inProgress()
extern "C" Q_DECL_EXPORT
bool ritual_ZN3QV414GCStateMachine10inProgressEv(QV4::GCStateMachine *self) {
  return self->inProgress();
}

//  void QV4::GCStateMachine::reset()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV414GCStateMachine5resetEv(QV4::GCStateMachine *self) {
  self->reset();
}

//  void QV4::GCStateMachine::transition()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV414GCStateMachine10transitionEv(QV4::GCStateMachine *self) {
  self->transition();
}

//  void QV4::GCStateMachine::handleTimeout(GCState state)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV414GCStateMachine13handleTimeoutENS0_7GCStateE(
    QV4::GCStateMachine *self,
    QV4::GCStateMachine::GCState state) {
  self->handleTimeout(state);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qdeadlinetimer.h>

//  reads the data member GCState QV4::GCStateMachine::state
extern "C" Q_DECL_EXPORT
QV4::GCStateMachine::GCState ritual_get_3QV414GCStateMachine5state(
    QV4::GCStateMachine *self) {
  return self->state;
}

//  writes the data member GCState QV4::GCStateMachine::state
extern "C" Q_DECL_EXPORT
void ritual_set_3QV414GCStateMachine5state(
    QV4::GCStateMachine *self,
    QV4::GCStateMachine::GCState value) {
  self->state = value;
}

//  reads the data member std::chrono::microseconds
//      QV4::GCStateMachine::timeLimit
extern "C" Q_DECL_EXPORT
long long ritual_get_3QV414GCStateMachine9timeLimit(
    QV4::GCStateMachine *self) {
  return static_cast<long long>(self->timeLimit.count());
}

//  writes the data member std::chrono::microseconds
//      QV4::GCStateMachine::timeLimit
extern "C" Q_DECL_EXPORT
void ritual_set_3QV414GCStateMachine9timeLimit(
    QV4::GCStateMachine *self,
    long long value) {
  self->timeLimit = std::chrono::microseconds(value);
}

//  reads the data member QDeadlineTimer QV4::GCStateMachine::deadline
extern "C" Q_DECL_EXPORT
QDeadlineTimer *ritual_get_3QV414GCStateMachine8deadline(
    QV4::GCStateMachine *self) {
  return &self->deadline;
}

//  writes the data member QDeadlineTimer QV4::GCStateMachine::deadline
extern "C" Q_DECL_EXPORT
void ritual_set_3QV414GCStateMachine8deadline(
    QV4::GCStateMachine *self,
    const QDeadlineTimer *value) {
  self->deadline = *value;
}

//  reads the data member MemoryManager * QV4::GCStateMachine::mm
extern "C" Q_DECL_EXPORT
QV4::MemoryManager *ritual_get_3QV414GCStateMachine2mm(
    QV4::GCStateMachine *self) {
  return self->mm;
}

//  writes the data member MemoryManager * QV4::GCStateMachine::mm
extern "C" Q_DECL_EXPORT
void ritual_set_3QV414GCStateMachine2mm(
    QV4::GCStateMachine *self,
    QV4::MemoryManager *value) {
  self->mm = value;
}

//  reads the data member bool QV4::GCStateMachine::collectTimings
extern "C" Q_DECL_EXPORT
bool ritual_get_3QV414GCStateMachine14collectTimings(
    QV4::GCStateMachine *self) {
  return self->collectTimings;
}

//  writes the data member bool QV4::GCStateMachine::collectTimings
extern "C" Q_DECL_EXPORT
void ritual_set_3QV414GCStateMachine14collectTimings(
    QV4::GCStateMachine *self,
    bool value) {
  self->collectTimings = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  the meta-object moc wrote for QV4::GCStateMachine, which Qt marks
//      Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QV4_GCStateMachine() {
  return &QV4::GCStateMachine::staticMetaObject;
}
