//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DExtras/6.12.0/Qt3DExtras/private/qnormaldiffusemapmaterial_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <Qt3DExtras/Qt3DExtras>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DExtras/private/qnormaldiffusemapmaterial_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qvariant.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DExtras/qnormaldiffusemapmaterial.h>
#include <Qt3DExtras/private/qnormaldiffusemapmaterial_p.h>
#include <Qt3DRender/qfilterkey.h>
#include <Qt3DRender/qeffect.h>
#include <Qt3DRender/qtexture.h>
#include <Qt3DRender/qtechnique.h>
#include <Qt3DRender/qparameter.h>
#include <Qt3DRender/qshaderprogram.h>
#include <Qt3DRender/qshaderprogrambuilder.h>
#include <Qt3DRender/qrenderpass.h>
#include <Qt3DRender/qgraphicsapifilter.h>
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

//  from ../qt3d/src/extras/defaults/qnormaldiffusemapmaterial.cpp, line 66, as _ZN10Qt3DExtras32QNormalDiffuseMapMaterialPrivate4initEv
namespace Qt3DExtras {
using namespace Qt3DRender;
inline void QNormalDiffuseMapMaterialPrivate::init()
{
    Q_Q(QNormalDiffuseMapMaterial);

    connect(m_ambientParameter, &Qt3DRender::QParameter::valueChanged,
            this, &QNormalDiffuseMapMaterialPrivate::handleAmbientChanged);
    connect(m_diffuseParameter, &Qt3DRender::QParameter::valueChanged,
            this, &QNormalDiffuseMapMaterialPrivate::handleDiffuseChanged);
    connect(m_normalParameter, &Qt3DRender::QParameter::valueChanged,
            this, &QNormalDiffuseMapMaterialPrivate::handleNormalChanged);
    connect(m_specularParameter, &Qt3DRender::QParameter::valueChanged,
            this, &QNormalDiffuseMapMaterialPrivate::handleSpecularChanged);
    connect(m_shininessParameter, &Qt3DRender::QParameter::valueChanged,
            this, &QNormalDiffuseMapMaterialPrivate::handleShininessChanged);
    connect(m_textureScaleParameter, &Qt3DRender::QParameter::valueChanged,
            this, &QNormalDiffuseMapMaterialPrivate::handleTextureScaleChanged);

    m_normalDiffuseGL3Shader->setVertexShaderCode(QShaderProgram::loadSource(QUrl(QStringLiteral("qrc:/shaders/gl3/default.vert"))));
    m_normalDiffuseGL3ShaderBuilder->setParent(q);
    m_normalDiffuseGL3ShaderBuilder->setShaderProgram(m_normalDiffuseGL3Shader);
    m_normalDiffuseGL3ShaderBuilder->setFragmentShaderGraph(QUrl(QStringLiteral("qrc:/shaders/graphs/phong.frag.json")));
    m_normalDiffuseGL3ShaderBuilder->setEnabledLayers({QStringLiteral("diffuseTexture"),
                                                       QStringLiteral("specular"),
                                                       QStringLiteral("normalTexture")});

    m_normalDiffuseGL2ES2Shader->setVertexShaderCode(QShaderProgram::loadSource(QUrl(QStringLiteral("qrc:/shaders/es2/default.vert"))));
    m_normalDiffuseGL2ES2ShaderBuilder->setParent(q);
    m_normalDiffuseGL2ES2ShaderBuilder->setShaderProgram(m_normalDiffuseGL2ES2Shader);
    m_normalDiffuseGL2ES2ShaderBuilder->setFragmentShaderGraph(QUrl(QStringLiteral("qrc:/shaders/graphs/phong.frag.json")));
    m_normalDiffuseGL2ES2ShaderBuilder->setEnabledLayers({QStringLiteral("diffuseTexture"),
                                                          QStringLiteral("specular"),
                                                          QStringLiteral("normalTexture")});

    m_normalDiffuseRHIShader->setVertexShaderCode(QShaderProgram::loadSource(QUrl(QStringLiteral("qrc:/shaders/rhi/default_pos_norm_tex_tan.vert"))));
    m_normalDiffuseRHIShaderBuilder->setParent(q);
    m_normalDiffuseRHIShaderBuilder->setShaderProgram(m_normalDiffuseRHIShader);
    m_normalDiffuseRHIShaderBuilder->setFragmentShaderGraph(QUrl(QStringLiteral("qrc:/shaders/graphs/phong.frag.json")));
    m_normalDiffuseRHIShaderBuilder->setEnabledLayers({QStringLiteral("diffuseTexture"),
                                                       QStringLiteral("specular"),
                                                       QStringLiteral("normalTexture")});

    m_normalDiffuseGL3Technique->graphicsApiFilter()->setApi(QGraphicsApiFilter::OpenGL);
    m_normalDiffuseGL3Technique->graphicsApiFilter()->setMajorVersion(3);
    m_normalDiffuseGL3Technique->graphicsApiFilter()->setMinorVersion(1);
    m_normalDiffuseGL3Technique->graphicsApiFilter()->setProfile(QGraphicsApiFilter::CoreProfile);

    m_normalDiffuseGL2Technique->graphicsApiFilter()->setApi(QGraphicsApiFilter::OpenGL);
    m_normalDiffuseGL2Technique->graphicsApiFilter()->setMajorVersion(2);
    m_normalDiffuseGL2Technique->graphicsApiFilter()->setMinorVersion(0);
    m_normalDiffuseGL2Technique->graphicsApiFilter()->setProfile(QGraphicsApiFilter::NoProfile);

    m_normalDiffuseES2Technique->graphicsApiFilter()->setApi(QGraphicsApiFilter::OpenGLES);
    m_normalDiffuseES2Technique->graphicsApiFilter()->setMajorVersion(2);
    m_normalDiffuseES2Technique->graphicsApiFilter()->setMinorVersion(0);
    m_normalDiffuseES2Technique->graphicsApiFilter()->setProfile(QGraphicsApiFilter::NoProfile);

    m_normalDiffuseRHITechnique->graphicsApiFilter()->setApi(QGraphicsApiFilter::RHI);
    m_normalDiffuseRHITechnique->graphicsApiFilter()->setMajorVersion(1);
    m_normalDiffuseRHITechnique->graphicsApiFilter()->setMinorVersion(0);

    m_filterKey->setParent(q);
    m_filterKey->setName(QStringLiteral("renderingStyle"));
    m_filterKey->setValue(QStringLiteral("forward"));

    m_normalDiffuseGL3Technique->addFilterKey(m_filterKey);
    m_normalDiffuseGL2Technique->addFilterKey(m_filterKey);
    m_normalDiffuseES2Technique->addFilterKey(m_filterKey);
    m_normalDiffuseRHITechnique->addFilterKey(m_filterKey);

    m_normalDiffuseGL3RenderPass->setShaderProgram(m_normalDiffuseGL3Shader);
    m_normalDiffuseGL2RenderPass->setShaderProgram(m_normalDiffuseGL2ES2Shader);
    m_normalDiffuseES2RenderPass->setShaderProgram(m_normalDiffuseGL2ES2Shader);
    m_normalDiffuseRHIRenderPass->setShaderProgram(m_normalDiffuseRHIShader);

    m_normalDiffuseGL3Technique->addRenderPass(m_normalDiffuseGL3RenderPass);
    m_normalDiffuseGL2Technique->addRenderPass(m_normalDiffuseGL2RenderPass);
    m_normalDiffuseES2Technique->addRenderPass(m_normalDiffuseES2RenderPass);
    m_normalDiffuseRHITechnique->addRenderPass(m_normalDiffuseRHIRenderPass);

    m_normalDiffuseEffect->addTechnique(m_normalDiffuseGL3Technique);
    m_normalDiffuseEffect->addTechnique(m_normalDiffuseGL2Technique);
    m_normalDiffuseEffect->addTechnique(m_normalDiffuseES2Technique);
    m_normalDiffuseEffect->addTechnique(m_normalDiffuseRHITechnique);

    m_normalDiffuseEffect->addParameter(m_ambientParameter);
    m_normalDiffuseEffect->addParameter(m_diffuseParameter);
    m_normalDiffuseEffect->addParameter(m_normalParameter);
    m_normalDiffuseEffect->addParameter(m_specularParameter);
    m_normalDiffuseEffect->addParameter(m_shininessParameter);
    m_normalDiffuseEffect->addParameter(m_textureScaleParameter);

    q->setEffect(m_normalDiffuseEffect);
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/defaults/qnormaldiffusemapmaterial.cpp, line 26, as _ZN10Qt3DExtras32QNormalDiffuseMapMaterialPrivateC1Ev
namespace Qt3DExtras {
using namespace Qt3DRender;
inline QNormalDiffuseMapMaterialPrivate::QNormalDiffuseMapMaterialPrivate()
    : QMaterialPrivate()
    , m_normalDiffuseEffect(new QEffect())
    , m_diffuseTexture(new QTexture2D())
    , m_normalTexture(new QTexture2D())
    , m_ambientParameter(new QParameter(QStringLiteral("ka"), QColor::fromRgbF(0.1f, 0.1f, 0.1f, 1.0f)))
    , m_diffuseParameter(new QParameter(QStringLiteral("diffuseTexture"), m_diffuseTexture))
    , m_normalParameter(new QParameter(QStringLiteral("normalTexture"), m_normalTexture))
    , m_specularParameter(new QParameter(QStringLiteral("ks"), QColor::fromRgbF(0.01f, 0.01f, 0.01f, 1.0f)))
    , m_shininessParameter(new QParameter(QStringLiteral("shininess"), 150.0f))
    , m_textureScaleParameter(new QParameter(QStringLiteral("texCoordScale"), 1.0f))
    , m_normalDiffuseGL3Technique(new QTechnique())
    , m_normalDiffuseGL2Technique(new QTechnique())
    , m_normalDiffuseES2Technique(new QTechnique())
    , m_normalDiffuseRHITechnique(new QTechnique())
    , m_normalDiffuseGL3RenderPass(new QRenderPass())
    , m_normalDiffuseGL2RenderPass(new QRenderPass())
    , m_normalDiffuseES2RenderPass(new QRenderPass())
    , m_normalDiffuseRHIRenderPass(new QRenderPass())
    , m_normalDiffuseGL3Shader(new QShaderProgram())
    , m_normalDiffuseGL3ShaderBuilder(new QShaderProgramBuilder())
    , m_normalDiffuseGL2ES2Shader(new QShaderProgram())
    , m_normalDiffuseGL2ES2ShaderBuilder(new QShaderProgramBuilder())
    , m_normalDiffuseRHIShader(new QShaderProgram())
    , m_normalDiffuseRHIShaderBuilder(new QShaderProgramBuilder())
    , m_filterKey(new QFilterKey)
{
    m_diffuseTexture->setMagnificationFilter(QAbstractTexture::Linear);
    m_diffuseTexture->setMinificationFilter(QAbstractTexture::LinearMipMapLinear);
    m_diffuseTexture->setWrapMode(QTextureWrapMode(QTextureWrapMode::Repeat));
    m_diffuseTexture->setGenerateMipMaps(true);
    m_diffuseTexture->setMaximumAnisotropy(16.0f);

    m_normalTexture->setMagnificationFilter(QAbstractTexture::Linear);
    m_normalTexture->setMinificationFilter(QAbstractTexture::LinearMipMapLinear);
    m_normalTexture->setWrapMode(QTextureWrapMode(QTextureWrapMode::Repeat));
    m_normalTexture->setGenerateMipMaps(true);
    m_normalTexture->setMaximumAnisotropy(16.0f);
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/defaults/qnormaldiffusemapmaterial.cpp, line 160, as _ZN10Qt3DExtras32QNormalDiffuseMapMaterialPrivate20handleAmbientChangedERK8QVariant
namespace Qt3DExtras {
using namespace Qt3DRender;
inline void QNormalDiffuseMapMaterialPrivate::handleAmbientChanged(const QVariant &var)
{
    Q_Q(QNormalDiffuseMapMaterial);
    emit q->ambientChanged(var.value<QColor>());
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/defaults/qnormaldiffusemapmaterial.cpp, line 166, as _ZN10Qt3DExtras32QNormalDiffuseMapMaterialPrivate20handleDiffuseChangedERK8QVariant
namespace Qt3DExtras {
using namespace Qt3DRender;
inline void QNormalDiffuseMapMaterialPrivate::handleDiffuseChanged(const QVariant &var)
{
    Q_Q(QNormalDiffuseMapMaterial);
    emit q->diffuseChanged(var.value<QAbstractTexture *>());
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/defaults/qnormaldiffusemapmaterial.cpp, line 172, as _ZN10Qt3DExtras32QNormalDiffuseMapMaterialPrivate19handleNormalChangedERK8QVariant
namespace Qt3DExtras {
using namespace Qt3DRender;
inline void QNormalDiffuseMapMaterialPrivate::handleNormalChanged(const QVariant &var)
{
    Q_Q(QNormalDiffuseMapMaterial);
    emit q->normalChanged(var.value<QAbstractTexture *>());
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/defaults/qnormaldiffusemapmaterial.cpp, line 178, as _ZN10Qt3DExtras32QNormalDiffuseMapMaterialPrivate21handleSpecularChangedERK8QVariant
namespace Qt3DExtras {
using namespace Qt3DRender;
inline void QNormalDiffuseMapMaterialPrivate::handleSpecularChanged(const QVariant &var)
{
    Q_Q(QNormalDiffuseMapMaterial);
    emit q->specularChanged(var.value<QColor>());
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/defaults/qnormaldiffusemapmaterial.cpp, line 184, as _ZN10Qt3DExtras32QNormalDiffuseMapMaterialPrivate22handleShininessChangedERK8QVariant
namespace Qt3DExtras {
using namespace Qt3DRender;
inline void QNormalDiffuseMapMaterialPrivate::handleShininessChanged(const QVariant &var)
{
    Q_Q(QNormalDiffuseMapMaterial);
    emit q->shininessChanged(var.toFloat());
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/defaults/qnormaldiffusemapmaterial.cpp, line 190, as _ZN10Qt3DExtras32QNormalDiffuseMapMaterialPrivate25handleTextureScaleChangedERK8QVariant
namespace Qt3DExtras {
using namespace Qt3DRender;
inline void QNormalDiffuseMapMaterialPrivate::handleTextureScaleChanged(const QVariant &var)
{
    Q_Q(QNormalDiffuseMapMaterial);
    emit q->textureScaleChanged(var.toFloat());
}
}  // namespace Qt3DExtras
//  -----------------------------------------------------------------------

//  A Qt3DExtras::QNormalDiffuseMapMaterialPrivate that Python can take functions over in. Every Qt3DExtras::QNormalDiffuseMapMaterialPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DExtras_QNormalDiffuseMapMaterialPrivateCall0)(const void *, int *);
typedef void (*CuteQt3DExtras_QNormalDiffuseMapMaterialPrivateCall1)(const void *, Qt3DCore::QScene *, int *);
typedef void (*CuteQt3DExtras_QNormalDiffuseMapMaterialPrivateCall2)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DExtras_QNormalDiffuseMapMaterialPrivateCall3)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DExtras_QNormalDiffuseMapMaterialPrivate : public Qt3DExtras::QNormalDiffuseMapMaterialPrivate {
public:
  using Qt3DExtras::QNormalDiffuseMapMaterialPrivate::QNormalDiffuseMapMaterialPrivate;
  void *taken[4] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN10Qt3DExtras32QNormalDiffuseMapMaterialPrivate4initEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8Qt3DCore12QNodePrivate8setSceneEPNS_6QSceneE")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8Qt3DCore12QNodePrivate6updateEv")) {
      taken[2] = call;
      return true;
    }
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

  //  void Qt3DExtras::QNormalDiffuseMapMaterialPrivate::init()
  void init() override {
    if (taken[0]) {
      int handled = 0;
      CuteQt3DExtras_QNormalDiffuseMapMaterialPrivateCall0 call = reinterpret_cast<CuteQt3DExtras_QNormalDiffuseMapMaterialPrivateCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate::init();
  }

  //  void Qt3DCore::QNodePrivate::setScene(QScene *scene)
  void setScene(Qt3DCore::QScene *scene) override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DExtras_QNormalDiffuseMapMaterialPrivateCall1 call = reinterpret_cast<CuteQt3DExtras_QNormalDiffuseMapMaterialPrivateCall1>(taken[1]);
      call(this, scene, &handled);
      if (handled) return;
    }
    Qt3DCore::QNodePrivate::setScene(scene);
  }

  //  void Qt3DCore::QNodePrivate::update()
  void update() override {
    if (taken[2]) {
      int handled = 0;
      CuteQt3DExtras_QNormalDiffuseMapMaterialPrivateCall2 call = reinterpret_cast<CuteQt3DExtras_QNormalDiffuseMapMaterialPrivateCall2>(taken[2]);
      call(this, &handled);
      if (handled) return;
    }
    Qt3DCore::QNodePrivate::update();
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[3]) {
      int handled = 0;
      CuteQt3DExtras_QNormalDiffuseMapMaterialPrivateCall3 call = reinterpret_cast<CuteQt3DExtras_QNormalDiffuseMapMaterialPrivateCall3>(taken[3]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DExtras::QNormalDiffuseMapMaterialPrivate::QNormalDiffuseMapMaterialPr
//      ivate()
extern "C" Q_DECL_EXPORT
Qt3DExtras::QNormalDiffuseMapMaterialPrivate *ritual_ZN10Qt3DExtras32QNormalDiffuseMapMaterialPrivateC1Ev() {
  return new CuteQt3DExtras_QNormalDiffuseMapMaterialPrivate();
}

//  void Qt3DExtras::QNormalDiffuseMapMaterialPrivate::init()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras32QNormalDiffuseMapMaterialPrivate4initEv(
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate *self) {
  self->init();
}

//  void
//      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::handleAmbientChanged(co
//      nst QVariant &var)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras32QNormalDiffuseMapMaterialPrivate20handleAmbientChangedERK8QVariant(
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate *self,
    const QVariant *var) {
  self->handleAmbientChanged(*var);
}

//  void
//      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::handleDiffuseChanged(co
//      nst QVariant &var)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras32QNormalDiffuseMapMaterialPrivate20handleDiffuseChangedERK8QVariant(
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate *self,
    const QVariant *var) {
  self->handleDiffuseChanged(*var);
}

//  void
//      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::handleNormalChanged(con
//      st QVariant &var)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras32QNormalDiffuseMapMaterialPrivate19handleNormalChangedERK8QVariant(
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate *self,
    const QVariant *var) {
  self->handleNormalChanged(*var);
}

//  void
//      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::handleSpecularChanged(c
//      onst QVariant &var)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras32QNormalDiffuseMapMaterialPrivate21handleSpecularChangedERK8QVariant(
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate *self,
    const QVariant *var) {
  self->handleSpecularChanged(*var);
}

//  void Qt3DExtras::QNormalDiffuseMapMaterialPrivate::handleShininessChanged
//      (const QVariant &var)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras32QNormalDiffuseMapMaterialPrivate22handleShininessChangedERK8QVariant(
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate *self,
    const QVariant *var) {
  self->handleShininessChanged(*var);
}

//  void Qt3DExtras::QNormalDiffuseMapMaterialPrivate::handleTextureScaleChan
//      ged(const QVariant &var)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras32QNormalDiffuseMapMaterialPrivate25handleTextureScaleChangedERK8QVariant(
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate *self,
    const QVariant *var) {
  self->handleTextureScaleChanged(*var);
}

//  QNormalDiffuseMapMaterial
//      *Qt3DExtras::QNormalDiffuseMapMaterialPrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DExtras::QNormalDiffuseMapMaterial *ritual_ZN10Qt3DExtras32QNormalDiffuseMapMaterialPrivate6q_funcEv(
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate *self) {
  return self->q_func();
}

//  const QNormalDiffuseMapMaterial
//      *Qt3DExtras::QNormalDiffuseMapMaterialPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Qt3DExtras::QNormalDiffuseMapMaterial *ritual_ZNK10Qt3DExtras32QNormalDiffuseMapMaterialPrivate6q_funcEv(
    const Qt3DExtras::QNormalDiffuseMapMaterialPrivate *self) {
  return self->q_func();
}

//  a Python function taken by a
//      CuteQt3DExtras_QNormalDiffuseMapMaterialPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DExtras_QNormalDiffuseMapMaterialPrivate(
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DExtras_QNormalDiffuseMapMaterialPrivate *>(self)->take(key, call);
}

//  void Qt3DExtras::QNormalDiffuseMapMaterialPrivate::init()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10Qt3DExtras32QNormalDiffuseMapMaterialPrivate4initEv(
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate *self) {
  self->Qt3DExtras::QNormalDiffuseMapMaterialPrivate::init();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member Qt3DRender::QEffect *
//      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_normalDiffuseEffect
extern "C" Q_DECL_EXPORT
Qt3DRender::QEffect *ritual_get_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate21m_normalDiffuseEffect(
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate *self) {
  return self->m_normalDiffuseEffect;
}

//  writes the data member Qt3DRender::QEffect *
//      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_normalDiffuseEffect
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate21m_normalDiffuseEffect(
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate *self,
    Qt3DRender::QEffect *value) {
  self->m_normalDiffuseEffect = value;
}

//  reads the data member Qt3DRender::QAbstractTexture *
//      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_diffuseTexture
extern "C" Q_DECL_EXPORT
Qt3DRender::QAbstractTexture *ritual_get_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate16m_diffuseTexture(
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate *self) {
  return self->m_diffuseTexture;
}

//  writes the data member Qt3DRender::QAbstractTexture *
//      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_diffuseTexture
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate16m_diffuseTexture(
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate *self,
    Qt3DRender::QAbstractTexture *value) {
  self->m_diffuseTexture = value;
}

//  reads the data member Qt3DRender::QAbstractTexture *
//      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_normalTexture
extern "C" Q_DECL_EXPORT
Qt3DRender::QAbstractTexture *ritual_get_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate15m_normalTexture(
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate *self) {
  return self->m_normalTexture;
}

//  writes the data member Qt3DRender::QAbstractTexture *
//      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_normalTexture
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate15m_normalTexture(
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate *self,
    Qt3DRender::QAbstractTexture *value) {
  self->m_normalTexture = value;
}

//  reads the data member Qt3DRender::QParameter *
//      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_ambientParameter
extern "C" Q_DECL_EXPORT
Qt3DRender::QParameter *ritual_get_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate18m_ambientParameter(
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate *self) {
  return self->m_ambientParameter;
}

//  writes the data member Qt3DRender::QParameter *
//      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_ambientParameter
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate18m_ambientParameter(
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate *self,
    Qt3DRender::QParameter *value) {
  self->m_ambientParameter = value;
}

//  reads the data member Qt3DRender::QParameter *
//      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_diffuseParameter
extern "C" Q_DECL_EXPORT
Qt3DRender::QParameter *ritual_get_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate18m_diffuseParameter(
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate *self) {
  return self->m_diffuseParameter;
}

//  writes the data member Qt3DRender::QParameter *
//      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_diffuseParameter
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate18m_diffuseParameter(
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate *self,
    Qt3DRender::QParameter *value) {
  self->m_diffuseParameter = value;
}

//  reads the data member Qt3DRender::QParameter *
//      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_normalParameter
extern "C" Q_DECL_EXPORT
Qt3DRender::QParameter *ritual_get_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate17m_normalParameter(
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate *self) {
  return self->m_normalParameter;
}

//  writes the data member Qt3DRender::QParameter *
//      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_normalParameter
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate17m_normalParameter(
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate *self,
    Qt3DRender::QParameter *value) {
  self->m_normalParameter = value;
}

//  reads the data member Qt3DRender::QParameter *
//      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_specularParameter
extern "C" Q_DECL_EXPORT
Qt3DRender::QParameter *ritual_get_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate19m_specularParameter(
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate *self) {
  return self->m_specularParameter;
}

//  writes the data member Qt3DRender::QParameter *
//      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_specularParameter
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate19m_specularParameter(
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate *self,
    Qt3DRender::QParameter *value) {
  self->m_specularParameter = value;
}

//  reads the data member Qt3DRender::QParameter *
//      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_shininessParameter
extern "C" Q_DECL_EXPORT
Qt3DRender::QParameter *ritual_get_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate20m_shininessParameter(
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate *self) {
  return self->m_shininessParameter;
}

//  writes the data member Qt3DRender::QParameter *
//      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_shininessParameter
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate20m_shininessParameter(
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate *self,
    Qt3DRender::QParameter *value) {
  self->m_shininessParameter = value;
}

//  reads the data member Qt3DRender::QParameter *
//      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_textureScaleParameter
extern "C" Q_DECL_EXPORT
Qt3DRender::QParameter *ritual_get_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate23m_textureScaleParameter(
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate *self) {
  return self->m_textureScaleParameter;
}

//  writes the data member Qt3DRender::QParameter *
//      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_textureScaleParameter
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate23m_textureScaleParameter(
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate *self,
    Qt3DRender::QParameter *value) {
  self->m_textureScaleParameter = value;
}

//  reads the data member Qt3DRender::QTechnique *
//      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_normalDiffuseGL3Techn
//      ique
extern "C" Q_DECL_EXPORT
Qt3DRender::QTechnique *ritual_get_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate27m_normalDiffuseGL3Technique(
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate *self) {
  return self->m_normalDiffuseGL3Technique;
}

//  writes the data member Qt3DRender::QTechnique *
//      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_normalDiffuseGL3Techn
//      ique
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate27m_normalDiffuseGL3Technique(
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate *self,
    Qt3DRender::QTechnique *value) {
  self->m_normalDiffuseGL3Technique = value;
}

//  reads the data member Qt3DRender::QTechnique *
//      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_normalDiffuseGL2Techn
//      ique
extern "C" Q_DECL_EXPORT
Qt3DRender::QTechnique *ritual_get_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate27m_normalDiffuseGL2Technique(
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate *self) {
  return self->m_normalDiffuseGL2Technique;
}

//  writes the data member Qt3DRender::QTechnique *
//      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_normalDiffuseGL2Techn
//      ique
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate27m_normalDiffuseGL2Technique(
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate *self,
    Qt3DRender::QTechnique *value) {
  self->m_normalDiffuseGL2Technique = value;
}

//  reads the data member Qt3DRender::QTechnique *
//      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_normalDiffuseES2Techn
//      ique
extern "C" Q_DECL_EXPORT
Qt3DRender::QTechnique *ritual_get_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate27m_normalDiffuseES2Technique(
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate *self) {
  return self->m_normalDiffuseES2Technique;
}

//  writes the data member Qt3DRender::QTechnique *
//      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_normalDiffuseES2Techn
//      ique
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate27m_normalDiffuseES2Technique(
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate *self,
    Qt3DRender::QTechnique *value) {
  self->m_normalDiffuseES2Technique = value;
}

//  reads the data member Qt3DRender::QTechnique *
//      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_normalDiffuseRHITechn
//      ique
extern "C" Q_DECL_EXPORT
Qt3DRender::QTechnique *ritual_get_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate27m_normalDiffuseRHITechnique(
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate *self) {
  return self->m_normalDiffuseRHITechnique;
}

//  writes the data member Qt3DRender::QTechnique *
//      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_normalDiffuseRHITechn
//      ique
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate27m_normalDiffuseRHITechnique(
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate *self,
    Qt3DRender::QTechnique *value) {
  self->m_normalDiffuseRHITechnique = value;
}

//  reads the data member Qt3DRender::QRenderPass * Qt3DExtras::QNormalDiffus
//      eMapMaterialPrivate::m_normalDiffuseGL3RenderPass
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderPass *ritual_get_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate28m_normalDiffuseGL3RenderPass(
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate *self) {
  return self->m_normalDiffuseGL3RenderPass;
}

//  writes the data member Qt3DRender::QRenderPass * Qt3DExtras::QNormalDiffu
//      seMapMaterialPrivate::m_normalDiffuseGL3RenderPass
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate28m_normalDiffuseGL3RenderPass(
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate *self,
    Qt3DRender::QRenderPass *value) {
  self->m_normalDiffuseGL3RenderPass = value;
}

//  reads the data member Qt3DRender::QRenderPass * Qt3DExtras::QNormalDiffus
//      eMapMaterialPrivate::m_normalDiffuseGL2RenderPass
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderPass *ritual_get_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate28m_normalDiffuseGL2RenderPass(
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate *self) {
  return self->m_normalDiffuseGL2RenderPass;
}

//  writes the data member Qt3DRender::QRenderPass * Qt3DExtras::QNormalDiffu
//      seMapMaterialPrivate::m_normalDiffuseGL2RenderPass
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate28m_normalDiffuseGL2RenderPass(
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate *self,
    Qt3DRender::QRenderPass *value) {
  self->m_normalDiffuseGL2RenderPass = value;
}

//  reads the data member Qt3DRender::QRenderPass * Qt3DExtras::QNormalDiffus
//      eMapMaterialPrivate::m_normalDiffuseES2RenderPass
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderPass *ritual_get_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate28m_normalDiffuseES2RenderPass(
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate *self) {
  return self->m_normalDiffuseES2RenderPass;
}

//  writes the data member Qt3DRender::QRenderPass * Qt3DExtras::QNormalDiffu
//      seMapMaterialPrivate::m_normalDiffuseES2RenderPass
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate28m_normalDiffuseES2RenderPass(
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate *self,
    Qt3DRender::QRenderPass *value) {
  self->m_normalDiffuseES2RenderPass = value;
}

//  reads the data member Qt3DRender::QRenderPass * Qt3DExtras::QNormalDiffus
//      eMapMaterialPrivate::m_normalDiffuseRHIRenderPass
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderPass *ritual_get_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate28m_normalDiffuseRHIRenderPass(
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate *self) {
  return self->m_normalDiffuseRHIRenderPass;
}

//  writes the data member Qt3DRender::QRenderPass * Qt3DExtras::QNormalDiffu
//      seMapMaterialPrivate::m_normalDiffuseRHIRenderPass
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate28m_normalDiffuseRHIRenderPass(
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate *self,
    Qt3DRender::QRenderPass *value) {
  self->m_normalDiffuseRHIRenderPass = value;
}

//  reads the data member Qt3DRender::QShaderProgram *
//      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_normalDiffuseGL3Shade
//      r
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderProgram *ritual_get_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate24m_normalDiffuseGL3Shader(
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate *self) {
  return self->m_normalDiffuseGL3Shader;
}

//  writes the data member Qt3DRender::QShaderProgram *
//      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_normalDiffuseGL3Shade
//      r
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate24m_normalDiffuseGL3Shader(
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate *self,
    Qt3DRender::QShaderProgram *value) {
  self->m_normalDiffuseGL3Shader = value;
}

//  reads the data member Qt3DRender::QShaderProgramBuilder * Qt3DExtras::QNo
//      rmalDiffuseMapMaterialPrivate::m_normalDiffuseGL3ShaderBuilder
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderProgramBuilder *ritual_get_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate31m_normalDiffuseGL3ShaderBuilder(
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate *self) {
  return self->m_normalDiffuseGL3ShaderBuilder;
}

//  writes the data member Qt3DRender::QShaderProgramBuilder * Qt3DExtras::QN
//      ormalDiffuseMapMaterialPrivate::m_normalDiffuseGL3ShaderBuilder
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate31m_normalDiffuseGL3ShaderBuilder(
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate *self,
    Qt3DRender::QShaderProgramBuilder *value) {
  self->m_normalDiffuseGL3ShaderBuilder = value;
}

//  reads the data member Qt3DRender::QShaderProgram *
//      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_normalDiffuseGL2ES2Sh
//      ader
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderProgram *ritual_get_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate27m_normalDiffuseGL2ES2Shader(
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate *self) {
  return self->m_normalDiffuseGL2ES2Shader;
}

//  writes the data member Qt3DRender::QShaderProgram *
//      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_normalDiffuseGL2ES2Sh
//      ader
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate27m_normalDiffuseGL2ES2Shader(
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate *self,
    Qt3DRender::QShaderProgram *value) {
  self->m_normalDiffuseGL2ES2Shader = value;
}

//  reads the data member Qt3DRender::QShaderProgramBuilder * Qt3DExtras::QNo
//      rmalDiffuseMapMaterialPrivate::m_normalDiffuseGL2ES2ShaderBuilder
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderProgramBuilder *ritual_get_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate34m_normalDiffuseGL2ES2ShaderBuilder(
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate *self) {
  return self->m_normalDiffuseGL2ES2ShaderBuilder;
}

//  writes the data member Qt3DRender::QShaderProgramBuilder * Qt3DExtras::QN
//      ormalDiffuseMapMaterialPrivate::m_normalDiffuseGL2ES2ShaderBuilder
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate34m_normalDiffuseGL2ES2ShaderBuilder(
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate *self,
    Qt3DRender::QShaderProgramBuilder *value) {
  self->m_normalDiffuseGL2ES2ShaderBuilder = value;
}

//  reads the data member Qt3DRender::QShaderProgram *
//      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_normalDiffuseRHIShade
//      r
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderProgram *ritual_get_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate24m_normalDiffuseRHIShader(
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate *self) {
  return self->m_normalDiffuseRHIShader;
}

//  writes the data member Qt3DRender::QShaderProgram *
//      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_normalDiffuseRHIShade
//      r
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate24m_normalDiffuseRHIShader(
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate *self,
    Qt3DRender::QShaderProgram *value) {
  self->m_normalDiffuseRHIShader = value;
}

//  reads the data member Qt3DRender::QShaderProgramBuilder * Qt3DExtras::QNo
//      rmalDiffuseMapMaterialPrivate::m_normalDiffuseRHIShaderBuilder
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderProgramBuilder *ritual_get_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate31m_normalDiffuseRHIShaderBuilder(
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate *self) {
  return self->m_normalDiffuseRHIShaderBuilder;
}

//  writes the data member Qt3DRender::QShaderProgramBuilder * Qt3DExtras::QN
//      ormalDiffuseMapMaterialPrivate::m_normalDiffuseRHIShaderBuilder
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate31m_normalDiffuseRHIShaderBuilder(
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate *self,
    Qt3DRender::QShaderProgramBuilder *value) {
  self->m_normalDiffuseRHIShaderBuilder = value;
}

//  reads the data member Qt3DRender::QFilterKey *
//      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_filterKey
extern "C" Q_DECL_EXPORT
Qt3DRender::QFilterKey *ritual_get_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate11m_filterKey(
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate *self) {
  return self->m_filterKey;
}

//  writes the data member Qt3DRender::QFilterKey *
//      Qt3DExtras::QNormalDiffuseMapMaterialPrivate::m_filterKey
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras32QNormalDiffuseMapMaterialPrivate11m_filterKey(
    Qt3DExtras::QNormalDiffuseMapMaterialPrivate *self,
    Qt3DRender::QFilterKey *value) {
  self->m_filterKey = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DExtras::QNormalDiffuseMapMaterialPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DExtras_QNormalDiffuseMapMaterialPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DExtras::QNormalDiffuseMapMaterialPrivate>());
}
