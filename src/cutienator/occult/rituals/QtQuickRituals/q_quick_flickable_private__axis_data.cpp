//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickflickable_p_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickflickable_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquicktimeline_p_p.h>
#include <QtCore/QDebug>
#include <QtCore/QMutex>
#include <QtCore/QThread>
#include <QtCore/QWaitCondition>
#include <QtCore/QEvent>
#include <QtCore/QCoreApplication>
#include <QtCore/QEasingCurve>
#include <QtCore/QTime>
#include <QtCore/private/qnumeric_p.h>
#include <QtCore/QHash>
#include <algorithm>
#include <QtQuick/private/qquickflickable_p.h>
#include <QtQuick/private/qquickflickable_p_p.h>
#include <QtQuick/private/qquickflickablebehavior_p.h>
#include <QtQuick/qquickwindow.h>
#include <QtQuick/private/qquickwindow_p.h>
#include <QtQuick/private/qquickmousearea_p.h>
#if QT_CONFIG(quick_draganddrop)
#include <QtQuick/private/qquickdrag_p.h>
#endif
#include <QtQuick/private/qquickpointerhandler_p.h>
#include <QtQuick/private/qquicktransition_p.h>
#include <QtQml/private/qqmlglobal_p.h>
#include <QtQml/qqmlinfo.h>
#include <QtGui/qevent.h>
#include <QtGui/qguiapplication.h>
#include <QtGui/private/qguiapplication_p.h>
#include <QtGui/private/qeventpoint_p.h>
#include <QtGui/qstylehints.h>
#include <QtGui/qaccessible.h>
#include <QtCore/qmath.h>
#include <QtGui/qpa/qplatformtheme.h>
#include <math.h>
#include <cmath>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quick/util/qquicktimeline.cpp, line 894, as _ZN20QQuickTimeLineObjectD2Ev
inline QQuickTimeLineObject::~QQuickTimeLineObject()
{
    if (_t) {
        _t->remove(this);
        _t = nullptr;
    }
}

//  from ../qtdeclarative/src/quick/items/qquickflickable.cpp, line 203, as _ZN22QQuickFlickablePrivate8AxisDataD1Ev
inline QQuickFlickablePrivate::AxisData::~AxisData()
{
    delete transitionToBounds;
}

//  from ../qtdeclarative/src/quick/items/qquickflickable.cpp, line 299, as _ZN22QQuickFlickablePrivate8AxisData17addVelocitySampleEdd
inline void QQuickFlickablePrivate::AxisData::addVelocitySample(qreal v, qreal maxVelocity)
{
    if (v > maxVelocity)
        v = maxVelocity;
    else if (v < -maxVelocity)
        v = -maxVelocity;
    velocityBuffer.append(v);
    if (velocityBuffer.count() > QML_FLICK_SAMPLEBUFFER)
        velocityBuffer.remove(0);
}

//  from ../qtdeclarative/src/quick/items/qquickflickable.cpp, line 310, as _ZN22QQuickFlickablePrivate8AxisData14updateVelocityEv
inline void QQuickFlickablePrivate::AxisData::updateVelocity()
{
    velocity = 0;
    if (velocityBuffer.count() > QML_FLICK_DISCARDSAMPLES) {
        int count = velocityBuffer.count()-QML_FLICK_DISCARDSAMPLES;
        for (int i = 0; i < count; ++i) {
            qreal v = velocityBuffer.at(i);
            velocity += v;
        }
        velocity /= count;
    }
}
//  -----------------------------------------------------------------------

//  QQuickFlickablePrivate::AxisData::~AxisData()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickFlickablePrivate8AxisDataD1Ev(
    QQuickFlickablePrivate::AxisData *self) {
  delete self;
}

//  void QQuickFlickablePrivate::AxisData::reset()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickFlickablePrivate8AxisData5resetEv(
    QQuickFlickablePrivate::AxisData *self) {
  self->reset();
}

//  void QQuickFlickablePrivate::AxisData::markExtentsDirty()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickFlickablePrivate8AxisData16markExtentsDirtyEv(
    QQuickFlickablePrivate::AxisData *self) {
  self->markExtentsDirty();
}

//  void QQuickFlickablePrivate::AxisData::resetTransitionTo()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickFlickablePrivate8AxisData17resetTransitionToEv(
    QQuickFlickablePrivate::AxisData *self) {
  self->resetTransitionTo();
}

//  void QQuickFlickablePrivate::AxisData::addVelocitySample(qreal v, qreal
//      maxVelocity)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickFlickablePrivate8AxisData17addVelocitySampleEdd(
    QQuickFlickablePrivate::AxisData *self,
    qreal v,
    qreal maxVelocity) {
  self->addVelocitySample(v, maxVelocity);
}

//  void QQuickFlickablePrivate::AxisData::updateVelocity()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickFlickablePrivate8AxisData14updateVelocityEv(
    QQuickFlickablePrivate::AxisData *self) {
  self->updateVelocity();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qelapsedtimer.h>

//  reads the data member QQuickFlickableReboundTransition *
//      QQuickFlickablePrivate::AxisData::transitionToBounds
extern "C" Q_DECL_EXPORT
QQuickFlickableReboundTransition *ritual_get_22QQuickFlickablePrivate8AxisData18transitionToBounds(
    QQuickFlickablePrivate::AxisData *self) {
  return self->transitionToBounds;
}

//  writes the data member QQuickFlickableReboundTransition *
//      QQuickFlickablePrivate::AxisData::transitionToBounds
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickFlickablePrivate8AxisData18transitionToBounds(
    QQuickFlickablePrivate::AxisData *self,
    QQuickFlickableReboundTransition *value) {
  self->transitionToBounds = value;
}

//  reads the data member qreal QQuickFlickablePrivate::AxisData::viewSize
extern "C" Q_DECL_EXPORT
qreal ritual_get_22QQuickFlickablePrivate8AxisData8viewSize(
    QQuickFlickablePrivate::AxisData *self) {
  return self->viewSize;
}

//  writes the data member qreal QQuickFlickablePrivate::AxisData::viewSize
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickFlickablePrivate8AxisData8viewSize(
    QQuickFlickablePrivate::AxisData *self,
    qreal value) {
  self->viewSize = value;
}

//  reads the data member qreal QQuickFlickablePrivate::AxisData::pressPos
extern "C" Q_DECL_EXPORT
qreal ritual_get_22QQuickFlickablePrivate8AxisData8pressPos(
    QQuickFlickablePrivate::AxisData *self) {
  return self->pressPos;
}

//  writes the data member qreal QQuickFlickablePrivate::AxisData::pressPos
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickFlickablePrivate8AxisData8pressPos(
    QQuickFlickablePrivate::AxisData *self,
    qreal value) {
  self->pressPos = value;
}

//  reads the data member qreal QQuickFlickablePrivate::AxisData::lastPos
extern "C" Q_DECL_EXPORT
qreal ritual_get_22QQuickFlickablePrivate8AxisData7lastPos(
    QQuickFlickablePrivate::AxisData *self) {
  return self->lastPos;
}

//  writes the data member qreal QQuickFlickablePrivate::AxisData::lastPos
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickFlickablePrivate8AxisData7lastPos(
    QQuickFlickablePrivate::AxisData *self,
    qreal value) {
  self->lastPos = value;
}

//  reads the data member qreal
//      QQuickFlickablePrivate::AxisData::dragStartOffset
extern "C" Q_DECL_EXPORT
qreal ritual_get_22QQuickFlickablePrivate8AxisData15dragStartOffset(
    QQuickFlickablePrivate::AxisData *self) {
  return self->dragStartOffset;
}

//  writes the data member qreal
//      QQuickFlickablePrivate::AxisData::dragStartOffset
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickFlickablePrivate8AxisData15dragStartOffset(
    QQuickFlickablePrivate::AxisData *self,
    qreal value) {
  self->dragStartOffset = value;
}

//  reads the data member qreal
//      QQuickFlickablePrivate::AxisData::dragMinBound
extern "C" Q_DECL_EXPORT
qreal ritual_get_22QQuickFlickablePrivate8AxisData12dragMinBound(
    QQuickFlickablePrivate::AxisData *self) {
  return self->dragMinBound;
}

//  writes the data member qreal
//      QQuickFlickablePrivate::AxisData::dragMinBound
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickFlickablePrivate8AxisData12dragMinBound(
    QQuickFlickablePrivate::AxisData *self,
    qreal value) {
  self->dragMinBound = value;
}

//  reads the data member qreal
//      QQuickFlickablePrivate::AxisData::dragMaxBound
extern "C" Q_DECL_EXPORT
qreal ritual_get_22QQuickFlickablePrivate8AxisData12dragMaxBound(
    QQuickFlickablePrivate::AxisData *self) {
  return self->dragMaxBound;
}

//  writes the data member qreal
//      QQuickFlickablePrivate::AxisData::dragMaxBound
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickFlickablePrivate8AxisData12dragMaxBound(
    QQuickFlickablePrivate::AxisData *self,
    qreal value) {
  self->dragMaxBound = value;
}

//  reads the data member qreal
//      QQuickFlickablePrivate::AxisData::previousDragDelta
extern "C" Q_DECL_EXPORT
qreal ritual_get_22QQuickFlickablePrivate8AxisData17previousDragDelta(
    QQuickFlickablePrivate::AxisData *self) {
  return self->previousDragDelta;
}

//  writes the data member qreal
//      QQuickFlickablePrivate::AxisData::previousDragDelta
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickFlickablePrivate8AxisData17previousDragDelta(
    QQuickFlickablePrivate::AxisData *self,
    qreal value) {
  self->previousDragDelta = value;
}

//  reads the data member qreal QQuickFlickablePrivate::AxisData::velocity
extern "C" Q_DECL_EXPORT
qreal ritual_get_22QQuickFlickablePrivate8AxisData8velocity(
    QQuickFlickablePrivate::AxisData *self) {
  return self->velocity;
}

//  writes the data member qreal QQuickFlickablePrivate::AxisData::velocity
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickFlickablePrivate8AxisData8velocity(
    QQuickFlickablePrivate::AxisData *self,
    qreal value) {
  self->velocity = value;
}

//  reads the data member qreal QQuickFlickablePrivate::AxisData::flickTarget
extern "C" Q_DECL_EXPORT
qreal ritual_get_22QQuickFlickablePrivate8AxisData11flickTarget(
    QQuickFlickablePrivate::AxisData *self) {
  return self->flickTarget;
}

//  writes the data member qreal
//      QQuickFlickablePrivate::AxisData::flickTarget
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickFlickablePrivate8AxisData11flickTarget(
    QQuickFlickablePrivate::AxisData *self,
    qreal value) {
  self->flickTarget = value;
}

//  reads the data member qreal QQuickFlickablePrivate::AxisData::startMargin
extern "C" Q_DECL_EXPORT
qreal ritual_get_22QQuickFlickablePrivate8AxisData11startMargin(
    QQuickFlickablePrivate::AxisData *self) {
  return self->startMargin;
}

//  writes the data member qreal
//      QQuickFlickablePrivate::AxisData::startMargin
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickFlickablePrivate8AxisData11startMargin(
    QQuickFlickablePrivate::AxisData *self,
    qreal value) {
  self->startMargin = value;
}

//  reads the data member qreal QQuickFlickablePrivate::AxisData::endMargin
extern "C" Q_DECL_EXPORT
qreal ritual_get_22QQuickFlickablePrivate8AxisData9endMargin(
    QQuickFlickablePrivate::AxisData *self) {
  return self->endMargin;
}

//  writes the data member qreal QQuickFlickablePrivate::AxisData::endMargin
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickFlickablePrivate8AxisData9endMargin(
    QQuickFlickablePrivate::AxisData *self,
    qreal value) {
  self->endMargin = value;
}

//  reads the data member qreal QQuickFlickablePrivate::AxisData::origin
extern "C" Q_DECL_EXPORT
qreal ritual_get_22QQuickFlickablePrivate8AxisData6origin(
    QQuickFlickablePrivate::AxisData *self) {
  return self->origin;
}

//  writes the data member qreal QQuickFlickablePrivate::AxisData::origin
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickFlickablePrivate8AxisData6origin(
    QQuickFlickablePrivate::AxisData *self,
    qreal value) {
  self->origin = value;
}

//  reads the data member qreal QQuickFlickablePrivate::AxisData::overshoot
extern "C" Q_DECL_EXPORT
qreal ritual_get_22QQuickFlickablePrivate8AxisData9overshoot(
    QQuickFlickablePrivate::AxisData *self) {
  return self->overshoot;
}

//  writes the data member qreal QQuickFlickablePrivate::AxisData::overshoot
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickFlickablePrivate8AxisData9overshoot(
    QQuickFlickablePrivate::AxisData *self,
    qreal value) {
  self->overshoot = value;
}

//  reads the data member qreal
//      QQuickFlickablePrivate::AxisData::transitionTo
extern "C" Q_DECL_EXPORT
qreal ritual_get_22QQuickFlickablePrivate8AxisData12transitionTo(
    QQuickFlickablePrivate::AxisData *self) {
  return self->transitionTo;
}

//  writes the data member qreal
//      QQuickFlickablePrivate::AxisData::transitionTo
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickFlickablePrivate8AxisData12transitionTo(
    QQuickFlickablePrivate::AxisData *self,
    qreal value) {
  self->transitionTo = value;
}

//  reads the data member qreal
//      QQuickFlickablePrivate::AxisData::continuousFlickVelocity
extern "C" Q_DECL_EXPORT
qreal ritual_get_22QQuickFlickablePrivate8AxisData23continuousFlickVelocity(
    QQuickFlickablePrivate::AxisData *self) {
  return self->continuousFlickVelocity;
}

//  writes the data member qreal
//      QQuickFlickablePrivate::AxisData::continuousFlickVelocity
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickFlickablePrivate8AxisData23continuousFlickVelocity(
    QQuickFlickablePrivate::AxisData *self,
    qreal value) {
  self->continuousFlickVelocity = value;
}

//  reads the data member QElapsedTimer
//      QQuickFlickablePrivate::AxisData::velocityTime
extern "C" Q_DECL_EXPORT
QElapsedTimer *ritual_get_22QQuickFlickablePrivate8AxisData12velocityTime(
    QQuickFlickablePrivate::AxisData *self) {
  return &self->velocityTime;
}

//  writes the data member QElapsedTimer
//      QQuickFlickablePrivate::AxisData::velocityTime
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickFlickablePrivate8AxisData12velocityTime(
    QQuickFlickablePrivate::AxisData *self,
    const QElapsedTimer *value) {
  self->velocityTime = *value;
}

//  reads the data member int QQuickFlickablePrivate::AxisData::vTime
extern "C" Q_DECL_EXPORT
int ritual_get_22QQuickFlickablePrivate8AxisData5vTime(
    QQuickFlickablePrivate::AxisData *self) {
  return self->vTime;
}

//  writes the data member int QQuickFlickablePrivate::AxisData::vTime
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickFlickablePrivate8AxisData5vTime(
    QQuickFlickablePrivate::AxisData *self,
    int value) {
  self->vTime = value;
}

//  reads the data member QQuickFlickablePrivate::Velocity
//      QQuickFlickablePrivate::AxisData::smoothVelocity
extern "C" Q_DECL_EXPORT
QQuickFlickablePrivate::Velocity *ritual_get_22QQuickFlickablePrivate8AxisData14smoothVelocity(
    QQuickFlickablePrivate::AxisData *self) {
  return &self->smoothVelocity;
}

//  writes the data member QQuickFlickablePrivate::Velocity
//      QQuickFlickablePrivate::AxisData::smoothVelocity
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickFlickablePrivate8AxisData14smoothVelocity(
    QQuickFlickablePrivate::AxisData *self,
    const QQuickFlickablePrivate::Velocity *value) {
  self->smoothVelocity = *value;
}

//  reads the data member uint QQuickFlickablePrivate::AxisData::atEnd
extern "C" Q_DECL_EXPORT
uint ritual_get_22QQuickFlickablePrivate8AxisData5atEnd(
    QQuickFlickablePrivate::AxisData *self) {
  return self->atEnd;
}

//  writes the data member uint QQuickFlickablePrivate::AxisData::atEnd
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickFlickablePrivate8AxisData5atEnd(
    QQuickFlickablePrivate::AxisData *self,
    uint value) {
  self->atEnd = value;
}

//  reads the data member uint QQuickFlickablePrivate::AxisData::atBeginning
extern "C" Q_DECL_EXPORT
uint ritual_get_22QQuickFlickablePrivate8AxisData11atBeginning(
    QQuickFlickablePrivate::AxisData *self) {
  return self->atBeginning;
}

//  writes the data member uint QQuickFlickablePrivate::AxisData::atBeginning
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickFlickablePrivate8AxisData11atBeginning(
    QQuickFlickablePrivate::AxisData *self,
    uint value) {
  self->atBeginning = value;
}

//  reads the data member uint
//      QQuickFlickablePrivate::AxisData::transitionToSet
extern "C" Q_DECL_EXPORT
uint ritual_get_22QQuickFlickablePrivate8AxisData15transitionToSet(
    QQuickFlickablePrivate::AxisData *self) {
  return self->transitionToSet;
}

//  writes the data member uint
//      QQuickFlickablePrivate::AxisData::transitionToSet
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickFlickablePrivate8AxisData15transitionToSet(
    QQuickFlickablePrivate::AxisData *self,
    uint value) {
  self->transitionToSet = value;
}

//  reads the data member uint QQuickFlickablePrivate::AxisData::fixingUp
extern "C" Q_DECL_EXPORT
uint ritual_get_22QQuickFlickablePrivate8AxisData8fixingUp(
    QQuickFlickablePrivate::AxisData *self) {
  return self->fixingUp;
}

//  writes the data member uint QQuickFlickablePrivate::AxisData::fixingUp
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickFlickablePrivate8AxisData8fixingUp(
    QQuickFlickablePrivate::AxisData *self,
    uint value) {
  self->fixingUp = value;
}

//  reads the data member uint QQuickFlickablePrivate::AxisData::inOvershoot
extern "C" Q_DECL_EXPORT
uint ritual_get_22QQuickFlickablePrivate8AxisData11inOvershoot(
    QQuickFlickablePrivate::AxisData *self) {
  return self->inOvershoot;
}

//  writes the data member uint QQuickFlickablePrivate::AxisData::inOvershoot
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickFlickablePrivate8AxisData11inOvershoot(
    QQuickFlickablePrivate::AxisData *self,
    uint value) {
  self->inOvershoot = value;
}

//  reads the data member uint QQuickFlickablePrivate::AxisData::inRebound
extern "C" Q_DECL_EXPORT
uint ritual_get_22QQuickFlickablePrivate8AxisData9inRebound(
    QQuickFlickablePrivate::AxisData *self) {
  return self->inRebound;
}

//  writes the data member uint QQuickFlickablePrivate::AxisData::inRebound
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickFlickablePrivate8AxisData9inRebound(
    QQuickFlickablePrivate::AxisData *self,
    uint value) {
  self->inRebound = value;
}

//  reads the data member uint QQuickFlickablePrivate::AxisData::moving
extern "C" Q_DECL_EXPORT
uint ritual_get_22QQuickFlickablePrivate8AxisData6moving(
    QQuickFlickablePrivate::AxisData *self) {
  return self->moving;
}

//  writes the data member uint QQuickFlickablePrivate::AxisData::moving
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickFlickablePrivate8AxisData6moving(
    QQuickFlickablePrivate::AxisData *self,
    uint value) {
  self->moving = value;
}

//  reads the data member uint QQuickFlickablePrivate::AxisData::flicking
extern "C" Q_DECL_EXPORT
uint ritual_get_22QQuickFlickablePrivate8AxisData8flicking(
    QQuickFlickablePrivate::AxisData *self) {
  return self->flicking;
}

//  writes the data member uint QQuickFlickablePrivate::AxisData::flicking
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickFlickablePrivate8AxisData8flicking(
    QQuickFlickablePrivate::AxisData *self,
    uint value) {
  self->flicking = value;
}

//  reads the data member uint
//      QQuickFlickablePrivate::AxisData::flickingWhenDragBegan
extern "C" Q_DECL_EXPORT
uint ritual_get_22QQuickFlickablePrivate8AxisData21flickingWhenDragBegan(
    QQuickFlickablePrivate::AxisData *self) {
  return self->flickingWhenDragBegan;
}

//  writes the data member uint
//      QQuickFlickablePrivate::AxisData::flickingWhenDragBegan
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickFlickablePrivate8AxisData21flickingWhenDragBegan(
    QQuickFlickablePrivate::AxisData *self,
    uint value) {
  self->flickingWhenDragBegan = value;
}

//  reads the data member uint QQuickFlickablePrivate::AxisData::dragging
extern "C" Q_DECL_EXPORT
uint ritual_get_22QQuickFlickablePrivate8AxisData8dragging(
    QQuickFlickablePrivate::AxisData *self) {
  return self->dragging;
}

//  writes the data member uint QQuickFlickablePrivate::AxisData::dragging
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickFlickablePrivate8AxisData8dragging(
    QQuickFlickablePrivate::AxisData *self,
    uint value) {
  self->dragging = value;
}

//  reads the data member uint
//      QQuickFlickablePrivate::AxisData::extentsChanged
extern "C" Q_DECL_EXPORT
uint ritual_get_22QQuickFlickablePrivate8AxisData14extentsChanged(
    QQuickFlickablePrivate::AxisData *self) {
  return self->extentsChanged;
}

//  writes the data member uint
//      QQuickFlickablePrivate::AxisData::extentsChanged
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickFlickablePrivate8AxisData14extentsChanged(
    QQuickFlickablePrivate::AxisData *self,
    uint value) {
  self->extentsChanged = value;
}

//  reads the data member uint
//      QQuickFlickablePrivate::AxisData::explicitValue
extern "C" Q_DECL_EXPORT
uint ritual_get_22QQuickFlickablePrivate8AxisData13explicitValue(
    QQuickFlickablePrivate::AxisData *self) {
  return self->explicitValue;
}

//  writes the data member uint
//      QQuickFlickablePrivate::AxisData::explicitValue
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickFlickablePrivate8AxisData13explicitValue(
    QQuickFlickablePrivate::AxisData *self,
    uint value) {
  self->explicitValue = value;
}

//  reads the data member uint QQuickFlickablePrivate::AxisData::contentPosit
//      ionChangedExternallyDuringDrag
extern "C" Q_DECL_EXPORT
uint ritual_get_22QQuickFlickablePrivate8AxisData42contentPositionChangedExternallyDuringDrag(
    QQuickFlickablePrivate::AxisData *self) {
  return self->contentPositionChangedExternallyDuringDrag;
}

//  writes the data member uint QQuickFlickablePrivate::AxisData::contentPosi
//      tionChangedExternallyDuringDrag
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickFlickablePrivate8AxisData42contentPositionChangedExternallyDuringDrag(
    QQuickFlickablePrivate::AxisData *self,
    uint value) {
  self->contentPositionChangedExternallyDuringDrag = value;
}

//  reads the data member uint
//      QQuickFlickablePrivate::AxisData::minExtentDirty
extern "C" Q_DECL_EXPORT
uint ritual_get_22QQuickFlickablePrivate8AxisData14minExtentDirty(
    QQuickFlickablePrivate::AxisData *self) {
  return self->minExtentDirty;
}

//  writes the data member uint
//      QQuickFlickablePrivate::AxisData::minExtentDirty
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickFlickablePrivate8AxisData14minExtentDirty(
    QQuickFlickablePrivate::AxisData *self,
    uint value) {
  self->minExtentDirty = value;
}

//  reads the data member uint
//      QQuickFlickablePrivate::AxisData::maxExtentDirty
extern "C" Q_DECL_EXPORT
uint ritual_get_22QQuickFlickablePrivate8AxisData14maxExtentDirty(
    QQuickFlickablePrivate::AxisData *self) {
  return self->maxExtentDirty;
}

//  writes the data member uint
//      QQuickFlickablePrivate::AxisData::maxExtentDirty
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickFlickablePrivate8AxisData14maxExtentDirty(
    QQuickFlickablePrivate::AxisData *self,
    uint value) {
  self->maxExtentDirty = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickFlickablePrivate::AxisData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickFlickablePrivate_AxisData() {
  return new QMetaType(QMetaType::fromType<QQuickFlickablePrivate::AxisData>());
}
