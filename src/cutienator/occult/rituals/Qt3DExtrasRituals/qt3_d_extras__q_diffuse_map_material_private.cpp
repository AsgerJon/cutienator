//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DExtras/6.12.0/Qt3DExtras/private/qdiffusemapmaterial_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <Qt3DExtras/Qt3DExtras>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DExtras/private/qdiffusemapmaterial_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qvariant.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DExtras/qdiffusemapmaterial.h>
#include <Qt3DExtras/private/qdiffusemapmaterial_p.h>
#include <Qt3DRender/qfilterkey.h>
#include <Qt3DRender/qmaterial.h>
#include <Qt3DRender/qeffect.h>
#include <Qt3DRender/qtexture.h>
#include <Qt3DRender/qtechnique.h>
#include <Qt3DRender/qshaderprogram.h>
#include <Qt3DRender/qshaderprogrambuilder.h>
#include <Qt3DRender/qparameter.h>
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

//  from ../qt3d/src/extras/defaults/qdiffusemapmaterial.cpp, line 27, as _ZN10Qt3DExtras26QDiffuseMapMaterialPrivateC1Ev
namespace Qt3DExtras {
using namespace Qt3DRender;
inline QDiffuseMapMaterialPrivate::QDiffuseMapMaterialPrivate()
    : QMaterialPrivate()
    , m_diffuseMapEffect(new QEffect())
    , m_diffuseTexture(new QTexture2D())
    , m_ambientParameter(new QParameter(QStringLiteral("ka"), QColor::fromRgbF(0.05f, 0.05f, 0.05f, 1.0f)))
    , m_diffuseParameter(new QParameter(QStringLiteral("diffuseTexture"), m_diffuseTexture))
    , m_specularParameter(new QParameter(QStringLiteral("ks"), QColor::fromRgbF(0.01f, 0.01f, 0.01f, 1.0f)))
    , m_shininessParameter(new QParameter(QStringLiteral("shininess"), 150.0f))
    , m_textureScaleParameter(new QParameter(QStringLiteral("texCoordScale"), 1.0f))
    , m_diffuseMapGL3Technique(new QTechnique())
    , m_diffuseMapGL2Technique(new QTechnique())
    , m_diffuseMapES2Technique(new QTechnique())
    , m_diffuseMapRHITechnique(new QTechnique())
    , m_diffuseMapGL3RenderPass(new QRenderPass())
    , m_diffuseMapGL2RenderPass(new QRenderPass())
    , m_diffuseMapES2RenderPass(new QRenderPass())
    , m_diffuseMapRHIRenderPass(new QRenderPass())
    , m_diffuseMapGL3Shader(new QShaderProgram())
    , m_diffuseMapGL3ShaderBuilder(new QShaderProgramBuilder())
    , m_diffuseMapGL2ES2Shader(new QShaderProgram())
    , m_diffuseMapGL2ES2ShaderBuilder(new QShaderProgramBuilder())
    , m_diffuseMapRHIShader(new QShaderProgram())
    , m_diffuseMapRHIShaderBuilder(new QShaderProgramBuilder())
    , m_filterKey(new QFilterKey)
{
    m_diffuseTexture->setMagnificationFilter(QAbstractTexture::Linear);
    m_diffuseTexture->setMinificationFilter(QAbstractTexture::LinearMipMapLinear);
    m_diffuseTexture->setWrapMode(QTextureWrapMode(QTextureWrapMode::Repeat));
    m_diffuseTexture->setGenerateMipMaps(true);
    m_diffuseTexture->setMaximumAnisotropy(16.0f);
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/defaults/qdiffusemapmaterial.cpp, line 59, as _ZN10Qt3DExtras26QDiffuseMapMaterialPrivate4initEv
namespace Qt3DExtras {
using namespace Qt3DRender;
inline void QDiffuseMapMaterialPrivate::init()
{
    Q_Q(QDiffuseMapMaterial);

    connect(m_ambientParameter, &Qt3DRender::QParameter::valueChanged,
            this, &QDiffuseMapMaterialPrivate::handleAmbientChanged);
    connect(m_diffuseParameter, &Qt3DRender::QParameter::valueChanged,
            this, &QDiffuseMapMaterialPrivate::handleDiffuseChanged);
    connect(m_specularParameter, &Qt3DRender::QParameter::valueChanged,
            this, &QDiffuseMapMaterialPrivate::handleSpecularChanged);
    connect(m_shininessParameter, &Qt3DRender::QParameter::valueChanged,
            this, &QDiffuseMapMaterialPrivate::handleShininessChanged);
    connect(m_textureScaleParameter, &Qt3DRender::QParameter::valueChanged,
            this, &QDiffuseMapMaterialPrivate::handleTextureScaleChanged);

    m_diffuseMapGL3Shader->setVertexShaderCode(QShaderProgram::loadSource(QUrl(QStringLiteral("qrc:/shaders/gl3/default.vert"))));
    m_diffuseMapGL3ShaderBuilder->setParent(q);
    m_diffuseMapGL3ShaderBuilder->setShaderProgram(m_diffuseMapGL3Shader);
    m_diffuseMapGL3ShaderBuilder->setFragmentShaderGraph(QUrl(QStringLiteral("qrc:/shaders/graphs/phong.frag.json")));
    m_diffuseMapGL3ShaderBuilder->setEnabledLayers({QStringLiteral("diffuseTexture"),
                                                    QStringLiteral("specular"),
                                                    QStringLiteral("normal")});

    m_diffuseMapGL2ES2Shader->setVertexShaderCode(QShaderProgram::loadSource(QUrl(QStringLiteral("qrc:/shaders/es2/default.vert"))));
    m_diffuseMapGL2ES2ShaderBuilder->setParent(q);
    m_diffuseMapGL2ES2ShaderBuilder->setShaderProgram(m_diffuseMapGL2ES2Shader);
    m_diffuseMapGL2ES2ShaderBuilder->setFragmentShaderGraph(QUrl(QStringLiteral("qrc:/shaders/graphs/phong.frag.json")));
    m_diffuseMapGL2ES2ShaderBuilder->setEnabledLayers({QStringLiteral("diffuseTexture"),
                                                       QStringLiteral("specular"),
                                                       QStringLiteral("normal")});

    m_diffuseMapRHIShader->setVertexShaderCode(QShaderProgram::loadSource(QUrl(QStringLiteral("qrc:/shaders/rhi/default_pos_norm_tex.vert"))));
    m_diffuseMapRHIShaderBuilder->setParent(q);
    m_diffuseMapRHIShaderBuilder->setShaderProgram(m_diffuseMapRHIShader);
    m_diffuseMapRHIShaderBuilder->setFragmentShaderGraph(QUrl(QStringLiteral("qrc:/shaders/graphs/phong.frag.json")));
    m_diffuseMapRHIShaderBuilder->setEnabledLayers({QStringLiteral("diffuseTexture"),
                                                    QStringLiteral("specular"),
                                                    QStringLiteral("normal")});

    m_diffuseMapGL3Technique->graphicsApiFilter()->setApi(QGraphicsApiFilter::OpenGL);
    m_diffuseMapGL3Technique->graphicsApiFilter()->setMajorVersion(3);
    m_diffuseMapGL3Technique->graphicsApiFilter()->setMinorVersion(1);
    m_diffuseMapGL3Technique->graphicsApiFilter()->setProfile(QGraphicsApiFilter::CoreProfile);

    m_diffuseMapGL2Technique->graphicsApiFilter()->setApi(QGraphicsApiFilter::OpenGL);
    m_diffuseMapGL2Technique->graphicsApiFilter()->setMajorVersion(2);
    m_diffuseMapGL2Technique->graphicsApiFilter()->setMinorVersion(0);
    m_diffuseMapGL2Technique->graphicsApiFilter()->setProfile(QGraphicsApiFilter::NoProfile);

    m_diffuseMapES2Technique->graphicsApiFilter()->setApi(QGraphicsApiFilter::OpenGLES);
    m_diffuseMapES2Technique->graphicsApiFilter()->setMajorVersion(2);
    m_diffuseMapES2Technique->graphicsApiFilter()->setMinorVersion(0);
    m_diffuseMapES2Technique->graphicsApiFilter()->setProfile(QGraphicsApiFilter::NoProfile);

    m_diffuseMapRHITechnique->graphicsApiFilter()->setApi(QGraphicsApiFilter::RHI);
    m_diffuseMapRHITechnique->graphicsApiFilter()->setMajorVersion(1);
    m_diffuseMapRHITechnique->graphicsApiFilter()->setMinorVersion(0);

    m_filterKey->setParent(q);
    m_filterKey->setName(QStringLiteral("renderingStyle"));
    m_filterKey->setValue(QStringLiteral("forward"));

    m_diffuseMapGL3Technique->addFilterKey(m_filterKey);
    m_diffuseMapGL2Technique->addFilterKey(m_filterKey);
    m_diffuseMapES2Technique->addFilterKey(m_filterKey);
    m_diffuseMapRHITechnique->addFilterKey(m_filterKey);

    m_diffuseMapGL3RenderPass->setShaderProgram(m_diffuseMapGL3Shader);
    m_diffuseMapGL2RenderPass->setShaderProgram(m_diffuseMapGL2ES2Shader);
    m_diffuseMapES2RenderPass->setShaderProgram(m_diffuseMapGL2ES2Shader);
    m_diffuseMapRHIRenderPass->setShaderProgram(m_diffuseMapRHIShader);

    m_diffuseMapGL3Technique->addRenderPass(m_diffuseMapGL3RenderPass);
    m_diffuseMapGL2Technique->addRenderPass(m_diffuseMapGL2RenderPass);
    m_diffuseMapES2Technique->addRenderPass(m_diffuseMapES2RenderPass);
    m_diffuseMapRHITechnique->addRenderPass(m_diffuseMapRHIRenderPass);

    m_diffuseMapEffect->addTechnique(m_diffuseMapGL3Technique);
    m_diffuseMapEffect->addTechnique(m_diffuseMapGL2Technique);
    m_diffuseMapEffect->addTechnique(m_diffuseMapES2Technique);
    m_diffuseMapEffect->addTechnique(m_diffuseMapRHITechnique);

    m_diffuseMapEffect->addParameter(m_ambientParameter);
    m_diffuseMapEffect->addParameter(m_diffuseParameter);
    m_diffuseMapEffect->addParameter(m_specularParameter);
    m_diffuseMapEffect->addParameter(m_shininessParameter);
    m_diffuseMapEffect->addParameter(m_textureScaleParameter);

    q->setEffect(m_diffuseMapEffect);
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/defaults/qdiffusemapmaterial.cpp, line 150, as _ZN10Qt3DExtras26QDiffuseMapMaterialPrivate20handleAmbientChangedERK8QVariant
namespace Qt3DExtras {
using namespace Qt3DRender;
inline void QDiffuseMapMaterialPrivate::handleAmbientChanged(const QVariant &var)
{
    Q_Q(QDiffuseMapMaterial);
    emit q->ambientChanged(var.value<QColor>());
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/defaults/qdiffusemapmaterial.cpp, line 156, as _ZN10Qt3DExtras26QDiffuseMapMaterialPrivate20handleDiffuseChangedERK8QVariant
namespace Qt3DExtras {
using namespace Qt3DRender;
inline void QDiffuseMapMaterialPrivate::handleDiffuseChanged(const QVariant &var)
{
    Q_Q(QDiffuseMapMaterial);
    emit q->diffuseChanged(var.value<QAbstractTexture *>());
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/defaults/qdiffusemapmaterial.cpp, line 162, as _ZN10Qt3DExtras26QDiffuseMapMaterialPrivate21handleSpecularChangedERK8QVariant
namespace Qt3DExtras {
using namespace Qt3DRender;
inline void QDiffuseMapMaterialPrivate::handleSpecularChanged(const QVariant &var)
{
    Q_Q(QDiffuseMapMaterial);
    emit q->specularChanged(var.value<QColor>());
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/defaults/qdiffusemapmaterial.cpp, line 168, as _ZN10Qt3DExtras26QDiffuseMapMaterialPrivate22handleShininessChangedERK8QVariant
namespace Qt3DExtras {
using namespace Qt3DRender;
inline void QDiffuseMapMaterialPrivate::handleShininessChanged(const QVariant &var)
{
    Q_Q(QDiffuseMapMaterial);
    emit q->shininessChanged(var.toFloat());
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/defaults/qdiffusemapmaterial.cpp, line 174, as _ZN10Qt3DExtras26QDiffuseMapMaterialPrivate25handleTextureScaleChangedERK8QVariant
namespace Qt3DExtras {
using namespace Qt3DRender;
inline void QDiffuseMapMaterialPrivate::handleTextureScaleChanged(const QVariant &var)
{
    Q_Q(QDiffuseMapMaterial);
    emit q->textureScaleChanged(var.toFloat());
}
}  // namespace Qt3DExtras
//  -----------------------------------------------------------------------

//  A Qt3DExtras::QDiffuseMapMaterialPrivate that Python can take functions over in. Every Qt3DExtras::QDiffuseMapMaterialPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DExtras_QDiffuseMapMaterialPrivateCall0)(const void *, Qt3DCore::QScene *, int *);
typedef void (*CuteQt3DExtras_QDiffuseMapMaterialPrivateCall1)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DExtras_QDiffuseMapMaterialPrivateCall2)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DExtras_QDiffuseMapMaterialPrivate : public Qt3DExtras::QDiffuseMapMaterialPrivate {
public:
  using Qt3DExtras::QDiffuseMapMaterialPrivate::QDiffuseMapMaterialPrivate;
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
      CuteQt3DExtras_QDiffuseMapMaterialPrivateCall0 call = reinterpret_cast<CuteQt3DExtras_QDiffuseMapMaterialPrivateCall0>(taken[0]);
      call(this, scene, &handled);
      if (handled) return;
    }
    Qt3DCore::QNodePrivate::setScene(scene);
  }

  //  void Qt3DCore::QNodePrivate::update()
  void update() override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DExtras_QDiffuseMapMaterialPrivateCall1 call = reinterpret_cast<CuteQt3DExtras_QDiffuseMapMaterialPrivateCall1>(taken[1]);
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
      CuteQt3DExtras_QDiffuseMapMaterialPrivateCall2 call = reinterpret_cast<CuteQt3DExtras_QDiffuseMapMaterialPrivateCall2>(taken[2]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DExtras::QDiffuseMapMaterialPrivate::QDiffuseMapMaterialPrivate()
extern "C" Q_DECL_EXPORT
Qt3DExtras::QDiffuseMapMaterialPrivate *ritual_ZN10Qt3DExtras26QDiffuseMapMaterialPrivateC1Ev() {
  return new CuteQt3DExtras_QDiffuseMapMaterialPrivate();
}

//  void Qt3DExtras::QDiffuseMapMaterialPrivate::init()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras26QDiffuseMapMaterialPrivate4initEv(
    Qt3DExtras::QDiffuseMapMaterialPrivate *self) {
  self->init();
}

//  void Qt3DExtras::QDiffuseMapMaterialPrivate::handleAmbientChanged(const
//      QVariant &var)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras26QDiffuseMapMaterialPrivate20handleAmbientChangedERK8QVariant(
    Qt3DExtras::QDiffuseMapMaterialPrivate *self,
    const QVariant *var) {
  self->handleAmbientChanged(*var);
}

//  void Qt3DExtras::QDiffuseMapMaterialPrivate::handleDiffuseChanged(const
//      QVariant &var)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras26QDiffuseMapMaterialPrivate20handleDiffuseChangedERK8QVariant(
    Qt3DExtras::QDiffuseMapMaterialPrivate *self,
    const QVariant *var) {
  self->handleDiffuseChanged(*var);
}

//  void Qt3DExtras::QDiffuseMapMaterialPrivate::handleSpecularChanged(const
//      QVariant &var)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras26QDiffuseMapMaterialPrivate21handleSpecularChangedERK8QVariant(
    Qt3DExtras::QDiffuseMapMaterialPrivate *self,
    const QVariant *var) {
  self->handleSpecularChanged(*var);
}

//  void Qt3DExtras::QDiffuseMapMaterialPrivate::handleShininessChanged(const
//      QVariant &var)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras26QDiffuseMapMaterialPrivate22handleShininessChangedERK8QVariant(
    Qt3DExtras::QDiffuseMapMaterialPrivate *self,
    const QVariant *var) {
  self->handleShininessChanged(*var);
}

//  void
//      Qt3DExtras::QDiffuseMapMaterialPrivate::handleTextureScaleChanged(con
//      st QVariant &var)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras26QDiffuseMapMaterialPrivate25handleTextureScaleChangedERK8QVariant(
    Qt3DExtras::QDiffuseMapMaterialPrivate *self,
    const QVariant *var) {
  self->handleTextureScaleChanged(*var);
}

//  QDiffuseMapMaterial *Qt3DExtras::QDiffuseMapMaterialPrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DExtras::QDiffuseMapMaterial *ritual_ZN10Qt3DExtras26QDiffuseMapMaterialPrivate6q_funcEv(
    Qt3DExtras::QDiffuseMapMaterialPrivate *self) {
  return self->q_func();
}

//  const QDiffuseMapMaterial
//      *Qt3DExtras::QDiffuseMapMaterialPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Qt3DExtras::QDiffuseMapMaterial *ritual_ZNK10Qt3DExtras26QDiffuseMapMaterialPrivate6q_funcEv(
    const Qt3DExtras::QDiffuseMapMaterialPrivate *self) {
  return self->q_func();
}

//  a Python function taken by a CuteQt3DExtras_QDiffuseMapMaterialPrivate,
//      for the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DExtras_QDiffuseMapMaterialPrivate(
    Qt3DExtras::QDiffuseMapMaterialPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DExtras_QDiffuseMapMaterialPrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member Qt3DRender::QEffect *
//      Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapEffect
extern "C" Q_DECL_EXPORT
Qt3DRender::QEffect *ritual_get_10Qt3DExtras26QDiffuseMapMaterialPrivate18m_diffuseMapEffect(
    Qt3DExtras::QDiffuseMapMaterialPrivate *self) {
  return self->m_diffuseMapEffect;
}

//  writes the data member Qt3DRender::QEffect *
//      Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapEffect
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras26QDiffuseMapMaterialPrivate18m_diffuseMapEffect(
    Qt3DExtras::QDiffuseMapMaterialPrivate *self,
    Qt3DRender::QEffect *value) {
  self->m_diffuseMapEffect = value;
}

//  reads the data member Qt3DRender::QAbstractTexture *
//      Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseTexture
extern "C" Q_DECL_EXPORT
Qt3DRender::QAbstractTexture *ritual_get_10Qt3DExtras26QDiffuseMapMaterialPrivate16m_diffuseTexture(
    Qt3DExtras::QDiffuseMapMaterialPrivate *self) {
  return self->m_diffuseTexture;
}

//  writes the data member Qt3DRender::QAbstractTexture *
//      Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseTexture
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras26QDiffuseMapMaterialPrivate16m_diffuseTexture(
    Qt3DExtras::QDiffuseMapMaterialPrivate *self,
    Qt3DRender::QAbstractTexture *value) {
  self->m_diffuseTexture = value;
}

//  reads the data member Qt3DRender::QParameter *
//      Qt3DExtras::QDiffuseMapMaterialPrivate::m_ambientParameter
extern "C" Q_DECL_EXPORT
Qt3DRender::QParameter *ritual_get_10Qt3DExtras26QDiffuseMapMaterialPrivate18m_ambientParameter(
    Qt3DExtras::QDiffuseMapMaterialPrivate *self) {
  return self->m_ambientParameter;
}

//  writes the data member Qt3DRender::QParameter *
//      Qt3DExtras::QDiffuseMapMaterialPrivate::m_ambientParameter
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras26QDiffuseMapMaterialPrivate18m_ambientParameter(
    Qt3DExtras::QDiffuseMapMaterialPrivate *self,
    Qt3DRender::QParameter *value) {
  self->m_ambientParameter = value;
}

//  reads the data member Qt3DRender::QParameter *
//      Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseParameter
extern "C" Q_DECL_EXPORT
Qt3DRender::QParameter *ritual_get_10Qt3DExtras26QDiffuseMapMaterialPrivate18m_diffuseParameter(
    Qt3DExtras::QDiffuseMapMaterialPrivate *self) {
  return self->m_diffuseParameter;
}

//  writes the data member Qt3DRender::QParameter *
//      Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseParameter
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras26QDiffuseMapMaterialPrivate18m_diffuseParameter(
    Qt3DExtras::QDiffuseMapMaterialPrivate *self,
    Qt3DRender::QParameter *value) {
  self->m_diffuseParameter = value;
}

//  reads the data member Qt3DRender::QParameter *
//      Qt3DExtras::QDiffuseMapMaterialPrivate::m_specularParameter
extern "C" Q_DECL_EXPORT
Qt3DRender::QParameter *ritual_get_10Qt3DExtras26QDiffuseMapMaterialPrivate19m_specularParameter(
    Qt3DExtras::QDiffuseMapMaterialPrivate *self) {
  return self->m_specularParameter;
}

//  writes the data member Qt3DRender::QParameter *
//      Qt3DExtras::QDiffuseMapMaterialPrivate::m_specularParameter
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras26QDiffuseMapMaterialPrivate19m_specularParameter(
    Qt3DExtras::QDiffuseMapMaterialPrivate *self,
    Qt3DRender::QParameter *value) {
  self->m_specularParameter = value;
}

//  reads the data member Qt3DRender::QParameter *
//      Qt3DExtras::QDiffuseMapMaterialPrivate::m_shininessParameter
extern "C" Q_DECL_EXPORT
Qt3DRender::QParameter *ritual_get_10Qt3DExtras26QDiffuseMapMaterialPrivate20m_shininessParameter(
    Qt3DExtras::QDiffuseMapMaterialPrivate *self) {
  return self->m_shininessParameter;
}

//  writes the data member Qt3DRender::QParameter *
//      Qt3DExtras::QDiffuseMapMaterialPrivate::m_shininessParameter
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras26QDiffuseMapMaterialPrivate20m_shininessParameter(
    Qt3DExtras::QDiffuseMapMaterialPrivate *self,
    Qt3DRender::QParameter *value) {
  self->m_shininessParameter = value;
}

//  reads the data member Qt3DRender::QParameter *
//      Qt3DExtras::QDiffuseMapMaterialPrivate::m_textureScaleParameter
extern "C" Q_DECL_EXPORT
Qt3DRender::QParameter *ritual_get_10Qt3DExtras26QDiffuseMapMaterialPrivate23m_textureScaleParameter(
    Qt3DExtras::QDiffuseMapMaterialPrivate *self) {
  return self->m_textureScaleParameter;
}

//  writes the data member Qt3DRender::QParameter *
//      Qt3DExtras::QDiffuseMapMaterialPrivate::m_textureScaleParameter
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras26QDiffuseMapMaterialPrivate23m_textureScaleParameter(
    Qt3DExtras::QDiffuseMapMaterialPrivate *self,
    Qt3DRender::QParameter *value) {
  self->m_textureScaleParameter = value;
}

//  reads the data member Qt3DRender::QTechnique *
//      Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapGL3Technique
extern "C" Q_DECL_EXPORT
Qt3DRender::QTechnique *ritual_get_10Qt3DExtras26QDiffuseMapMaterialPrivate24m_diffuseMapGL3Technique(
    Qt3DExtras::QDiffuseMapMaterialPrivate *self) {
  return self->m_diffuseMapGL3Technique;
}

//  writes the data member Qt3DRender::QTechnique *
//      Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapGL3Technique
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras26QDiffuseMapMaterialPrivate24m_diffuseMapGL3Technique(
    Qt3DExtras::QDiffuseMapMaterialPrivate *self,
    Qt3DRender::QTechnique *value) {
  self->m_diffuseMapGL3Technique = value;
}

//  reads the data member Qt3DRender::QTechnique *
//      Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapGL2Technique
extern "C" Q_DECL_EXPORT
Qt3DRender::QTechnique *ritual_get_10Qt3DExtras26QDiffuseMapMaterialPrivate24m_diffuseMapGL2Technique(
    Qt3DExtras::QDiffuseMapMaterialPrivate *self) {
  return self->m_diffuseMapGL2Technique;
}

//  writes the data member Qt3DRender::QTechnique *
//      Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapGL2Technique
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras26QDiffuseMapMaterialPrivate24m_diffuseMapGL2Technique(
    Qt3DExtras::QDiffuseMapMaterialPrivate *self,
    Qt3DRender::QTechnique *value) {
  self->m_diffuseMapGL2Technique = value;
}

//  reads the data member Qt3DRender::QTechnique *
//      Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapES2Technique
extern "C" Q_DECL_EXPORT
Qt3DRender::QTechnique *ritual_get_10Qt3DExtras26QDiffuseMapMaterialPrivate24m_diffuseMapES2Technique(
    Qt3DExtras::QDiffuseMapMaterialPrivate *self) {
  return self->m_diffuseMapES2Technique;
}

//  writes the data member Qt3DRender::QTechnique *
//      Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapES2Technique
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras26QDiffuseMapMaterialPrivate24m_diffuseMapES2Technique(
    Qt3DExtras::QDiffuseMapMaterialPrivate *self,
    Qt3DRender::QTechnique *value) {
  self->m_diffuseMapES2Technique = value;
}

//  reads the data member Qt3DRender::QTechnique *
//      Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapRHITechnique
extern "C" Q_DECL_EXPORT
Qt3DRender::QTechnique *ritual_get_10Qt3DExtras26QDiffuseMapMaterialPrivate24m_diffuseMapRHITechnique(
    Qt3DExtras::QDiffuseMapMaterialPrivate *self) {
  return self->m_diffuseMapRHITechnique;
}

//  writes the data member Qt3DRender::QTechnique *
//      Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapRHITechnique
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras26QDiffuseMapMaterialPrivate24m_diffuseMapRHITechnique(
    Qt3DExtras::QDiffuseMapMaterialPrivate *self,
    Qt3DRender::QTechnique *value) {
  self->m_diffuseMapRHITechnique = value;
}

//  reads the data member Qt3DRender::QRenderPass *
//      Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapGL3RenderPass
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderPass *ritual_get_10Qt3DExtras26QDiffuseMapMaterialPrivate25m_diffuseMapGL3RenderPass(
    Qt3DExtras::QDiffuseMapMaterialPrivate *self) {
  return self->m_diffuseMapGL3RenderPass;
}

//  writes the data member Qt3DRender::QRenderPass *
//      Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapGL3RenderPass
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras26QDiffuseMapMaterialPrivate25m_diffuseMapGL3RenderPass(
    Qt3DExtras::QDiffuseMapMaterialPrivate *self,
    Qt3DRender::QRenderPass *value) {
  self->m_diffuseMapGL3RenderPass = value;
}

//  reads the data member Qt3DRender::QRenderPass *
//      Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapGL2RenderPass
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderPass *ritual_get_10Qt3DExtras26QDiffuseMapMaterialPrivate25m_diffuseMapGL2RenderPass(
    Qt3DExtras::QDiffuseMapMaterialPrivate *self) {
  return self->m_diffuseMapGL2RenderPass;
}

//  writes the data member Qt3DRender::QRenderPass *
//      Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapGL2RenderPass
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras26QDiffuseMapMaterialPrivate25m_diffuseMapGL2RenderPass(
    Qt3DExtras::QDiffuseMapMaterialPrivate *self,
    Qt3DRender::QRenderPass *value) {
  self->m_diffuseMapGL2RenderPass = value;
}

//  reads the data member Qt3DRender::QRenderPass *
//      Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapES2RenderPass
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderPass *ritual_get_10Qt3DExtras26QDiffuseMapMaterialPrivate25m_diffuseMapES2RenderPass(
    Qt3DExtras::QDiffuseMapMaterialPrivate *self) {
  return self->m_diffuseMapES2RenderPass;
}

//  writes the data member Qt3DRender::QRenderPass *
//      Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapES2RenderPass
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras26QDiffuseMapMaterialPrivate25m_diffuseMapES2RenderPass(
    Qt3DExtras::QDiffuseMapMaterialPrivate *self,
    Qt3DRender::QRenderPass *value) {
  self->m_diffuseMapES2RenderPass = value;
}

//  reads the data member Qt3DRender::QRenderPass *
//      Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapRHIRenderPass
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderPass *ritual_get_10Qt3DExtras26QDiffuseMapMaterialPrivate25m_diffuseMapRHIRenderPass(
    Qt3DExtras::QDiffuseMapMaterialPrivate *self) {
  return self->m_diffuseMapRHIRenderPass;
}

//  writes the data member Qt3DRender::QRenderPass *
//      Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapRHIRenderPass
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras26QDiffuseMapMaterialPrivate25m_diffuseMapRHIRenderPass(
    Qt3DExtras::QDiffuseMapMaterialPrivate *self,
    Qt3DRender::QRenderPass *value) {
  self->m_diffuseMapRHIRenderPass = value;
}

//  reads the data member Qt3DRender::QShaderProgram *
//      Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapGL3Shader
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderProgram *ritual_get_10Qt3DExtras26QDiffuseMapMaterialPrivate21m_diffuseMapGL3Shader(
    Qt3DExtras::QDiffuseMapMaterialPrivate *self) {
  return self->m_diffuseMapGL3Shader;
}

//  writes the data member Qt3DRender::QShaderProgram *
//      Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapGL3Shader
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras26QDiffuseMapMaterialPrivate21m_diffuseMapGL3Shader(
    Qt3DExtras::QDiffuseMapMaterialPrivate *self,
    Qt3DRender::QShaderProgram *value) {
  self->m_diffuseMapGL3Shader = value;
}

//  reads the data member Qt3DRender::QShaderProgramBuilder *
//      Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapGL3ShaderBuilder
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderProgramBuilder *ritual_get_10Qt3DExtras26QDiffuseMapMaterialPrivate28m_diffuseMapGL3ShaderBuilder(
    Qt3DExtras::QDiffuseMapMaterialPrivate *self) {
  return self->m_diffuseMapGL3ShaderBuilder;
}

//  writes the data member Qt3DRender::QShaderProgramBuilder *
//      Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapGL3ShaderBuilder
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras26QDiffuseMapMaterialPrivate28m_diffuseMapGL3ShaderBuilder(
    Qt3DExtras::QDiffuseMapMaterialPrivate *self,
    Qt3DRender::QShaderProgramBuilder *value) {
  self->m_diffuseMapGL3ShaderBuilder = value;
}

//  reads the data member Qt3DRender::QShaderProgram *
//      Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapGL2ES2Shader
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderProgram *ritual_get_10Qt3DExtras26QDiffuseMapMaterialPrivate24m_diffuseMapGL2ES2Shader(
    Qt3DExtras::QDiffuseMapMaterialPrivate *self) {
  return self->m_diffuseMapGL2ES2Shader;
}

//  writes the data member Qt3DRender::QShaderProgram *
//      Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapGL2ES2Shader
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras26QDiffuseMapMaterialPrivate24m_diffuseMapGL2ES2Shader(
    Qt3DExtras::QDiffuseMapMaterialPrivate *self,
    Qt3DRender::QShaderProgram *value) {
  self->m_diffuseMapGL2ES2Shader = value;
}

//  reads the data member Qt3DRender::QShaderProgramBuilder *
//      Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapGL2ES2ShaderBuild
//      er
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderProgramBuilder *ritual_get_10Qt3DExtras26QDiffuseMapMaterialPrivate31m_diffuseMapGL2ES2ShaderBuilder(
    Qt3DExtras::QDiffuseMapMaterialPrivate *self) {
  return self->m_diffuseMapGL2ES2ShaderBuilder;
}

//  writes the data member Qt3DRender::QShaderProgramBuilder *
//      Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapGL2ES2ShaderBuild
//      er
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras26QDiffuseMapMaterialPrivate31m_diffuseMapGL2ES2ShaderBuilder(
    Qt3DExtras::QDiffuseMapMaterialPrivate *self,
    Qt3DRender::QShaderProgramBuilder *value) {
  self->m_diffuseMapGL2ES2ShaderBuilder = value;
}

//  reads the data member Qt3DRender::QShaderProgram *
//      Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapRHIShader
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderProgram *ritual_get_10Qt3DExtras26QDiffuseMapMaterialPrivate21m_diffuseMapRHIShader(
    Qt3DExtras::QDiffuseMapMaterialPrivate *self) {
  return self->m_diffuseMapRHIShader;
}

//  writes the data member Qt3DRender::QShaderProgram *
//      Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapRHIShader
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras26QDiffuseMapMaterialPrivate21m_diffuseMapRHIShader(
    Qt3DExtras::QDiffuseMapMaterialPrivate *self,
    Qt3DRender::QShaderProgram *value) {
  self->m_diffuseMapRHIShader = value;
}

//  reads the data member Qt3DRender::QShaderProgramBuilder *
//      Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapRHIShaderBuilder
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderProgramBuilder *ritual_get_10Qt3DExtras26QDiffuseMapMaterialPrivate28m_diffuseMapRHIShaderBuilder(
    Qt3DExtras::QDiffuseMapMaterialPrivate *self) {
  return self->m_diffuseMapRHIShaderBuilder;
}

//  writes the data member Qt3DRender::QShaderProgramBuilder *
//      Qt3DExtras::QDiffuseMapMaterialPrivate::m_diffuseMapRHIShaderBuilder
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras26QDiffuseMapMaterialPrivate28m_diffuseMapRHIShaderBuilder(
    Qt3DExtras::QDiffuseMapMaterialPrivate *self,
    Qt3DRender::QShaderProgramBuilder *value) {
  self->m_diffuseMapRHIShaderBuilder = value;
}

//  reads the data member Qt3DRender::QFilterKey *
//      Qt3DExtras::QDiffuseMapMaterialPrivate::m_filterKey
extern "C" Q_DECL_EXPORT
Qt3DRender::QFilterKey *ritual_get_10Qt3DExtras26QDiffuseMapMaterialPrivate11m_filterKey(
    Qt3DExtras::QDiffuseMapMaterialPrivate *self) {
  return self->m_filterKey;
}

//  writes the data member Qt3DRender::QFilterKey *
//      Qt3DExtras::QDiffuseMapMaterialPrivate::m_filterKey
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras26QDiffuseMapMaterialPrivate11m_filterKey(
    Qt3DExtras::QDiffuseMapMaterialPrivate *self,
    Qt3DRender::QFilterKey *value) {
  self->m_filterKey = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DExtras::QDiffuseMapMaterialPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DExtras_QDiffuseMapMaterialPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DExtras::QDiffuseMapMaterialPrivate>());
}
