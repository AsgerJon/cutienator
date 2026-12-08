//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4codegen_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4codegen_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Compiler::Codegen::RegisterScope::RegisterScope(Codegen *cg)
extern "C" Q_DECL_EXPORT
QV4::Compiler::Codegen::RegisterScope *ritual_ZN3QV48Compiler7Codegen13RegisterScopeC1EPS1_(
    QV4::Compiler::Codegen *cg) {
  return new QV4::Compiler::Codegen::RegisterScope(cg);
}

//  QV4::Compiler::Codegen::RegisterScope::~RegisterScope()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV48Compiler7Codegen13RegisterScopeD1Ev(
    QV4::Compiler::Codegen::RegisterScope *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Compiler::Codegen::RegisterScope::RegisterScope(const
//      QV4::Compiler::Codegen::RegisterScope &other)
extern "C" Q_DECL_EXPORT
QV4::Compiler::Codegen::RegisterScope *ritual_ZN3QV48Compiler7Codegen13RegisterScopeC1ERKS2_(
    const QV4::Compiler::Codegen::RegisterScope *other) {
  return new QV4::Compiler::Codegen::RegisterScope(*other);
}

//  reads the data member BytecodeGenerator *
//      QV4::Compiler::Codegen::RegisterScope::generator
extern "C" Q_DECL_EXPORT
QV4::Compiler::Codegen::BytecodeGenerator *ritual_get_3QV48Compiler7Codegen13RegisterScope9generator(
    QV4::Compiler::Codegen::RegisterScope *self) {
  return self->generator;
}

//  writes the data member BytecodeGenerator *
//      QV4::Compiler::Codegen::RegisterScope::generator
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Codegen13RegisterScope9generator(
    QV4::Compiler::Codegen::RegisterScope *self,
    QV4::Compiler::Codegen::BytecodeGenerator *value) {
  self->generator = value;
}

//  reads the data member int
//      QV4::Compiler::Codegen::RegisterScope::regCountForScope
extern "C" Q_DECL_EXPORT
int ritual_get_3QV48Compiler7Codegen13RegisterScope16regCountForScope(
    QV4::Compiler::Codegen::RegisterScope *self) {
  return self->regCountForScope;
}

//  writes the data member int
//      QV4::Compiler::Codegen::RegisterScope::regCountForScope
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Codegen13RegisterScope16regCountForScope(
    QV4::Compiler::Codegen::RegisterScope *self,
    int value) {
  self->regCountForScope = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::Compiler::Codegen::RegisterScope, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_Compiler_Codegen_RegisterScope() {
  return new QMetaType(QMetaType::fromType<QV4::Compiler::Codegen::RegisterScope>());
}
