//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/qpa/qwindowsysteminterface_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpa/qwindowsysteminterface_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qregion.h>

//  QWindowSystemInterfacePrivate::PaintEvent::PaintEvent(QWindow *window,
//      const QRegion &region)
extern "C" Q_DECL_EXPORT
QWindowSystemInterfacePrivate::PaintEvent *ritual_ZN29QWindowSystemInterfacePrivate10PaintEventC1EP7QWindowRK7QRegion(
    QWindow *window,
    const QRegion *region) {
  return new QWindowSystemInterfacePrivate::PaintEvent(window, *region);
}

//  QWindowSystemInterfacePrivate::PaintEvent::~PaintEvent()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QWindowSystemInterfacePrivate10PaintEventD1Ev(
    QWindowSystemInterfacePrivate::PaintEvent *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QWindowSystemInterfacePrivate::PaintEvent::PaintEvent(const
//      QWindowSystemInterfacePrivate::PaintEvent &other)
extern "C" Q_DECL_EXPORT
QWindowSystemInterfacePrivate::PaintEvent *ritual_ZN29QWindowSystemInterfacePrivate10PaintEventC1ERKS0_(
    const QWindowSystemInterfacePrivate::PaintEvent *other) {
  return new QWindowSystemInterfacePrivate::PaintEvent(*other);
}

//  reads the data member QRegion
//      QWindowSystemInterfacePrivate::PaintEvent::region
extern "C" Q_DECL_EXPORT
QRegion *ritual_get_29QWindowSystemInterfacePrivate10PaintEvent6region(
    QWindowSystemInterfacePrivate::PaintEvent *self) {
  return &self->region;
}

//  writes the data member QRegion
//      QWindowSystemInterfacePrivate::PaintEvent::region
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate10PaintEvent6region(
    QWindowSystemInterfacePrivate::PaintEvent *self,
    const QRegion *value) {
  self->region = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtGui/qwindow.h>

//  reads the data member QPointer<QWindow>
//      QWindowSystemInterfacePrivate::PaintEvent::window
extern "C" Q_DECL_EXPORT
QWindow *ritual_get_29QWindowSystemInterfacePrivate10PaintEvent6window(
    QWindowSystemInterfacePrivate::PaintEvent *self) {
  return (self->window).data();
}

//  writes the data member QPointer<QWindow>
//      QWindowSystemInterfacePrivate::PaintEvent::window
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate10PaintEvent6window(
    QWindowSystemInterfacePrivate::PaintEvent *self,
    QWindow *value) {
  self->window = QPointer<QWindow>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QWindowSystemInterfacePrivate::PaintEvent, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWindowSystemInterfacePrivate_PaintEvent() {
  return new QMetaType(QMetaType::fromType<QWindowSystemInterfacePrivate::PaintEvent>());
}
