//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/qpa/qwindowsysteminterface_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpa/qwindowsysteminterface_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QWindowSystemInterfacePrivate::LeaveEvent::LeaveEvent(QWindow *leave)
extern "C" Q_DECL_EXPORT
QWindowSystemInterfacePrivate::LeaveEvent *ritual_ZN29QWindowSystemInterfacePrivate10LeaveEventC1EP7QWindow(
    QWindow *leave) {
  return new QWindowSystemInterfacePrivate::LeaveEvent(leave);
}

//  QWindowSystemInterfacePrivate::LeaveEvent::~LeaveEvent()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QWindowSystemInterfacePrivate10LeaveEventD1Ev(
    QWindowSystemInterfacePrivate::LeaveEvent *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QWindowSystemInterfacePrivate::LeaveEvent::LeaveEvent(const
//      QWindowSystemInterfacePrivate::LeaveEvent &other)
extern "C" Q_DECL_EXPORT
QWindowSystemInterfacePrivate::LeaveEvent *ritual_ZN29QWindowSystemInterfacePrivate10LeaveEventC1ERKS0_(
    const QWindowSystemInterfacePrivate::LeaveEvent *other) {
  return new QWindowSystemInterfacePrivate::LeaveEvent(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtGui/qwindow.h>

//  reads the data member QPointer<QWindow>
//      QWindowSystemInterfacePrivate::LeaveEvent::leave
extern "C" Q_DECL_EXPORT
QWindow *ritual_get_29QWindowSystemInterfacePrivate10LeaveEvent5leave(
    QWindowSystemInterfacePrivate::LeaveEvent *self) {
  return (self->leave).data();
}

//  writes the data member QPointer<QWindow>
//      QWindowSystemInterfacePrivate::LeaveEvent::leave
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate10LeaveEvent5leave(
    QWindowSystemInterfacePrivate::LeaveEvent *self,
    QWindow *value) {
  self->leave = QPointer<QWindow>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QWindowSystemInterfacePrivate::LeaveEvent, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWindowSystemInterfacePrivate_LeaveEvent() {
  return new QMetaType(QMetaType::fromType<QWindowSystemInterfacePrivate::LeaveEvent>());
}
