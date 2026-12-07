//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/qpa/qwindowsysteminterface_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpa/qwindowsysteminterface_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QWindowSystemInterfacePrivate::ScreenLogicalDotsPerInchEvent::ScreenLogic
//      alDotsPerInchEvent(QScreen *s, qreal dx, qreal dy)
extern "C" Q_DECL_EXPORT
QWindowSystemInterfacePrivate::ScreenLogicalDotsPerInchEvent *ritual_ZN29QWindowSystemInterfacePrivate29ScreenLogicalDotsPerInchEventC1EP7QScreendd(
    QScreen *s,
    qreal dx,
    qreal dy) {
  return new QWindowSystemInterfacePrivate::ScreenLogicalDotsPerInchEvent(
      s,
      dx,
      dy);
}

//  QWindowSystemInterfacePrivate::ScreenLogicalDotsPerInchEvent::~ScreenLogi
//      calDotsPerInchEvent()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QWindowSystemInterfacePrivate29ScreenLogicalDotsPerInchEventD1Ev(
    QWindowSystemInterfacePrivate::ScreenLogicalDotsPerInchEvent *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QWindowSystemInterfacePrivate::ScreenLogicalDotsPerInchEvent::ScreenLogic
//      alDotsPerInchEvent(const
//      QWindowSystemInterfacePrivate::ScreenLogicalDotsPerInchEvent &other)
extern "C" Q_DECL_EXPORT
QWindowSystemInterfacePrivate::ScreenLogicalDotsPerInchEvent *ritual_ZN29QWindowSystemInterfacePrivate29ScreenLogicalDotsPerInchEventC1ERKS0_(
    const QWindowSystemInterfacePrivate::ScreenLogicalDotsPerInchEvent *other) {
  return new QWindowSystemInterfacePrivate::ScreenLogicalDotsPerInchEvent(
      *other);
}

//  reads the data member qreal
//      QWindowSystemInterfacePrivate::ScreenLogicalDotsPerInchEvent::dpiX
extern "C" Q_DECL_EXPORT
qreal ritual_get_29QWindowSystemInterfacePrivate29ScreenLogicalDotsPerInchEvent4dpiX(
    QWindowSystemInterfacePrivate::ScreenLogicalDotsPerInchEvent *self) {
  return self->dpiX;
}

//  writes the data member qreal
//      QWindowSystemInterfacePrivate::ScreenLogicalDotsPerInchEvent::dpiX
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate29ScreenLogicalDotsPerInchEvent4dpiX(
    QWindowSystemInterfacePrivate::ScreenLogicalDotsPerInchEvent *self,
    qreal value) {
  self->dpiX = value;
}

//  reads the data member qreal
//      QWindowSystemInterfacePrivate::ScreenLogicalDotsPerInchEvent::dpiY
extern "C" Q_DECL_EXPORT
qreal ritual_get_29QWindowSystemInterfacePrivate29ScreenLogicalDotsPerInchEvent4dpiY(
    QWindowSystemInterfacePrivate::ScreenLogicalDotsPerInchEvent *self) {
  return self->dpiY;
}

//  writes the data member qreal
//      QWindowSystemInterfacePrivate::ScreenLogicalDotsPerInchEvent::dpiY
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate29ScreenLogicalDotsPerInchEvent4dpiY(
    QWindowSystemInterfacePrivate::ScreenLogicalDotsPerInchEvent *self,
    qreal value) {
  self->dpiY = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtGui/qscreen.h>

//  reads the data member QPointer<QScreen>
//      QWindowSystemInterfacePrivate::ScreenLogicalDotsPerInchEvent::screen
extern "C" Q_DECL_EXPORT
QScreen *ritual_get_29QWindowSystemInterfacePrivate29ScreenLogicalDotsPerInchEvent6screen(
    QWindowSystemInterfacePrivate::ScreenLogicalDotsPerInchEvent *self) {
  return (self->screen).data();
}

//  writes the data member QPointer<QScreen>
//      QWindowSystemInterfacePrivate::ScreenLogicalDotsPerInchEvent::screen
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate29ScreenLogicalDotsPerInchEvent6screen(
    QWindowSystemInterfacePrivate::ScreenLogicalDotsPerInchEvent *self,
    QScreen *value) {
  self->screen = QPointer<QScreen>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of
//      QWindowSystemInterfacePrivate::ScreenLogicalDotsPerInchEvent, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWindowSystemInterfacePrivate_ScreenLogicalDotsPerInchEvent() {
  return new QMetaType(QMetaType::fromType<QWindowSystemInterfacePrivate::ScreenLogicalDotsPerInchEvent>());
}
