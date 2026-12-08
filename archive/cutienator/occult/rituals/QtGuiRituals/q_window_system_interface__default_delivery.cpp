//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/qpa/qwindowsysteminterface.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpa/qwindowsysteminterface.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QWindowSystemInterface::DefaultDelivery::~DefaultDelivery()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QWindowSystemInterface15DefaultDeliveryD1Ev(
    QWindowSystemInterface::DefaultDelivery *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QWindowSystemInterface::DefaultDelivery::DefaultDelivery()
extern "C" Q_DECL_EXPORT
QWindowSystemInterface::DefaultDelivery *ritual_ZN22QWindowSystemInterface15DefaultDeliveryC1Ev() {
  return new QWindowSystemInterface::DefaultDelivery();
}

//  QWindowSystemInterface::DefaultDelivery::DefaultDelivery(const
//      QWindowSystemInterface::DefaultDelivery &other)
extern "C" Q_DECL_EXPORT
QWindowSystemInterface::DefaultDelivery *ritual_ZN22QWindowSystemInterface15DefaultDeliveryC1ERKS0_(
    const QWindowSystemInterface::DefaultDelivery *other) {
  return new QWindowSystemInterface::DefaultDelivery(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QWindowSystemInterface::DefaultDelivery, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWindowSystemInterface_DefaultDelivery() {
  return new QMetaType(QMetaType::fromType<QWindowSystemInterface::DefaultDelivery>());
}
