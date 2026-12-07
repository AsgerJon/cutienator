//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlenumvalue_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlenumvalue_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  QQmlEnumValue::QQmlEnumValue()
extern "C" Q_DECL_EXPORT
QQmlEnumValue *ritual_ZN13QQmlEnumValueC1Ev() {
  return new QQmlEnumValue();
}

//  QQmlEnumValue::QQmlEnumValue(const QString &n, int v)
extern "C" Q_DECL_EXPORT
QQmlEnumValue *ritual_ZN13QQmlEnumValueC1ERK7QStringi(
    const QString *n,
    int v) {
  return new QQmlEnumValue(*n, v);
}

//  QQmlEnumValue::~QQmlEnumValue()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QQmlEnumValueD1Ev(QQmlEnumValue *self) {
  delete self;
}

//  QList<QQmlEnumValue>::QList()
extern "C" Q_DECL_EXPORT
QList<QQmlEnumValue> *ritual_list_make_QQmlEnumValue() {
  return new QList<QQmlEnumValue>();
}

//  void QList<QQmlEnumValue>::append(const QQmlEnumValue &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQmlEnumValue(
    QList<QQmlEnumValue> *self,
    const QQmlEnumValue *element) {
  self->append(*element);
}

//  qsizetype QList<QQmlEnumValue>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQmlEnumValue(const QList<QQmlEnumValue> *self) {
  return self->size();
}

//  const QQmlEnumValue &QList<QQmlEnumValue>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QQmlEnumValue *ritual_list_at_QQmlEnumValue(
    const QList<QQmlEnumValue> *self,
    long long index) {
  return new QQmlEnumValue(self->at(index));
}

//  QList<QQmlEnumValue>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQmlEnumValue(QList<QQmlEnumValue> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlEnumValue::QQmlEnumValue(const QQmlEnumValue &other)
extern "C" Q_DECL_EXPORT
QQmlEnumValue *ritual_ZN13QQmlEnumValueC1ERKS_(const QQmlEnumValue *other) {
  return new QQmlEnumValue(*other);
}

//  reads the data member QString QQmlEnumValue::namedValue
extern "C" Q_DECL_EXPORT
QString *ritual_get_13QQmlEnumValue10namedValue(QQmlEnumValue *self) {
  return new QString(self->namedValue);
}

//  writes the data member QString QQmlEnumValue::namedValue
extern "C" Q_DECL_EXPORT
void ritual_set_13QQmlEnumValue10namedValue(
    QQmlEnumValue *self,
    const QString *value) {
  self->namedValue = *value;
}

//  reads the data member int QQmlEnumValue::value
extern "C" Q_DECL_EXPORT
int ritual_get_13QQmlEnumValue5value(QQmlEnumValue *self) {
  return self->value;
}

//  writes the data member int QQmlEnumValue::value
extern "C" Q_DECL_EXPORT
void ritual_set_13QQmlEnumValue5value(QQmlEnumValue *self, int value) {
  self->value = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlEnumValue, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlEnumValue() {
  return new QMetaType(QMetaType::fromType<QQmlEnumValue>());
}

//  the QMetaType of QList<QQmlEnumValue>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQmlEnumValue() {
  return new QMetaType(QMetaType::fromType<QList<QQmlEnumValue>>());
}

//  the QMetaSequence of QList<QQmlEnumValue>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQmlEnumValue() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQmlEnumValue>>());
}
