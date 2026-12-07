//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qscrollerproperties_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(scroller)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qscrollerproperties_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/QPointer>
#include <QtCore/QObject>
#include <QtCore/qmath.h>
#include <QtWidgets/qscrollerproperties.h>
#include <QtWidgets/private/qscrollerproperties_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/widgets/util/qscrollerproperties.cpp, line 118, as _ZNK26QScrollerPropertiesPrivateeqERKS_
inline bool QScrollerPropertiesPrivate::operator==(const QScrollerPropertiesPrivate &p) const
{
    bool same = true;
    same &= (mousePressEventDelay == p.mousePressEventDelay);
    same &= (dragStartDistance == p.dragStartDistance);
    same &= (dragVelocitySmoothingFactor == p.dragVelocitySmoothingFactor);
    same &= (axisLockThreshold == p.axisLockThreshold);
    same &= (scrollingCurve == p.scrollingCurve);
    same &= (decelerationFactor == p.decelerationFactor);
    same &= (minimumVelocity == p.minimumVelocity);
    same &= (maximumVelocity == p.maximumVelocity);
    same &= (maximumClickThroughVelocity == p.maximumClickThroughVelocity);
    same &= (acceleratingFlickMaximumTime == p.acceleratingFlickMaximumTime);
    same &= (acceleratingFlickSpeedupFactor == p.acceleratingFlickSpeedupFactor);
    same &= (snapPositionRatio == p.snapPositionRatio);
    same &= (snapTime == p.snapTime);
    same &= (overshootDragResistanceFactor == p.overshootDragResistanceFactor);
    same &= (overshootDragDistanceFactor == p.overshootDragDistanceFactor);
    same &= (overshootScrollDistanceFactor == p.overshootScrollDistanceFactor);
    same &= (overshootScrollTime == p.overshootScrollTime);
    same &= (hOvershootPolicy == p.hOvershootPolicy);
    same &= (vOvershootPolicy == p.vOvershootPolicy);
    same &= (frameRate == p.frameRate);
    return same;
}
//  -----------------------------------------------------------------------

//  bool QScrollerPropertiesPrivate::operator==(const
//      QScrollerPropertiesPrivate &a0) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK26QScrollerPropertiesPrivateeqERKS_(
    const QScrollerPropertiesPrivate *self,
    const QScrollerPropertiesPrivate *a0) {
  return self->operator==(*a0);
}

//  QScrollerPropertiesPrivate::~QScrollerPropertiesPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QScrollerPropertiesPrivateD1Ev(
    QScrollerPropertiesPrivate *self) {
  delete self;
}

#endif  // QT_CONFIG(scroller)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(scroller)
#include <QtCore/qeasingcurve.h>

//  QScrollerPropertiesPrivate::QScrollerPropertiesPrivate()
extern "C" Q_DECL_EXPORT
QScrollerPropertiesPrivate *ritual_ZN26QScrollerPropertiesPrivateC1Ev() {
  return new QScrollerPropertiesPrivate();
}

//  QScrollerPropertiesPrivate::QScrollerPropertiesPrivate(const
//      QScrollerPropertiesPrivate &other)
extern "C" Q_DECL_EXPORT
QScrollerPropertiesPrivate *ritual_ZN26QScrollerPropertiesPrivateC1ERKS_(
    const QScrollerPropertiesPrivate *other) {
  return new QScrollerPropertiesPrivate(*other);
}

//  reads the data member qreal
//      QScrollerPropertiesPrivate::mousePressEventDelay
extern "C" Q_DECL_EXPORT
qreal ritual_get_26QScrollerPropertiesPrivate20mousePressEventDelay(
    QScrollerPropertiesPrivate *self) {
  return self->mousePressEventDelay;
}

//  writes the data member qreal
//      QScrollerPropertiesPrivate::mousePressEventDelay
extern "C" Q_DECL_EXPORT
void ritual_set_26QScrollerPropertiesPrivate20mousePressEventDelay(
    QScrollerPropertiesPrivate *self,
    qreal value) {
  self->mousePressEventDelay = value;
}

//  reads the data member qreal QScrollerPropertiesPrivate::dragStartDistance
extern "C" Q_DECL_EXPORT
qreal ritual_get_26QScrollerPropertiesPrivate17dragStartDistance(
    QScrollerPropertiesPrivate *self) {
  return self->dragStartDistance;
}

//  writes the data member qreal
//      QScrollerPropertiesPrivate::dragStartDistance
extern "C" Q_DECL_EXPORT
void ritual_set_26QScrollerPropertiesPrivate17dragStartDistance(
    QScrollerPropertiesPrivate *self,
    qreal value) {
  self->dragStartDistance = value;
}

//  reads the data member qreal
//      QScrollerPropertiesPrivate::dragVelocitySmoothingFactor
extern "C" Q_DECL_EXPORT
qreal ritual_get_26QScrollerPropertiesPrivate27dragVelocitySmoothingFactor(
    QScrollerPropertiesPrivate *self) {
  return self->dragVelocitySmoothingFactor;
}

//  writes the data member qreal
//      QScrollerPropertiesPrivate::dragVelocitySmoothingFactor
extern "C" Q_DECL_EXPORT
void ritual_set_26QScrollerPropertiesPrivate27dragVelocitySmoothingFactor(
    QScrollerPropertiesPrivate *self,
    qreal value) {
  self->dragVelocitySmoothingFactor = value;
}

//  reads the data member qreal QScrollerPropertiesPrivate::axisLockThreshold
extern "C" Q_DECL_EXPORT
qreal ritual_get_26QScrollerPropertiesPrivate17axisLockThreshold(
    QScrollerPropertiesPrivate *self) {
  return self->axisLockThreshold;
}

//  writes the data member qreal
//      QScrollerPropertiesPrivate::axisLockThreshold
extern "C" Q_DECL_EXPORT
void ritual_set_26QScrollerPropertiesPrivate17axisLockThreshold(
    QScrollerPropertiesPrivate *self,
    qreal value) {
  self->axisLockThreshold = value;
}

//  reads the data member QEasingCurve
//      QScrollerPropertiesPrivate::scrollingCurve
extern "C" Q_DECL_EXPORT
QEasingCurve *ritual_get_26QScrollerPropertiesPrivate14scrollingCurve(
    QScrollerPropertiesPrivate *self) {
  return &self->scrollingCurve;
}

//  writes the data member QEasingCurve
//      QScrollerPropertiesPrivate::scrollingCurve
extern "C" Q_DECL_EXPORT
void ritual_set_26QScrollerPropertiesPrivate14scrollingCurve(
    QScrollerPropertiesPrivate *self,
    const QEasingCurve *value) {
  self->scrollingCurve = *value;
}

//  reads the data member qreal
//      QScrollerPropertiesPrivate::decelerationFactor
extern "C" Q_DECL_EXPORT
qreal ritual_get_26QScrollerPropertiesPrivate18decelerationFactor(
    QScrollerPropertiesPrivate *self) {
  return self->decelerationFactor;
}

//  writes the data member qreal
//      QScrollerPropertiesPrivate::decelerationFactor
extern "C" Q_DECL_EXPORT
void ritual_set_26QScrollerPropertiesPrivate18decelerationFactor(
    QScrollerPropertiesPrivate *self,
    qreal value) {
  self->decelerationFactor = value;
}

//  reads the data member qreal QScrollerPropertiesPrivate::minimumVelocity
extern "C" Q_DECL_EXPORT
qreal ritual_get_26QScrollerPropertiesPrivate15minimumVelocity(
    QScrollerPropertiesPrivate *self) {
  return self->minimumVelocity;
}

//  writes the data member qreal QScrollerPropertiesPrivate::minimumVelocity
extern "C" Q_DECL_EXPORT
void ritual_set_26QScrollerPropertiesPrivate15minimumVelocity(
    QScrollerPropertiesPrivate *self,
    qreal value) {
  self->minimumVelocity = value;
}

//  reads the data member qreal QScrollerPropertiesPrivate::maximumVelocity
extern "C" Q_DECL_EXPORT
qreal ritual_get_26QScrollerPropertiesPrivate15maximumVelocity(
    QScrollerPropertiesPrivate *self) {
  return self->maximumVelocity;
}

//  writes the data member qreal QScrollerPropertiesPrivate::maximumVelocity
extern "C" Q_DECL_EXPORT
void ritual_set_26QScrollerPropertiesPrivate15maximumVelocity(
    QScrollerPropertiesPrivate *self,
    qreal value) {
  self->maximumVelocity = value;
}

//  reads the data member qreal
//      QScrollerPropertiesPrivate::maximumClickThroughVelocity
extern "C" Q_DECL_EXPORT
qreal ritual_get_26QScrollerPropertiesPrivate27maximumClickThroughVelocity(
    QScrollerPropertiesPrivate *self) {
  return self->maximumClickThroughVelocity;
}

//  writes the data member qreal
//      QScrollerPropertiesPrivate::maximumClickThroughVelocity
extern "C" Q_DECL_EXPORT
void ritual_set_26QScrollerPropertiesPrivate27maximumClickThroughVelocity(
    QScrollerPropertiesPrivate *self,
    qreal value) {
  self->maximumClickThroughVelocity = value;
}

//  reads the data member qreal
//      QScrollerPropertiesPrivate::acceleratingFlickMaximumTime
extern "C" Q_DECL_EXPORT
qreal ritual_get_26QScrollerPropertiesPrivate28acceleratingFlickMaximumTime(
    QScrollerPropertiesPrivate *self) {
  return self->acceleratingFlickMaximumTime;
}

//  writes the data member qreal
//      QScrollerPropertiesPrivate::acceleratingFlickMaximumTime
extern "C" Q_DECL_EXPORT
void ritual_set_26QScrollerPropertiesPrivate28acceleratingFlickMaximumTime(
    QScrollerPropertiesPrivate *self,
    qreal value) {
  self->acceleratingFlickMaximumTime = value;
}

//  reads the data member qreal
//      QScrollerPropertiesPrivate::acceleratingFlickSpeedupFactor
extern "C" Q_DECL_EXPORT
qreal ritual_get_26QScrollerPropertiesPrivate30acceleratingFlickSpeedupFactor(
    QScrollerPropertiesPrivate *self) {
  return self->acceleratingFlickSpeedupFactor;
}

//  writes the data member qreal
//      QScrollerPropertiesPrivate::acceleratingFlickSpeedupFactor
extern "C" Q_DECL_EXPORT
void ritual_set_26QScrollerPropertiesPrivate30acceleratingFlickSpeedupFactor(
    QScrollerPropertiesPrivate *self,
    qreal value) {
  self->acceleratingFlickSpeedupFactor = value;
}

//  reads the data member qreal QScrollerPropertiesPrivate::snapPositionRatio
extern "C" Q_DECL_EXPORT
qreal ritual_get_26QScrollerPropertiesPrivate17snapPositionRatio(
    QScrollerPropertiesPrivate *self) {
  return self->snapPositionRatio;
}

//  writes the data member qreal
//      QScrollerPropertiesPrivate::snapPositionRatio
extern "C" Q_DECL_EXPORT
void ritual_set_26QScrollerPropertiesPrivate17snapPositionRatio(
    QScrollerPropertiesPrivate *self,
    qreal value) {
  self->snapPositionRatio = value;
}

//  reads the data member qreal QScrollerPropertiesPrivate::snapTime
extern "C" Q_DECL_EXPORT
qreal ritual_get_26QScrollerPropertiesPrivate8snapTime(
    QScrollerPropertiesPrivate *self) {
  return self->snapTime;
}

//  writes the data member qreal QScrollerPropertiesPrivate::snapTime
extern "C" Q_DECL_EXPORT
void ritual_set_26QScrollerPropertiesPrivate8snapTime(
    QScrollerPropertiesPrivate *self,
    qreal value) {
  self->snapTime = value;
}

//  reads the data member qreal
//      QScrollerPropertiesPrivate::overshootDragResistanceFactor
extern "C" Q_DECL_EXPORT
qreal ritual_get_26QScrollerPropertiesPrivate29overshootDragResistanceFactor(
    QScrollerPropertiesPrivate *self) {
  return self->overshootDragResistanceFactor;
}

//  writes the data member qreal
//      QScrollerPropertiesPrivate::overshootDragResistanceFactor
extern "C" Q_DECL_EXPORT
void ritual_set_26QScrollerPropertiesPrivate29overshootDragResistanceFactor(
    QScrollerPropertiesPrivate *self,
    qreal value) {
  self->overshootDragResistanceFactor = value;
}

//  reads the data member qreal
//      QScrollerPropertiesPrivate::overshootDragDistanceFactor
extern "C" Q_DECL_EXPORT
qreal ritual_get_26QScrollerPropertiesPrivate27overshootDragDistanceFactor(
    QScrollerPropertiesPrivate *self) {
  return self->overshootDragDistanceFactor;
}

//  writes the data member qreal
//      QScrollerPropertiesPrivate::overshootDragDistanceFactor
extern "C" Q_DECL_EXPORT
void ritual_set_26QScrollerPropertiesPrivate27overshootDragDistanceFactor(
    QScrollerPropertiesPrivate *self,
    qreal value) {
  self->overshootDragDistanceFactor = value;
}

//  reads the data member qreal
//      QScrollerPropertiesPrivate::overshootScrollDistanceFactor
extern "C" Q_DECL_EXPORT
qreal ritual_get_26QScrollerPropertiesPrivate29overshootScrollDistanceFactor(
    QScrollerPropertiesPrivate *self) {
  return self->overshootScrollDistanceFactor;
}

//  writes the data member qreal
//      QScrollerPropertiesPrivate::overshootScrollDistanceFactor
extern "C" Q_DECL_EXPORT
void ritual_set_26QScrollerPropertiesPrivate29overshootScrollDistanceFactor(
    QScrollerPropertiesPrivate *self,
    qreal value) {
  self->overshootScrollDistanceFactor = value;
}

//  reads the data member qreal
//      QScrollerPropertiesPrivate::overshootScrollTime
extern "C" Q_DECL_EXPORT
qreal ritual_get_26QScrollerPropertiesPrivate19overshootScrollTime(
    QScrollerPropertiesPrivate *self) {
  return self->overshootScrollTime;
}

//  writes the data member qreal
//      QScrollerPropertiesPrivate::overshootScrollTime
extern "C" Q_DECL_EXPORT
void ritual_set_26QScrollerPropertiesPrivate19overshootScrollTime(
    QScrollerPropertiesPrivate *self,
    qreal value) {
  self->overshootScrollTime = value;
}

//  reads the data member QScrollerProperties::OvershootPolicy
//      QScrollerPropertiesPrivate::hOvershootPolicy
extern "C" Q_DECL_EXPORT
QScrollerProperties::OvershootPolicy ritual_get_26QScrollerPropertiesPrivate16hOvershootPolicy(
    QScrollerPropertiesPrivate *self) {
  return self->hOvershootPolicy;
}

//  writes the data member QScrollerProperties::OvershootPolicy
//      QScrollerPropertiesPrivate::hOvershootPolicy
extern "C" Q_DECL_EXPORT
void ritual_set_26QScrollerPropertiesPrivate16hOvershootPolicy(
    QScrollerPropertiesPrivate *self,
    QScrollerProperties::OvershootPolicy value) {
  self->hOvershootPolicy = value;
}

//  reads the data member QScrollerProperties::OvershootPolicy
//      QScrollerPropertiesPrivate::vOvershootPolicy
extern "C" Q_DECL_EXPORT
QScrollerProperties::OvershootPolicy ritual_get_26QScrollerPropertiesPrivate16vOvershootPolicy(
    QScrollerPropertiesPrivate *self) {
  return self->vOvershootPolicy;
}

//  writes the data member QScrollerProperties::OvershootPolicy
//      QScrollerPropertiesPrivate::vOvershootPolicy
extern "C" Q_DECL_EXPORT
void ritual_set_26QScrollerPropertiesPrivate16vOvershootPolicy(
    QScrollerPropertiesPrivate *self,
    QScrollerProperties::OvershootPolicy value) {
  self->vOvershootPolicy = value;
}

//  reads the data member QScrollerProperties::FrameRates
//      QScrollerPropertiesPrivate::frameRate
extern "C" Q_DECL_EXPORT
QScrollerProperties::FrameRates ritual_get_26QScrollerPropertiesPrivate9frameRate(
    QScrollerPropertiesPrivate *self) {
  return self->frameRate;
}

//  writes the data member QScrollerProperties::FrameRates
//      QScrollerPropertiesPrivate::frameRate
extern "C" Q_DECL_EXPORT
void ritual_set_26QScrollerPropertiesPrivate9frameRate(
    QScrollerPropertiesPrivate *self,
    QScrollerProperties::FrameRates value) {
  self->frameRate = value;
}

#endif  // QT_CONFIG(scroller)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(scroller)

//  the QMetaType of QScrollerPropertiesPrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QScrollerPropertiesPrivate() {
  return new QMetaType(QMetaType::fromType<QScrollerPropertiesPrivate>());
}

#endif  // QT_CONFIG(scroller)
