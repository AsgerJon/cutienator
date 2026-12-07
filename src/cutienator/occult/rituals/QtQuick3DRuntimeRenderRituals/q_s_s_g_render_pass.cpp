//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderpass_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrenderpass_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrenderpass_p.h>
#include <QtQuick3DRuntimeRender/private/qssgrhiquadrenderer_p.h>
#include <QtQuick3DRuntimeRender/private/qssglayerrenderdata_p.h>
#include <QtQuick3DRuntimeRender/private/qssgdebugdrawsystem_p.h>
#include <QtQuick3DRuntimeRender/private/qssgrenderhelpers_p.h>
#include <QtQuick3DRuntimeRender/private/qssgrendercommands_p.h>
#include <QtQuick/private/qsgrenderer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtquick3d/src/runtimerender/rendererimpl/qssgrenderpass.cpp, line 52, as _ZN14QSSGRenderPassD2Ev
inline QSSGRenderPass::~QSSGRenderPass()
{

}
//  -----------------------------------------------------------------------

//  A QSSGRenderPass that Python can take functions over in. Every QSSGRenderPass
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQSSGRenderPassCall0)(const void *, QSSGRenderer *, QSSGLayerRenderData *, int *);
typedef void (*CuteQSSGRenderPassCall1)(const void *, QSSGRenderer *, int *);
typedef int (*CuteQSSGRenderPassCall2)(const void *, int *);
typedef void (*CuteQSSGRenderPassCall3)(const void *, int *);
class CuteQSSGRenderPass : public QSSGRenderPass {
public:
  using QSSGRenderPass::QSSGRenderPass;
  void *taken[4] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN14QSSGRenderPass10renderPrepER12QSSGRendererR19QSSGLayerRenderData")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QSSGRenderPass10renderPassER12QSSGRenderer")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK14QSSGRenderPass8passTypeEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QSSGRenderPass13resetForFrameEv")) {
      taken[3] = call;
      return true;
    }
    return false;
  }

  //  void QSSGRenderPass::renderPrep(QSSGRenderer &renderer,
  //      QSSGLayerRenderData &data)
  void renderPrep(
      QSSGRenderer &renderer,
      QSSGLayerRenderData &data) override {
    if (taken[0]) {
      int handled = 0;
      CuteQSSGRenderPassCall0 call = reinterpret_cast<CuteQSSGRenderPassCall0>(taken[0]);
      call(this, &renderer, &data, &handled);
      if (handled) return;
    }
  }

  //  void QSSGRenderPass::renderPass(QSSGRenderer &renderer)
  void renderPass(QSSGRenderer &renderer) override {
    if (taken[1]) {
      int handled = 0;
      CuteQSSGRenderPassCall1 call = reinterpret_cast<CuteQSSGRenderPassCall1>(taken[1]);
      call(this, &renderer, &handled);
      if (handled) return;
    }
  }

  //  Type QSSGRenderPass::passType() const
  QSSGRenderPass::Type passType() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQSSGRenderPassCall2 call = reinterpret_cast<CuteQSSGRenderPassCall2>(taken[2]);
      int given = call(this, &handled);
      if (handled) return static_cast<QSSGRenderPass::Type>(given);
    }
    return QSSGRenderPass::Type();
  }

  //  void QSSGRenderPass::resetForFrame()
  void resetForFrame() override {
    if (taken[3]) {
      int handled = 0;
      CuteQSSGRenderPassCall3 call = reinterpret_cast<CuteQSSGRenderPassCall3>(taken[3]);
      call(this, &handled);
      if (handled) return;
    }
  }
};

//  QSSGRenderPass::~QSSGRenderPass()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QSSGRenderPassD1Ev(QSSGRenderPass *self) {
  delete self;
}

//  void QSSGRenderPass::renderPrep(QSSGRenderer &renderer,
//      QSSGLayerRenderData &data)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QSSGRenderPass10renderPrepER12QSSGRendererR19QSSGLayerRenderData(
    QSSGRenderPass *self,
    QSSGRenderer *renderer,
    QSSGLayerRenderData *data) {
  self->renderPrep(*renderer, *data);
}

//  void QSSGRenderPass::renderPass(QSSGRenderer &renderer)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QSSGRenderPass10renderPassER12QSSGRenderer(
    QSSGRenderPass *self,
    QSSGRenderer *renderer) {
  self->renderPass(*renderer);
}

//  Type QSSGRenderPass::passType() const
extern "C" Q_DECL_EXPORT
QSSGRenderPass::Type ritual_ZNK14QSSGRenderPass8passTypeEv(
    const QSSGRenderPass *self) {
  return self->passType();
}

//  void QSSGRenderPass::resetForFrame()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QSSGRenderPass13resetForFrameEv(QSSGRenderPass *self) {
  self->resetForFrame();
}

//  a Python function taken by a CuteQSSGRenderPass, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSSGRenderPass(
    QSSGRenderPass *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSSGRenderPass *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QSSGRenderPass::QSSGRenderPass()
extern "C" Q_DECL_EXPORT
QSSGRenderPass *ritual_ZN14QSSGRenderPassC1Ev() {
  return new CuteQSSGRenderPass();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRenderPass, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRenderPass() {
  return new QMetaType(QMetaType::fromType<QSSGRenderPass>());
}
