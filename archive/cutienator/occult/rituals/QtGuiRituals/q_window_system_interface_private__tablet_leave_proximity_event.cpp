//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/qpa/qwindowsysteminterface_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpa/qwindowsysteminterface_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qpoint.h>

//  QWindowSystemInterfacePrivate::TabletLeaveProximityEvent::TabletLeaveProx
//      imityEvent(QWindow *w, ulong time, const QPointF &local, const
//      QPointF &global, const QPointingDevice *device, Qt::MouseButtons b,
//      qreal xTilt, qreal yTilt, qreal tpressure, qreal rotation, qreal z,
//      Qt::KeyboardModifiers mods)
extern "C" Q_DECL_EXPORT
QWindowSystemInterfacePrivate::TabletLeaveProximityEvent *ritual_ZN29QWindowSystemInterfacePrivate25TabletLeaveProximityEventC1EP7QWindowmRK7QPointFS5_PK15QPointingDevice6QFlagsIN2Qt11MouseButtonEEdddddS9_INSA_16KeyboardModifierEE(
    QWindow *w,
    ulong time,
    const QPointF *local,
    const QPointF *global,
    const QPointingDevice *device,
    int b,
    qreal xTilt,
    qreal yTilt,
    qreal tpressure,
    qreal rotation,
    qreal z,
    int mods) {
  return new QWindowSystemInterfacePrivate::TabletLeaveProximityEvent(
      w,
      time,
      *local,
      *global,
      device,
      QFlags<Qt::MouseButton>::fromInt(b),
      xTilt,
      yTilt,
      tpressure,
      rotation,
      z,
      QFlags<Qt::KeyboardModifier>::fromInt(mods));
}

//  QWindowSystemInterfacePrivate::TabletLeaveProximityEvent::~TabletLeavePro
//      ximityEvent()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QWindowSystemInterfacePrivate25TabletLeaveProximityEventD1Ev(
    QWindowSystemInterfacePrivate::TabletLeaveProximityEvent *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QWindowSystemInterfacePrivate::TabletLeaveProximityEvent::TabletLeaveProx
//      imityEvent(const
//      QWindowSystemInterfacePrivate::TabletLeaveProximityEvent &other)
extern "C" Q_DECL_EXPORT
QWindowSystemInterfacePrivate::TabletLeaveProximityEvent *ritual_ZN29QWindowSystemInterfacePrivate25TabletLeaveProximityEventC1ERKS0_(
    const QWindowSystemInterfacePrivate::TabletLeaveProximityEvent *other) {
  return new QWindowSystemInterfacePrivate::TabletLeaveProximityEvent(
      *other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of
//      QWindowSystemInterfacePrivate::TabletLeaveProximityEvent, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWindowSystemInterfacePrivate_TabletLeaveProximityEvent() {
  return new QMetaType(QMetaType::fromType<QWindowSystemInterfacePrivate::TabletLeaveProximityEvent>());
}
