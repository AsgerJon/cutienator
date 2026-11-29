//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/qpa/qwindowsysteminterface_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/qpa/qwindowsysteminterface_p.h>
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
