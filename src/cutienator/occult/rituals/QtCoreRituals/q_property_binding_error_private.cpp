//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qproperty_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qproperty_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QPropertyBindingErrorPrivate::~QPropertyBindingErrorPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QPropertyBindingErrorPrivateD1Ev(
    QPropertyBindingErrorPrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>

//  QPropertyBindingErrorPrivate::QPropertyBindingErrorPrivate()
extern "C" Q_DECL_EXPORT
QPropertyBindingErrorPrivate *ritual_ZN28QPropertyBindingErrorPrivateC1Ev() {
  return new QPropertyBindingErrorPrivate();
}

//  QPropertyBindingErrorPrivate::QPropertyBindingErrorPrivate(const
//      QPropertyBindingErrorPrivate &other)
extern "C" Q_DECL_EXPORT
QPropertyBindingErrorPrivate *ritual_ZN28QPropertyBindingErrorPrivateC1ERKS_(
    const QPropertyBindingErrorPrivate *other) {
  return new QPropertyBindingErrorPrivate(*other);
}

//  reads the data member QPropertyBindingError::Type
//      QPropertyBindingErrorPrivate::type
extern "C" Q_DECL_EXPORT
QPropertyBindingError::Type ritual_get_28QPropertyBindingErrorPrivate4type(
    QPropertyBindingErrorPrivate *self) {
  return self->type;
}

//  writes the data member QPropertyBindingError::Type
//      QPropertyBindingErrorPrivate::type
extern "C" Q_DECL_EXPORT
void ritual_set_28QPropertyBindingErrorPrivate4type(
    QPropertyBindingErrorPrivate *self,
    QPropertyBindingError::Type value) {
  self->type = value;
}

//  reads the data member QString QPropertyBindingErrorPrivate::description
extern "C" Q_DECL_EXPORT
QString *ritual_get_28QPropertyBindingErrorPrivate11description(
    QPropertyBindingErrorPrivate *self) {
  return new QString(self->description);
}

//  writes the data member QString QPropertyBindingErrorPrivate::description
extern "C" Q_DECL_EXPORT
void ritual_set_28QPropertyBindingErrorPrivate11description(
    QPropertyBindingErrorPrivate *self,
    const QString *value) {
  self->description = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPropertyBindingErrorPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPropertyBindingErrorPrivate() {
  return new QMetaType(QMetaType::fromType<QPropertyBindingErrorPrivate>());
}
