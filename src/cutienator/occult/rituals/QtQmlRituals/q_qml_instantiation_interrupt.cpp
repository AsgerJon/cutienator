//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlvme_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlvme_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qdeadlinetimer.h>

//  QQmlInstantiationInterrupt::QQmlInstantiationInterrupt()
extern "C" Q_DECL_EXPORT
QQmlInstantiationInterrupt *ritual_ZN26QQmlInstantiationInterruptC1Ev() {
  return new QQmlInstantiationInterrupt();
}

//  QQmlInstantiationInterrupt::QQmlInstantiationInterrupt(std::atomic<bool>
//      *runWhile, QDeadlineTimer deadline)
extern "C" Q_DECL_EXPORT
QQmlInstantiationInterrupt *ritual_ZN26QQmlInstantiationInterruptC1EPSt6atomicIbE14QDeadlineTimer(
    std::atomic<bool> *runWhile,
    const QDeadlineTimer *deadline) {
  return new QQmlInstantiationInterrupt(runWhile, *deadline);
}

//  QQmlInstantiationInterrupt::QQmlInstantiationInterrupt(QDeadlineTimer
//      deadline)
extern "C" Q_DECL_EXPORT
QQmlInstantiationInterrupt *ritual_ZN26QQmlInstantiationInterruptC1E14QDeadlineTimer(
    const QDeadlineTimer *deadline) {
  return new QQmlInstantiationInterrupt(*deadline);
}

//  bool QQmlInstantiationInterrupt::shouldInterrupt() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK26QQmlInstantiationInterrupt15shouldInterruptEv(
    const QQmlInstantiationInterrupt *self) {
  return self->shouldInterrupt();
}

//  QQmlInstantiationInterrupt::~QQmlInstantiationInterrupt()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QQmlInstantiationInterruptD1Ev(
    QQmlInstantiationInterrupt *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlInstantiationInterrupt::QQmlInstantiationInterrupt(const
//      QQmlInstantiationInterrupt &other)
extern "C" Q_DECL_EXPORT
QQmlInstantiationInterrupt *ritual_ZN26QQmlInstantiationInterruptC1ERKS_(
    const QQmlInstantiationInterrupt *other) {
  return new QQmlInstantiationInterrupt(*other);
}

//  reads the data member Mode QQmlInstantiationInterrupt::mode
extern "C" Q_DECL_EXPORT
QQmlInstantiationInterrupt::Mode ritual_get_26QQmlInstantiationInterrupt4mode(
    QQmlInstantiationInterrupt *self) {
  return self->mode;
}

//  writes the data member Mode QQmlInstantiationInterrupt::mode
extern "C" Q_DECL_EXPORT
void ritual_set_26QQmlInstantiationInterrupt4mode(
    QQmlInstantiationInterrupt *self,
    QQmlInstantiationInterrupt::Mode value) {
  self->mode = value;
}

//  reads the data member QDeadlineTimer QQmlInstantiationInterrupt::deadline
extern "C" Q_DECL_EXPORT
QDeadlineTimer *ritual_get_26QQmlInstantiationInterrupt8deadline(
    QQmlInstantiationInterrupt *self) {
  return &self->deadline;
}

//  writes the data member QDeadlineTimer
//      QQmlInstantiationInterrupt::deadline
extern "C" Q_DECL_EXPORT
void ritual_set_26QQmlInstantiationInterrupt8deadline(
    QQmlInstantiationInterrupt *self,
    const QDeadlineTimer *value) {
  self->deadline = *value;
}

//  reads the data member std::atomic<bool> *
//      QQmlInstantiationInterrupt::runWhile
extern "C" Q_DECL_EXPORT
std::atomic<bool> *ritual_get_26QQmlInstantiationInterrupt8runWhile(
    QQmlInstantiationInterrupt *self) {
  return self->runWhile;
}

//  writes the data member std::atomic<bool> *
//      QQmlInstantiationInterrupt::runWhile
extern "C" Q_DECL_EXPORT
void ritual_set_26QQmlInstantiationInterrupt8runWhile(
    QQmlInstantiationInterrupt *self,
    std::atomic<bool> *value) {
  self->runWhile = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlInstantiationInterrupt, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlInstantiationInterrupt() {
  return new QMetaType(QMetaType::fromType<QQmlInstantiationInterrupt>());
}
