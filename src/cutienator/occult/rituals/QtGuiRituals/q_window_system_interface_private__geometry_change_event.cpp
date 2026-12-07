//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/qpa/qwindowsysteminterface_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpa/qwindowsysteminterface_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qrect.h>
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

//  from src/gui/kernel/qwindowsysteminterface.cpp, line 286, as _ZN29QWindowSystemInterfacePrivate19GeometryChangeEventC1EP7QWindow5QRectS3_
inline QWindowSystemInterfacePrivate::GeometryChangeEvent::GeometryChangeEvent(QWindow *window,
                                                                        QRect requestedGeometry,
                                                                        QRect newGeometry)
    : WindowSystemEvent(GeometryChange)
    , window(window)
    , requestedGeometry(requestedGeometry)
    , newGeometry(newGeometry)
{
}
//  -----------------------------------------------------------------------

//  QWindowSystemInterfacePrivate::GeometryChangeEvent::GeometryChangeEvent(Q
//      Window *window, QRect requestedGeometry, QRect newGeometry)
extern "C" Q_DECL_EXPORT
QWindowSystemInterfacePrivate::GeometryChangeEvent *ritual_ZN29QWindowSystemInterfacePrivate19GeometryChangeEventC1EP7QWindow5QRectS3_(
    QWindow *window,
    const QRect *requestedGeometry,
    const QRect *newGeometry) {
  return new QWindowSystemInterfacePrivate::GeometryChangeEvent(
      window,
      *requestedGeometry,
      *newGeometry);
}

//  QWindowSystemInterfacePrivate::GeometryChangeEvent::~GeometryChangeEvent(
//      )
extern "C" Q_DECL_EXPORT
void ritual_ZN29QWindowSystemInterfacePrivate19GeometryChangeEventD1Ev(
    QWindowSystemInterfacePrivate::GeometryChangeEvent *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QWindowSystemInterfacePrivate::GeometryChangeEvent::GeometryChangeEvent(c
//      onst QWindowSystemInterfacePrivate::GeometryChangeEvent &other)
extern "C" Q_DECL_EXPORT
QWindowSystemInterfacePrivate::GeometryChangeEvent *ritual_ZN29QWindowSystemInterfacePrivate19GeometryChangeEventC1ERKS0_(
    const QWindowSystemInterfacePrivate::GeometryChangeEvent *other) {
  return new QWindowSystemInterfacePrivate::GeometryChangeEvent(*other);
}

//  reads the data member QRect
//      QWindowSystemInterfacePrivate::GeometryChangeEvent::requestedGeometry
extern "C" Q_DECL_EXPORT
QRect *ritual_get_29QWindowSystemInterfacePrivate19GeometryChangeEvent17requestedGeometry(
    QWindowSystemInterfacePrivate::GeometryChangeEvent *self) {
  return &self->requestedGeometry;
}

//  writes the data member QRect
//      QWindowSystemInterfacePrivate::GeometryChangeEvent::requestedGeometry
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate19GeometryChangeEvent17requestedGeometry(
    QWindowSystemInterfacePrivate::GeometryChangeEvent *self,
    const QRect *value) {
  self->requestedGeometry = *value;
}

//  reads the data member QRect
//      QWindowSystemInterfacePrivate::GeometryChangeEvent::newGeometry
extern "C" Q_DECL_EXPORT
QRect *ritual_get_29QWindowSystemInterfacePrivate19GeometryChangeEvent11newGeometry(
    QWindowSystemInterfacePrivate::GeometryChangeEvent *self) {
  return &self->newGeometry;
}

//  writes the data member QRect
//      QWindowSystemInterfacePrivate::GeometryChangeEvent::newGeometry
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate19GeometryChangeEvent11newGeometry(
    QWindowSystemInterfacePrivate::GeometryChangeEvent *self,
    const QRect *value) {
  self->newGeometry = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtGui/qwindow.h>

//  reads the data member QPointer<QWindow>
//      QWindowSystemInterfacePrivate::GeometryChangeEvent::window
extern "C" Q_DECL_EXPORT
QWindow *ritual_get_29QWindowSystemInterfacePrivate19GeometryChangeEvent6window(
    QWindowSystemInterfacePrivate::GeometryChangeEvent *self) {
  return (self->window).data();
}

//  writes the data member QPointer<QWindow>
//      QWindowSystemInterfacePrivate::GeometryChangeEvent::window
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate19GeometryChangeEvent6window(
    QWindowSystemInterfacePrivate::GeometryChangeEvent *self,
    QWindow *value) {
  self->window = QPointer<QWindow>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QWindowSystemInterfacePrivate::GeometryChangeEvent, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWindowSystemInterfacePrivate_GeometryChangeEvent() {
  return new QMetaType(QMetaType::fromType<QWindowSystemInterfacePrivate::GeometryChangeEvent>());
}
