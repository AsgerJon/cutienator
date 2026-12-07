//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DAnimation/6.12.0/Qt3DAnimation/private/qanimationcontroller_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DAnimation/private/qt3danimation_global_p.h>
#include <Qt3DAnimation/Qt3DAnimation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DAnimation/private/qanimationcontroller_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DAnimation/qanimationcontroller.h>
#include <Qt3DAnimation/qanimationgroup.h>
#include <Qt3DAnimation/private/qanimationcontroller_p.h>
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

//  from ../qt3d/src/animation/frontend/qanimationcontroller.cpp, line 124, as _ZN13Qt3DAnimation27QAnimationControllerPrivateC1Ev
namespace Qt3DAnimation {
inline QAnimationControllerPrivate::QAnimationControllerPrivate()
    : QObjectPrivate()
    , m_activeAnimationGroup(0)
    , m_position(0.0f)
    , m_scaledPosition(0.0f)
    , m_positionScale(1.0f)
    , m_positionOffset(0.0f)
    , m_entity(nullptr)
    , m_recursive(true)
{

}
}  // namespace Qt3DAnimation

//  from ../qt3d/src/animation/frontend/qanimationcontroller.cpp, line 137, as _ZN13Qt3DAnimation27QAnimationControllerPrivate14updatePositionEf
namespace Qt3DAnimation {
inline void QAnimationControllerPrivate::updatePosition(float position)
{
    m_position = position;
    m_scaledPosition = scaledPosition(position);
    if (m_activeAnimationGroup >= 0 && m_activeAnimationGroup < m_animationGroups.size())
        m_animationGroups[m_activeAnimationGroup]->setPosition(m_scaledPosition);
}
}  // namespace Qt3DAnimation

//  from ../qt3d/src/animation/frontend/qanimationcontroller.cpp, line 159, as _ZN13Qt3DAnimation27QAnimationControllerPrivate17extractAnimationsEv
namespace Qt3DAnimation {
inline void QAnimationControllerPrivate::extractAnimations()
{
    Q_Q(QAnimationController);
    if (!m_entity)
        return;
    QList<Qt3DAnimation::QAbstractAnimation *> animations
            = m_entity->findChildren<Qt3DAnimation::QAbstractAnimation *>(QString(),
                m_recursive ? Qt::FindChildrenRecursively : Qt::FindDirectChildrenOnly);
    if (animations.size() > 0) {
        for (Qt3DAnimation::QAbstractAnimation *a : animations) {
            QAnimationGroup *group = findGroup(a->animationName());
            if (!group) {
                group = new QAnimationGroup(q);
                group->setName(a->animationName());
                m_animationGroups.push_back(group);
            }
            group->addAnimation(a);
        }
    }
}
}  // namespace Qt3DAnimation

//  from ../qt3d/src/animation/frontend/qanimationcontroller.cpp, line 179, as _ZN13Qt3DAnimation27QAnimationControllerPrivate15clearAnimationsEv
namespace Qt3DAnimation {
inline void QAnimationControllerPrivate::clearAnimations()
{
    for (Qt3DAnimation::QAnimationGroup *a : std::as_const(m_animationGroups))
        a->deleteLater();
    m_animationGroups.clear();
    m_activeAnimationGroup = 0;
}
}  // namespace Qt3DAnimation

//  from ../qt3d/src/animation/frontend/qanimationcontroller.cpp, line 150, as _ZN13Qt3DAnimation27QAnimationControllerPrivate9findGroupERK7QString
namespace Qt3DAnimation {
inline QAnimationGroup *QAnimationControllerPrivate::findGroup(const QString &name)
{
    for (QAnimationGroup *g : std::as_const(m_animationGroups)) {
        if (g->name() == name)
            return g;
    }
    return nullptr;
}
}  // namespace Qt3DAnimation

//  from ../qt3d/src/animation/frontend/qanimationcontroller.cpp, line 145, as _ZNK13Qt3DAnimation27QAnimationControllerPrivate14scaledPositionEf
namespace Qt3DAnimation {
inline float QAnimationControllerPrivate::scaledPosition(float position) const
{
    return m_positionScale * position + m_positionOffset;
}
}  // namespace Qt3DAnimation
//  -----------------------------------------------------------------------

//  A Qt3DAnimation::QAnimationControllerPrivate that Python can take functions over in. Every Qt3DAnimation::QAnimationControllerPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DAnimation_QAnimationControllerPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DAnimation_QAnimationControllerPrivate : public Qt3DAnimation::QAnimationControllerPrivate {
public:
  using Qt3DAnimation::QAnimationControllerPrivate::QAnimationControllerPrivate;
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
      CuteQt3DAnimation_QAnimationControllerPrivateCall0 cuteCall = reinterpret_cast<CuteQt3DAnimation_QAnimationControllerPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DAnimation::QAnimationControllerPrivate::QAnimationControllerPrivate()
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QAnimationControllerPrivate *ritual_ZN13Qt3DAnimation27QAnimationControllerPrivateC1Ev() {
  return new CuteQt3DAnimation_QAnimationControllerPrivate();
}

//  void Qt3DAnimation::QAnimationControllerPrivate::updatePosition(float
//      position)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation27QAnimationControllerPrivate14updatePositionEf(
    Qt3DAnimation::QAnimationControllerPrivate *self,
    float position) {
  self->updatePosition(position);
}

//  void Qt3DAnimation::QAnimationControllerPrivate::extractAnimations()
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation27QAnimationControllerPrivate17extractAnimationsEv(
    Qt3DAnimation::QAnimationControllerPrivate *self) {
  self->extractAnimations();
}

//  void Qt3DAnimation::QAnimationControllerPrivate::clearAnimations()
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation27QAnimationControllerPrivate15clearAnimationsEv(
    Qt3DAnimation::QAnimationControllerPrivate *self) {
  self->clearAnimations();
}

//  QAnimationGroup
//      *Qt3DAnimation::QAnimationControllerPrivate::findGroup(const QString
//      &name)
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QAnimationGroup *ritual_ZN13Qt3DAnimation27QAnimationControllerPrivate9findGroupERK7QString(
    Qt3DAnimation::QAnimationControllerPrivate *self,
    const QString *name) {
  return self->findGroup(*name);
}

//  float Qt3DAnimation::QAnimationControllerPrivate::scaledPosition(float
//      position) const
extern "C" Q_DECL_EXPORT
float ritual_ZNK13Qt3DAnimation27QAnimationControllerPrivate14scaledPositionEf(
    const Qt3DAnimation::QAnimationControllerPrivate *self,
    float position) {
  return self->scaledPosition(position);
}

//  QAnimationController
//      *Qt3DAnimation::QAnimationControllerPrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QAnimationController *ritual_ZN13Qt3DAnimation27QAnimationControllerPrivate6q_funcEv(
    Qt3DAnimation::QAnimationControllerPrivate *self) {
  return self->q_func();
}

//  const QAnimationController
//      *Qt3DAnimation::QAnimationControllerPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Qt3DAnimation::QAnimationController *ritual_ZNK13Qt3DAnimation27QAnimationControllerPrivate6q_funcEv(
    const Qt3DAnimation::QAnimationControllerPrivate *self) {
  return self->q_func();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  reads the data member QString
//      Qt3DAnimation::QAnimationControllerPrivate::m_name
extern "C" Q_DECL_EXPORT
QString *ritual_get_13Qt3DAnimation27QAnimationControllerPrivate6m_name(
    Qt3DAnimation::QAnimationControllerPrivate *self) {
  return new QString(self->m_name);
}

//  writes the data member QString
//      Qt3DAnimation::QAnimationControllerPrivate::m_name
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation27QAnimationControllerPrivate6m_name(
    Qt3DAnimation::QAnimationControllerPrivate *self,
    const QString *value) {
  self->m_name = *value;
}

//  reads the data member int
//      Qt3DAnimation::QAnimationControllerPrivate::m_activeAnimationGroup
extern "C" Q_DECL_EXPORT
int ritual_get_13Qt3DAnimation27QAnimationControllerPrivate22m_activeAnimationGroup(
    Qt3DAnimation::QAnimationControllerPrivate *self) {
  return self->m_activeAnimationGroup;
}

//  writes the data member int
//      Qt3DAnimation::QAnimationControllerPrivate::m_activeAnimationGroup
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation27QAnimationControllerPrivate22m_activeAnimationGroup(
    Qt3DAnimation::QAnimationControllerPrivate *self,
    int value) {
  self->m_activeAnimationGroup = value;
}

//  reads the data member QList<QAnimationGroup *>
//      Qt3DAnimation::QAnimationControllerPrivate::m_animationGroups
extern "C" Q_DECL_EXPORT
QList<Qt3DAnimation::QAnimationGroup *> *ritual_get_13Qt3DAnimation27QAnimationControllerPrivate17m_animationGroups(
    Qt3DAnimation::QAnimationControllerPrivate *self) {
  return &self->m_animationGroups;
}

//  writes the data member QList<QAnimationGroup *>
//      Qt3DAnimation::QAnimationControllerPrivate::m_animationGroups
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation27QAnimationControllerPrivate17m_animationGroups(
    Qt3DAnimation::QAnimationControllerPrivate *self,
    const QList<Qt3DAnimation::QAnimationGroup *> *value) {
  self->m_animationGroups = *value;
}

//  reads the data member float
//      Qt3DAnimation::QAnimationControllerPrivate::m_position
extern "C" Q_DECL_EXPORT
float ritual_get_13Qt3DAnimation27QAnimationControllerPrivate10m_position(
    Qt3DAnimation::QAnimationControllerPrivate *self) {
  return self->m_position;
}

//  writes the data member float
//      Qt3DAnimation::QAnimationControllerPrivate::m_position
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation27QAnimationControllerPrivate10m_position(
    Qt3DAnimation::QAnimationControllerPrivate *self,
    float value) {
  self->m_position = value;
}

//  reads the data member float
//      Qt3DAnimation::QAnimationControllerPrivate::m_scaledPosition
extern "C" Q_DECL_EXPORT
float ritual_get_13Qt3DAnimation27QAnimationControllerPrivate16m_scaledPosition(
    Qt3DAnimation::QAnimationControllerPrivate *self) {
  return self->m_scaledPosition;
}

//  writes the data member float
//      Qt3DAnimation::QAnimationControllerPrivate::m_scaledPosition
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation27QAnimationControllerPrivate16m_scaledPosition(
    Qt3DAnimation::QAnimationControllerPrivate *self,
    float value) {
  self->m_scaledPosition = value;
}

//  reads the data member float
//      Qt3DAnimation::QAnimationControllerPrivate::m_positionScale
extern "C" Q_DECL_EXPORT
float ritual_get_13Qt3DAnimation27QAnimationControllerPrivate15m_positionScale(
    Qt3DAnimation::QAnimationControllerPrivate *self) {
  return self->m_positionScale;
}

//  writes the data member float
//      Qt3DAnimation::QAnimationControllerPrivate::m_positionScale
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation27QAnimationControllerPrivate15m_positionScale(
    Qt3DAnimation::QAnimationControllerPrivate *self,
    float value) {
  self->m_positionScale = value;
}

//  reads the data member float
//      Qt3DAnimation::QAnimationControllerPrivate::m_positionOffset
extern "C" Q_DECL_EXPORT
float ritual_get_13Qt3DAnimation27QAnimationControllerPrivate16m_positionOffset(
    Qt3DAnimation::QAnimationControllerPrivate *self) {
  return self->m_positionOffset;
}

//  writes the data member float
//      Qt3DAnimation::QAnimationControllerPrivate::m_positionOffset
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation27QAnimationControllerPrivate16m_positionOffset(
    Qt3DAnimation::QAnimationControllerPrivate *self,
    float value) {
  self->m_positionOffset = value;
}

//  reads the data member Qt3DCore::QEntity *
//      Qt3DAnimation::QAnimationControllerPrivate::m_entity
extern "C" Q_DECL_EXPORT
Qt3DCore::QEntity *ritual_get_13Qt3DAnimation27QAnimationControllerPrivate8m_entity(
    Qt3DAnimation::QAnimationControllerPrivate *self) {
  return self->m_entity;
}

//  writes the data member Qt3DCore::QEntity *
//      Qt3DAnimation::QAnimationControllerPrivate::m_entity
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation27QAnimationControllerPrivate8m_entity(
    Qt3DAnimation::QAnimationControllerPrivate *self,
    Qt3DCore::QEntity *value) {
  self->m_entity = value;
}

//  reads the data member bool
//      Qt3DAnimation::QAnimationControllerPrivate::m_recursive
extern "C" Q_DECL_EXPORT
bool ritual_get_13Qt3DAnimation27QAnimationControllerPrivate11m_recursive(
    Qt3DAnimation::QAnimationControllerPrivate *self) {
  return self->m_recursive;
}

//  writes the data member bool
//      Qt3DAnimation::QAnimationControllerPrivate::m_recursive
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation27QAnimationControllerPrivate11m_recursive(
    Qt3DAnimation::QAnimationControllerPrivate *self,
    bool value) {
  self->m_recursive = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a
//      CuteQt3DAnimation_QAnimationControllerPrivate, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DAnimation_QAnimationControllerPrivate(
    Qt3DAnimation::QAnimationControllerPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DAnimation_QAnimationControllerPrivate *>(self)->take(key, call);
}

//  the QMetaType of Qt3DAnimation::QAnimationControllerPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DAnimation_QAnimationControllerPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DAnimation::QAnimationControllerPrivate>());
}
