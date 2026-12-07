//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DExtras/6.12.0/Qt3DExtras/private/qphongalphamaterial_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <Qt3DExtras/Qt3DExtras>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DExtras/private/qphongalphamaterial_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qvariant.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DExtras/qphongalphamaterial.h>
#include <Qt3DExtras/private/qphongalphamaterial_p.h>
#include <Qt3DRender/qfilterkey.h>
#include <Qt3DRender/qmaterial.h>
#include <Qt3DRender/qeffect.h>
#include <Qt3DRender/qtechnique.h>
#include <Qt3DRender/qshaderprogram.h>
#include <Qt3DRender/qshaderprogrambuilder.h>
#include <Qt3DRender/qparameter.h>
#include <Qt3DRender/qrenderpass.h>
#include <Qt3DRender/qgraphicsapifilter.h>
#include <Qt3DRender/qblendequation.h>
#include <Qt3DRender/qblendequationarguments.h>
#include <Qt3DRender/qnodepthmask.h>
#include <QtCore/QUrl>
#include <QtGui/QVector3D>
#include <QtGui/QVector4D>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/extras/defaults/qphongalphamaterial.cpp, line 29, as _ZN10Qt3DExtras26QPhongAlphaMaterialPrivateC1Ev
namespace Qt3DExtras {
using namespace Qt3DRender;
inline QPhongAlphaMaterialPrivate::QPhongAlphaMaterialPrivate()
    : QMaterialPrivate()
    , m_phongEffect(new QEffect())
    , m_ambientParameter(new QParameter(QStringLiteral("ka"), QColor::fromRgbF(0.05f, 0.05f, 0.05f, 1.0f)))
    , m_diffuseParameter(new QParameter(QStringLiteral("kd"), QColor::fromRgbF(0.7f, 0.7f, 0.7f, 0.5f)))
    , m_specularParameter(new QParameter(QStringLiteral("ks"), QColor::fromRgbF(0.01f, 0.01f, 0.01f, 1.0f)))
    , m_shininessParameter(new QParameter(QStringLiteral("shininess"), 150.0f))
    , m_phongAlphaGL3Technique(new QTechnique())
    , m_phongAlphaGL2Technique(new QTechnique())
    , m_phongAlphaES2Technique(new QTechnique())
    , m_phongAlphaRHITechnique(new QTechnique())
    , m_phongAlphaGL3RenderPass(new QRenderPass())
    , m_phongAlphaGL2RenderPass(new QRenderPass())
    , m_phongAlphaES2RenderPass(new QRenderPass())
    , m_phongAlphaRHIRenderPass(new QRenderPass())
    , m_phongAlphaGL3Shader(new QShaderProgram())
    , m_phongAlphaGL3ShaderBuilder(new QShaderProgramBuilder())
    , m_phongAlphaGL2ES2Shader(new QShaderProgram())
    , m_phongAlphaGL2ES2ShaderBuilder(new QShaderProgramBuilder())
    , m_phongAlphaRHIShader(new QShaderProgram())
    , m_phongAlphaRHIShaderBuilder(new QShaderProgramBuilder())
    , m_noDepthMask(new QNoDepthMask())
    , m_blendState(new QBlendEquationArguments())
    , m_blendEquation(new QBlendEquation())
    , m_filterKey(new QFilterKey)
{
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/defaults/qphongalphamaterial.cpp, line 58, as _ZN10Qt3DExtras26QPhongAlphaMaterialPrivate4initEv
namespace Qt3DExtras {
using namespace Qt3DRender;
inline void QPhongAlphaMaterialPrivate::init()
{
    Q_Q(QPhongAlphaMaterial);

    connect(m_ambientParameter, &Qt3DRender::QParameter::valueChanged,
            this, &QPhongAlphaMaterialPrivate::handleAmbientChanged);
    connect(m_diffuseParameter, &Qt3DRender::QParameter::valueChanged,
            this, &QPhongAlphaMaterialPrivate::handleDiffuseChanged);
    connect(m_specularParameter, &Qt3DRender::QParameter::valueChanged,
            this, &QPhongAlphaMaterialPrivate::handleSpecularChanged);
    connect(m_shininessParameter, &Qt3DRender::QParameter::valueChanged,
            this, &QPhongAlphaMaterialPrivate::handleShininessChanged);

    m_phongAlphaGL3Shader->setVertexShaderCode(QShaderProgram::loadSource(QUrl(QStringLiteral("qrc:/shaders/gl3/default.vert"))));
    m_phongAlphaGL3ShaderBuilder->setParent(q);
    m_phongAlphaGL3ShaderBuilder->setShaderProgram(m_phongAlphaGL3Shader);
    m_phongAlphaGL3ShaderBuilder->setFragmentShaderGraph(QUrl(QStringLiteral("qrc:/shaders/graphs/phong.frag.json")));
    m_phongAlphaGL3ShaderBuilder->setEnabledLayers({QStringLiteral("diffuse"),
                                                    QStringLiteral("specular"),
                                                    QStringLiteral("normal")});

    m_phongAlphaGL2ES2Shader->setVertexShaderCode(QShaderProgram::loadSource(QUrl(QStringLiteral("qrc:/shaders/es2/default.vert"))));
    m_phongAlphaGL2ES2ShaderBuilder->setParent(q);
    m_phongAlphaGL2ES2ShaderBuilder->setShaderProgram(m_phongAlphaGL2ES2Shader);
    m_phongAlphaGL2ES2ShaderBuilder->setFragmentShaderGraph(QUrl(QStringLiteral("qrc:/shaders/graphs/phong.frag.json")));
    m_phongAlphaGL2ES2ShaderBuilder->setEnabledLayers({QStringLiteral("diffuse"),
                                                       QStringLiteral("specular"),
                                                       QStringLiteral("normal")});

    m_phongAlphaRHIShader->setVertexShaderCode(QShaderProgram::loadSource(QUrl(QStringLiteral("qrc:/shaders/rhi/default_pos_norm.vert"))));
    m_phongAlphaRHIShaderBuilder->setParent(q);
    m_phongAlphaRHIShaderBuilder->setShaderProgram(m_phongAlphaRHIShader);
    m_phongAlphaRHIShaderBuilder->setFragmentShaderGraph(QUrl(QStringLiteral("qrc:/shaders/graphs/phong.frag.json")));
    m_phongAlphaRHIShaderBuilder->setEnabledLayers({QStringLiteral("diffuse"),
                                                       QStringLiteral("specular"),
                                                       QStringLiteral("normal")});

    m_phongAlphaGL3Technique->graphicsApiFilter()->setApi(QGraphicsApiFilter::OpenGL);
    m_phongAlphaGL3Technique->graphicsApiFilter()->setMajorVersion(3);
    m_phongAlphaGL3Technique->graphicsApiFilter()->setMinorVersion(1);
    m_phongAlphaGL3Technique->graphicsApiFilter()->setProfile(QGraphicsApiFilter::CoreProfile);

    m_phongAlphaGL2Technique->graphicsApiFilter()->setApi(QGraphicsApiFilter::OpenGL);
    m_phongAlphaGL2Technique->graphicsApiFilter()->setMajorVersion(2);
    m_phongAlphaGL2Technique->graphicsApiFilter()->setMinorVersion(0);
    m_phongAlphaGL2Technique->graphicsApiFilter()->setProfile(QGraphicsApiFilter::NoProfile);

    m_phongAlphaES2Technique->graphicsApiFilter()->setApi(QGraphicsApiFilter::OpenGLES);
    m_phongAlphaES2Technique->graphicsApiFilter()->setMajorVersion(2);
    m_phongAlphaES2Technique->graphicsApiFilter()->setMinorVersion(0);
    m_phongAlphaES2Technique->graphicsApiFilter()->setProfile(QGraphicsApiFilter::NoProfile);

    m_phongAlphaRHITechnique->graphicsApiFilter()->setApi(QGraphicsApiFilter::RHI);
    m_phongAlphaRHITechnique->graphicsApiFilter()->setMajorVersion(1);
    m_phongAlphaRHITechnique->graphicsApiFilter()->setMinorVersion(0);

    m_filterKey->setParent(q);
    m_filterKey->setName(QStringLiteral("renderingStyle"));
    m_filterKey->setValue(QStringLiteral("forward"));

    m_phongAlphaGL3Technique->addFilterKey(m_filterKey);
    m_phongAlphaGL2Technique->addFilterKey(m_filterKey);
    m_phongAlphaES2Technique->addFilterKey(m_filterKey);
    m_phongAlphaRHITechnique->addFilterKey(m_filterKey);

    m_blendState->setSourceRgb(QBlendEquationArguments::SourceAlpha);
    m_blendState->setDestinationRgb(QBlendEquationArguments::OneMinusSourceAlpha);
    m_blendEquation->setBlendFunction(QBlendEquation::Add);

    m_phongAlphaGL3RenderPass->setShaderProgram(m_phongAlphaGL3Shader);
    m_phongAlphaGL2RenderPass->setShaderProgram(m_phongAlphaGL2ES2Shader);
    m_phongAlphaES2RenderPass->setShaderProgram(m_phongAlphaGL2ES2Shader);
    m_phongAlphaRHIRenderPass->setShaderProgram(m_phongAlphaRHIShader);

    m_phongAlphaGL3RenderPass->addRenderState(m_noDepthMask);
    m_phongAlphaGL3RenderPass->addRenderState(m_blendState);
    m_phongAlphaGL3RenderPass->addRenderState(m_blendEquation);

    m_phongAlphaGL2RenderPass->addRenderState(m_noDepthMask);
    m_phongAlphaGL2RenderPass->addRenderState(m_blendState);
    m_phongAlphaGL2RenderPass->addRenderState(m_blendEquation);

    m_phongAlphaES2RenderPass->addRenderState(m_noDepthMask);
    m_phongAlphaES2RenderPass->addRenderState(m_blendState);
    m_phongAlphaES2RenderPass->addRenderState(m_blendEquation);

    m_phongAlphaRHIRenderPass->addRenderState(m_noDepthMask);
    m_phongAlphaRHIRenderPass->addRenderState(m_blendState);
    m_phongAlphaRHIRenderPass->addRenderState(m_blendEquation);

    m_phongAlphaGL3Technique->addRenderPass(m_phongAlphaGL3RenderPass);
    m_phongAlphaGL2Technique->addRenderPass(m_phongAlphaGL2RenderPass);
    m_phongAlphaES2Technique->addRenderPass(m_phongAlphaES2RenderPass);
    m_phongAlphaRHITechnique->addRenderPass(m_phongAlphaRHIRenderPass);

    m_phongEffect->addTechnique(m_phongAlphaGL3Technique);
    m_phongEffect->addTechnique(m_phongAlphaGL2Technique);
    m_phongEffect->addTechnique(m_phongAlphaES2Technique);
    m_phongEffect->addTechnique(m_phongAlphaRHITechnique);

    m_phongEffect->addParameter(m_ambientParameter);
    m_phongEffect->addParameter(m_diffuseParameter);
    m_phongEffect->addParameter(m_specularParameter);
    m_phongEffect->addParameter(m_shininessParameter);

    q->setEffect(m_phongEffect);
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/defaults/qphongalphamaterial.cpp, line 166, as _ZN10Qt3DExtras26QPhongAlphaMaterialPrivate20handleAmbientChangedERK8QVariant
namespace Qt3DExtras {
using namespace Qt3DRender;
inline void QPhongAlphaMaterialPrivate::handleAmbientChanged(const QVariant &var)
{
    Q_Q(QPhongAlphaMaterial);
    emit q->ambientChanged(var.value<QColor>());
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/defaults/qphongalphamaterial.cpp, line 172, as _ZN10Qt3DExtras26QPhongAlphaMaterialPrivate20handleDiffuseChangedERK8QVariant
namespace Qt3DExtras {
using namespace Qt3DRender;
inline void QPhongAlphaMaterialPrivate::handleDiffuseChanged(const QVariant &var)
{
    Q_Q(QPhongAlphaMaterial);
    emit q->diffuseChanged(var.value<QColor>());
    emit q->alphaChanged(var.value<QColor>().alphaF());
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/defaults/qphongalphamaterial.cpp, line 179, as _ZN10Qt3DExtras26QPhongAlphaMaterialPrivate21handleSpecularChangedERK8QVariant
namespace Qt3DExtras {
using namespace Qt3DRender;
inline void QPhongAlphaMaterialPrivate::handleSpecularChanged(const QVariant &var)
{
    Q_Q(QPhongAlphaMaterial);
    emit q->specularChanged(var.value<QColor>());
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/defaults/qphongalphamaterial.cpp, line 185, as _ZN10Qt3DExtras26QPhongAlphaMaterialPrivate22handleShininessChangedERK8QVariant
namespace Qt3DExtras {
using namespace Qt3DRender;
inline void QPhongAlphaMaterialPrivate::handleShininessChanged(const QVariant &var)
{
    Q_Q(QPhongAlphaMaterial);
    emit q->shininessChanged(var.toFloat());
}
}  // namespace Qt3DExtras
//  -----------------------------------------------------------------------

//  A Qt3DExtras::QPhongAlphaMaterialPrivate that Python can take functions over in. Every Qt3DExtras::QPhongAlphaMaterialPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DExtras_QPhongAlphaMaterialPrivateCall0)(const void *, Qt3DCore::QScene *, int *);
typedef void (*CuteQt3DExtras_QPhongAlphaMaterialPrivateCall1)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DExtras_QPhongAlphaMaterialPrivateCall2)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DExtras_QPhongAlphaMaterialPrivate : public Qt3DExtras::QPhongAlphaMaterialPrivate {
public:
  using Qt3DExtras::QPhongAlphaMaterialPrivate::QPhongAlphaMaterialPrivate;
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
      CuteQt3DExtras_QPhongAlphaMaterialPrivateCall0 call = reinterpret_cast<CuteQt3DExtras_QPhongAlphaMaterialPrivateCall0>(taken[0]);
      call(this, scene, &handled);
      if (handled) return;
    }
    Qt3DCore::QNodePrivate::setScene(scene);
  }

  //  void Qt3DCore::QNodePrivate::update()
  void update() override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DExtras_QPhongAlphaMaterialPrivateCall1 call = reinterpret_cast<CuteQt3DExtras_QPhongAlphaMaterialPrivateCall1>(taken[1]);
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
      CuteQt3DExtras_QPhongAlphaMaterialPrivateCall2 call = reinterpret_cast<CuteQt3DExtras_QPhongAlphaMaterialPrivateCall2>(taken[2]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DExtras::QPhongAlphaMaterialPrivate::QPhongAlphaMaterialPrivate()
extern "C" Q_DECL_EXPORT
Qt3DExtras::QPhongAlphaMaterialPrivate *ritual_ZN10Qt3DExtras26QPhongAlphaMaterialPrivateC1Ev() {
  return new CuteQt3DExtras_QPhongAlphaMaterialPrivate();
}

//  void Qt3DExtras::QPhongAlphaMaterialPrivate::init()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras26QPhongAlphaMaterialPrivate4initEv(
    Qt3DExtras::QPhongAlphaMaterialPrivate *self) {
  self->init();
}

//  void Qt3DExtras::QPhongAlphaMaterialPrivate::handleAmbientChanged(const
//      QVariant &var)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras26QPhongAlphaMaterialPrivate20handleAmbientChangedERK8QVariant(
    Qt3DExtras::QPhongAlphaMaterialPrivate *self,
    const QVariant *var) {
  self->handleAmbientChanged(*var);
}

//  void Qt3DExtras::QPhongAlphaMaterialPrivate::handleDiffuseChanged(const
//      QVariant &var)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras26QPhongAlphaMaterialPrivate20handleDiffuseChangedERK8QVariant(
    Qt3DExtras::QPhongAlphaMaterialPrivate *self,
    const QVariant *var) {
  self->handleDiffuseChanged(*var);
}

//  void Qt3DExtras::QPhongAlphaMaterialPrivate::handleSpecularChanged(const
//      QVariant &var)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras26QPhongAlphaMaterialPrivate21handleSpecularChangedERK8QVariant(
    Qt3DExtras::QPhongAlphaMaterialPrivate *self,
    const QVariant *var) {
  self->handleSpecularChanged(*var);
}

//  void Qt3DExtras::QPhongAlphaMaterialPrivate::handleShininessChanged(const
//      QVariant &var)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras26QPhongAlphaMaterialPrivate22handleShininessChangedERK8QVariant(
    Qt3DExtras::QPhongAlphaMaterialPrivate *self,
    const QVariant *var) {
  self->handleShininessChanged(*var);
}

//  QPhongAlphaMaterial *Qt3DExtras::QPhongAlphaMaterialPrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DExtras::QPhongAlphaMaterial *ritual_ZN10Qt3DExtras26QPhongAlphaMaterialPrivate6q_funcEv(
    Qt3DExtras::QPhongAlphaMaterialPrivate *self) {
  return self->q_func();
}

//  const QPhongAlphaMaterial
//      *Qt3DExtras::QPhongAlphaMaterialPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Qt3DExtras::QPhongAlphaMaterial *ritual_ZNK10Qt3DExtras26QPhongAlphaMaterialPrivate6q_funcEv(
    const Qt3DExtras::QPhongAlphaMaterialPrivate *self) {
  return self->q_func();
}

//  a Python function taken by a CuteQt3DExtras_QPhongAlphaMaterialPrivate,
//      for the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DExtras_QPhongAlphaMaterialPrivate(
    Qt3DExtras::QPhongAlphaMaterialPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DExtras_QPhongAlphaMaterialPrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member Qt3DRender::QEffect *
//      Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongEffect
extern "C" Q_DECL_EXPORT
Qt3DRender::QEffect *ritual_get_10Qt3DExtras26QPhongAlphaMaterialPrivate13m_phongEffect(
    Qt3DExtras::QPhongAlphaMaterialPrivate *self) {
  return self->m_phongEffect;
}

//  writes the data member Qt3DRender::QEffect *
//      Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongEffect
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras26QPhongAlphaMaterialPrivate13m_phongEffect(
    Qt3DExtras::QPhongAlphaMaterialPrivate *self,
    Qt3DRender::QEffect *value) {
  self->m_phongEffect = value;
}

//  reads the data member Qt3DRender::QParameter *
//      Qt3DExtras::QPhongAlphaMaterialPrivate::m_ambientParameter
extern "C" Q_DECL_EXPORT
Qt3DRender::QParameter *ritual_get_10Qt3DExtras26QPhongAlphaMaterialPrivate18m_ambientParameter(
    Qt3DExtras::QPhongAlphaMaterialPrivate *self) {
  return self->m_ambientParameter;
}

//  writes the data member Qt3DRender::QParameter *
//      Qt3DExtras::QPhongAlphaMaterialPrivate::m_ambientParameter
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras26QPhongAlphaMaterialPrivate18m_ambientParameter(
    Qt3DExtras::QPhongAlphaMaterialPrivate *self,
    Qt3DRender::QParameter *value) {
  self->m_ambientParameter = value;
}

//  reads the data member Qt3DRender::QParameter *
//      Qt3DExtras::QPhongAlphaMaterialPrivate::m_diffuseParameter
extern "C" Q_DECL_EXPORT
Qt3DRender::QParameter *ritual_get_10Qt3DExtras26QPhongAlphaMaterialPrivate18m_diffuseParameter(
    Qt3DExtras::QPhongAlphaMaterialPrivate *self) {
  return self->m_diffuseParameter;
}

//  writes the data member Qt3DRender::QParameter *
//      Qt3DExtras::QPhongAlphaMaterialPrivate::m_diffuseParameter
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras26QPhongAlphaMaterialPrivate18m_diffuseParameter(
    Qt3DExtras::QPhongAlphaMaterialPrivate *self,
    Qt3DRender::QParameter *value) {
  self->m_diffuseParameter = value;
}

//  reads the data member Qt3DRender::QParameter *
//      Qt3DExtras::QPhongAlphaMaterialPrivate::m_specularParameter
extern "C" Q_DECL_EXPORT
Qt3DRender::QParameter *ritual_get_10Qt3DExtras26QPhongAlphaMaterialPrivate19m_specularParameter(
    Qt3DExtras::QPhongAlphaMaterialPrivate *self) {
  return self->m_specularParameter;
}

//  writes the data member Qt3DRender::QParameter *
//      Qt3DExtras::QPhongAlphaMaterialPrivate::m_specularParameter
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras26QPhongAlphaMaterialPrivate19m_specularParameter(
    Qt3DExtras::QPhongAlphaMaterialPrivate *self,
    Qt3DRender::QParameter *value) {
  self->m_specularParameter = value;
}

//  reads the data member Qt3DRender::QParameter *
//      Qt3DExtras::QPhongAlphaMaterialPrivate::m_shininessParameter
extern "C" Q_DECL_EXPORT
Qt3DRender::QParameter *ritual_get_10Qt3DExtras26QPhongAlphaMaterialPrivate20m_shininessParameter(
    Qt3DExtras::QPhongAlphaMaterialPrivate *self) {
  return self->m_shininessParameter;
}

//  writes the data member Qt3DRender::QParameter *
//      Qt3DExtras::QPhongAlphaMaterialPrivate::m_shininessParameter
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras26QPhongAlphaMaterialPrivate20m_shininessParameter(
    Qt3DExtras::QPhongAlphaMaterialPrivate *self,
    Qt3DRender::QParameter *value) {
  self->m_shininessParameter = value;
}

//  reads the data member Qt3DRender::QTechnique *
//      Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaGL3Technique
extern "C" Q_DECL_EXPORT
Qt3DRender::QTechnique *ritual_get_10Qt3DExtras26QPhongAlphaMaterialPrivate24m_phongAlphaGL3Technique(
    Qt3DExtras::QPhongAlphaMaterialPrivate *self) {
  return self->m_phongAlphaGL3Technique;
}

//  writes the data member Qt3DRender::QTechnique *
//      Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaGL3Technique
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras26QPhongAlphaMaterialPrivate24m_phongAlphaGL3Technique(
    Qt3DExtras::QPhongAlphaMaterialPrivate *self,
    Qt3DRender::QTechnique *value) {
  self->m_phongAlphaGL3Technique = value;
}

//  reads the data member Qt3DRender::QTechnique *
//      Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaGL2Technique
extern "C" Q_DECL_EXPORT
Qt3DRender::QTechnique *ritual_get_10Qt3DExtras26QPhongAlphaMaterialPrivate24m_phongAlphaGL2Technique(
    Qt3DExtras::QPhongAlphaMaterialPrivate *self) {
  return self->m_phongAlphaGL2Technique;
}

//  writes the data member Qt3DRender::QTechnique *
//      Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaGL2Technique
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras26QPhongAlphaMaterialPrivate24m_phongAlphaGL2Technique(
    Qt3DExtras::QPhongAlphaMaterialPrivate *self,
    Qt3DRender::QTechnique *value) {
  self->m_phongAlphaGL2Technique = value;
}

//  reads the data member Qt3DRender::QTechnique *
//      Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaES2Technique
extern "C" Q_DECL_EXPORT
Qt3DRender::QTechnique *ritual_get_10Qt3DExtras26QPhongAlphaMaterialPrivate24m_phongAlphaES2Technique(
    Qt3DExtras::QPhongAlphaMaterialPrivate *self) {
  return self->m_phongAlphaES2Technique;
}

//  writes the data member Qt3DRender::QTechnique *
//      Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaES2Technique
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras26QPhongAlphaMaterialPrivate24m_phongAlphaES2Technique(
    Qt3DExtras::QPhongAlphaMaterialPrivate *self,
    Qt3DRender::QTechnique *value) {
  self->m_phongAlphaES2Technique = value;
}

//  reads the data member Qt3DRender::QTechnique *
//      Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaRHITechnique
extern "C" Q_DECL_EXPORT
Qt3DRender::QTechnique *ritual_get_10Qt3DExtras26QPhongAlphaMaterialPrivate24m_phongAlphaRHITechnique(
    Qt3DExtras::QPhongAlphaMaterialPrivate *self) {
  return self->m_phongAlphaRHITechnique;
}

//  writes the data member Qt3DRender::QTechnique *
//      Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaRHITechnique
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras26QPhongAlphaMaterialPrivate24m_phongAlphaRHITechnique(
    Qt3DExtras::QPhongAlphaMaterialPrivate *self,
    Qt3DRender::QTechnique *value) {
  self->m_phongAlphaRHITechnique = value;
}

//  reads the data member Qt3DRender::QRenderPass *
//      Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaGL3RenderPass
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderPass *ritual_get_10Qt3DExtras26QPhongAlphaMaterialPrivate25m_phongAlphaGL3RenderPass(
    Qt3DExtras::QPhongAlphaMaterialPrivate *self) {
  return self->m_phongAlphaGL3RenderPass;
}

//  writes the data member Qt3DRender::QRenderPass *
//      Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaGL3RenderPass
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras26QPhongAlphaMaterialPrivate25m_phongAlphaGL3RenderPass(
    Qt3DExtras::QPhongAlphaMaterialPrivate *self,
    Qt3DRender::QRenderPass *value) {
  self->m_phongAlphaGL3RenderPass = value;
}

//  reads the data member Qt3DRender::QRenderPass *
//      Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaGL2RenderPass
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderPass *ritual_get_10Qt3DExtras26QPhongAlphaMaterialPrivate25m_phongAlphaGL2RenderPass(
    Qt3DExtras::QPhongAlphaMaterialPrivate *self) {
  return self->m_phongAlphaGL2RenderPass;
}

//  writes the data member Qt3DRender::QRenderPass *
//      Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaGL2RenderPass
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras26QPhongAlphaMaterialPrivate25m_phongAlphaGL2RenderPass(
    Qt3DExtras::QPhongAlphaMaterialPrivate *self,
    Qt3DRender::QRenderPass *value) {
  self->m_phongAlphaGL2RenderPass = value;
}

//  reads the data member Qt3DRender::QRenderPass *
//      Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaES2RenderPass
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderPass *ritual_get_10Qt3DExtras26QPhongAlphaMaterialPrivate25m_phongAlphaES2RenderPass(
    Qt3DExtras::QPhongAlphaMaterialPrivate *self) {
  return self->m_phongAlphaES2RenderPass;
}

//  writes the data member Qt3DRender::QRenderPass *
//      Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaES2RenderPass
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras26QPhongAlphaMaterialPrivate25m_phongAlphaES2RenderPass(
    Qt3DExtras::QPhongAlphaMaterialPrivate *self,
    Qt3DRender::QRenderPass *value) {
  self->m_phongAlphaES2RenderPass = value;
}

//  reads the data member Qt3DRender::QRenderPass *
//      Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaRHIRenderPass
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderPass *ritual_get_10Qt3DExtras26QPhongAlphaMaterialPrivate25m_phongAlphaRHIRenderPass(
    Qt3DExtras::QPhongAlphaMaterialPrivate *self) {
  return self->m_phongAlphaRHIRenderPass;
}

//  writes the data member Qt3DRender::QRenderPass *
//      Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaRHIRenderPass
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras26QPhongAlphaMaterialPrivate25m_phongAlphaRHIRenderPass(
    Qt3DExtras::QPhongAlphaMaterialPrivate *self,
    Qt3DRender::QRenderPass *value) {
  self->m_phongAlphaRHIRenderPass = value;
}

//  reads the data member Qt3DRender::QShaderProgram *
//      Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaGL3Shader
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderProgram *ritual_get_10Qt3DExtras26QPhongAlphaMaterialPrivate21m_phongAlphaGL3Shader(
    Qt3DExtras::QPhongAlphaMaterialPrivate *self) {
  return self->m_phongAlphaGL3Shader;
}

//  writes the data member Qt3DRender::QShaderProgram *
//      Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaGL3Shader
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras26QPhongAlphaMaterialPrivate21m_phongAlphaGL3Shader(
    Qt3DExtras::QPhongAlphaMaterialPrivate *self,
    Qt3DRender::QShaderProgram *value) {
  self->m_phongAlphaGL3Shader = value;
}

//  reads the data member Qt3DRender::QShaderProgramBuilder *
//      Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaGL3ShaderBuilder
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderProgramBuilder *ritual_get_10Qt3DExtras26QPhongAlphaMaterialPrivate28m_phongAlphaGL3ShaderBuilder(
    Qt3DExtras::QPhongAlphaMaterialPrivate *self) {
  return self->m_phongAlphaGL3ShaderBuilder;
}

//  writes the data member Qt3DRender::QShaderProgramBuilder *
//      Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaGL3ShaderBuilder
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras26QPhongAlphaMaterialPrivate28m_phongAlphaGL3ShaderBuilder(
    Qt3DExtras::QPhongAlphaMaterialPrivate *self,
    Qt3DRender::QShaderProgramBuilder *value) {
  self->m_phongAlphaGL3ShaderBuilder = value;
}

//  reads the data member Qt3DRender::QShaderProgram *
//      Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaGL2ES2Shader
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderProgram *ritual_get_10Qt3DExtras26QPhongAlphaMaterialPrivate24m_phongAlphaGL2ES2Shader(
    Qt3DExtras::QPhongAlphaMaterialPrivate *self) {
  return self->m_phongAlphaGL2ES2Shader;
}

//  writes the data member Qt3DRender::QShaderProgram *
//      Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaGL2ES2Shader
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras26QPhongAlphaMaterialPrivate24m_phongAlphaGL2ES2Shader(
    Qt3DExtras::QPhongAlphaMaterialPrivate *self,
    Qt3DRender::QShaderProgram *value) {
  self->m_phongAlphaGL2ES2Shader = value;
}

//  reads the data member Qt3DRender::QShaderProgramBuilder *
//      Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaGL2ES2ShaderBuild
//      er
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderProgramBuilder *ritual_get_10Qt3DExtras26QPhongAlphaMaterialPrivate31m_phongAlphaGL2ES2ShaderBuilder(
    Qt3DExtras::QPhongAlphaMaterialPrivate *self) {
  return self->m_phongAlphaGL2ES2ShaderBuilder;
}

//  writes the data member Qt3DRender::QShaderProgramBuilder *
//      Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaGL2ES2ShaderBuild
//      er
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras26QPhongAlphaMaterialPrivate31m_phongAlphaGL2ES2ShaderBuilder(
    Qt3DExtras::QPhongAlphaMaterialPrivate *self,
    Qt3DRender::QShaderProgramBuilder *value) {
  self->m_phongAlphaGL2ES2ShaderBuilder = value;
}

//  reads the data member Qt3DRender::QShaderProgram *
//      Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaRHIShader
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderProgram *ritual_get_10Qt3DExtras26QPhongAlphaMaterialPrivate21m_phongAlphaRHIShader(
    Qt3DExtras::QPhongAlphaMaterialPrivate *self) {
  return self->m_phongAlphaRHIShader;
}

//  writes the data member Qt3DRender::QShaderProgram *
//      Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaRHIShader
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras26QPhongAlphaMaterialPrivate21m_phongAlphaRHIShader(
    Qt3DExtras::QPhongAlphaMaterialPrivate *self,
    Qt3DRender::QShaderProgram *value) {
  self->m_phongAlphaRHIShader = value;
}

//  reads the data member Qt3DRender::QShaderProgramBuilder *
//      Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaRHIShaderBuilder
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderProgramBuilder *ritual_get_10Qt3DExtras26QPhongAlphaMaterialPrivate28m_phongAlphaRHIShaderBuilder(
    Qt3DExtras::QPhongAlphaMaterialPrivate *self) {
  return self->m_phongAlphaRHIShaderBuilder;
}

//  writes the data member Qt3DRender::QShaderProgramBuilder *
//      Qt3DExtras::QPhongAlphaMaterialPrivate::m_phongAlphaRHIShaderBuilder
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras26QPhongAlphaMaterialPrivate28m_phongAlphaRHIShaderBuilder(
    Qt3DExtras::QPhongAlphaMaterialPrivate *self,
    Qt3DRender::QShaderProgramBuilder *value) {
  self->m_phongAlphaRHIShaderBuilder = value;
}

//  reads the data member Qt3DRender::QNoDepthMask *
//      Qt3DExtras::QPhongAlphaMaterialPrivate::m_noDepthMask
extern "C" Q_DECL_EXPORT
Qt3DRender::QNoDepthMask *ritual_get_10Qt3DExtras26QPhongAlphaMaterialPrivate13m_noDepthMask(
    Qt3DExtras::QPhongAlphaMaterialPrivate *self) {
  return self->m_noDepthMask;
}

//  writes the data member Qt3DRender::QNoDepthMask *
//      Qt3DExtras::QPhongAlphaMaterialPrivate::m_noDepthMask
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras26QPhongAlphaMaterialPrivate13m_noDepthMask(
    Qt3DExtras::QPhongAlphaMaterialPrivate *self,
    Qt3DRender::QNoDepthMask *value) {
  self->m_noDepthMask = value;
}

//  reads the data member Qt3DRender::QBlendEquationArguments *
//      Qt3DExtras::QPhongAlphaMaterialPrivate::m_blendState
extern "C" Q_DECL_EXPORT
Qt3DRender::QBlendEquationArguments *ritual_get_10Qt3DExtras26QPhongAlphaMaterialPrivate12m_blendState(
    Qt3DExtras::QPhongAlphaMaterialPrivate *self) {
  return self->m_blendState;
}

//  writes the data member Qt3DRender::QBlendEquationArguments *
//      Qt3DExtras::QPhongAlphaMaterialPrivate::m_blendState
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras26QPhongAlphaMaterialPrivate12m_blendState(
    Qt3DExtras::QPhongAlphaMaterialPrivate *self,
    Qt3DRender::QBlendEquationArguments *value) {
  self->m_blendState = value;
}

//  reads the data member Qt3DRender::QBlendEquation *
//      Qt3DExtras::QPhongAlphaMaterialPrivate::m_blendEquation
extern "C" Q_DECL_EXPORT
Qt3DRender::QBlendEquation *ritual_get_10Qt3DExtras26QPhongAlphaMaterialPrivate15m_blendEquation(
    Qt3DExtras::QPhongAlphaMaterialPrivate *self) {
  return self->m_blendEquation;
}

//  writes the data member Qt3DRender::QBlendEquation *
//      Qt3DExtras::QPhongAlphaMaterialPrivate::m_blendEquation
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras26QPhongAlphaMaterialPrivate15m_blendEquation(
    Qt3DExtras::QPhongAlphaMaterialPrivate *self,
    Qt3DRender::QBlendEquation *value) {
  self->m_blendEquation = value;
}

//  reads the data member Qt3DRender::QFilterKey *
//      Qt3DExtras::QPhongAlphaMaterialPrivate::m_filterKey
extern "C" Q_DECL_EXPORT
Qt3DRender::QFilterKey *ritual_get_10Qt3DExtras26QPhongAlphaMaterialPrivate11m_filterKey(
    Qt3DExtras::QPhongAlphaMaterialPrivate *self) {
  return self->m_filterKey;
}

//  writes the data member Qt3DRender::QFilterKey *
//      Qt3DExtras::QPhongAlphaMaterialPrivate::m_filterKey
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras26QPhongAlphaMaterialPrivate11m_filterKey(
    Qt3DExtras::QPhongAlphaMaterialPrivate *self,
    Qt3DRender::QFilterKey *value) {
  self->m_filterKey = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DExtras::QPhongAlphaMaterialPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DExtras_QPhongAlphaMaterialPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DExtras::QPhongAlphaMaterialPrivate>());
}
