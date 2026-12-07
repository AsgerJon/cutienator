//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DExtras/6.12.0/Qt3DExtras/private/qforwardrenderer_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <Qt3DExtras/Qt3DExtras>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DExtras/private/qforwardrenderer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DExtras/qforwardrenderer.h>
#include <Qt3DExtras/private/qforwardrenderer_p.h>
#include <Qt3DCore/qentity.h>
#include <Qt3DRender/qviewport.h>
#include <Qt3DRender/qcameraselector.h>
#include <Qt3DRender/qclearbuffers.h>
#include <Qt3DRender/qfilterkey.h>
#include <Qt3DRender/qfrustumculling.h>
#include <Qt3DRender/qrendersurfaceselector.h>
#include <Qt3DRender/qdebugoverlay.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/extras/defaults/qforwardrenderer.cpp, line 16, as local:qforwardrenderer.cpp:initResources
static void initResources()
{
#ifdef QT_STATIC
    Q_INIT_RESOURCE(extras);
#endif
}

//  from ../qt3d/src/extras/defaults/qforwardrenderer.cpp, line 29, as _ZN10Qt3DExtras23QForwardRendererPrivateC1Ev
namespace Qt3DExtras {
using namespace Qt3DRender;
inline QForwardRendererPrivate::QForwardRendererPrivate()
    : QTechniqueFilterPrivate()
    , m_surfaceSelector(new QRenderSurfaceSelector)
    , m_viewport(new QViewport())
    , m_cameraSelector(new QCameraSelector())
    , m_clearBuffer(new QClearBuffers())
    , m_frustumCulling(new QFrustumCulling())
    , m_debugOverlay(new QDebugOverlay())
{
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/defaults/qforwardrenderer.cpp, line 40, as _ZN10Qt3DExtras23QForwardRendererPrivate4initEv
namespace Qt3DExtras {
using namespace Qt3DRender;
inline void QForwardRendererPrivate::init()
{
    Q_Q(QForwardRenderer);

    initResources();

    m_debugOverlay->setParent(m_frustumCulling);
    m_debugOverlay->setEnabled(false);
    m_frustumCulling->setParent(m_clearBuffer);
    m_clearBuffer->setParent(m_cameraSelector);
    m_cameraSelector->setParent(m_viewport);
    m_viewport->setParent(m_surfaceSelector);
    m_surfaceSelector->setParent(q);

    m_viewport->setNormalizedRect(QRectF(0.0, 0.0, 1.0, 1.0));
    m_clearBuffer->setClearColor(Qt::white);
    m_clearBuffer->setBuffers(QClearBuffers::ColorDepthBuffer);

    QFilterKey *forwardRenderingStyle = new QFilterKey(q);
    forwardRenderingStyle->setName(QStringLiteral("renderingStyle"));
    forwardRenderingStyle->setValue(QStringLiteral("forward"));
    q->addMatch(forwardRenderingStyle);
}
}  // namespace Qt3DExtras
//  -----------------------------------------------------------------------

//  A Qt3DExtras::QForwardRendererPrivate that Python can take functions over in. Every Qt3DExtras::QForwardRendererPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DExtras_QForwardRendererPrivateCall0)(const void *, Qt3DCore::QScene *, int *);
typedef void (*CuteQt3DExtras_QForwardRendererPrivateCall1)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DExtras_QForwardRendererPrivateCall2)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DExtras_QForwardRendererPrivate : public Qt3DExtras::QForwardRendererPrivate {
public:
  using Qt3DExtras::QForwardRendererPrivate::QForwardRendererPrivate;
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
      CuteQt3DExtras_QForwardRendererPrivateCall0 call = reinterpret_cast<CuteQt3DExtras_QForwardRendererPrivateCall0>(taken[0]);
      call(this, scene, &handled);
      if (handled) return;
    }
    Qt3DCore::QNodePrivate::setScene(scene);
  }

  //  void Qt3DCore::QNodePrivate::update()
  void update() override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DExtras_QForwardRendererPrivateCall1 call = reinterpret_cast<CuteQt3DExtras_QForwardRendererPrivateCall1>(taken[1]);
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
      CuteQt3DExtras_QForwardRendererPrivateCall2 call = reinterpret_cast<CuteQt3DExtras_QForwardRendererPrivateCall2>(taken[2]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DExtras::QForwardRendererPrivate::QForwardRendererPrivate()
extern "C" Q_DECL_EXPORT
Qt3DExtras::QForwardRendererPrivate *ritual_ZN10Qt3DExtras23QForwardRendererPrivateC1Ev() {
  return new CuteQt3DExtras_QForwardRendererPrivate();
}

//  void Qt3DExtras::QForwardRendererPrivate::init()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras23QForwardRendererPrivate4initEv(
    Qt3DExtras::QForwardRendererPrivate *self) {
  self->init();
}

//  QForwardRenderer *Qt3DExtras::QForwardRendererPrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DExtras::QForwardRenderer *ritual_ZN10Qt3DExtras23QForwardRendererPrivate6q_funcEv(
    Qt3DExtras::QForwardRendererPrivate *self) {
  return self->q_func();
}

//  const QForwardRenderer *Qt3DExtras::QForwardRendererPrivate::q_func()
//      const
extern "C" Q_DECL_EXPORT
const Qt3DExtras::QForwardRenderer *ritual_ZNK10Qt3DExtras23QForwardRendererPrivate6q_funcEv(
    const Qt3DExtras::QForwardRendererPrivate *self) {
  return self->q_func();
}

//  a Python function taken by a CuteQt3DExtras_QForwardRendererPrivate, for
//      the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DExtras_QForwardRendererPrivate(
    Qt3DExtras::QForwardRendererPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DExtras_QForwardRendererPrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member Qt3DRender::QRenderSurfaceSelector *
//      Qt3DExtras::QForwardRendererPrivate::m_surfaceSelector
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderSurfaceSelector *ritual_get_10Qt3DExtras23QForwardRendererPrivate17m_surfaceSelector(
    Qt3DExtras::QForwardRendererPrivate *self) {
  return self->m_surfaceSelector;
}

//  writes the data member Qt3DRender::QRenderSurfaceSelector *
//      Qt3DExtras::QForwardRendererPrivate::m_surfaceSelector
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras23QForwardRendererPrivate17m_surfaceSelector(
    Qt3DExtras::QForwardRendererPrivate *self,
    Qt3DRender::QRenderSurfaceSelector *value) {
  self->m_surfaceSelector = value;
}

//  reads the data member Qt3DRender::QViewport *
//      Qt3DExtras::QForwardRendererPrivate::m_viewport
extern "C" Q_DECL_EXPORT
Qt3DRender::QViewport *ritual_get_10Qt3DExtras23QForwardRendererPrivate10m_viewport(
    Qt3DExtras::QForwardRendererPrivate *self) {
  return self->m_viewport;
}

//  writes the data member Qt3DRender::QViewport *
//      Qt3DExtras::QForwardRendererPrivate::m_viewport
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras23QForwardRendererPrivate10m_viewport(
    Qt3DExtras::QForwardRendererPrivate *self,
    Qt3DRender::QViewport *value) {
  self->m_viewport = value;
}

//  reads the data member Qt3DRender::QCameraSelector *
//      Qt3DExtras::QForwardRendererPrivate::m_cameraSelector
extern "C" Q_DECL_EXPORT
Qt3DRender::QCameraSelector *ritual_get_10Qt3DExtras23QForwardRendererPrivate16m_cameraSelector(
    Qt3DExtras::QForwardRendererPrivate *self) {
  return self->m_cameraSelector;
}

//  writes the data member Qt3DRender::QCameraSelector *
//      Qt3DExtras::QForwardRendererPrivate::m_cameraSelector
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras23QForwardRendererPrivate16m_cameraSelector(
    Qt3DExtras::QForwardRendererPrivate *self,
    Qt3DRender::QCameraSelector *value) {
  self->m_cameraSelector = value;
}

//  reads the data member Qt3DRender::QClearBuffers *
//      Qt3DExtras::QForwardRendererPrivate::m_clearBuffer
extern "C" Q_DECL_EXPORT
Qt3DRender::QClearBuffers *ritual_get_10Qt3DExtras23QForwardRendererPrivate13m_clearBuffer(
    Qt3DExtras::QForwardRendererPrivate *self) {
  return self->m_clearBuffer;
}

//  writes the data member Qt3DRender::QClearBuffers *
//      Qt3DExtras::QForwardRendererPrivate::m_clearBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras23QForwardRendererPrivate13m_clearBuffer(
    Qt3DExtras::QForwardRendererPrivate *self,
    Qt3DRender::QClearBuffers *value) {
  self->m_clearBuffer = value;
}

//  reads the data member Qt3DRender::QFrustumCulling *
//      Qt3DExtras::QForwardRendererPrivate::m_frustumCulling
extern "C" Q_DECL_EXPORT
Qt3DRender::QFrustumCulling *ritual_get_10Qt3DExtras23QForwardRendererPrivate16m_frustumCulling(
    Qt3DExtras::QForwardRendererPrivate *self) {
  return self->m_frustumCulling;
}

//  writes the data member Qt3DRender::QFrustumCulling *
//      Qt3DExtras::QForwardRendererPrivate::m_frustumCulling
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras23QForwardRendererPrivate16m_frustumCulling(
    Qt3DExtras::QForwardRendererPrivate *self,
    Qt3DRender::QFrustumCulling *value) {
  self->m_frustumCulling = value;
}

//  reads the data member Qt3DRender::QDebugOverlay *
//      Qt3DExtras::QForwardRendererPrivate::m_debugOverlay
extern "C" Q_DECL_EXPORT
Qt3DRender::QDebugOverlay *ritual_get_10Qt3DExtras23QForwardRendererPrivate14m_debugOverlay(
    Qt3DExtras::QForwardRendererPrivate *self) {
  return self->m_debugOverlay;
}

//  writes the data member Qt3DRender::QDebugOverlay *
//      Qt3DExtras::QForwardRendererPrivate::m_debugOverlay
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras23QForwardRendererPrivate14m_debugOverlay(
    Qt3DExtras::QForwardRendererPrivate *self,
    Qt3DRender::QDebugOverlay *value) {
  self->m_debugOverlay = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DExtras::QForwardRendererPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DExtras_QForwardRendererPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DExtras::QForwardRendererPrivate>());
}
