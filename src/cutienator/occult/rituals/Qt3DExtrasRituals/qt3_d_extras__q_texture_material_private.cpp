//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DExtras/6.12.0/Qt3DExtras/private/qtexturematerial_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <Qt3DExtras/Qt3DExtras>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DExtras/private/qtexturematerial_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qvariant.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DExtras/qtexturematerial.h>
#include <Qt3DExtras/private/qtexturematerial_p.h>
#include <Qt3DRender/qfilterkey.h>
#include <Qt3DRender/qmaterial.h>
#include <Qt3DRender/qeffect.h>
#include <Qt3DRender/qtexture.h>
#include <Qt3DRender/qtechnique.h>
#include <Qt3DRender/qshaderprogram.h>
#include <Qt3DRender/qparameter.h>
#include <Qt3DRender/qrenderpass.h>
#include <Qt3DRender/qgraphicsapifilter.h>
#include <Qt3DRender/qblendequation.h>
#include <Qt3DRender/qblendequationarguments.h>
#include <Qt3DRender/qnodepthmask.h>
#include <QtCore/QUrl>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/extras/defaults/qtexturematerial.cpp, line 26, as _ZN10Qt3DExtras23QTextureMaterialPrivateC1Ev
namespace Qt3DExtras {
using namespace Qt3DRender;
inline QTextureMaterialPrivate::QTextureMaterialPrivate()
    : QMaterialPrivate()
    , m_textureEffect(new QEffect)
    , m_textureParameter(new QParameter(QStringLiteral("diffuseTexture"), new QTexture2D))
    , m_textureTransformParameter(new QParameter(QStringLiteral("texCoordTransform"), QVariant::fromValue(QMatrix3x3())))
    , m_textureGL3Technique(new QTechnique)
    , m_textureGL2Technique(new QTechnique)
    , m_textureES2Technique(new QTechnique)
    , m_textureRHITechnique(new QTechnique)
    , m_textureGL3RenderPass(new QRenderPass)
    , m_textureGL2RenderPass(new QRenderPass)
    , m_textureES2RenderPass(new QRenderPass)
    , m_textureRHIRenderPass(new QRenderPass)
    , m_textureGL3Shader(new QShaderProgram)
    , m_textureGL2ES2Shader(new QShaderProgram)
    , m_textureRHIShader(new QShaderProgram)
    , m_noDepthMask(new QNoDepthMask())
    , m_blendState(new QBlendEquationArguments())
    , m_blendEquation(new QBlendEquation())
    , m_filterKey(new QFilterKey)
{
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/defaults/qtexturematerial.cpp, line 49, as _ZN10Qt3DExtras23QTextureMaterialPrivate4initEv
namespace Qt3DExtras {
using namespace Qt3DRender;
inline void QTextureMaterialPrivate::init()
{
    connect(m_textureParameter, &Qt3DRender::QParameter::valueChanged,
            this, &QTextureMaterialPrivate::handleTextureChanged);
    connect(m_textureTransformParameter, &Qt3DRender::QParameter::valueChanged,
            this, &QTextureMaterialPrivate::handleTextureTransformChanged);

    m_textureGL3Shader->setVertexShaderCode(QShaderProgram::loadSource(QUrl(QStringLiteral("qrc:/shaders/gl3/unlittexture.vert"))));
    m_textureGL3Shader->setFragmentShaderCode(QShaderProgram::loadSource(QUrl(QStringLiteral("qrc:/shaders/gl3/unlittexture.frag"))));
    m_textureGL2ES2Shader->setVertexShaderCode(QShaderProgram::loadSource(QUrl(QStringLiteral("qrc:/shaders/es2/unlittexture.vert"))));
    m_textureGL2ES2Shader->setFragmentShaderCode(QShaderProgram::loadSource(QUrl(QStringLiteral("qrc:/shaders/es2/unlittexture.frag"))));
    m_textureRHIShader->setVertexShaderCode(QShaderProgram::loadSource(QUrl(QStringLiteral("qrc:/shaders/rhi/unlittexture.vert"))));
    m_textureRHIShader->setFragmentShaderCode(QShaderProgram::loadSource(QUrl(QStringLiteral("qrc:/shaders/rhi/unlittexture.frag"))));

    m_textureGL3Technique->graphicsApiFilter()->setApi(QGraphicsApiFilter::OpenGL);
    m_textureGL3Technique->graphicsApiFilter()->setMajorVersion(3);
    m_textureGL3Technique->graphicsApiFilter()->setMinorVersion(1);
    m_textureGL3Technique->graphicsApiFilter()->setProfile(QGraphicsApiFilter::CoreProfile);

    m_textureGL2Technique->graphicsApiFilter()->setApi(QGraphicsApiFilter::OpenGL);
    m_textureGL2Technique->graphicsApiFilter()->setMajorVersion(2);
    m_textureGL2Technique->graphicsApiFilter()->setMinorVersion(0);
    m_textureGL2Technique->graphicsApiFilter()->setProfile(QGraphicsApiFilter::NoProfile);

    m_textureES2Technique->graphicsApiFilter()->setApi(QGraphicsApiFilter::OpenGLES);
    m_textureES2Technique->graphicsApiFilter()->setMajorVersion(2);
    m_textureES2Technique->graphicsApiFilter()->setMinorVersion(0);
    m_textureES2Technique->graphicsApiFilter()->setProfile(QGraphicsApiFilter::NoProfile);

    m_textureRHITechnique->graphicsApiFilter()->setApi(QGraphicsApiFilter::RHI);
    m_textureRHITechnique->graphicsApiFilter()->setMajorVersion(1);
    m_textureRHITechnique->graphicsApiFilter()->setMinorVersion(0);

    m_noDepthMask->setEnabled(false);
    m_blendState->setEnabled(false);
    m_blendState->setSourceRgb(QBlendEquationArguments::SourceAlpha);
    m_blendState->setDestinationRgb(QBlendEquationArguments::OneMinusSourceAlpha);
    m_blendEquation->setEnabled(false);
    m_blendEquation->setBlendFunction(QBlendEquation::Add);

    Q_Q(QTextureMaterial);
    m_filterKey->setParent(q);
    m_filterKey->setName(QStringLiteral("renderingStyle"));
    m_filterKey->setValue(QStringLiteral("forward"));

    m_textureGL3Technique->addFilterKey(m_filterKey);
    m_textureGL2Technique->addFilterKey(m_filterKey);
    m_textureES2Technique->addFilterKey(m_filterKey);
    m_textureRHITechnique->addFilterKey(m_filterKey);

    m_textureGL3RenderPass->setShaderProgram(m_textureGL3Shader);
    m_textureGL2RenderPass->setShaderProgram(m_textureGL2ES2Shader);
    m_textureES2RenderPass->setShaderProgram(m_textureGL2ES2Shader);
    m_textureRHIRenderPass->setShaderProgram(m_textureRHIShader);

    m_textureGL3RenderPass->addRenderState(m_noDepthMask);
    m_textureGL3RenderPass->addRenderState(m_blendState);
    m_textureGL3RenderPass->addRenderState(m_blendEquation);

    m_textureGL2RenderPass->addRenderState(m_noDepthMask);
    m_textureGL2RenderPass->addRenderState(m_blendState);
    m_textureGL2RenderPass->addRenderState(m_blendEquation);

    m_textureES2RenderPass->addRenderState(m_noDepthMask);
    m_textureES2RenderPass->addRenderState(m_blendState);
    m_textureES2RenderPass->addRenderState(m_blendEquation);

    m_textureRHIRenderPass->addRenderState(m_noDepthMask);
    m_textureRHIRenderPass->addRenderState(m_blendState);
    m_textureRHIRenderPass->addRenderState(m_blendEquation);

    m_textureGL3Technique->addRenderPass(m_textureGL3RenderPass);
    m_textureGL2Technique->addRenderPass(m_textureGL2RenderPass);
    m_textureES2Technique->addRenderPass(m_textureES2RenderPass);
    m_textureRHITechnique->addRenderPass(m_textureRHIRenderPass);

    m_textureEffect->addTechnique(m_textureGL3Technique);
    m_textureEffect->addTechnique(m_textureGL2Technique);
    m_textureEffect->addTechnique(m_textureES2Technique);
    m_textureEffect->addTechnique(m_textureRHITechnique);

    m_textureEffect->addParameter(m_textureParameter);
    m_textureEffect->addParameter(m_textureTransformParameter);

    q->setEffect(m_textureEffect);
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/defaults/qtexturematerial.cpp, line 136, as _ZN10Qt3DExtras23QTextureMaterialPrivate20handleTextureChangedERK8QVariant
namespace Qt3DExtras {
using namespace Qt3DRender;
inline void QTextureMaterialPrivate::handleTextureChanged(const QVariant &var)
{
    Q_Q(QTextureMaterial);
    emit q->textureChanged(var.value<QAbstractTexture *>());
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/defaults/qtexturematerial.cpp, line 142, as _ZN10Qt3DExtras23QTextureMaterialPrivate29handleTextureTransformChangedERK8QVariant
namespace Qt3DExtras {
using namespace Qt3DRender;
inline void QTextureMaterialPrivate::handleTextureTransformChanged(const QVariant &var)
{
    Q_Q(QTextureMaterial);
    const QMatrix3x3 matrix = var.value<QMatrix3x3>();
    emit q->textureTransformChanged(matrix);
    emit q->textureOffsetChanged(QVector2D(matrix(0, 2), matrix(1, 2)));
}
}  // namespace Qt3DExtras
//  -----------------------------------------------------------------------

//  A Qt3DExtras::QTextureMaterialPrivate that Python can take functions over in. Every Qt3DExtras::QTextureMaterialPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DExtras_QTextureMaterialPrivateCall0)(const void *, Qt3DCore::QScene *, int *);
typedef void (*CuteQt3DExtras_QTextureMaterialPrivateCall1)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DExtras_QTextureMaterialPrivateCall2)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DExtras_QTextureMaterialPrivate : public Qt3DExtras::QTextureMaterialPrivate {
public:
  using Qt3DExtras::QTextureMaterialPrivate::QTextureMaterialPrivate;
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
      CuteQt3DExtras_QTextureMaterialPrivateCall0 call = reinterpret_cast<CuteQt3DExtras_QTextureMaterialPrivateCall0>(taken[0]);
      call(this, scene, &handled);
      if (handled) return;
    }
    Qt3DCore::QNodePrivate::setScene(scene);
  }

  //  void Qt3DCore::QNodePrivate::update()
  void update() override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DExtras_QTextureMaterialPrivateCall1 call = reinterpret_cast<CuteQt3DExtras_QTextureMaterialPrivateCall1>(taken[1]);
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
      CuteQt3DExtras_QTextureMaterialPrivateCall2 call = reinterpret_cast<CuteQt3DExtras_QTextureMaterialPrivateCall2>(taken[2]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DExtras::QTextureMaterialPrivate::QTextureMaterialPrivate()
extern "C" Q_DECL_EXPORT
Qt3DExtras::QTextureMaterialPrivate *ritual_ZN10Qt3DExtras23QTextureMaterialPrivateC1Ev() {
  return new CuteQt3DExtras_QTextureMaterialPrivate();
}

//  void Qt3DExtras::QTextureMaterialPrivate::init()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras23QTextureMaterialPrivate4initEv(
    Qt3DExtras::QTextureMaterialPrivate *self) {
  self->init();
}

//  void Qt3DExtras::QTextureMaterialPrivate::handleTextureChanged(const
//      QVariant &var)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras23QTextureMaterialPrivate20handleTextureChangedERK8QVariant(
    Qt3DExtras::QTextureMaterialPrivate *self,
    const QVariant *var) {
  self->handleTextureChanged(*var);
}

//  void
//      Qt3DExtras::QTextureMaterialPrivate::handleTextureTransformChanged(co
//      nst QVariant &var)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras23QTextureMaterialPrivate29handleTextureTransformChangedERK8QVariant(
    Qt3DExtras::QTextureMaterialPrivate *self,
    const QVariant *var) {
  self->handleTextureTransformChanged(*var);
}

//  QTextureMaterial *Qt3DExtras::QTextureMaterialPrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DExtras::QTextureMaterial *ritual_ZN10Qt3DExtras23QTextureMaterialPrivate6q_funcEv(
    Qt3DExtras::QTextureMaterialPrivate *self) {
  return self->q_func();
}

//  const QTextureMaterial *Qt3DExtras::QTextureMaterialPrivate::q_func()
//      const
extern "C" Q_DECL_EXPORT
const Qt3DExtras::QTextureMaterial *ritual_ZNK10Qt3DExtras23QTextureMaterialPrivate6q_funcEv(
    const Qt3DExtras::QTextureMaterialPrivate *self) {
  return self->q_func();
}

//  a Python function taken by a CuteQt3DExtras_QTextureMaterialPrivate, for
//      the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DExtras_QTextureMaterialPrivate(
    Qt3DExtras::QTextureMaterialPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DExtras_QTextureMaterialPrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member Qt3DRender::QEffect *
//      Qt3DExtras::QTextureMaterialPrivate::m_textureEffect
extern "C" Q_DECL_EXPORT
Qt3DRender::QEffect *ritual_get_10Qt3DExtras23QTextureMaterialPrivate15m_textureEffect(
    Qt3DExtras::QTextureMaterialPrivate *self) {
  return self->m_textureEffect;
}

//  writes the data member Qt3DRender::QEffect *
//      Qt3DExtras::QTextureMaterialPrivate::m_textureEffect
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras23QTextureMaterialPrivate15m_textureEffect(
    Qt3DExtras::QTextureMaterialPrivate *self,
    Qt3DRender::QEffect *value) {
  self->m_textureEffect = value;
}

//  reads the data member Qt3DRender::QParameter *
//      Qt3DExtras::QTextureMaterialPrivate::m_textureParameter
extern "C" Q_DECL_EXPORT
Qt3DRender::QParameter *ritual_get_10Qt3DExtras23QTextureMaterialPrivate18m_textureParameter(
    Qt3DExtras::QTextureMaterialPrivate *self) {
  return self->m_textureParameter;
}

//  writes the data member Qt3DRender::QParameter *
//      Qt3DExtras::QTextureMaterialPrivate::m_textureParameter
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras23QTextureMaterialPrivate18m_textureParameter(
    Qt3DExtras::QTextureMaterialPrivate *self,
    Qt3DRender::QParameter *value) {
  self->m_textureParameter = value;
}

//  reads the data member Qt3DRender::QParameter *
//      Qt3DExtras::QTextureMaterialPrivate::m_textureTransformParameter
extern "C" Q_DECL_EXPORT
Qt3DRender::QParameter *ritual_get_10Qt3DExtras23QTextureMaterialPrivate27m_textureTransformParameter(
    Qt3DExtras::QTextureMaterialPrivate *self) {
  return self->m_textureTransformParameter;
}

//  writes the data member Qt3DRender::QParameter *
//      Qt3DExtras::QTextureMaterialPrivate::m_textureTransformParameter
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras23QTextureMaterialPrivate27m_textureTransformParameter(
    Qt3DExtras::QTextureMaterialPrivate *self,
    Qt3DRender::QParameter *value) {
  self->m_textureTransformParameter = value;
}

//  reads the data member Qt3DRender::QTechnique *
//      Qt3DExtras::QTextureMaterialPrivate::m_textureGL3Technique
extern "C" Q_DECL_EXPORT
Qt3DRender::QTechnique *ritual_get_10Qt3DExtras23QTextureMaterialPrivate21m_textureGL3Technique(
    Qt3DExtras::QTextureMaterialPrivate *self) {
  return self->m_textureGL3Technique;
}

//  writes the data member Qt3DRender::QTechnique *
//      Qt3DExtras::QTextureMaterialPrivate::m_textureGL3Technique
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras23QTextureMaterialPrivate21m_textureGL3Technique(
    Qt3DExtras::QTextureMaterialPrivate *self,
    Qt3DRender::QTechnique *value) {
  self->m_textureGL3Technique = value;
}

//  reads the data member Qt3DRender::QTechnique *
//      Qt3DExtras::QTextureMaterialPrivate::m_textureGL2Technique
extern "C" Q_DECL_EXPORT
Qt3DRender::QTechnique *ritual_get_10Qt3DExtras23QTextureMaterialPrivate21m_textureGL2Technique(
    Qt3DExtras::QTextureMaterialPrivate *self) {
  return self->m_textureGL2Technique;
}

//  writes the data member Qt3DRender::QTechnique *
//      Qt3DExtras::QTextureMaterialPrivate::m_textureGL2Technique
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras23QTextureMaterialPrivate21m_textureGL2Technique(
    Qt3DExtras::QTextureMaterialPrivate *self,
    Qt3DRender::QTechnique *value) {
  self->m_textureGL2Technique = value;
}

//  reads the data member Qt3DRender::QTechnique *
//      Qt3DExtras::QTextureMaterialPrivate::m_textureES2Technique
extern "C" Q_DECL_EXPORT
Qt3DRender::QTechnique *ritual_get_10Qt3DExtras23QTextureMaterialPrivate21m_textureES2Technique(
    Qt3DExtras::QTextureMaterialPrivate *self) {
  return self->m_textureES2Technique;
}

//  writes the data member Qt3DRender::QTechnique *
//      Qt3DExtras::QTextureMaterialPrivate::m_textureES2Technique
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras23QTextureMaterialPrivate21m_textureES2Technique(
    Qt3DExtras::QTextureMaterialPrivate *self,
    Qt3DRender::QTechnique *value) {
  self->m_textureES2Technique = value;
}

//  reads the data member Qt3DRender::QTechnique *
//      Qt3DExtras::QTextureMaterialPrivate::m_textureRHITechnique
extern "C" Q_DECL_EXPORT
Qt3DRender::QTechnique *ritual_get_10Qt3DExtras23QTextureMaterialPrivate21m_textureRHITechnique(
    Qt3DExtras::QTextureMaterialPrivate *self) {
  return self->m_textureRHITechnique;
}

//  writes the data member Qt3DRender::QTechnique *
//      Qt3DExtras::QTextureMaterialPrivate::m_textureRHITechnique
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras23QTextureMaterialPrivate21m_textureRHITechnique(
    Qt3DExtras::QTextureMaterialPrivate *self,
    Qt3DRender::QTechnique *value) {
  self->m_textureRHITechnique = value;
}

//  reads the data member Qt3DRender::QRenderPass *
//      Qt3DExtras::QTextureMaterialPrivate::m_textureGL3RenderPass
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderPass *ritual_get_10Qt3DExtras23QTextureMaterialPrivate22m_textureGL3RenderPass(
    Qt3DExtras::QTextureMaterialPrivate *self) {
  return self->m_textureGL3RenderPass;
}

//  writes the data member Qt3DRender::QRenderPass *
//      Qt3DExtras::QTextureMaterialPrivate::m_textureGL3RenderPass
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras23QTextureMaterialPrivate22m_textureGL3RenderPass(
    Qt3DExtras::QTextureMaterialPrivate *self,
    Qt3DRender::QRenderPass *value) {
  self->m_textureGL3RenderPass = value;
}

//  reads the data member Qt3DRender::QRenderPass *
//      Qt3DExtras::QTextureMaterialPrivate::m_textureGL2RenderPass
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderPass *ritual_get_10Qt3DExtras23QTextureMaterialPrivate22m_textureGL2RenderPass(
    Qt3DExtras::QTextureMaterialPrivate *self) {
  return self->m_textureGL2RenderPass;
}

//  writes the data member Qt3DRender::QRenderPass *
//      Qt3DExtras::QTextureMaterialPrivate::m_textureGL2RenderPass
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras23QTextureMaterialPrivate22m_textureGL2RenderPass(
    Qt3DExtras::QTextureMaterialPrivate *self,
    Qt3DRender::QRenderPass *value) {
  self->m_textureGL2RenderPass = value;
}

//  reads the data member Qt3DRender::QRenderPass *
//      Qt3DExtras::QTextureMaterialPrivate::m_textureES2RenderPass
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderPass *ritual_get_10Qt3DExtras23QTextureMaterialPrivate22m_textureES2RenderPass(
    Qt3DExtras::QTextureMaterialPrivate *self) {
  return self->m_textureES2RenderPass;
}

//  writes the data member Qt3DRender::QRenderPass *
//      Qt3DExtras::QTextureMaterialPrivate::m_textureES2RenderPass
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras23QTextureMaterialPrivate22m_textureES2RenderPass(
    Qt3DExtras::QTextureMaterialPrivate *self,
    Qt3DRender::QRenderPass *value) {
  self->m_textureES2RenderPass = value;
}

//  reads the data member Qt3DRender::QRenderPass *
//      Qt3DExtras::QTextureMaterialPrivate::m_textureRHIRenderPass
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderPass *ritual_get_10Qt3DExtras23QTextureMaterialPrivate22m_textureRHIRenderPass(
    Qt3DExtras::QTextureMaterialPrivate *self) {
  return self->m_textureRHIRenderPass;
}

//  writes the data member Qt3DRender::QRenderPass *
//      Qt3DExtras::QTextureMaterialPrivate::m_textureRHIRenderPass
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras23QTextureMaterialPrivate22m_textureRHIRenderPass(
    Qt3DExtras::QTextureMaterialPrivate *self,
    Qt3DRender::QRenderPass *value) {
  self->m_textureRHIRenderPass = value;
}

//  reads the data member Qt3DRender::QShaderProgram *
//      Qt3DExtras::QTextureMaterialPrivate::m_textureGL3Shader
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderProgram *ritual_get_10Qt3DExtras23QTextureMaterialPrivate18m_textureGL3Shader(
    Qt3DExtras::QTextureMaterialPrivate *self) {
  return self->m_textureGL3Shader;
}

//  writes the data member Qt3DRender::QShaderProgram *
//      Qt3DExtras::QTextureMaterialPrivate::m_textureGL3Shader
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras23QTextureMaterialPrivate18m_textureGL3Shader(
    Qt3DExtras::QTextureMaterialPrivate *self,
    Qt3DRender::QShaderProgram *value) {
  self->m_textureGL3Shader = value;
}

//  reads the data member Qt3DRender::QShaderProgram *
//      Qt3DExtras::QTextureMaterialPrivate::m_textureGL2ES2Shader
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderProgram *ritual_get_10Qt3DExtras23QTextureMaterialPrivate21m_textureGL2ES2Shader(
    Qt3DExtras::QTextureMaterialPrivate *self) {
  return self->m_textureGL2ES2Shader;
}

//  writes the data member Qt3DRender::QShaderProgram *
//      Qt3DExtras::QTextureMaterialPrivate::m_textureGL2ES2Shader
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras23QTextureMaterialPrivate21m_textureGL2ES2Shader(
    Qt3DExtras::QTextureMaterialPrivate *self,
    Qt3DRender::QShaderProgram *value) {
  self->m_textureGL2ES2Shader = value;
}

//  reads the data member Qt3DRender::QShaderProgram *
//      Qt3DExtras::QTextureMaterialPrivate::m_textureRHIShader
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderProgram *ritual_get_10Qt3DExtras23QTextureMaterialPrivate18m_textureRHIShader(
    Qt3DExtras::QTextureMaterialPrivate *self) {
  return self->m_textureRHIShader;
}

//  writes the data member Qt3DRender::QShaderProgram *
//      Qt3DExtras::QTextureMaterialPrivate::m_textureRHIShader
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras23QTextureMaterialPrivate18m_textureRHIShader(
    Qt3DExtras::QTextureMaterialPrivate *self,
    Qt3DRender::QShaderProgram *value) {
  self->m_textureRHIShader = value;
}

//  reads the data member Qt3DRender::QNoDepthMask *
//      Qt3DExtras::QTextureMaterialPrivate::m_noDepthMask
extern "C" Q_DECL_EXPORT
Qt3DRender::QNoDepthMask *ritual_get_10Qt3DExtras23QTextureMaterialPrivate13m_noDepthMask(
    Qt3DExtras::QTextureMaterialPrivate *self) {
  return self->m_noDepthMask;
}

//  writes the data member Qt3DRender::QNoDepthMask *
//      Qt3DExtras::QTextureMaterialPrivate::m_noDepthMask
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras23QTextureMaterialPrivate13m_noDepthMask(
    Qt3DExtras::QTextureMaterialPrivate *self,
    Qt3DRender::QNoDepthMask *value) {
  self->m_noDepthMask = value;
}

//  reads the data member Qt3DRender::QBlendEquationArguments *
//      Qt3DExtras::QTextureMaterialPrivate::m_blendState
extern "C" Q_DECL_EXPORT
Qt3DRender::QBlendEquationArguments *ritual_get_10Qt3DExtras23QTextureMaterialPrivate12m_blendState(
    Qt3DExtras::QTextureMaterialPrivate *self) {
  return self->m_blendState;
}

//  writes the data member Qt3DRender::QBlendEquationArguments *
//      Qt3DExtras::QTextureMaterialPrivate::m_blendState
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras23QTextureMaterialPrivate12m_blendState(
    Qt3DExtras::QTextureMaterialPrivate *self,
    Qt3DRender::QBlendEquationArguments *value) {
  self->m_blendState = value;
}

//  reads the data member Qt3DRender::QBlendEquation *
//      Qt3DExtras::QTextureMaterialPrivate::m_blendEquation
extern "C" Q_DECL_EXPORT
Qt3DRender::QBlendEquation *ritual_get_10Qt3DExtras23QTextureMaterialPrivate15m_blendEquation(
    Qt3DExtras::QTextureMaterialPrivate *self) {
  return self->m_blendEquation;
}

//  writes the data member Qt3DRender::QBlendEquation *
//      Qt3DExtras::QTextureMaterialPrivate::m_blendEquation
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras23QTextureMaterialPrivate15m_blendEquation(
    Qt3DExtras::QTextureMaterialPrivate *self,
    Qt3DRender::QBlendEquation *value) {
  self->m_blendEquation = value;
}

//  reads the data member Qt3DRender::QFilterKey *
//      Qt3DExtras::QTextureMaterialPrivate::m_filterKey
extern "C" Q_DECL_EXPORT
Qt3DRender::QFilterKey *ritual_get_10Qt3DExtras23QTextureMaterialPrivate11m_filterKey(
    Qt3DExtras::QTextureMaterialPrivate *self) {
  return self->m_filterKey;
}

//  writes the data member Qt3DRender::QFilterKey *
//      Qt3DExtras::QTextureMaterialPrivate::m_filterKey
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras23QTextureMaterialPrivate11m_filterKey(
    Qt3DExtras::QTextureMaterialPrivate *self,
    Qt3DRender::QFilterKey *value) {
  self->m_filterKey = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DExtras::QTextureMaterialPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DExtras_QTextureMaterialPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DExtras::QTextureMaterialPrivate>());
}
