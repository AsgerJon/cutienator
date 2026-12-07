//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DAnimation/6.12.0/Qt3DAnimation/private/qskeletonmapping_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DAnimation/private/qt3danimation_global_p.h>
#include <Qt3DAnimation/Qt3DAnimation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DAnimation/private/qskeletonmapping_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DAnimation/qabstractchannelmapping.h>
#include <Qt3DAnimation/private/qabstractchannelmapping_p.h>
#include <Qt3DAnimation/qskeletonmapping.h>
#include <Qt3DAnimation/private/qskeletonmapping_p.h>
#include <Qt3DCore/qabstractskeleton.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/animation/frontend/qabstractchannelmapping.cpp, line 11, as _ZN13Qt3DAnimation30QAbstractChannelMappingPrivateC2Ev
namespace Qt3DAnimation {
inline QAbstractChannelMappingPrivate::QAbstractChannelMappingPrivate()
    : Qt3DCore::QNodePrivate()
    , m_mappingType(ChannelMapping)
{
}
}  // namespace Qt3DAnimation

//  from ../qt3d/src/animation/frontend/qskeletonmapping.cpp, line 12, as _ZN13Qt3DAnimation23QSkeletonMappingPrivateC1Ev
namespace Qt3DAnimation {
inline QSkeletonMappingPrivate::QSkeletonMappingPrivate()
    : QAbstractChannelMappingPrivate()
    , m_skeleton(nullptr)
{
    m_mappingType = QAbstractChannelMappingPrivate::SkeletonMapping;
}
}  // namespace Qt3DAnimation
//  -----------------------------------------------------------------------

//  A Qt3DAnimation::QSkeletonMappingPrivate that Python can take functions over in. Every Qt3DAnimation::QSkeletonMappingPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DAnimation_QSkeletonMappingPrivateCall0)(const void *, Qt3DCore::QScene *, int *);
typedef void (*CuteQt3DAnimation_QSkeletonMappingPrivateCall1)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DAnimation_QSkeletonMappingPrivateCall2)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DAnimation_QSkeletonMappingPrivate : public Qt3DAnimation::QSkeletonMappingPrivate {
public:
  using Qt3DAnimation::QSkeletonMappingPrivate::QSkeletonMappingPrivate;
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
      CuteQt3DAnimation_QSkeletonMappingPrivateCall0 call = reinterpret_cast<CuteQt3DAnimation_QSkeletonMappingPrivateCall0>(taken[0]);
      call(this, scene, &handled);
      if (handled) return;
    }
    Qt3DCore::QNodePrivate::setScene(scene);
  }

  //  void Qt3DCore::QNodePrivate::update()
  void update() override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DAnimation_QSkeletonMappingPrivateCall1 call = reinterpret_cast<CuteQt3DAnimation_QSkeletonMappingPrivateCall1>(taken[1]);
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
      CuteQt3DAnimation_QSkeletonMappingPrivateCall2 call = reinterpret_cast<CuteQt3DAnimation_QSkeletonMappingPrivateCall2>(taken[2]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DAnimation::QSkeletonMappingPrivate::QSkeletonMappingPrivate()
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QSkeletonMappingPrivate *ritual_ZN13Qt3DAnimation23QSkeletonMappingPrivateC1Ev() {
  return new CuteQt3DAnimation_QSkeletonMappingPrivate();
}

//  QSkeletonMapping *Qt3DAnimation::QSkeletonMappingPrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QSkeletonMapping *ritual_ZN13Qt3DAnimation23QSkeletonMappingPrivate6q_funcEv(
    Qt3DAnimation::QSkeletonMappingPrivate *self) {
  return self->q_func();
}

//  const QSkeletonMapping *Qt3DAnimation::QSkeletonMappingPrivate::q_func()
//      const
extern "C" Q_DECL_EXPORT
const Qt3DAnimation::QSkeletonMapping *ritual_ZNK13Qt3DAnimation23QSkeletonMappingPrivate6q_funcEv(
    const Qt3DAnimation::QSkeletonMappingPrivate *self) {
  return self->q_func();
}

//  a Python function taken by a CuteQt3DAnimation_QSkeletonMappingPrivate,
//      for the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DAnimation_QSkeletonMappingPrivate(
    Qt3DAnimation::QSkeletonMappingPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DAnimation_QSkeletonMappingPrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member Qt3DCore::QAbstractSkeleton *
//      Qt3DAnimation::QSkeletonMappingPrivate::m_skeleton
extern "C" Q_DECL_EXPORT
Qt3DCore::QAbstractSkeleton *ritual_get_13Qt3DAnimation23QSkeletonMappingPrivate10m_skeleton(
    Qt3DAnimation::QSkeletonMappingPrivate *self) {
  return self->m_skeleton;
}

//  writes the data member Qt3DCore::QAbstractSkeleton *
//      Qt3DAnimation::QSkeletonMappingPrivate::m_skeleton
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation23QSkeletonMappingPrivate10m_skeleton(
    Qt3DAnimation::QSkeletonMappingPrivate *self,
    Qt3DCore::QAbstractSkeleton *value) {
  self->m_skeleton = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DAnimation::QSkeletonMappingPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DAnimation_QSkeletonMappingPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DAnimation::QSkeletonMappingPrivate>());
}
