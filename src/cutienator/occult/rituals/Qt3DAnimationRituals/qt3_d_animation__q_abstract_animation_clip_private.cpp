//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DAnimation/6.12.0/Qt3DAnimation/private/qabstractanimationclip_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DAnimation/private/qt3danimation_global_p.h>
#include <Qt3DAnimation/Qt3DAnimation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DAnimation/private/qabstractanimationclip_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DAnimation/qabstractanimationclip.h>
#include <Qt3DAnimation/private/qabstractanimationclip_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/animation/frontend/qabstractanimationclip.cpp, line 11, as _ZN13Qt3DAnimation29QAbstractAnimationClipPrivateC1Ev
namespace Qt3DAnimation {
inline QAbstractAnimationClipPrivate::QAbstractAnimationClipPrivate()
    : Qt3DCore::QNodePrivate()
    , m_duration(0.0f)
{
}
}  // namespace Qt3DAnimation

//  from ../qt3d/src/animation/frontend/qabstractanimationclip.cpp, line 17, as _ZN13Qt3DAnimation29QAbstractAnimationClipPrivate11setDurationEf
namespace Qt3DAnimation {
inline void QAbstractAnimationClipPrivate::setDuration(float duration)
{
    if (qFuzzyCompare(duration, m_duration))
        return;

    Q_Q(QAbstractAnimationClip);
    bool wasBlocked = q->blockNotifications(true);
    m_duration = duration;
    emit q->durationChanged(duration);
    q->blockNotifications(wasBlocked);
}
}  // namespace Qt3DAnimation
//  -----------------------------------------------------------------------

//  A Qt3DAnimation::QAbstractAnimationClipPrivate that Python can take functions over in. Every Qt3DAnimation::QAbstractAnimationClipPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DAnimation_QAbstractAnimationClipPrivateCall0)(const void *, Qt3DCore::QScene *, int *);
typedef void (*CuteQt3DAnimation_QAbstractAnimationClipPrivateCall1)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DAnimation_QAbstractAnimationClipPrivateCall2)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DAnimation_QAbstractAnimationClipPrivate : public Qt3DAnimation::QAbstractAnimationClipPrivate {
public:
  using Qt3DAnimation::QAbstractAnimationClipPrivate::QAbstractAnimationClipPrivate;
  void *taken[3] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN8Qt3DCore12QNodePrivate8setSceneEPNS_6QSceneE")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8Qt3DCore12QNodePrivate6updateEv")) {
      taken[1] = call;
      return true;
    }
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

  //  void Qt3DCore::QNodePrivate::setScene(QScene *scene)
  void setScene(Qt3DCore::QScene *scene) override {
    if (taken[0]) {
      int handled = 0;
      CuteQt3DAnimation_QAbstractAnimationClipPrivateCall0 call = reinterpret_cast<CuteQt3DAnimation_QAbstractAnimationClipPrivateCall0>(taken[0]);
      call(this, scene, &handled);
      if (handled) return;
    }
    Qt3DCore::QNodePrivate::setScene(scene);
  }

  //  void Qt3DCore::QNodePrivate::update()
  void update() override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DAnimation_QAbstractAnimationClipPrivateCall1 call = reinterpret_cast<CuteQt3DAnimation_QAbstractAnimationClipPrivateCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
    Qt3DCore::QNodePrivate::update();
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[2]) {
      int handled = 0;
      CuteQt3DAnimation_QAbstractAnimationClipPrivateCall2 call = reinterpret_cast<CuteQt3DAnimation_QAbstractAnimationClipPrivateCall2>(taken[2]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DAnimation::QAbstractAnimationClipPrivate::QAbstractAnimationClipPriva
//      te()
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QAbstractAnimationClipPrivate *ritual_ZN13Qt3DAnimation29QAbstractAnimationClipPrivateC1Ev() {
  return new CuteQt3DAnimation_QAbstractAnimationClipPrivate();
}

//  QAbstractAnimationClip
//      *Qt3DAnimation::QAbstractAnimationClipPrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QAbstractAnimationClip *ritual_ZN13Qt3DAnimation29QAbstractAnimationClipPrivate6q_funcEv(
    Qt3DAnimation::QAbstractAnimationClipPrivate *self) {
  return self->q_func();
}

//  const QAbstractAnimationClip
//      *Qt3DAnimation::QAbstractAnimationClipPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Qt3DAnimation::QAbstractAnimationClip *ritual_ZNK13Qt3DAnimation29QAbstractAnimationClipPrivate6q_funcEv(
    const Qt3DAnimation::QAbstractAnimationClipPrivate *self) {
  return self->q_func();
}

//  void Qt3DAnimation::QAbstractAnimationClipPrivate::setDuration(float
//      duration)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation29QAbstractAnimationClipPrivate11setDurationEf(
    Qt3DAnimation::QAbstractAnimationClipPrivate *self,
    float duration) {
  self->setDuration(duration);
}

//  a Python function taken by a
//      CuteQt3DAnimation_QAbstractAnimationClipPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DAnimation_QAbstractAnimationClipPrivate(
    Qt3DAnimation::QAbstractAnimationClipPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DAnimation_QAbstractAnimationClipPrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member float
//      Qt3DAnimation::QAbstractAnimationClipPrivate::m_duration
extern "C" Q_DECL_EXPORT
float ritual_get_13Qt3DAnimation29QAbstractAnimationClipPrivate10m_duration(
    Qt3DAnimation::QAbstractAnimationClipPrivate *self) {
  return self->m_duration;
}

//  writes the data member float
//      Qt3DAnimation::QAbstractAnimationClipPrivate::m_duration
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation29QAbstractAnimationClipPrivate10m_duration(
    Qt3DAnimation::QAbstractAnimationClipPrivate *self,
    float value) {
  self->m_duration = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DAnimation::QAbstractAnimationClipPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DAnimation_QAbstractAnimationClipPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DAnimation::QAbstractAnimationClipPrivate>());
}
