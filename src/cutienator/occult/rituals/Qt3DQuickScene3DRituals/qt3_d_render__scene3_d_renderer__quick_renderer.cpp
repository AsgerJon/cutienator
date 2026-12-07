//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DQuickScene3D/6.12.0/Qt3DQuickScene3D/private/scene3drenderer_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <Qt3DQuickScene3D/Qt3DQuickScene3D>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickScene3D/private/scene3drenderer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qsize.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickScene3D/private/scene3drenderer_p.h>
#include <Qt3DCore/qaspectengine.h>
#include <Qt3DRender/qrenderaspect.h>
#include <QtCore/qthread.h>
#include <QtGui/qopenglcontext.h>
#include <qopenglframebufferobject.h>
#include <QtQuick/qquickwindow.h>
#include <QtGui/rhi/qrhi.h>
#include <Qt3DRender/private/qrenderaspect_p.h>
#include <Qt3DRender/private/abstractrenderer_p.h>
#include <Qt3DCore/private/qaspectengine_p.h>
#include <Qt3DCore/private/qaspectmanager_p.h>
#include <Qt3DCore/private/qchangearbiter_p.h>
#include <Qt3DCore/private/qservicelocator_p.h>
#include <Qt3DQuickScene3D/private/scene3ditem_p.h>
#include <Qt3DQuickScene3D/private/scene3dlogging_p.h>
#include <Qt3DQuickScene3D/private/scene3dsgnode_p.h>
#include <QtQuick/private/qquickwindow_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/quick3d/quick3dscene3d/scene3drenderer.cpp, line 595, as _ZN10Qt3DRender15Scene3DRenderer13QuickRendererD2Ev
namespace Qt3DRender {
inline Scene3DRenderer::QuickRenderer::~QuickRenderer() {}
}  // namespace Qt3DRender

//  from ../qt3d/src/quick3d/quick3dscene3d/scene3drenderer.cpp, line 594, as _ZN10Qt3DRender15Scene3DRenderer13QuickRendererC1Ev
namespace Qt3DRender {
inline Scene3DRenderer::QuickRenderer::QuickRenderer() {}
}  // namespace Qt3DRender
//  -----------------------------------------------------------------------

//  A Qt3DRender::Scene3DRenderer::QuickRenderer that Python can take functions over in. Every Qt3DRender::Scene3DRenderer::QuickRenderer
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DRender_Scene3DRenderer_QuickRendererCall0)(const void *, Qt3DRender::Scene3DRenderer *, Qt3DRender::Render::AbstractRenderer *, int *);
typedef void (*CuteQt3DRender_Scene3DRenderer_QuickRendererCall1)(const void *, Qt3DRender::Scene3DRenderer *, int *);
typedef void (*CuteQt3DRender_Scene3DRenderer_QuickRendererCall2)(const void *, Qt3DRender::Scene3DRenderer *, int *);
typedef void (*CuteQt3DRender_Scene3DRenderer_QuickRendererCall3)(const void *, Qt3DRender::Scene3DRenderer *, int *);
typedef void (*CuteQt3DRender_Scene3DRenderer_QuickRendererCall4)(const void *, Qt3DRender::Scene3DRenderer *, int *);
typedef bool (*CuteQt3DRender_Scene3DRenderer_QuickRendererCall5)(const void *, int *);
class CuteQt3DRender_Scene3DRenderer_QuickRenderer : public Qt3DRender::Scene3DRenderer::QuickRenderer {
public:
  using Qt3DRender::Scene3DRenderer::QuickRenderer::QuickRenderer;
  void *taken[6] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN10Qt3DRender15Scene3DRenderer13QuickRenderer10initializeEPS0_PNS_6Render16AbstractRendererE")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10Qt3DRender15Scene3DRenderer13QuickRenderer17beforeSynchronizeEPS0_")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10Qt3DRender15Scene3DRenderer13QuickRenderer15beforeRenderingEPS0_")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10Qt3DRender15Scene3DRenderer13QuickRenderer25beforeRenderPassRecordingEPS0_")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10Qt3DRender15Scene3DRenderer13QuickRenderer8shutdownEPS0_")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK10Qt3DRender15Scene3DRenderer13QuickRenderer5isYUpEv")) {
      taken[5] = call;
      return true;
    }
    return false;
  }

  //  void Qt3DRender::Scene3DRenderer::QuickRenderer::initialize(Scene3DRe
  //      nderer *scene3DRenderer, Qt3DRender::Render::AbstractRenderer
  //      *renderer)
  void initialize(
      Qt3DRender::Scene3DRenderer *scene3DRenderer,
      Qt3DRender::Render::AbstractRenderer *renderer) override {
    if (taken[0]) {
      int handled = 0;
      CuteQt3DRender_Scene3DRenderer_QuickRendererCall0 call = reinterpret_cast<CuteQt3DRender_Scene3DRenderer_QuickRendererCall0>(taken[0]);
      call(this, scene3DRenderer, renderer, &handled);
      if (handled) return;
    }
  }

  //  void Qt3DRender::Scene3DRenderer::QuickRenderer::beforeSynchronize(Sc
  //      ene3DRenderer *scene3DRenderer)
  void beforeSynchronize(
      Qt3DRender::Scene3DRenderer *scene3DRenderer) override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DRender_Scene3DRenderer_QuickRendererCall1 call = reinterpret_cast<CuteQt3DRender_Scene3DRenderer_QuickRendererCall1>(taken[1]);
      call(this, scene3DRenderer, &handled);
      if (handled) return;
    }
  }

  //  void Qt3DRender::Scene3DRenderer::QuickRenderer::beforeRendering(Scen
  //      e3DRenderer *scene3DRenderer)
  void beforeRendering(
      Qt3DRender::Scene3DRenderer *scene3DRenderer) override {
    if (taken[2]) {
      int handled = 0;
      CuteQt3DRender_Scene3DRenderer_QuickRendererCall2 call = reinterpret_cast<CuteQt3DRender_Scene3DRenderer_QuickRendererCall2>(taken[2]);
      call(this, scene3DRenderer, &handled);
      if (handled) return;
    }
  }

  //  void Qt3DRender::Scene3DRenderer::QuickRenderer::beforeRenderPassReco
  //      rding(Scene3DRenderer *scene3DRenderer)
  void beforeRenderPassRecording(
      Qt3DRender::Scene3DRenderer *scene3DRenderer) override {
    if (taken[3]) {
      int handled = 0;
      CuteQt3DRender_Scene3DRenderer_QuickRendererCall3 call = reinterpret_cast<CuteQt3DRender_Scene3DRenderer_QuickRendererCall3>(taken[3]);
      call(this, scene3DRenderer, &handled);
      if (handled) return;
    }
  }

  //  void
  //      Qt3DRender::Scene3DRenderer::QuickRenderer::shutdown(Scene3DRende
  //      rer *sceneRenderer)
  void shutdown(Qt3DRender::Scene3DRenderer *sceneRenderer) override {
    if (taken[4]) {
      int handled = 0;
      CuteQt3DRender_Scene3DRenderer_QuickRendererCall4 call = reinterpret_cast<CuteQt3DRender_Scene3DRenderer_QuickRendererCall4>(taken[4]);
      call(this, sceneRenderer, &handled);
      if (handled) return;
    }
  }

  //  bool Qt3DRender::Scene3DRenderer::QuickRenderer::isYUp() const
  bool isYUp() const override {
    if (taken[5]) {
      int handled = 0;
      CuteQt3DRender_Scene3DRenderer_QuickRendererCall5 call = reinterpret_cast<CuteQt3DRender_Scene3DRenderer_QuickRendererCall5>(taken[5]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return bool();
  }
};

//  Qt3DRender::Scene3DRenderer::QuickRenderer::QuickRenderer()
extern "C" Q_DECL_EXPORT
Qt3DRender::Scene3DRenderer::QuickRenderer *ritual_ZN10Qt3DRender15Scene3DRenderer13QuickRendererC1Ev() {
  return new CuteQt3DRender_Scene3DRenderer_QuickRenderer();
}

//  Qt3DRender::Scene3DRenderer::QuickRenderer::~QuickRenderer()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender15Scene3DRenderer13QuickRendererD1Ev(
    Qt3DRender::Scene3DRenderer::QuickRenderer *self) {
  delete self;
}

//  void
//      Qt3DRender::Scene3DRenderer::QuickRenderer::initialize(Scene3DRendere
//      r *scene3DRenderer, Qt3DRender::Render::AbstractRenderer *renderer)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender15Scene3DRenderer13QuickRenderer10initializeEPS0_PNS_6Render16AbstractRendererE(
    Qt3DRender::Scene3DRenderer::QuickRenderer *self,
    Qt3DRender::Scene3DRenderer *scene3DRenderer,
    Qt3DRender::Render::AbstractRenderer *renderer) {
  self->initialize(scene3DRenderer, renderer);
}

//  void Qt3DRender::Scene3DRenderer::QuickRenderer::beforeSynchronize(Scene3
//      DRenderer *scene3DRenderer)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender15Scene3DRenderer13QuickRenderer17beforeSynchronizeEPS0_(
    Qt3DRender::Scene3DRenderer::QuickRenderer *self,
    Qt3DRender::Scene3DRenderer *scene3DRenderer) {
  self->beforeSynchronize(scene3DRenderer);
}

//  void Qt3DRender::Scene3DRenderer::QuickRenderer::beforeRendering(Scene3DR
//      enderer *scene3DRenderer)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender15Scene3DRenderer13QuickRenderer15beforeRenderingEPS0_(
    Qt3DRender::Scene3DRenderer::QuickRenderer *self,
    Qt3DRender::Scene3DRenderer *scene3DRenderer) {
  self->beforeRendering(scene3DRenderer);
}

//  void Qt3DRender::Scene3DRenderer::QuickRenderer::beforeRenderPassRecordin
//      g(Scene3DRenderer *scene3DRenderer)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender15Scene3DRenderer13QuickRenderer25beforeRenderPassRecordingEPS0_(
    Qt3DRender::Scene3DRenderer::QuickRenderer *self,
    Qt3DRender::Scene3DRenderer *scene3DRenderer) {
  self->beforeRenderPassRecording(scene3DRenderer);
}

//  void Qt3DRender::Scene3DRenderer::QuickRenderer::shutdown(Scene3DRenderer
//      *sceneRenderer)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender15Scene3DRenderer13QuickRenderer8shutdownEPS0_(
    Qt3DRender::Scene3DRenderer::QuickRenderer *self,
    Qt3DRender::Scene3DRenderer *sceneRenderer) {
  self->shutdown(sceneRenderer);
}

//  bool Qt3DRender::Scene3DRenderer::QuickRenderer::isYUp() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10Qt3DRender15Scene3DRenderer13QuickRenderer5isYUpEv(
    const Qt3DRender::Scene3DRenderer::QuickRenderer *self) {
  return self->isYUp();
}

//  reads the data member bool
//      Qt3DRender::Scene3DRenderer::QuickRenderer::m_lastMultisample
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DRender15Scene3DRenderer13QuickRenderer17m_lastMultisample(
    Qt3DRender::Scene3DRenderer::QuickRenderer *self) {
  return self->m_lastMultisample;
}

//  writes the data member bool
//      Qt3DRender::Scene3DRenderer::QuickRenderer::m_lastMultisample
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender15Scene3DRenderer13QuickRenderer17m_lastMultisample(
    Qt3DRender::Scene3DRenderer::QuickRenderer *self,
    bool value) {
  self->m_lastMultisample = value;
}

//  reads the data member QSize
//      Qt3DRender::Scene3DRenderer::QuickRenderer::m_lastSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_10Qt3DRender15Scene3DRenderer13QuickRenderer10m_lastSize(
    Qt3DRender::Scene3DRenderer::QuickRenderer *self) {
  return &self->m_lastSize;
}

//  writes the data member QSize
//      Qt3DRender::Scene3DRenderer::QuickRenderer::m_lastSize
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender15Scene3DRenderer13QuickRenderer10m_lastSize(
    Qt3DRender::Scene3DRenderer::QuickRenderer *self,
    const QSize *value) {
  self->m_lastSize = *value;
}

//  reads the data member Qt3DRender::Render::AbstractRenderer *
//      Qt3DRender::Scene3DRenderer::QuickRenderer::m_renderer
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::AbstractRenderer *ritual_get_10Qt3DRender15Scene3DRenderer13QuickRenderer10m_renderer(
    Qt3DRender::Scene3DRenderer::QuickRenderer *self) {
  return self->m_renderer;
}

//  writes the data member Qt3DRender::Render::AbstractRenderer *
//      Qt3DRender::Scene3DRenderer::QuickRenderer::m_renderer
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender15Scene3DRenderer13QuickRenderer10m_renderer(
    Qt3DRender::Scene3DRenderer::QuickRenderer *self,
    Qt3DRender::Render::AbstractRenderer *value) {
  self->m_renderer = value;
}

//  a Python function taken by a
//      CuteQt3DRender_Scene3DRenderer_QuickRenderer, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_Scene3DRenderer_QuickRenderer(
    Qt3DRender::Scene3DRenderer::QuickRenderer *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_Scene3DRenderer_QuickRenderer *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Scene3DRenderer::QuickRenderer, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Scene3DRenderer_QuickRenderer() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Scene3DRenderer::QuickRenderer>());
}
