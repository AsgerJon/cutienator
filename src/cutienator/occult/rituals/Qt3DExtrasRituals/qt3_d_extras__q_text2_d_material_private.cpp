//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DExtras/6.12.0/Qt3DExtras/private/qtext2dmaterial_p_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-30: the header of QText2DMaterial is pulled
//  in before qtext2dmaterial_p_p.h, whose Q_DECLARE_PUBLIC casts to that
//  class (Qt's qtext2dmaterial.cpp does the same); written with the
//  generator's probe compiled as the summon compiles the file. Kept as it
//  is when the generator runs again.
#include <QtCore/private/qglobal_p.h>
#include <Qt3DExtras/Qt3DExtras>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DExtras/private/qtext2dmaterial_p.h>
#include <Qt3DExtras/private/qtext2dmaterial_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DExtras/private/qtext2dmaterial_p.h>
#include <Qt3DExtras/private/qtext2dmaterial_p_p.h>
#include <Qt3DRender/qfilterkey.h>
#include <Qt3DRender/qmaterial.h>
#include <Qt3DRender/qeffect.h>
#include <Qt3DRender/qtechnique.h>
#include <Qt3DRender/qshaderprogram.h>
#include <Qt3DRender/qparameter.h>
#include <Qt3DRender/qrenderpass.h>
#include <Qt3DRender/qgraphicsapifilter.h>
#include <Qt3DRender/qblendequation.h>
#include <Qt3DRender/qblendequationarguments.h>
#include <Qt3DRender/qdepthtest.h>
#include <Qt3DRender/qabstracttexture.h>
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

//  from ../qt3d/src/extras/text/qtext2dmaterial.cpp, line 26, as _ZN10Qt3DExtras22QText2DMaterialPrivateC1Ev
namespace Qt3DExtras {
inline QText2DMaterialPrivate::QText2DMaterialPrivate()
    : QMaterialPrivate()
    , m_effect(new Qt3DRender::QEffect())
    , m_distanceFieldTexture(nullptr)
    , m_textureParameter(new Qt3DRender::QParameter(QStringLiteral("distanceFieldTexture"), QVariant(0)))
    , m_textureSizeParameter(new Qt3DRender::QParameter(QStringLiteral("textureWidth"), QVariant(256.f)))
    , m_colorParameter(new Qt3DRender::QParameter(QStringLiteral("color"), QVariant(QColor(255, 255, 255, 255))))
    , m_gl3Technique(new Qt3DRender::QTechnique())
    , m_gl2Technique(new Qt3DRender::QTechnique())
    , m_es2Technique(new Qt3DRender::QTechnique())
    , m_rhiTechnique(new Qt3DRender::QTechnique())
    , m_gl3RenderPass(new Qt3DRender::QRenderPass())
    , m_gl2RenderPass(new Qt3DRender::QRenderPass())
    , m_es2RenderPass(new Qt3DRender::QRenderPass())
    , m_rhiRenderPass(new Qt3DRender::QRenderPass())
    , m_rhiShaderProgram(new Qt3DRender::QShaderProgram())
    , m_gl3ShaderProgram(new Qt3DRender::QShaderProgram())
    , m_gl2es2ShaderProgram(new Qt3DRender::QShaderProgram())
    , m_blend(new Qt3DRender::QBlendEquation())
    , m_blendArgs(new Qt3DRender::QBlendEquationArguments())
    , m_depthTest(new Qt3DRender::QDepthTest())
{
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/text/qtext2dmaterial.cpp, line 50, as _ZN10Qt3DExtras22QText2DMaterialPrivate4initEv
namespace Qt3DExtras {
inline void QText2DMaterialPrivate::init()
{
    m_rhiShaderProgram->setVertexShaderCode(Qt3DRender::QShaderProgram::loadSource(QUrl(QStringLiteral("qrc:/shaders/rhi/distancefieldtext.vert"))));
    m_rhiShaderProgram->setFragmentShaderCode(Qt3DRender::QShaderProgram::loadSource(QUrl(QStringLiteral("qrc:/shaders/rhi/distancefieldtext.frag"))));

    m_gl3ShaderProgram->setVertexShaderCode(Qt3DRender::QShaderProgram::loadSource(QUrl(QStringLiteral("qrc:/shaders/gl3/distancefieldtext.vert"))));
    m_gl3ShaderProgram->setFragmentShaderCode(Qt3DRender::QShaderProgram::loadSource(QUrl(QStringLiteral("qrc:/shaders/gl3/distancefieldtext.frag"))));

    m_gl2es2ShaderProgram->setVertexShaderCode(Qt3DRender::QShaderProgram::loadSource(QUrl(QStringLiteral("qrc:/shaders/es2/distancefieldtext.vert"))));
    m_gl2es2ShaderProgram->setFragmentShaderCode(Qt3DRender::QShaderProgram::loadSource(QUrl(QStringLiteral("qrc:/shaders/es2/distancefieldtext.frag"))));

    m_blend->setBlendFunction(Qt3DRender::QBlendEquation::Add);
    m_blendArgs->setSourceRgba(Qt3DRender::QBlendEquationArguments::SourceAlpha);
    m_blendArgs->setDestinationRgba(Qt3DRender::QBlendEquationArguments::OneMinusSourceAlpha);
    m_depthTest->setDepthFunction(Qt3DRender::QDepthTest::LessOrEqual);

    m_gl3RenderPass->setShaderProgram(m_gl3ShaderProgram);
    m_gl3RenderPass->addRenderState(m_blend);
    m_gl3RenderPass->addRenderState(m_blendArgs);
    m_gl3RenderPass->addRenderState(m_depthTest);

    m_gl2RenderPass->setShaderProgram(m_gl2es2ShaderProgram);
    m_gl2RenderPass->addRenderState(m_blend);
    m_gl2RenderPass->addRenderState(m_blendArgs);
    m_gl2RenderPass->addRenderState(m_depthTest);

    m_es2RenderPass->setShaderProgram(m_gl2es2ShaderProgram);
    m_es2RenderPass->addRenderState(m_blend);
    m_es2RenderPass->addRenderState(m_blendArgs);
    m_es2RenderPass->addRenderState(m_depthTest);

    m_rhiRenderPass->setShaderProgram(m_rhiShaderProgram);
    m_rhiRenderPass->addRenderState(m_blend);
    m_rhiRenderPass->addRenderState(m_blendArgs);
    m_rhiRenderPass->addRenderState(m_depthTest);

    m_gl3Technique->graphicsApiFilter()->setApi(Qt3DRender::QGraphicsApiFilter::OpenGL);
    m_gl3Technique->graphicsApiFilter()->setMajorVersion(3);
    m_gl3Technique->graphicsApiFilter()->setMinorVersion(1);
    m_gl3Technique->graphicsApiFilter()->setProfile(Qt3DRender::QGraphicsApiFilter::CoreProfile);
    m_gl3Technique->addRenderPass(m_gl3RenderPass);

    m_gl2Technique->graphicsApiFilter()->setApi(Qt3DRender::QGraphicsApiFilter::OpenGL);
    m_gl2Technique->graphicsApiFilter()->setMajorVersion(2);
    m_gl2Technique->graphicsApiFilter()->setMinorVersion(0);
    m_gl2Technique->graphicsApiFilter()->setProfile(Qt3DRender::QGraphicsApiFilter::NoProfile);
    m_gl2Technique->addRenderPass(m_gl2RenderPass);

    m_es2Technique->graphicsApiFilter()->setApi(Qt3DRender::QGraphicsApiFilter::OpenGLES);
    m_es2Technique->graphicsApiFilter()->setMajorVersion(2);
    m_es2Technique->graphicsApiFilter()->setMinorVersion(0);
    m_es2Technique->graphicsApiFilter()->setProfile(Qt3DRender::QGraphicsApiFilter::NoProfile);
    m_es2Technique->addRenderPass(m_es2RenderPass);

    m_rhiTechnique->graphicsApiFilter()->setApi(Qt3DRender::QGraphicsApiFilter::RHI);
    m_rhiTechnique->graphicsApiFilter()->setMajorVersion(1);
    m_rhiTechnique->graphicsApiFilter()->setMinorVersion(0);
    m_rhiTechnique->addRenderPass(m_rhiRenderPass);

    Qt3DRender::QFilterKey *filterKey = new Qt3DRender::QFilterKey(q_func());
    filterKey->setName(QStringLiteral("renderingStyle"));
    filterKey->setValue(QStringLiteral("forward"));
    m_gl3Technique->addFilterKey(filterKey);
    m_gl2Technique->addFilterKey(filterKey);
    m_es2Technique->addFilterKey(filterKey);
    m_rhiTechnique->addFilterKey(filterKey);

    m_effect->addTechnique(m_gl3Technique);
    m_effect->addTechnique(m_gl2Technique);
    m_effect->addTechnique(m_es2Technique);
    m_effect->addTechnique(m_rhiTechnique);
    m_effect->addParameter(m_textureParameter);
    m_effect->addParameter(m_textureSizeParameter);
    m_effect->addParameter(m_colorParameter);

    q_func()->setEffect(m_effect);
}
}  // namespace Qt3DExtras
//  -----------------------------------------------------------------------

//  A Qt3DExtras::QText2DMaterialPrivate that Python can take functions over in. Every Qt3DExtras::QText2DMaterialPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DExtras_QText2DMaterialPrivateCall0)(const void *, Qt3DCore::QScene *, int *);
typedef void (*CuteQt3DExtras_QText2DMaterialPrivateCall1)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DExtras_QText2DMaterialPrivateCall2)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DExtras_QText2DMaterialPrivate : public Qt3DExtras::QText2DMaterialPrivate {
public:
  using Qt3DExtras::QText2DMaterialPrivate::QText2DMaterialPrivate;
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
      CuteQt3DExtras_QText2DMaterialPrivateCall0 call = reinterpret_cast<CuteQt3DExtras_QText2DMaterialPrivateCall0>(taken[0]);
      call(this, scene, &handled);
      if (handled) return;
    }
    Qt3DCore::QNodePrivate::setScene(scene);
  }

  //  void Qt3DCore::QNodePrivate::update()
  void update() override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DExtras_QText2DMaterialPrivateCall1 call = reinterpret_cast<CuteQt3DExtras_QText2DMaterialPrivateCall1>(taken[1]);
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
      CuteQt3DExtras_QText2DMaterialPrivateCall2 call = reinterpret_cast<CuteQt3DExtras_QText2DMaterialPrivateCall2>(taken[2]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DExtras::QText2DMaterialPrivate::QText2DMaterialPrivate()
extern "C" Q_DECL_EXPORT
Qt3DExtras::QText2DMaterialPrivate *ritual_ZN10Qt3DExtras22QText2DMaterialPrivateC1Ev() {
  return new CuteQt3DExtras_QText2DMaterialPrivate();
}

//  void Qt3DExtras::QText2DMaterialPrivate::init()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras22QText2DMaterialPrivate4initEv(
    Qt3DExtras::QText2DMaterialPrivate *self) {
  self->init();
}

//  QText2DMaterial *Qt3DExtras::QText2DMaterialPrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DExtras::QText2DMaterial *ritual_ZN10Qt3DExtras22QText2DMaterialPrivate6q_funcEv(
    Qt3DExtras::QText2DMaterialPrivate *self) {
  return self->q_func();
}

//  const QText2DMaterial *Qt3DExtras::QText2DMaterialPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Qt3DExtras::QText2DMaterial *ritual_ZNK10Qt3DExtras22QText2DMaterialPrivate6q_funcEv(
    const Qt3DExtras::QText2DMaterialPrivate *self) {
  return self->q_func();
}

//  reads the data member Qt3DRender::QEffect *
//      Qt3DExtras::QText2DMaterialPrivate::m_effect
extern "C" Q_DECL_EXPORT
Qt3DRender::QEffect *ritual_get_10Qt3DExtras22QText2DMaterialPrivate8m_effect(
    Qt3DExtras::QText2DMaterialPrivate *self) {
  return self->m_effect;
}

//  writes the data member Qt3DRender::QEffect *
//      Qt3DExtras::QText2DMaterialPrivate::m_effect
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras22QText2DMaterialPrivate8m_effect(
    Qt3DExtras::QText2DMaterialPrivate *self,
    Qt3DRender::QEffect *value) {
  self->m_effect = value;
}

//  reads the data member Qt3DRender::QAbstractTexture *
//      Qt3DExtras::QText2DMaterialPrivate::m_distanceFieldTexture
extern "C" Q_DECL_EXPORT
Qt3DRender::QAbstractTexture *ritual_get_10Qt3DExtras22QText2DMaterialPrivate22m_distanceFieldTexture(
    Qt3DExtras::QText2DMaterialPrivate *self) {
  return self->m_distanceFieldTexture;
}

//  writes the data member Qt3DRender::QAbstractTexture *
//      Qt3DExtras::QText2DMaterialPrivate::m_distanceFieldTexture
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras22QText2DMaterialPrivate22m_distanceFieldTexture(
    Qt3DExtras::QText2DMaterialPrivate *self,
    Qt3DRender::QAbstractTexture *value) {
  self->m_distanceFieldTexture = value;
}

//  reads the data member Qt3DRender::QParameter *
//      Qt3DExtras::QText2DMaterialPrivate::m_textureParameter
extern "C" Q_DECL_EXPORT
Qt3DRender::QParameter *ritual_get_10Qt3DExtras22QText2DMaterialPrivate18m_textureParameter(
    Qt3DExtras::QText2DMaterialPrivate *self) {
  return self->m_textureParameter;
}

//  writes the data member Qt3DRender::QParameter *
//      Qt3DExtras::QText2DMaterialPrivate::m_textureParameter
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras22QText2DMaterialPrivate18m_textureParameter(
    Qt3DExtras::QText2DMaterialPrivate *self,
    Qt3DRender::QParameter *value) {
  self->m_textureParameter = value;
}

//  reads the data member Qt3DRender::QParameter *
//      Qt3DExtras::QText2DMaterialPrivate::m_textureSizeParameter
extern "C" Q_DECL_EXPORT
Qt3DRender::QParameter *ritual_get_10Qt3DExtras22QText2DMaterialPrivate22m_textureSizeParameter(
    Qt3DExtras::QText2DMaterialPrivate *self) {
  return self->m_textureSizeParameter;
}

//  writes the data member Qt3DRender::QParameter *
//      Qt3DExtras::QText2DMaterialPrivate::m_textureSizeParameter
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras22QText2DMaterialPrivate22m_textureSizeParameter(
    Qt3DExtras::QText2DMaterialPrivate *self,
    Qt3DRender::QParameter *value) {
  self->m_textureSizeParameter = value;
}

//  reads the data member Qt3DRender::QParameter *
//      Qt3DExtras::QText2DMaterialPrivate::m_colorParameter
extern "C" Q_DECL_EXPORT
Qt3DRender::QParameter *ritual_get_10Qt3DExtras22QText2DMaterialPrivate16m_colorParameter(
    Qt3DExtras::QText2DMaterialPrivate *self) {
  return self->m_colorParameter;
}

//  writes the data member Qt3DRender::QParameter *
//      Qt3DExtras::QText2DMaterialPrivate::m_colorParameter
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras22QText2DMaterialPrivate16m_colorParameter(
    Qt3DExtras::QText2DMaterialPrivate *self,
    Qt3DRender::QParameter *value) {
  self->m_colorParameter = value;
}

//  reads the data member Qt3DRender::QTechnique *
//      Qt3DExtras::QText2DMaterialPrivate::m_gl3Technique
extern "C" Q_DECL_EXPORT
Qt3DRender::QTechnique *ritual_get_10Qt3DExtras22QText2DMaterialPrivate14m_gl3Technique(
    Qt3DExtras::QText2DMaterialPrivate *self) {
  return self->m_gl3Technique;
}

//  writes the data member Qt3DRender::QTechnique *
//      Qt3DExtras::QText2DMaterialPrivate::m_gl3Technique
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras22QText2DMaterialPrivate14m_gl3Technique(
    Qt3DExtras::QText2DMaterialPrivate *self,
    Qt3DRender::QTechnique *value) {
  self->m_gl3Technique = value;
}

//  reads the data member Qt3DRender::QTechnique *
//      Qt3DExtras::QText2DMaterialPrivate::m_gl2Technique
extern "C" Q_DECL_EXPORT
Qt3DRender::QTechnique *ritual_get_10Qt3DExtras22QText2DMaterialPrivate14m_gl2Technique(
    Qt3DExtras::QText2DMaterialPrivate *self) {
  return self->m_gl2Technique;
}

//  writes the data member Qt3DRender::QTechnique *
//      Qt3DExtras::QText2DMaterialPrivate::m_gl2Technique
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras22QText2DMaterialPrivate14m_gl2Technique(
    Qt3DExtras::QText2DMaterialPrivate *self,
    Qt3DRender::QTechnique *value) {
  self->m_gl2Technique = value;
}

//  reads the data member Qt3DRender::QTechnique *
//      Qt3DExtras::QText2DMaterialPrivate::m_es2Technique
extern "C" Q_DECL_EXPORT
Qt3DRender::QTechnique *ritual_get_10Qt3DExtras22QText2DMaterialPrivate14m_es2Technique(
    Qt3DExtras::QText2DMaterialPrivate *self) {
  return self->m_es2Technique;
}

//  writes the data member Qt3DRender::QTechnique *
//      Qt3DExtras::QText2DMaterialPrivate::m_es2Technique
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras22QText2DMaterialPrivate14m_es2Technique(
    Qt3DExtras::QText2DMaterialPrivate *self,
    Qt3DRender::QTechnique *value) {
  self->m_es2Technique = value;
}

//  reads the data member Qt3DRender::QTechnique *
//      Qt3DExtras::QText2DMaterialPrivate::m_rhiTechnique
extern "C" Q_DECL_EXPORT
Qt3DRender::QTechnique *ritual_get_10Qt3DExtras22QText2DMaterialPrivate14m_rhiTechnique(
    Qt3DExtras::QText2DMaterialPrivate *self) {
  return self->m_rhiTechnique;
}

//  writes the data member Qt3DRender::QTechnique *
//      Qt3DExtras::QText2DMaterialPrivate::m_rhiTechnique
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras22QText2DMaterialPrivate14m_rhiTechnique(
    Qt3DExtras::QText2DMaterialPrivate *self,
    Qt3DRender::QTechnique *value) {
  self->m_rhiTechnique = value;
}

//  reads the data member Qt3DRender::QRenderPass *
//      Qt3DExtras::QText2DMaterialPrivate::m_gl3RenderPass
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderPass *ritual_get_10Qt3DExtras22QText2DMaterialPrivate15m_gl3RenderPass(
    Qt3DExtras::QText2DMaterialPrivate *self) {
  return self->m_gl3RenderPass;
}

//  writes the data member Qt3DRender::QRenderPass *
//      Qt3DExtras::QText2DMaterialPrivate::m_gl3RenderPass
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras22QText2DMaterialPrivate15m_gl3RenderPass(
    Qt3DExtras::QText2DMaterialPrivate *self,
    Qt3DRender::QRenderPass *value) {
  self->m_gl3RenderPass = value;
}

//  reads the data member Qt3DRender::QRenderPass *
//      Qt3DExtras::QText2DMaterialPrivate::m_gl2RenderPass
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderPass *ritual_get_10Qt3DExtras22QText2DMaterialPrivate15m_gl2RenderPass(
    Qt3DExtras::QText2DMaterialPrivate *self) {
  return self->m_gl2RenderPass;
}

//  writes the data member Qt3DRender::QRenderPass *
//      Qt3DExtras::QText2DMaterialPrivate::m_gl2RenderPass
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras22QText2DMaterialPrivate15m_gl2RenderPass(
    Qt3DExtras::QText2DMaterialPrivate *self,
    Qt3DRender::QRenderPass *value) {
  self->m_gl2RenderPass = value;
}

//  reads the data member Qt3DRender::QRenderPass *
//      Qt3DExtras::QText2DMaterialPrivate::m_es2RenderPass
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderPass *ritual_get_10Qt3DExtras22QText2DMaterialPrivate15m_es2RenderPass(
    Qt3DExtras::QText2DMaterialPrivate *self) {
  return self->m_es2RenderPass;
}

//  writes the data member Qt3DRender::QRenderPass *
//      Qt3DExtras::QText2DMaterialPrivate::m_es2RenderPass
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras22QText2DMaterialPrivate15m_es2RenderPass(
    Qt3DExtras::QText2DMaterialPrivate *self,
    Qt3DRender::QRenderPass *value) {
  self->m_es2RenderPass = value;
}

//  reads the data member Qt3DRender::QRenderPass *
//      Qt3DExtras::QText2DMaterialPrivate::m_rhiRenderPass
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderPass *ritual_get_10Qt3DExtras22QText2DMaterialPrivate15m_rhiRenderPass(
    Qt3DExtras::QText2DMaterialPrivate *self) {
  return self->m_rhiRenderPass;
}

//  writes the data member Qt3DRender::QRenderPass *
//      Qt3DExtras::QText2DMaterialPrivate::m_rhiRenderPass
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras22QText2DMaterialPrivate15m_rhiRenderPass(
    Qt3DExtras::QText2DMaterialPrivate *self,
    Qt3DRender::QRenderPass *value) {
  self->m_rhiRenderPass = value;
}

//  reads the data member Qt3DRender::QShaderProgram *
//      Qt3DExtras::QText2DMaterialPrivate::m_rhiShaderProgram
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderProgram *ritual_get_10Qt3DExtras22QText2DMaterialPrivate18m_rhiShaderProgram(
    Qt3DExtras::QText2DMaterialPrivate *self) {
  return self->m_rhiShaderProgram;
}

//  writes the data member Qt3DRender::QShaderProgram *
//      Qt3DExtras::QText2DMaterialPrivate::m_rhiShaderProgram
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras22QText2DMaterialPrivate18m_rhiShaderProgram(
    Qt3DExtras::QText2DMaterialPrivate *self,
    Qt3DRender::QShaderProgram *value) {
  self->m_rhiShaderProgram = value;
}

//  reads the data member Qt3DRender::QShaderProgram *
//      Qt3DExtras::QText2DMaterialPrivate::m_gl3ShaderProgram
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderProgram *ritual_get_10Qt3DExtras22QText2DMaterialPrivate18m_gl3ShaderProgram(
    Qt3DExtras::QText2DMaterialPrivate *self) {
  return self->m_gl3ShaderProgram;
}

//  writes the data member Qt3DRender::QShaderProgram *
//      Qt3DExtras::QText2DMaterialPrivate::m_gl3ShaderProgram
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras22QText2DMaterialPrivate18m_gl3ShaderProgram(
    Qt3DExtras::QText2DMaterialPrivate *self,
    Qt3DRender::QShaderProgram *value) {
  self->m_gl3ShaderProgram = value;
}

//  reads the data member Qt3DRender::QShaderProgram *
//      Qt3DExtras::QText2DMaterialPrivate::m_gl2es2ShaderProgram
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderProgram *ritual_get_10Qt3DExtras22QText2DMaterialPrivate21m_gl2es2ShaderProgram(
    Qt3DExtras::QText2DMaterialPrivate *self) {
  return self->m_gl2es2ShaderProgram;
}

//  writes the data member Qt3DRender::QShaderProgram *
//      Qt3DExtras::QText2DMaterialPrivate::m_gl2es2ShaderProgram
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras22QText2DMaterialPrivate21m_gl2es2ShaderProgram(
    Qt3DExtras::QText2DMaterialPrivate *self,
    Qt3DRender::QShaderProgram *value) {
  self->m_gl2es2ShaderProgram = value;
}

//  reads the data member Qt3DRender::QBlendEquation *
//      Qt3DExtras::QText2DMaterialPrivate::m_blend
extern "C" Q_DECL_EXPORT
Qt3DRender::QBlendEquation *ritual_get_10Qt3DExtras22QText2DMaterialPrivate7m_blend(
    Qt3DExtras::QText2DMaterialPrivate *self) {
  return self->m_blend;
}

//  writes the data member Qt3DRender::QBlendEquation *
//      Qt3DExtras::QText2DMaterialPrivate::m_blend
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras22QText2DMaterialPrivate7m_blend(
    Qt3DExtras::QText2DMaterialPrivate *self,
    Qt3DRender::QBlendEquation *value) {
  self->m_blend = value;
}

//  reads the data member Qt3DRender::QBlendEquationArguments *
//      Qt3DExtras::QText2DMaterialPrivate::m_blendArgs
extern "C" Q_DECL_EXPORT
Qt3DRender::QBlendEquationArguments *ritual_get_10Qt3DExtras22QText2DMaterialPrivate11m_blendArgs(
    Qt3DExtras::QText2DMaterialPrivate *self) {
  return self->m_blendArgs;
}

//  writes the data member Qt3DRender::QBlendEquationArguments *
//      Qt3DExtras::QText2DMaterialPrivate::m_blendArgs
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras22QText2DMaterialPrivate11m_blendArgs(
    Qt3DExtras::QText2DMaterialPrivate *self,
    Qt3DRender::QBlendEquationArguments *value) {
  self->m_blendArgs = value;
}

//  reads the data member Qt3DRender::QDepthTest *
//      Qt3DExtras::QText2DMaterialPrivate::m_depthTest
extern "C" Q_DECL_EXPORT
Qt3DRender::QDepthTest *ritual_get_10Qt3DExtras22QText2DMaterialPrivate11m_depthTest(
    Qt3DExtras::QText2DMaterialPrivate *self) {
  return self->m_depthTest;
}

//  writes the data member Qt3DRender::QDepthTest *
//      Qt3DExtras::QText2DMaterialPrivate::m_depthTest
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras22QText2DMaterialPrivate11m_depthTest(
    Qt3DExtras::QText2DMaterialPrivate *self,
    Qt3DRender::QDepthTest *value) {
  self->m_depthTest = value;
}

//  a Python function taken by a CuteQt3DExtras_QText2DMaterialPrivate, for
//      the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DExtras_QText2DMaterialPrivate(
    Qt3DExtras::QText2DMaterialPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DExtras_QText2DMaterialPrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DExtras::QText2DMaterialPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DExtras_QText2DMaterialPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DExtras::QText2DMaterialPrivate>());
}
