//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/qpa/qwindowsysteminterface_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpa/qwindowsysteminterface_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qpoint.h>

//  QWindowSystemInterfacePrivate::WheelEvent::WheelEvent(QWindow *w, ulong
//      time, const QPointF &local, const QPointF &global, QPoint pixelD,
//      QPoint angleD, int qt4D, Qt::Orientation qt4O, Qt::KeyboardModifiers
//      mods, Qt::ScrollPhase phase, Qt::MouseEventSource src, bool inverted,
//      const QPointingDevice *device)
extern "C" Q_DECL_EXPORT
QWindowSystemInterfacePrivate::WheelEvent *ritual_ZN29QWindowSystemInterfacePrivate10WheelEventC1EP7QWindowmRK7QPointFS5_6QPointS6_iN2Qt11OrientationE6QFlagsINS7_16KeyboardModifierEENS7_11ScrollPhaseENS7_16MouseEventSourceEbPK15QPointingDevice(
    QWindow *w,
    ulong time,
    const QPointF *local,
    const QPointF *global,
    const QPoint *pixelD,
    const QPoint *angleD,
    int qt4D,
    Qt::Orientation qt4O,
    int mods,
    Qt::ScrollPhase phase,
    Qt::MouseEventSource src,
    bool inverted,
    const QPointingDevice *device) {
  return new QWindowSystemInterfacePrivate::WheelEvent(
      w,
      time,
      *local,
      *global,
      *pixelD,
      *angleD,
      qt4D,
      qt4O,
      QFlags<Qt::KeyboardModifier>::fromInt(mods),
      phase,
      src,
      inverted,
      device);
}

//  QWindowSystemInterfacePrivate::WheelEvent::~WheelEvent()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QWindowSystemInterfacePrivate10WheelEventD1Ev(
    QWindowSystemInterfacePrivate::WheelEvent *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QWindowSystemInterfacePrivate::WheelEvent::WheelEvent(const
//      QWindowSystemInterfacePrivate::WheelEvent &other)
extern "C" Q_DECL_EXPORT
QWindowSystemInterfacePrivate::WheelEvent *ritual_ZN29QWindowSystemInterfacePrivate10WheelEventC1ERKS0_(
    const QWindowSystemInterfacePrivate::WheelEvent *other) {
  return new QWindowSystemInterfacePrivate::WheelEvent(*other);
}

//  reads the data member QPoint
//      QWindowSystemInterfacePrivate::WheelEvent::pixelDelta
extern "C" Q_DECL_EXPORT
QPoint *ritual_get_29QWindowSystemInterfacePrivate10WheelEvent10pixelDelta(
    QWindowSystemInterfacePrivate::WheelEvent *self) {
  return &self->pixelDelta;
}

//  writes the data member QPoint
//      QWindowSystemInterfacePrivate::WheelEvent::pixelDelta
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate10WheelEvent10pixelDelta(
    QWindowSystemInterfacePrivate::WheelEvent *self,
    const QPoint *value) {
  self->pixelDelta = *value;
}

//  reads the data member QPoint
//      QWindowSystemInterfacePrivate::WheelEvent::angleDelta
extern "C" Q_DECL_EXPORT
QPoint *ritual_get_29QWindowSystemInterfacePrivate10WheelEvent10angleDelta(
    QWindowSystemInterfacePrivate::WheelEvent *self) {
  return &self->angleDelta;
}

//  writes the data member QPoint
//      QWindowSystemInterfacePrivate::WheelEvent::angleDelta
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate10WheelEvent10angleDelta(
    QWindowSystemInterfacePrivate::WheelEvent *self,
    const QPoint *value) {
  self->angleDelta = *value;
}

//  reads the data member int
//      QWindowSystemInterfacePrivate::WheelEvent::qt4Delta
extern "C" Q_DECL_EXPORT
int ritual_get_29QWindowSystemInterfacePrivate10WheelEvent8qt4Delta(
    QWindowSystemInterfacePrivate::WheelEvent *self) {
  return self->qt4Delta;
}

//  writes the data member int
//      QWindowSystemInterfacePrivate::WheelEvent::qt4Delta
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate10WheelEvent8qt4Delta(
    QWindowSystemInterfacePrivate::WheelEvent *self,
    int value) {
  self->qt4Delta = value;
}

//  reads the data member Qt::Orientation
//      QWindowSystemInterfacePrivate::WheelEvent::qt4Orientation
extern "C" Q_DECL_EXPORT
Qt::Orientation ritual_get_29QWindowSystemInterfacePrivate10WheelEvent14qt4Orientation(
    QWindowSystemInterfacePrivate::WheelEvent *self) {
  return self->qt4Orientation;
}

//  writes the data member Qt::Orientation
//      QWindowSystemInterfacePrivate::WheelEvent::qt4Orientation
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate10WheelEvent14qt4Orientation(
    QWindowSystemInterfacePrivate::WheelEvent *self,
    Qt::Orientation value) {
  self->qt4Orientation = value;
}

//  reads the data member QPointF
//      QWindowSystemInterfacePrivate::WheelEvent::localPos
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_29QWindowSystemInterfacePrivate10WheelEvent8localPos(
    QWindowSystemInterfacePrivate::WheelEvent *self) {
  return &self->localPos;
}

//  writes the data member QPointF
//      QWindowSystemInterfacePrivate::WheelEvent::localPos
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate10WheelEvent8localPos(
    QWindowSystemInterfacePrivate::WheelEvent *self,
    const QPointF *value) {
  self->localPos = *value;
}

//  reads the data member QPointF
//      QWindowSystemInterfacePrivate::WheelEvent::globalPos
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_29QWindowSystemInterfacePrivate10WheelEvent9globalPos(
    QWindowSystemInterfacePrivate::WheelEvent *self) {
  return &self->globalPos;
}

//  writes the data member QPointF
//      QWindowSystemInterfacePrivate::WheelEvent::globalPos
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate10WheelEvent9globalPos(
    QWindowSystemInterfacePrivate::WheelEvent *self,
    const QPointF *value) {
  self->globalPos = *value;
}

//  reads the data member Qt::ScrollPhase
//      QWindowSystemInterfacePrivate::WheelEvent::phase
extern "C" Q_DECL_EXPORT
Qt::ScrollPhase ritual_get_29QWindowSystemInterfacePrivate10WheelEvent5phase(
    QWindowSystemInterfacePrivate::WheelEvent *self) {
  return self->phase;
}

//  writes the data member Qt::ScrollPhase
//      QWindowSystemInterfacePrivate::WheelEvent::phase
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate10WheelEvent5phase(
    QWindowSystemInterfacePrivate::WheelEvent *self,
    Qt::ScrollPhase value) {
  self->phase = value;
}

//  reads the data member Qt::MouseEventSource
//      QWindowSystemInterfacePrivate::WheelEvent::source
extern "C" Q_DECL_EXPORT
Qt::MouseEventSource ritual_get_29QWindowSystemInterfacePrivate10WheelEvent6source(
    QWindowSystemInterfacePrivate::WheelEvent *self) {
  return self->source;
}

//  writes the data member Qt::MouseEventSource
//      QWindowSystemInterfacePrivate::WheelEvent::source
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate10WheelEvent6source(
    QWindowSystemInterfacePrivate::WheelEvent *self,
    Qt::MouseEventSource value) {
  self->source = value;
}

//  reads the data member bool
//      QWindowSystemInterfacePrivate::WheelEvent::inverted
extern "C" Q_DECL_EXPORT
bool ritual_get_29QWindowSystemInterfacePrivate10WheelEvent8inverted(
    QWindowSystemInterfacePrivate::WheelEvent *self) {
  return self->inverted;
}

//  writes the data member bool
//      QWindowSystemInterfacePrivate::WheelEvent::inverted
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate10WheelEvent8inverted(
    QWindowSystemInterfacePrivate::WheelEvent *self,
    bool value) {
  self->inverted = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QWindowSystemInterfacePrivate::WheelEvent, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWindowSystemInterfacePrivate_WheelEvent() {
  return new QMetaType(QMetaType::fromType<QWindowSystemInterfacePrivate::WheelEvent>());
}
