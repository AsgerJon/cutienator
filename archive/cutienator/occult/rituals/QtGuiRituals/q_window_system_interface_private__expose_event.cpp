//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/qpa/qwindowsysteminterface_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpa/qwindowsysteminterface_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qregion.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpa/qplatformwindow.h>
#include <QtGui/private/qguiapplication_p.h>
#include <QtGui/private/qevent_p.h>
#include <QtGui/private/qeventpoint_p.h>
#include <QtGui/private/qpointingdevice_p.h>
#include <QtGui/private/qscreen_p.h>
#include <QtCore/QAbstractEventDispatcher>
#include <QtGui/qpa/qplatformintegration.h>
#include <QtCore/qdebug.h>
#include <QtGui/private/qhighdpiscaling_p.h>
#include <QtCore/qscopedvaluerollback.h>
#include <QtCore/private/qlocking_p.h>
#if QT_CONFIG(draganddrop)
#include <QtGui/qpa/qplatformdrag.h>
#endif
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

using namespace Qt::StringLiterals;

//  from src/gui/kernel/qwindowsysteminterface.cpp, line 315, as _ZN29QWindowSystemInterfacePrivate11ExposeEventC1EP7QWindowRK7QRegion
inline QWindowSystemInterfacePrivate::ExposeEvent::ExposeEvent(QWindow *window, const QRegion &region)
    : WindowSystemEvent(Expose)
    , window(window)
    , isExposed(window && window->handle() ? window->handle()->isExposed() : false)
    , region(region)
{
}
//  -----------------------------------------------------------------------

//  QWindowSystemInterfacePrivate::ExposeEvent::ExposeEvent(QWindow *window,
//      const QRegion &region)
extern "C" Q_DECL_EXPORT
QWindowSystemInterfacePrivate::ExposeEvent *ritual_ZN29QWindowSystemInterfacePrivate11ExposeEventC1EP7QWindowRK7QRegion(
    QWindow *window,
    const QRegion *region) {
  return new QWindowSystemInterfacePrivate::ExposeEvent(window, *region);
}

//  QWindowSystemInterfacePrivate::ExposeEvent::~ExposeEvent()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QWindowSystemInterfacePrivate11ExposeEventD1Ev(
    QWindowSystemInterfacePrivate::ExposeEvent *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QWindowSystemInterfacePrivate::ExposeEvent::ExposeEvent(const
//      QWindowSystemInterfacePrivate::ExposeEvent &other)
extern "C" Q_DECL_EXPORT
QWindowSystemInterfacePrivate::ExposeEvent *ritual_ZN29QWindowSystemInterfacePrivate11ExposeEventC1ERKS0_(
    const QWindowSystemInterfacePrivate::ExposeEvent *other) {
  return new QWindowSystemInterfacePrivate::ExposeEvent(*other);
}

//  reads the data member bool
//      QWindowSystemInterfacePrivate::ExposeEvent::isExposed
extern "C" Q_DECL_EXPORT
bool ritual_get_29QWindowSystemInterfacePrivate11ExposeEvent9isExposed(
    QWindowSystemInterfacePrivate::ExposeEvent *self) {
  return self->isExposed;
}

//  writes the data member bool
//      QWindowSystemInterfacePrivate::ExposeEvent::isExposed
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate11ExposeEvent9isExposed(
    QWindowSystemInterfacePrivate::ExposeEvent *self,
    bool value) {
  self->isExposed = value;
}

//  reads the data member QRegion
//      QWindowSystemInterfacePrivate::ExposeEvent::region
extern "C" Q_DECL_EXPORT
QRegion *ritual_get_29QWindowSystemInterfacePrivate11ExposeEvent6region(
    QWindowSystemInterfacePrivate::ExposeEvent *self) {
  return &self->region;
}

//  writes the data member QRegion
//      QWindowSystemInterfacePrivate::ExposeEvent::region
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate11ExposeEvent6region(
    QWindowSystemInterfacePrivate::ExposeEvent *self,
    const QRegion *value) {
  self->region = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtGui/qwindow.h>

//  reads the data member QPointer<QWindow>
//      QWindowSystemInterfacePrivate::ExposeEvent::window
extern "C" Q_DECL_EXPORT
QWindow *ritual_get_29QWindowSystemInterfacePrivate11ExposeEvent6window(
    QWindowSystemInterfacePrivate::ExposeEvent *self) {
  return (self->window).data();
}

//  writes the data member QPointer<QWindow>
//      QWindowSystemInterfacePrivate::ExposeEvent::window
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate11ExposeEvent6window(
    QWindowSystemInterfacePrivate::ExposeEvent *self,
    QWindow *value) {
  self->window = QPointer<QWindow>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QWindowSystemInterfacePrivate::ExposeEvent, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWindowSystemInterfacePrivate_ExposeEvent() {
  return new QMetaType(QMetaType::fromType<QWindowSystemInterfacePrivate::ExposeEvent>());
}
