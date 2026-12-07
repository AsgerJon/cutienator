//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4codegen_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4codegen_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Compiler::Codegen::TailCallBlocker::TailCallBlocker(Codegen *cg,
//      bool onoff)
extern "C" Q_DECL_EXPORT
QV4::Compiler::Codegen::TailCallBlocker *ritual_ZN3QV48Compiler7Codegen15TailCallBlockerC1EPS1_b(
    QV4::Compiler::Codegen *cg,
    bool onoff) {
  return new QV4::Compiler::Codegen::TailCallBlocker(cg, onoff);
}

//  QV4::Compiler::Codegen::TailCallBlocker::~TailCallBlocker()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV48Compiler7Codegen15TailCallBlockerD1Ev(
    QV4::Compiler::Codegen::TailCallBlocker *self) {
  delete self;
}

//  void QV4::Compiler::Codegen::TailCallBlocker::unblock() const
extern "C" Q_DECL_EXPORT
void ritual_ZNK3QV48Compiler7Codegen15TailCallBlocker7unblockEv(
    const QV4::Compiler::Codegen::TailCallBlocker *self) {
  self->unblock();
}

//  void QV4::Compiler::Codegen::TailCallBlocker::reblock() const
extern "C" Q_DECL_EXPORT
void ritual_ZNK3QV48Compiler7Codegen15TailCallBlocker7reblockEv(
    const QV4::Compiler::Codegen::TailCallBlocker *self) {
  self->reblock();
}

//  reads the data member Codegen *
//      QV4::Compiler::Codegen::TailCallBlocker::_cg
extern "C" Q_DECL_EXPORT
QV4::Compiler::Codegen *ritual_get_3QV48Compiler7Codegen15TailCallBlocker3_cg(
    QV4::Compiler::Codegen::TailCallBlocker *self) {
  return self->_cg;
}

//  writes the data member Codegen *
//      QV4::Compiler::Codegen::TailCallBlocker::_cg
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Codegen15TailCallBlocker3_cg(
    QV4::Compiler::Codegen::TailCallBlocker *self,
    QV4::Compiler::Codegen *value) {
  self->_cg = value;
}

//  reads the data member bool
//      QV4::Compiler::Codegen::TailCallBlocker::_saved
extern "C" Q_DECL_EXPORT
bool ritual_get_3QV48Compiler7Codegen15TailCallBlocker6_saved(
    QV4::Compiler::Codegen::TailCallBlocker *self) {
  return self->_saved;
}

//  writes the data member bool
//      QV4::Compiler::Codegen::TailCallBlocker::_saved
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Codegen15TailCallBlocker6_saved(
    QV4::Compiler::Codegen::TailCallBlocker *self,
    bool value) {
  self->_saved = value;
}

//  reads the data member bool
//      QV4::Compiler::Codegen::TailCallBlocker::_onoff
extern "C" Q_DECL_EXPORT
bool ritual_get_3QV48Compiler7Codegen15TailCallBlocker6_onoff(
    QV4::Compiler::Codegen::TailCallBlocker *self) {
  return self->_onoff;
}

//  writes the data member bool
//      QV4::Compiler::Codegen::TailCallBlocker::_onoff
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Codegen15TailCallBlocker6_onoff(
    QV4::Compiler::Codegen::TailCallBlocker *self,
    bool value) {
  self->_onoff = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::Compiler::Codegen::TailCallBlocker, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_Compiler_Codegen_TailCallBlocker() {
  return new QMetaType(QMetaType::fromType<QV4::Compiler::Codegen::TailCallBlocker>());
}
