//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qscroller_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(scroller)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qscroller_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QScrollerPrivate::ScrollSegment::~ScrollSegment()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QScrollerPrivate13ScrollSegmentD1Ev(
    QScrollerPrivate::ScrollSegment *self) {
  delete self;
}

#endif  // QT_CONFIG(scroller)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(scroller)
#include <QtCore/qeasingcurve.h>

//  QScrollerPrivate::ScrollSegment::ScrollSegment()
extern "C" Q_DECL_EXPORT
QScrollerPrivate::ScrollSegment *ritual_ZN16QScrollerPrivate13ScrollSegmentC1Ev() {
  return new QScrollerPrivate::ScrollSegment();
}

//  QScrollerPrivate::ScrollSegment::ScrollSegment(const
//      QScrollerPrivate::ScrollSegment &other)
extern "C" Q_DECL_EXPORT
QScrollerPrivate::ScrollSegment *ritual_ZN16QScrollerPrivate13ScrollSegmentC1ERKS0_(
    const QScrollerPrivate::ScrollSegment *other) {
  return new QScrollerPrivate::ScrollSegment(*other);
}

//  reads the data member qint64 QScrollerPrivate::ScrollSegment::startTime
extern "C" Q_DECL_EXPORT
qint64 ritual_get_16QScrollerPrivate13ScrollSegment9startTime(
    QScrollerPrivate::ScrollSegment *self) {
  return self->startTime;
}

//  writes the data member qint64 QScrollerPrivate::ScrollSegment::startTime
extern "C" Q_DECL_EXPORT
void ritual_set_16QScrollerPrivate13ScrollSegment9startTime(
    QScrollerPrivate::ScrollSegment *self,
    qint64 value) {
  self->startTime = value;
}

//  reads the data member qint64 QScrollerPrivate::ScrollSegment::deltaTime
extern "C" Q_DECL_EXPORT
qint64 ritual_get_16QScrollerPrivate13ScrollSegment9deltaTime(
    QScrollerPrivate::ScrollSegment *self) {
  return self->deltaTime;
}

//  writes the data member qint64 QScrollerPrivate::ScrollSegment::deltaTime
extern "C" Q_DECL_EXPORT
void ritual_set_16QScrollerPrivate13ScrollSegment9deltaTime(
    QScrollerPrivate::ScrollSegment *self,
    qint64 value) {
  self->deltaTime = value;
}

//  reads the data member qreal QScrollerPrivate::ScrollSegment::startPos
extern "C" Q_DECL_EXPORT
qreal ritual_get_16QScrollerPrivate13ScrollSegment8startPos(
    QScrollerPrivate::ScrollSegment *self) {
  return self->startPos;
}

//  writes the data member qreal QScrollerPrivate::ScrollSegment::startPos
extern "C" Q_DECL_EXPORT
void ritual_set_16QScrollerPrivate13ScrollSegment8startPos(
    QScrollerPrivate::ScrollSegment *self,
    qreal value) {
  self->startPos = value;
}

//  reads the data member qreal QScrollerPrivate::ScrollSegment::deltaPos
extern "C" Q_DECL_EXPORT
qreal ritual_get_16QScrollerPrivate13ScrollSegment8deltaPos(
    QScrollerPrivate::ScrollSegment *self) {
  return self->deltaPos;
}

//  writes the data member qreal QScrollerPrivate::ScrollSegment::deltaPos
extern "C" Q_DECL_EXPORT
void ritual_set_16QScrollerPrivate13ScrollSegment8deltaPos(
    QScrollerPrivate::ScrollSegment *self,
    qreal value) {
  self->deltaPos = value;
}

//  reads the data member QEasingCurve QScrollerPrivate::ScrollSegment::curve
extern "C" Q_DECL_EXPORT
QEasingCurve *ritual_get_16QScrollerPrivate13ScrollSegment5curve(
    QScrollerPrivate::ScrollSegment *self) {
  return &self->curve;
}

//  writes the data member QEasingCurve
//      QScrollerPrivate::ScrollSegment::curve
extern "C" Q_DECL_EXPORT
void ritual_set_16QScrollerPrivate13ScrollSegment5curve(
    QScrollerPrivate::ScrollSegment *self,
    const QEasingCurve *value) {
  self->curve = *value;
}

//  reads the data member qreal QScrollerPrivate::ScrollSegment::stopProgress
extern "C" Q_DECL_EXPORT
qreal ritual_get_16QScrollerPrivate13ScrollSegment12stopProgress(
    QScrollerPrivate::ScrollSegment *self) {
  return self->stopProgress;
}

//  writes the data member qreal
//      QScrollerPrivate::ScrollSegment::stopProgress
extern "C" Q_DECL_EXPORT
void ritual_set_16QScrollerPrivate13ScrollSegment12stopProgress(
    QScrollerPrivate::ScrollSegment *self,
    qreal value) {
  self->stopProgress = value;
}

//  reads the data member qreal QScrollerPrivate::ScrollSegment::stopPos
extern "C" Q_DECL_EXPORT
qreal ritual_get_16QScrollerPrivate13ScrollSegment7stopPos(
    QScrollerPrivate::ScrollSegment *self) {
  return self->stopPos;
}

//  writes the data member qreal QScrollerPrivate::ScrollSegment::stopPos
extern "C" Q_DECL_EXPORT
void ritual_set_16QScrollerPrivate13ScrollSegment7stopPos(
    QScrollerPrivate::ScrollSegment *self,
    qreal value) {
  self->stopPos = value;
}

//  reads the data member ScrollType QScrollerPrivate::ScrollSegment::type
extern "C" Q_DECL_EXPORT
QScrollerPrivate::ScrollType ritual_get_16QScrollerPrivate13ScrollSegment4type(
    QScrollerPrivate::ScrollSegment *self) {
  return self->type;
}

//  writes the data member ScrollType QScrollerPrivate::ScrollSegment::type
extern "C" Q_DECL_EXPORT
void ritual_set_16QScrollerPrivate13ScrollSegment4type(
    QScrollerPrivate::ScrollSegment *self,
    QScrollerPrivate::ScrollType value) {
  self->type = value;
}

#endif  // QT_CONFIG(scroller)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(scroller)

//  the QMetaType of QScrollerPrivate::ScrollSegment, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QScrollerPrivate_ScrollSegment() {
  return new QMetaType(QMetaType::fromType<QScrollerPrivate::ScrollSegment>());
}

#endif  // QT_CONFIG(scroller)
