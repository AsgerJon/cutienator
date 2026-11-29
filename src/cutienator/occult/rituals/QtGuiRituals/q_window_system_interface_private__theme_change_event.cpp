//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/qpa/qwindowsysteminterface_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/qpa/qwindowsysteminterface_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QWindowSystemInterfacePrivate::ThemeChangeEvent::ThemeChangeEvent()
extern "C" Q_DECL_EXPORT
QWindowSystemInterfacePrivate::ThemeChangeEvent *ritual_ZN29QWindowSystemInterfacePrivate16ThemeChangeEventC1Ev() {
  return new QWindowSystemInterfacePrivate::ThemeChangeEvent();
}

//  QWindowSystemInterfacePrivate::ThemeChangeEvent::~ThemeChangeEvent()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QWindowSystemInterfacePrivate16ThemeChangeEventD1Ev(
    QWindowSystemInterfacePrivate::ThemeChangeEvent *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QWindowSystemInterfacePrivate::ThemeChangeEvent::ThemeChangeEvent(const
//      QWindowSystemInterfacePrivate::ThemeChangeEvent &other)
extern "C" Q_DECL_EXPORT
QWindowSystemInterfacePrivate::ThemeChangeEvent *ritual_ZN29QWindowSystemInterfacePrivate16ThemeChangeEventC1ERKS0_(
    const QWindowSystemInterfacePrivate::ThemeChangeEvent *other) {
  return new QWindowSystemInterfacePrivate::ThemeChangeEvent(*other);
}
