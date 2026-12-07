//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DExtras/6.12.0/Qt3DExtras/private/qgoochmaterial_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <Qt3DExtras/Qt3DExtras>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DExtras/private/qgoochmaterial_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qvariant.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DExtras/qgoochmaterial.h>
#include <Qt3DExtras/private/qgoochmaterial_p.h>
#include <Qt3DRender/qfilterkey.h>
#include <Qt3DRender/qeffect.h>
#include <Qt3DRender/qgraphicsapifilter.h>
#include <Qt3DRender/qparameter.h>
#include <Qt3DRender/qrenderpass.h>
#include <Qt3DRender/qtechnique.h>
#include <QtCore/qurl.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/extras/defaults/qgoochmaterial.cpp, line 19, as _ZN10Qt3DExtras21QGoochMaterialPrivateC1Ev
namespace Qt3DExtras {
inline QGoochMaterialPrivate::QGoochMaterialPrivate()
    : QMaterialPrivate()
    , m_effect(new Qt3DRender::QEffect)
    , m_diffuseParameter(new Qt3DRender::QParameter(QStringLiteral("kd"), QColor::fromRgbF(0.0f, 0.0f, 0.0f)))
    , m_specularParameter(new Qt3DRender::QParameter(QStringLiteral("ks"), QColor::fromRgbF(0.0f, 0.0f, 0.0f)))
    , m_coolParameter(new Qt3DRender::QParameter(QStringLiteral("kblue"), QColor::fromRgbF(0.0f, 0.0f, 0.4f)))
    , m_warmParameter(new Qt3DRender::QParameter(QStringLiteral("kyellow"), QColor::fromRgbF(0.4f, 0.4f, 0.0f)))
    , m_alphaParameter(new Qt3DRender::QParameter(QStringLiteral("alpha"), 0.25f))
    , m_betaParameter(new Qt3DRender::QParameter(QStringLiteral("beta"), 0.5f))
    , m_shininessParameter(new Qt3DRender::QParameter(QStringLiteral("shininess"), 100.0f))
    , m_gl3Technique(new Qt3DRender::QTechnique)
    , m_gl2Technique(new Qt3DRender::QTechnique)
    , m_es2Technique(new Qt3DRender::QTechnique)
    , m_rhiTechnique(new Qt3DRender::QTechnique)
    , m_gl3RenderPass(new Qt3DRender::QRenderPass)
    , m_gl2RenderPass(new Qt3DRender::QRenderPass)
    , m_es2RenderPass(new Qt3DRender::QRenderPass)
    , m_rhiRenderPass(new Qt3DRender::QRenderPass)
    , m_gl3Shader(new Qt3DRender::QShaderProgram)
    , m_gl2ES2Shader(new Qt3DRender::QShaderProgram)
    , m_rhiShader(new Qt3DRender::QShaderProgram)
    , m_filterKey(new Qt3DRender::QFilterKey)
{
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/defaults/qgoochmaterial.cpp, line 44, as _ZN10Qt3DExtras21QGoochMaterialPrivate4initEv
namespace Qt3DExtras {
inline void QGoochMaterialPrivate::init()
{
    Q_Q(QGoochMaterial);

    connect(m_diffuseParameter, &Qt3DRender::QParameter::valueChanged,
            this, &QGoochMaterialPrivate::handleDiffuseChanged);
    connect(m_specularParameter, &Qt3DRender::QParameter::valueChanged,
            this, &QGoochMaterialPrivate::handleSpecularChanged);
    connect(m_coolParameter, &Qt3DRender::QParameter::valueChanged,
            this, &QGoochMaterialPrivate::handleCoolChanged);
    connect(m_warmParameter, &Qt3DRender::QParameter::valueChanged,
            this, &QGoochMaterialPrivate::handleWarmChanged);
    connect(m_alphaParameter, &Qt3DRender::QParameter::valueChanged,
            this, &QGoochMaterialPrivate::handleAlphaChanged);
    connect(m_betaParameter, &Qt3DRender::QParameter::valueChanged,
            this, &QGoochMaterialPrivate::handleBetaChanged);
    connect(m_shininessParameter, &Qt3DRender::QParameter::valueChanged,
            this, &QGoochMaterialPrivate::handleShininessChanged);

    m_gl3Shader->setVertexShaderCode(Qt3DRender::QShaderProgram::loadSource(QUrl(QStringLiteral("qrc:/shaders/gl3/gooch.vert"))));
    m_gl3Shader->setFragmentShaderCode(Qt3DRender::QShaderProgram::loadSource(QUrl(QStringLiteral("qrc:/shaders/gl3/gooch.frag"))));
    m_gl2ES2Shader->setVertexShaderCode(Qt3DRender::QShaderProgram::loadSource(QUrl(QStringLiteral("qrc:/shaders/es2/gooch.vert"))));
    m_gl2ES2Shader->setFragmentShaderCode(Qt3DRender::QShaderProgram::loadSource(QUrl(QStringLiteral("qrc:/shaders/es2/gooch.frag"))));
    m_rhiShader->setVertexShaderCode(Qt3DRender::QShaderProgram::loadSource(QUrl(QStringLiteral("qrc:/shaders/rhi/gooch.vert"))));
    m_rhiShader->setFragmentShaderCode(Qt3DRender::QShaderProgram::loadSource(QUrl(QStringLiteral("qrc:/shaders/rhi/gooch.frag"))));

    m_gl3Technique->graphicsApiFilter()->setApi(Qt3DRender::QGraphicsApiFilter::OpenGL);
    m_gl3Technique->graphicsApiFilter()->setMajorVersion(3);
    m_gl3Technique->graphicsApiFilter()->setMinorVersion(1);
    m_gl3Technique->graphicsApiFilter()->setProfile(Qt3DRender::QGraphicsApiFilter::CoreProfile);

    m_gl2Technique->graphicsApiFilter()->setApi(Qt3DRender::QGraphicsApiFilter::OpenGL);
    m_gl2Technique->graphicsApiFilter()->setMajorVersion(2);
    m_gl2Technique->graphicsApiFilter()->setMinorVersion(0);
    m_gl2Technique->graphicsApiFilter()->setProfile(Qt3DRender::QGraphicsApiFilter::NoProfile);

    m_es2Technique->graphicsApiFilter()->setApi(Qt3DRender::QGraphicsApiFilter::OpenGLES);
    m_es2Technique->graphicsApiFilter()->setMajorVersion(2);
    m_es2Technique->graphicsApiFilter()->setMinorVersion(0);
    m_es2Technique->graphicsApiFilter()->setProfile(Qt3DRender::QGraphicsApiFilter::NoProfile);

    m_rhiTechnique->graphicsApiFilter()->setApi(Qt3DRender::QGraphicsApiFilter::RHI);
    m_rhiTechnique->graphicsApiFilter()->setMajorVersion(1);
    m_rhiTechnique->graphicsApiFilter()->setMinorVersion(0);
    m_rhiTechnique->graphicsApiFilter()->setProfile(Qt3DRender::QGraphicsApiFilter::CoreProfile);

    m_filterKey->setParent(q);
    m_filterKey->setName(QStringLiteral("renderingStyle"));
    m_filterKey->setValue(QStringLiteral("forward"));

    m_gl3Technique->addFilterKey(m_filterKey);
    m_gl2Technique->addFilterKey(m_filterKey);
    m_es2Technique->addFilterKey(m_filterKey);
    m_rhiTechnique->addFilterKey(m_filterKey);

    m_gl3RenderPass->setShaderProgram(m_gl3Shader);
    m_gl2RenderPass->setShaderProgram(m_gl2ES2Shader);
    m_es2RenderPass->setShaderProgram(m_gl2ES2Shader);
    m_rhiRenderPass->setShaderProgram(m_rhiShader);

    m_gl3Technique->addRenderPass(m_gl3RenderPass);
    m_gl2Technique->addRenderPass(m_gl2RenderPass);
    m_es2Technique->addRenderPass(m_es2RenderPass);
    m_rhiTechnique->addRenderPass(m_rhiRenderPass);

    m_effect->addTechnique(m_gl3Technique);
    m_effect->addTechnique(m_gl2Technique);
    m_effect->addTechnique(m_es2Technique);
    m_effect->addTechnique(m_rhiTechnique);

    m_effect->addParameter(m_diffuseParameter);
    m_effect->addParameter(m_specularParameter);
    m_effect->addParameter(m_coolParameter);
    m_effect->addParameter(m_warmParameter);
    m_effect->addParameter(m_alphaParameter);
    m_effect->addParameter(m_betaParameter);
    m_effect->addParameter(m_shininessParameter);

    q->setEffect(m_effect);
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/defaults/qgoochmaterial.cpp, line 125, as _ZN10Qt3DExtras21QGoochMaterialPrivate20handleDiffuseChangedERK8QVariant
namespace Qt3DExtras {
inline void QGoochMaterialPrivate::handleDiffuseChanged(const QVariant &var)
{
    Q_Q(QGoochMaterial);
    emit q->diffuseChanged(var.value<QColor>());
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/defaults/qgoochmaterial.cpp, line 131, as _ZN10Qt3DExtras21QGoochMaterialPrivate21handleSpecularChangedERK8QVariant
namespace Qt3DExtras {
inline void QGoochMaterialPrivate::handleSpecularChanged(const QVariant &var)
{
    Q_Q(QGoochMaterial);
    emit q->specularChanged(var.value<QColor>());
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/defaults/qgoochmaterial.cpp, line 137, as _ZN10Qt3DExtras21QGoochMaterialPrivate17handleCoolChangedERK8QVariant
namespace Qt3DExtras {
inline void QGoochMaterialPrivate::handleCoolChanged(const QVariant &var)
{
    Q_Q(QGoochMaterial);
    emit q->coolChanged(var.value<QColor>());
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/defaults/qgoochmaterial.cpp, line 143, as _ZN10Qt3DExtras21QGoochMaterialPrivate17handleWarmChangedERK8QVariant
namespace Qt3DExtras {
inline void QGoochMaterialPrivate::handleWarmChanged(const QVariant &var)
{
    Q_Q(QGoochMaterial);
    emit q->warmChanged(var.value<QColor>());
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/defaults/qgoochmaterial.cpp, line 149, as _ZN10Qt3DExtras21QGoochMaterialPrivate18handleAlphaChangedERK8QVariant
namespace Qt3DExtras {
inline void QGoochMaterialPrivate::handleAlphaChanged(const QVariant &var)
{
    Q_Q(QGoochMaterial);
    emit q->alphaChanged(var.toFloat());
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/defaults/qgoochmaterial.cpp, line 155, as _ZN10Qt3DExtras21QGoochMaterialPrivate17handleBetaChangedERK8QVariant
namespace Qt3DExtras {
inline void QGoochMaterialPrivate::handleBetaChanged(const QVariant &var)
{
    Q_Q(QGoochMaterial);
    emit q->betaChanged(var.toFloat());
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/defaults/qgoochmaterial.cpp, line 161, as _ZN10Qt3DExtras21QGoochMaterialPrivate22handleShininessChangedERK8QVariant
namespace Qt3DExtras {
inline void QGoochMaterialPrivate::handleShininessChanged(const QVariant &var)
{
    Q_Q(QGoochMaterial);
    emit q->shininessChanged(var.toFloat());
}
}  // namespace Qt3DExtras
//  -----------------------------------------------------------------------

//  A Qt3DExtras::QGoochMaterialPrivate that Python can take functions over in. Every Qt3DExtras::QGoochMaterialPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DExtras_QGoochMaterialPrivateCall0)(const void *, Qt3DCore::QScene *, int *);
typedef void (*CuteQt3DExtras_QGoochMaterialPrivateCall1)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DExtras_QGoochMaterialPrivateCall2)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DExtras_QGoochMaterialPrivate : public Qt3DExtras::QGoochMaterialPrivate {
public:
  using Qt3DExtras::QGoochMaterialPrivate::QGoochMaterialPrivate;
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
      CuteQt3DExtras_QGoochMaterialPrivateCall0 call = reinterpret_cast<CuteQt3DExtras_QGoochMaterialPrivateCall0>(taken[0]);
      call(this, scene, &handled);
      if (handled) return;
    }
    Qt3DCore::QNodePrivate::setScene(scene);
  }

  //  void Qt3DCore::QNodePrivate::update()
  void update() override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DExtras_QGoochMaterialPrivateCall1 call = reinterpret_cast<CuteQt3DExtras_QGoochMaterialPrivateCall1>(taken[1]);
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
      CuteQt3DExtras_QGoochMaterialPrivateCall2 call = reinterpret_cast<CuteQt3DExtras_QGoochMaterialPrivateCall2>(taken[2]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DExtras::QGoochMaterialPrivate::QGoochMaterialPrivate()
extern "C" Q_DECL_EXPORT
Qt3DExtras::QGoochMaterialPrivate *ritual_ZN10Qt3DExtras21QGoochMaterialPrivateC1Ev() {
  return new CuteQt3DExtras_QGoochMaterialPrivate();
}

//  void Qt3DExtras::QGoochMaterialPrivate::init()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras21QGoochMaterialPrivate4initEv(
    Qt3DExtras::QGoochMaterialPrivate *self) {
  self->init();
}

//  void Qt3DExtras::QGoochMaterialPrivate::handleDiffuseChanged(const
//      QVariant &var)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras21QGoochMaterialPrivate20handleDiffuseChangedERK8QVariant(
    Qt3DExtras::QGoochMaterialPrivate *self,
    const QVariant *var) {
  self->handleDiffuseChanged(*var);
}

//  void Qt3DExtras::QGoochMaterialPrivate::handleSpecularChanged(const
//      QVariant &var)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras21QGoochMaterialPrivate21handleSpecularChangedERK8QVariant(
    Qt3DExtras::QGoochMaterialPrivate *self,
    const QVariant *var) {
  self->handleSpecularChanged(*var);
}

//  void Qt3DExtras::QGoochMaterialPrivate::handleCoolChanged(const QVariant
//      &var)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras21QGoochMaterialPrivate17handleCoolChangedERK8QVariant(
    Qt3DExtras::QGoochMaterialPrivate *self,
    const QVariant *var) {
  self->handleCoolChanged(*var);
}

//  void Qt3DExtras::QGoochMaterialPrivate::handleWarmChanged(const QVariant
//      &var)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras21QGoochMaterialPrivate17handleWarmChangedERK8QVariant(
    Qt3DExtras::QGoochMaterialPrivate *self,
    const QVariant *var) {
  self->handleWarmChanged(*var);
}

//  void Qt3DExtras::QGoochMaterialPrivate::handleAlphaChanged(const QVariant
//      &var)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras21QGoochMaterialPrivate18handleAlphaChangedERK8QVariant(
    Qt3DExtras::QGoochMaterialPrivate *self,
    const QVariant *var) {
  self->handleAlphaChanged(*var);
}

//  void Qt3DExtras::QGoochMaterialPrivate::handleBetaChanged(const QVariant
//      &var)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras21QGoochMaterialPrivate17handleBetaChangedERK8QVariant(
    Qt3DExtras::QGoochMaterialPrivate *self,
    const QVariant *var) {
  self->handleBetaChanged(*var);
}

//  void Qt3DExtras::QGoochMaterialPrivate::handleShininessChanged(const
//      QVariant &var)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras21QGoochMaterialPrivate22handleShininessChangedERK8QVariant(
    Qt3DExtras::QGoochMaterialPrivate *self,
    const QVariant *var) {
  self->handleShininessChanged(*var);
}

//  QGoochMaterial *Qt3DExtras::QGoochMaterialPrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DExtras::QGoochMaterial *ritual_ZN10Qt3DExtras21QGoochMaterialPrivate6q_funcEv(
    Qt3DExtras::QGoochMaterialPrivate *self) {
  return self->q_func();
}

//  const QGoochMaterial *Qt3DExtras::QGoochMaterialPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Qt3DExtras::QGoochMaterial *ritual_ZNK10Qt3DExtras21QGoochMaterialPrivate6q_funcEv(
    const Qt3DExtras::QGoochMaterialPrivate *self) {
  return self->q_func();
}

//  a Python function taken by a CuteQt3DExtras_QGoochMaterialPrivate, for
//      the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DExtras_QGoochMaterialPrivate(
    Qt3DExtras::QGoochMaterialPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DExtras_QGoochMaterialPrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member Qt3DRender::QEffect *
//      Qt3DExtras::QGoochMaterialPrivate::m_effect
extern "C" Q_DECL_EXPORT
Qt3DRender::QEffect *ritual_get_10Qt3DExtras21QGoochMaterialPrivate8m_effect(
    Qt3DExtras::QGoochMaterialPrivate *self) {
  return self->m_effect;
}

//  writes the data member Qt3DRender::QEffect *
//      Qt3DExtras::QGoochMaterialPrivate::m_effect
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras21QGoochMaterialPrivate8m_effect(
    Qt3DExtras::QGoochMaterialPrivate *self,
    Qt3DRender::QEffect *value) {
  self->m_effect = value;
}

//  reads the data member Qt3DRender::QParameter *
//      Qt3DExtras::QGoochMaterialPrivate::m_diffuseParameter
extern "C" Q_DECL_EXPORT
Qt3DRender::QParameter *ritual_get_10Qt3DExtras21QGoochMaterialPrivate18m_diffuseParameter(
    Qt3DExtras::QGoochMaterialPrivate *self) {
  return self->m_diffuseParameter;
}

//  writes the data member Qt3DRender::QParameter *
//      Qt3DExtras::QGoochMaterialPrivate::m_diffuseParameter
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras21QGoochMaterialPrivate18m_diffuseParameter(
    Qt3DExtras::QGoochMaterialPrivate *self,
    Qt3DRender::QParameter *value) {
  self->m_diffuseParameter = value;
}

//  reads the data member Qt3DRender::QParameter *
//      Qt3DExtras::QGoochMaterialPrivate::m_specularParameter
extern "C" Q_DECL_EXPORT
Qt3DRender::QParameter *ritual_get_10Qt3DExtras21QGoochMaterialPrivate19m_specularParameter(
    Qt3DExtras::QGoochMaterialPrivate *self) {
  return self->m_specularParameter;
}

//  writes the data member Qt3DRender::QParameter *
//      Qt3DExtras::QGoochMaterialPrivate::m_specularParameter
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras21QGoochMaterialPrivate19m_specularParameter(
    Qt3DExtras::QGoochMaterialPrivate *self,
    Qt3DRender::QParameter *value) {
  self->m_specularParameter = value;
}

//  reads the data member Qt3DRender::QParameter *
//      Qt3DExtras::QGoochMaterialPrivate::m_coolParameter
extern "C" Q_DECL_EXPORT
Qt3DRender::QParameter *ritual_get_10Qt3DExtras21QGoochMaterialPrivate15m_coolParameter(
    Qt3DExtras::QGoochMaterialPrivate *self) {
  return self->m_coolParameter;
}

//  writes the data member Qt3DRender::QParameter *
//      Qt3DExtras::QGoochMaterialPrivate::m_coolParameter
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras21QGoochMaterialPrivate15m_coolParameter(
    Qt3DExtras::QGoochMaterialPrivate *self,
    Qt3DRender::QParameter *value) {
  self->m_coolParameter = value;
}

//  reads the data member Qt3DRender::QParameter *
//      Qt3DExtras::QGoochMaterialPrivate::m_warmParameter
extern "C" Q_DECL_EXPORT
Qt3DRender::QParameter *ritual_get_10Qt3DExtras21QGoochMaterialPrivate15m_warmParameter(
    Qt3DExtras::QGoochMaterialPrivate *self) {
  return self->m_warmParameter;
}

//  writes the data member Qt3DRender::QParameter *
//      Qt3DExtras::QGoochMaterialPrivate::m_warmParameter
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras21QGoochMaterialPrivate15m_warmParameter(
    Qt3DExtras::QGoochMaterialPrivate *self,
    Qt3DRender::QParameter *value) {
  self->m_warmParameter = value;
}

//  reads the data member Qt3DRender::QParameter *
//      Qt3DExtras::QGoochMaterialPrivate::m_alphaParameter
extern "C" Q_DECL_EXPORT
Qt3DRender::QParameter *ritual_get_10Qt3DExtras21QGoochMaterialPrivate16m_alphaParameter(
    Qt3DExtras::QGoochMaterialPrivate *self) {
  return self->m_alphaParameter;
}

//  writes the data member Qt3DRender::QParameter *
//      Qt3DExtras::QGoochMaterialPrivate::m_alphaParameter
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras21QGoochMaterialPrivate16m_alphaParameter(
    Qt3DExtras::QGoochMaterialPrivate *self,
    Qt3DRender::QParameter *value) {
  self->m_alphaParameter = value;
}

//  reads the data member Qt3DRender::QParameter *
//      Qt3DExtras::QGoochMaterialPrivate::m_betaParameter
extern "C" Q_DECL_EXPORT
Qt3DRender::QParameter *ritual_get_10Qt3DExtras21QGoochMaterialPrivate15m_betaParameter(
    Qt3DExtras::QGoochMaterialPrivate *self) {
  return self->m_betaParameter;
}

//  writes the data member Qt3DRender::QParameter *
//      Qt3DExtras::QGoochMaterialPrivate::m_betaParameter
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras21QGoochMaterialPrivate15m_betaParameter(
    Qt3DExtras::QGoochMaterialPrivate *self,
    Qt3DRender::QParameter *value) {
  self->m_betaParameter = value;
}

//  reads the data member Qt3DRender::QParameter *
//      Qt3DExtras::QGoochMaterialPrivate::m_shininessParameter
extern "C" Q_DECL_EXPORT
Qt3DRender::QParameter *ritual_get_10Qt3DExtras21QGoochMaterialPrivate20m_shininessParameter(
    Qt3DExtras::QGoochMaterialPrivate *self) {
  return self->m_shininessParameter;
}

//  writes the data member Qt3DRender::QParameter *
//      Qt3DExtras::QGoochMaterialPrivate::m_shininessParameter
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras21QGoochMaterialPrivate20m_shininessParameter(
    Qt3DExtras::QGoochMaterialPrivate *self,
    Qt3DRender::QParameter *value) {
  self->m_shininessParameter = value;
}

//  reads the data member Qt3DRender::QTechnique *
//      Qt3DExtras::QGoochMaterialPrivate::m_gl3Technique
extern "C" Q_DECL_EXPORT
Qt3DRender::QTechnique *ritual_get_10Qt3DExtras21QGoochMaterialPrivate14m_gl3Technique(
    Qt3DExtras::QGoochMaterialPrivate *self) {
  return self->m_gl3Technique;
}

//  writes the data member Qt3DRender::QTechnique *
//      Qt3DExtras::QGoochMaterialPrivate::m_gl3Technique
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras21QGoochMaterialPrivate14m_gl3Technique(
    Qt3DExtras::QGoochMaterialPrivate *self,
    Qt3DRender::QTechnique *value) {
  self->m_gl3Technique = value;
}

//  reads the data member Qt3DRender::QTechnique *
//      Qt3DExtras::QGoochMaterialPrivate::m_gl2Technique
extern "C" Q_DECL_EXPORT
Qt3DRender::QTechnique *ritual_get_10Qt3DExtras21QGoochMaterialPrivate14m_gl2Technique(
    Qt3DExtras::QGoochMaterialPrivate *self) {
  return self->m_gl2Technique;
}

//  writes the data member Qt3DRender::QTechnique *
//      Qt3DExtras::QGoochMaterialPrivate::m_gl2Technique
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras21QGoochMaterialPrivate14m_gl2Technique(
    Qt3DExtras::QGoochMaterialPrivate *self,
    Qt3DRender::QTechnique *value) {
  self->m_gl2Technique = value;
}

//  reads the data member Qt3DRender::QTechnique *
//      Qt3DExtras::QGoochMaterialPrivate::m_es2Technique
extern "C" Q_DECL_EXPORT
Qt3DRender::QTechnique *ritual_get_10Qt3DExtras21QGoochMaterialPrivate14m_es2Technique(
    Qt3DExtras::QGoochMaterialPrivate *self) {
  return self->m_es2Technique;
}

//  writes the data member Qt3DRender::QTechnique *
//      Qt3DExtras::QGoochMaterialPrivate::m_es2Technique
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras21QGoochMaterialPrivate14m_es2Technique(
    Qt3DExtras::QGoochMaterialPrivate *self,
    Qt3DRender::QTechnique *value) {
  self->m_es2Technique = value;
}

//  reads the data member Qt3DRender::QTechnique *
//      Qt3DExtras::QGoochMaterialPrivate::m_rhiTechnique
extern "C" Q_DECL_EXPORT
Qt3DRender::QTechnique *ritual_get_10Qt3DExtras21QGoochMaterialPrivate14m_rhiTechnique(
    Qt3DExtras::QGoochMaterialPrivate *self) {
  return self->m_rhiTechnique;
}

//  writes the data member Qt3DRender::QTechnique *
//      Qt3DExtras::QGoochMaterialPrivate::m_rhiTechnique
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras21QGoochMaterialPrivate14m_rhiTechnique(
    Qt3DExtras::QGoochMaterialPrivate *self,
    Qt3DRender::QTechnique *value) {
  self->m_rhiTechnique = value;
}

//  reads the data member Qt3DRender::QRenderPass *
//      Qt3DExtras::QGoochMaterialPrivate::m_gl3RenderPass
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderPass *ritual_get_10Qt3DExtras21QGoochMaterialPrivate15m_gl3RenderPass(
    Qt3DExtras::QGoochMaterialPrivate *self) {
  return self->m_gl3RenderPass;
}

//  writes the data member Qt3DRender::QRenderPass *
//      Qt3DExtras::QGoochMaterialPrivate::m_gl3RenderPass
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras21QGoochMaterialPrivate15m_gl3RenderPass(
    Qt3DExtras::QGoochMaterialPrivate *self,
    Qt3DRender::QRenderPass *value) {
  self->m_gl3RenderPass = value;
}

//  reads the data member Qt3DRender::QRenderPass *
//      Qt3DExtras::QGoochMaterialPrivate::m_gl2RenderPass
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderPass *ritual_get_10Qt3DExtras21QGoochMaterialPrivate15m_gl2RenderPass(
    Qt3DExtras::QGoochMaterialPrivate *self) {
  return self->m_gl2RenderPass;
}

//  writes the data member Qt3DRender::QRenderPass *
//      Qt3DExtras::QGoochMaterialPrivate::m_gl2RenderPass
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras21QGoochMaterialPrivate15m_gl2RenderPass(
    Qt3DExtras::QGoochMaterialPrivate *self,
    Qt3DRender::QRenderPass *value) {
  self->m_gl2RenderPass = value;
}

//  reads the data member Qt3DRender::QRenderPass *
//      Qt3DExtras::QGoochMaterialPrivate::m_es2RenderPass
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderPass *ritual_get_10Qt3DExtras21QGoochMaterialPrivate15m_es2RenderPass(
    Qt3DExtras::QGoochMaterialPrivate *self) {
  return self->m_es2RenderPass;
}

//  writes the data member Qt3DRender::QRenderPass *
//      Qt3DExtras::QGoochMaterialPrivate::m_es2RenderPass
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras21QGoochMaterialPrivate15m_es2RenderPass(
    Qt3DExtras::QGoochMaterialPrivate *self,
    Qt3DRender::QRenderPass *value) {
  self->m_es2RenderPass = value;
}

//  reads the data member Qt3DRender::QRenderPass *
//      Qt3DExtras::QGoochMaterialPrivate::m_rhiRenderPass
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderPass *ritual_get_10Qt3DExtras21QGoochMaterialPrivate15m_rhiRenderPass(
    Qt3DExtras::QGoochMaterialPrivate *self) {
  return self->m_rhiRenderPass;
}

//  writes the data member Qt3DRender::QRenderPass *
//      Qt3DExtras::QGoochMaterialPrivate::m_rhiRenderPass
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras21QGoochMaterialPrivate15m_rhiRenderPass(
    Qt3DExtras::QGoochMaterialPrivate *self,
    Qt3DRender::QRenderPass *value) {
  self->m_rhiRenderPass = value;
}

//  reads the data member Qt3DRender::QShaderProgram *
//      Qt3DExtras::QGoochMaterialPrivate::m_gl3Shader
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderProgram *ritual_get_10Qt3DExtras21QGoochMaterialPrivate11m_gl3Shader(
    Qt3DExtras::QGoochMaterialPrivate *self) {
  return self->m_gl3Shader;
}

//  writes the data member Qt3DRender::QShaderProgram *
//      Qt3DExtras::QGoochMaterialPrivate::m_gl3Shader
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras21QGoochMaterialPrivate11m_gl3Shader(
    Qt3DExtras::QGoochMaterialPrivate *self,
    Qt3DRender::QShaderProgram *value) {
  self->m_gl3Shader = value;
}

//  reads the data member Qt3DRender::QShaderProgram *
//      Qt3DExtras::QGoochMaterialPrivate::m_gl2ES2Shader
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderProgram *ritual_get_10Qt3DExtras21QGoochMaterialPrivate14m_gl2ES2Shader(
    Qt3DExtras::QGoochMaterialPrivate *self) {
  return self->m_gl2ES2Shader;
}

//  writes the data member Qt3DRender::QShaderProgram *
//      Qt3DExtras::QGoochMaterialPrivate::m_gl2ES2Shader
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras21QGoochMaterialPrivate14m_gl2ES2Shader(
    Qt3DExtras::QGoochMaterialPrivate *self,
    Qt3DRender::QShaderProgram *value) {
  self->m_gl2ES2Shader = value;
}

//  reads the data member Qt3DRender::QShaderProgram *
//      Qt3DExtras::QGoochMaterialPrivate::m_rhiShader
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderProgram *ritual_get_10Qt3DExtras21QGoochMaterialPrivate11m_rhiShader(
    Qt3DExtras::QGoochMaterialPrivate *self) {
  return self->m_rhiShader;
}

//  writes the data member Qt3DRender::QShaderProgram *
//      Qt3DExtras::QGoochMaterialPrivate::m_rhiShader
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras21QGoochMaterialPrivate11m_rhiShader(
    Qt3DExtras::QGoochMaterialPrivate *self,
    Qt3DRender::QShaderProgram *value) {
  self->m_rhiShader = value;
}

//  reads the data member Qt3DRender::QFilterKey *
//      Qt3DExtras::QGoochMaterialPrivate::m_filterKey
extern "C" Q_DECL_EXPORT
Qt3DRender::QFilterKey *ritual_get_10Qt3DExtras21QGoochMaterialPrivate11m_filterKey(
    Qt3DExtras::QGoochMaterialPrivate *self) {
  return self->m_filterKey;
}

//  writes the data member Qt3DRender::QFilterKey *
//      Qt3DExtras::QGoochMaterialPrivate::m_filterKey
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras21QGoochMaterialPrivate11m_filterKey(
    Qt3DExtras::QGoochMaterialPrivate *self,
    Qt3DRender::QFilterKey *value) {
  self->m_filterKey = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DExtras::QGoochMaterialPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DExtras_QGoochMaterialPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DExtras::QGoochMaterialPrivate>());
}
