//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/qdesigner_utils_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/qdesigner_utils_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  qdesigner_internal::PropertySheetStringValue::PropertySheetStringValue(co
//      nst QString &value, bool translatable, const QString &disambiguation,
//      const QString &comment)
extern "C" Q_DECL_EXPORT
qdesigner_internal::PropertySheetStringValue *ritual_ZN18qdesigner_internal24PropertySheetStringValueC1ERK7QStringbS3_S3_(
    const QString *value,
    bool translatable,
    const QString *disambiguation,
    const QString *comment) {
  return new qdesigner_internal::PropertySheetStringValue(
      *value,
      translatable,
      *disambiguation,
      *comment);
}

//  QString qdesigner_internal::PropertySheetStringValue::value() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK18qdesigner_internal24PropertySheetStringValue5valueEv(
    const qdesigner_internal::PropertySheetStringValue *self) {
  return new QString(self->value());
}

//  void qdesigner_internal::PropertySheetStringValue::setValue(const QString
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal24PropertySheetStringValue8setValueERK7QString(
    qdesigner_internal::PropertySheetStringValue *self,
    const QString *value) {
  self->setValue(*value);
}

//  bool operator==(const PropertySheetStringValue &lhs, const
//      PropertySheetStringValue &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18qdesigner_internaleqERKNS_24PropertySheetStringValueES2_(
    const qdesigner_internal::PropertySheetStringValue *lhs,
    const qdesigner_internal::PropertySheetStringValue *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const PropertySheetStringValue &lhs, const
//      PropertySheetStringValue &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18qdesigner_internalneERKNS_24PropertySheetStringValueES2_(
    const qdesigner_internal::PropertySheetStringValue *lhs,
    const qdesigner_internal::PropertySheetStringValue *rhs) {
  return operator!=(*lhs, *rhs);
}

//  qdesigner_internal::PropertySheetStringValue::~PropertySheetStringValue()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal24PropertySheetStringValueD1Ev(
    qdesigner_internal::PropertySheetStringValue *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  qdesigner_internal::PropertySheetStringValue::PropertySheetStringValue(co
//      nst qdesigner_internal::PropertySheetStringValue &other)
extern "C" Q_DECL_EXPORT
qdesigner_internal::PropertySheetStringValue *ritual_ZN18qdesigner_internal24PropertySheetStringValueC1ERKS0_(
    const qdesigner_internal::PropertySheetStringValue *other) {
  return new qdesigner_internal::PropertySheetStringValue(*other);
}

//  reads the data member QString
//      qdesigner_internal::PropertySheetStringValue::m_value
extern "C" Q_DECL_EXPORT
QString *ritual_get_18qdesigner_internal24PropertySheetStringValue7m_value(
    qdesigner_internal::PropertySheetStringValue *self) {
  return new QString(self->m_value);
}

//  writes the data member QString
//      qdesigner_internal::PropertySheetStringValue::m_value
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal24PropertySheetStringValue7m_value(
    qdesigner_internal::PropertySheetStringValue *self,
    const QString *value) {
  self->m_value = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of qdesigner_internal::PropertySheetStringValue, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_qdesigner_internal_PropertySheetStringValue() {
  return new QMetaType(QMetaType::fromType<qdesigner_internal::PropertySheetStringValue>());
}
