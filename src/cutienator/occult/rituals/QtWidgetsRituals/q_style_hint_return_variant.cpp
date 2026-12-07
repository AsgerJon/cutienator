//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qstyleoption.h, Qt 6.12.0. Changes made here are lost.
#include <QtWidgets/qstyleoption.h>

//  QStyleHintReturnVariant::QStyleHintReturnVariant()
extern "C" Q_DECL_EXPORT
QStyleHintReturnVariant *ritual_ZN23QStyleHintReturnVariantC1Ev() {
  return new QStyleHintReturnVariant();
}

//  QStyleHintReturnVariant::~QStyleHintReturnVariant()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QStyleHintReturnVariantD1Ev(QStyleHintReturnVariant *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qvariant.h>

//  QStyleHintReturnVariant::QStyleHintReturnVariant(const
//      QStyleHintReturnVariant &other)
extern "C" Q_DECL_EXPORT
QStyleHintReturnVariant *ritual_ZN23QStyleHintReturnVariantC1ERKS_(
    const QStyleHintReturnVariant *other) {
  return new QStyleHintReturnVariant(*other);
}

//  reads the data member QVariant QStyleHintReturnVariant::variant
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_23QStyleHintReturnVariant7variant(
    QStyleHintReturnVariant *self) {
  return &self->variant;
}

//  writes the data member QVariant QStyleHintReturnVariant::variant
extern "C" Q_DECL_EXPORT
void ritual_set_23QStyleHintReturnVariant7variant(
    QStyleHintReturnVariant *self,
    const QVariant *value) {
  self->variant = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QStyleHintReturnVariant, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QStyleHintReturnVariant() {
  return new QMetaType(QMetaType::fromType<QStyleHintReturnVariant>());
}
