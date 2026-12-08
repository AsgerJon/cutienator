//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/qpa/qwindowsysteminterface_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpa/qwindowsysteminterface_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QWindowSystemInterfacePrivate::PointerEvent::PointerEvent(QWindow *w,
//      ulong time, EventType t, Qt::KeyboardModifiers mods, const
//      QPointingDevice *device)
extern "C" Q_DECL_EXPORT
QWindowSystemInterfacePrivate::PointerEvent *ritual_ZN29QWindowSystemInterfacePrivate12PointerEventC1EP7QWindowmNS_9EventTypeE6QFlagsIN2Qt16KeyboardModifierEEPK15QPointingDevice(
    QWindow *w,
    ulong time,
    QWindowSystemInterfacePrivate::EventType t,
    int mods,
    const QPointingDevice *device) {
  return new QWindowSystemInterfacePrivate::PointerEvent(
      w,
      time,
      t,
      QFlags<Qt::KeyboardModifier>::fromInt(mods),
      device);
}

//  QWindowSystemInterfacePrivate::PointerEvent::~PointerEvent()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QWindowSystemInterfacePrivate12PointerEventD1Ev(
    QWindowSystemInterfacePrivate::PointerEvent *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QWindowSystemInterfacePrivate::PointerEvent::PointerEvent(const
//      QWindowSystemInterfacePrivate::PointerEvent &other)
extern "C" Q_DECL_EXPORT
QWindowSystemInterfacePrivate::PointerEvent *ritual_ZN29QWindowSystemInterfacePrivate12PointerEventC1ERKS0_(
    const QWindowSystemInterfacePrivate::PointerEvent *other) {
  return new QWindowSystemInterfacePrivate::PointerEvent(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QWindowSystemInterfacePrivate::PointerEvent, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWindowSystemInterfacePrivate_PointerEvent() {
  return new QMetaType(QMetaType::fromType<QWindowSystemInterfacePrivate::PointerEvent>());
}
