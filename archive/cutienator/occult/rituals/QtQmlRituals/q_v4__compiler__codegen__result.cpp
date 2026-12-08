//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4codegen_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4codegen_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  QV4::Compiler::Codegen::Result::Result(const QString &name)
extern "C" Q_DECL_EXPORT
QV4::Compiler::Codegen::Result *ritual_ZN3QV48Compiler7Codegen6ResultC1ERK7QString(
    const QString *name) {
  return new QV4::Compiler::Codegen::Result(*name);
}

//  QV4::Compiler::Codegen::Result::Result(const Reference &lrvalue)
extern "C" Q_DECL_EXPORT
QV4::Compiler::Codegen::Result *ritual_ZN3QV48Compiler7Codegen6ResultC1ERKNS1_9ReferenceE(
    const QV4::Compiler::Codegen::Reference *lrvalue) {
  return new QV4::Compiler::Codegen::Result(*lrvalue);
}

//  QV4::Compiler::Codegen::Result::Result(Format requested)
extern "C" Q_DECL_EXPORT
QV4::Compiler::Codegen::Result *ritual_ZN3QV48Compiler7Codegen6ResultC1ENS1_6FormatE(
    QV4::Compiler::Codegen::Format requested) {
  return new QV4::Compiler::Codegen::Result(requested);
}

//  Format QV4::Compiler::Codegen::Result::format() const
extern "C" Q_DECL_EXPORT
QV4::Compiler::Codegen::Format ritual_ZNK3QV48Compiler7Codegen6Result6formatEv(
    const QV4::Compiler::Codegen::Result *self) {
  return self->format();
}

//  bool QV4::Compiler::Codegen::Result::accept(Format f)
extern "C" Q_DECL_EXPORT
bool ritual_ZN3QV48Compiler7Codegen6Result6acceptENS1_6FormatE(
    QV4::Compiler::Codegen::Result *self,
    QV4::Compiler::Codegen::Format f) {
  return self->accept(f);
}

//  bool QV4::Compiler::Codegen::Result::trueBlockFollowsCondition() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK3QV48Compiler7Codegen6Result25trueBlockFollowsConditionEv(
    const QV4::Compiler::Codegen::Result *self) {
  return self->trueBlockFollowsCondition();
}

//  const Reference &QV4::Compiler::Codegen::Result::result() const
extern "C" Q_DECL_EXPORT
QV4::Compiler::Codegen::Reference *ritual_ZNK3QV48Compiler7Codegen6Result6resultEv(
    const QV4::Compiler::Codegen::Result *self) {
  return new QV4::Compiler::Codegen::Reference(self->result());
}

//  void QV4::Compiler::Codegen::Result::setResult(const Reference &result)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV48Compiler7Codegen6Result9setResultERKNS1_9ReferenceE(
    QV4::Compiler::Codegen::Result *self,
    const QV4::Compiler::Codegen::Reference *result) {
  self->setResult(*result);
}

//  void QV4::Compiler::Codegen::Result::setResult(Reference &&result)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV48Compiler7Codegen6Result9setResultEONS1_9ReferenceE(
    QV4::Compiler::Codegen::Result *self,
    QV4::Compiler::Codegen::Reference *result) {
  self->setResult(std::move(*result));
}

//  void QV4::Compiler::Codegen::Result::clearResultName()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV48Compiler7Codegen6Result15clearResultNameEv(
    QV4::Compiler::Codegen::Result *self) {
  self->clearResultName();
}

//  reads the data member Reference QV4::Compiler::Codegen::Result::_result
extern "C" Q_DECL_EXPORT
QV4::Compiler::Codegen::Reference *ritual_get_3QV48Compiler7Codegen6Result7_result(
    QV4::Compiler::Codegen::Result *self) {
  return &self->_result;
}

//  writes the data member Reference QV4::Compiler::Codegen::Result::_result
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Codegen6Result7_result(
    QV4::Compiler::Codegen::Result *self,
    const QV4::Compiler::Codegen::Reference *value) {
  self->_result = *value;
}

//  reads the data member Format QV4::Compiler::Codegen::Result::_format
extern "C" Q_DECL_EXPORT
QV4::Compiler::Codegen::Format ritual_get_3QV48Compiler7Codegen6Result7_format(
    QV4::Compiler::Codegen::Result *self) {
  return self->_format;
}

//  writes the data member Format QV4::Compiler::Codegen::Result::_format
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Codegen6Result7_format(
    QV4::Compiler::Codegen::Result *self,
    QV4::Compiler::Codegen::Format value) {
  self->_format = value;
}

//  reads the data member Format QV4::Compiler::Codegen::Result::_requested
extern "C" Q_DECL_EXPORT
QV4::Compiler::Codegen::Format ritual_get_3QV48Compiler7Codegen6Result10_requested(
    QV4::Compiler::Codegen::Result *self) {
  return self->_requested;
}

//  writes the data member Format QV4::Compiler::Codegen::Result::_requested
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Codegen6Result10_requested(
    QV4::Compiler::Codegen::Result *self,
    QV4::Compiler::Codegen::Format value) {
  self->_requested = value;
}

//  reads the data member bool
//      QV4::Compiler::Codegen::Result::_trueBlockFollowsCondition
extern "C" Q_DECL_EXPORT
bool ritual_get_3QV48Compiler7Codegen6Result26_trueBlockFollowsCondition(
    QV4::Compiler::Codegen::Result *self) {
  return self->_trueBlockFollowsCondition;
}

//  writes the data member bool
//      QV4::Compiler::Codegen::Result::_trueBlockFollowsCondition
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Codegen6Result26_trueBlockFollowsCondition(
    QV4::Compiler::Codegen::Result *self,
    bool value) {
  self->_trueBlockFollowsCondition = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QV4::Compiler::Codegen::Result::~Result()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV48Compiler7Codegen6ResultD1Ev(
    QV4::Compiler::Codegen::Result *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::Compiler::Codegen::Result, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_Compiler_Codegen_Result() {
  return new QMetaType(QMetaType::fromType<QV4::Compiler::Codegen::Result>());
}
