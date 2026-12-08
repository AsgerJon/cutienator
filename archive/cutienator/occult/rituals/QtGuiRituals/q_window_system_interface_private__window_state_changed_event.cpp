//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/qpa/qwindowsysteminterface_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpa/qwindowsysteminterface_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QWindowSystemInterfacePrivate::WindowStateChangedEvent::WindowStateChange
//      dEvent(QWindow *_window, Qt::WindowStates _newState, Qt::WindowStates
//      _oldState)
extern "C" Q_DECL_EXPORT
QWindowSystemInterfacePrivate::WindowStateChangedEvent *ritual_ZN29QWindowSystemInterfacePrivate23WindowStateChangedEventC1EP7QWindow6QFlagsIN2Qt11WindowStateEES6_(
    QWindow *_window,
    int _newState,
    int _oldState) {
  return new QWindowSystemInterfacePrivate::WindowStateChangedEvent(
      _window,
      QFlags<Qt::WindowState>::fromInt(_newState),
      QFlags<Qt::WindowState>::fromInt(_oldState));
}

//  QWindowSystemInterfacePrivate::WindowStateChangedEvent::~WindowStateChang
//      edEvent()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QWindowSystemInterfacePrivate23WindowStateChangedEventD1Ev(
    QWindowSystemInterfacePrivate::WindowStateChangedEvent *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QWindowSystemInterfacePrivate::WindowStateChangedEvent::WindowStateChange
//      dEvent(const QWindowSystemInterfacePrivate::WindowStateChangedEvent
//      &other)
extern "C" Q_DECL_EXPORT
QWindowSystemInterfacePrivate::WindowStateChangedEvent *ritual_ZN29QWindowSystemInterfacePrivate23WindowStateChangedEventC1ERKS0_(
    const QWindowSystemInterfacePrivate::WindowStateChangedEvent *other) {
  return new QWindowSystemInterfacePrivate::WindowStateChangedEvent(*other);
}

//  reads the data member Qt::WindowStates
//      QWindowSystemInterfacePrivate::WindowStateChangedEvent::newState
extern "C" Q_DECL_EXPORT
int ritual_get_29QWindowSystemInterfacePrivate23WindowStateChangedEvent8newState(
    QWindowSystemInterfacePrivate::WindowStateChangedEvent *self) {
  return static_cast<int>(self->newState.toInt());
}

//  writes the data member Qt::WindowStates
//      QWindowSystemInterfacePrivate::WindowStateChangedEvent::newState
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate23WindowStateChangedEvent8newState(
    QWindowSystemInterfacePrivate::WindowStateChangedEvent *self,
    int value) {
  self->newState = QFlags<Qt::WindowState>::fromInt(value);
}

//  reads the data member Qt::WindowStates
//      QWindowSystemInterfacePrivate::WindowStateChangedEvent::oldState
extern "C" Q_DECL_EXPORT
int ritual_get_29QWindowSystemInterfacePrivate23WindowStateChangedEvent8oldState(
    QWindowSystemInterfacePrivate::WindowStateChangedEvent *self) {
  return static_cast<int>(self->oldState.toInt());
}

//  writes the data member Qt::WindowStates
//      QWindowSystemInterfacePrivate::WindowStateChangedEvent::oldState
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate23WindowStateChangedEvent8oldState(
    QWindowSystemInterfacePrivate::WindowStateChangedEvent *self,
    int value) {
  self->oldState = QFlags<Qt::WindowState>::fromInt(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtGui/qwindow.h>

//  reads the data member QPointer<QWindow>
//      QWindowSystemInterfacePrivate::WindowStateChangedEvent::window
extern "C" Q_DECL_EXPORT
QWindow *ritual_get_29QWindowSystemInterfacePrivate23WindowStateChangedEvent6window(
    QWindowSystemInterfacePrivate::WindowStateChangedEvent *self) {
  return (self->window).data();
}

//  writes the data member QPointer<QWindow>
//      QWindowSystemInterfacePrivate::WindowStateChangedEvent::window
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate23WindowStateChangedEvent6window(
    QWindowSystemInterfacePrivate::WindowStateChangedEvent *self,
    QWindow *value) {
  self->window = QPointer<QWindow>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QWindowSystemInterfacePrivate::WindowStateChangedEvent,
//      as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWindowSystemInterfacePrivate_WindowStateChangedEvent() {
  return new QMetaType(QMetaType::fromType<QWindowSystemInterfacePrivate::WindowStateChangedEvent>());
}
