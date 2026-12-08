//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4codegen_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4codegen_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::Compiler::Codegen::ObjectPropertyValue::ObjectPropertyValue()
extern "C" Q_DECL_EXPORT
QV4::Compiler::Codegen::ObjectPropertyValue *ritual_ZN3QV48Compiler7Codegen19ObjectPropertyValueC1Ev() {
  return new QV4::Compiler::Codegen::ObjectPropertyValue();
}

//  bool QV4::Compiler::Codegen::ObjectPropertyValue::hasGetter() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK3QV48Compiler7Codegen19ObjectPropertyValue9hasGetterEv(
    const QV4::Compiler::Codegen::ObjectPropertyValue *self) {
  return self->hasGetter();
}

//  bool QV4::Compiler::Codegen::ObjectPropertyValue::hasSetter() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK3QV48Compiler7Codegen19ObjectPropertyValue9hasSetterEv(
    const QV4::Compiler::Codegen::ObjectPropertyValue *self) {
  return self->hasSetter();
}

//  QV4::Compiler::Codegen::ObjectPropertyValue::~ObjectPropertyValue()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV48Compiler7Codegen19ObjectPropertyValueD1Ev(
    QV4::Compiler::Codegen::ObjectPropertyValue *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::Compiler::Codegen::ObjectPropertyValue::ObjectPropertyValue(const
//      QV4::Compiler::Codegen::ObjectPropertyValue &other)
extern "C" Q_DECL_EXPORT
QV4::Compiler::Codegen::ObjectPropertyValue *ritual_ZN3QV48Compiler7Codegen19ObjectPropertyValueC1ERKS2_(
    const QV4::Compiler::Codegen::ObjectPropertyValue *other) {
  return new QV4::Compiler::Codegen::ObjectPropertyValue(*other);
}

//  reads the data member Reference
//      QV4::Compiler::Codegen::ObjectPropertyValue::rvalue
extern "C" Q_DECL_EXPORT
QV4::Compiler::Codegen::Reference *ritual_get_3QV48Compiler7Codegen19ObjectPropertyValue6rvalue(
    QV4::Compiler::Codegen::ObjectPropertyValue *self) {
  return &self->rvalue;
}

//  writes the data member Reference
//      QV4::Compiler::Codegen::ObjectPropertyValue::rvalue
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Codegen19ObjectPropertyValue6rvalue(
    QV4::Compiler::Codegen::ObjectPropertyValue *self,
    const QV4::Compiler::Codegen::Reference *value) {
  self->rvalue = *value;
}

//  reads the data member int
//      QV4::Compiler::Codegen::ObjectPropertyValue::getter
extern "C" Q_DECL_EXPORT
int ritual_get_3QV48Compiler7Codegen19ObjectPropertyValue6getter(
    QV4::Compiler::Codegen::ObjectPropertyValue *self) {
  return self->getter;
}

//  writes the data member int
//      QV4::Compiler::Codegen::ObjectPropertyValue::getter
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Codegen19ObjectPropertyValue6getter(
    QV4::Compiler::Codegen::ObjectPropertyValue *self,
    int value) {
  self->getter = value;
}

//  reads the data member int
//      QV4::Compiler::Codegen::ObjectPropertyValue::setter
extern "C" Q_DECL_EXPORT
int ritual_get_3QV48Compiler7Codegen19ObjectPropertyValue6setter(
    QV4::Compiler::Codegen::ObjectPropertyValue *self) {
  return self->setter;
}

//  writes the data member int
//      QV4::Compiler::Codegen::ObjectPropertyValue::setter
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Codegen19ObjectPropertyValue6setter(
    QV4::Compiler::Codegen::ObjectPropertyValue *self,
    int value) {
  self->setter = value;
}

//  reads the data member uint
//      QV4::Compiler::Codegen::ObjectPropertyValue::keyAsIndex
extern "C" Q_DECL_EXPORT
uint ritual_get_3QV48Compiler7Codegen19ObjectPropertyValue10keyAsIndex(
    QV4::Compiler::Codegen::ObjectPropertyValue *self) {
  return self->keyAsIndex;
}

//  writes the data member uint
//      QV4::Compiler::Codegen::ObjectPropertyValue::keyAsIndex
extern "C" Q_DECL_EXPORT
void ritual_set_3QV48Compiler7Codegen19ObjectPropertyValue10keyAsIndex(
    QV4::Compiler::Codegen::ObjectPropertyValue *self,
    uint value) {
  self->keyAsIndex = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::Compiler::Codegen::ObjectPropertyValue, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_Compiler_Codegen_ObjectPropertyValue() {
  return new QMetaType(QMetaType::fromType<QV4::Compiler::Codegen::ObjectPropertyValue>());
}
