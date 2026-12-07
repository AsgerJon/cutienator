//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DAnimation/6.12.0/Qt3DAnimation/private/qadditiveclipblend_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DAnimation/private/qt3danimation_global_p.h>
#include <Qt3DAnimation/Qt3DAnimation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DAnimation/private/qadditiveclipblend_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DAnimation/qabstractclipblendnode.h>
#include <Qt3DAnimation/private/qabstractclipblendnode_p.h>
#include <Qt3DAnimation/qadditiveclipblend.h>
#include <Qt3DAnimation/private/qadditiveclipblend_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/animation/frontend/qabstractclipblendnode.cpp, line 11, as _ZN13Qt3DAnimation29QAbstractClipBlendNodePrivateC2Ev
namespace Qt3DAnimation {
inline QAbstractClipBlendNodePrivate::QAbstractClipBlendNodePrivate()
    : Qt3DCore::QNodePrivate()
{
}
}  // namespace Qt3DAnimation

//  from ../qt3d/src/animation/frontend/qadditiveclipblend.cpp, line 82, as _ZN13Qt3DAnimation25QAdditiveClipBlendPrivateC1Ev
namespace Qt3DAnimation {
inline QAdditiveClipBlendPrivate::QAdditiveClipBlendPrivate()
    : QAbstractClipBlendNodePrivate()
    , m_baseClip(nullptr)
    , m_additiveClip(nullptr)
    , m_additiveFactor(0.0f)
{
}
}  // namespace Qt3DAnimation
//  -----------------------------------------------------------------------

//  A Qt3DAnimation::QAdditiveClipBlendPrivate that Python can take functions over in. Every Qt3DAnimation::QAdditiveClipBlendPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DAnimation_QAdditiveClipBlendPrivateCall0)(const void *, Qt3DCore::QScene *, int *);
typedef void (*CuteQt3DAnimation_QAdditiveClipBlendPrivateCall1)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DAnimation_QAdditiveClipBlendPrivateCall2)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DAnimation_QAdditiveClipBlendPrivate : public Qt3DAnimation::QAdditiveClipBlendPrivate {
public:
  using Qt3DAnimation::QAdditiveClipBlendPrivate::QAdditiveClipBlendPrivate;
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
      CuteQt3DAnimation_QAdditiveClipBlendPrivateCall0 call = reinterpret_cast<CuteQt3DAnimation_QAdditiveClipBlendPrivateCall0>(taken[0]);
      call(this, scene, &handled);
      if (handled) return;
    }
    Qt3DCore::QNodePrivate::setScene(scene);
  }

  //  void Qt3DCore::QNodePrivate::update()
  void update() override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DAnimation_QAdditiveClipBlendPrivateCall1 call = reinterpret_cast<CuteQt3DAnimation_QAdditiveClipBlendPrivateCall1>(taken[1]);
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
      CuteQt3DAnimation_QAdditiveClipBlendPrivateCall2 call = reinterpret_cast<CuteQt3DAnimation_QAdditiveClipBlendPrivateCall2>(taken[2]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DAnimation::QAdditiveClipBlendPrivate::QAdditiveClipBlendPrivate()
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QAdditiveClipBlendPrivate *ritual_ZN13Qt3DAnimation25QAdditiveClipBlendPrivateC1Ev() {
  return new CuteQt3DAnimation_QAdditiveClipBlendPrivate();
}

//  QAdditiveClipBlend *Qt3DAnimation::QAdditiveClipBlendPrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QAdditiveClipBlend *ritual_ZN13Qt3DAnimation25QAdditiveClipBlendPrivate6q_funcEv(
    Qt3DAnimation::QAdditiveClipBlendPrivate *self) {
  return self->q_func();
}

//  const QAdditiveClipBlend
//      *Qt3DAnimation::QAdditiveClipBlendPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Qt3DAnimation::QAdditiveClipBlend *ritual_ZNK13Qt3DAnimation25QAdditiveClipBlendPrivate6q_funcEv(
    const Qt3DAnimation::QAdditiveClipBlendPrivate *self) {
  return self->q_func();
}

//  a Python function taken by a CuteQt3DAnimation_QAdditiveClipBlendPrivate,
//      for the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DAnimation_QAdditiveClipBlendPrivate(
    Qt3DAnimation::QAdditiveClipBlendPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DAnimation_QAdditiveClipBlendPrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member Qt3DAnimation::QAbstractClipBlendNode *
//      Qt3DAnimation::QAdditiveClipBlendPrivate::m_baseClip
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QAbstractClipBlendNode *ritual_get_13Qt3DAnimation25QAdditiveClipBlendPrivate10m_baseClip(
    Qt3DAnimation::QAdditiveClipBlendPrivate *self) {
  return self->m_baseClip;
}

//  writes the data member Qt3DAnimation::QAbstractClipBlendNode *
//      Qt3DAnimation::QAdditiveClipBlendPrivate::m_baseClip
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation25QAdditiveClipBlendPrivate10m_baseClip(
    Qt3DAnimation::QAdditiveClipBlendPrivate *self,
    Qt3DAnimation::QAbstractClipBlendNode *value) {
  self->m_baseClip = value;
}

//  reads the data member Qt3DAnimation::QAbstractClipBlendNode *
//      Qt3DAnimation::QAdditiveClipBlendPrivate::m_additiveClip
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QAbstractClipBlendNode *ritual_get_13Qt3DAnimation25QAdditiveClipBlendPrivate14m_additiveClip(
    Qt3DAnimation::QAdditiveClipBlendPrivate *self) {
  return self->m_additiveClip;
}

//  writes the data member Qt3DAnimation::QAbstractClipBlendNode *
//      Qt3DAnimation::QAdditiveClipBlendPrivate::m_additiveClip
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation25QAdditiveClipBlendPrivate14m_additiveClip(
    Qt3DAnimation::QAdditiveClipBlendPrivate *self,
    Qt3DAnimation::QAbstractClipBlendNode *value) {
  self->m_additiveClip = value;
}

//  reads the data member float
//      Qt3DAnimation::QAdditiveClipBlendPrivate::m_additiveFactor
extern "C" Q_DECL_EXPORT
float ritual_get_13Qt3DAnimation25QAdditiveClipBlendPrivate16m_additiveFactor(
    Qt3DAnimation::QAdditiveClipBlendPrivate *self) {
  return self->m_additiveFactor;
}

//  writes the data member float
//      Qt3DAnimation::QAdditiveClipBlendPrivate::m_additiveFactor
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation25QAdditiveClipBlendPrivate16m_additiveFactor(
    Qt3DAnimation::QAdditiveClipBlendPrivate *self,
    float value) {
  self->m_additiveFactor = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DAnimation::QAdditiveClipBlendPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DAnimation_QAdditiveClipBlendPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DAnimation::QAdditiveClipBlendPrivate>());
}
