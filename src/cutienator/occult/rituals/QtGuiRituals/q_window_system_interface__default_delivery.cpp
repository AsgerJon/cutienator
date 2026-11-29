//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/qpa/qwindowsysteminterface.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/qpa/qwindowsysteminterface.h>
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
