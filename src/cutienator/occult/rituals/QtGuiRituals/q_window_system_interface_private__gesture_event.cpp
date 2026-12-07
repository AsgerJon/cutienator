//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/qpa/qwindowsysteminterface_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if !defined(QT_NO_GESTURES)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpa/qwindowsysteminterface_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qpoint.h>

//  QWindowSystemInterfacePrivate::GestureEvent::GestureEvent(QWindow
//      *window, ulong time, Qt::NativeGestureType type, const
//      QPointingDevice *dev, int fingerCount, QPointF pos, QPointF
//      globalPos, qreal realValue, QPointF delta)
extern "C" Q_DECL_EXPORT
QWindowSystemInterfacePrivate::GestureEvent *ritual_ZN29QWindowSystemInterfacePrivate12GestureEventC1EP7QWindowmN2Qt17NativeGestureTypeEPK15QPointingDevicei7QPointFS8_dS8_(
    QWindow *window,
    ulong time,
    Qt::NativeGestureType type,
    const QPointingDevice *dev,
    int fingerCount,
    const QPointF *pos,
    const QPointF *globalPos,
    qreal realValue,
    const QPointF *delta) {
  return new QWindowSystemInterfacePrivate::GestureEvent(
      window,
      time,
      type,
      dev,
      fingerCount,
      *pos,
      *globalPos,
      realValue,
      *delta);
}

//  QWindowSystemInterfacePrivate::GestureEvent::~GestureEvent()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QWindowSystemInterfacePrivate12GestureEventD1Ev(
    QWindowSystemInterfacePrivate::GestureEvent *self) {
  delete self;
}

#endif  // !defined(QT_NO_GESTURES)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_GESTURES)

//  QWindowSystemInterfacePrivate::GestureEvent::GestureEvent(const
//      QWindowSystemInterfacePrivate::GestureEvent &other)
extern "C" Q_DECL_EXPORT
QWindowSystemInterfacePrivate::GestureEvent *ritual_ZN29QWindowSystemInterfacePrivate12GestureEventC1ERKS0_(
    const QWindowSystemInterfacePrivate::GestureEvent *other) {
  return new QWindowSystemInterfacePrivate::GestureEvent(*other);
}

//  reads the data member Qt::NativeGestureType
//      QWindowSystemInterfacePrivate::GestureEvent::type
extern "C" Q_DECL_EXPORT
Qt::NativeGestureType ritual_get_29QWindowSystemInterfacePrivate12GestureEvent4type(
    QWindowSystemInterfacePrivate::GestureEvent *self) {
  return self->type;
}

//  writes the data member Qt::NativeGestureType
//      QWindowSystemInterfacePrivate::GestureEvent::type
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate12GestureEvent4type(
    QWindowSystemInterfacePrivate::GestureEvent *self,
    Qt::NativeGestureType value) {
  self->type = value;
}

//  reads the data member QPointF
//      QWindowSystemInterfacePrivate::GestureEvent::pos
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_29QWindowSystemInterfacePrivate12GestureEvent3pos(
    QWindowSystemInterfacePrivate::GestureEvent *self) {
  return &self->pos;
}

//  writes the data member QPointF
//      QWindowSystemInterfacePrivate::GestureEvent::pos
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate12GestureEvent3pos(
    QWindowSystemInterfacePrivate::GestureEvent *self,
    const QPointF *value) {
  self->pos = *value;
}

//  reads the data member QPointF
//      QWindowSystemInterfacePrivate::GestureEvent::globalPos
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_29QWindowSystemInterfacePrivate12GestureEvent9globalPos(
    QWindowSystemInterfacePrivate::GestureEvent *self) {
  return &self->globalPos;
}

//  writes the data member QPointF
//      QWindowSystemInterfacePrivate::GestureEvent::globalPos
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate12GestureEvent9globalPos(
    QWindowSystemInterfacePrivate::GestureEvent *self,
    const QPointF *value) {
  self->globalPos = *value;
}

//  reads the data member QPointF
//      QWindowSystemInterfacePrivate::GestureEvent::delta
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_29QWindowSystemInterfacePrivate12GestureEvent5delta(
    QWindowSystemInterfacePrivate::GestureEvent *self) {
  return &self->delta;
}

//  writes the data member QPointF
//      QWindowSystemInterfacePrivate::GestureEvent::delta
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate12GestureEvent5delta(
    QWindowSystemInterfacePrivate::GestureEvent *self,
    const QPointF *value) {
  self->delta = *value;
}

//  reads the data member int
//      QWindowSystemInterfacePrivate::GestureEvent::fingerCount
extern "C" Q_DECL_EXPORT
int ritual_get_29QWindowSystemInterfacePrivate12GestureEvent11fingerCount(
    QWindowSystemInterfacePrivate::GestureEvent *self) {
  return self->fingerCount;
}

//  writes the data member int
//      QWindowSystemInterfacePrivate::GestureEvent::fingerCount
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate12GestureEvent11fingerCount(
    QWindowSystemInterfacePrivate::GestureEvent *self,
    int value) {
  self->fingerCount = value;
}

//  reads the data member qreal
//      QWindowSystemInterfacePrivate::GestureEvent::realValue
extern "C" Q_DECL_EXPORT
qreal ritual_get_29QWindowSystemInterfacePrivate12GestureEvent9realValue(
    QWindowSystemInterfacePrivate::GestureEvent *self) {
  return self->realValue;
}

//  writes the data member qreal
//      QWindowSystemInterfacePrivate::GestureEvent::realValue
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate12GestureEvent9realValue(
    QWindowSystemInterfacePrivate::GestureEvent *self,
    qreal value) {
  self->realValue = value;
}

//  reads the data member ulong
//      QWindowSystemInterfacePrivate::GestureEvent::sequenceId
extern "C" Q_DECL_EXPORT
ulong ritual_get_29QWindowSystemInterfacePrivate12GestureEvent10sequenceId(
    QWindowSystemInterfacePrivate::GestureEvent *self) {
  return self->sequenceId;
}

//  writes the data member ulong
//      QWindowSystemInterfacePrivate::GestureEvent::sequenceId
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate12GestureEvent10sequenceId(
    QWindowSystemInterfacePrivate::GestureEvent *self,
    ulong value) {
  self->sequenceId = value;
}

//  reads the data member quint64
//      QWindowSystemInterfacePrivate::GestureEvent::intValue
extern "C" Q_DECL_EXPORT
quint64 ritual_get_29QWindowSystemInterfacePrivate12GestureEvent8intValue(
    QWindowSystemInterfacePrivate::GestureEvent *self) {
  return self->intValue;
}

//  writes the data member quint64
//      QWindowSystemInterfacePrivate::GestureEvent::intValue
extern "C" Q_DECL_EXPORT
void ritual_set_29QWindowSystemInterfacePrivate12GestureEvent8intValue(
    QWindowSystemInterfacePrivate::GestureEvent *self,
    quint64 value) {
  self->intValue = value;
}

#endif  // !defined(QT_NO_GESTURES)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_GESTURES)

//  the QMetaType of QWindowSystemInterfacePrivate::GestureEvent, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWindowSystemInterfacePrivate_GestureEvent() {
  return new QMetaType(QMetaType::fromType<QWindowSystemInterfacePrivate::GestureEvent>());
}

#endif  // !defined(QT_NO_GESTURES)
