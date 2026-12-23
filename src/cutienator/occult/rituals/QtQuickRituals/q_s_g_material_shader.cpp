//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/qsgmaterialshader.h, Qt 6.12.0. Edited by hand on 2026-12-14:
//  ritual_cute_sg_render_state_rhi and
//  ritual_cute_sg_render_state_resource_update_batch added, for
//  QSGMaterialShader.RenderState.rhi and resourceUpdateBatch, which give a
//  QRhi and a QRhiResourceUpdateBatch, eldritch classes; and
//  ritual_cute_sg_material_shader_set_shader, for
//  QSGMaterialShader.setShader, which takes a QShader. Kept as it is when
//  RitualGenerator writes the file again. Edited by hand on 2026-12-22 (the
//  ledger's P215): the Cute++ class tells Python of its end.
#include <QtQuick/QtQuick>
#include <QtQuick/qsgmaterialshader.h>
#include <QtCore/qstring.h>
#include <cstring>
#include <QtCore/qmetatype.h>

//  Tells Python that an object of the scene graph goes; written by hand in
//  cute_scene_ends.cpp.
void cuteSceneEnd(const void *object);

//  A QSGMaterialShader that Python can take functions over in. Every QSGMaterialShader
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQSGMaterialShaderCall0)(const void *, QSGMaterialShader::RenderState *, QSGMaterial *, QSGMaterial *, int *);
typedef void (*CuteQSGMaterialShaderCall1)(const void *, QSGMaterialShader::RenderState *, int, QSGTexture **, QSGMaterial *, QSGMaterial *, int *);
typedef bool (*CuteQSGMaterialShaderCall2)(const void *, QSGMaterialShader::RenderState *, QSGMaterialShader::GraphicsPipelineState *, QSGMaterial *, QSGMaterial *, int *);
class CuteQSGMaterialShader : public QSGMaterialShader {
public:
  using QSGMaterialShader::QSGMaterialShader;
  void *taken[3] = {};
  ~CuteQSGMaterialShader() override { cuteSceneEnd(this); }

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

  //  bool QSGMaterialShader::updateUniformData(RenderState &state,
  //      QSGMaterial *newMaterial, QSGMaterial *oldMaterial)
  bool updateUniformData(
      QSGMaterialShader::RenderState &state,
      QSGMaterial *newMaterial,
      QSGMaterial *oldMaterial) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQSGMaterialShaderCall0 cuteCall = reinterpret_cast<CuteQSGMaterialShaderCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, &state, newMaterial, oldMaterial, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSGMaterialShader::updateUniformData(state, newMaterial, oldMaterial);
  }

  //  void QSGMaterialShader::updateSampledImage(RenderState &state, int
  //      binding, QSGTexture **texture, QSGMaterial *newMaterial,
  //      QSGMaterial *oldMaterial)
  void updateSampledImage(
      QSGMaterialShader::RenderState &state,
      int binding,
      QSGTexture **texture,
      QSGMaterial *newMaterial,
      QSGMaterial *oldMaterial) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQSGMaterialShaderCall1 cuteCall = reinterpret_cast<CuteQSGMaterialShaderCall1>(taken[1]);
      cuteCall(this, &state, binding, texture, newMaterial, oldMaterial, &cuteHandled);
      if (cuteHandled) return;
    }
    QSGMaterialShader::updateSampledImage(state, binding, texture, newMaterial, oldMaterial);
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
      CuteQSGMaterialShaderCall2 cuteCall = reinterpret_cast<CuteQSGMaterialShaderCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, &state, ps, newMaterial, oldMaterial, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSGMaterialShader::updateGraphicsPipelineState(state, ps, newMaterial, oldMaterial);
  }
};

//  QSGMaterialShader::QSGMaterialShader()
extern "C" Q_DECL_EXPORT
QSGMaterialShader *ritual_ZN17QSGMaterialShaderC1Ev() {
  return new CuteQSGMaterialShader();
}

//  QSGMaterialShader::~QSGMaterialShader()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSGMaterialShaderD1Ev(QSGMaterialShader *self) {
  delete self;
}

//  bool QSGMaterialShader::updateUniformData(RenderState &state, QSGMaterial
//      *newMaterial, QSGMaterial *oldMaterial)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QSGMaterialShader17updateUniformDataERNS_11RenderStateEP11QSGMaterialS3_(
    QSGMaterialShader *self,
    QSGMaterialShader::RenderState *state,
    QSGMaterial *newMaterial,
    QSGMaterial *oldMaterial) {
  return self->updateUniformData(*state, newMaterial, oldMaterial);
}

//  void QSGMaterialShader::updateSampledImage(RenderState &state, int
//      binding, QSGTexture **texture, QSGMaterial *newMaterial, QSGMaterial
//      *oldMaterial)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSGMaterialShader18updateSampledImageERNS_11RenderStateEiPP10QSGTextureP11QSGMaterialS6_(
    QSGMaterialShader *self,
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

//  bool QSGMaterialShader::updateGraphicsPipelineState(RenderState &state,
//      GraphicsPipelineState *ps, QSGMaterial *newMaterial, QSGMaterial
//      *oldMaterial)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QSGMaterialShader27updateGraphicsPipelineStateERNS_11RenderStateEPNS_21GraphicsPipelineStateEP11QSGMaterialS5_(
    QSGMaterialShader *self,
    QSGMaterialShader::RenderState *state,
    QSGMaterialShader::GraphicsPipelineState *ps,
    QSGMaterial *newMaterial,
    QSGMaterial *oldMaterial) {
  return self->updateGraphicsPipelineState(
      *state,
      ps,
      newMaterial,
      oldMaterial);
}

//  Flags QSGMaterialShader::flags() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK17QSGMaterialShader5flagsEv(const QSGMaterialShader *self) {
  return static_cast<int>(self->flags().toInt());
}

//  void QSGMaterialShader::setFlag(Flags flags, bool on)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSGMaterialShader7setFlagE6QFlagsINS_4FlagEEb(
    QSGMaterialShader *self,
    int flags,
    bool on) {
  self->setFlag(QFlags<QSGMaterialShader::Flag>::fromInt(flags), on);
}

//  void QSGMaterialShader::setFlags(Flags flags)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSGMaterialShader8setFlagsE6QFlagsINS_4FlagEE(
    QSGMaterialShader *self,
    int flags) {
  self->setFlags(QFlags<QSGMaterialShader::Flag>::fromInt(flags));
}

//  int QSGMaterialShader::combinedImageSamplerCount(int binding) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK17QSGMaterialShader25combinedImageSamplerCountEi(
    const QSGMaterialShader *self,
    int binding) {
  return self->combinedImageSamplerCount(binding);
}

//  void QSGMaterialShader::setShaderFileName(Stage stage, const QString
//      &filename)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSGMaterialShader17setShaderFileNameENS_5StageERK7QString(
    QSGMaterialShader *self,
    QSGMaterialShader::Stage stage,
    const QString *filename) {
  self->setShaderFileName(stage, *filename);
}

//  void QSGMaterialShader::setShaderFileName(Stage stage, const QString
//      &filename, int viewCount)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSGMaterialShader17setShaderFileNameENS_5StageERK7QStringi(
    QSGMaterialShader *self,
    QSGMaterialShader::Stage stage,
    const QString *filename,
    int viewCount) {
  self->setShaderFileName(stage, *filename, viewCount);
}

//  a Python function taken by a CuteQSGMaterialShader, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSGMaterialShader(
    QSGMaterialShader *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSGMaterialShader *>(self)->take(key, call);
}

//  the QMetaType of QSGMaterialShader, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGMaterialShader() {
  return new QMetaType(QMetaType::fromType<QSGMaterialShader>());
}

//  bool QSGMaterialShader::updateUniformData(RenderState &state, QSGMaterial
//      *newMaterial, QSGMaterial *oldMaterial)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN17QSGMaterialShader17updateUniformDataERNS_11RenderStateEP11QSGMaterialS3_(
    QSGMaterialShader *self,
    QSGMaterialShader::RenderState *state,
    QSGMaterial *newMaterial,
    QSGMaterial *oldMaterial) {
  return self->QSGMaterialShader::updateUniformData(
      *state,
      newMaterial,
      oldMaterial);
}

//  void QSGMaterialShader::updateSampledImage(RenderState &state, int
//      binding, QSGTexture **texture, QSGMaterial *newMaterial, QSGMaterial
//      *oldMaterial)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17QSGMaterialShader18updateSampledImageERNS_11RenderStateEiPP10QSGTextureP11QSGMaterialS6_(
    QSGMaterialShader *self,
    QSGMaterialShader::RenderState *state,
    int binding,
    QSGTexture **texture,
    QSGMaterial *newMaterial,
    QSGMaterial *oldMaterial) {
  self->QSGMaterialShader::updateSampledImage(
      *state,
      binding,
      texture,
      newMaterial,
      oldMaterial);
}

//  bool QSGMaterialShader::updateGraphicsPipelineState(RenderState &state,
//      GraphicsPipelineState *ps, QSGMaterial *newMaterial, QSGMaterial
//      *oldMaterial)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN17QSGMaterialShader27updateGraphicsPipelineStateERNS_11RenderStateEPNS_21GraphicsPipelineStateEP11QSGMaterialS5_(
    QSGMaterialShader *self,
    QSGMaterialShader::RenderState *state,
    QSGMaterialShader::GraphicsPipelineState *ps,
    QSGMaterial *newMaterial,
    QSGMaterial *oldMaterial) {
  return self->QSGMaterialShader::updateGraphicsPipelineState(
      *state,
      ps,
      newMaterial,
      oldMaterial);
}

//  QRhi *QSGMaterialShader::RenderState::rhi()
//  Added by hand on 2026-12-14: QRhi is an eldritch class, which Qt hands
//  out here.
extern "C" Q_DECL_EXPORT
QRhi *ritual_cute_sg_render_state_rhi(
    QSGMaterialShader::RenderState *self) {
  return self->rhi();
}

//  QRhiResourceUpdateBatch
//      *QSGMaterialShader::RenderState::resourceUpdateBatch()
//  Added by hand on 2026-12-14: QRhiResourceUpdateBatch is an eldritch
//  class, which Qt hands out here.
extern "C" Q_DECL_EXPORT
QRhiResourceUpdateBatch *ritual_cute_sg_render_state_resource_update_batch(
    QSGMaterialShader::RenderState *self) {
  return self->resourceUpdateBatch();
}

//  void QSGMaterialShader::setShader(Stage stage, const QShader &shader)
//  Added by hand on 2026-12-14: QShader is a class of Qt's rendering layer
//  written by hand that day, which Qt takes here.
extern "C" Q_DECL_EXPORT
void ritual_cute_sg_material_shader_set_shader(
    QSGMaterialShader *self,
    int stage,
    const QShader *shader) {
  self->setShader(static_cast<QSGMaterialShader::Stage>(stage), *shader);
}
