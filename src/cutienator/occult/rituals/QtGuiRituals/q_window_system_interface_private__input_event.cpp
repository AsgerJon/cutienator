//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/qpa/qwindowsysteminterface_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpa/qwindowsysteminterface_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QWindowSystemInterfacePrivate::InputEvent::InputEvent(QWindow *w, ulong
//      time, EventType t, Qt::KeyboardModifiers mods, const QInputDevice
//      *dev)
extern "C" Q_DECL_EXPORT
QWindowSystemInterfacePrivate::InputEvent *ritual_ZN29QWindowSystemInterfacePrivate10InputEventC1EP7QWindowmNS_9EventTypeE6QFlagsIN2Qt16KeyboardModifierEEPK12QInputDevice(
    QWindow *w,
    ulong time,
    QWindowSystemInterfacePrivate::EventType t,
    int mods,
    const QInputDevice *dev) {
  return new QWindowSystemInterfacePrivate::InputEvent(
      w,
      time,
      t,
      QFlags<Qt::KeyboardModifier>::fromInt(mods),
      dev);
}

//  QWindowSystemInterfacePrivate::InputEvent::~InputEvent()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QWindowSystemInterfacePrivate10InputEventD1Ev(
    QWindowSystemInterfacePrivate::InputEvent *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QWindowSystemInterfacePrivate::InputEvent::InputEvent(const
//      QWindowSystemInterfacePrivate::InputEvent &other)
extern "C" Q_DECL_EXPORT
QWindowSystemInterfacePrivate::InputEvent *ritual_ZN29QWindowSystemInterfacePrivate10InputEventC1ERKS0_(
    const QWindowSystemInterfacePrivate::InputEvent *other) {
  return new QWindowSystemInterfacePrivate::InputEvent(*other);
}

//  reads the data member Qt::KeyboardModifiers
//      QWindowSystemInterfacePrivate::InputEvent::modifiers
extern "C" Q_DECL_EXPORT
int ritual_get_29QWindowSystemInterfacePrivate10InputEvent9modifiers(
    QWindowSystemInterfacePrivate::InputEvent *self) {
  return static_cast<int>(self->modifiers.toInt());
}

//  writes the data member Qt::KeyboardModifiers
//      QWindowSystemInterfacePrivate::InputEvent::modifiers
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate10InputEvent9modifiers(
    QWindowSystemInterfacePrivate::InputEvent *self,
    int value) {
  self->modifiers = QFlags<Qt::KeyboardModifier>::fromInt(value);
}

//  reads the data member const QInputDevice *
//      QWindowSystemInterfacePrivate::InputEvent::device
extern "C" Q_DECL_EXPORT
const QInputDevice *ritual_get_29QWindowSystemInterfacePrivate10InputEvent6device(
    QWindowSystemInterfacePrivate::InputEvent *self) {
  return self->device;
}

//  writes the data member const QInputDevice *
//      QWindowSystemInterfacePrivate::InputEvent::device
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate10InputEvent6device(
    QWindowSystemInterfacePrivate::InputEvent *self,
    const QInputDevice *value) {
  self->device = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QWindowSystemInterfacePrivate::InputEvent, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWindowSystemInterfacePrivate_InputEvent() {
  return new QMetaType(QMetaType::fromType<QWindowSystemInterfacePrivate::InputEvent>());
}
