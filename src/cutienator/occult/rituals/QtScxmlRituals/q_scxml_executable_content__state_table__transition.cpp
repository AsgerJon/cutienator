//  Written by dev_tooling.RitualGenerator from the records of
//  QtScxml/6.12.0/QtScxml/private/qscxmlexecutablecontent_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtScxml/private/qscxmlglobals_p.h>
#include <QtScxml/QtScxml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtScxml/private/qscxmlexecutablecontent_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QScxmlExecutableContent::StateTable::Transition::Transition()
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::StateTable::Transition *ritual_ZN23QScxmlExecutableContent10StateTable10TransitionC1Ev() {
  return new QScxmlExecutableContent::StateTable::Transition();
}

//  QScxmlExecutableContent::StateTable::Transition::~Transition()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QScxmlExecutableContent10StateTable10TransitionD1Ev(
    QScxmlExecutableContent::StateTable::Transition *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QScxmlExecutableContent::StateTable::Transition::Transition(const
//      QScxmlExecutableContent::StateTable::Transition &other)
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::StateTable::Transition *ritual_ZN23QScxmlExecutableContent10StateTable10TransitionC1ERKS1_(
    const QScxmlExecutableContent::StateTable::Transition *other) {
  return new QScxmlExecutableContent::StateTable::Transition(*other);
}

//  reads the data member int
//      QScxmlExecutableContent::StateTable::Transition::events
extern "C" Q_DECL_EXPORT
int ritual_get_23QScxmlExecutableContent10StateTable10Transition6events(
    QScxmlExecutableContent::StateTable::Transition *self) {
  return self->events;
}

//  writes the data member int
//      QScxmlExecutableContent::StateTable::Transition::events
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent10StateTable10Transition6events(
    QScxmlExecutableContent::StateTable::Transition *self,
    int value) {
  self->events = value;
}

//  reads the data member int
//      QScxmlExecutableContent::StateTable::Transition::condition
extern "C" Q_DECL_EXPORT
int ritual_get_23QScxmlExecutableContent10StateTable10Transition9condition(
    QScxmlExecutableContent::StateTable::Transition *self) {
  return self->condition;
}

//  writes the data member int
//      QScxmlExecutableContent::StateTable::Transition::condition
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent10StateTable10Transition9condition(
    QScxmlExecutableContent::StateTable::Transition *self,
    int value) {
  self->condition = value;
}

//  reads the data member int
//      QScxmlExecutableContent::StateTable::Transition::source
extern "C" Q_DECL_EXPORT
int ritual_get_23QScxmlExecutableContent10StateTable10Transition6source(
    QScxmlExecutableContent::StateTable::Transition *self) {
  return self->source;
}

//  writes the data member int
//      QScxmlExecutableContent::StateTable::Transition::source
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent10StateTable10Transition6source(
    QScxmlExecutableContent::StateTable::Transition *self,
    int value) {
  self->source = value;
}

//  reads the data member int
//      QScxmlExecutableContent::StateTable::Transition::targets
extern "C" Q_DECL_EXPORT
int ritual_get_23QScxmlExecutableContent10StateTable10Transition7targets(
    QScxmlExecutableContent::StateTable::Transition *self) {
  return self->targets;
}

//  writes the data member int
//      QScxmlExecutableContent::StateTable::Transition::targets
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent10StateTable10Transition7targets(
    QScxmlExecutableContent::StateTable::Transition *self,
    int value) {
  self->targets = value;
}

//  reads the data member int
//      QScxmlExecutableContent::StateTable::Transition::transitionInstructio
//      ns
extern "C" Q_DECL_EXPORT
int ritual_get_23QScxmlExecutableContent10StateTable10Transition22transitionInstructions(
    QScxmlExecutableContent::StateTable::Transition *self) {
  return self->transitionInstructions;
}

//  writes the data member int
//      QScxmlExecutableContent::StateTable::Transition::transitionInstructio
//      ns
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent10StateTable10Transition22transitionInstructions(
    QScxmlExecutableContent::StateTable::Transition *self,
    int value) {
  self->transitionInstructions = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QScxmlExecutableContent::StateTable::Transition, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QScxmlExecutableContent_StateTable_Transition() {
  return new QMetaType(QMetaType::fromType<QScxmlExecutableContent::StateTable::Transition>());
}
