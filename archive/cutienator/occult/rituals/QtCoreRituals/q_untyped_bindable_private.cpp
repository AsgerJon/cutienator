//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qproperty_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qproperty_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qproperty.h>

//  const QtPrivate::QBindableInterface
//      *QUntypedBindablePrivate::getInterface(const QUntypedBindable
//      &bindable)
extern "C" Q_DECL_EXPORT
const QtPrivate::QBindableInterface *ritual_ZN23QUntypedBindablePrivate12getInterfaceERK16QUntypedBindable(
    const QUntypedBindable *bindable) {
  return QUntypedBindablePrivate::getInterface(*bindable);
}

//  QUntypedPropertyData *QUntypedBindablePrivate::getPropertyData(const
//      QUntypedBindable &bindable)
extern "C" Q_DECL_EXPORT
QUntypedPropertyData *ritual_ZN23QUntypedBindablePrivate15getPropertyDataERK16QUntypedBindable(
    const QUntypedBindable *bindable) {
  return QUntypedBindablePrivate::getPropertyData(*bindable);
}

//  QUntypedBindablePrivate::~QUntypedBindablePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QUntypedBindablePrivateD1Ev(QUntypedBindablePrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QUntypedBindablePrivate::QUntypedBindablePrivate()
extern "C" Q_DECL_EXPORT
QUntypedBindablePrivate *ritual_ZN23QUntypedBindablePrivateC1Ev() {
  return new QUntypedBindablePrivate();
}

//  QUntypedBindablePrivate::QUntypedBindablePrivate(const
//      QUntypedBindablePrivate &other)
extern "C" Q_DECL_EXPORT
QUntypedBindablePrivate *ritual_ZN23QUntypedBindablePrivateC1ERKS_(
    const QUntypedBindablePrivate *other) {
  return new QUntypedBindablePrivate(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QUntypedBindablePrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QUntypedBindablePrivate() {
  return new QMetaType(QMetaType::fromType<QUntypedBindablePrivate>());
}
