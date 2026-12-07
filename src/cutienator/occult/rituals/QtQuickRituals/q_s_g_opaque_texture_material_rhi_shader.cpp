//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgtexturematerial_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgtexturematerial_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  A QSGOpaqueTextureMaterialRhiShader that Python can take functions over in. Every QSGOpaqueTextureMaterialRhiShader
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQSGOpaqueTextureMaterialRhiShaderCall0)(const void *, QSGMaterialShader::RenderState *, QSGMaterial *, QSGMaterial *, int *);
typedef void (*CuteQSGOpaqueTextureMaterialRhiShaderCall1)(const void *, QSGMaterialShader::RenderState *, int, QSGTexture **, QSGMaterial *, QSGMaterial *, int *);
typedef bool (*CuteQSGOpaqueTextureMaterialRhiShaderCall2)(const void *, QSGMaterialShader::RenderState *, QSGMaterialShader::GraphicsPipelineState *, QSGMaterial *, QSGMaterial *, int *);
class CuteQSGOpaqueTextureMaterialRhiShader : public QSGOpaqueTextureMaterialRhiShader {
public:
  using QSGOpaqueTextureMaterialRhiShader::QSGOpaqueTextureMaterialRhiShader;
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

  //  bool QSGOpaqueTextureMaterialRhiShader::updateUniformData(RenderState
  //      &state, QSGMaterial *newMaterial, QSGMaterial *oldMaterial)
  bool updateUniformData(
      QSGMaterialShader::RenderState &state,
      QSGMaterial *newMaterial,
      QSGMaterial *oldMaterial) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQSGOpaqueTextureMaterialRhiShaderCall0 cuteCall = reinterpret_cast<CuteQSGOpaqueTextureMaterialRhiShaderCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, &state, newMaterial, oldMaterial, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSGOpaqueTextureMaterialRhiShader::updateUniformData(state, newMaterial, oldMaterial);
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
      CuteQSGOpaqueTextureMaterialRhiShaderCall1 cuteCall = reinterpret_cast<CuteQSGOpaqueTextureMaterialRhiShaderCall1>(taken[1]);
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
      CuteQSGOpaqueTextureMaterialRhiShaderCall2 cuteCall = reinterpret_cast<CuteQSGOpaqueTextureMaterialRhiShaderCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, &state, ps, newMaterial, oldMaterial, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSGMaterialShader::updateGraphicsPipelineState(state, ps, newMaterial, oldMaterial);
  }
};

//  QSGOpaqueTextureMaterialRhiShader::QSGOpaqueTextureMaterialRhiShader(int
//      viewCount)
extern "C" Q_DECL_EXPORT
QSGOpaqueTextureMaterialRhiShader *ritual_ZN33QSGOpaqueTextureMaterialRhiShaderC1Ei(
    int viewCount) {
  return new CuteQSGOpaqueTextureMaterialRhiShader(viewCount);
}

//  bool QSGOpaqueTextureMaterialRhiShader::updateUniformData(RenderState
//      &state, QSGMaterial *newMaterial, QSGMaterial *oldMaterial)
extern "C" Q_DECL_EXPORT
bool ritual_ZN33QSGOpaqueTextureMaterialRhiShader17updateUniformDataERN17QSGMaterialShader11RenderStateEP11QSGMaterialS4_(
    QSGOpaqueTextureMaterialRhiShader *self,
    QSGMaterialShader::RenderState *state,
    QSGMaterial *newMaterial,
    QSGMaterial *oldMaterial) {
  return self->updateUniformData(*state, newMaterial, oldMaterial);
}

//  void QSGOpaqueTextureMaterialRhiShader::updateSampledImage(RenderState
//      &state, int binding, QSGTexture **texture, QSGMaterial *newMaterial,
//      QSGMaterial *oldMaterial)
extern "C" Q_DECL_EXPORT
void ritual_ZN33QSGOpaqueTextureMaterialRhiShader18updateSampledImageERN17QSGMaterialShader11RenderStateEiPP10QSGTextureP11QSGMaterialS7_(
    QSGOpaqueTextureMaterialRhiShader *self,
    QSGMaterialShader::RenderState *state,
    int binding,
    QSGTexture **texture,
    QSGMaterial *newMaterial,
    QSGMaterial *oldMaterial) {
  self->updateSampledImage(
      *state,
      binding,
      texture,
      newMaterial,
      oldMaterial);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  bool QSGOpaqueTextureMaterialRhiShader::updateUniformData(RenderState
//      &state, QSGMaterial *newMaterial, QSGMaterial *oldMaterial)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN33QSGOpaqueTextureMaterialRhiShader17updateUniformDataERN17QSGMaterialShader11RenderStateEP11QSGMaterialS4_(
    QSGOpaqueTextureMaterialRhiShader *self,
    QSGMaterialShader::RenderState *state,
    QSGMaterial *newMaterial,
    QSGMaterial *oldMaterial) {
  return self->QSGOpaqueTextureMaterialRhiShader::updateUniformData(
      *state,
      newMaterial,
      oldMaterial);
}

//  void QSGOpaqueTextureMaterialRhiShader::updateSampledImage(RenderState
//      &state, int binding, QSGTexture **texture, QSGMaterial *newMaterial,
//      QSGMaterial *oldMaterial)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN33QSGOpaqueTextureMaterialRhiShader18updateSampledImageERN17QSGMaterialShader11RenderStateEiPP10QSGTextureP11QSGMaterialS7_(
    QSGOpaqueTextureMaterialRhiShader *self,
    QSGMaterialShader::RenderState *state,
    int binding,
    QSGTexture **texture,
    QSGMaterial *newMaterial,
    QSGMaterial *oldMaterial) {
  self->QSGOpaqueTextureMaterialRhiShader::updateSampledImage(
      *state,
      binding,
      texture,
      newMaterial,
      oldMaterial);
}

//  a Python function taken by a CuteQSGOpaqueTextureMaterialRhiShader, for
//      the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSGOpaqueTextureMaterialRhiShader(
    QSGOpaqueTextureMaterialRhiShader *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSGOpaqueTextureMaterialRhiShader *>(self)->take(key, call);
}

//  the QMetaType of QSGOpaqueTextureMaterialRhiShader, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGOpaqueTextureMaterialRhiShader() {
  return new QMetaType(QMetaType::fromType<QSGOpaqueTextureMaterialRhiShader>());
}
