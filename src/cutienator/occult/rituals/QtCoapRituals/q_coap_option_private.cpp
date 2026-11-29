//  Written by dev_tooling.RitualGenerator from the records of
//  QtCoap/6.12.0/QtCoap/private/qcoapoption_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtCoap/QtCoap>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCoap/6.12.0/QtCoap/private/qcoapoption_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QCoapOptionPrivate::QCoapOptionPrivate()
extern "C" Q_DECL_EXPORT
QCoapOptionPrivate *ritual_ZN18QCoapOptionPrivateC1Ev() {
  return new QCoapOptionPrivate();
}

//  QCoapOptionPrivate::~QCoapOptionPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QCoapOptionPrivateD1Ev(QCoapOptionPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>

//  QCoapOptionPrivate::QCoapOptionPrivate(const QCoapOptionPrivate &other)
extern "C" Q_DECL_EXPORT
QCoapOptionPrivate *ritual_ZN18QCoapOptionPrivateC1ERKS_(
    const QCoapOptionPrivate *other) {
  return new QCoapOptionPrivate(*other);
}

//  reads the data member QCoapOption::OptionName QCoapOptionPrivate::name
extern "C" Q_DECL_EXPORT
QCoapOption::OptionName ritual_get_18QCoapOptionPrivate4name(
    QCoapOptionPrivate *self) {
  return self->name;
}

//  writes the data member QCoapOption::OptionName QCoapOptionPrivate::name
extern "C" Q_DECL_EXPORT
void ritual_set_18QCoapOptionPrivate4name(
    QCoapOptionPrivate *self,
    QCoapOption::OptionName value) {
  self->name = value;
}

//  reads the data member QByteArray QCoapOptionPrivate::value
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_18QCoapOptionPrivate5value(QCoapOptionPrivate *self) {
  return &self->value;
}

//  writes the data member QByteArray QCoapOptionPrivate::value
extern "C" Q_DECL_EXPORT
void ritual_set_18QCoapOptionPrivate5value(
    QCoapOptionPrivate *self,
    const QByteArray *value) {
  self->value = *value;
}
