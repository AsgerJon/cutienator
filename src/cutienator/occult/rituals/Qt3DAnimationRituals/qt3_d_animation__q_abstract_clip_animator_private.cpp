//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DAnimation/6.12.0/Qt3DAnimation/private/qabstractclipanimator_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DAnimation/private/qt3danimation_global_p.h>
#include <Qt3DAnimation/Qt3DAnimation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DAnimation/private/qabstractclipanimator_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DAnimation/qabstractclipanimator.h>
#include <Qt3DAnimation/private/qabstractclipanimator_p.h>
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

//  from ../qt3d/src/animation/frontend/qabstractclipanimator.cpp, line 23, as _ZNK13Qt3DAnimation28QAbstractClipAnimatorPrivate7canPlayEv
namespace Qt3DAnimation {
inline bool QAbstractClipAnimatorPrivate::canPlay() const
{
    return true;
}
}  // namespace Qt3DAnimation

//  from ../qt3d/src/animation/frontend/qabstractclipanimator.cpp, line 13, as _ZN13Qt3DAnimation28QAbstractClipAnimatorPrivateC1Ev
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
//  -----------------------------------------------------------------------

//  A Qt3DAnimation::QAbstractClipAnimatorPrivate that Python can take functions over in. Every Qt3DAnimation::QAbstractClipAnimatorPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQt3DAnimation_QAbstractClipAnimatorPrivateCall0)(const void *, int *);
typedef void (*CuteQt3DAnimation_QAbstractClipAnimatorPrivateCall1)(const void *, Qt3DCore::QScene *, int *);
typedef void (*CuteQt3DAnimation_QAbstractClipAnimatorPrivateCall2)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DAnimation_QAbstractClipAnimatorPrivateCall3)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DAnimation_QAbstractClipAnimatorPrivate : public Qt3DAnimation::QAbstractClipAnimatorPrivate {
public:
  using Qt3DAnimation::QAbstractClipAnimatorPrivate::QAbstractClipAnimatorPrivate;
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

  //  bool Qt3DAnimation::QAbstractClipAnimatorPrivate::canPlay() const
  bool canPlay() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQt3DAnimation_QAbstractClipAnimatorPrivateCall0 call = reinterpret_cast<CuteQt3DAnimation_QAbstractClipAnimatorPrivateCall0>(taken[0]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return Qt3DAnimation::QAbstractClipAnimatorPrivate::canPlay();
  }

  //  void Qt3DCore::QNodePrivate::setScene(QScene *scene)
  void setScene(Qt3DCore::QScene *scene) override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DAnimation_QAbstractClipAnimatorPrivateCall1 call = reinterpret_cast<CuteQt3DAnimation_QAbstractClipAnimatorPrivateCall1>(taken[1]);
      call(this, scene, &handled);
      if (handled) return;
    }
    Qt3DCore::QNodePrivate::setScene(scene);
  }

  //  void Qt3DCore::QNodePrivate::update()
  void update() override {
    if (taken[2]) {
      int handled = 0;
      CuteQt3DAnimation_QAbstractClipAnimatorPrivateCall2 call = reinterpret_cast<CuteQt3DAnimation_QAbstractClipAnimatorPrivateCall2>(taken[2]);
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
      CuteQt3DAnimation_QAbstractClipAnimatorPrivateCall3 call = reinterpret_cast<CuteQt3DAnimation_QAbstractClipAnimatorPrivateCall3>(taken[3]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DAnimation::QAbstractClipAnimatorPrivate::QAbstractClipAnimatorPrivate
//      ()
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QAbstractClipAnimatorPrivate *ritual_ZN13Qt3DAnimation28QAbstractClipAnimatorPrivateC1Ev() {
  return new CuteQt3DAnimation_QAbstractClipAnimatorPrivate();
}

//  bool Qt3DAnimation::QAbstractClipAnimatorPrivate::canPlay() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13Qt3DAnimation28QAbstractClipAnimatorPrivate7canPlayEv(
    const Qt3DAnimation::QAbstractClipAnimatorPrivate *self) {
  return self->canPlay();
}

//  QAbstractClipAnimator
//      *Qt3DAnimation::QAbstractClipAnimatorPrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QAbstractClipAnimator *ritual_ZN13Qt3DAnimation28QAbstractClipAnimatorPrivate6q_funcEv(
    Qt3DAnimation::QAbstractClipAnimatorPrivate *self) {
  return self->q_func();
}

//  const QAbstractClipAnimator
//      *Qt3DAnimation::QAbstractClipAnimatorPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Qt3DAnimation::QAbstractClipAnimator *ritual_ZNK13Qt3DAnimation28QAbstractClipAnimatorPrivate6q_funcEv(
    const Qt3DAnimation::QAbstractClipAnimatorPrivate *self) {
  return self->q_func();
}

//  a Python function taken by a
//      CuteQt3DAnimation_QAbstractClipAnimatorPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DAnimation_QAbstractClipAnimatorPrivate(
    Qt3DAnimation::QAbstractClipAnimatorPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DAnimation_QAbstractClipAnimatorPrivate *>(self)->take(key, call);
}

//  bool Qt3DAnimation::QAbstractClipAnimatorPrivate::canPlay() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK13Qt3DAnimation28QAbstractClipAnimatorPrivate7canPlayEv(
    const Qt3DAnimation::QAbstractClipAnimatorPrivate *self) {
  return self->Qt3DAnimation::QAbstractClipAnimatorPrivate::canPlay();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member Qt3DAnimation::QChannelMapper *
//      Qt3DAnimation::QAbstractClipAnimatorPrivate::m_mapper
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QChannelMapper *ritual_get_13Qt3DAnimation28QAbstractClipAnimatorPrivate8m_mapper(
    Qt3DAnimation::QAbstractClipAnimatorPrivate *self) {
  return self->m_mapper;
}

//  writes the data member Qt3DAnimation::QChannelMapper *
//      Qt3DAnimation::QAbstractClipAnimatorPrivate::m_mapper
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation28QAbstractClipAnimatorPrivate8m_mapper(
    Qt3DAnimation::QAbstractClipAnimatorPrivate *self,
    Qt3DAnimation::QChannelMapper *value) {
  self->m_mapper = value;
}

//  reads the data member Qt3DAnimation::QClock *
//      Qt3DAnimation::QAbstractClipAnimatorPrivate::m_clock
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QClock *ritual_get_13Qt3DAnimation28QAbstractClipAnimatorPrivate7m_clock(
    Qt3DAnimation::QAbstractClipAnimatorPrivate *self) {
  return self->m_clock;
}

//  writes the data member Qt3DAnimation::QClock *
//      Qt3DAnimation::QAbstractClipAnimatorPrivate::m_clock
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation28QAbstractClipAnimatorPrivate7m_clock(
    Qt3DAnimation::QAbstractClipAnimatorPrivate *self,
    Qt3DAnimation::QClock *value) {
  self->m_clock = value;
}

//  reads the data member bool
//      Qt3DAnimation::QAbstractClipAnimatorPrivate::m_running
extern "C" Q_DECL_EXPORT
bool ritual_get_13Qt3DAnimation28QAbstractClipAnimatorPrivate9m_running(
    Qt3DAnimation::QAbstractClipAnimatorPrivate *self) {
  return self->m_running;
}

//  writes the data member bool
//      Qt3DAnimation::QAbstractClipAnimatorPrivate::m_running
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation28QAbstractClipAnimatorPrivate9m_running(
    Qt3DAnimation::QAbstractClipAnimatorPrivate *self,
    bool value) {
  self->m_running = value;
}

//  reads the data member int
//      Qt3DAnimation::QAbstractClipAnimatorPrivate::m_loops
extern "C" Q_DECL_EXPORT
int ritual_get_13Qt3DAnimation28QAbstractClipAnimatorPrivate7m_loops(
    Qt3DAnimation::QAbstractClipAnimatorPrivate *self) {
  return self->m_loops;
}

//  writes the data member int
//      Qt3DAnimation::QAbstractClipAnimatorPrivate::m_loops
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation28QAbstractClipAnimatorPrivate7m_loops(
    Qt3DAnimation::QAbstractClipAnimatorPrivate *self,
    int value) {
  self->m_loops = value;
}

//  reads the data member float
//      Qt3DAnimation::QAbstractClipAnimatorPrivate::m_normalizedTime
extern "C" Q_DECL_EXPORT
float ritual_get_13Qt3DAnimation28QAbstractClipAnimatorPrivate16m_normalizedTime(
    Qt3DAnimation::QAbstractClipAnimatorPrivate *self) {
  return self->m_normalizedTime;
}

//  writes the data member float
//      Qt3DAnimation::QAbstractClipAnimatorPrivate::m_normalizedTime
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation28QAbstractClipAnimatorPrivate16m_normalizedTime(
    Qt3DAnimation::QAbstractClipAnimatorPrivate *self,
    float value) {
  self->m_normalizedTime = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DAnimation::QAbstractClipAnimatorPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DAnimation_QAbstractClipAnimatorPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DAnimation::QAbstractClipAnimatorPrivate>());
}
