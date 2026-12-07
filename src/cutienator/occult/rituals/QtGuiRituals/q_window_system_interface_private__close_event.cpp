//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/qpa/qwindowsysteminterface_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpa/qwindowsysteminterface_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QWindowSystemInterfacePrivate::CloseEvent::CloseEvent(QWindow *w)
extern "C" Q_DECL_EXPORT
QWindowSystemInterfacePrivate::CloseEvent *ritual_ZN29QWindowSystemInterfacePrivate10CloseEventC1EP7QWindow(
    QWindow *w) {
  return new QWindowSystemInterfacePrivate::CloseEvent(w);
}

//  QWindowSystemInterfacePrivate::CloseEvent::~CloseEvent()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QWindowSystemInterfacePrivate10CloseEventD1Ev(
    QWindowSystemInterfacePrivate::CloseEvent *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QWindowSystemInterfacePrivate::CloseEvent::CloseEvent(const
//      QWindowSystemInterfacePrivate::CloseEvent &other)
extern "C" Q_DECL_EXPORT
QWindowSystemInterfacePrivate::CloseEvent *ritual_ZN29QWindowSystemInterfacePrivate10CloseEventC1ERKS0_(
    const QWindowSystemInterfacePrivate::CloseEvent *other) {
  return new QWindowSystemInterfacePrivate::CloseEvent(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtGui/qwindow.h>

//  reads the data member QPointer<QWindow>
//      QWindowSystemInterfacePrivate::CloseEvent::window
extern "C" Q_DECL_EXPORT
QWindow *ritual_get_29QWindowSystemInterfacePrivate10CloseEvent6window(
    QWindowSystemInterfacePrivate::CloseEvent *self) {
  return (self->window).data();
}

//  writes the data member QPointer<QWindow>
//      QWindowSystemInterfacePrivate::CloseEvent::window
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate10CloseEvent6window(
    QWindowSystemInterfacePrivate::CloseEvent *self,
    QWindow *value) {
  self->window = QPointer<QWindow>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QWindowSystemInterfacePrivate::CloseEvent, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWindowSystemInterfacePrivate_CloseEvent() {
  return new QMetaType(QMetaType::fromType<QWindowSystemInterfacePrivate::CloseEvent>());
}
