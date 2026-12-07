//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qprocess_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(processenvironment)
#if QT_CONFIG(processenvironment)
#if !(defined(Q_OS_WIN))
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qprocess_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>

//  QProcEnvValue::QProcEnvValue()
extern "C" Q_DECL_EXPORT
QProcEnvValue *ritual_ZN13QProcEnvValueC1Ev() {
  return new QProcEnvValue();
}

//  QProcEnvValue::QProcEnvValue(const QString &value)
extern "C" Q_DECL_EXPORT
QProcEnvValue *ritual_ZN13QProcEnvValueC1ERK7QString(const QString *value) {
  return new QProcEnvValue(*value);
}

//  QProcEnvValue::QProcEnvValue(const QByteArray &value)
extern "C" Q_DECL_EXPORT
QProcEnvValue *ritual_ZN13QProcEnvValueC1ERK10QByteArray(
    const QByteArray *value) {
  return new QProcEnvValue(*value);
}

//  bool QProcEnvValue::operator==(const QProcEnvValue &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QProcEnvValueeqERKS_(
    const QProcEnvValue *self,
    const QProcEnvValue *other) {
  return self->operator==(*other);
}

//  QByteArray QProcEnvValue::bytes() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK13QProcEnvValue5bytesEv(const QProcEnvValue *self) {
  return new QByteArray(self->bytes());
}

//  QString QProcEnvValue::string() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK13QProcEnvValue6stringEv(const QProcEnvValue *self) {
  return new QString(self->string());
}

//  QProcEnvValue::~QProcEnvValue()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QProcEnvValueD1Ev(QProcEnvValue *self) {
  delete self;
}

#endif  // !(defined(Q_OS_WIN))
#endif  // QT_CONFIG(processenvironment)
#endif  // QT_CONFIG(processenvironment)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(processenvironment)
#if QT_CONFIG(processenvironment)
#if !(defined(Q_OS_WIN))

//  QProcEnvValue::QProcEnvValue(const QProcEnvValue &other)
extern "C" Q_DECL_EXPORT
QProcEnvValue *ritual_ZN13QProcEnvValueC1ERKS_(const QProcEnvValue *other) {
  return new QProcEnvValue(*other);
}

//  reads the data member QByteArray QProcEnvValue::byteValue
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_13QProcEnvValue9byteValue(QProcEnvValue *self) {
  return &self->byteValue;
}

//  writes the data member QByteArray QProcEnvValue::byteValue
extern "C" Q_DECL_EXPORT
void ritual_set_13QProcEnvValue9byteValue(
    QProcEnvValue *self,
    const QByteArray *value) {
  self->byteValue = *value;
}

//  reads the data member QString QProcEnvValue::stringValue
extern "C" Q_DECL_EXPORT
QString *ritual_get_13QProcEnvValue11stringValue(QProcEnvValue *self) {
  return new QString(self->stringValue);
}

//  writes the data member QString QProcEnvValue::stringValue
extern "C" Q_DECL_EXPORT
void ritual_set_13QProcEnvValue11stringValue(
    QProcEnvValue *self,
    const QString *value) {
  self->stringValue = *value;
}

#endif  // !(defined(Q_OS_WIN))
#endif  // QT_CONFIG(processenvironment)
#endif  // QT_CONFIG(processenvironment)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(processenvironment)
#if QT_CONFIG(processenvironment)
#if !(defined(Q_OS_WIN))

//  the QMetaType of QProcEnvValue, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QProcEnvValue() {
  return new QMetaType(QMetaType::fromType<QProcEnvValue>());
}

#endif  // !(defined(Q_OS_WIN))
#endif  // QT_CONFIG(processenvironment)
#endif  // QT_CONFIG(processenvironment)
