//  Written by hand on 2026-11-25 from
//  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderreflectionmap_p.h,
//  Qt 6.12.0, from Qt's source. Kept as it is when the generator runs
//  again.
//  The struct is not exported by Qt, and has no inline function and no
//  virtual function, so no ritual is written. The header names
//  Q_QUICK3D_PROFILE_ID without including its definition, so the
//  profiler header is included first.
//  Not written: the constructor, withRhiTexturedCubeMap, withRhiCubeMap,
//  renderMips and destroyRhiResources.
//  Edited by hand on 2026-11-30 (the hand fix): the rituals the cute class
//  calls that this file lacked are added at its end, under the heading of
//  that day: written by dev_tooling.RitualGenerator, with its probe compiled
//  as the summon compiles the file, which its probe of every part at once
//  refused.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DUtils/private/qquick3dprofiler_p.h>
#include <QtQuick3DRuntimeRender/private/qssgrenderreflectionmap_p.h>

//  Added by dev_tooling.RitualGenerator on 2026-11-30 (the hand fix
//  of the classes its probe refused): the rituals the cute class
//  calls that this file did not have yet.

#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#include <QtCore/qsize.h>
#include <QtGui/qmatrix4x4.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrenderreflectionprobe_p.h>
#include <QtQuick3DRuntimeRender/private/qssgrenderlayer_p.h>
#include <QtQuick3DRuntimeRender/private/qssglayerrenderdata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtquick3d/src/runtimerender/qssgrenderreflectionmap.cpp, line 13, as local:qssgrenderreflectionmap.cpp:prefilterSampleCount
const int prefilterSampleCount = 16;

//  from ../qtquick3d/src/runtimerender/qssgrenderreflectionmap.cpp, line 298, as local:qssgrenderreflectionmap.cpp:cube
static const float cube[] = {
    -1.0f,-1.0f,-1.0f,  // -X side
    -1.0f,-1.0f, 1.0f,
    -1.0f, 1.0f, 1.0f,
    -1.0f, 1.0f, 1.0f,
    -1.0f, 1.0f,-1.0f,
    -1.0f,-1.0f,-1.0f,

    -1.0f,-1.0f,-1.0f,  // -Z side
    1.0f, 1.0f,-1.0f,
    1.0f,-1.0f,-1.0f,
    -1.0f,-1.0f,-1.0f,
    -1.0f, 1.0f,-1.0f,
    1.0f, 1.0f,-1.0f,

    -1.0f,-1.0f,-1.0f,  // -Y side
    1.0f,-1.0f,-1.0f,
    1.0f,-1.0f, 1.0f,
    -1.0f,-1.0f,-1.0f,
    1.0f,-1.0f, 1.0f,
    -1.0f,-1.0f, 1.0f,

    -1.0f, 1.0f,-1.0f,  // +Y side
    -1.0f, 1.0f, 1.0f,
    1.0f, 1.0f, 1.0f,
    -1.0f, 1.0f,-1.0f,
    1.0f, 1.0f, 1.0f,
    1.0f, 1.0f,-1.0f,

    1.0f, 1.0f,-1.0f,  // +X side
    1.0f, 1.0f, 1.0f,
    1.0f,-1.0f, 1.0f,
    1.0f,-1.0f, 1.0f,
    1.0f,-1.0f,-1.0f,
    1.0f, 1.0f,-1.0f,

    -1.0f, 1.0f, 1.0f,  // +Z side
    -1.0f,-1.0f, 1.0f,
    1.0f, 1.0f, 1.0f,
    -1.0f,-1.0f, 1.0f,
    1.0f,-1.0f, 1.0f,
    1.0f, 1.0f, 1.0f,

    0.0f, 1.0f,  // -X side
    1.0f, 1.0f,
    1.0f, 0.0f,
    1.0f, 0.0f,
    0.0f, 0.0f,
    0.0f, 1.0f,

    1.0f, 1.0f,  // -Z side
    0.0f, 0.0f,
    0.0f, 1.0f,
    1.0f, 1.0f,
    1.0f, 0.0f,
    0.0f, 0.0f,

    1.0f, 0.0f,  // -Y side
    1.0f, 1.0f,
    0.0f, 1.0f,
    1.0f, 0.0f,
    0.0f, 1.0f,
    0.0f, 0.0f,

    1.0f, 0.0f,  // +Y side
    0.0f, 0.0f,
    0.0f, 1.0f,
    1.0f, 0.0f,
    0.0f, 1.0f,
    1.0f, 1.0f,

    1.0f, 0.0f,  // +X side
    0.0f, 0.0f,
    0.0f, 1.0f,
    0.0f, 1.0f,
    1.0f, 1.0f,
    1.0f, 0.0f,

    0.0f, 0.0f,  // +Z side
    0.0f, 1.0f,
    1.0f, 0.0f,
    0.0f, 1.0f,
    1.0f, 1.0f,
    1.0f, 0.0f,
};

//  from ../qtquick3d/src/runtimerender/qssgrenderreflectionmap.cpp, line 384, as local:qssgrenderreflectionmap.cpp:radicalInverseVdC
inline float radicalInverseVdC(uint bits)
{
    bits = (bits << 16u) | (bits >> 16u);
    bits = ((bits & 0x55555555u) << 1u) | ((bits & 0xAAAAAAAAu) >> 1u);
    bits = ((bits & 0x33333333u) << 2u) | ((bits & 0xCCCCCCCCu) >> 2u);
    bits = ((bits & 0x0F0F0F0Fu) << 4u) | ((bits & 0xF0F0F0F0u) >> 4u);
    bits = ((bits & 0x00FF00FFu) << 8u) | ((bits & 0xFF00FF00u) >> 8u);
    return float(bits) * 2.3283064365386963e-10; // / 0x100000000
}

//  from ../qtquick3d/src/runtimerender/qssgrenderreflectionmap.cpp, line 394, as local:qssgrenderreflectionmap.cpp:hammersley
inline QVector2D hammersley(uint i, uint N)
{
    return QVector2D(float(i) / float(N), radicalInverseVdC(i));
}

//  from ../qtquick3d/src/runtimerender/qssgrenderreflectionmap.cpp, line 399, as local:qssgrenderreflectionmap.cpp:importanceSampleGGX
inline QVector3D importanceSampleGGX(QVector2D xi, float roughness)
{
    float a = roughness*roughness;

    float phi = 2.0f * M_PI * xi.x();
    float cosTheta = sqrt((1.0f - xi.y()) / (1.0f + (a*a - 1.0f) * xi.y()));
    float sinTheta = sqrt(1.0f - cosTheta * cosTheta);

    // from spherical coordinates to cartesian coordinates
    return QVector3D(cos(phi) * sinTheta, sin(phi) * sinTheta, cosTheta);
}

//  from ../qtquick3d/src/runtimerender/qssgrenderreflectionmap.cpp, line 411, as local:qssgrenderreflectionmap.cpp:distributionGGX
inline float distributionGGX(float nDotH, float roughness)
{
    float a = roughness * roughness;
    float a2 = a * a;
    float nDotH2 = nDotH * nDotH;

    float nom = a2;
    float denom = nDotH2 * (a2 - 1.0f) + 1.0f;
    denom = M_PI * denom * denom;

    return nom / denom;
}

//  from ../qtquick3d/src/runtimerender/qssgrenderreflectionmap.cpp, line 424, as local:qssgrenderreflectionmap.cpp:fillPrefilterValues
inline void fillPrefilterValues(float roughness, float resolution,
                         QVarLengthArray<QVector4D, prefilterSampleCount> &sampleDirections,
                         float &invTotalWeight, uint &sampleCount)
{
    for (int i = 0; i < prefilterSampleCount * 8; ++i) {
        const QVector2D xi = hammersley(i, prefilterSampleCount);
        const QVector3D half = importanceSampleGGX(xi, roughness);
        QVector3D light = 2.0f * half.z() * half - QVector3D(0, 0, 1);
        light.normalize();
        const float D = distributionGGX(half.z(), roughness);
        const float pdf = D * half.z() / (4.0f * half.z()) + 0.0001f;
        const float saTexel = 4.0f * M_PI / (6.0f * resolution * resolution);
        const float saSample = 1.0f / (float(prefilterSampleCount) * pdf + 0.0001f);
        float mipLevel = roughness == 0.0f ? 0.0f : 0.5f * log2(saSample / saTexel);
        if (light.z() > 0) {
            sampleDirections.append(QVector4D(light, mipLevel));
            invTotalWeight += light.z();
            sampleCount++;
            if (sampleCount >= prefilterSampleCount)
                break;
        }
    }
    invTotalWeight = 1.0f / invTotalWeight;
}

//  from ../qtquick3d/src/runtimerender/qssgrenderreflectionmap.cpp, line 292, as _ZN22QSSGReflectionMapEntryC1Ev
inline QSSGReflectionMapEntry::QSSGReflectionMapEntry()
    : m_probeIndex(std::numeric_limits<quint32>::max())
{
}

//  from ../qtquick3d/src/runtimerender/qssgrenderreflectionmap.cpp, line 590, as _ZN22QSSGReflectionMapEntry22withRhiTexturedCubeMapEjP11QRhiTexture
inline QSSGReflectionMapEntry QSSGReflectionMapEntry::withRhiTexturedCubeMap(quint32 probeIdx, QRhiTexture *prefiltered)
{
    QSSGReflectionMapEntry e;
    e.m_probeIndex = probeIdx;
    e.m_rhiPrefilteredCube = prefiltered;
    return e;
}

//  from ../qtquick3d/src/runtimerender/qssgrenderreflectionmap.cpp, line 598, as _ZN22QSSGReflectionMapEntry14withRhiCubeMapEjP11QRhiTextureS1_P16QRhiRenderBuffer
inline QSSGReflectionMapEntry QSSGReflectionMapEntry::withRhiCubeMap(quint32 probeIdx,
                                                           QRhiTexture *cube,
                                                           QRhiTexture *prefiltered,
                                                           QRhiRenderBuffer *depthStencil)
{
    QSSGReflectionMapEntry e;
    e.m_probeIndex = probeIdx;
    e.m_rhiCube = cube;
    e.m_rhiPrefilteredCube = prefiltered;
    e.m_rhiDepthStencil = depthStencil;
    return e;
}

//  from ../qtquick3d/src/runtimerender/qssgrenderreflectionmap.cpp, line 449, as _ZN22QSSGReflectionMapEntry10renderMipsEP14QSSGRhiContext
inline void QSSGReflectionMapEntry::renderMips(QSSGRhiContext *rhiCtx)
{
    auto *rhi = rhiCtx->rhi();
    auto *cb = rhiCtx->commandBuffer();

    auto *rub = rhi->nextResourceUpdateBatch();
    rub->generateMips(m_rhiCube);
    QRhiBuffer *vertexBuffer = rhi->newBuffer(QRhiBuffer::Immutable, QRhiBuffer::VertexBuffer, sizeof(cube));
    vertexBuffer->create();
    vertexBuffer->deleteLater();
    rub->uploadStaticBuffer(vertexBuffer, cube);
    cb->resourceUpdate(rub);

    const QRhiCommandBuffer::VertexInput vbufBinding(vertexBuffer, 0);

    int ubufElementSize = rhi->ubufAligned(128);

    const int uBufSamplesSize = 16 * prefilterSampleCount + 8;
    int uBufSamplesElementSize = rhi->ubufAligned(uBufSamplesSize);
    int uBufIrradianceElementSize = rhi->ubufAligned(20);

    // Uniform Data
    QMatrix4x4 mvp = rhi->clipSpaceCorrMatrix();
    mvp.perspective(90.0f, 1.0f, 0.1f, 10.0f);

    auto lookAt = [](const QVector3D &eye, const QVector3D &center, const QVector3D &up) {
        QMatrix4x4 viewMatrix;
        viewMatrix.lookAt(eye, center, up);
        return viewMatrix;
    };
    QVarLengthArray<QMatrix4x4, 6> views;
    views.append(lookAt(QVector3D(0.0f, 0.0f, 0.0f), QVector3D(1.0, 0.0, 0.0), QVector3D(0.0f, -1.0f, 0.0f)));
    views.append(lookAt(QVector3D(0.0f, 0.0f, 0.0f), QVector3D(-1.0, 0.0, 0.0), QVector3D(0.0f, -1.0f, 0.0f)));
    if (rhi->isYUpInFramebuffer()) {
        views.append(lookAt(QVector3D(0.0f, 0.0f, 0.0f), QVector3D(0.0, 1.0, 0.0), QVector3D(0.0f, 0.0f, 1.0f)));
        views.append(lookAt(QVector3D(0.0f, 0.0f, 0.0f), QVector3D(0.0, -1.0, 0.0), QVector3D(0.0f, 0.0f, -1.0f)));
    } else {
        views.append(lookAt(QVector3D(0.0f, 0.0f, 0.0f), QVector3D(0.0, -1.0, 0.0), QVector3D(0.0f, 0.0f, -1.0f)));
        views.append(lookAt(QVector3D(0.0f, 0.0f, 0.0f), QVector3D(0.0, 1.0, 0.0), QVector3D(0.0f, 0.0f, 1.0f)));
    }
    views.append(lookAt(QVector3D(0.0f, 0.0f, 0.0f), QVector3D(0.0, 0.0, 1.0), QVector3D(0.0f, -1.0f, 0.0f)));
    views.append(lookAt(QVector3D(0.0f, 0.0f, 0.0f), QVector3D(0.0, 0.0, -1.0), QVector3D(0.0f, -1.0f, 0.0f)));

    rub = rhi->nextResourceUpdateBatch();
    for (const auto face : QSSGRenderTextureCubeFaces) {
        rub->updateDynamicBuffer(m_prefilterVertBuffer, quint8(face) * ubufElementSize, 64, mvp.constData());
        rub->updateDynamicBuffer(m_prefilterVertBuffer, quint8(face) * ubufElementSize + 64, 64, views[quint8(face)].constData());
    }

    const QSize mapSize = m_rhiCube->pixelSize();

    int mipmapCount = rhi->mipLevelsForSize(mapSize);
    mipmapCount = qMin(mipmapCount, 6);

    const float resolution = mapSize.width();
    QVarLengthArray<QVector4D, prefilterSampleCount> sampleDirections;

    // set the samples uniform buffer data
    for (int mipLevel = 0; mipLevel < mipmapCount - 1; ++mipLevel) {
        Q_ASSERT(mipmapCount - 2);
        const float roughness = float(mipLevel) / float(mipmapCount - 2);
        float invTotalWeight = 0.0f;
        uint sampleCount = 0;

        sampleDirections.clear();
        fillPrefilterValues(roughness, resolution, sampleDirections, invTotalWeight, sampleCount);

        rub->updateDynamicBuffer(m_prefilterFragBuffer, mipLevel * uBufSamplesElementSize, 16 * prefilterSampleCount, sampleDirections.constData());
        rub->updateDynamicBuffer(m_prefilterFragBuffer, mipLevel * uBufSamplesElementSize + 16 * prefilterSampleCount, 4, &invTotalWeight);
        rub->updateDynamicBuffer(m_prefilterFragBuffer, mipLevel * uBufSamplesElementSize + 16 * prefilterSampleCount + 4, 4, &sampleCount);
    }
    {
        const float roughness = 0.0f; // doesn't matter for irradiance
        const float lodBias = 0.0f;
        const int distribution = 0;
        const int sampleCount = resolution / 4;

        rub->updateDynamicBuffer(m_irradianceFragBuffer, 0, 4, &roughness);
        rub->updateDynamicBuffer(m_irradianceFragBuffer, 4, 4, &resolution);
        rub->updateDynamicBuffer(m_irradianceFragBuffer, 4 + 4, 4, &lodBias);
        rub->updateDynamicBuffer(m_irradianceFragBuffer, 4 + 4 + 4, 4, &sampleCount);
        rub->updateDynamicBuffer(m_irradianceFragBuffer, 4 + 4 + 4 + 4, 4, &distribution);
    }

    cb->resourceUpdate(rub);

    // Render
    for (int mipLevel = 0; mipLevel < mipmapCount; ++mipLevel) {
        if (mipLevel > 0 && m_timeSlicing == QSSGRenderReflectionProbe::ReflectionTimeSlicing::AllFacesAtOnce)
            mipLevel = m_timeSliceFrame;

        for (auto face : QSSGRenderTextureCubeFaces) {
            if (m_timeSlicing == QSSGRenderReflectionProbe::ReflectionTimeSlicing::IndividualFaces)
                face = m_timeSliceFace;

            cb->beginPass(m_rhiPrefilterRenderTargetsMap[mipLevel][quint8(face)], QColor(0, 0, 0, 1), { 1.0f, 0 }, nullptr, rhiCtx->commonPassFlags());
            QSSGRHICTX_STAT(rhiCtx, beginRenderPass(m_rhiPrefilterRenderTargetsMap[mipLevel][quint8(face)]));
            Q_QUICK3D_PROFILE_START(QQuick3DProfiler::Quick3DRenderPass);
            if (mipLevel < mipmapCount - 1) {
                // Specular pre-filtered Cube Map levels
                cb->setGraphicsPipeline(m_prefilterPipeline);
                cb->setVertexInput(0, 1, &vbufBinding);
                cb->setViewport(QRhiViewport(0, 0, m_prefilterMipLevelSizes[mipLevel].width(), m_prefilterMipLevelSizes[mipLevel].height()));
                QVector<QPair<int, quint32>> dynamicOffsets = {
                    { 0, quint32(ubufElementSize * quint8(face)) },
                    { 2, quint32(uBufSamplesElementSize * mipLevel) }
                };
                cb->setShaderResources(m_prefilterSrb, 2, dynamicOffsets.constData());
            } else {
                // Diffuse Irradiance
                cb->setGraphicsPipeline(m_irradiancePipeline);
                cb->setVertexInput(0, 1, &vbufBinding);
                cb->setViewport(QRhiViewport(0, 0, m_prefilterMipLevelSizes[mipLevel].width(), m_prefilterMipLevelSizes[mipLevel].height()));
                QVector<QPair<int, quint32>> dynamicOffsets = {
                    { 0, quint32(ubufElementSize * quint8(face)) },
                    { 2, quint32(uBufIrradianceElementSize) }
                };
                cb->setShaderResources(m_irradianceSrb, 1, dynamicOffsets.constData());
            }
            Q_QUICK3D_PROFILE_START(QQuick3DProfiler::Quick3DRenderCall);
            cb->draw(36);
            QSSGRHICTX_STAT(rhiCtx, draw(36, 1));
            Q_QUICK3D_PROFILE_END_WITH_ID(QQuick3DProfiler::Quick3DRenderCall, 36llu | (1llu << 32), profilingId);
            cb->endPass();
            QSSGRHICTX_STAT(rhiCtx, endRenderPass());
            Q_QUICK3D_PROFILE_END_WITH_STRING(QQuick3DProfiler::Quick3DRenderPass, 0, QSSG_RENDERPASS_NAME("reflection_map", mipLevel, face));

            if (m_timeSlicing == QSSGRenderReflectionProbe::ReflectionTimeSlicing::IndividualFaces)
                break;
        }

        if (mipLevel > 0 && m_timeSlicing == QSSGRenderReflectionProbe::ReflectionTimeSlicing::AllFacesAtOnce) {
            m_timeSliceFrame++;
            if (m_timeSliceFrame >= mipmapCount)
                m_timeSliceFrame = 1;
            break;
        }
    }
    cb->debugMarkEnd();
}

//  from ../qtquick3d/src/runtimerender/qssgrenderreflectionmap.cpp, line 611, as _ZN22QSSGReflectionMapEntry19destroyRhiResourcesEv
inline void QSSGReflectionMapEntry::destroyRhiResources()
{
    delete m_rhiCube;
    m_rhiCube = nullptr;
    // Without depth stencil the prefiltered cubemap is assumed to be not owned here and shouldn't be deleted
    if (m_rhiDepthStencil)
        delete m_rhiPrefilteredCube;
    m_rhiPrefilteredCube = nullptr;
    delete m_rhiDepthStencil;
    m_rhiDepthStencil = nullptr;

    qDeleteAll(m_rhiRenderTargets);
    m_rhiRenderTargets.clear();
    delete m_rhiRenderPassDesc;
    m_rhiRenderPassDesc = nullptr;

    delete m_prefilterPipeline;
    m_prefilterPipeline = nullptr;
    delete m_irradiancePipeline;
    m_irradiancePipeline = nullptr;
    delete m_prefilterSrb;
    m_prefilterSrb = nullptr;
    delete m_irradianceSrb;
    m_irradianceSrb = nullptr;
    delete m_prefilterVertBuffer;
    m_prefilterVertBuffer = nullptr;
    delete m_prefilterFragBuffer;
    m_prefilterFragBuffer = nullptr;
    delete m_irradianceFragBuffer;
    m_irradianceFragBuffer = nullptr;
    delete m_rhiPrefilterRenderPassDesc;
    m_rhiPrefilterRenderPassDesc = nullptr;
    for (const auto &e : std::as_const(m_rhiPrefilterRenderTargetsMap))
        qDeleteAll(e);
    m_rhiPrefilterRenderTargetsMap.clear();
    m_prefilterMipLevelSizes.clear();
}

//  -----------------------------------------------------------------------

//  QSSGReflectionMapEntry::QSSGReflectionMapEntry()
extern "C" Q_DECL_EXPORT
QSSGReflectionMapEntry *ritual_ZN22QSSGReflectionMapEntryC1Ev() {
  return new QSSGReflectionMapEntry();
}

//  QSSGReflectionMapEntry
//      QSSGReflectionMapEntry::withRhiTexturedCubeMap(quint32 probeIdx,
//      QRhiTexture *preFiltered)
extern "C" Q_DECL_EXPORT
QSSGReflectionMapEntry *ritual_ZN22QSSGReflectionMapEntry22withRhiTexturedCubeMapEjP11QRhiTexture(
    quint32 probeIdx,
    QRhiTexture *preFiltered) {
  return new QSSGReflectionMapEntry(
      QSSGReflectionMapEntry::withRhiTexturedCubeMap(
          probeIdx,
          preFiltered));
}

//  QSSGReflectionMapEntry QSSGReflectionMapEntry::withRhiCubeMap(quint32
//      probeIdx, QRhiTexture *cube, QRhiTexture *prefiltered,
//      QRhiRenderBuffer *depthStencil)
extern "C" Q_DECL_EXPORT
QSSGReflectionMapEntry *ritual_ZN22QSSGReflectionMapEntry14withRhiCubeMapEjP11QRhiTextureS1_P16QRhiRenderBuffer(
    quint32 probeIdx,
    QRhiTexture *cube,
    QRhiTexture *prefiltered,
    QRhiRenderBuffer *depthStencil) {
  return new QSSGReflectionMapEntry(
      QSSGReflectionMapEntry::withRhiCubeMap(
          probeIdx,
          cube,
          prefiltered,
          depthStencil));
}

//  void QSSGReflectionMapEntry::renderMips(QSSGRhiContext *rhiCtx)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QSSGReflectionMapEntry10renderMipsEP14QSSGRhiContext(
    QSSGReflectionMapEntry *self,
    QSSGRhiContext *rhiCtx) {
  self->renderMips(rhiCtx);
}

//  void QSSGReflectionMapEntry::destroyRhiResources()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QSSGReflectionMapEntry19destroyRhiResourcesEv(
    QSSGReflectionMapEntry *self) {
  self->destroyRhiResources();
}

//  QSSGReflectionMapEntry::QSSGReflectionMapEntry(const
//      QSSGReflectionMapEntry &other)
extern "C" Q_DECL_EXPORT
QSSGReflectionMapEntry *ritual_ZN22QSSGReflectionMapEntryC1ERKS_(
    const QSSGReflectionMapEntry *other) {
  return new QSSGReflectionMapEntry(*other);
}

//  QSSGReflectionMapEntry::~QSSGReflectionMapEntry()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QSSGReflectionMapEntryD1Ev(QSSGReflectionMapEntry *self) {
  delete self;
}

//  reads the data member quint32 QSSGReflectionMapEntry::m_probeIndex
extern "C" Q_DECL_EXPORT
quint32 ritual_get_22QSSGReflectionMapEntry12m_probeIndex(
    QSSGReflectionMapEntry *self) {
  return self->m_probeIndex;
}

//  writes the data member quint32 QSSGReflectionMapEntry::m_probeIndex
extern "C" Q_DECL_EXPORT
void ritual_set_22QSSGReflectionMapEntry12m_probeIndex(
    QSSGReflectionMapEntry *self,
    quint32 value) {
  self->m_probeIndex = value;
}

//  reads the data member QRhiTexture * QSSGReflectionMapEntry::m_rhiCube
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_get_22QSSGReflectionMapEntry9m_rhiCube(
    QSSGReflectionMapEntry *self) {
  return self->m_rhiCube;
}

//  writes the data member QRhiTexture * QSSGReflectionMapEntry::m_rhiCube
extern "C" Q_DECL_EXPORT
void ritual_set_22QSSGReflectionMapEntry9m_rhiCube(
    QSSGReflectionMapEntry *self,
    QRhiTexture *value) {
  self->m_rhiCube = value;
}

//  reads the data member QRhiTexture *
//      QSSGReflectionMapEntry::m_rhiPrefilteredCube
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_get_22QSSGReflectionMapEntry20m_rhiPrefilteredCube(
    QSSGReflectionMapEntry *self) {
  return self->m_rhiPrefilteredCube;
}

//  writes the data member QRhiTexture *
//      QSSGReflectionMapEntry::m_rhiPrefilteredCube
extern "C" Q_DECL_EXPORT
void ritual_set_22QSSGReflectionMapEntry20m_rhiPrefilteredCube(
    QSSGReflectionMapEntry *self,
    QRhiTexture *value) {
  self->m_rhiPrefilteredCube = value;
}

//  reads the data member QRhiRenderBuffer *
//      QSSGReflectionMapEntry::m_rhiDepthStencil
extern "C" Q_DECL_EXPORT
QRhiRenderBuffer *ritual_get_22QSSGReflectionMapEntry17m_rhiDepthStencil(
    QSSGReflectionMapEntry *self) {
  return self->m_rhiDepthStencil;
}

//  writes the data member QRhiRenderBuffer *
//      QSSGReflectionMapEntry::m_rhiDepthStencil
extern "C" Q_DECL_EXPORT
void ritual_set_22QSSGReflectionMapEntry17m_rhiDepthStencil(
    QSSGReflectionMapEntry *self,
    QRhiRenderBuffer *value) {
  self->m_rhiDepthStencil = value;
}

//  reads the data member QRhiRenderPassDescriptor *
//      QSSGReflectionMapEntry::m_rhiRenderPassDesc
extern "C" Q_DECL_EXPORT
QRhiRenderPassDescriptor *ritual_get_22QSSGReflectionMapEntry19m_rhiRenderPassDesc(
    QSSGReflectionMapEntry *self) {
  return self->m_rhiRenderPassDesc;
}

//  writes the data member QRhiRenderPassDescriptor *
//      QSSGReflectionMapEntry::m_rhiRenderPassDesc
extern "C" Q_DECL_EXPORT
void ritual_set_22QSSGReflectionMapEntry19m_rhiRenderPassDesc(
    QSSGReflectionMapEntry *self,
    QRhiRenderPassDescriptor *value) {
  self->m_rhiRenderPassDesc = value;
}

//  reads the data member QRhiGraphicsPipeline *
//      QSSGReflectionMapEntry::m_prefilterPipeline
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline *ritual_get_22QSSGReflectionMapEntry19m_prefilterPipeline(
    QSSGReflectionMapEntry *self) {
  return self->m_prefilterPipeline;
}

//  writes the data member QRhiGraphicsPipeline *
//      QSSGReflectionMapEntry::m_prefilterPipeline
extern "C" Q_DECL_EXPORT
void ritual_set_22QSSGReflectionMapEntry19m_prefilterPipeline(
    QSSGReflectionMapEntry *self,
    QRhiGraphicsPipeline *value) {
  self->m_prefilterPipeline = value;
}

//  reads the data member QRhiGraphicsPipeline *
//      QSSGReflectionMapEntry::m_irradiancePipeline
extern "C" Q_DECL_EXPORT
QRhiGraphicsPipeline *ritual_get_22QSSGReflectionMapEntry20m_irradiancePipeline(
    QSSGReflectionMapEntry *self) {
  return self->m_irradiancePipeline;
}

//  writes the data member QRhiGraphicsPipeline *
//      QSSGReflectionMapEntry::m_irradiancePipeline
extern "C" Q_DECL_EXPORT
void ritual_set_22QSSGReflectionMapEntry20m_irradiancePipeline(
    QSSGReflectionMapEntry *self,
    QRhiGraphicsPipeline *value) {
  self->m_irradiancePipeline = value;
}

//  reads the data member QRhiShaderResourceBindings *
//      QSSGReflectionMapEntry::m_prefilterSrb
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBindings *ritual_get_22QSSGReflectionMapEntry14m_prefilterSrb(
    QSSGReflectionMapEntry *self) {
  return self->m_prefilterSrb;
}

//  writes the data member QRhiShaderResourceBindings *
//      QSSGReflectionMapEntry::m_prefilterSrb
extern "C" Q_DECL_EXPORT
void ritual_set_22QSSGReflectionMapEntry14m_prefilterSrb(
    QSSGReflectionMapEntry *self,
    QRhiShaderResourceBindings *value) {
  self->m_prefilterSrb = value;
}

//  reads the data member QRhiShaderResourceBindings *
//      QSSGReflectionMapEntry::m_irradianceSrb
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBindings *ritual_get_22QSSGReflectionMapEntry15m_irradianceSrb(
    QSSGReflectionMapEntry *self) {
  return self->m_irradianceSrb;
}

//  writes the data member QRhiShaderResourceBindings *
//      QSSGReflectionMapEntry::m_irradianceSrb
extern "C" Q_DECL_EXPORT
void ritual_set_22QSSGReflectionMapEntry15m_irradianceSrb(
    QSSGReflectionMapEntry *self,
    QRhiShaderResourceBindings *value) {
  self->m_irradianceSrb = value;
}

//  reads the data member QRhiBuffer *
//      QSSGReflectionMapEntry::m_prefilterVertBuffer
extern "C" Q_DECL_EXPORT
QRhiBuffer *ritual_get_22QSSGReflectionMapEntry21m_prefilterVertBuffer(
    QSSGReflectionMapEntry *self) {
  return self->m_prefilterVertBuffer;
}

//  writes the data member QRhiBuffer *
//      QSSGReflectionMapEntry::m_prefilterVertBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_22QSSGReflectionMapEntry21m_prefilterVertBuffer(
    QSSGReflectionMapEntry *self,
    QRhiBuffer *value) {
  self->m_prefilterVertBuffer = value;
}

//  reads the data member QRhiBuffer *
//      QSSGReflectionMapEntry::m_prefilterFragBuffer
extern "C" Q_DECL_EXPORT
QRhiBuffer *ritual_get_22QSSGReflectionMapEntry21m_prefilterFragBuffer(
    QSSGReflectionMapEntry *self) {
  return self->m_prefilterFragBuffer;
}

//  writes the data member QRhiBuffer *
//      QSSGReflectionMapEntry::m_prefilterFragBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_22QSSGReflectionMapEntry21m_prefilterFragBuffer(
    QSSGReflectionMapEntry *self,
    QRhiBuffer *value) {
  self->m_prefilterFragBuffer = value;
}

//  reads the data member QRhiBuffer *
//      QSSGReflectionMapEntry::m_irradianceFragBuffer
extern "C" Q_DECL_EXPORT
QRhiBuffer *ritual_get_22QSSGReflectionMapEntry22m_irradianceFragBuffer(
    QSSGReflectionMapEntry *self) {
  return self->m_irradianceFragBuffer;
}

//  writes the data member QRhiBuffer *
//      QSSGReflectionMapEntry::m_irradianceFragBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_22QSSGReflectionMapEntry22m_irradianceFragBuffer(
    QSSGReflectionMapEntry *self,
    QRhiBuffer *value) {
  self->m_irradianceFragBuffer = value;
}

//  reads the data member QRhiRenderPassDescriptor *
//      QSSGReflectionMapEntry::m_rhiPrefilterRenderPassDesc
extern "C" Q_DECL_EXPORT
QRhiRenderPassDescriptor *ritual_get_22QSSGReflectionMapEntry28m_rhiPrefilterRenderPassDesc(
    QSSGReflectionMapEntry *self) {
  return self->m_rhiPrefilterRenderPassDesc;
}

//  writes the data member QRhiRenderPassDescriptor *
//      QSSGReflectionMapEntry::m_rhiPrefilterRenderPassDesc
extern "C" Q_DECL_EXPORT
void ritual_set_22QSSGReflectionMapEntry28m_rhiPrefilterRenderPassDesc(
    QSSGReflectionMapEntry *self,
    QRhiRenderPassDescriptor *value) {
  self->m_rhiPrefilterRenderPassDesc = value;
}

//  reads the data member QMap<int, QSize>
//      QSSGReflectionMapEntry::m_prefilterMipLevelSizes
extern "C" Q_DECL_EXPORT
QMap<int, QSize> *ritual_get_22QSSGReflectionMapEntry24m_prefilterMipLevelSizes(
    QSSGReflectionMapEntry *self) {
  return &self->m_prefilterMipLevelSizes;
}

//  writes the data member QMap<int, QSize>
//      QSSGReflectionMapEntry::m_prefilterMipLevelSizes
extern "C" Q_DECL_EXPORT
void ritual_set_22QSSGReflectionMapEntry24m_prefilterMipLevelSizes(
    QSSGReflectionMapEntry *self,
    const QMap<int, QSize> *value) {
  self->m_prefilterMipLevelSizes = *value;
}

//  reads the data member QMatrix4x4 QSSGReflectionMapEntry::m_viewProjection
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_get_22QSSGReflectionMapEntry16m_viewProjection(
    QSSGReflectionMapEntry *self) {
  return &self->m_viewProjection;
}

//  writes the data member QMatrix4x4
//      QSSGReflectionMapEntry::m_viewProjection
extern "C" Q_DECL_EXPORT
void ritual_set_22QSSGReflectionMapEntry16m_viewProjection(
    QSSGReflectionMapEntry *self,
    const QMatrix4x4 *value) {
  self->m_viewProjection = *value;
}

//  reads the data member bool QSSGReflectionMapEntry::m_needsRender
extern "C" Q_DECL_EXPORT
bool ritual_get_22QSSGReflectionMapEntry13m_needsRender(
    QSSGReflectionMapEntry *self) {
  return self->m_needsRender;
}

//  writes the data member bool QSSGReflectionMapEntry::m_needsRender
extern "C" Q_DECL_EXPORT
void ritual_set_22QSSGReflectionMapEntry13m_needsRender(
    QSSGReflectionMapEntry *self,
    bool value) {
  self->m_needsRender = value;
}

//  reads the data member bool QSSGReflectionMapEntry::m_rendered
extern "C" Q_DECL_EXPORT
bool ritual_get_22QSSGReflectionMapEntry10m_rendered(
    QSSGReflectionMapEntry *self) {
  return self->m_rendered;
}

//  writes the data member bool QSSGReflectionMapEntry::m_rendered
extern "C" Q_DECL_EXPORT
void ritual_set_22QSSGReflectionMapEntry10m_rendered(
    QSSGReflectionMapEntry *self,
    bool value) {
  self->m_rendered = value;
}

//  reads the data member QSSGRenderReflectionProbe::ReflectionTimeSlicing
//      QSSGReflectionMapEntry::m_timeSlicing
extern "C" Q_DECL_EXPORT
QSSGRenderReflectionProbe::ReflectionTimeSlicing ritual_get_22QSSGReflectionMapEntry13m_timeSlicing(
    QSSGReflectionMapEntry *self) {
  return self->m_timeSlicing;
}

//  writes the data member QSSGRenderReflectionProbe::ReflectionTimeSlicing
//      QSSGReflectionMapEntry::m_timeSlicing
extern "C" Q_DECL_EXPORT
void ritual_set_22QSSGReflectionMapEntry13m_timeSlicing(
    QSSGReflectionMapEntry *self,
    QSSGRenderReflectionProbe::ReflectionTimeSlicing value) {
  self->m_timeSlicing = value;
}

//  reads the data member int QSSGReflectionMapEntry::m_timeSliceFrame
extern "C" Q_DECL_EXPORT
int ritual_get_22QSSGReflectionMapEntry16m_timeSliceFrame(
    QSSGReflectionMapEntry *self) {
  return self->m_timeSliceFrame;
}

//  writes the data member int QSSGReflectionMapEntry::m_timeSliceFrame
extern "C" Q_DECL_EXPORT
void ritual_set_22QSSGReflectionMapEntry16m_timeSliceFrame(
    QSSGReflectionMapEntry *self,
    int value) {
  self->m_timeSliceFrame = value;
}

//  reads the data member int QSSGReflectionMapEntry::profilingId
extern "C" Q_DECL_EXPORT
int ritual_get_22QSSGReflectionMapEntry11profilingId(
    QSSGReflectionMapEntry *self) {
  return self->profilingId;
}

//  writes the data member int QSSGReflectionMapEntry::profilingId
extern "C" Q_DECL_EXPORT
void ritual_set_22QSSGReflectionMapEntry11profilingId(
    QSSGReflectionMapEntry *self,
    int value) {
  self->profilingId = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  reads the data member QSSGRenderTextureCubeFace
//      QSSGReflectionMapEntry::m_timeSliceFace
extern "C" Q_DECL_EXPORT
QSSGRenderTextureCubeFace ritual_get_22QSSGReflectionMapEntry15m_timeSliceFace(
    QSSGReflectionMapEntry *self) {
  return self->m_timeSliceFace;
}

//  writes the data member QSSGRenderTextureCubeFace
//      QSSGReflectionMapEntry::m_timeSliceFace
extern "C" Q_DECL_EXPORT
void ritual_set_22QSSGReflectionMapEntry15m_timeSliceFace(
    QSSGReflectionMapEntry *self,
    QSSGRenderTextureCubeFace value) {
  self->m_timeSliceFace = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGReflectionMapEntry, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGReflectionMapEntry() {
  return new QMetaType(QMetaType::fromType<QSSGReflectionMapEntry>());
}
