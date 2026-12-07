//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4mm_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4mm_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::GCStateMachine::StepTiming::~StepTiming()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV414GCStateMachine10StepTimingD1Ev(
    QV4::GCStateMachine::StepTiming *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::GCStateMachine::StepTiming::StepTiming()
extern "C" Q_DECL_EXPORT
QV4::GCStateMachine::StepTiming *ritual_ZN3QV414GCStateMachine10StepTimingC1Ev() {
  return new QV4::GCStateMachine::StepTiming();
}

//  QV4::GCStateMachine::StepTiming::StepTiming(const
//      QV4::GCStateMachine::StepTiming &other)
extern "C" Q_DECL_EXPORT
QV4::GCStateMachine::StepTiming *ritual_ZN3QV414GCStateMachine10StepTimingC1ERKS1_(
    const QV4::GCStateMachine::StepTiming *other) {
  return new QV4::GCStateMachine::StepTiming(*other);
}

//  reads the data member qint64 QV4::GCStateMachine::StepTiming::rolling_sum
extern "C" Q_DECL_EXPORT
qint64 ritual_get_3QV414GCStateMachine10StepTiming11rolling_sum(
    QV4::GCStateMachine::StepTiming *self) {
  return self->rolling_sum;
}

//  writes the data member qint64
//      QV4::GCStateMachine::StepTiming::rolling_sum
extern "C" Q_DECL_EXPORT
void ritual_set_3QV414GCStateMachine10StepTiming11rolling_sum(
    QV4::GCStateMachine::StepTiming *self,
    qint64 value) {
  self->rolling_sum = value;
}

//  reads the data member qint64 QV4::GCStateMachine::StepTiming::count
extern "C" Q_DECL_EXPORT
qint64 ritual_get_3QV414GCStateMachine10StepTiming5count(
    QV4::GCStateMachine::StepTiming *self) {
  return self->count;
}

//  writes the data member qint64 QV4::GCStateMachine::StepTiming::count
extern "C" Q_DECL_EXPORT
void ritual_set_3QV414GCStateMachine10StepTiming5count(
    QV4::GCStateMachine::StepTiming *self,
    qint64 value) {
  self->count = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::GCStateMachine::StepTiming, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_GCStateMachine_StepTiming() {
  return new QMetaType(QMetaType::fromType<QV4::GCStateMachine::StepTiming>());
}
