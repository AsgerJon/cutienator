//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/qpa/qwindowsysteminterface_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpa/qwindowsysteminterface_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QWindowSystemInterfacePrivate::UserEvent::UserEvent(QWindow *w, ulong
//      time, EventType t)
extern "C" Q_DECL_EXPORT
QWindowSystemInterfacePrivate::UserEvent *ritual_ZN29QWindowSystemInterfacePrivate9UserEventC1EP7QWindowmNS_9EventTypeE(
    QWindow *w,
    ulong time,
    QWindowSystemInterfacePrivate::EventType t) {
  return new QWindowSystemInterfacePrivate::UserEvent(w, time, t);
}

//  QWindowSystemInterfacePrivate::UserEvent::~UserEvent()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QWindowSystemInterfacePrivate9UserEventD1Ev(
    QWindowSystemInterfacePrivate::UserEvent *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QWindowSystemInterfacePrivate::UserEvent::UserEvent(const
//      QWindowSystemInterfacePrivate::UserEvent &other)
extern "C" Q_DECL_EXPORT
QWindowSystemInterfacePrivate::UserEvent *ritual_ZN29QWindowSystemInterfacePrivate9UserEventC1ERKS0_(
    const QWindowSystemInterfacePrivate::UserEvent *other) {
  return new QWindowSystemInterfacePrivate::UserEvent(*other);
}

//  reads the data member unsigned long
//      QWindowSystemInterfacePrivate::UserEvent::timestamp
extern "C" Q_DECL_EXPORT
unsigned long ritual_get_29QWindowSystemInterfacePrivate9UserEvent9timestamp(
    QWindowSystemInterfacePrivate::UserEvent *self) {
  return self->timestamp;
}

//  writes the data member unsigned long
//      QWindowSystemInterfacePrivate::UserEvent::timestamp
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate9UserEvent9timestamp(
    QWindowSystemInterfacePrivate::UserEvent *self,
    unsigned long value) {
  self->timestamp = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtGui/qwindow.h>

//  reads the data member QPointer<QWindow>
//      QWindowSystemInterfacePrivate::UserEvent::window
extern "C" Q_DECL_EXPORT
QWindow *ritual_get_29QWindowSystemInterfacePrivate9UserEvent6window(
    QWindowSystemInterfacePrivate::UserEvent *self) {
  return (self->window).data();
}

//  writes the data member QPointer<QWindow>
//      QWindowSystemInterfacePrivate::UserEvent::window
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate9UserEvent6window(
    QWindowSystemInterfacePrivate::UserEvent *self,
    QWindow *value) {
  self->window = QPointer<QWindow>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QWindowSystemInterfacePrivate::UserEvent, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWindowSystemInterfacePrivate_UserEvent() {
  return new QMetaType(QMetaType::fromType<QWindowSystemInterfacePrivate::UserEvent>());
}
