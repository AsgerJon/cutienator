//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/qpa/qwindowsysteminterface_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpa/qwindowsysteminterface_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QWindowSystemInterfacePrivate::ApplicationStateChangedEvent::ApplicationS
//      tateChangedEvent(Qt::ApplicationState newState, bool forcePropagate)
extern "C" Q_DECL_EXPORT
QWindowSystemInterfacePrivate::ApplicationStateChangedEvent *ritual_ZN29QWindowSystemInterfacePrivate28ApplicationStateChangedEventC1EN2Qt16ApplicationStateEb(
    Qt::ApplicationState newState,
    bool forcePropagate) {
  return new QWindowSystemInterfacePrivate::ApplicationStateChangedEvent(
      newState,
      forcePropagate);
}

//  QWindowSystemInterfacePrivate::ApplicationStateChangedEvent::~Application
//      StateChangedEvent()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QWindowSystemInterfacePrivate28ApplicationStateChangedEventD1Ev(
    QWindowSystemInterfacePrivate::ApplicationStateChangedEvent *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QWindowSystemInterfacePrivate::ApplicationStateChangedEvent::ApplicationS
//      tateChangedEvent(const
//      QWindowSystemInterfacePrivate::ApplicationStateChangedEvent &other)
extern "C" Q_DECL_EXPORT
QWindowSystemInterfacePrivate::ApplicationStateChangedEvent *ritual_ZN29QWindowSystemInterfacePrivate28ApplicationStateChangedEventC1ERKS0_(
    const QWindowSystemInterfacePrivate::ApplicationStateChangedEvent *other) {
  return new QWindowSystemInterfacePrivate::ApplicationStateChangedEvent(
      *other);
}

//  reads the data member Qt::ApplicationState
//      QWindowSystemInterfacePrivate::ApplicationStateChangedEvent::newState
extern "C" Q_DECL_EXPORT
Qt::ApplicationState ritual_get_29QWindowSystemInterfacePrivate28ApplicationStateChangedEvent8newState(
    QWindowSystemInterfacePrivate::ApplicationStateChangedEvent *self) {
  return self->newState;
}

//  writes the data member Qt::ApplicationState
//      QWindowSystemInterfacePrivate::ApplicationStateChangedEvent::newState
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate28ApplicationStateChangedEvent8newState(
    QWindowSystemInterfacePrivate::ApplicationStateChangedEvent *self,
    Qt::ApplicationState value) {
  self->newState = value;
}

//  reads the data member bool QWindowSystemInterfacePrivate::ApplicationStat
//      eChangedEvent::forcePropagate
extern "C" Q_DECL_EXPORT
bool ritual_get_29QWindowSystemInterfacePrivate28ApplicationStateChangedEvent14forcePropagate(
    QWindowSystemInterfacePrivate::ApplicationStateChangedEvent *self) {
  return self->forcePropagate;
}

//  writes the data member bool QWindowSystemInterfacePrivate::ApplicationSta
//      teChangedEvent::forcePropagate
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate28ApplicationStateChangedEvent14forcePropagate(
    QWindowSystemInterfacePrivate::ApplicationStateChangedEvent *self,
    bool value) {
  self->forcePropagate = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of
//      QWindowSystemInterfacePrivate::ApplicationStateChangedEvent, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWindowSystemInterfacePrivate_ApplicationStateChangedEvent() {
  return new QMetaType(QMetaType::fromType<QWindowSystemInterfacePrivate::ApplicationStateChangedEvent>());
}
