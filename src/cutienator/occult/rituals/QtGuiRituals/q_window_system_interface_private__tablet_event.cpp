//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/qpa/qwindowsysteminterface_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpa/qwindowsysteminterface_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qpoint.h>

//  void QWindowSystemInterfacePrivate::TabletEvent::setPlatformSynthesizesMo
//      use(bool v)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QWindowSystemInterfacePrivate11TabletEvent27setPlatformSynthesizesMouseEb(
    bool v) {
  QWindowSystemInterfacePrivate::TabletEvent::setPlatformSynthesizesMouse(v);
}

//  QWindowSystemInterfacePrivate::TabletEvent::TabletEvent(QWindow *w, ulong
//      time, const QPointF &local, const QPointF &global, const
//      QPointingDevice *device, Qt::MouseButtons b, qreal pressure, qreal
//      xTilt, qreal yTilt, qreal tpressure, qreal rotation, qreal z,
//      Qt::KeyboardModifiers mods)
extern "C" Q_DECL_EXPORT
QWindowSystemInterfacePrivate::TabletEvent *ritual_ZN29QWindowSystemInterfacePrivate11TabletEventC1EP7QWindowmRK7QPointFS5_PK15QPointingDevice6QFlagsIN2Qt11MouseButtonEEddddddS9_INSA_16KeyboardModifierEE(
    QWindow *w,
    ulong time,
    const QPointF *local,
    const QPointF *global,
    const QPointingDevice *device,
    int b,
    qreal pressure,
    qreal xTilt,
    qreal yTilt,
    qreal tpressure,
    qreal rotation,
    qreal z,
    int mods) {
  return new QWindowSystemInterfacePrivate::TabletEvent(
      w,
      time,
      *local,
      *global,
      device,
      QFlags<Qt::MouseButton>::fromInt(b),
      pressure,
      xTilt,
      yTilt,
      tpressure,
      rotation,
      z,
      QFlags<Qt::KeyboardModifier>::fromInt(mods));
}

//  QWindowSystemInterfacePrivate::TabletEvent::~TabletEvent()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QWindowSystemInterfacePrivate11TabletEventD1Ev(
    QWindowSystemInterfacePrivate::TabletEvent *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QWindowSystemInterfacePrivate::TabletEvent::TabletEvent(const
//      QWindowSystemInterfacePrivate::TabletEvent &other)
extern "C" Q_DECL_EXPORT
QWindowSystemInterfacePrivate::TabletEvent *ritual_ZN29QWindowSystemInterfacePrivate11TabletEventC1ERKS0_(
    const QWindowSystemInterfacePrivate::TabletEvent *other) {
  return new QWindowSystemInterfacePrivate::TabletEvent(*other);
}

//  reads the data member Qt::MouseButtons
//      QWindowSystemInterfacePrivate::TabletEvent::buttons
extern "C" Q_DECL_EXPORT
int ritual_get_29QWindowSystemInterfacePrivate11TabletEvent7buttons(
    QWindowSystemInterfacePrivate::TabletEvent *self) {
  return static_cast<int>(self->buttons.toInt());
}

//  writes the data member Qt::MouseButtons
//      QWindowSystemInterfacePrivate::TabletEvent::buttons
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate11TabletEvent7buttons(
    QWindowSystemInterfacePrivate::TabletEvent *self,
    int value) {
  self->buttons = QFlags<Qt::MouseButton>::fromInt(value);
}

//  reads the data member QPointF
//      QWindowSystemInterfacePrivate::TabletEvent::local
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_29QWindowSystemInterfacePrivate11TabletEvent5local(
    QWindowSystemInterfacePrivate::TabletEvent *self) {
  return &self->local;
}

//  writes the data member QPointF
//      QWindowSystemInterfacePrivate::TabletEvent::local
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate11TabletEvent5local(
    QWindowSystemInterfacePrivate::TabletEvent *self,
    const QPointF *value) {
  self->local = *value;
}

//  reads the data member QPointF
//      QWindowSystemInterfacePrivate::TabletEvent::global
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_29QWindowSystemInterfacePrivate11TabletEvent6global(
    QWindowSystemInterfacePrivate::TabletEvent *self) {
  return &self->global;
}

//  writes the data member QPointF
//      QWindowSystemInterfacePrivate::TabletEvent::global
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate11TabletEvent6global(
    QWindowSystemInterfacePrivate::TabletEvent *self,
    const QPointF *value) {
  self->global = *value;
}

//  reads the data member qreal
//      QWindowSystemInterfacePrivate::TabletEvent::pressure
extern "C" Q_DECL_EXPORT
qreal ritual_get_29QWindowSystemInterfacePrivate11TabletEvent8pressure(
    QWindowSystemInterfacePrivate::TabletEvent *self) {
  return self->pressure;
}

//  writes the data member qreal
//      QWindowSystemInterfacePrivate::TabletEvent::pressure
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate11TabletEvent8pressure(
    QWindowSystemInterfacePrivate::TabletEvent *self,
    qreal value) {
  self->pressure = value;
}

//  reads the data member qreal
//      QWindowSystemInterfacePrivate::TabletEvent::xTilt
extern "C" Q_DECL_EXPORT
qreal ritual_get_29QWindowSystemInterfacePrivate11TabletEvent5xTilt(
    QWindowSystemInterfacePrivate::TabletEvent *self) {
  return self->xTilt;
}

//  writes the data member qreal
//      QWindowSystemInterfacePrivate::TabletEvent::xTilt
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate11TabletEvent5xTilt(
    QWindowSystemInterfacePrivate::TabletEvent *self,
    qreal value) {
  self->xTilt = value;
}

//  reads the data member qreal
//      QWindowSystemInterfacePrivate::TabletEvent::yTilt
extern "C" Q_DECL_EXPORT
qreal ritual_get_29QWindowSystemInterfacePrivate11TabletEvent5yTilt(
    QWindowSystemInterfacePrivate::TabletEvent *self) {
  return self->yTilt;
}

//  writes the data member qreal
//      QWindowSystemInterfacePrivate::TabletEvent::yTilt
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate11TabletEvent5yTilt(
    QWindowSystemInterfacePrivate::TabletEvent *self,
    qreal value) {
  self->yTilt = value;
}

//  reads the data member qreal
//      QWindowSystemInterfacePrivate::TabletEvent::tangentialPressure
extern "C" Q_DECL_EXPORT
qreal ritual_get_29QWindowSystemInterfacePrivate11TabletEvent18tangentialPressure(
    QWindowSystemInterfacePrivate::TabletEvent *self) {
  return self->tangentialPressure;
}

//  writes the data member qreal
//      QWindowSystemInterfacePrivate::TabletEvent::tangentialPressure
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate11TabletEvent18tangentialPressure(
    QWindowSystemInterfacePrivate::TabletEvent *self,
    qreal value) {
  self->tangentialPressure = value;
}

//  reads the data member qreal
//      QWindowSystemInterfacePrivate::TabletEvent::rotation
extern "C" Q_DECL_EXPORT
qreal ritual_get_29QWindowSystemInterfacePrivate11TabletEvent8rotation(
    QWindowSystemInterfacePrivate::TabletEvent *self) {
  return self->rotation;
}

//  writes the data member qreal
//      QWindowSystemInterfacePrivate::TabletEvent::rotation
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate11TabletEvent8rotation(
    QWindowSystemInterfacePrivate::TabletEvent *self,
    qreal value) {
  self->rotation = value;
}

//  reads the data member qreal QWindowSystemInterfacePrivate::TabletEvent::z
extern "C" Q_DECL_EXPORT
qreal ritual_get_29QWindowSystemInterfacePrivate11TabletEvent1z(
    QWindowSystemInterfacePrivate::TabletEvent *self) {
  return self->z;
}

//  writes the data member qreal
//      QWindowSystemInterfacePrivate::TabletEvent::z
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate11TabletEvent1z(
    QWindowSystemInterfacePrivate::TabletEvent *self,
    qreal value) {
  self->z = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QWindowSystemInterfacePrivate::TabletEvent, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWindowSystemInterfacePrivate_TabletEvent() {
  return new QMetaType(QMetaType::fromType<QWindowSystemInterfacePrivate::TabletEvent>());
}
