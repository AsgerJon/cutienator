//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DAnimation/6.12.0/Qt3DAnimation/private/qclipanimator_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DAnimation/private/qt3danimation_global_p.h>
#include <Qt3DAnimation/Qt3DAnimation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DAnimation/private/qclipanimator_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DAnimation/qabstractclipanimator.h>
#include <Qt3DAnimation/private/qabstractclipanimator_p.h>
#include <Qt3DAnimation/qchannelmapper.h>
#include <Qt3DAnimation/qclock.h>
#include <Qt3DAnimation/qclipanimator.h>
#include <Qt3DAnimation/private/qclipanimator_p.h>
#include <Qt3DAnimation/qabstractanimationclip.h>
#include <Qt3DAnimation/qchannelmapper.h>
#include <Qt3DAnimation/qclock.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/animation/frontend/qabstractclipanimator.cpp, line 13, as _ZN13Qt3DAnimation28QAbstractClipAnimatorPrivateC2Ev
namespace Qt3DAnimation {
inline QAbstractClipAnimatorPrivate::QAbstractClipAnimatorPrivate()
    : Qt3DCore::QComponentPrivate()
    , m_mapper(nullptr)
    , m_clock(nullptr)
    , m_running(false)
    , m_loops(1)
    , m_normalizedTime(0.0f)
{
}
}  // namespace Qt3DAnimation

//  from ../qt3d/src/animation/frontend/qclipanimator.cpp, line 20, as _ZNK13Qt3DAnimation20QClipAnimatorPrivate7canPlayEv
namespace Qt3DAnimation {
inline bool QClipAnimatorPrivate::canPlay() const
{
    if (m_clip && m_mapper)
        return true;

    qWarning("ClipAnimators need a clip and a mapper to be played");
    return false;
}
}  // namespace Qt3DAnimation

//  from ../qt3d/src/animation/frontend/qabstractclipanimator.cpp, line 23, as _ZNK13Qt3DAnimation28QAbstractClipAnimatorPrivate7canPlayEv
namespace Qt3DAnimation {
inline bool QAbstractClipAnimatorPrivate::canPlay() const
{
    return true;
}
}  // namespace Qt3DAnimation

//  from ../qt3d/src/animation/frontend/qclipanimator.cpp, line 14, as _ZN13Qt3DAnimation20QClipAnimatorPrivateC1Ev
namespace Qt3DAnimation {
inline QClipAnimatorPrivate::QClipAnimatorPrivate()
    : Qt3DAnimation::QAbstractClipAnimatorPrivate()
    , m_clip(nullptr)
{
}
}  // namespace Qt3DAnimation
//  -----------------------------------------------------------------------

//  A Qt3DAnimation::QClipAnimatorPrivate that Python can take functions over in. Every Qt3DAnimation::QClipAnimatorPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQt3DAnimation_QClipAnimatorPrivateCall0)(const void *, int *);
typedef void (*CuteQt3DAnimation_QClipAnimatorPrivateCall1)(const void *, Qt3DCore::QScene *, int *);
typedef void (*CuteQt3DAnimation_QClipAnimatorPrivateCall2)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DAnimation_QClipAnimatorPrivateCall3)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DAnimation_QClipAnimatorPrivate : public Qt3DAnimation::QClipAnimatorPrivate {
public:
  using Qt3DAnimation::QClipAnimatorPrivate::QClipAnimatorPrivate;
  void *taken[4] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK13Qt3DAnimation28QAbstractClipAnimatorPrivate7canPlayEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8Qt3DCore12QNodePrivate8setSceneEPNS_6QSceneE")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8Qt3DCore12QNodePrivate6updateEv")) {
      taken[2] = call;
      return true;
    }
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

  //  bool Qt3DAnimation::QClipAnimatorPrivate::canPlay() const
  bool canPlay() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQt3DAnimation_QClipAnimatorPrivateCall0 call = reinterpret_cast<CuteQt3DAnimation_QClipAnimatorPrivateCall0>(taken[0]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return Qt3DAnimation::QClipAnimatorPrivate::canPlay();
  }

  //  void Qt3DCore::QNodePrivate::setScene(QScene *scene)
  void setScene(Qt3DCore::QScene *scene) override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DAnimation_QClipAnimatorPrivateCall1 call = reinterpret_cast<CuteQt3DAnimation_QClipAnimatorPrivateCall1>(taken[1]);
      call(this, scene, &handled);
      if (handled) return;
    }
    Qt3DCore::QNodePrivate::setScene(scene);
  }

  //  void Qt3DCore::QNodePrivate::update()
  void update() override {
    if (taken[2]) {
      int handled = 0;
      CuteQt3DAnimation_QClipAnimatorPrivateCall2 call = reinterpret_cast<CuteQt3DAnimation_QClipAnimatorPrivateCall2>(taken[2]);
      call(this, &handled);
      if (handled) return;
    }
    Qt3DCore::QNodePrivate::update();
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[3]) {
      int handled = 0;
      CuteQt3DAnimation_QClipAnimatorPrivateCall3 call = reinterpret_cast<CuteQt3DAnimation_QClipAnimatorPrivateCall3>(taken[3]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DAnimation::QClipAnimatorPrivate::QClipAnimatorPrivate()
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QClipAnimatorPrivate *ritual_ZN13Qt3DAnimation20QClipAnimatorPrivateC1Ev() {
  return new CuteQt3DAnimation_QClipAnimatorPrivate();
}

//  bool Qt3DAnimation::QClipAnimatorPrivate::canPlay() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13Qt3DAnimation20QClipAnimatorPrivate7canPlayEv(
    const Qt3DAnimation::QClipAnimatorPrivate *self) {
  return self->canPlay();
}

//  QClipAnimator *Qt3DAnimation::QClipAnimatorPrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QClipAnimator *ritual_ZN13Qt3DAnimation20QClipAnimatorPrivate6q_funcEv(
    Qt3DAnimation::QClipAnimatorPrivate *self) {
  return self->q_func();
}

//  const QClipAnimator *Qt3DAnimation::QClipAnimatorPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Qt3DAnimation::QClipAnimator *ritual_ZNK13Qt3DAnimation20QClipAnimatorPrivate6q_funcEv(
    const Qt3DAnimation::QClipAnimatorPrivate *self) {
  return self->q_func();
}

//  a Python function taken by a CuteQt3DAnimation_QClipAnimatorPrivate, for
//      the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DAnimation_QClipAnimatorPrivate(
    Qt3DAnimation::QClipAnimatorPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DAnimation_QClipAnimatorPrivate *>(self)->take(key, call);
}

//  bool Qt3DAnimation::QClipAnimatorPrivate::canPlay() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK13Qt3DAnimation20QClipAnimatorPrivate7canPlayEv(
    const Qt3DAnimation::QClipAnimatorPrivate *self) {
  return self->Qt3DAnimation::QClipAnimatorPrivate::canPlay();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QAbstractAnimationClip *
//      Qt3DAnimation::QClipAnimatorPrivate::m_clip
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QAbstractAnimationClip *ritual_get_13Qt3DAnimation20QClipAnimatorPrivate6m_clip(
    Qt3DAnimation::QClipAnimatorPrivate *self) {
  return self->m_clip;
}

//  writes the data member QAbstractAnimationClip *
//      Qt3DAnimation::QClipAnimatorPrivate::m_clip
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation20QClipAnimatorPrivate6m_clip(
    Qt3DAnimation::QClipAnimatorPrivate *self,
    Qt3DAnimation::QAbstractAnimationClip *value) {
  self->m_clip = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DAnimation::QClipAnimatorPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DAnimation_QClipAnimatorPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DAnimation::QClipAnimatorPrivate>());
}
