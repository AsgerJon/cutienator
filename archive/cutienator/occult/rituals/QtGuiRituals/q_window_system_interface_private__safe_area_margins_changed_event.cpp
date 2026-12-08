//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/qpa/qwindowsysteminterface_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpa/qwindowsysteminterface_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QWindowSystemInterfacePrivate::SafeAreaMarginsChangedEvent::SafeAreaMargi
//      nsChangedEvent(QWindow *w)
extern "C" Q_DECL_EXPORT
QWindowSystemInterfacePrivate::SafeAreaMarginsChangedEvent *ritual_ZN29QWindowSystemInterfacePrivate27SafeAreaMarginsChangedEventC1EP7QWindow(
    QWindow *w) {
  return new QWindowSystemInterfacePrivate::SafeAreaMarginsChangedEvent(w);
}

//  QWindowSystemInterfacePrivate::SafeAreaMarginsChangedEvent::~SafeAreaMarg
//      insChangedEvent()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QWindowSystemInterfacePrivate27SafeAreaMarginsChangedEventD1Ev(
    QWindowSystemInterfacePrivate::SafeAreaMarginsChangedEvent *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QWindowSystemInterfacePrivate::SafeAreaMarginsChangedEvent::SafeAreaMargi
//      nsChangedEvent(const
//      QWindowSystemInterfacePrivate::SafeAreaMarginsChangedEvent &other)
extern "C" Q_DECL_EXPORT
QWindowSystemInterfacePrivate::SafeAreaMarginsChangedEvent *ritual_ZN29QWindowSystemInterfacePrivate27SafeAreaMarginsChangedEventC1ERKS0_(
    const QWindowSystemInterfacePrivate::SafeAreaMarginsChangedEvent *other) {
  return new QWindowSystemInterfacePrivate::SafeAreaMarginsChangedEvent(
      *other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtGui/qwindow.h>

//  reads the data member QPointer<QWindow>
//      QWindowSystemInterfacePrivate::SafeAreaMarginsChangedEvent::window
extern "C" Q_DECL_EXPORT
QWindow *ritual_get_29QWindowSystemInterfacePrivate27SafeAreaMarginsChangedEvent6window(
    QWindowSystemInterfacePrivate::SafeAreaMarginsChangedEvent *self) {
  return (self->window).data();
}

//  writes the data member QPointer<QWindow>
//      QWindowSystemInterfacePrivate::SafeAreaMarginsChangedEvent::window
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate27SafeAreaMarginsChangedEvent6window(
    QWindowSystemInterfacePrivate::SafeAreaMarginsChangedEvent *self,
    QWindow *value) {
  self->window = QPointer<QWindow>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of
//      QWindowSystemInterfacePrivate::SafeAreaMarginsChangedEvent, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWindowSystemInterfacePrivate_SafeAreaMarginsChangedEvent() {
  return new QMetaType(QMetaType::fromType<QWindowSystemInterfacePrivate::SafeAreaMarginsChangedEvent>());
}
