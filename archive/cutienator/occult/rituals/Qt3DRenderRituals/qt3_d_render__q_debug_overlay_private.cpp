//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qdebugoverlay_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qdebugoverlay_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/qdebugoverlay.h>
#include <Qt3DRender/private/qdebugoverlay_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/render/framegraph/qdebugoverlay.cpp, line 43, as _ZN10Qt3DRender20QDebugOverlayPrivateC1Ev
namespace Qt3DRender {
inline QDebugOverlayPrivate::QDebugOverlayPrivate()
    : QFrameGraphNodePrivate()
{
}
}  // namespace Qt3DRender

//  from ../qt3d/src/render/framegraph/qdebugoverlay.cpp, line 51, as _ZN10Qt3DRender20QDebugOverlayPrivateD1Ev
namespace Qt3DRender {
inline QDebugOverlayPrivate::~QDebugOverlayPrivate() = default;
}  // namespace Qt3DRender
//  -----------------------------------------------------------------------

//  A Qt3DRender::QDebugOverlayPrivate that Python can take functions over in. Every Qt3DRender::QDebugOverlayPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DRender_QDebugOverlayPrivateCall0)(const void *, Qt3DCore::QScene *, int *);
typedef void (*CuteQt3DRender_QDebugOverlayPrivateCall1)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DRender_QDebugOverlayPrivateCall2)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DRender_QDebugOverlayPrivate : public Qt3DRender::QDebugOverlayPrivate {
public:
  using Qt3DRender::QDebugOverlayPrivate::QDebugOverlayPrivate;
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
      CuteQt3DRender_QDebugOverlayPrivateCall0 call = reinterpret_cast<CuteQt3DRender_QDebugOverlayPrivateCall0>(taken[0]);
      call(this, scene, &handled);
      if (handled) return;
    }
    Qt3DCore::QNodePrivate::setScene(scene);
  }

  //  void Qt3DCore::QNodePrivate::update()
  void update() override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DRender_QDebugOverlayPrivateCall1 call = reinterpret_cast<CuteQt3DRender_QDebugOverlayPrivateCall1>(taken[1]);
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
      CuteQt3DRender_QDebugOverlayPrivateCall2 call = reinterpret_cast<CuteQt3DRender_QDebugOverlayPrivateCall2>(taken[2]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DRender::QDebugOverlayPrivate::QDebugOverlayPrivate()
extern "C" Q_DECL_EXPORT
Qt3DRender::QDebugOverlayPrivate *ritual_ZN10Qt3DRender20QDebugOverlayPrivateC1Ev() {
  return new CuteQt3DRender_QDebugOverlayPrivate();
}

//  Qt3DRender::QDebugOverlayPrivate::~QDebugOverlayPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender20QDebugOverlayPrivateD1Ev(
    Qt3DRender::QDebugOverlayPrivate *self) {
  delete self;
}

//  QDebugOverlay *Qt3DRender::QDebugOverlayPrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DRender::QDebugOverlay *ritual_ZN10Qt3DRender20QDebugOverlayPrivate6q_funcEv(
    Qt3DRender::QDebugOverlayPrivate *self) {
  return self->q_func();
}

//  const QDebugOverlay *Qt3DRender::QDebugOverlayPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Qt3DRender::QDebugOverlay *ritual_ZNK10Qt3DRender20QDebugOverlayPrivate6q_funcEv(
    const Qt3DRender::QDebugOverlayPrivate *self) {
  return self->q_func();
}

//  a Python function taken by a CuteQt3DRender_QDebugOverlayPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_QDebugOverlayPrivate(
    Qt3DRender::QDebugOverlayPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_QDebugOverlayPrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::QDebugOverlayPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_QDebugOverlayPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::QDebugOverlayPrivate>());
}
