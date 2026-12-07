//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/qpa/qwindowsysteminterface.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpa/qwindowsysteminterface.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QWindowSystemInterface::SynchronousDelivery::~SynchronousDelivery()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QWindowSystemInterface19SynchronousDeliveryD1Ev(
    QWindowSystemInterface::SynchronousDelivery *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QWindowSystemInterface::SynchronousDelivery::SynchronousDelivery()
extern "C" Q_DECL_EXPORT
QWindowSystemInterface::SynchronousDelivery *ritual_ZN22QWindowSystemInterface19SynchronousDeliveryC1Ev() {
  return new QWindowSystemInterface::SynchronousDelivery();
}

//  QWindowSystemInterface::SynchronousDelivery::SynchronousDelivery(const
//      QWindowSystemInterface::SynchronousDelivery &other)
extern "C" Q_DECL_EXPORT
QWindowSystemInterface::SynchronousDelivery *ritual_ZN22QWindowSystemInterface19SynchronousDeliveryC1ERKS0_(
    const QWindowSystemInterface::SynchronousDelivery *other) {
  return new QWindowSystemInterface::SynchronousDelivery(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QWindowSystemInterface::SynchronousDelivery, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWindowSystemInterface_SynchronousDelivery() {
  return new QMetaType(QMetaType::fromType<QWindowSystemInterface::SynchronousDelivery>());
}
