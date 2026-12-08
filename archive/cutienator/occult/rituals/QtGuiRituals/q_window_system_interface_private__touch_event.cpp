//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/qpa/qwindowsysteminterface_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpa/qwindowsysteminterface_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qeventpoint.h>
#include <QtCore/qlist.h>

//  QWindowSystemInterfacePrivate::TouchEvent::TouchEvent(QWindow *w, ulong
//      time, QEvent::Type t, const QPointingDevice *device, const
//      QList<QEventPoint> &p, Qt::KeyboardModifiers mods)
extern "C" Q_DECL_EXPORT
QWindowSystemInterfacePrivate::TouchEvent *ritual_ZN29QWindowSystemInterfacePrivate10TouchEventC1EP7QWindowmN6QEvent4TypeEPK15QPointingDeviceRK5QListI11QEventPointE6QFlagsIN2Qt16KeyboardModifierEE(
    QWindow *w,
    ulong time,
    QEvent::Type t,
    const QPointingDevice *device,
    const QList<QEventPoint> *p,
    int mods) {
  return new QWindowSystemInterfacePrivate::TouchEvent(
      w,
      time,
      t,
      device,
      *p,
      QFlags<Qt::KeyboardModifier>::fromInt(mods));
}

//  QWindowSystemInterfacePrivate::TouchEvent::~TouchEvent()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QWindowSystemInterfacePrivate10TouchEventD1Ev(
    QWindowSystemInterfacePrivate::TouchEvent *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QWindowSystemInterfacePrivate::TouchEvent::TouchEvent(const
//      QWindowSystemInterfacePrivate::TouchEvent &other)
extern "C" Q_DECL_EXPORT
QWindowSystemInterfacePrivate::TouchEvent *ritual_ZN29QWindowSystemInterfacePrivate10TouchEventC1ERKS0_(
    const QWindowSystemInterfacePrivate::TouchEvent *other) {
  return new QWindowSystemInterfacePrivate::TouchEvent(*other);
}

//  reads the data member QList<QEventPoint>
//      QWindowSystemInterfacePrivate::TouchEvent::points
extern "C" Q_DECL_EXPORT
QList<QEventPoint> *ritual_get_29QWindowSystemInterfacePrivate10TouchEvent6points(
    QWindowSystemInterfacePrivate::TouchEvent *self) {
  return &self->points;
}

//  writes the data member QList<QEventPoint>
//      QWindowSystemInterfacePrivate::TouchEvent::points
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate10TouchEvent6points(
    QWindowSystemInterfacePrivate::TouchEvent *self,
    const QList<QEventPoint> *value) {
  self->points = *value;
}

//  reads the data member QEvent::Type
//      QWindowSystemInterfacePrivate::TouchEvent::touchType
extern "C" Q_DECL_EXPORT
QEvent::Type ritual_get_29QWindowSystemInterfacePrivate10TouchEvent9touchType(
    QWindowSystemInterfacePrivate::TouchEvent *self) {
  return self->touchType;
}

//  writes the data member QEvent::Type
//      QWindowSystemInterfacePrivate::TouchEvent::touchType
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate10TouchEvent9touchType(
    QWindowSystemInterfacePrivate::TouchEvent *self,
    QEvent::Type value) {
  self->touchType = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QWindowSystemInterfacePrivate::TouchEvent, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWindowSystemInterfacePrivate_TouchEvent() {
  return new QMetaType(QMetaType::fromType<QWindowSystemInterfacePrivate::TouchEvent>());
}
