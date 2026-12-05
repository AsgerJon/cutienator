//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4codegen_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qv4codegen_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Compiler::Codegen::OptionalChainState::OptionalChainState()
extern "C" Q_DECL_EXPORT
QV4::Compiler::Codegen::OptionalChainState *ritual_ZN3QV48Compiler7Codegen18OptionalChainStateC1Ev() {
  return new QV4::Compiler::Codegen::OptionalChainState();
}

//  reads the data member QQmlJS::AST::Node *
//      QV4::Compiler::Codegen::OptionalChainState::tailNodeOfChain
extern "C" Q_DECL_EXPORT
QQmlJS::AST::Node *ritual_get_3QV48Compiler7Codegen18OptionalChainState15tailNodeOfChain(
    QV4::Compiler::Codegen::OptionalChainState *self) {
  return self->tailNodeOfChain;
}

//  writes the data member QQmlJS::AST::Node *
//      QV4::Compiler::Codegen::OptionalChainState::tailNodeOfChain
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Codegen18OptionalChainState15tailNodeOfChain(
    QV4::Compiler::Codegen::OptionalChainState *self,
    QQmlJS::AST::Node *value) {
  self->tailNodeOfChain = value;
}

//  reads the data member bool
//      QV4::Compiler::Codegen::OptionalChainState::actuallyHasOptionals
extern "C" Q_DECL_EXPORT
bool ritual_get_3QV48Compiler7Codegen18OptionalChainState20actuallyHasOptionals(
    QV4::Compiler::Codegen::OptionalChainState *self) {
  return self->actuallyHasOptionals;
}

//  writes the data member bool
//      QV4::Compiler::Codegen::OptionalChainState::actuallyHasOptionals
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Codegen18OptionalChainState20actuallyHasOptionals(
    QV4::Compiler::Codegen::OptionalChainState *self,
    bool value) {
  self->actuallyHasOptionals = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QV4::Compiler::Codegen::OptionalChainState::~OptionalChainState()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV48Compiler7Codegen18OptionalChainStateD1Ev(
    QV4::Compiler::Codegen::OptionalChainState *self) {
  delete self;
}
