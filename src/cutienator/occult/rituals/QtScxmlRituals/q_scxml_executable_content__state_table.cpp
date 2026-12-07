//  Written by dev_tooling.RitualGenerator from the records of
//  QtScxml/6.12.0/QtScxml/private/qscxmlexecutablecontent_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtScxml/private/qscxmlglobals_p.h>
#include <QtScxml/QtScxml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtScxml/private/qscxmlexecutablecontent_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QScxmlExecutableContent::StateTable::StateTable()
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::StateTable *ritual_ZN23QScxmlExecutableContent10StateTableC1Ev() {
  return new QScxmlExecutableContent::StateTable();
}

//  const State &QScxmlExecutableContent::StateTable::state(int idx) const
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::StateTable::State *ritual_ZNK23QScxmlExecutableContent10StateTable5stateEi(
    const QScxmlExecutableContent::StateTable *self,
    int idx) {
  return new QScxmlExecutableContent::StateTable::State(self->state(idx));
}

//  const Transition &QScxmlExecutableContent::StateTable::transition(int
//      idx) const
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::StateTable::Transition *ritual_ZNK23QScxmlExecutableContent10StateTable10transitionEi(
    const QScxmlExecutableContent::StateTable *self,
    int idx) {
  return new QScxmlExecutableContent::StateTable::Transition(
      self->transition(
          idx));
}

//  const Array QScxmlExecutableContent::StateTable::array(int idx) const
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::StateTable::Array *ritual_ZNK23QScxmlExecutableContent10StateTable5arrayEi(
    const QScxmlExecutableContent::StateTable *self,
    int idx) {
  return new QScxmlExecutableContent::StateTable::Array(self->array(idx));
}

//  QScxmlExecutableContent::StateTable::~StateTable()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QScxmlExecutableContent10StateTableD1Ev(
    QScxmlExecutableContent::StateTable *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QScxmlExecutableContent::StateTable::StateTable(const
//      QScxmlExecutableContent::StateTable &other)
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::StateTable *ritual_ZN23QScxmlExecutableContent10StateTableC1ERKS0_(
    const QScxmlExecutableContent::StateTable *other) {
  return new QScxmlExecutableContent::StateTable(*other);
}

//  reads the data member int QScxmlExecutableContent::StateTable::version
extern "C" Q_DECL_EXPORT
int ritual_get_23QScxmlExecutableContent10StateTable7version(
    QScxmlExecutableContent::StateTable *self) {
  return self->version;
}

//  writes the data member int QScxmlExecutableContent::StateTable::version
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent10StateTable7version(
    QScxmlExecutableContent::StateTable *self,
    int value) {
  self->version = value;
}

//  reads the data member int QScxmlExecutableContent::StateTable::name
extern "C" Q_DECL_EXPORT
int ritual_get_23QScxmlExecutableContent10StateTable4name(
    QScxmlExecutableContent::StateTable *self) {
  return self->name;
}

//  writes the data member int QScxmlExecutableContent::StateTable::name
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent10StateTable4name(
    QScxmlExecutableContent::StateTable *self,
    int value) {
  self->name = value;
}

//  reads the data member int
//      QScxmlExecutableContent::StateTable::childStates
extern "C" Q_DECL_EXPORT
int ritual_get_23QScxmlExecutableContent10StateTable11childStates(
    QScxmlExecutableContent::StateTable *self) {
  return self->childStates;
}

//  writes the data member int
//      QScxmlExecutableContent::StateTable::childStates
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent10StateTable11childStates(
    QScxmlExecutableContent::StateTable *self,
    int value) {
  self->childStates = value;
}

//  reads the data member int
//      QScxmlExecutableContent::StateTable::initialTransition
extern "C" Q_DECL_EXPORT
int ritual_get_23QScxmlExecutableContent10StateTable17initialTransition(
    QScxmlExecutableContent::StateTable *self) {
  return self->initialTransition;
}

//  writes the data member int
//      QScxmlExecutableContent::StateTable::initialTransition
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent10StateTable17initialTransition(
    QScxmlExecutableContent::StateTable *self,
    int value) {
  self->initialTransition = value;
}

//  reads the data member int
//      QScxmlExecutableContent::StateTable::initialSetup
extern "C" Q_DECL_EXPORT
int ritual_get_23QScxmlExecutableContent10StateTable12initialSetup(
    QScxmlExecutableContent::StateTable *self) {
  return self->initialSetup;
}

//  writes the data member int
//      QScxmlExecutableContent::StateTable::initialSetup
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent10StateTable12initialSetup(
    QScxmlExecutableContent::StateTable *self,
    int value) {
  self->initialSetup = value;
}

//  reads the data member int
//      QScxmlExecutableContent::StateTable::maxServiceId
extern "C" Q_DECL_EXPORT
int ritual_get_23QScxmlExecutableContent10StateTable12maxServiceId(
    QScxmlExecutableContent::StateTable *self) {
  return self->maxServiceId;
}

//  writes the data member int
//      QScxmlExecutableContent::StateTable::maxServiceId
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent10StateTable12maxServiceId(
    QScxmlExecutableContent::StateTable *self,
    int value) {
  self->maxServiceId = value;
}

//  reads the data member int
//      QScxmlExecutableContent::StateTable::stateOffset
extern "C" Q_DECL_EXPORT
int ritual_get_23QScxmlExecutableContent10StateTable11stateOffset(
    QScxmlExecutableContent::StateTable *self) {
  return self->stateOffset;
}

//  writes the data member int
//      QScxmlExecutableContent::StateTable::stateOffset
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent10StateTable11stateOffset(
    QScxmlExecutableContent::StateTable *self,
    int value) {
  self->stateOffset = value;
}

//  reads the data member int QScxmlExecutableContent::StateTable::stateCount
extern "C" Q_DECL_EXPORT
int ritual_get_23QScxmlExecutableContent10StateTable10stateCount(
    QScxmlExecutableContent::StateTable *self) {
  return self->stateCount;
}

//  writes the data member int
//      QScxmlExecutableContent::StateTable::stateCount
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent10StateTable10stateCount(
    QScxmlExecutableContent::StateTable *self,
    int value) {
  self->stateCount = value;
}

//  reads the data member int
//      QScxmlExecutableContent::StateTable::transitionOffset
extern "C" Q_DECL_EXPORT
int ritual_get_23QScxmlExecutableContent10StateTable16transitionOffset(
    QScxmlExecutableContent::StateTable *self) {
  return self->transitionOffset;
}

//  writes the data member int
//      QScxmlExecutableContent::StateTable::transitionOffset
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent10StateTable16transitionOffset(
    QScxmlExecutableContent::StateTable *self,
    int value) {
  self->transitionOffset = value;
}

//  reads the data member int
//      QScxmlExecutableContent::StateTable::transitionCount
extern "C" Q_DECL_EXPORT
int ritual_get_23QScxmlExecutableContent10StateTable15transitionCount(
    QScxmlExecutableContent::StateTable *self) {
  return self->transitionCount;
}

//  writes the data member int
//      QScxmlExecutableContent::StateTable::transitionCount
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent10StateTable15transitionCount(
    QScxmlExecutableContent::StateTable *self,
    int value) {
  self->transitionCount = value;
}

//  reads the data member int
//      QScxmlExecutableContent::StateTable::arrayOffset
extern "C" Q_DECL_EXPORT
int ritual_get_23QScxmlExecutableContent10StateTable11arrayOffset(
    QScxmlExecutableContent::StateTable *self) {
  return self->arrayOffset;
}

//  writes the data member int
//      QScxmlExecutableContent::StateTable::arrayOffset
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent10StateTable11arrayOffset(
    QScxmlExecutableContent::StateTable *self,
    int value) {
  self->arrayOffset = value;
}

//  reads the data member int QScxmlExecutableContent::StateTable::arraySize
extern "C" Q_DECL_EXPORT
int ritual_get_23QScxmlExecutableContent10StateTable9arraySize(
    QScxmlExecutableContent::StateTable *self) {
  return self->arraySize;
}

//  writes the data member int QScxmlExecutableContent::StateTable::arraySize
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent10StateTable9arraySize(
    QScxmlExecutableContent::StateTable *self,
    int value) {
  self->arraySize = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QScxmlExecutableContent::StateTable, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QScxmlExecutableContent_StateTable() {
  return new QMetaType(QMetaType::fromType<QScxmlExecutableContent::StateTable>());
}
