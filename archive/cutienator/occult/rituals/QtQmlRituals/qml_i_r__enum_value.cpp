//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlirbuilder_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlirbuilder_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QmlIR::EnumValue::~EnumValue()
extern "C" Q_DECL_EXPORT
void ritual_ZN5QmlIR9EnumValueD1Ev(QmlIR::EnumValue *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QmlIR::EnumValue::EnumValue()
extern "C" Q_DECL_EXPORT
QmlIR::EnumValue *ritual_ZN5QmlIR9EnumValueC1Ev() {
  return new QmlIR::EnumValue();
}

//  QmlIR::EnumValue::EnumValue(const QmlIR::EnumValue &other)
extern "C" Q_DECL_EXPORT
QmlIR::EnumValue *ritual_ZN5QmlIR9EnumValueC1ERKS0_(
    const QmlIR::EnumValue *other) {
  return new QmlIR::EnumValue(*other);
}

//  reads the data member EnumValue * QmlIR::EnumValue::next
extern "C" Q_DECL_EXPORT
QmlIR::EnumValue *ritual_get_5QmlIR9EnumValue4next(QmlIR::EnumValue *self) {
  return self->next;
}

//  writes the data member EnumValue * QmlIR::EnumValue::next
extern "C" Q_DECL_EXPORT
void ritual_set_5QmlIR9EnumValue4next(
    QmlIR::EnumValue *self,
    QmlIR::EnumValue *value) {
  self->next = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QmlIR::EnumValue, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QmlIR_EnumValue() {
  return new QMetaType(QMetaType::fromType<QmlIR::EnumValue>());
}
