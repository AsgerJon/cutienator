//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/qpa/qwindowsysteminterface.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/qpa/qwindowsysteminterface.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QWindowSystemInterface::AsynchronousDelivery::~AsynchronousDelivery()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QWindowSystemInterface20AsynchronousDeliveryD1Ev(
    QWindowSystemInterface::AsynchronousDelivery *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QWindowSystemInterface::AsynchronousDelivery::AsynchronousDelivery()
extern "C" Q_DECL_EXPORT
QWindowSystemInterface::AsynchronousDelivery *ritual_ZN22QWindowSystemInterface20AsynchronousDeliveryC1Ev() {
  return new QWindowSystemInterface::AsynchronousDelivery();
}

//  QWindowSystemInterface::AsynchronousDelivery::AsynchronousDelivery(const
//      QWindowSystemInterface::AsynchronousDelivery &other)
extern "C" Q_DECL_EXPORT
QWindowSystemInterface::AsynchronousDelivery *ritual_ZN22QWindowSystemInterface20AsynchronousDeliveryC1ERKS0_(
    const QWindowSystemInterface::AsynchronousDelivery *other) {
  return new QWindowSystemInterface::AsynchronousDelivery(*other);
}
