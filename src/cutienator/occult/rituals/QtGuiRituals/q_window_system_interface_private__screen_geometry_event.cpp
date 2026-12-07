//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/qpa/qwindowsysteminterface_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpa/qwindowsysteminterface_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qrect.h>

//  QWindowSystemInterfacePrivate::ScreenGeometryEvent::ScreenGeometryEvent(Q
//      Screen *s, const QRect &g, const QRect &ag)
extern "C" Q_DECL_EXPORT
QWindowSystemInterfacePrivate::ScreenGeometryEvent *ritual_ZN29QWindowSystemInterfacePrivate19ScreenGeometryEventC1EP7QScreenRK5QRectS5_(
    QScreen *s,
    const QRect *g,
    const QRect *ag) {
  return new QWindowSystemInterfacePrivate::ScreenGeometryEvent(s, *g, *ag);
}

//  QWindowSystemInterfacePrivate::ScreenGeometryEvent::~ScreenGeometryEvent(
//      )
extern "C" Q_DECL_EXPORT
void ritual_ZN29QWindowSystemInterfacePrivate19ScreenGeometryEventD1Ev(
    QWindowSystemInterfacePrivate::ScreenGeometryEvent *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QWindowSystemInterfacePrivate::ScreenGeometryEvent::ScreenGeometryEvent(c
//      onst QWindowSystemInterfacePrivate::ScreenGeometryEvent &other)
extern "C" Q_DECL_EXPORT
QWindowSystemInterfacePrivate::ScreenGeometryEvent *ritual_ZN29QWindowSystemInterfacePrivate19ScreenGeometryEventC1ERKS0_(
    const QWindowSystemInterfacePrivate::ScreenGeometryEvent *other) {
  return new QWindowSystemInterfacePrivate::ScreenGeometryEvent(*other);
}

//  reads the data member QRect
//      QWindowSystemInterfacePrivate::ScreenGeometryEvent::geometry
extern "C" Q_DECL_EXPORT
QRect *ritual_get_29QWindowSystemInterfacePrivate19ScreenGeometryEvent8geometry(
    QWindowSystemInterfacePrivate::ScreenGeometryEvent *self) {
  return &self->geometry;
}

//  writes the data member QRect
//      QWindowSystemInterfacePrivate::ScreenGeometryEvent::geometry
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate19ScreenGeometryEvent8geometry(
    QWindowSystemInterfacePrivate::ScreenGeometryEvent *self,
    const QRect *value) {
  self->geometry = *value;
}

//  reads the data member QRect
//      QWindowSystemInterfacePrivate::ScreenGeometryEvent::availableGeometry
extern "C" Q_DECL_EXPORT
QRect *ritual_get_29QWindowSystemInterfacePrivate19ScreenGeometryEvent17availableGeometry(
    QWindowSystemInterfacePrivate::ScreenGeometryEvent *self) {
  return &self->availableGeometry;
}

//  writes the data member QRect
//      QWindowSystemInterfacePrivate::ScreenGeometryEvent::availableGeometry
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate19ScreenGeometryEvent17availableGeometry(
    QWindowSystemInterfacePrivate::ScreenGeometryEvent *self,
    const QRect *value) {
  self->availableGeometry = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtGui/qscreen.h>

//  reads the data member QPointer<QScreen>
//      QWindowSystemInterfacePrivate::ScreenGeometryEvent::screen
extern "C" Q_DECL_EXPORT
QScreen *ritual_get_29QWindowSystemInterfacePrivate19ScreenGeometryEvent6screen(
    QWindowSystemInterfacePrivate::ScreenGeometryEvent *self) {
  return (self->screen).data();
}

//  writes the data member QPointer<QScreen>
//      QWindowSystemInterfacePrivate::ScreenGeometryEvent::screen
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate19ScreenGeometryEvent6screen(
    QWindowSystemInterfacePrivate::ScreenGeometryEvent *self,
    QScreen *value) {
  self->screen = QPointer<QScreen>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QWindowSystemInterfacePrivate::ScreenGeometryEvent, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWindowSystemInterfacePrivate_ScreenGeometryEvent() {
  return new QMetaType(QMetaType::fromType<QWindowSystemInterfacePrivate::ScreenGeometryEvent>());
}
