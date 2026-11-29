//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DAnimation/6.12.0/Qt3DAnimation/private/qanimationgroup_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DAnimation/6.12.0/Qt3DAnimation/private/qt3danimation_global_p.h>
#if QT_CONFIG(animation)
#include <QtCore/qanimationgroup.h>
#endif
#include <Qt3DAnimation/Qt3DAnimation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DAnimation/6.12.0/Qt3DAnimation/private/qanimationgroup_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DAnimation/qanimationgroup.h>
#include "Qt3DAnimation/private/qanimationgroup_p.h"
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/animation/frontend/qanimationgroup.cpp, line 67, as _ZN13Qt3DAnimation22QAnimationGroupPrivateC1Ev
namespace Qt3DAnimation {
inline QAnimationGroupPrivate::QAnimationGroupPrivate()
    : QObjectPrivate()
    , m_position(0.0f)
    , m_duration(0.0f)
{

}
}  // namespace Qt3DAnimation

//  from ../qt3d/src/animation/frontend/qanimationgroup.cpp, line 75, as _ZN13Qt3DAnimation22QAnimationGroupPrivate14updatePositionEf
namespace Qt3DAnimation {
inline void QAnimationGroupPrivate::updatePosition(float position)
{
    m_position = position;
    for (QAbstractAnimation *aa : std::as_const(m_animations))
        aa->setPosition(position);
}
}  // namespace Qt3DAnimation
//  -----------------------------------------------------------------------

//  Qt3DAnimation::QAnimationGroupPrivate::QAnimationGroupPrivate()
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QAnimationGroupPrivate *ritual_ZN13Qt3DAnimation22QAnimationGroupPrivateC1Ev() {
  return new Qt3DAnimation::QAnimationGroupPrivate();
}

//  void Qt3DAnimation::QAnimationGroupPrivate::updatePosition(float
//      position)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation22QAnimationGroupPrivate14updatePositionEf(
    Qt3DAnimation::QAnimationGroupPrivate *self,
    float position) {
  self->updatePosition(position);
}

//  QAnimationGroup *Qt3DAnimation::QAnimationGroupPrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QAnimationGroup *ritual_ZN13Qt3DAnimation22QAnimationGroupPrivate6q_funcEv(
    Qt3DAnimation::QAnimationGroupPrivate *self) {
  return self->q_func();
}

//  const QAnimationGroup *Qt3DAnimation::QAnimationGroupPrivate::q_func()
//      const
extern "C" Q_DECL_EXPORT
const Qt3DAnimation::QAnimationGroup *ritual_ZNK13Qt3DAnimation22QAnimationGroupPrivate6q_funcEv(
    const Qt3DAnimation::QAnimationGroupPrivate *self) {
  return self->q_func();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <Qt3DAnimation/qabstractanimation.h>
#include <QtCore/qlist.h>

//  reads the data member QString
//      Qt3DAnimation::QAnimationGroupPrivate::m_name
extern "C" Q_DECL_EXPORT
QString *ritual_get_13Qt3DAnimation22QAnimationGroupPrivate6m_name(
    Qt3DAnimation::QAnimationGroupPrivate *self) {
  return new QString(self->m_name);
}

//  writes the data member QString
//      Qt3DAnimation::QAnimationGroupPrivate::m_name
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation22QAnimationGroupPrivate6m_name(
    Qt3DAnimation::QAnimationGroupPrivate *self,
    const QString *value) {
  self->m_name = *value;
}

//  reads the data member QList<Qt3DAnimation::QAbstractAnimation *>
//      Qt3DAnimation::QAnimationGroupPrivate::m_animations
extern "C" Q_DECL_EXPORT
QList<Qt3DAnimation::QAbstractAnimation *> *ritual_get_13Qt3DAnimation22QAnimationGroupPrivate12m_animations(
    Qt3DAnimation::QAnimationGroupPrivate *self) {
  return &self->m_animations;
}

//  writes the data member QList<Qt3DAnimation::QAbstractAnimation *>
//      Qt3DAnimation::QAnimationGroupPrivate::m_animations
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation22QAnimationGroupPrivate12m_animations(
    Qt3DAnimation::QAnimationGroupPrivate *self,
    const QList<Qt3DAnimation::QAbstractAnimation *> *value) {
  self->m_animations = *value;
}

//  reads the data member float
//      Qt3DAnimation::QAnimationGroupPrivate::m_position
extern "C" Q_DECL_EXPORT
float ritual_get_13Qt3DAnimation22QAnimationGroupPrivate10m_position(
    Qt3DAnimation::QAnimationGroupPrivate *self) {
  return self->m_position;
}

//  writes the data member float
//      Qt3DAnimation::QAnimationGroupPrivate::m_position
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation22QAnimationGroupPrivate10m_position(
    Qt3DAnimation::QAnimationGroupPrivate *self,
    float value) {
  self->m_position = value;
}

//  reads the data member float
//      Qt3DAnimation::QAnimationGroupPrivate::m_duration
extern "C" Q_DECL_EXPORT
float ritual_get_13Qt3DAnimation22QAnimationGroupPrivate10m_duration(
    Qt3DAnimation::QAnimationGroupPrivate *self) {
  return self->m_duration;
}

//  writes the data member float
//      Qt3DAnimation::QAnimationGroupPrivate::m_duration
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation22QAnimationGroupPrivate10m_duration(
    Qt3DAnimation::QAnimationGroupPrivate *self,
    float value) {
  self->m_duration = value;
}
