//  Written by dev_tooling.RitualGenerator from the records of
//  QtScxml/6.12.0/QtScxml/private/qscxmlexecutablecontent_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtScxml/private/qscxmlglobals_p.h>
#include <QtScxml/QtScxml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtScxml/private/qscxmlexecutablecontent_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QScxmlExecutableContent::StateTable::State::State()
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::StateTable::State *ritual_ZN23QScxmlExecutableContent10StateTable5StateC1Ev() {
  return new QScxmlExecutableContent::StateTable::State();
}

//  bool QScxmlExecutableContent::StateTable::State::isAtomic() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK23QScxmlExecutableContent10StateTable5State8isAtomicEv(
    const QScxmlExecutableContent::StateTable::State *self) {
  return self->isAtomic();
}

//  bool QScxmlExecutableContent::StateTable::State::isCompound() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK23QScxmlExecutableContent10StateTable5State10isCompoundEv(
    const QScxmlExecutableContent::StateTable::State *self) {
  return self->isCompound();
}

//  bool QScxmlExecutableContent::StateTable::State::parentIsScxmlElement()
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK23QScxmlExecutableContent10StateTable5State20parentIsScxmlElementEv(
    const QScxmlExecutableContent::StateTable::State *self) {
  return self->parentIsScxmlElement();
}

//  bool QScxmlExecutableContent::StateTable::State::isHistoryState() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK23QScxmlExecutableContent10StateTable5State14isHistoryStateEv(
    const QScxmlExecutableContent::StateTable::State *self) {
  return self->isHistoryState();
}

//  bool QScxmlExecutableContent::StateTable::State::isParallel() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK23QScxmlExecutableContent10StateTable5State10isParallelEv(
    const QScxmlExecutableContent::StateTable::State *self) {
  return self->isParallel();
}

//  QScxmlExecutableContent::StateTable::State::~State()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QScxmlExecutableContent10StateTable5StateD1Ev(
    QScxmlExecutableContent::StateTable::State *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QScxmlExecutableContent::StateTable::State::State(const
//      QScxmlExecutableContent::StateTable::State &other)
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::StateTable::State *ritual_ZN23QScxmlExecutableContent10StateTable5StateC1ERKS1_(
    const QScxmlExecutableContent::StateTable::State *other) {
  return new QScxmlExecutableContent::StateTable::State(*other);
}

//  reads the data member int
//      QScxmlExecutableContent::StateTable::State::name
extern "C" Q_DECL_EXPORT
int ritual_get_23QScxmlExecutableContent10StateTable5State4name(
    QScxmlExecutableContent::StateTable::State *self) {
  return self->name;
}

//  writes the data member int
//      QScxmlExecutableContent::StateTable::State::name
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent10StateTable5State4name(
    QScxmlExecutableContent::StateTable::State *self,
    int value) {
  self->name = value;
}

//  reads the data member int
//      QScxmlExecutableContent::StateTable::State::parent
extern "C" Q_DECL_EXPORT
int ritual_get_23QScxmlExecutableContent10StateTable5State6parent(
    QScxmlExecutableContent::StateTable::State *self) {
  return self->parent;
}

//  writes the data member int
//      QScxmlExecutableContent::StateTable::State::parent
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent10StateTable5State6parent(
    QScxmlExecutableContent::StateTable::State *self,
    int value) {
  self->parent = value;
}

//  reads the data member int
//      QScxmlExecutableContent::StateTable::State::initialTransition
extern "C" Q_DECL_EXPORT
int ritual_get_23QScxmlExecutableContent10StateTable5State17initialTransition(
    QScxmlExecutableContent::StateTable::State *self) {
  return self->initialTransition;
}

//  writes the data member int
//      QScxmlExecutableContent::StateTable::State::initialTransition
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent10StateTable5State17initialTransition(
    QScxmlExecutableContent::StateTable::State *self,
    int value) {
  self->initialTransition = value;
}

//  reads the data member int
//      QScxmlExecutableContent::StateTable::State::initInstructions
extern "C" Q_DECL_EXPORT
int ritual_get_23QScxmlExecutableContent10StateTable5State16initInstructions(
    QScxmlExecutableContent::StateTable::State *self) {
  return self->initInstructions;
}

//  writes the data member int
//      QScxmlExecutableContent::StateTable::State::initInstructions
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent10StateTable5State16initInstructions(
    QScxmlExecutableContent::StateTable::State *self,
    int value) {
  self->initInstructions = value;
}

//  reads the data member int
//      QScxmlExecutableContent::StateTable::State::entryInstructions
extern "C" Q_DECL_EXPORT
int ritual_get_23QScxmlExecutableContent10StateTable5State17entryInstructions(
    QScxmlExecutableContent::StateTable::State *self) {
  return self->entryInstructions;
}

//  writes the data member int
//      QScxmlExecutableContent::StateTable::State::entryInstructions
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent10StateTable5State17entryInstructions(
    QScxmlExecutableContent::StateTable::State *self,
    int value) {
  self->entryInstructions = value;
}

//  reads the data member int
//      QScxmlExecutableContent::StateTable::State::exitInstructions
extern "C" Q_DECL_EXPORT
int ritual_get_23QScxmlExecutableContent10StateTable5State16exitInstructions(
    QScxmlExecutableContent::StateTable::State *self) {
  return self->exitInstructions;
}

//  writes the data member int
//      QScxmlExecutableContent::StateTable::State::exitInstructions
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent10StateTable5State16exitInstructions(
    QScxmlExecutableContent::StateTable::State *self,
    int value) {
  self->exitInstructions = value;
}

//  reads the data member int
//      QScxmlExecutableContent::StateTable::State::doneData
extern "C" Q_DECL_EXPORT
int ritual_get_23QScxmlExecutableContent10StateTable5State8doneData(
    QScxmlExecutableContent::StateTable::State *self) {
  return self->doneData;
}

//  writes the data member int
//      QScxmlExecutableContent::StateTable::State::doneData
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent10StateTable5State8doneData(
    QScxmlExecutableContent::StateTable::State *self,
    int value) {
  self->doneData = value;
}

//  reads the data member int
//      QScxmlExecutableContent::StateTable::State::childStates
extern "C" Q_DECL_EXPORT
int ritual_get_23QScxmlExecutableContent10StateTable5State11childStates(
    QScxmlExecutableContent::StateTable::State *self) {
  return self->childStates;
}

//  writes the data member int
//      QScxmlExecutableContent::StateTable::State::childStates
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent10StateTable5State11childStates(
    QScxmlExecutableContent::StateTable::State *self,
    int value) {
  self->childStates = value;
}

//  reads the data member int
//      QScxmlExecutableContent::StateTable::State::transitions
extern "C" Q_DECL_EXPORT
int ritual_get_23QScxmlExecutableContent10StateTable5State11transitions(
    QScxmlExecutableContent::StateTable::State *self) {
  return self->transitions;
}

//  writes the data member int
//      QScxmlExecutableContent::StateTable::State::transitions
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent10StateTable5State11transitions(
    QScxmlExecutableContent::StateTable::State *self,
    int value) {
  self->transitions = value;
}

//  reads the data member int
//      QScxmlExecutableContent::StateTable::State::serviceFactoryIds
extern "C" Q_DECL_EXPORT
int ritual_get_23QScxmlExecutableContent10StateTable5State17serviceFactoryIds(
    QScxmlExecutableContent::StateTable::State *self) {
  return self->serviceFactoryIds;
}

//  writes the data member int
//      QScxmlExecutableContent::StateTable::State::serviceFactoryIds
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent10StateTable5State17serviceFactoryIds(
    QScxmlExecutableContent::StateTable::State *self,
    int value) {
  self->serviceFactoryIds = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QScxmlExecutableContent::StateTable::State, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QScxmlExecutableContent_StateTable_State() {
  return new QMetaType(QMetaType::fromType<QScxmlExecutableContent::StateTable::State>());
}
