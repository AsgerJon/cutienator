//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4compilercontrolflow_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQml/6.12.0/QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/6.12.0/QtQml/private/qv4compilercontrolflow_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Compiler::ControlFlow::UnwindTarget::~UnwindTarget()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV48Compiler11ControlFlow12UnwindTargetD1Ev(
    QV4::Compiler::ControlFlow::UnwindTarget *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Compiler::ControlFlow::UnwindTarget::UnwindTarget()
extern "C" Q_DECL_EXPORT
QV4::Compiler::ControlFlow::UnwindTarget *ritual_ZN3QV48Compiler11ControlFlow12UnwindTargetC1Ev() {
  return new QV4::Compiler::ControlFlow::UnwindTarget();
}

//  QV4::Compiler::ControlFlow::UnwindTarget::UnwindTarget(const
//      QV4::Compiler::ControlFlow::UnwindTarget &other)
extern "C" Q_DECL_EXPORT
QV4::Compiler::ControlFlow::UnwindTarget *ritual_ZN3QV48Compiler11ControlFlow12UnwindTargetC1ERKS2_(
    const QV4::Compiler::ControlFlow::UnwindTarget *other) {
  return new QV4::Compiler::ControlFlow::UnwindTarget(*other);
}

//  reads the data member int
//      QV4::Compiler::ControlFlow::UnwindTarget::unwindLevel
extern "C" Q_DECL_EXPORT
int ritual_get_3QV48Compiler11ControlFlow12UnwindTarget11unwindLevel(
    QV4::Compiler::ControlFlow::UnwindTarget *self) {
  return self->unwindLevel;
}

//  writes the data member int
//      QV4::Compiler::ControlFlow::UnwindTarget::unwindLevel
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler11ControlFlow12UnwindTarget11unwindLevel(
    QV4::Compiler::ControlFlow::UnwindTarget *self,
    int value) {
  self->unwindLevel = value;
}
