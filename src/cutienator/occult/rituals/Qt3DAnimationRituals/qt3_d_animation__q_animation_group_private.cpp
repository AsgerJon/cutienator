//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DAnimation/6.12.0/Qt3DAnimation/private/qanimationgroup_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DAnimation/private/qt3danimation_global_p.h>
#if QT_CONFIG(animation)
#include <QtCore/qanimationgroup.h>
#endif
#include <Qt3DAnimation/Qt3DAnimation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DAnimation/private/qanimationgroup_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DAnimation/qanimationgroup.h>
#include "Qt3DAnimation/private/qanimationgroup_p.h"
#include <cstring>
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

//  A Qt3DAnimation::QAnimationGroupPrivate that Python can take functions over in. Every Qt3DAnimation::QAnimationGroupPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DAnimation_QAnimationGroupPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DAnimation_QAnimationGroupPrivate : public Qt3DAnimation::QAnimationGroupPrivate {
public:
  using Qt3DAnimation::QAnimationGroupPrivate::QAnimationGroupPrivate;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQt3DAnimation_QAnimationGroupPrivateCall0 cuteCall = reinterpret_cast<CuteQt3DAnimation_QAnimationGroupPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DAnimation::QAnimationGroupPrivate::QAnimationGroupPrivate()
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QAnimationGroupPrivate *ritual_ZN13Qt3DAnimation22QAnimationGroupPrivateC1Ev() {
  return new CuteQt3DAnimation_QAnimationGroupPrivate();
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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQt3DAnimation_QAnimationGroupPrivate,
//      for the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DAnimation_QAnimationGroupPrivate(
    Qt3DAnimation::QAnimationGroupPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DAnimation_QAnimationGroupPrivate *>(self)->take(key, call);
}

//  the QMetaType of Qt3DAnimation::QAnimationGroupPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DAnimation_QAnimationGroupPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DAnimation::QAnimationGroupPrivate>());
}
