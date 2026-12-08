//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qstyleoption.h, Qt 6.12.0. Changes made here are lost.
#include <QtWidgets/qstyleoption.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetatype.h>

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

//  the QMetaType of QStyleHintReturnVariant, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QStyleHintReturnVariant() {
  return new QMetaType(QMetaType::fromType<QStyleHintReturnVariant>());
}
