//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/qpa/qwindowsysteminterface_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpa/qwindowsysteminterface_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QWindowSystemInterfacePrivate::FocusWindowEvent::FocusWindowEvent(QWindow
//      *focusedWindow, Qt::FocusReason r)
extern "C" Q_DECL_EXPORT
QWindowSystemInterfacePrivate::FocusWindowEvent *ritual_ZN29QWindowSystemInterfacePrivate16FocusWindowEventC1EP7QWindowN2Qt11FocusReasonE(
    QWindow *focusedWindow,
    Qt::FocusReason r) {
  return new QWindowSystemInterfacePrivate::FocusWindowEvent(
      focusedWindow,
      r);
}

//  QWindowSystemInterfacePrivate::FocusWindowEvent::~FocusWindowEvent()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QWindowSystemInterfacePrivate16FocusWindowEventD1Ev(
    QWindowSystemInterfacePrivate::FocusWindowEvent *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QWindowSystemInterfacePrivate::FocusWindowEvent::FocusWindowEvent(const
//      QWindowSystemInterfacePrivate::FocusWindowEvent &other)
extern "C" Q_DECL_EXPORT
QWindowSystemInterfacePrivate::FocusWindowEvent *ritual_ZN29QWindowSystemInterfacePrivate16FocusWindowEventC1ERKS0_(
    const QWindowSystemInterfacePrivate::FocusWindowEvent *other) {
  return new QWindowSystemInterfacePrivate::FocusWindowEvent(*other);
}

//  reads the data member Qt::FocusReason
//      QWindowSystemInterfacePrivate::FocusWindowEvent::reason
extern "C" Q_DECL_EXPORT
Qt::FocusReason ritual_get_29QWindowSystemInterfacePrivate16FocusWindowEvent6reason(
    QWindowSystemInterfacePrivate::FocusWindowEvent *self) {
  return self->reason;
}

//  writes the data member Qt::FocusReason
//      QWindowSystemInterfacePrivate::FocusWindowEvent::reason
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate16FocusWindowEvent6reason(
    QWindowSystemInterfacePrivate::FocusWindowEvent *self,
    Qt::FocusReason value) {
  self->reason = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtGui/qwindow.h>

//  reads the data member QPointer<QWindow>
//      QWindowSystemInterfacePrivate::FocusWindowEvent::focused
extern "C" Q_DECL_EXPORT
QWindow *ritual_get_29QWindowSystemInterfacePrivate16FocusWindowEvent7focused(
    QWindowSystemInterfacePrivate::FocusWindowEvent *self) {
  return (self->focused).data();
}

//  writes the data member QPointer<QWindow>
//      QWindowSystemInterfacePrivate::FocusWindowEvent::focused
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate16FocusWindowEvent7focused(
    QWindowSystemInterfacePrivate::FocusWindowEvent *self,
    QWindow *value) {
  self->focused = QPointer<QWindow>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QWindowSystemInterfacePrivate::FocusWindowEvent, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWindowSystemInterfacePrivate_FocusWindowEvent() {
  return new QMetaType(QMetaType::fromType<QWindowSystemInterfacePrivate::FocusWindowEvent>());
}
