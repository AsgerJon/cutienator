//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qlocale_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qlocale_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qvariant.h>
#include <QtCore/qstring.h>

//  QSystemLocale::CurrencyToStringArgument::CurrencyToStringArgument()
extern "C" Q_DECL_EXPORT
QSystemLocale::CurrencyToStringArgument *ritual_ZN13QSystemLocale24CurrencyToStringArgumentC1Ev() {
  return new QSystemLocale::CurrencyToStringArgument();
}

//  QSystemLocale::CurrencyToStringArgument::CurrencyToStringArgument(const
//      QVariant &v, const QString &s)
extern "C" Q_DECL_EXPORT
QSystemLocale::CurrencyToStringArgument *ritual_ZN13QSystemLocale24CurrencyToStringArgumentC1ERK8QVariantRK7QString(
    const QVariant *v,
    const QString *s) {
  return new QSystemLocale::CurrencyToStringArgument(*v, *s);
}

//  QSystemLocale::CurrencyToStringArgument::~CurrencyToStringArgument()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSystemLocale24CurrencyToStringArgumentD1Ev(
    QSystemLocale::CurrencyToStringArgument *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSystemLocale::CurrencyToStringArgument::CurrencyToStringArgument(const
//      QSystemLocale::CurrencyToStringArgument &other)
extern "C" Q_DECL_EXPORT
QSystemLocale::CurrencyToStringArgument *ritual_ZN13QSystemLocale24CurrencyToStringArgumentC1ERKS0_(
    const QSystemLocale::CurrencyToStringArgument *other) {
  return new QSystemLocale::CurrencyToStringArgument(*other);
}

//  reads the data member QVariant
//      QSystemLocale::CurrencyToStringArgument::value
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_13QSystemLocale24CurrencyToStringArgument5value(
    QSystemLocale::CurrencyToStringArgument *self) {
  return &self->value;
}

//  writes the data member QVariant
//      QSystemLocale::CurrencyToStringArgument::value
extern "C" Q_DECL_EXPORT
void ritual_set_13QSystemLocale24CurrencyToStringArgument5value(
    QSystemLocale::CurrencyToStringArgument *self,
    const QVariant *value) {
  self->value = *value;
}

//  reads the data member QString
//      QSystemLocale::CurrencyToStringArgument::symbol
extern "C" Q_DECL_EXPORT
QString *ritual_get_13QSystemLocale24CurrencyToStringArgument6symbol(
    QSystemLocale::CurrencyToStringArgument *self) {
  return new QString(self->symbol);
}

//  writes the data member QString
//      QSystemLocale::CurrencyToStringArgument::symbol
extern "C" Q_DECL_EXPORT
void ritual_set_13QSystemLocale24CurrencyToStringArgument6symbol(
    QSystemLocale::CurrencyToStringArgument *self,
    const QString *value) {
  self->symbol = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSystemLocale::CurrencyToStringArgument, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSystemLocale_CurrencyToStringArgument() {
  return new QMetaType(QMetaType::fromType<QSystemLocale::CurrencyToStringArgument>());
}
