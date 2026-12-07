//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DLogic/6.12.0/Qt3DLogic/private/qframeaction_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <Qt3DLogic/Qt3DLogic>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DLogic/private/qframeaction_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DLogic/qframeaction.h>
#include <Qt3DLogic/private/qframeaction_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/logic/qframeaction.cpp, line 12, as _ZN9Qt3DLogic19QFrameActionPrivateC1Ev
namespace Qt3DLogic {
inline QFrameActionPrivate::QFrameActionPrivate()
    : QComponentPrivate()
{
}
}  // namespace Qt3DLogic
//  -----------------------------------------------------------------------

//  A Qt3DLogic::QFrameActionPrivate that Python can take functions over in. Every Qt3DLogic::QFrameActionPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DLogic_QFrameActionPrivateCall0)(const void *, Qt3DCore::QScene *, int *);
typedef void (*CuteQt3DLogic_QFrameActionPrivateCall1)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DLogic_QFrameActionPrivateCall2)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DLogic_QFrameActionPrivate : public Qt3DLogic::QFrameActionPrivate {
public:
  using Qt3DLogic::QFrameActionPrivate::QFrameActionPrivate;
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
      CuteQt3DLogic_QFrameActionPrivateCall0 call = reinterpret_cast<CuteQt3DLogic_QFrameActionPrivateCall0>(taken[0]);
      call(this, scene, &handled);
      if (handled) return;
    }
    Qt3DCore::QNodePrivate::setScene(scene);
  }

  //  void Qt3DCore::QNodePrivate::update()
  void update() override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DLogic_QFrameActionPrivateCall1 call = reinterpret_cast<CuteQt3DLogic_QFrameActionPrivateCall1>(taken[1]);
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
      CuteQt3DLogic_QFrameActionPrivateCall2 call = reinterpret_cast<CuteQt3DLogic_QFrameActionPrivateCall2>(taken[2]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DLogic::QFrameActionPrivate::QFrameActionPrivate()
extern "C" Q_DECL_EXPORT
Qt3DLogic::QFrameActionPrivate *ritual_ZN9Qt3DLogic19QFrameActionPrivateC1Ev() {
  return new CuteQt3DLogic_QFrameActionPrivate();
}

//  QFrameAction *Qt3DLogic::QFrameActionPrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DLogic::QFrameAction *ritual_ZN9Qt3DLogic19QFrameActionPrivate6q_funcEv(
    Qt3DLogic::QFrameActionPrivate *self) {
  return self->q_func();
}

//  const QFrameAction *Qt3DLogic::QFrameActionPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Qt3DLogic::QFrameAction *ritual_ZNK9Qt3DLogic19QFrameActionPrivate6q_funcEv(
    const Qt3DLogic::QFrameActionPrivate *self) {
  return self->q_func();
}

//  a Python function taken by a CuteQt3DLogic_QFrameActionPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DLogic_QFrameActionPrivate(
    Qt3DLogic::QFrameActionPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DLogic_QFrameActionPrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DLogic::QFrameActionPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DLogic_QFrameActionPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DLogic::QFrameActionPrivate>());
}
