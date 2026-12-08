//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgtexturematerial_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgtexturematerial_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgtexturematerial_p.h>
#include <QtQuick/private/qsgtexture_p.h>
#include <QtGui/rhi/qrhi.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quick/scenegraph/util/qsgtexturematerial.cpp, line 343, as _ZN27QSGTextureMaterialRhiShaderC1Ei
inline QSGTextureMaterialRhiShader::QSGTextureMaterialRhiShader(int viewCount)
    : QSGOpaqueTextureMaterialRhiShader(viewCount)
{
    setShaderFileName(VertexStage, QStringLiteral(":/qt-project.org/scenegraph/shaders_ng/texture.vert.qsb"), viewCount);
    setShaderFileName(FragmentStage, QStringLiteral(":/qt-project.org/scenegraph/shaders_ng/texture.frag.qsb"), viewCount);
}

//  from ../qtdeclarative/src/quick/scenegraph/util/qsgtexturematerial.cpp, line 350, as _ZN27QSGTextureMaterialRhiShader17updateUniformDataERN17QSGMaterialShader11RenderStateEP11QSGMaterialS4_
inline bool QSGTextureMaterialRhiShader::updateUniformData(RenderState &state, QSGMaterial *newMaterial, QSGMaterial *oldMaterial)
{
    bool changed = false;
    QByteArray *buf = state.uniformData();
    const int shaderMatrixCount = newMaterial->viewCount();

    if (state.isOpacityDirty()) {
        const float opacity = state.opacity();
        memcpy(buf->data() + 64 * shaderMatrixCount, &opacity, 4);
        changed = true;
    }

    changed |= QSGOpaqueTextureMaterialRhiShader::updateUniformData(state, newMaterial, oldMaterial);

    return changed;
}
//  -----------------------------------------------------------------------

//  A QSGTextureMaterialRhiShader that Python can take functions over in. Every QSGTextureMaterialRhiShader
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQSGTextureMaterialRhiShaderCall0)(const void *, QSGMaterialShader::RenderState *, QSGMaterial *, QSGMaterial *, int *);
typedef void (*CuteQSGTextureMaterialRhiShaderCall1)(const void *, QSGMaterialShader::RenderState *, int, QSGTexture **, QSGMaterial *, QSGMaterial *, int *);
typedef bool (*CuteQSGTextureMaterialRhiShaderCall2)(const void *, QSGMaterialShader::RenderState *, QSGMaterialShader::GraphicsPipelineState *, QSGMaterial *, QSGMaterial *, int *);
class CuteQSGTextureMaterialRhiShader : public QSGTextureMaterialRhiShader {
public:
  using QSGTextureMaterialRhiShader::QSGTextureMaterialRhiShader;
  void *taken[3] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN17QSGMaterialShader17updateUniformDataERNS_11RenderStateEP11QSGMaterialS3_")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QSGMaterialShader18updateSampledImageERNS_11RenderStateEiPP10QSGTextureP11QSGMaterialS6_")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QSGMaterialShader27updateGraphicsPipelineStateERNS_11RenderStateEPNS_21GraphicsPipelineStateEP11QSGMaterialS5_")) {
      taken[2] = call;
      return true;
    }
    return false;
  }

  //  bool QSGTextureMaterialRhiShader::updateUniformData(RenderState
  //      &state, QSGMaterial *newMaterial, QSGMaterial *oldMaterial)
  bool updateUniformData(
      QSGMaterialShader::RenderState &state,
      QSGMaterial *newMaterial,
      QSGMaterial *oldMaterial) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQSGTextureMaterialRhiShaderCall0 cuteCall = reinterpret_cast<CuteQSGTextureMaterialRhiShaderCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, &state, newMaterial, oldMaterial, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSGTextureMaterialRhiShader::updateUniformData(state, newMaterial, oldMaterial);
  }

  //  void
  //      QSGOpaqueTextureMaterialRhiShader::updateSampledImage(RenderState
  //      &state, int binding, QSGTexture **texture, QSGMaterial
  //      *newMaterial, QSGMaterial *oldMaterial)
  void updateSampledImage(
      QSGMaterialShader::RenderState &state,
      int binding,
      QSGTexture **texture,
      QSGMaterial *newMaterial,
      QSGMaterial *oldMaterial) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQSGTextureMaterialRhiShaderCall1 cuteCall = reinterpret_cast<CuteQSGTextureMaterialRhiShaderCall1>(taken[1]);
      cuteCall(this, &state, binding, texture, newMaterial, oldMaterial, &cuteHandled);
      if (cuteHandled) return;
    }
    QSGOpaqueTextureMaterialRhiShader::updateSampledImage(state, binding, texture, newMaterial, oldMaterial);
  }

  //  bool QSGMaterialShader::updateGraphicsPipelineState(RenderState
  //      &state, GraphicsPipelineState *ps, QSGMaterial *newMaterial,
  //      QSGMaterial *oldMaterial)
  bool updateGraphicsPipelineState(
      QSGMaterialShader::RenderState &state,
      QSGMaterialShader::GraphicsPipelineState *ps,
      QSGMaterial *newMaterial,
      QSGMaterial *oldMaterial) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQSGTextureMaterialRhiShaderCall2 cuteCall = reinterpret_cast<CuteQSGTextureMaterialRhiShaderCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, &state, ps, newMaterial, oldMaterial, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSGMaterialShader::updateGraphicsPipelineState(state, ps, newMaterial, oldMaterial);
  }
};

//  QSGTextureMaterialRhiShader::QSGTextureMaterialRhiShader(int viewCount)
extern "C" Q_DECL_EXPORT
QSGTextureMaterialRhiShader *ritual_ZN27QSGTextureMaterialRhiShaderC1Ei(
    int viewCount) {
  return new CuteQSGTextureMaterialRhiShader(viewCount);
}

//  bool QSGTextureMaterialRhiShader::updateUniformData(RenderState &state,
//      QSGMaterial *newMaterial, QSGMaterial *oldMaterial)
extern "C" Q_DECL_EXPORT
bool ritual_ZN27QSGTextureMaterialRhiShader17updateUniformDataERN17QSGMaterialShader11RenderStateEP11QSGMaterialS4_(
    QSGTextureMaterialRhiShader *self,
    QSGMaterialShader::RenderState *state,
    QSGMaterial *newMaterial,
    QSGMaterial *oldMaterial) {
  return self->updateUniformData(*state, newMaterial, oldMaterial);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  bool QSGTextureMaterialRhiShader::updateUniformData(RenderState &state,
//      QSGMaterial *newMaterial, QSGMaterial *oldMaterial)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN27QSGTextureMaterialRhiShader17updateUniformDataERN17QSGMaterialShader11RenderStateEP11QSGMaterialS4_(
    QSGTextureMaterialRhiShader *self,
    QSGMaterialShader::RenderState *state,
    QSGMaterial *newMaterial,
    QSGMaterial *oldMaterial) {
  return self->QSGTextureMaterialRhiShader::updateUniformData(
      *state,
      newMaterial,
      oldMaterial);
}

//  a Python function taken by a CuteQSGTextureMaterialRhiShader, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSGTextureMaterialRhiShader(
    QSGTextureMaterialRhiShader *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSGTextureMaterialRhiShader *>(self)->take(key, call);
}

//  the QMetaType of QSGTextureMaterialRhiShader, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGTextureMaterialRhiShader() {
  return new QMetaType(QMetaType::fromType<QSGTextureMaterialRhiShader>());
}
