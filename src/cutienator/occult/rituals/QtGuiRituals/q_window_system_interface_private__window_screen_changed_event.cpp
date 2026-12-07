//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/qpa/qwindowsysteminterface_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpa/qwindowsysteminterface_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QWindowSystemInterfacePrivate::WindowScreenChangedEvent::WindowScreenChan
//      gedEvent(QWindow *w, QScreen *s)
extern "C" Q_DECL_EXPORT
QWindowSystemInterfacePrivate::WindowScreenChangedEvent *ritual_ZN29QWindowSystemInterfacePrivate24WindowScreenChangedEventC1EP7QWindowP7QScreen(
    QWindow *w,
    QScreen *s) {
  return new QWindowSystemInterfacePrivate::WindowScreenChangedEvent(w, s);
}

//  QWindowSystemInterfacePrivate::WindowScreenChangedEvent::~WindowScreenCha
//      ngedEvent()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QWindowSystemInterfacePrivate24WindowScreenChangedEventD1Ev(
    QWindowSystemInterfacePrivate::WindowScreenChangedEvent *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QWindowSystemInterfacePrivate::WindowScreenChangedEvent::WindowScreenChan
//      gedEvent(const
//      QWindowSystemInterfacePrivate::WindowScreenChangedEvent &other)
extern "C" Q_DECL_EXPORT
QWindowSystemInterfacePrivate::WindowScreenChangedEvent *ritual_ZN29QWindowSystemInterfacePrivate24WindowScreenChangedEventC1ERKS0_(
    const QWindowSystemInterfacePrivate::WindowScreenChangedEvent *other) {
  return new QWindowSystemInterfacePrivate::WindowScreenChangedEvent(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtGui/qwindow.h>
#include <QtGui/qscreen.h>

//  reads the data member QPointer<QWindow>
//      QWindowSystemInterfacePrivate::WindowScreenChangedEvent::window
extern "C" Q_DECL_EXPORT
QWindow *ritual_get_29QWindowSystemInterfacePrivate24WindowScreenChangedEvent6window(
    QWindowSystemInterfacePrivate::WindowScreenChangedEvent *self) {
  return (self->window).data();
}

//  writes the data member QPointer<QWindow>
//      QWindowSystemInterfacePrivate::WindowScreenChangedEvent::window
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate24WindowScreenChangedEvent6window(
    QWindowSystemInterfacePrivate::WindowScreenChangedEvent *self,
    QWindow *value) {
  self->window = QPointer<QWindow>(value);
}

//  reads the data member QPointer<QScreen>
//      QWindowSystemInterfacePrivate::WindowScreenChangedEvent::screen
extern "C" Q_DECL_EXPORT
QScreen *ritual_get_29QWindowSystemInterfacePrivate24WindowScreenChangedEvent6screen(
    QWindowSystemInterfacePrivate::WindowScreenChangedEvent *self) {
  return (self->screen).data();
}

//  writes the data member QPointer<QScreen>
//      QWindowSystemInterfacePrivate::WindowScreenChangedEvent::screen
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate24WindowScreenChangedEvent6screen(
    QWindowSystemInterfacePrivate::WindowScreenChangedEvent *self,
    QScreen *value) {
  self->screen = QPointer<QScreen>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QWindowSystemInterfacePrivate::WindowScreenChangedEvent,
//      as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWindowSystemInterfacePrivate_WindowScreenChangedEvent() {
  return new QMetaType(QMetaType::fromType<QWindowSystemInterfacePrivate::WindowScreenChangedEvent>());
}
