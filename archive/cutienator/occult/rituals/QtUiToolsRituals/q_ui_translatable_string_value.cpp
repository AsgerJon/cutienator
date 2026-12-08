//  Written by dev_tooling.RitualGenerator from the records of
//  QtUiTools/6.12.0/QtUiTools/private/quiloader_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtUiTools/QtUiTools>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtUiTools/private/quiloader_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <QtCore/qstring.h>

//  QByteArray QUiTranslatableStringValue::value() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK26QUiTranslatableStringValue5valueEv(
    const QUiTranslatableStringValue *self) {
  return new QByteArray(self->value());
}

//  void QUiTranslatableStringValue::setValue(const QByteArray &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QUiTranslatableStringValue8setValueERK10QByteArray(
    QUiTranslatableStringValue *self,
    const QByteArray *value) {
  self->setValue(*value);
}

//  QByteArray QUiTranslatableStringValue::qualifier() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK26QUiTranslatableStringValue9qualifierEv(
    const QUiTranslatableStringValue *self) {
  return new QByteArray(self->qualifier());
}

//  void QUiTranslatableStringValue::setQualifier(const QByteArray
//      &qualifier)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QUiTranslatableStringValue12setQualifierERK10QByteArray(
    QUiTranslatableStringValue *self,
    const QByteArray *qualifier) {
  self->setQualifier(*qualifier);
}

//  QString QUiTranslatableStringValue::translate(const QByteArray
//      &className, bool idBased) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK26QUiTranslatableStringValue9translateERK10QByteArrayb(
    const QUiTranslatableStringValue *self,
    const QByteArray *className,
    bool idBased) {
  return new QString(self->translate(*className, idBased));
}

//  QUiTranslatableStringValue::~QUiTranslatableStringValue()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QUiTranslatableStringValueD1Ev(
    QUiTranslatableStringValue *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QUiTranslatableStringValue::QUiTranslatableStringValue()
extern "C" Q_DECL_EXPORT
QUiTranslatableStringValue *ritual_ZN26QUiTranslatableStringValueC1Ev() {
  return new QUiTranslatableStringValue();
}

//  QUiTranslatableStringValue::QUiTranslatableStringValue(const
//      QUiTranslatableStringValue &other)
extern "C" Q_DECL_EXPORT
QUiTranslatableStringValue *ritual_ZN26QUiTranslatableStringValueC1ERKS_(
    const QUiTranslatableStringValue *other) {
  return new QUiTranslatableStringValue(*other);
}

//  reads the data member QByteArray QUiTranslatableStringValue::m_value
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_26QUiTranslatableStringValue7m_value(
    QUiTranslatableStringValue *self) {
  return &self->m_value;
}

//  writes the data member QByteArray QUiTranslatableStringValue::m_value
extern "C" Q_DECL_EXPORT
void ritual_set_26QUiTranslatableStringValue7m_value(
    QUiTranslatableStringValue *self,
    const QByteArray *value) {
  self->m_value = *value;
}

//  reads the data member QByteArray QUiTranslatableStringValue::m_qualifier
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_26QUiTranslatableStringValue11m_qualifier(
    QUiTranslatableStringValue *self) {
  return &self->m_qualifier;
}

//  writes the data member QByteArray QUiTranslatableStringValue::m_qualifier
extern "C" Q_DECL_EXPORT
void ritual_set_26QUiTranslatableStringValue11m_qualifier(
    QUiTranslatableStringValue *self,
    const QByteArray *value) {
  self->m_qualifier = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QUiTranslatableStringValue, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QUiTranslatableStringValue() {
  return new QMetaType(QMetaType::fromType<QUiTranslatableStringValue>());
}
