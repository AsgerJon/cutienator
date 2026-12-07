//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/qpa/qwindowsysteminterface_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpa/qwindowsysteminterface_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QWindowSystemInterfacePrivate::ScreenOrientationEvent::ScreenOrientationE
//      vent(QScreen *s, Qt::ScreenOrientation o)
extern "C" Q_DECL_EXPORT
QWindowSystemInterfacePrivate::ScreenOrientationEvent *ritual_ZN29QWindowSystemInterfacePrivate22ScreenOrientationEventC1EP7QScreenN2Qt17ScreenOrientationE(
    QScreen *s,
    Qt::ScreenOrientation o) {
  return new QWindowSystemInterfacePrivate::ScreenOrientationEvent(s, o);
}

//  QWindowSystemInterfacePrivate::ScreenOrientationEvent::~ScreenOrientation
//      Event()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QWindowSystemInterfacePrivate22ScreenOrientationEventD1Ev(
    QWindowSystemInterfacePrivate::ScreenOrientationEvent *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QWindowSystemInterfacePrivate::ScreenOrientationEvent::ScreenOrientationE
//      vent(const QWindowSystemInterfacePrivate::ScreenOrientationEvent
//      &other)
extern "C" Q_DECL_EXPORT
QWindowSystemInterfacePrivate::ScreenOrientationEvent *ritual_ZN29QWindowSystemInterfacePrivate22ScreenOrientationEventC1ERKS0_(
    const QWindowSystemInterfacePrivate::ScreenOrientationEvent *other) {
  return new QWindowSystemInterfacePrivate::ScreenOrientationEvent(*other);
}

//  reads the data member Qt::ScreenOrientation
//      QWindowSystemInterfacePrivate::ScreenOrientationEvent::orientation
extern "C" Q_DECL_EXPORT
Qt::ScreenOrientation ritual_get_29QWindowSystemInterfacePrivate22ScreenOrientationEvent11orientation(
    QWindowSystemInterfacePrivate::ScreenOrientationEvent *self) {
  return self->orientation;
}

//  writes the data member Qt::ScreenOrientation
//      QWindowSystemInterfacePrivate::ScreenOrientationEvent::orientation
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate22ScreenOrientationEvent11orientation(
    QWindowSystemInterfacePrivate::ScreenOrientationEvent *self,
    Qt::ScreenOrientation value) {
  self->orientation = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtGui/qscreen.h>

//  reads the data member QPointer<QScreen>
//      QWindowSystemInterfacePrivate::ScreenOrientationEvent::screen
extern "C" Q_DECL_EXPORT
QScreen *ritual_get_29QWindowSystemInterfacePrivate22ScreenOrientationEvent6screen(
    QWindowSystemInterfacePrivate::ScreenOrientationEvent *self) {
  return (self->screen).data();
}

//  writes the data member QPointer<QScreen>
//      QWindowSystemInterfacePrivate::ScreenOrientationEvent::screen
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate22ScreenOrientationEvent6screen(
    QWindowSystemInterfacePrivate::ScreenOrientationEvent *self,
    QScreen *value) {
  self->screen = QPointer<QScreen>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QWindowSystemInterfacePrivate::ScreenOrientationEvent,
//      as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWindowSystemInterfacePrivate_ScreenOrientationEvent() {
  return new QMetaType(QMetaType::fromType<QWindowSystemInterfacePrivate::ScreenOrientationEvent>());
}
