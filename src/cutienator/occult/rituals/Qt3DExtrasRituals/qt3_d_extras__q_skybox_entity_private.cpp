//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DExtras/6.12.0/Qt3DExtras/private/qskyboxentity_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <Qt3DExtras/Qt3DExtras>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DExtras/private/qskyboxentity_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DExtras/qskyboxentity.h>
#include <Qt3DExtras/private/qskyboxentity_p.h>
#include <QtCore/qtimer.h>
#include <Qt3DRender/qfilterkey.h>
#include <Qt3DRender/qeffect.h>
#include <Qt3DRender/qtexture.h>
#include <Qt3DRender/qmaterial.h>
#include <Qt3DRender/qcullface.h>
#include <Qt3DRender/qdepthtest.h>
#include <Qt3DRender/qparameter.h>
#include <Qt3DRender/qtechnique.h>
#include <Qt3DExtras/qcuboidmesh.h>
#include <Qt3DRender/qrenderpass.h>
#include <Qt3DRender/qgraphicsapifilter.h>
#include <Qt3DRender/qseamlesscubemap.h>
#include <Qt3DRender/qshaderprogram.h>
#include <Qt3DRender/qgeometryrenderer.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/extras/defaults/qskyboxentity.cpp, line 31, as _ZN10Qt3DExtras20QSkyboxEntityPrivateC1Ev
namespace Qt3DExtras {
using namespace Qt3DCore;
using namespace Qt3DRender;
inline QSkyboxEntityPrivate::QSkyboxEntityPrivate()
    : QEntityPrivate()
    , m_effect(new QEffect())
    , m_material(new QMaterial())
    , m_skyboxTexture(new QTextureCubeMap())
    , m_loadedTexture(new QTextureLoader())
    , m_gl3Shader(new QShaderProgram())
    , m_gl2es2Shader(new QShaderProgram())
    , m_rhiShader(new QShaderProgram())
    , m_gl2Technique(new QTechnique())
    , m_es2Technique(new QTechnique())
    , m_gl3Technique(new QTechnique())
    , m_rhiTechnique(new QTechnique())
    , m_filterKey(new QFilterKey)
    , m_gl2RenderPass(new QRenderPass())
    , m_es2RenderPass(new QRenderPass())
    , m_gl3RenderPass(new QRenderPass())
    , m_rhiRenderPass(new QRenderPass())
    , m_mesh(new QCuboidMesh())
    , m_gammaStrengthParameter(new QParameter(QStringLiteral("gammaStrength"), 0.0f))
    , m_textureParameter(new QParameter(QStringLiteral("skyboxTexture"), m_skyboxTexture))
    , m_posXImage(new QTextureImage())
    , m_posYImage(new QTextureImage())
    , m_posZImage(new QTextureImage())
    , m_negXImage(new QTextureImage())
    , m_negYImage(new QTextureImage())
    , m_negZImage(new QTextureImage())
    , m_extension(QStringLiteral(".png"))
    , m_hasPendingReloadTextureCall(false)
{
    m_loadedTexture->setGenerateMipMaps(false);
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/defaults/qskyboxentity.cpp, line 67, as _ZN10Qt3DExtras20QSkyboxEntityPrivate4initEv
namespace Qt3DExtras {
using namespace Qt3DCore;
using namespace Qt3DRender;
inline void QSkyboxEntityPrivate::init()
{
    m_gl3Shader->setVertexShaderCode(QShaderProgram::loadSource(QUrl(QStringLiteral("qrc:/shaders/gl3/skybox.vert"))));
    m_gl3Shader->setFragmentShaderCode(QShaderProgram::loadSource(QUrl(QStringLiteral("qrc:/shaders/gl3/skybox.frag"))));
    m_gl2es2Shader->setVertexShaderCode(QShaderProgram::loadSource(QUrl(QStringLiteral("qrc:/shaders/es2/skybox.vert"))));
    m_gl2es2Shader->setFragmentShaderCode(QShaderProgram::loadSource(QUrl(QStringLiteral("qrc:/shaders/es2/skybox.frag"))));
    m_rhiShader->setVertexShaderCode(QShaderProgram::loadSource(QUrl(QStringLiteral("qrc:/shaders/rhi/skybox.vert"))));
    m_rhiShader->setFragmentShaderCode(QShaderProgram::loadSource(QUrl(QStringLiteral("qrc:/shaders/rhi/skybox.frag"))));

    m_gl3Technique->graphicsApiFilter()->setApi(QGraphicsApiFilter::OpenGL);
    m_gl3Technique->graphicsApiFilter()->setMajorVersion(3);
    m_gl3Technique->graphicsApiFilter()->setMinorVersion(3);
    m_gl3Technique->graphicsApiFilter()->setProfile(QGraphicsApiFilter::CoreProfile);

    m_gl2Technique->graphicsApiFilter()->setApi(QGraphicsApiFilter::OpenGL);
    m_gl2Technique->graphicsApiFilter()->setMajorVersion(2);
    m_gl2Technique->graphicsApiFilter()->setMinorVersion(0);
    m_gl2Technique->graphicsApiFilter()->setProfile(QGraphicsApiFilter::NoProfile);

    m_es2Technique->graphicsApiFilter()->setApi(QGraphicsApiFilter::OpenGLES);
    m_es2Technique->graphicsApiFilter()->setMajorVersion(2);
    m_es2Technique->graphicsApiFilter()->setMinorVersion(0);
    m_es2Technique->graphicsApiFilter()->setProfile(QGraphicsApiFilter::NoProfile);

    m_rhiTechnique->graphicsApiFilter()->setApi(QGraphicsApiFilter::RHI);
    m_rhiTechnique->graphicsApiFilter()->setMajorVersion(1);
    m_rhiTechnique->graphicsApiFilter()->setMinorVersion(0);

    m_filterKey->setParent(m_effect);
    m_filterKey->setName(QStringLiteral("renderingStyle"));
    m_filterKey->setValue(QStringLiteral("forward"));

    m_gl3Technique->addFilterKey(m_filterKey);
    m_gl2Technique->addFilterKey(m_filterKey);
    m_es2Technique->addFilterKey(m_filterKey);
    m_rhiTechnique->addFilterKey(m_filterKey);

    m_gl3RenderPass->setShaderProgram(m_gl3Shader);
    m_gl2RenderPass->setShaderProgram(m_gl2es2Shader);
    m_es2RenderPass->setShaderProgram(m_gl2es2Shader);
    m_rhiRenderPass->setShaderProgram(m_rhiShader);

    QCullFace *cullFront = new QCullFace();
    cullFront->setMode(QCullFace::Front);
    QDepthTest *depthTest = new QDepthTest();
    depthTest->setDepthFunction(QDepthTest::LessOrEqual);
    QSeamlessCubemap *seamlessCubemap = new QSeamlessCubemap();

    m_gl3RenderPass->addRenderState(cullFront);
    m_gl3RenderPass->addRenderState(depthTest);
    m_gl3RenderPass->addRenderState(seamlessCubemap);
    m_gl2RenderPass->addRenderState(cullFront);
    m_gl2RenderPass->addRenderState(depthTest);
    m_es2RenderPass->addRenderState(cullFront);
    m_es2RenderPass->addRenderState(depthTest);
    m_rhiRenderPass->addRenderState(cullFront);
    m_rhiRenderPass->addRenderState(depthTest);

    m_gl3Technique->addRenderPass(m_gl3RenderPass);
    m_gl2Technique->addRenderPass(m_gl2RenderPass);
    m_es2Technique->addRenderPass(m_es2RenderPass);
    m_rhiTechnique->addRenderPass(m_rhiRenderPass);

    m_effect->addTechnique(m_gl3Technique);
    m_effect->addTechnique(m_gl2Technique);
    m_effect->addTechnique(m_es2Technique);
    m_effect->addTechnique(m_rhiTechnique);

    m_material->setEffect(m_effect);
    m_material->addParameter(m_gammaStrengthParameter);
    m_material->addParameter(m_textureParameter);

    m_mesh->setXYMeshResolution(QSize(2, 2));
    m_mesh->setXZMeshResolution(QSize(2, 2));
    m_mesh->setYZMeshResolution(QSize(2, 2));

    m_posXImage->setFace(QTextureCubeMap::CubeMapPositiveX);
    m_posXImage->setMirrored(false);
    m_posYImage->setFace(QTextureCubeMap::CubeMapPositiveY);
    m_posYImage->setMirrored(false);
    m_posZImage->setFace(QTextureCubeMap::CubeMapPositiveZ);
    m_posZImage->setMirrored(false);
    m_negXImage->setFace(QTextureCubeMap::CubeMapNegativeX);
    m_negXImage->setMirrored(false);
    m_negYImage->setFace(QTextureCubeMap::CubeMapNegativeY);
    m_negYImage->setMirrored(false);
    m_negZImage->setFace(QTextureCubeMap::CubeMapNegativeZ);
    m_negZImage->setMirrored(false);

    m_skyboxTexture->setMagnificationFilter(QTextureCubeMap::Linear);
    m_skyboxTexture->setMinificationFilter(QTextureCubeMap::Linear);
    m_skyboxTexture->setGenerateMipMaps(false);
    m_skyboxTexture->setWrapMode(QTextureWrapMode(QTextureWrapMode::ClampToEdge));

    m_skyboxTexture->addTextureImage(m_posXImage);
    m_skyboxTexture->addTextureImage(m_posYImage);
    m_skyboxTexture->addTextureImage(m_posZImage);
    m_skyboxTexture->addTextureImage(m_negXImage);
    m_skyboxTexture->addTextureImage(m_negYImage);
    m_skyboxTexture->addTextureImage(m_negZImage);

    q_func()->addComponent(m_mesh);
    q_func()->addComponent(m_material);
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/defaults/qskyboxentity.cpp, line 175, as _ZN10Qt3DExtras20QSkyboxEntityPrivate13reloadTextureEv
namespace Qt3DExtras {
using namespace Qt3DCore;
using namespace Qt3DRender;
inline void QSkyboxEntityPrivate::reloadTexture()
{
    if (!m_hasPendingReloadTextureCall) {
        m_hasPendingReloadTextureCall = true;
        QTimer::singleShot(0, [this] {
            if (m_extension == QStringLiteral(".dds")) {
                m_loadedTexture->setSource(QUrl(m_baseName + m_extension));
                m_textureParameter->setValue(QVariant::fromValue(m_loadedTexture));
            } else {
                m_posXImage->setSource(QUrl(m_baseName + QStringLiteral("_posx") + m_extension));
                m_posYImage->setSource(QUrl(m_baseName + QStringLiteral("_posy") + m_extension));
                m_posZImage->setSource(QUrl(m_baseName + QStringLiteral("_posz") + m_extension));
                m_negXImage->setSource(QUrl(m_baseName + QStringLiteral("_negx") + m_extension));
                m_negYImage->setSource(QUrl(m_baseName + QStringLiteral("_negy") + m_extension));
                m_negZImage->setSource(QUrl(m_baseName + QStringLiteral("_negz") + m_extension));
                m_textureParameter->setValue(QVariant::fromValue(m_skyboxTexture));
            }
            m_hasPendingReloadTextureCall = false;
        });
    }
}
}  // namespace Qt3DExtras
//  -----------------------------------------------------------------------

//  Qt3DExtras::QSkyboxEntityPrivate::QSkyboxEntityPrivate()
extern "C" Q_DECL_EXPORT
Qt3DExtras::QSkyboxEntityPrivate *ritual_ZN10Qt3DExtras20QSkyboxEntityPrivateC1Ev() {
  return new Qt3DExtras::QSkyboxEntityPrivate();
}

//  void Qt3DExtras::QSkyboxEntityPrivate::init()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras20QSkyboxEntityPrivate4initEv(
    Qt3DExtras::QSkyboxEntityPrivate *self) {
  self->init();
}

//  void Qt3DExtras::QSkyboxEntityPrivate::reloadTexture()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras20QSkyboxEntityPrivate13reloadTextureEv(
    Qt3DExtras::QSkyboxEntityPrivate *self) {
  self->reloadTexture();
}

//  QSkyboxEntity *Qt3DExtras::QSkyboxEntityPrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DExtras::QSkyboxEntity *ritual_ZN10Qt3DExtras20QSkyboxEntityPrivate6q_funcEv(
    Qt3DExtras::QSkyboxEntityPrivate *self) {
  return self->q_func();
}

//  const QSkyboxEntity *Qt3DExtras::QSkyboxEntityPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Qt3DExtras::QSkyboxEntity *ritual_ZNK10Qt3DExtras20QSkyboxEntityPrivate6q_funcEv(
    const Qt3DExtras::QSkyboxEntityPrivate *self) {
  return self->q_func();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtGui/qvectornd.h>

//  reads the data member Qt3DRender::QEffect *
//      Qt3DExtras::QSkyboxEntityPrivate::m_effect
extern "C" Q_DECL_EXPORT
Qt3DRender::QEffect *ritual_get_10Qt3DExtras20QSkyboxEntityPrivate8m_effect(
    Qt3DExtras::QSkyboxEntityPrivate *self) {
  return self->m_effect;
}

//  writes the data member Qt3DRender::QEffect *
//      Qt3DExtras::QSkyboxEntityPrivate::m_effect
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras20QSkyboxEntityPrivate8m_effect(
    Qt3DExtras::QSkyboxEntityPrivate *self,
    Qt3DRender::QEffect *value) {
  self->m_effect = value;
}

//  reads the data member Qt3DRender::QMaterial *
//      Qt3DExtras::QSkyboxEntityPrivate::m_material
extern "C" Q_DECL_EXPORT
Qt3DRender::QMaterial *ritual_get_10Qt3DExtras20QSkyboxEntityPrivate10m_material(
    Qt3DExtras::QSkyboxEntityPrivate *self) {
  return self->m_material;
}

//  writes the data member Qt3DRender::QMaterial *
//      Qt3DExtras::QSkyboxEntityPrivate::m_material
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras20QSkyboxEntityPrivate10m_material(
    Qt3DExtras::QSkyboxEntityPrivate *self,
    Qt3DRender::QMaterial *value) {
  self->m_material = value;
}

//  reads the data member Qt3DRender::QTextureCubeMap *
//      Qt3DExtras::QSkyboxEntityPrivate::m_skyboxTexture
extern "C" Q_DECL_EXPORT
Qt3DRender::QTextureCubeMap *ritual_get_10Qt3DExtras20QSkyboxEntityPrivate15m_skyboxTexture(
    Qt3DExtras::QSkyboxEntityPrivate *self) {
  return self->m_skyboxTexture;
}

//  writes the data member Qt3DRender::QTextureCubeMap *
//      Qt3DExtras::QSkyboxEntityPrivate::m_skyboxTexture
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras20QSkyboxEntityPrivate15m_skyboxTexture(
    Qt3DExtras::QSkyboxEntityPrivate *self,
    Qt3DRender::QTextureCubeMap *value) {
  self->m_skyboxTexture = value;
}

//  reads the data member Qt3DRender::QTextureLoader *
//      Qt3DExtras::QSkyboxEntityPrivate::m_loadedTexture
extern "C" Q_DECL_EXPORT
Qt3DRender::QTextureLoader *ritual_get_10Qt3DExtras20QSkyboxEntityPrivate15m_loadedTexture(
    Qt3DExtras::QSkyboxEntityPrivate *self) {
  return self->m_loadedTexture;
}

//  writes the data member Qt3DRender::QTextureLoader *
//      Qt3DExtras::QSkyboxEntityPrivate::m_loadedTexture
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras20QSkyboxEntityPrivate15m_loadedTexture(
    Qt3DExtras::QSkyboxEntityPrivate *self,
    Qt3DRender::QTextureLoader *value) {
  self->m_loadedTexture = value;
}

//  reads the data member Qt3DRender::QShaderProgram *
//      Qt3DExtras::QSkyboxEntityPrivate::m_gl3Shader
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderProgram *ritual_get_10Qt3DExtras20QSkyboxEntityPrivate11m_gl3Shader(
    Qt3DExtras::QSkyboxEntityPrivate *self) {
  return self->m_gl3Shader;
}

//  writes the data member Qt3DRender::QShaderProgram *
//      Qt3DExtras::QSkyboxEntityPrivate::m_gl3Shader
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras20QSkyboxEntityPrivate11m_gl3Shader(
    Qt3DExtras::QSkyboxEntityPrivate *self,
    Qt3DRender::QShaderProgram *value) {
  self->m_gl3Shader = value;
}

//  reads the data member Qt3DRender::QShaderProgram *
//      Qt3DExtras::QSkyboxEntityPrivate::m_gl2es2Shader
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderProgram *ritual_get_10Qt3DExtras20QSkyboxEntityPrivate14m_gl2es2Shader(
    Qt3DExtras::QSkyboxEntityPrivate *self) {
  return self->m_gl2es2Shader;
}

//  writes the data member Qt3DRender::QShaderProgram *
//      Qt3DExtras::QSkyboxEntityPrivate::m_gl2es2Shader
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras20QSkyboxEntityPrivate14m_gl2es2Shader(
    Qt3DExtras::QSkyboxEntityPrivate *self,
    Qt3DRender::QShaderProgram *value) {
  self->m_gl2es2Shader = value;
}

//  reads the data member Qt3DRender::QShaderProgram *
//      Qt3DExtras::QSkyboxEntityPrivate::m_rhiShader
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderProgram *ritual_get_10Qt3DExtras20QSkyboxEntityPrivate11m_rhiShader(
    Qt3DExtras::QSkyboxEntityPrivate *self) {
  return self->m_rhiShader;
}

//  writes the data member Qt3DRender::QShaderProgram *
//      Qt3DExtras::QSkyboxEntityPrivate::m_rhiShader
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras20QSkyboxEntityPrivate11m_rhiShader(
    Qt3DExtras::QSkyboxEntityPrivate *self,
    Qt3DRender::QShaderProgram *value) {
  self->m_rhiShader = value;
}

//  reads the data member Qt3DRender::QTechnique *
//      Qt3DExtras::QSkyboxEntityPrivate::m_gl2Technique
extern "C" Q_DECL_EXPORT
Qt3DRender::QTechnique *ritual_get_10Qt3DExtras20QSkyboxEntityPrivate14m_gl2Technique(
    Qt3DExtras::QSkyboxEntityPrivate *self) {
  return self->m_gl2Technique;
}

//  writes the data member Qt3DRender::QTechnique *
//      Qt3DExtras::QSkyboxEntityPrivate::m_gl2Technique
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras20QSkyboxEntityPrivate14m_gl2Technique(
    Qt3DExtras::QSkyboxEntityPrivate *self,
    Qt3DRender::QTechnique *value) {
  self->m_gl2Technique = value;
}

//  reads the data member Qt3DRender::QTechnique *
//      Qt3DExtras::QSkyboxEntityPrivate::m_es2Technique
extern "C" Q_DECL_EXPORT
Qt3DRender::QTechnique *ritual_get_10Qt3DExtras20QSkyboxEntityPrivate14m_es2Technique(
    Qt3DExtras::QSkyboxEntityPrivate *self) {
  return self->m_es2Technique;
}

//  writes the data member Qt3DRender::QTechnique *
//      Qt3DExtras::QSkyboxEntityPrivate::m_es2Technique
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras20QSkyboxEntityPrivate14m_es2Technique(
    Qt3DExtras::QSkyboxEntityPrivate *self,
    Qt3DRender::QTechnique *value) {
  self->m_es2Technique = value;
}

//  reads the data member Qt3DRender::QTechnique *
//      Qt3DExtras::QSkyboxEntityPrivate::m_gl3Technique
extern "C" Q_DECL_EXPORT
Qt3DRender::QTechnique *ritual_get_10Qt3DExtras20QSkyboxEntityPrivate14m_gl3Technique(
    Qt3DExtras::QSkyboxEntityPrivate *self) {
  return self->m_gl3Technique;
}

//  writes the data member Qt3DRender::QTechnique *
//      Qt3DExtras::QSkyboxEntityPrivate::m_gl3Technique
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras20QSkyboxEntityPrivate14m_gl3Technique(
    Qt3DExtras::QSkyboxEntityPrivate *self,
    Qt3DRender::QTechnique *value) {
  self->m_gl3Technique = value;
}

//  reads the data member Qt3DRender::QTechnique *
//      Qt3DExtras::QSkyboxEntityPrivate::m_rhiTechnique
extern "C" Q_DECL_EXPORT
Qt3DRender::QTechnique *ritual_get_10Qt3DExtras20QSkyboxEntityPrivate14m_rhiTechnique(
    Qt3DExtras::QSkyboxEntityPrivate *self) {
  return self->m_rhiTechnique;
}

//  writes the data member Qt3DRender::QTechnique *
//      Qt3DExtras::QSkyboxEntityPrivate::m_rhiTechnique
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras20QSkyboxEntityPrivate14m_rhiTechnique(
    Qt3DExtras::QSkyboxEntityPrivate *self,
    Qt3DRender::QTechnique *value) {
  self->m_rhiTechnique = value;
}

//  reads the data member Qt3DRender::QFilterKey *
//      Qt3DExtras::QSkyboxEntityPrivate::m_filterKey
extern "C" Q_DECL_EXPORT
Qt3DRender::QFilterKey *ritual_get_10Qt3DExtras20QSkyboxEntityPrivate11m_filterKey(
    Qt3DExtras::QSkyboxEntityPrivate *self) {
  return self->m_filterKey;
}

//  writes the data member Qt3DRender::QFilterKey *
//      Qt3DExtras::QSkyboxEntityPrivate::m_filterKey
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras20QSkyboxEntityPrivate11m_filterKey(
    Qt3DExtras::QSkyboxEntityPrivate *self,
    Qt3DRender::QFilterKey *value) {
  self->m_filterKey = value;
}

//  reads the data member Qt3DRender::QRenderPass *
//      Qt3DExtras::QSkyboxEntityPrivate::m_gl2RenderPass
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderPass *ritual_get_10Qt3DExtras20QSkyboxEntityPrivate15m_gl2RenderPass(
    Qt3DExtras::QSkyboxEntityPrivate *self) {
  return self->m_gl2RenderPass;
}

//  writes the data member Qt3DRender::QRenderPass *
//      Qt3DExtras::QSkyboxEntityPrivate::m_gl2RenderPass
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras20QSkyboxEntityPrivate15m_gl2RenderPass(
    Qt3DExtras::QSkyboxEntityPrivate *self,
    Qt3DRender::QRenderPass *value) {
  self->m_gl2RenderPass = value;
}

//  reads the data member Qt3DRender::QRenderPass *
//      Qt3DExtras::QSkyboxEntityPrivate::m_es2RenderPass
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderPass *ritual_get_10Qt3DExtras20QSkyboxEntityPrivate15m_es2RenderPass(
    Qt3DExtras::QSkyboxEntityPrivate *self) {
  return self->m_es2RenderPass;
}

//  writes the data member Qt3DRender::QRenderPass *
//      Qt3DExtras::QSkyboxEntityPrivate::m_es2RenderPass
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras20QSkyboxEntityPrivate15m_es2RenderPass(
    Qt3DExtras::QSkyboxEntityPrivate *self,
    Qt3DRender::QRenderPass *value) {
  self->m_es2RenderPass = value;
}

//  reads the data member Qt3DRender::QRenderPass *
//      Qt3DExtras::QSkyboxEntityPrivate::m_gl3RenderPass
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderPass *ritual_get_10Qt3DExtras20QSkyboxEntityPrivate15m_gl3RenderPass(
    Qt3DExtras::QSkyboxEntityPrivate *self) {
  return self->m_gl3RenderPass;
}

//  writes the data member Qt3DRender::QRenderPass *
//      Qt3DExtras::QSkyboxEntityPrivate::m_gl3RenderPass
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras20QSkyboxEntityPrivate15m_gl3RenderPass(
    Qt3DExtras::QSkyboxEntityPrivate *self,
    Qt3DRender::QRenderPass *value) {
  self->m_gl3RenderPass = value;
}

//  reads the data member Qt3DRender::QRenderPass *
//      Qt3DExtras::QSkyboxEntityPrivate::m_rhiRenderPass
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderPass *ritual_get_10Qt3DExtras20QSkyboxEntityPrivate15m_rhiRenderPass(
    Qt3DExtras::QSkyboxEntityPrivate *self) {
  return self->m_rhiRenderPass;
}

//  writes the data member Qt3DRender::QRenderPass *
//      Qt3DExtras::QSkyboxEntityPrivate::m_rhiRenderPass
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras20QSkyboxEntityPrivate15m_rhiRenderPass(
    Qt3DExtras::QSkyboxEntityPrivate *self,
    Qt3DRender::QRenderPass *value) {
  self->m_rhiRenderPass = value;
}

//  reads the data member QCuboidMesh *
//      Qt3DExtras::QSkyboxEntityPrivate::m_mesh
extern "C" Q_DECL_EXPORT
Qt3DExtras::QCuboidMesh *ritual_get_10Qt3DExtras20QSkyboxEntityPrivate6m_mesh(
    Qt3DExtras::QSkyboxEntityPrivate *self) {
  return self->m_mesh;
}

//  writes the data member QCuboidMesh *
//      Qt3DExtras::QSkyboxEntityPrivate::m_mesh
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras20QSkyboxEntityPrivate6m_mesh(
    Qt3DExtras::QSkyboxEntityPrivate *self,
    Qt3DExtras::QCuboidMesh *value) {
  self->m_mesh = value;
}

//  reads the data member Qt3DRender::QParameter *
//      Qt3DExtras::QSkyboxEntityPrivate::m_gammaStrengthParameter
extern "C" Q_DECL_EXPORT
Qt3DRender::QParameter *ritual_get_10Qt3DExtras20QSkyboxEntityPrivate24m_gammaStrengthParameter(
    Qt3DExtras::QSkyboxEntityPrivate *self) {
  return self->m_gammaStrengthParameter;
}

//  writes the data member Qt3DRender::QParameter *
//      Qt3DExtras::QSkyboxEntityPrivate::m_gammaStrengthParameter
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras20QSkyboxEntityPrivate24m_gammaStrengthParameter(
    Qt3DExtras::QSkyboxEntityPrivate *self,
    Qt3DRender::QParameter *value) {
  self->m_gammaStrengthParameter = value;
}

//  reads the data member Qt3DRender::QParameter *
//      Qt3DExtras::QSkyboxEntityPrivate::m_textureParameter
extern "C" Q_DECL_EXPORT
Qt3DRender::QParameter *ritual_get_10Qt3DExtras20QSkyboxEntityPrivate18m_textureParameter(
    Qt3DExtras::QSkyboxEntityPrivate *self) {
  return self->m_textureParameter;
}

//  writes the data member Qt3DRender::QParameter *
//      Qt3DExtras::QSkyboxEntityPrivate::m_textureParameter
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras20QSkyboxEntityPrivate18m_textureParameter(
    Qt3DExtras::QSkyboxEntityPrivate *self,
    Qt3DRender::QParameter *value) {
  self->m_textureParameter = value;
}

//  reads the data member Qt3DRender::QTextureImage *
//      Qt3DExtras::QSkyboxEntityPrivate::m_posXImage
extern "C" Q_DECL_EXPORT
Qt3DRender::QTextureImage *ritual_get_10Qt3DExtras20QSkyboxEntityPrivate11m_posXImage(
    Qt3DExtras::QSkyboxEntityPrivate *self) {
  return self->m_posXImage;
}

//  writes the data member Qt3DRender::QTextureImage *
//      Qt3DExtras::QSkyboxEntityPrivate::m_posXImage
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras20QSkyboxEntityPrivate11m_posXImage(
    Qt3DExtras::QSkyboxEntityPrivate *self,
    Qt3DRender::QTextureImage *value) {
  self->m_posXImage = value;
}

//  reads the data member Qt3DRender::QTextureImage *
//      Qt3DExtras::QSkyboxEntityPrivate::m_posYImage
extern "C" Q_DECL_EXPORT
Qt3DRender::QTextureImage *ritual_get_10Qt3DExtras20QSkyboxEntityPrivate11m_posYImage(
    Qt3DExtras::QSkyboxEntityPrivate *self) {
  return self->m_posYImage;
}

//  writes the data member Qt3DRender::QTextureImage *
//      Qt3DExtras::QSkyboxEntityPrivate::m_posYImage
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras20QSkyboxEntityPrivate11m_posYImage(
    Qt3DExtras::QSkyboxEntityPrivate *self,
    Qt3DRender::QTextureImage *value) {
  self->m_posYImage = value;
}

//  reads the data member Qt3DRender::QTextureImage *
//      Qt3DExtras::QSkyboxEntityPrivate::m_posZImage
extern "C" Q_DECL_EXPORT
Qt3DRender::QTextureImage *ritual_get_10Qt3DExtras20QSkyboxEntityPrivate11m_posZImage(
    Qt3DExtras::QSkyboxEntityPrivate *self) {
  return self->m_posZImage;
}

//  writes the data member Qt3DRender::QTextureImage *
//      Qt3DExtras::QSkyboxEntityPrivate::m_posZImage
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras20QSkyboxEntityPrivate11m_posZImage(
    Qt3DExtras::QSkyboxEntityPrivate *self,
    Qt3DRender::QTextureImage *value) {
  self->m_posZImage = value;
}

//  reads the data member Qt3DRender::QTextureImage *
//      Qt3DExtras::QSkyboxEntityPrivate::m_negXImage
extern "C" Q_DECL_EXPORT
Qt3DRender::QTextureImage *ritual_get_10Qt3DExtras20QSkyboxEntityPrivate11m_negXImage(
    Qt3DExtras::QSkyboxEntityPrivate *self) {
  return self->m_negXImage;
}

//  writes the data member Qt3DRender::QTextureImage *
//      Qt3DExtras::QSkyboxEntityPrivate::m_negXImage
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras20QSkyboxEntityPrivate11m_negXImage(
    Qt3DExtras::QSkyboxEntityPrivate *self,
    Qt3DRender::QTextureImage *value) {
  self->m_negXImage = value;
}

//  reads the data member Qt3DRender::QTextureImage *
//      Qt3DExtras::QSkyboxEntityPrivate::m_negYImage
extern "C" Q_DECL_EXPORT
Qt3DRender::QTextureImage *ritual_get_10Qt3DExtras20QSkyboxEntityPrivate11m_negYImage(
    Qt3DExtras::QSkyboxEntityPrivate *self) {
  return self->m_negYImage;
}

//  writes the data member Qt3DRender::QTextureImage *
//      Qt3DExtras::QSkyboxEntityPrivate::m_negYImage
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras20QSkyboxEntityPrivate11m_negYImage(
    Qt3DExtras::QSkyboxEntityPrivate *self,
    Qt3DRender::QTextureImage *value) {
  self->m_negYImage = value;
}

//  reads the data member Qt3DRender::QTextureImage *
//      Qt3DExtras::QSkyboxEntityPrivate::m_negZImage
extern "C" Q_DECL_EXPORT
Qt3DRender::QTextureImage *ritual_get_10Qt3DExtras20QSkyboxEntityPrivate11m_negZImage(
    Qt3DExtras::QSkyboxEntityPrivate *self) {
  return self->m_negZImage;
}

//  writes the data member Qt3DRender::QTextureImage *
//      Qt3DExtras::QSkyboxEntityPrivate::m_negZImage
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras20QSkyboxEntityPrivate11m_negZImage(
    Qt3DExtras::QSkyboxEntityPrivate *self,
    Qt3DRender::QTextureImage *value) {
  self->m_negZImage = value;
}

//  reads the data member QString
//      Qt3DExtras::QSkyboxEntityPrivate::m_extension
extern "C" Q_DECL_EXPORT
QString *ritual_get_10Qt3DExtras20QSkyboxEntityPrivate11m_extension(
    Qt3DExtras::QSkyboxEntityPrivate *self) {
  return new QString(self->m_extension);
}

//  writes the data member QString
//      Qt3DExtras::QSkyboxEntityPrivate::m_extension
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras20QSkyboxEntityPrivate11m_extension(
    Qt3DExtras::QSkyboxEntityPrivate *self,
    const QString *value) {
  self->m_extension = *value;
}

//  reads the data member QString
//      Qt3DExtras::QSkyboxEntityPrivate::m_baseName
extern "C" Q_DECL_EXPORT
QString *ritual_get_10Qt3DExtras20QSkyboxEntityPrivate10m_baseName(
    Qt3DExtras::QSkyboxEntityPrivate *self) {
  return new QString(self->m_baseName);
}

//  writes the data member QString
//      Qt3DExtras::QSkyboxEntityPrivate::m_baseName
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras20QSkyboxEntityPrivate10m_baseName(
    Qt3DExtras::QSkyboxEntityPrivate *self,
    const QString *value) {
  self->m_baseName = *value;
}

//  reads the data member QVector3D
//      Qt3DExtras::QSkyboxEntityPrivate::m_position
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_10Qt3DExtras20QSkyboxEntityPrivate10m_position(
    Qt3DExtras::QSkyboxEntityPrivate *self) {
  return &self->m_position;
}

//  writes the data member QVector3D
//      Qt3DExtras::QSkyboxEntityPrivate::m_position
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras20QSkyboxEntityPrivate10m_position(
    Qt3DExtras::QSkyboxEntityPrivate *self,
    const QVector3D *value) {
  self->m_position = *value;
}

//  reads the data member bool
//      Qt3DExtras::QSkyboxEntityPrivate::m_hasPendingReloadTextureCall
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DExtras20QSkyboxEntityPrivate29m_hasPendingReloadTextureCall(
    Qt3DExtras::QSkyboxEntityPrivate *self) {
  return self->m_hasPendingReloadTextureCall;
}

//  writes the data member bool
//      Qt3DExtras::QSkyboxEntityPrivate::m_hasPendingReloadTextureCall
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras20QSkyboxEntityPrivate29m_hasPendingReloadTextureCall(
    Qt3DExtras::QSkyboxEntityPrivate *self,
    bool value) {
  self->m_hasPendingReloadTextureCall = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DExtras::QSkyboxEntityPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DExtras_QSkyboxEntityPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DExtras::QSkyboxEntityPrivate>());
}
