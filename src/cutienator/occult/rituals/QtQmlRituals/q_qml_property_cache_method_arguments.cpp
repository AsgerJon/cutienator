//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmlpropertycachemethodarguments_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmlpropertycachemethodarguments_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQmlPropertyCacheMethodArguments::~QQmlPropertyCacheMethodArguments()
extern "C" Q_DECL_EXPORT
void ritual_ZN32QQmlPropertyCacheMethodArgumentsD1Ev(
    QQmlPropertyCacheMethodArguments *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlPropertyCacheMethodArguments::QQmlPropertyCacheMethodArguments()
extern "C" Q_DECL_EXPORT
QQmlPropertyCacheMethodArguments *ritual_ZN32QQmlPropertyCacheMethodArgumentsC1Ev() {
  return new QQmlPropertyCacheMethodArguments();
}

//  QQmlPropertyCacheMethodArguments::QQmlPropertyCacheMethodArguments(const
//      QQmlPropertyCacheMethodArguments &other)
extern "C" Q_DECL_EXPORT
QQmlPropertyCacheMethodArguments *ritual_ZN32QQmlPropertyCacheMethodArgumentsC1ERKS_(
    const QQmlPropertyCacheMethodArguments *other) {
  return new QQmlPropertyCacheMethodArguments(*other);
}

//  reads the data member QQmlPropertyCacheMethodArguments *
//      QQmlPropertyCacheMethodArguments::next
extern "C" Q_DECL_EXPORT
QQmlPropertyCacheMethodArguments *ritual_get_32QQmlPropertyCacheMethodArguments4next(
    QQmlPropertyCacheMethodArguments *self) {
  return self->next;
}

//  writes the data member QQmlPropertyCacheMethodArguments *
//      QQmlPropertyCacheMethodArguments::next
extern "C" Q_DECL_EXPORT
void ritual_set_32QQmlPropertyCacheMethodArguments4next(
    QQmlPropertyCacheMethodArguments *self,
    QQmlPropertyCacheMethodArguments *value) {
  self->next = value;
}

//  reads the data member QList<QByteArray> *
//      QQmlPropertyCacheMethodArguments::names
extern "C" Q_DECL_EXPORT
QList<QByteArray> *ritual_get_32QQmlPropertyCacheMethodArguments5names(
    QQmlPropertyCacheMethodArguments *self) {
  return self->names;
}

//  writes the data member QList<QByteArray> *
//      QQmlPropertyCacheMethodArguments::names
extern "C" Q_DECL_EXPORT
void ritual_set_32QQmlPropertyCacheMethodArguments5names(
    QQmlPropertyCacheMethodArguments *self,
    QList<QByteArray> *value) {
  self->names = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlPropertyCacheMethodArguments, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlPropertyCacheMethodArguments() {
  return new QMetaType(QMetaType::fromType<QQmlPropertyCacheMethodArguments>());
}
