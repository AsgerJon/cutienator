//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4value_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4value_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QV4::OptionalReturnedValue::OptionalReturnedValue()
extern "C" Q_DECL_EXPORT
QV4::OptionalReturnedValue *ritual_ZN3QV421OptionalReturnedValueC1Ev() {
  return new QV4::OptionalReturnedValue();
}

//  QV4::OptionalReturnedValue::OptionalReturnedValue(ReturnedValue v)
extern "C" Q_DECL_EXPORT
QV4::OptionalReturnedValue *ritual_ZN3QV421OptionalReturnedValueC1Ey(
    QV4::ReturnedValue v) {
  return new QV4::OptionalReturnedValue(v);
}

//  ReturnedValue QV4::OptionalReturnedValue::operator->() const
extern "C" Q_DECL_EXPORT
QV4::ReturnedValue ritual_ZNK3QV421OptionalReturnedValueptEv(
    const QV4::OptionalReturnedValue *self) {
  return self->operator->();
}

//  ReturnedValue QV4::OptionalReturnedValue::operator*() const
extern "C" Q_DECL_EXPORT
QV4::ReturnedValue ritual_ZNK3QV421OptionalReturnedValuedeEv(
    const QV4::OptionalReturnedValue *self) {
  return self->operator*();
}

//  bool QV4::OptionalReturnedValue::operator bool() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK3QV421OptionalReturnedValuecvbEv(
    const QV4::OptionalReturnedValue *self) {
  return self->operator bool();
}

//  QV4::OptionalReturnedValue::~OptionalReturnedValue()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV421OptionalReturnedValueD1Ev(
    QV4::OptionalReturnedValue *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QV4::OptionalReturnedValue::OptionalReturnedValue(const
//      QV4::OptionalReturnedValue &other)
extern "C" Q_DECL_EXPORT
QV4::OptionalReturnedValue *ritual_ZN3QV421OptionalReturnedValueC1ERKS0_(
    const QV4::OptionalReturnedValue *other) {
  return new QV4::OptionalReturnedValue(*other);
}

//  reads the data member ReturnedValue QV4::OptionalReturnedValue::value
extern "C" Q_DECL_EXPORT
QV4::ReturnedValue ritual_get_3QV421OptionalReturnedValue5value(
    QV4::OptionalReturnedValue *self) {
  return self->value;
}

//  writes the data member ReturnedValue QV4::OptionalReturnedValue::value
extern "C" Q_DECL_EXPORT
void ritual_set_3QV421OptionalReturnedValue5value(
    QV4::OptionalReturnedValue *self,
    QV4::ReturnedValue value) {
  self->value = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::OptionalReturnedValue, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_OptionalReturnedValue() {
  return new QMetaType(QMetaType::fromType<QV4::OptionalReturnedValue>());
}
