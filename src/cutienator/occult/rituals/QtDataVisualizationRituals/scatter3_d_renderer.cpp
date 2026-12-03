//  Written by dev_tooling.RitualGenerator from the records of QtDataVisualiz
//  ation/6.12.0/QtDataVisualization/private/scatter3drenderer_p.h, Qt
//  6.12.0. Edited by hand on 2026-11-25: added by hand, rituals for
//  functions the generator leaves out: 1. Kept as it is when the generator
//  runs again.
#include <QtDataVisualization/6.12.0/QtDataVisualization/private/datavisualizationglobal_p.h>
#include <QtDataVisualization/QtDataVisualization>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDataVisualization/6.12.0/QtDataVisualization/private/scatter3drenderer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtDataVisualization/qabstract3dseries.h>
#include <QtGui/qvectornd.h>
#include <QtGui/qmatrix4x4.h>
#include <QtDataVisualization/qscatterdataitem.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDataVisualization/private/abstract3drenderer_p.h>
#include <QtDataVisualization/private/texturehelper_p.h>
#include <QtDataVisualization/private/q3dcamera_p.h>
#include <QtDataVisualization/private/q3dtheme_p.h>
#include <QtDataVisualization/private/qvalue3daxisformatter_p.h>
#include <QtDataVisualization/private/shaderhelper_p.h>
#include <QtDataVisualization/private/qcustom3ditem_p.h>
#include <QtDataVisualization/private/qcustom3dlabel_p.h>
#include <QtDataVisualization/private/qcustom3dvolume_p.h>
#include <QtDataVisualization/private/scatter3drenderer_p.h>
#include <QtCore/qmath.h>
#include <QtGui/QOffscreenSurface>
#include <QtCore/QThread>
#include <QtDataVisualization/private/shaderhelper_p.h>
#include <QtOpenGL/QOpenGLShader>
#include <QtDataVisualization/private/texturehelper_p.h>
#include <QtDataVisualization/private/utils_p.h>
#include <QtGui/QImage>
#include <QtGui/QPainter>
#include <QtCore/QTime>
#include <QtDataVisualization/private/axisrendercache_p.h>
#include <QtGui/QFontMetrics>
#include <QtDataVisualization/private/customrenderitem_p.h>
#include <QtDataVisualization/private/scatter3drenderer_p.h>
#include <QtDataVisualization/private/q3dcamera_p.h>
#include <QtDataVisualization/private/shaderhelper_p.h>
#include <QtDataVisualization/private/texturehelper_p.h>
#include <QtDataVisualization/private/utils_p.h>
#include <QtDataVisualization/private/scatterseriesrendercache_p.h>
#include <QtDataVisualization/private/scatterobjectbufferhelper_p.h>
#include <QtDataVisualization/private/scatterpointbufferhelper_p.h>
#include <QtGui/qquaternion.h>
#include <QtCore/qmath.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdatavis3d/src/datavisualization/engine/abstract3drenderer.cpp, line 760, as _ZN18Abstract3DRenderer10cleanCacheEP17SeriesRenderCache
inline void Abstract3DRenderer::cleanCache(SeriesRenderCache *cache)
{
    m_renderCacheList.remove(cache->series());
    cache->cleanup(m_textureHelper);
    delete cache;
}

//  from ../qtdatavis3d/src/datavisualization/engine/abstract3drenderer.cpp, line 518, as _ZN18Abstract3DRenderer11updatePolarEb
inline void Abstract3DRenderer::updatePolar(bool enable)
{
    m_polarGraph = enable;
    for (auto cache: m_renderCacheList)
        cache->setDataDirty(true);
}

//  from ../qtdatavis3d/src/datavisualization/engine/abstract3drenderer.cpp, line 336, as _ZN18Abstract3DRenderer11updateThemeEP8Q3DTheme
inline void Abstract3DRenderer::updateTheme(Q3DTheme *theme)
{
    // Synchronize the controller theme with renderer
    bool updateDrawer = theme->d_ptr->sync(*m_cachedTheme->d_ptr);

    if (updateDrawer)
        m_drawer->setTheme(m_cachedTheme);
}

//  from ../qtdatavis3d/src/datavisualization/engine/abstract3drenderer.cpp, line 542, as _ZN18Abstract3DRenderer12handleResizeEv
inline void Abstract3DRenderer::handleResize()
{
    if (m_primarySubViewport.width() == 0 || m_primarySubViewport.height() == 0)
        return;

    // Recalculate zoom
    calculateZoomLevel();

    // Re-init selection buffer
    initSelectionBuffer();

    // Re-init depth buffer
    updateDepthBuffer();

    initCursorPositionBuffer();
}

//  from ../qtdatavis3d/src/datavisualization/engine/abstract3drenderer.cpp, line 1129, as _ZN18Abstract3DRenderer13addCustomItemEP13QCustom3DItem
inline CustomRenderItem *Abstract3DRenderer::addCustomItem(QCustom3DItem *item)
{
    CustomRenderItem *newItem = new CustomRenderItem();
    newItem->setRenderer(this);
    newItem->setItemPointer(item); // Store pointer for render item updates
    if (!newItem->setMesh(item->meshFile())) {
        delete newItem;
        return nullptr;
    }
    newItem->setOrigPosition(item->position());
    newItem->setOrigScaling(item->scaling());
    newItem->setScalingAbsolute(item->isScalingAbsolute());
    newItem->setPositionAbsolute(item->isPositionAbsolute());
    QImage textureImage = item->d_ptr->textureImage();
    bool facingCamera = false;
    GLuint texture = 0;
    if (item->d_ptr->m_isLabelItem) {
        QCustom3DLabel *labelItem = static_cast<QCustom3DLabel *>(item);
        newItem->setLabelItem(true);
        float pointSize = labelItem->font().pointSizeF();
        // Check do we have custom visuals or need to use theme
        if (!labelItem->dptr()->m_customVisuals) {
            // Recreate texture using theme
            labelItem->dptr()->createTextureImage(m_cachedTheme->labelBackgroundColor(),
                                                  m_cachedTheme->labelTextColor(),
                                                  m_cachedTheme->isLabelBackgroundEnabled(),
                                                  m_cachedTheme->isLabelBorderEnabled());
            pointSize = m_cachedTheme->font().pointSizeF();
            textureImage = item->d_ptr->textureImage();
        }
        // Calculate scaling based on text (texture size), font size and asked scaling
        float scaledFontSize = (0.05f + pointSize / 500.0f) / float(textureImage.height());
        QVector3D scaling = newItem->origScaling();
        scaling.setX(scaling.x() * textureImage.width() * scaledFontSize);
        scaling.setY(scaling.y() * textureImage.height() * scaledFontSize);
        newItem->setOrigScaling(scaling);
        // Check if facing camera
        facingCamera = labelItem->isFacingCamera();
    } else if (item->d_ptr->m_isVolumeItem && !m_isOpenGLES) {
        QCustom3DVolume *volumeItem = static_cast<QCustom3DVolume *>(item);
        newItem->setTextureWidth(volumeItem->textureWidth());
        newItem->setTextureHeight(volumeItem->textureHeight());
        newItem->setTextureDepth(volumeItem->textureDepth());
        if (volumeItem->textureFormat() == QImage::Format_Indexed8)
            newItem->setColorTable(volumeItem->colorTable());
        newItem->setTextureFormat(volumeItem->textureFormat());
        newItem->setVolume(true);
        newItem->setBlendNeeded(true);
        texture = m_textureHelper->create3DTexture(volumeItem->textureData(),
                                                   volumeItem->textureWidth(),
                                                   volumeItem->textureHeight(),
                                                   volumeItem->textureDepth(),
                                                   volumeItem->textureFormat());
        newItem->setSliceIndexX(volumeItem->sliceIndexX());
        newItem->setSliceIndexY(volumeItem->sliceIndexY());
        newItem->setSliceIndexZ(volumeItem->sliceIndexZ());
        newItem->setAlphaMultiplier(volumeItem->alphaMultiplier());
        newItem->setPreserveOpacity(volumeItem->preserveOpacity());
        newItem->setUseHighDefShader(volumeItem->useHighDefShader());

        newItem->setDrawSlices(volumeItem->drawSlices());
        newItem->setDrawSliceFrames(volumeItem->drawSliceFrames());
        newItem->setSliceFrameColor(volumeItem->sliceFrameColor());
        newItem->setSliceFrameWidths(volumeItem->sliceFrameWidths());
        newItem->setSliceFrameGaps(volumeItem->sliceFrameGaps());
        newItem->setSliceFrameThicknesses(volumeItem->sliceFrameThicknesses());
    }
    recalculateCustomItemScalingAndPos(newItem);
    newItem->setRotation(item->rotation());

    // In OpenGL ES we simply draw volumes as regular custom item placeholders.
    if (!item->d_ptr->m_isVolumeItem || m_isOpenGLES)
    {
        newItem->setBlendNeeded(textureImage.hasAlphaChannel());
        texture = m_textureHelper->create2DTexture(textureImage, true, true, true);
    }
    newItem->setTexture(texture);
    item->d_ptr->clearTextureImage();
    newItem->setVisible(item->isVisible());
    newItem->setShadowCasting(item->isShadowCasting());
    newItem->setFacingCamera(facingCamera);
    m_customRenderCache.insert(item, newItem);
    return newItem;
}

//  from ../qtdatavis3d/src/datavisualization/engine/abstract3drenderer.cpp, line 571, as _ZN18Abstract3DRenderer14updateAxisTypeEN15QAbstract3DAxis15AxisOrientationENS0_8AxisTypeE
inline void Abstract3DRenderer::updateAxisType(QAbstract3DAxis::AxisOrientation orientation,
                                        QAbstract3DAxis::AxisType type)
{
    axisCacheForOrientation(orientation).setType(type);
}

//  from ../qtdatavis3d/src/datavisualization/engine/abstract3drenderer.cpp, line 589, as _ZN18Abstract3DRenderer15updateAxisRangeEN15QAbstract3DAxis15AxisOrientationEff
inline void Abstract3DRenderer::updateAxisRange(QAbstract3DAxis::AxisOrientation orientation,
                                         float min, float max)
{
    AxisRenderCache &cache = axisCacheForOrientation(orientation);
    cache.setMin(min);
    cache.setMax(max);

    for (auto cache: m_renderCacheList)
        cache->setDataDirty(true);
}

//  from ../qtdatavis3d/src/datavisualization/engine/abstract3drenderer.cpp, line 577, as _ZN18Abstract3DRenderer15updateAxisTitleEN15QAbstract3DAxis15AxisOrientationERK7QString
inline void Abstract3DRenderer::updateAxisTitle(QAbstract3DAxis::AxisOrientation orientation,
                                         const QString &title)
{
    axisCacheForOrientation(orientation).setTitle(title);
}

//  from ../qtdatavis3d/src/datavisualization/engine/abstract3drenderer.cpp, line 306, as _ZN18Abstract3DRenderer16initLabelShadersERK7QStringS2_
inline void Abstract3DRenderer::initLabelShaders(const QString &vertexShader, const QString &fragmentShader)
{
    delete m_labelShader;
    m_labelShader = new ShaderHelper(this, vertexShader, fragmentShader);
    m_labelShader->initialize();
}

//  from ../qtdatavis3d/src/datavisualization/engine/abstract3drenderer.cpp, line 713, as _ZN18Abstract3DRenderer16updateCustomDataERK5QListIP13QCustom3DItemE
inline void Abstract3DRenderer::updateCustomData(const QList<QCustom3DItem *> &customItems)
{
    if (customItems.isEmpty() && m_customRenderCache.isEmpty())
        return;

    for (auto item: m_customRenderCache)
        item->setValid(false);

    int itemCount = customItems.size();
    // Check custom item list for items that are not yet in render item cache
    for (int i = 0; i < itemCount; i++) {
        QCustom3DItem *item = customItems.at(i);
        CustomRenderItem *renderItem = m_customRenderCache.value(item);
        if (!renderItem)
            renderItem = addCustomItem(item);
        if (renderItem) {
            renderItem->setValid(true);
            renderItem->setIndex(i); // always update index, as it must match the custom item index
        }
    }

    // Check render item cache and remove items that are not in customItems list anymore
    for (auto renderItem: m_customRenderCache) {
        if (!renderItem->isValid()) {
            m_customRenderCache.remove(renderItem->itemPointer());
            GLuint texture = renderItem->texture();
            m_textureHelper->deleteTexture(&texture);
            delete renderItem;
        }
    }

    m_customItemDrawOrder.clear();
    m_customItemDrawOrder = QList<QCustom3DItem *>(customItems);
}

//  from ../qtdatavis3d/src/datavisualization/engine/abstract3drenderer.cpp, line 1282, as _ZN18Abstract3DRenderer16updateCustomItemEP16CustomRenderItem
inline void Abstract3DRenderer::updateCustomItem(CustomRenderItem *renderItem)
{
    QCustom3DItem *item = renderItem->itemPointer();
    if (item->d_ptr->m_dirtyBits.meshDirty) {
        renderItem->setMesh(item->meshFile());
        item->d_ptr->m_dirtyBits.meshDirty = false;
    }
    if (item->d_ptr->m_dirtyBits.positionDirty) {
        renderItem->setOrigPosition(item->position());
        renderItem->setPositionAbsolute(item->isPositionAbsolute());
        if (!item->d_ptr->m_dirtyBits.scalingDirty)
            recalculateCustomItemScalingAndPos(renderItem);
        item->d_ptr->m_dirtyBits.positionDirty = false;
    }
    if (item->d_ptr->m_dirtyBits.scalingDirty) {
        QVector3D scaling = item->scaling();
        renderItem->setOrigScaling(scaling);
        renderItem->setScalingAbsolute(item->isScalingAbsolute());
        // In case we have label item, we need to recreate texture for scaling adjustment
        if (item->d_ptr->m_isLabelItem) {
            QCustom3DLabel *labelItem = static_cast<QCustom3DLabel *>(item);
            float pointSize = labelItem->font().pointSizeF();
            // Check do we have custom visuals or need to use theme
            if (labelItem->dptr()->m_customVisuals) {
                // Recreate texture
                labelItem->dptr()->createTextureImage();
            } else {
                // Recreate texture using theme
                labelItem->dptr()->createTextureImage(m_cachedTheme->labelBackgroundColor(),
                                                      m_cachedTheme->labelTextColor(),
                                                      m_cachedTheme->isLabelBackgroundEnabled(),
                                                      m_cachedTheme->isLabelBorderEnabled());
                pointSize = m_cachedTheme->font().pointSizeF();
            }
            QImage textureImage = item->d_ptr->textureImage();
            // Calculate scaling based on text (texture size), font size and asked scaling
            float scaledFontSize = (0.05f + pointSize / 500.0f) / float(textureImage.height());
            scaling.setX(scaling.x() * textureImage.width() * scaledFontSize);
            scaling.setY(scaling.y() * textureImage.height() * scaledFontSize);
            item->d_ptr->clearTextureImage();
            renderItem->setOrigScaling(scaling);
        }
        recalculateCustomItemScalingAndPos(renderItem);
        item->d_ptr->m_dirtyBits.scalingDirty = false;
    }
    if (item->d_ptr->m_dirtyBits.rotationDirty) {
        renderItem->setRotation(item->rotation());
        item->d_ptr->m_dirtyBits.rotationDirty = false;
    }
    if (item->d_ptr->m_dirtyBits.textureDirty) {
        QImage textureImage = item->d_ptr->textureImage();
        if (item->d_ptr->m_isLabelItem) {
            QCustom3DLabel *labelItem = static_cast<QCustom3DLabel *>(item);
            // Check do we have custom visuals or need to use theme
            if (!labelItem->dptr()->m_customVisuals) {
                // Recreate texture using theme
                labelItem->dptr()->createTextureImage(m_cachedTheme->labelBackgroundColor(),
                                                      m_cachedTheme->labelTextColor(),
                                                      m_cachedTheme->isLabelBackgroundEnabled(),
                                                      m_cachedTheme->isLabelBorderEnabled());
                textureImage = item->d_ptr->textureImage();
            }
        } else if (!item->d_ptr->m_isVolumeItem || m_isOpenGLES) {
            renderItem->setBlendNeeded(textureImage.hasAlphaChannel());
            GLuint oldTexture = renderItem->texture();
            m_textureHelper->deleteTexture(&oldTexture);
            GLuint texture = m_textureHelper->create2DTexture(textureImage, true, true, true);
            renderItem->setTexture(texture);
        }
        item->d_ptr->clearTextureImage();
        item->d_ptr->m_dirtyBits.textureDirty = false;
    }
    if (item->d_ptr->m_dirtyBits.visibleDirty) {
        renderItem->setVisible(item->isVisible());
        item->d_ptr->m_dirtyBits.visibleDirty = false;
    }
    if (item->d_ptr->m_dirtyBits.shadowCastingDirty) {
        renderItem->setShadowCasting(item->isShadowCasting());
        item->d_ptr->m_dirtyBits.shadowCastingDirty = false;
    }
    if (item->d_ptr->m_isLabelItem) {
        QCustom3DLabel *labelItem = static_cast<QCustom3DLabel *>(item);
        if (labelItem->dptr()->m_facingCameraDirty) {
            renderItem->setFacingCamera(labelItem->isFacingCamera());
            labelItem->dptr()->m_facingCameraDirty = false;
        }
    } else if (item->d_ptr->m_isVolumeItem && !m_isOpenGLES) {
        QCustom3DVolume *volumeItem = static_cast<QCustom3DVolume *>(item);
        if (volumeItem->dptr()->m_dirtyBitsVolume.colorTableDirty) {
            renderItem->setColorTable(volumeItem->colorTable());
            volumeItem->dptr()->m_dirtyBitsVolume.colorTableDirty = false;
        }
        if (volumeItem->dptr()->m_dirtyBitsVolume.textureDimensionsDirty
                || volumeItem->dptr()->m_dirtyBitsVolume.textureDataDirty
                || volumeItem->dptr()->m_dirtyBitsVolume.textureFormatDirty) {
            GLuint oldTexture = renderItem->texture();
            m_textureHelper->deleteTexture(&oldTexture);
            GLuint texture = m_textureHelper->create3DTexture(volumeItem->textureData(),
                                                              volumeItem->textureWidth(),
                                                              volumeItem->textureHeight(),
                                                              volumeItem->textureDepth(),
                                                              volumeItem->textureFormat());
            renderItem->setTexture(texture);
            renderItem->setTextureWidth(volumeItem->textureWidth());
            renderItem->setTextureHeight(volumeItem->textureHeight());
            renderItem->setTextureDepth(volumeItem->textureDepth());
            renderItem->setTextureFormat(volumeItem->textureFormat());
            volumeItem->dptr()->m_dirtyBitsVolume.textureDimensionsDirty = false;
            volumeItem->dptr()->m_dirtyBitsVolume.textureDataDirty = false;
            volumeItem->dptr()->m_dirtyBitsVolume.textureFormatDirty = false;
        }
        if (volumeItem->dptr()->m_dirtyBitsVolume.slicesDirty) {
            renderItem->setDrawSlices(volumeItem->drawSlices());
            renderItem->setDrawSliceFrames(volumeItem->drawSliceFrames());
            renderItem->setSliceFrameColor(volumeItem->sliceFrameColor());
            renderItem->setSliceFrameWidths(volumeItem->sliceFrameWidths());
            renderItem->setSliceFrameGaps(volumeItem->sliceFrameGaps());
            renderItem->setSliceFrameThicknesses(volumeItem->sliceFrameThicknesses());
            renderItem->setSliceIndexX(volumeItem->sliceIndexX());
            renderItem->setSliceIndexY(volumeItem->sliceIndexY());
            renderItem->setSliceIndexZ(volumeItem->sliceIndexZ());
            volumeItem->dptr()->m_dirtyBitsVolume.slicesDirty = false;
        }
        if (volumeItem->dptr()->m_dirtyBitsVolume.alphaDirty) {
            renderItem->setAlphaMultiplier(volumeItem->alphaMultiplier());
            renderItem->setPreserveOpacity(volumeItem->preserveOpacity());
            volumeItem->dptr()->m_dirtyBitsVolume.alphaDirty = false;
        }
        if (volumeItem->dptr()->m_dirtyBitsVolume.shaderDirty) {
            renderItem->setUseHighDefShader(volumeItem->useHighDefShader());
            volumeItem->dptr()->m_dirtyBitsVolume.shaderDirty = false;
        }
    }
}

//  from ../qtdatavis3d/src/datavisualization/engine/abstract3drenderer.cpp, line 504, as _ZN18Abstract3DRenderer17updateAspectRatioEf
inline void Abstract3DRenderer::updateAspectRatio(float ratio)
{
    m_graphAspectRatio = ratio;
    for (auto cache: m_renderCacheList)
        cache->setDataDirty(true);
}

//  from ../qtdatavis3d/src/datavisualization/engine/abstract3drenderer.cpp, line 748, as _ZN18Abstract3DRenderer17updateCustomItemsEv
inline void Abstract3DRenderer::updateCustomItems()
{
    // Check all items
    for (auto item: m_customRenderCache)
        updateCustomItem(item);
}

//  from ../qtdatavis3d/src/datavisualization/engine/abstract3drenderer.cpp, line 783, as _ZN18Abstract3DRenderer18lowerShadowQualityEv
inline void Abstract3DRenderer::lowerShadowQuality()
{
    QAbstract3DGraph::ShadowQuality newQuality = QAbstract3DGraph::ShadowQualityNone;

    switch (m_cachedShadowQuality) {
    case QAbstract3DGraph::ShadowQualityHigh:
        qWarning("Creating high quality shadows failed. Changing to medium quality.");
        newQuality = QAbstract3DGraph::ShadowQualityMedium;
        break;
    case QAbstract3DGraph::ShadowQualityMedium:
        qWarning("Creating medium quality shadows failed. Changing to low quality.");
        newQuality = QAbstract3DGraph::ShadowQualityLow;
        break;
    case QAbstract3DGraph::ShadowQualityLow:
        qWarning("Creating low quality shadows failed. Switching shadows off.");
        newQuality = QAbstract3DGraph::ShadowQualityNone;
        break;
    case QAbstract3DGraph::ShadowQualitySoftHigh:
        qWarning("Creating soft high quality shadows failed. Changing to soft medium quality.");
        newQuality = QAbstract3DGraph::ShadowQualitySoftMedium;
        break;
    case QAbstract3DGraph::ShadowQualitySoftMedium:
        qWarning("Creating soft medium quality shadows failed. Changing to soft low quality.");
        newQuality = QAbstract3DGraph::ShadowQualitySoftLow;
        break;
    case QAbstract3DGraph::ShadowQualitySoftLow:
        qWarning("Creating soft low quality shadows failed. Switching shadows off.");
        newQuality = QAbstract3DGraph::ShadowQualityNone;
        break;
    default:
        // You'll never get here
        break;
    }

    emit requestShadowQuality(newQuality);
    updateShadowQuality(newQuality);
}

//  from ../qtdatavis3d/src/datavisualization/engine/abstract3drenderer.cpp, line 668, as _ZN18Abstract3DRenderer18modifiedSeriesListERK5QListIP17QAbstract3DSeriesE
inline void Abstract3DRenderer::modifiedSeriesList(const QList<QAbstract3DSeries *> &seriesList)
{
    for (auto series: seriesList) {
        SeriesRenderCache *cache = m_renderCacheList.value(series, 0);
        if (cache)
            cache->setDataDirty(true);
    }
}

//  from ../qtdatavis3d/src/datavisualization/engine/abstract3drenderer.cpp, line 620, as _ZN18Abstract3DRenderer18updateAxisReversedEN15QAbstract3DAxis15AxisOrientationEb
inline void Abstract3DRenderer::updateAxisReversed(QAbstract3DAxis::AxisOrientation orientation,
                                            bool enable)
{
    axisCacheForOrientation(orientation).setReversed(enable);
    for (auto cache: m_renderCacheList)
        cache->setDataDirty(true);
}

//  from ../qtdatavis3d/src/datavisualization/engine/abstract3drenderer.cpp, line 628, as _ZN18Abstract3DRenderer19updateAxisFormatterEN15QAbstract3DAxis15AxisOrientationEP21QValue3DAxisFormatter
inline void Abstract3DRenderer::updateAxisFormatter(QAbstract3DAxis::AxisOrientation orientation,
                                             QValue3DAxisFormatter *formatter)
{
    AxisRenderCache &cache = axisCacheForOrientation(orientation);
    if (cache.ctrlFormatter() != formatter) {
        delete cache.formatter();
        cache.setFormatter(formatter->createNewInstance());
        cache.setCtrlFormatter(formatter);
    }
    formatter->d_ptr->populateCopy(*(cache.formatter()));
    cache.markPositionsDirty();

    for (auto cache: m_renderCacheList)
        cache->setDataDirty(true);
}

//  from ../qtdatavis3d/src/datavisualization/engine/abstract3drenderer.cpp, line 498, as _ZN18Abstract3DRenderer19updateSelectionModeE6QFlagsIN16QAbstract3DGraph13SelectionFlagEE
inline void Abstract3DRenderer::updateSelectionMode(QAbstract3DGraph::SelectionFlags mode)
{
    m_cachedSelectionMode = mode;
    m_selectionDirty = true;
}

//  from ../qtdatavis3d/src/datavisualization/engine/abstract3drenderer.cpp, line 660, as _ZN18Abstract3DRenderer20updateAxisTitleFixedEN15QAbstract3DAxis15AxisOrientationEb
inline void Abstract3DRenderer::updateAxisTitleFixed(QAbstract3DAxis::AxisOrientation orientation,
                                              bool fixed)
{
    AxisRenderCache &cache = axisCacheForOrientation(orientation);
    if (cache.isTitleFixed() != fixed)
        cache.setTitleFixed(fixed);
}

//  from ../qtdatavis3d/src/datavisualization/engine/abstract3drenderer.cpp, line 248, as _ZN18Abstract3DRenderer20updateSelectionStateENS_14SelectionStateE
inline void Abstract3DRenderer::updateSelectionState(SelectionState state)
{
    m_selectionState = state;
}

//  from ../qtdatavis3d/src/datavisualization/engine/abstract3drenderer.cpp, line 273, as _ZN18Abstract3DRenderer21initCustomItemShadersERK7QStringS2_
inline void Abstract3DRenderer::initCustomItemShaders(const QString &vertexShader,
                                               const QString &fragmentShader)
{
    delete m_customItemShader;
    m_customItemShader = new ShaderHelper(this, vertexShader, fragmentShader);
    m_customItemShader->initialize();
}

//  from ../qtdatavis3d/src/datavisualization/engine/abstract3drenderer.cpp, line 614, as _ZN18Abstract3DRenderer21updateAxisLabelFormatEN15QAbstract3DAxis15AxisOrientationERK7QString
inline void Abstract3DRenderer::updateAxisLabelFormat(QAbstract3DAxis::AxisOrientation orientation,
                                               const QString &format)
{
    axisCacheForOrientation(orientation).setLabelFormat(format);
}

//  from ../qtdatavis3d/src/datavisualization/engine/abstract3drenderer.cpp, line 600, as _ZN18Abstract3DRenderer22updateAxisSegmentCountEN15QAbstract3DAxis15AxisOrientationEi
inline void Abstract3DRenderer::updateAxisSegmentCount(QAbstract3DAxis::AxisOrientation orientation,
                                                int count)
{
    AxisRenderCache &cache = axisCacheForOrientation(orientation);
    cache.setSegmentCount(count);
}

//  from ../qtdatavis3d/src/datavisualization/engine/abstract3drenderer.cpp, line 525, as _ZN18Abstract3DRenderer23updateRadialLabelOffsetEf
inline void Abstract3DRenderer::updateRadialLabelOffset(float offset)
{
    m_radialLabelOffset = offset;
}

//  from ../qtdatavis3d/src/datavisualization/engine/abstract3drenderer.cpp, line 322, as _ZN18Abstract3DRenderer24initCursorPositionBufferEv
inline void Abstract3DRenderer::initCursorPositionBuffer()
{
    m_textureHelper->deleteTexture(&m_cursorPositionTexture);
    m_textureHelper->glDeleteFramebuffers(1, &m_cursorPositionFrameBuffer);
    m_cursorPositionFrameBuffer = 0;

    if (m_primarySubViewport.size().isEmpty())
        return;

    m_cursorPositionTexture =
            m_textureHelper->createCursorPositionTexture(m_primarySubViewport.size(),
                                                         m_cursorPositionFrameBuffer);
}

//  from ../qtdatavis3d/src/datavisualization/engine/abstract3drenderer.cpp, line 281, as _ZN18Abstract3DRenderer24initVolumeTextureShadersERK7QStringS2_S2_S2_S2_S2_
inline void Abstract3DRenderer::initVolumeTextureShaders(const QString &vertexShader,
                                                  const QString &fragmentShader,
                                                  const QString &fragmentLowDefShader,
                                                  const QString &sliceShader,
                                                  const QString &sliceFrameVertexShader,
                                                  const QString &sliceFrameShader)
{

    delete m_volumeTextureShader;
    m_volumeTextureShader = new ShaderHelper(this, vertexShader, fragmentShader);
    m_volumeTextureShader->initialize();

    delete m_volumeTextureLowDefShader;
    m_volumeTextureLowDefShader = new ShaderHelper(this, vertexShader, fragmentLowDefShader);
    m_volumeTextureLowDefShader->initialize();

    delete m_volumeTextureSliceShader;
    m_volumeTextureSliceShader = new ShaderHelper(this, vertexShader, sliceShader);
    m_volumeTextureSliceShader->initialize();

    delete m_volumeSliceFrameShader;
    m_volumeSliceFrameShader = new ShaderHelper(this, sliceFrameVertexShader, sliceFrameShader);
    m_volumeSliceFrameShader->initialize();
}

//  from ../qtdatavis3d/src/datavisualization/engine/abstract3drenderer.cpp, line 482, as _ZN18Abstract3DRenderer25handleShadowQualityChangeEv
inline void Abstract3DRenderer::handleShadowQualityChange()
{
    reInitShaders();

    if (m_cachedScene->activeLight()->isAutoPosition()
            || m_cachedShadowQuality > QAbstract3DGraph::ShadowQualityNone) {
        m_cachedScene->d_ptr->setLightPositionRelativeToCamera(defaultLightPos);
        emit needRender();
    }
    if (m_isOpenGLES && m_cachedShadowQuality != QAbstract3DGraph::ShadowQualityNone) {
        emit requestShadowQuality(QAbstract3DGraph::ShadowQualityNone);
        qWarning("Shadows are not yet supported for OpenGL ES2");
        m_cachedShadowQuality = QAbstract3DGraph::ShadowQualityNone;
    }
}

//  from ../qtdatavis3d/src/datavisualization/engine/abstract3drenderer.cpp, line 313, as _ZN18Abstract3DRenderer25initCursorPositionShadersERK7QStringS2_
inline void Abstract3DRenderer::initCursorPositionShaders(const QString &vertexShader,
                                                   const QString &fragmentShader)
{
    // Init the shader
    delete m_cursorPositionShader;
    m_cursorPositionShader = new ShaderHelper(this, vertexShader, fragmentShader);
    m_cursorPositionShader->initialize();
}

//  from ../qtdatavis3d/src/datavisualization/engine/abstract3drenderer.cpp, line 607, as _ZN18Abstract3DRenderer25updateAxisSubSegmentCountEN15QAbstract3DAxis15AxisOrientationEi
inline void Abstract3DRenderer::updateAxisSubSegmentCount(QAbstract3DAxis::AxisOrientation orientation,
                                                   int count)
{
    AxisRenderCache &cache = axisCacheForOrientation(orientation);
    cache.setSubSegmentCount(count);
}

//  from ../qtdatavis3d/src/datavisualization/engine/abstract3drenderer.cpp, line 1417, as _ZN18Abstract3DRenderer25updateCustomItemPositionsEv
inline void Abstract3DRenderer::updateCustomItemPositions()
{
    for (auto renderItem: m_customRenderCache)
        recalculateCustomItemScalingAndPos(renderItem);
}

//  from ../qtdatavis3d/src/datavisualization/engine/abstract3drenderer.cpp, line 644, as _ZN18Abstract3DRenderer27updateAxisLabelAutoRotationEN15QAbstract3DAxis15AxisOrientationEf
inline void Abstract3DRenderer::updateAxisLabelAutoRotation(QAbstract3DAxis::AxisOrientation orientation,
                                                     float angle)
{
    AxisRenderCache &cache = axisCacheForOrientation(orientation);
    if (cache.labelAutoRotation() != angle)
        cache.setLabelAutoRotation(angle);
}

//  from ../qtdatavis3d/src/datavisualization/engine/abstract3drenderer.cpp, line 511, as _ZN18Abstract3DRenderer27updateHorizontalAspectRatioEf
inline void Abstract3DRenderer::updateHorizontalAspectRatio(float ratio)
{
    m_graphHorizontalAspectRatio = ratio;
    for (auto cache: m_renderCacheList)
        cache->setDataDirty(true);
}

//  from ../qtdatavis3d/src/datavisualization/utils/shaderhelper.cpp, line 81, as _ZN12ShaderHelper10initializeEv
inline void ShaderHelper::initialize()
{
    if (m_program)
        delete m_program;
    m_program = new QOpenGLShaderProgram(m_caller);
    if (!m_program->addShaderFromSourceFile(QOpenGLShader::Vertex, m_vertexShaderFile))
        qFatal("Compiling Vertex shader failed");
    if (!m_program->addShaderFromSourceFile(QOpenGLShader::Fragment, m_fragmentShaderFile))
        qFatal("Compiling Fragment shader failed");

    if (!m_program->link()) {
        qWarning() << "Unable to link shader program:" <<
                      m_vertexShaderFile << m_fragmentShaderFile;
        return;
    }

    m_positionAttr = m_program->attributeLocation("vertexPosition_mdl");
    m_normalAttr = m_program->attributeLocation("vertexNormal_mdl");
    m_uvAttr = m_program->attributeLocation("vertexUV");

    m_mvpMatrixUniform = m_program->uniformLocation("MVP");
    m_viewMatrixUniform = m_program->uniformLocation("V");
    m_modelMatrixUniform = m_program->uniformLocation("M");
    m_invTransModelMatrixUniform = m_program->uniformLocation("itM");
    m_depthMatrixUniform = m_program->uniformLocation("depthMVP");
    m_lightPositionUniform = m_program->uniformLocation("lightPosition_wrld");
    m_lightStrengthUniform = m_program->uniformLocation("lightStrength");
    m_ambientStrengthUniform = m_program->uniformLocation("ambientStrength");
    m_shadowQualityUniform = m_program->uniformLocation("shadowQuality");
    m_colorUniform = m_program->uniformLocation("color_mdl");
    m_textureUniform = m_program->uniformLocation("textureSampler");
    m_shadowUniform = m_program->uniformLocation("shadowMap");
    m_gradientMinUniform = m_program->uniformLocation("gradMin");
    m_gradientHeightUniform = m_program->uniformLocation("gradHeight");
    m_lightColorUniform = m_program->uniformLocation("lightColor");
    m_volumeSliceIndicesUniform = m_program->uniformLocation("volumeSliceIndices");
    m_colorIndexUniform = m_program->uniformLocation("colorIndex");
    m_cameraPositionRelativeToModelUniform = m_program->uniformLocation("cameraPositionRelativeToModel");
    m_color8BitUniform = m_program->uniformLocation("color8Bit");
    m_textureDimensionsUniform = m_program->uniformLocation("textureDimensions");
    m_sampleCountUniform = m_program->uniformLocation("sampleCount");
    m_alphaMultiplierUniform = m_program->uniformLocation("alphaMultiplier");
    m_preserveOpacityUniform = m_program->uniformLocation("preserveOpacity");
    m_minBoundsUniform = m_program->uniformLocation("minBounds");
    m_maxBoundsUniform = m_program->uniformLocation("maxBounds");
    m_sliceFrameWidthUniform = m_program->uniformLocation("sliceFrameWidth");
    m_initialized = true;
}

//  from ../qtdatavis3d/src/datavisualization/utils/shaderhelper.cpp, line 18, as _ZN12ShaderHelperC1EP7QObjectRK7QStringS4_S4_S4_
inline ShaderHelper::ShaderHelper(QObject *parent,
                           const QString &vertexShader,
                           const QString &fragmentShader,
                           const QString &texture,
                           const QString &depthTexture)
    : m_caller(parent),
      m_program(0),
      m_vertexShaderFile(vertexShader),
      m_fragmentShaderFile(fragmentShader),
      m_textureFile(texture),
      m_depthTextureFile(depthTexture),
      m_positionAttr(0),
      m_uvAttr(0),
      m_normalAttr(0),
      m_colorUniform(0),
      m_viewMatrixUniform(0),
      m_modelMatrixUniform(0),
      m_invTransModelMatrixUniform(0),
      m_depthMatrixUniform(0),
      m_mvpMatrixUniform(0),
      m_lightPositionUniform(0),
      m_lightStrengthUniform(0),
      m_ambientStrengthUniform(0),
      m_shadowQualityUniform(0),
      m_textureUniform(0),
      m_shadowUniform(0),
      m_gradientMinUniform(0),
      m_gradientHeightUniform(0),
      m_lightColorUniform(0),
      m_volumeSliceIndicesUniform(0),
      m_colorIndexUniform(0),
      m_cameraPositionRelativeToModelUniform(0),
      m_color8BitUniform(0),
      m_textureDimensionsUniform(0),
      m_sampleCountUniform(0),
      m_alphaMultiplierUniform(0),
      m_preserveOpacityUniform(0),
      m_minBoundsUniform(0),
      m_maxBoundsUniform(0),
      m_sliceFrameWidthUniform(0),
      m_initialized(false)
{
}

//  from ../qtdatavis3d/src/datavisualization/utils/shaderhelper.cpp, line 62, as _ZN12ShaderHelperD1Ev
inline ShaderHelper::~ShaderHelper()
{
    delete m_program;
}

//  from ../qtdatavis3d/src/datavisualization/utils/texturehelper.cpp, line 325, as _ZN13TextureHelper13deleteTextureEPj
inline void TextureHelper::deleteTexture(GLuint *texture)
{
    if (texture && *texture) {
        if (QOpenGLContext::currentContext())
            glDeleteTextures(1, texture);
        *texture = 0;
    }
}

//  from ../qtdatavis3d/src/datavisualization/utils/texturehelper.cpp, line 44, as _ZN13TextureHelper15create2DTextureERK6QImagebbbb
inline GLuint TextureHelper::create2DTexture(const QImage &image, bool useTrilinearFiltering,
                                      bool convert, bool smoothScale, bool clampY)
{
    if (image.isNull())
        return 0;

    QImage texImage = image;

    if (Utils::isOpenGLES()) {
        GLuint imageWidth = Utils::getNearestPowerOfTwo(image.width());
        GLuint imageHeight = Utils::getNearestPowerOfTwo(image.height());
        if (smoothScale) {
            texImage = image.scaled(imageWidth, imageHeight, Qt::IgnoreAspectRatio,
                                    Qt::SmoothTransformation);
        } else {
            texImage = image.scaled(imageWidth, imageHeight, Qt::IgnoreAspectRatio);
        }
    }

    GLuint textureId;
    glGenTextures(1, &textureId);
    glBindTexture(GL_TEXTURE_2D, textureId);
    if (convert)
        texImage = convertToGLFormat(texImage);
    glTexImage2D(GL_TEXTURE_2D, 0, GL_RGBA, texImage.width(), texImage.height(),
                 0, GL_RGBA, GL_UNSIGNED_BYTE, texImage.bits());
    if (smoothScale)
        glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MAG_FILTER, GL_LINEAR);
    else
        glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MAG_FILTER, GL_NEAREST);
    if (useTrilinearFiltering) {
        glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MIN_FILTER, GL_LINEAR_MIPMAP_LINEAR);
        glGenerateMipmap(GL_TEXTURE_2D);
    } else {
        glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MIN_FILTER, GL_NEAREST);
    }
    if (clampY)
        glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_WRAP_T, GL_CLAMP_TO_EDGE);
    glBindTexture(GL_TEXTURE_2D, 0);

    return textureId;
}

//  from ../qtdatavis3d/src/datavisualization/utils/texturehelper.cpp, line 87, as _ZN13TextureHelper15create3DTextureEPK5QListIhEiiiN6QImage6FormatE
inline GLuint TextureHelper::create3DTexture(const QList<uchar> *data, int width, int height, int depth,
                                      QImage::Format dataFormat)
{
    if (Utils::isOpenGLES() || !width || !height || !depth)
        return 0;

    GLuint textureId = 0;
#if QT_CONFIG(opengles2)
    Q_UNUSED(dataFormat);
    Q_UNUSED(data);
#else
    glEnable(GL_TEXTURE_3D);

    glGenTextures(1, &textureId);
    glBindTexture(GL_TEXTURE_3D, textureId);
    glTexParameteri(GL_TEXTURE_3D, GL_TEXTURE_WRAP_S, GL_CLAMP_TO_EDGE);
    glTexParameteri(GL_TEXTURE_3D, GL_TEXTURE_WRAP_T, GL_CLAMP_TO_EDGE);
    glTexParameteri(GL_TEXTURE_3D, GL_TEXTURE_WRAP_R, GL_CLAMP_TO_EDGE);
    glTexParameteri(GL_TEXTURE_3D, GL_TEXTURE_MAG_FILTER, GL_NEAREST);
    glTexParameteri(GL_TEXTURE_3D, GL_TEXTURE_MIN_FILTER, GL_NEAREST);

    GLenum status = glGetError();
    // glGetError docs advise to call glGetError in loop to clear all error flags
    while (status)
        status = glGetError();

    GLint internalFormat = 4;
    GLint format = GL_BGRA;
    if (dataFormat == QImage::Format_Indexed8) {
        internalFormat = 1;
        format = GL_RED;
        // Align width to 32bits
        width = width + width % 4;
    }
    m_openGlFunctions_2_1->glTexImage3D(GL_TEXTURE_3D, 0, internalFormat, width, height, depth, 0,
                                        format, GL_UNSIGNED_BYTE, data->constData());
    status = glGetError();
    if (status)
        qWarning() << __FUNCTION__ << "3D texture creation failed:" << status;

    glBindTexture(GL_TEXTURE_3D, 0);
    glDisable(GL_TEXTURE_3D);
#endif
    return textureId;
}

//  from ../qtdatavis3d/src/datavisualization/utils/texturehelper.cpp, line 217, as _ZN13TextureHelper27createCursorPositionTextureERK5QSizeRj
inline GLuint TextureHelper::createCursorPositionTexture(const QSize &size, GLuint &frameBuffer)
{
    GLuint textureid;
    glGenTextures(1, &textureid);
    glBindTexture(GL_TEXTURE_2D, textureid);
    glTexImage2D(GL_TEXTURE_2D, 0, GL_RGBA, size.width(), size.height(), 0, GL_RGBA,
                 GL_UNSIGNED_BYTE, NULL);
    glBindTexture(GL_TEXTURE_2D, 0);

    glGenFramebuffers(1, &frameBuffer);
    glBindFramebuffer(GL_FRAMEBUFFER, frameBuffer);
    glFramebufferTexture2D(GL_FRAMEBUFFER, GL_COLOR_ATTACHMENT0, GL_TEXTURE_2D,
                           textureid, 0);

    GLenum status = glCheckFramebufferStatus(GL_FRAMEBUFFER);
    if (status != GL_FRAMEBUFFER_COMPLETE) {
        qCritical() << "Cursor position mapper frame buffer creation failed:" << status;
        glDeleteTextures(1, &textureid);
        textureid = 0;
    }
    glBindFramebuffer(GL_FRAMEBUFFER, 0);

    return textureid;
}

//  from ../qtdatavis3d/src/datavisualization/engine/axisrendercache.cpp, line 49, as _ZN15AxisRenderCache7setTypeEN15QAbstract3DAxis8AxisTypeE
inline void AxisRenderCache::setType(QAbstract3DAxis::AxisType type)
{
    m_type = type;

    // If type is set, it means completely new axis instance, so clear all old data
    m_labels.clear();
    m_title.clear();
    m_min = 0.0f;
    m_max = 10.0f;
    m_segmentCount = 5;
    m_subSegmentCount = 1;
    m_labelFormat.clear();

    m_titleItem.clear();
    for (auto label: m_labelItems)
        delete label;
    m_labelItems.clear();
}

//  from ../qtdatavis3d/src/datavisualization/engine/axisrendercache.cpp, line 68, as _ZN15AxisRenderCache8setTitleERK7QString
inline void AxisRenderCache::setTitle(const QString &title)
{
    if (m_title != title) {
        m_title = title;
        // Generate axis label texture
        if (m_drawer)
            m_drawer->generateLabelItem(m_titleItem, title);
    }
}

//  from ../qtdatavis3d/src/datavisualization/data/customrenderitem.cpp, line 51, as _ZN16CustomRenderItem13setColorTableERK5QListIjE
inline void CustomRenderItem::setColorTable(const QList<QRgb> &colors)
{
    m_colorTable.resize(256);
    for (int i = 0; i < 256; i++) {
        if (i < colors.size()) {
            const QRgb &rgb = colors.at(i);
            m_colorTable[i] = QVector4D(float(qRed(rgb)) / 255.0f,
                                        float(qGreen(rgb)) / 255.0f,
                                        float(qBlue(rgb)) / 255.0f,
                                        float(qAlpha(rgb)) / 255.0f);
        } else {
            m_colorTable[i] = QVector4D(0.0f, 0.0f, 0.0f, 0.0f);
        }
    }
}

//  from ../qtdatavis3d/src/datavisualization/data/customrenderitem.cpp, line 85, as _ZN16CustomRenderItem18setSliceFrameColorERK6QColor
inline void CustomRenderItem::setSliceFrameColor(const QColor &color)
{
    const QRgb &rgb = color.rgba();
    m_sliceFrameColor = QVector4D(float(qRed(rgb)) / 255.0f,
                                  float(qGreen(rgb)) / 255.0f,
                                  float(qBlue(rgb)) / 255.0f,
                                  float(1.0f)); // Alpha not supported for frames
}

//  from ../qtdatavis3d/src/datavisualization/data/customrenderitem.cpp, line 45, as _ZN16CustomRenderItem7setMeshERK7QString
inline bool CustomRenderItem::setMesh(const QString &meshFile)
{
    ObjectHelper::resetObjectHelper(m_renderer, m_object, meshFile);
    return m_object ? true : false;
}

//  from ../qtdatavis3d/src/datavisualization/data/customrenderitem.cpp, line 8, as _ZN16CustomRenderItemC1Ev
inline CustomRenderItem::CustomRenderItem()
    : AbstractRenderItem(),
      m_texture(0),
      m_positionAbsolute(false),
      m_scalingAbsolute(true),
      m_object(0),
      m_needBlend(true),
      m_visible(true),
      m_valid(true),
      m_index(0),
      m_shadowCasting(false),
      m_isFacingCamera(false),
      m_item(0),
      m_renderer(0),
      m_labelItem(false),
      m_textureWidth(0),
      m_textureHeight(0),
      m_textureDepth(0),
      m_isVolume(false),
      m_textureFormat(QImage::Format_ARGB32),
      m_sliceIndexX(-1),
      m_sliceIndexY(-1),
      m_sliceIndexZ(-1),
      m_alphaMultiplier(1.0f),
      m_preserveOpacity(true),
      m_useHighDefShader(true),
      m_drawSlices(false),
      m_drawSliceFrames(false)

{
}

//  from ../qtdatavis3d/src/datavisualization/engine/scatter3drenderer.cpp, line 2468, as _ZN17Scatter3DRenderer16updateRenderItemERK16QScatterDataItemR17ScatterRenderItem
inline void Scatter3DRenderer::updateRenderItem(const QScatterDataItem &dataItem,
                                         ScatterRenderItem &renderItem)
{
    QVector3D dotPos = dataItem.position();
    if ((dotPos.x() >= m_axisCacheX.min() && dotPos.x() <= m_axisCacheX.max() )
            && (dotPos.y() >= m_axisCacheY.min() && dotPos.y() <= m_axisCacheY.max())
            && (dotPos.z() >= m_axisCacheZ.min() && dotPos.z() <= m_axisCacheZ.max())) {
        renderItem.setPosition(dotPos);
        renderItem.setVisible(true);
        if (!dataItem.rotation().isIdentity())
            renderItem.setRotation(dataItem.rotation().normalized());
        else
            renderItem.setRotation(identityQuaternion);
        calculateTranslation(renderItem);
    } else {
        renderItem.setVisible(false);
    }
}
//  -----------------------------------------------------------------------

//  Only a class built on Scatter3DRenderer may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnScatter3DRenderer : Scatter3DRenderer {
  using Scatter3DRenderer::contextCleanup;
  using Scatter3DRenderer::initializeOpenGL;
  using Scatter3DRenderer::fixCameraTarget;
  using Scatter3DRenderer::getVisibleItemBounds;
};

//  A Scatter3DRenderer that Python can take functions over in. Every Scatter3DRenderer
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteScatter3DRendererCall0)(const void *, int *);
typedef void (*CuteScatter3DRendererCall1)(const void *, const QList<QAbstract3DSeries *> *, int *);
typedef void * (*CuteScatter3DRendererCall2)(const void *, QAbstract3DSeries *, int *);
typedef void (*CuteScatter3DRendererCall3)(const void *, Q3DScene *, int *);
typedef void (*CuteScatter3DRendererCall4)(const void *, int, const QList<QString> *, int *);
typedef void (*CuteScatter3DRendererCall5)(const void *, int, bool, int *);
typedef void (*CuteScatter3DRendererCall6)(const void *, int, int *);
typedef void (*CuteScatter3DRendererCall7)(const void *, float, int *);
typedef const QVector3D * (*CuteScatter3DRendererCall8)(const void *, const QVector3D *, bool, int *);
typedef void (*CuteScatter3DRendererCall9)(const void *, GLuint, int *);
typedef void (*CuteScatter3DRendererCall10)(const void *, int *);
typedef void (*CuteScatter3DRendererCall11)(const void *, int *);
typedef void (*CuteScatter3DRendererCall12)(const void *, QVector3D *, int *);
typedef void (*CuteScatter3DRendererCall13)(const void *, QVector3D *, QVector3D *, int *);
typedef void (*CuteScatter3DRendererCall14)(const void *, const QString *, const QString *, int *);
typedef void (*CuteScatter3DRendererCall15)(const void *, const QString *, const QString *, int *);
typedef void (*CuteScatter3DRendererCall16)(const void *, const QString *, const QString *, const QString *, const QString *, int *);
typedef void (*CuteScatter3DRendererCall17)(const void *, int, int *);
typedef void (*CuteScatter3DRendererCall18)(const void *, int *);
typedef void (*CuteScatter3DRendererCall19)(const void *, QString *, int, int *);
typedef void (*CuteScatter3DRendererCall20)(const void *, const QString *, const QString *, int *);
typedef void (*CuteScatter3DRendererCall21)(const void *, int *);
typedef void (*CuteScatter3DRendererCall22)(const void *, int *);
typedef void (*CuteScatter3DRendererCall23)(const void *, const QList<QCustom3DItem *> *, int *);
typedef void (*CuteScatter3DRendererCall24)(const void *, int *);
typedef void (*CuteScatter3DRendererCall25)(const void *, int *);
typedef void (*CuteScatter3DRendererCall26)(const void *, SeriesRenderCache *, int *);
typedef void (*CuteScatter3DRendererCall27)(const void *, Q3DTheme *, int *);
typedef void (*CuteScatter3DRendererCall28)(const void *, int, int *);
typedef void (*CuteScatter3DRendererCall29)(const void *, int, int *);
typedef void (*CuteScatter3DRendererCall30)(const void *, const QString *, const QString *, int *);
typedef void (*CuteScatter3DRendererCall31)(const void *, const QString *, const QString *, const QString *, const QString *, const QString *, const QString *, int *);
typedef void (*CuteScatter3DRendererCall32)(const void *, const QString *, const QString *, int *);
typedef void (*CuteScatter3DRendererCall33)(const void *, const QString *, const QString *, int *);
typedef void (*CuteScatter3DRendererCall34)(const void *, int *);
typedef void (*CuteScatter3DRendererCall35)(const void *, int, int, int *);
typedef void (*CuteScatter3DRendererCall36)(const void *, int, const QString *, int *);
typedef void (*CuteScatter3DRendererCall37)(const void *, int, float, float, int *);
typedef void (*CuteScatter3DRendererCall38)(const void *, int, int, int *);
typedef void (*CuteScatter3DRendererCall39)(const void *, int, int, int *);
typedef void (*CuteScatter3DRendererCall40)(const void *, int, const QString *, int *);
typedef void (*CuteScatter3DRendererCall41)(const void *, int, bool, int *);
typedef void (*CuteScatter3DRendererCall42)(const void *, int, QValue3DAxisFormatter *, int *);
typedef void (*CuteScatter3DRendererCall43)(const void *, int, float, int *);
typedef void (*CuteScatter3DRendererCall44)(const void *, int, bool, int *);
typedef void (*CuteScatter3DRendererCall45)(const void *, const QList<QAbstract3DSeries *> *, int *);
typedef void * (*CuteScatter3DRendererCall46)(const void *, QCustom3DItem *, int *);
typedef void (*CuteScatter3DRendererCall47)(const void *, CustomRenderItem *, int *);
typedef void (*CuteScatter3DRendererCall48)(const void *, float, int *);
typedef void (*CuteScatter3DRendererCall49)(const void *, float, int *);
typedef void (*CuteScatter3DRendererCall50)(const void *, bool, int *);
typedef void (*CuteScatter3DRendererCall51)(const void *, float, int *);
typedef void (*CuteScatter3DRendererCall52)(const void *, int *);
typedef void (*CuteScatter3DRendererCall53)(const void *, int *);
typedef void (*CuteScatter3DRendererCall54)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteScatter3DRendererCall55)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteScatter3DRendererCall56)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteScatter3DRendererCall57)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteScatter3DRendererCall58)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteScatter3DRendererCall59)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteScatter3DRendererCall60)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteScatter3DRendererCall61)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteScatter3DRenderer : public Scatter3DRenderer {
public:
  using Scatter3DRenderer::Scatter3DRenderer;
  void *taken[62] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer10updateDataEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer12updateSeriesERK5QListIP17QAbstract3DSeriesE")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer14createNewCacheEP17QAbstract3DSeries")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer11updateSceneEP8Q3DScene")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer16updateAxisLabelsEN15QAbstract3DAxis15AxisOrientationERK5QListI7QStringE")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer25updateAxisTitleVisibilityEN15QAbstract3DAxis15AxisOrientationEb")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer22updateOptimizationHintE6QFlagsIN16QAbstract3DGraph16OptimizationHintEE")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer12updateMarginEf")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer28convertPositionToTranslationERK9QVector3Db")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer6renderEj")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer14contextCleanupEv")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer16initializeOpenGLEv")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer15fixCameraTargetER9QVector3D")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer20getVisibleItemBoundsER9QVector3DS1_")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer11initShadersERK7QStringS2_")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer19initGradientShadersERK7QStringS2_")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer29initStaticSelectedItemShadersERK7QStringS2_S2_S2_")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer19updateShadowQualityEN16QAbstract3DGraph13ShadowQualityE")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer14updateTexturesEv")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer15fixMeshFileNameER7QStringN17QAbstract3DSeries4MeshE")) {
      taken[19] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer21initBackgroundShadersERK7QStringS2_")) {
      taken[20] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer19initSelectionBufferEv")) {
      taken[21] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer17updateDepthBufferEv")) {
      taken[22] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer16updateCustomDataERK5QListIP13QCustom3DItemE")) {
      taken[23] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer17updateCustomItemsEv")) {
      taken[24] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer25updateCustomItemPositionsEv")) {
      taken[25] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer10cleanCacheEP17SeriesRenderCache")) {
      taken[26] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer11updateThemeEP8Q3DTheme")) {
      taken[27] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer19updateSelectionModeE6QFlagsIN16QAbstract3DGraph13SelectionFlagEE")) {
      taken[28] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer20updateSelectionStateENS_14SelectionStateE")) {
      taken[29] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer21initCustomItemShadersERK7QStringS2_")) {
      taken[30] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer24initVolumeTextureShadersERK7QStringS2_S2_S2_S2_S2_")) {
      taken[31] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer16initLabelShadersERK7QStringS2_")) {
      taken[32] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer25initCursorPositionShadersERK7QStringS2_")) {
      taken[33] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer24initCursorPositionBufferEv")) {
      taken[34] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer14updateAxisTypeEN15QAbstract3DAxis15AxisOrientationENS0_8AxisTypeE")) {
      taken[35] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer15updateAxisTitleEN15QAbstract3DAxis15AxisOrientationERK7QString")) {
      taken[36] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer15updateAxisRangeEN15QAbstract3DAxis15AxisOrientationEff")) {
      taken[37] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer22updateAxisSegmentCountEN15QAbstract3DAxis15AxisOrientationEi")) {
      taken[38] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer25updateAxisSubSegmentCountEN15QAbstract3DAxis15AxisOrientationEi")) {
      taken[39] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer21updateAxisLabelFormatEN15QAbstract3DAxis15AxisOrientationERK7QString")) {
      taken[40] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer18updateAxisReversedEN15QAbstract3DAxis15AxisOrientationEb")) {
      taken[41] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer19updateAxisFormatterEN15QAbstract3DAxis15AxisOrientationEP21QValue3DAxisFormatter")) {
      taken[42] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer27updateAxisLabelAutoRotationEN15QAbstract3DAxis15AxisOrientationEf")) {
      taken[43] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer20updateAxisTitleFixedEN15QAbstract3DAxis15AxisOrientationEb")) {
      taken[44] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer18modifiedSeriesListERK5QListIP17QAbstract3DSeriesE")) {
      taken[45] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer13addCustomItemEP13QCustom3DItem")) {
      taken[46] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer16updateCustomItemEP16CustomRenderItem")) {
      taken[47] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer17updateAspectRatioEf")) {
      taken[48] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer27updateHorizontalAspectRatioEf")) {
      taken[49] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer11updatePolarEb")) {
      taken[50] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer23updateRadialLabelOffsetEf")) {
      taken[51] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer25handleShadowQualityChangeEv")) {
      taken[52] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer12handleResizeEv")) {
      taken[53] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer18lowerShadowQualityEv")) {
      taken[54] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[55] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[56] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[57] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[58] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[59] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[60] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[61] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  void Scatter3DRenderer::updateData()
  void updateData() override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteScatter3DRendererCall0 cuteCall = reinterpret_cast<CuteScatter3DRendererCall0>(taken[0]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    Scatter3DRenderer::updateData();
  }

  //  void Scatter3DRenderer::updateSeries(const QList<QAbstract3DSeries *>
  //      &seriesList)
  void updateSeries(const QList<QAbstract3DSeries *> &seriesList) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteScatter3DRendererCall1 cuteCall = reinterpret_cast<CuteScatter3DRendererCall1>(taken[1]);
      cuteCall(this, &seriesList, &cuteHandled);
      if (cuteHandled) return;
    }
    Scatter3DRenderer::updateSeries(seriesList);
  }

  //  SeriesRenderCache
  //      *Scatter3DRenderer::createNewCache(QAbstract3DSeries *series)
  SeriesRenderCache *createNewCache(QAbstract3DSeries *series) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteScatter3DRendererCall2 cuteCall = reinterpret_cast<CuteScatter3DRendererCall2>(taken[2]);
      void * cuteGiven = cuteCall(this, series, &cuteHandled);
      if (cuteHandled) return static_cast<SeriesRenderCache *>(cuteGiven);
    }
    return Scatter3DRenderer::createNewCache(series);
  }

  //  void Scatter3DRenderer::updateScene(Q3DScene *scene)
  void updateScene(Q3DScene *scene) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteScatter3DRendererCall3 cuteCall = reinterpret_cast<CuteScatter3DRendererCall3>(taken[3]);
      cuteCall(this, scene, &cuteHandled);
      if (cuteHandled) return;
    }
    Scatter3DRenderer::updateScene(scene);
  }

  //  void
  //      Scatter3DRenderer::updateAxisLabels(QAbstract3DAxis::AxisOrientat
  //      ion orientation, const QStringList &labels)
  void updateAxisLabels(
      QAbstract3DAxis::AxisOrientation orientation,
      const QStringList &labels) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteScatter3DRendererCall4 cuteCall = reinterpret_cast<CuteScatter3DRendererCall4>(taken[4]);
      cuteCall(this, static_cast<int>(orientation), &labels, &cuteHandled);
      if (cuteHandled) return;
    }
    Scatter3DRenderer::updateAxisLabels(orientation, labels);
  }

  //  void Scatter3DRenderer::updateAxisTitleVisibility(QAbstract3DAxis::Ax
  //      isOrientation orientation, bool visible)
  void updateAxisTitleVisibility(
      QAbstract3DAxis::AxisOrientation orientation,
      bool visible) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteScatter3DRendererCall5 cuteCall = reinterpret_cast<CuteScatter3DRendererCall5>(taken[5]);
      cuteCall(this, static_cast<int>(orientation), visible, &cuteHandled);
      if (cuteHandled) return;
    }
    Scatter3DRenderer::updateAxisTitleVisibility(orientation, visible);
  }

  //  void Scatter3DRenderer::updateOptimizationHint(QAbstract3DGraph::Opti
  //      mizationHints hint)
  void updateOptimizationHint(
      QAbstract3DGraph::OptimizationHints hint) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteScatter3DRendererCall6 cuteCall = reinterpret_cast<CuteScatter3DRendererCall6>(taken[6]);
      cuteCall(this, static_cast<int>(hint.toInt()), &cuteHandled);
      if (cuteHandled) return;
    }
    Scatter3DRenderer::updateOptimizationHint(hint);
  }

  //  void Scatter3DRenderer::updateMargin(float margin)
  void updateMargin(float margin) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteScatter3DRendererCall7 cuteCall = reinterpret_cast<CuteScatter3DRendererCall7>(taken[7]);
      cuteCall(this, margin, &cuteHandled);
      if (cuteHandled) return;
    }
    Scatter3DRenderer::updateMargin(margin);
  }

  //  QVector3D Scatter3DRenderer::convertPositionToTranslation(const
  //      QVector3D &position, bool isAbsolute)
  QVector3D convertPositionToTranslation(
      const QVector3D &position,
      bool isAbsolute) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteScatter3DRendererCall8 cuteCall = reinterpret_cast<CuteScatter3DRendererCall8>(taken[8]);
      const QVector3D * cuteGiven = cuteCall(this, &position, isAbsolute, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return Scatter3DRenderer::convertPositionToTranslation(position, isAbsolute);
  }

  //  void Scatter3DRenderer::render(GLuint defaultFboHandle)
  void render(GLuint defaultFboHandle) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteScatter3DRendererCall9 cuteCall = reinterpret_cast<CuteScatter3DRendererCall9>(taken[9]);
      cuteCall(this, defaultFboHandle, &cuteHandled);
      if (cuteHandled) return;
    }
    Scatter3DRenderer::render(defaultFboHandle);
  }

  //  void Scatter3DRenderer::contextCleanup()
  void contextCleanup() override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteScatter3DRendererCall10 cuteCall = reinterpret_cast<CuteScatter3DRendererCall10>(taken[10]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    Scatter3DRenderer::contextCleanup();
  }

  //  void Scatter3DRenderer::initializeOpenGL()
  void initializeOpenGL() override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteScatter3DRendererCall11 cuteCall = reinterpret_cast<CuteScatter3DRendererCall11>(taken[11]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    Scatter3DRenderer::initializeOpenGL();
  }

  //  void Scatter3DRenderer::fixCameraTarget(QVector3D &target)
  void fixCameraTarget(QVector3D &target) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteScatter3DRendererCall12 cuteCall = reinterpret_cast<CuteScatter3DRendererCall12>(taken[12]);
      cuteCall(this, &target, &cuteHandled);
      if (cuteHandled) return;
    }
    Scatter3DRenderer::fixCameraTarget(target);
  }

  //  void Scatter3DRenderer::getVisibleItemBounds(QVector3D &minBounds,
  //      QVector3D &maxBounds)
  void getVisibleItemBounds(
      QVector3D &minBounds,
      QVector3D &maxBounds) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteScatter3DRendererCall13 cuteCall = reinterpret_cast<CuteScatter3DRendererCall13>(taken[13]);
      cuteCall(this, &minBounds, &maxBounds, &cuteHandled);
      if (cuteHandled) return;
    }
    Scatter3DRenderer::getVisibleItemBounds(minBounds, maxBounds);
  }

  //  void Scatter3DRenderer::initShaders(const QString &vertexShader,
  //      const QString &fragmentShader)
  void initShaders(
      const QString &vertexShader,
      const QString &fragmentShader) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteScatter3DRendererCall14 cuteCall = reinterpret_cast<CuteScatter3DRendererCall14>(taken[14]);
      cuteCall(this, &vertexShader, &fragmentShader, &cuteHandled);
      if (cuteHandled) return;
    }
    Scatter3DRenderer::initShaders(vertexShader, fragmentShader);
  }

  //  void Scatter3DRenderer::initGradientShaders(const QString
  //      &vertexShader, const QString &fragmentShader)
  void initGradientShaders(
      const QString &vertexShader,
      const QString &fragmentShader) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteScatter3DRendererCall15 cuteCall = reinterpret_cast<CuteScatter3DRendererCall15>(taken[15]);
      cuteCall(this, &vertexShader, &fragmentShader, &cuteHandled);
      if (cuteHandled) return;
    }
    Scatter3DRenderer::initGradientShaders(vertexShader, fragmentShader);
  }

  //  void Scatter3DRenderer::initStaticSelectedItemShaders(const QString
  //      &vertexShader, const QString &fragmentShader, const QString
  //      &gradientVertexShader, const QString &gradientFragmentShader)
  void initStaticSelectedItemShaders(
      const QString &vertexShader,
      const QString &fragmentShader,
      const QString &gradientVertexShader,
      const QString &gradientFragmentShader) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteScatter3DRendererCall16 cuteCall = reinterpret_cast<CuteScatter3DRendererCall16>(taken[16]);
      cuteCall(this, &vertexShader, &fragmentShader, &gradientVertexShader, &gradientFragmentShader, &cuteHandled);
      if (cuteHandled) return;
    }
    Scatter3DRenderer::initStaticSelectedItemShaders(vertexShader, fragmentShader, gradientVertexShader, gradientFragmentShader);
  }

  //  void Scatter3DRenderer::updateShadowQuality(QAbstract3DGraph::ShadowQ
  //      uality quality)
  void updateShadowQuality(
      QAbstract3DGraph::ShadowQuality quality) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteScatter3DRendererCall17 cuteCall = reinterpret_cast<CuteScatter3DRendererCall17>(taken[17]);
      cuteCall(this, static_cast<int>(quality), &cuteHandled);
      if (cuteHandled) return;
    }
    Scatter3DRenderer::updateShadowQuality(quality);
  }

  //  void Scatter3DRenderer::updateTextures()
  void updateTextures() override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteScatter3DRendererCall18 cuteCall = reinterpret_cast<CuteScatter3DRendererCall18>(taken[18]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    Scatter3DRenderer::updateTextures();
  }

  //  void Scatter3DRenderer::fixMeshFileName(QString &fileName,
  //      QAbstract3DSeries::Mesh mesh)
  void fixMeshFileName(
      QString &fileName,
      QAbstract3DSeries::Mesh mesh) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteScatter3DRendererCall19 cuteCall = reinterpret_cast<CuteScatter3DRendererCall19>(taken[19]);
      cuteCall(this, &fileName, static_cast<int>(mesh), &cuteHandled);
      if (cuteHandled) return;
    }
    Scatter3DRenderer::fixMeshFileName(fileName, mesh);
  }

  //  void Scatter3DRenderer::initBackgroundShaders(const QString
  //      &vertexShader, const QString &fragmentShader)
  void initBackgroundShaders(
      const QString &vertexShader,
      const QString &fragmentShader) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteScatter3DRendererCall20 cuteCall = reinterpret_cast<CuteScatter3DRendererCall20>(taken[20]);
      cuteCall(this, &vertexShader, &fragmentShader, &cuteHandled);
      if (cuteHandled) return;
    }
    Scatter3DRenderer::initBackgroundShaders(vertexShader, fragmentShader);
  }

  //  void Scatter3DRenderer::initSelectionBuffer()
  void initSelectionBuffer() override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteScatter3DRendererCall21 cuteCall = reinterpret_cast<CuteScatter3DRendererCall21>(taken[21]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    Scatter3DRenderer::initSelectionBuffer();
  }

  //  void Scatter3DRenderer::updateDepthBuffer()
  void updateDepthBuffer() override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteScatter3DRendererCall22 cuteCall = reinterpret_cast<CuteScatter3DRendererCall22>(taken[22]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    Scatter3DRenderer::updateDepthBuffer();
  }

  //  void Abstract3DRenderer::updateCustomData(const QList<QCustom3DItem
  //      *> &customItems)
  void updateCustomData(const QList<QCustom3DItem *> &customItems) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteScatter3DRendererCall23 cuteCall = reinterpret_cast<CuteScatter3DRendererCall23>(taken[23]);
      cuteCall(this, &customItems, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DRenderer::updateCustomData(customItems);
  }

  //  void Abstract3DRenderer::updateCustomItems()
  void updateCustomItems() override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteScatter3DRendererCall24 cuteCall = reinterpret_cast<CuteScatter3DRendererCall24>(taken[24]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DRenderer::updateCustomItems();
  }

  //  void Abstract3DRenderer::updateCustomItemPositions()
  void updateCustomItemPositions() override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteScatter3DRendererCall25 cuteCall = reinterpret_cast<CuteScatter3DRendererCall25>(taken[25]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DRenderer::updateCustomItemPositions();
  }

  //  void Abstract3DRenderer::cleanCache(SeriesRenderCache *cache)
  void cleanCache(SeriesRenderCache *cache) override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteScatter3DRendererCall26 cuteCall = reinterpret_cast<CuteScatter3DRendererCall26>(taken[26]);
      cuteCall(this, cache, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DRenderer::cleanCache(cache);
  }

  //  void Abstract3DRenderer::updateTheme(Q3DTheme *theme)
  void updateTheme(Q3DTheme *theme) override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteScatter3DRendererCall27 cuteCall = reinterpret_cast<CuteScatter3DRendererCall27>(taken[27]);
      cuteCall(this, theme, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DRenderer::updateTheme(theme);
  }

  //  void Abstract3DRenderer::updateSelectionMode(QAbstract3DGraph::Select
  //      ionFlags newMode)
  void updateSelectionMode(
      QAbstract3DGraph::SelectionFlags newMode) override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteScatter3DRendererCall28 cuteCall = reinterpret_cast<CuteScatter3DRendererCall28>(taken[28]);
      cuteCall(this, static_cast<int>(newMode.toInt()), &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DRenderer::updateSelectionMode(newMode);
  }

  //  void Abstract3DRenderer::updateSelectionState(SelectionState state)
  void updateSelectionState(
      Abstract3DRenderer::SelectionState state) override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteScatter3DRendererCall29 cuteCall = reinterpret_cast<CuteScatter3DRendererCall29>(taken[29]);
      cuteCall(this, static_cast<int>(state), &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DRenderer::updateSelectionState(state);
  }

  //  void Abstract3DRenderer::initCustomItemShaders(const QString
  //      &vertexShader, const QString &fragmentShader)
  void initCustomItemShaders(
      const QString &vertexShader,
      const QString &fragmentShader) override {
    if (taken[30]) {
      int cuteHandled = 0;
      CuteScatter3DRendererCall30 cuteCall = reinterpret_cast<CuteScatter3DRendererCall30>(taken[30]);
      cuteCall(this, &vertexShader, &fragmentShader, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DRenderer::initCustomItemShaders(vertexShader, fragmentShader);
  }

  //  void Abstract3DRenderer::initVolumeTextureShaders(const QString
  //      &vertexShader, const QString &fragmentShader, const QString
  //      &fragmentLowDefShader, const QString &sliceShader, const QString
  //      &sliceFrameVertexShader, const QString &sliceFrameShader)
  void initVolumeTextureShaders(
      const QString &vertexShader,
      const QString &fragmentShader,
      const QString &fragmentLowDefShader,
      const QString &sliceShader,
      const QString &sliceFrameVertexShader,
      const QString &sliceFrameShader) override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteScatter3DRendererCall31 cuteCall = reinterpret_cast<CuteScatter3DRendererCall31>(taken[31]);
      cuteCall(this, &vertexShader, &fragmentShader, &fragmentLowDefShader, &sliceShader, &sliceFrameVertexShader, &sliceFrameShader, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DRenderer::initVolumeTextureShaders(vertexShader, fragmentShader, fragmentLowDefShader, sliceShader, sliceFrameVertexShader, sliceFrameShader);
  }

  //  void Abstract3DRenderer::initLabelShaders(const QString
  //      &vertexShader, const QString &fragmentShader)
  void initLabelShaders(
      const QString &vertexShader,
      const QString &fragmentShader) override {
    if (taken[32]) {
      int cuteHandled = 0;
      CuteScatter3DRendererCall32 cuteCall = reinterpret_cast<CuteScatter3DRendererCall32>(taken[32]);
      cuteCall(this, &vertexShader, &fragmentShader, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DRenderer::initLabelShaders(vertexShader, fragmentShader);
  }

  //  void Abstract3DRenderer::initCursorPositionShaders(const QString
  //      &vertexShader, const QString &fragmentShader)
  void initCursorPositionShaders(
      const QString &vertexShader,
      const QString &fragmentShader) override {
    if (taken[33]) {
      int cuteHandled = 0;
      CuteScatter3DRendererCall33 cuteCall = reinterpret_cast<CuteScatter3DRendererCall33>(taken[33]);
      cuteCall(this, &vertexShader, &fragmentShader, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DRenderer::initCursorPositionShaders(vertexShader, fragmentShader);
  }

  //  void Abstract3DRenderer::initCursorPositionBuffer()
  void initCursorPositionBuffer() override {
    if (taken[34]) {
      int cuteHandled = 0;
      CuteScatter3DRendererCall34 cuteCall = reinterpret_cast<CuteScatter3DRendererCall34>(taken[34]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DRenderer::initCursorPositionBuffer();
  }

  //  void
  //      Abstract3DRenderer::updateAxisType(QAbstract3DAxis::AxisOrientati
  //      on orientation, QAbstract3DAxis::AxisType type)
  void updateAxisType(
      QAbstract3DAxis::AxisOrientation orientation,
      QAbstract3DAxis::AxisType type) override {
    if (taken[35]) {
      int cuteHandled = 0;
      CuteScatter3DRendererCall35 cuteCall = reinterpret_cast<CuteScatter3DRendererCall35>(taken[35]);
      cuteCall(this, static_cast<int>(orientation), static_cast<int>(type), &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DRenderer::updateAxisType(orientation, type);
  }

  //  void
  //      Abstract3DRenderer::updateAxisTitle(QAbstract3DAxis::AxisOrientat
  //      ion orientation, const QString &title)
  void updateAxisTitle(
      QAbstract3DAxis::AxisOrientation orientation,
      const QString &title) override {
    if (taken[36]) {
      int cuteHandled = 0;
      CuteScatter3DRendererCall36 cuteCall = reinterpret_cast<CuteScatter3DRendererCall36>(taken[36]);
      cuteCall(this, static_cast<int>(orientation), &title, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DRenderer::updateAxisTitle(orientation, title);
  }

  //  void
  //      Abstract3DRenderer::updateAxisRange(QAbstract3DAxis::AxisOrientat
  //      ion orientation, float min, float max)
  void updateAxisRange(
      QAbstract3DAxis::AxisOrientation orientation,
      float min,
      float max) override {
    if (taken[37]) {
      int cuteHandled = 0;
      CuteScatter3DRendererCall37 cuteCall = reinterpret_cast<CuteScatter3DRendererCall37>(taken[37]);
      cuteCall(this, static_cast<int>(orientation), min, max, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DRenderer::updateAxisRange(orientation, min, max);
  }

  //  void Abstract3DRenderer::updateAxisSegmentCount(QAbstract3DAxis::Axis
  //      Orientation orientation, int count)
  void updateAxisSegmentCount(
      QAbstract3DAxis::AxisOrientation orientation,
      int count) override {
    if (taken[38]) {
      int cuteHandled = 0;
      CuteScatter3DRendererCall38 cuteCall = reinterpret_cast<CuteScatter3DRendererCall38>(taken[38]);
      cuteCall(this, static_cast<int>(orientation), count, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DRenderer::updateAxisSegmentCount(orientation, count);
  }

  //  void Abstract3DRenderer::updateAxisSubSegmentCount(QAbstract3DAxis::A
  //      xisOrientation orientation, int count)
  void updateAxisSubSegmentCount(
      QAbstract3DAxis::AxisOrientation orientation,
      int count) override {
    if (taken[39]) {
      int cuteHandled = 0;
      CuteScatter3DRendererCall39 cuteCall = reinterpret_cast<CuteScatter3DRendererCall39>(taken[39]);
      cuteCall(this, static_cast<int>(orientation), count, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DRenderer::updateAxisSubSegmentCount(orientation, count);
  }

  //  void Abstract3DRenderer::updateAxisLabelFormat(QAbstract3DAxis::AxisO
  //      rientation orientation, const QString &format)
  void updateAxisLabelFormat(
      QAbstract3DAxis::AxisOrientation orientation,
      const QString &format) override {
    if (taken[40]) {
      int cuteHandled = 0;
      CuteScatter3DRendererCall40 cuteCall = reinterpret_cast<CuteScatter3DRendererCall40>(taken[40]);
      cuteCall(this, static_cast<int>(orientation), &format, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DRenderer::updateAxisLabelFormat(orientation, format);
  }

  //  void Abstract3DRenderer::updateAxisReversed(QAbstract3DAxis::AxisOrie
  //      ntation orientation, bool enable)
  void updateAxisReversed(
      QAbstract3DAxis::AxisOrientation orientation,
      bool enable) override {
    if (taken[41]) {
      int cuteHandled = 0;
      CuteScatter3DRendererCall41 cuteCall = reinterpret_cast<CuteScatter3DRendererCall41>(taken[41]);
      cuteCall(this, static_cast<int>(orientation), enable, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DRenderer::updateAxisReversed(orientation, enable);
  }

  //  void Abstract3DRenderer::updateAxisFormatter(QAbstract3DAxis::AxisOri
  //      entation orientation, QValue3DAxisFormatter *formatter)
  void updateAxisFormatter(
      QAbstract3DAxis::AxisOrientation orientation,
      QValue3DAxisFormatter *formatter) override {
    if (taken[42]) {
      int cuteHandled = 0;
      CuteScatter3DRendererCall42 cuteCall = reinterpret_cast<CuteScatter3DRendererCall42>(taken[42]);
      cuteCall(this, static_cast<int>(orientation), formatter, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DRenderer::updateAxisFormatter(orientation, formatter);
  }

  //  void Abstract3DRenderer::updateAxisLabelAutoRotation(QAbstract3DAxis:
  //      :AxisOrientation orientation, float angle)
  void updateAxisLabelAutoRotation(
      QAbstract3DAxis::AxisOrientation orientation,
      float angle) override {
    if (taken[43]) {
      int cuteHandled = 0;
      CuteScatter3DRendererCall43 cuteCall = reinterpret_cast<CuteScatter3DRendererCall43>(taken[43]);
      cuteCall(this, static_cast<int>(orientation), angle, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DRenderer::updateAxisLabelAutoRotation(orientation, angle);
  }

  //  void Abstract3DRenderer::updateAxisTitleFixed(QAbstract3DAxis::AxisOr
  //      ientation orientation, bool fixed)
  void updateAxisTitleFixed(
      QAbstract3DAxis::AxisOrientation orientation,
      bool fixed) override {
    if (taken[44]) {
      int cuteHandled = 0;
      CuteScatter3DRendererCall44 cuteCall = reinterpret_cast<CuteScatter3DRendererCall44>(taken[44]);
      cuteCall(this, static_cast<int>(orientation), fixed, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DRenderer::updateAxisTitleFixed(orientation, fixed);
  }

  //  void Abstract3DRenderer::modifiedSeriesList(const
  //      QList<QAbstract3DSeries *> &seriesList)
  void modifiedSeriesList(
      const QList<QAbstract3DSeries *> &seriesList) override {
    if (taken[45]) {
      int cuteHandled = 0;
      CuteScatter3DRendererCall45 cuteCall = reinterpret_cast<CuteScatter3DRendererCall45>(taken[45]);
      cuteCall(this, &seriesList, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DRenderer::modifiedSeriesList(seriesList);
  }

  //  CustomRenderItem *Abstract3DRenderer::addCustomItem(QCustom3DItem
  //      *item)
  CustomRenderItem *addCustomItem(QCustom3DItem *item) override {
    if (taken[46]) {
      int cuteHandled = 0;
      CuteScatter3DRendererCall46 cuteCall = reinterpret_cast<CuteScatter3DRendererCall46>(taken[46]);
      void * cuteGiven = cuteCall(this, item, &cuteHandled);
      if (cuteHandled) return static_cast<CustomRenderItem *>(cuteGiven);
    }
    return Abstract3DRenderer::addCustomItem(item);
  }

  //  void Abstract3DRenderer::updateCustomItem(CustomRenderItem
  //      *renderItem)
  void updateCustomItem(CustomRenderItem *renderItem) override {
    if (taken[47]) {
      int cuteHandled = 0;
      CuteScatter3DRendererCall47 cuteCall = reinterpret_cast<CuteScatter3DRendererCall47>(taken[47]);
      cuteCall(this, renderItem, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DRenderer::updateCustomItem(renderItem);
  }

  //  void Abstract3DRenderer::updateAspectRatio(float ratio)
  void updateAspectRatio(float ratio) override {
    if (taken[48]) {
      int cuteHandled = 0;
      CuteScatter3DRendererCall48 cuteCall = reinterpret_cast<CuteScatter3DRendererCall48>(taken[48]);
      cuteCall(this, ratio, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DRenderer::updateAspectRatio(ratio);
  }

  //  void Abstract3DRenderer::updateHorizontalAspectRatio(float ratio)
  void updateHorizontalAspectRatio(float ratio) override {
    if (taken[49]) {
      int cuteHandled = 0;
      CuteScatter3DRendererCall49 cuteCall = reinterpret_cast<CuteScatter3DRendererCall49>(taken[49]);
      cuteCall(this, ratio, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DRenderer::updateHorizontalAspectRatio(ratio);
  }

  //  void Abstract3DRenderer::updatePolar(bool enable)
  void updatePolar(bool enable) override {
    if (taken[50]) {
      int cuteHandled = 0;
      CuteScatter3DRendererCall50 cuteCall = reinterpret_cast<CuteScatter3DRendererCall50>(taken[50]);
      cuteCall(this, enable, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DRenderer::updatePolar(enable);
  }

  //  void Abstract3DRenderer::updateRadialLabelOffset(float offset)
  void updateRadialLabelOffset(float offset) override {
    if (taken[51]) {
      int cuteHandled = 0;
      CuteScatter3DRendererCall51 cuteCall = reinterpret_cast<CuteScatter3DRendererCall51>(taken[51]);
      cuteCall(this, offset, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DRenderer::updateRadialLabelOffset(offset);
  }

  //  void Abstract3DRenderer::handleShadowQualityChange()
  void handleShadowQualityChange() override {
    if (taken[52]) {
      int cuteHandled = 0;
      CuteScatter3DRendererCall52 cuteCall = reinterpret_cast<CuteScatter3DRendererCall52>(taken[52]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DRenderer::handleShadowQualityChange();
  }

  //  void Abstract3DRenderer::handleResize()
  void handleResize() override {
    if (taken[53]) {
      int cuteHandled = 0;
      CuteScatter3DRendererCall53 cuteCall = reinterpret_cast<CuteScatter3DRendererCall53>(taken[53]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DRenderer::handleResize();
  }

  //  void Abstract3DRenderer::lowerShadowQuality()
  void lowerShadowQuality() override {
    if (taken[54]) {
      int cuteHandled = 0;
      CuteScatter3DRendererCall54 cuteCall = reinterpret_cast<CuteScatter3DRendererCall54>(taken[54]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DRenderer::lowerShadowQuality();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[55]) {
      int cuteHandled = 0;
      CuteScatter3DRendererCall55 cuteCall = reinterpret_cast<CuteScatter3DRendererCall55>(taken[55]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[56]) {
      int cuteHandled = 0;
      CuteScatter3DRendererCall56 cuteCall = reinterpret_cast<CuteScatter3DRendererCall56>(taken[56]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[57]) {
      int cuteHandled = 0;
      CuteScatter3DRendererCall57 cuteCall = reinterpret_cast<CuteScatter3DRendererCall57>(taken[57]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[58]) {
      int cuteHandled = 0;
      CuteScatter3DRendererCall58 cuteCall = reinterpret_cast<CuteScatter3DRendererCall58>(taken[58]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[59]) {
      int cuteHandled = 0;
      CuteScatter3DRendererCall59 cuteCall = reinterpret_cast<CuteScatter3DRendererCall59>(taken[59]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[60]) {
      int cuteHandled = 0;
      CuteScatter3DRendererCall60 cuteCall = reinterpret_cast<CuteScatter3DRendererCall60>(taken[60]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[61]) {
      int cuteHandled = 0;
      CuteScatter3DRendererCall61 cuteCall = reinterpret_cast<CuteScatter3DRendererCall61>(taken[61]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::disconnectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  The extra method list of the class of Python this object is
  //  of: one for each class, made by ritual_cute_class_meta and
  //  handed over by ritual_cute_set_class_meta, with the function
  //  running its methods (cuteMetaInvoke of cute_slot_object). Qt
  //  asks 'metaObject()' for the list, as of every class moc
  //  wrote.
  const QMetaObject *cuteClassMeta = nullptr;
  int (*cuteMetaInvoke)(QObject *, const QMetaObject *, int,
                        void **) = nullptr;

  const QMetaObject *metaObject() const override {
    return cuteClassMeta ? cuteClassMeta : Scatter3DRenderer::metaObject();
  }

  //  Takes the extra method list (the index -0x43757465 is 'Cute'
  //  in ASCII) and its function, and hands that function each
  //  call of a method of the list by its number, with the list
  //  the method is in and its place there; every other call goes
  //  to Qt. The lists of the classes of Python a class is built
  //  on come before its own, as moc chains them. A list Python
  //  made has no 'static_metacall', where every one moc wrote has
  //  one: so no 'staticMetaObject' is named, which Qt does not
  //  offer for every class.
  int qt_metacall(QMetaObject::Call cuteKind, int cuteIndex,
                  void **cuteArguments) override {
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757465) {
      cuteClassMeta =
          static_cast<const QMetaObject *>(cuteArguments[0]);
      cuteMetaInvoke = reinterpret_cast<int (*)(
          QObject *, const QMetaObject *, int, void **)>(
          cuteArguments[1]);
      return 1;
    }
    if (cuteKind == QMetaObject::InvokeMetaMethod
        && cuteClassMeta && cuteMetaInvoke) {
      const QMetaObject *cuteOwner = cuteClassMeta;
      while (cuteOwner && cuteIndex < cuteOwner->methodOffset())
        cuteOwner = cuteOwner->superClass();
      if (cuteOwner && !cuteOwner->d.static_metacall)
        return cuteMetaInvoke(this, cuteOwner,
                              cuteIndex
                              - cuteOwner->methodOffset(),
                              cuteArguments);
    }
    return Scatter3DRenderer::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *Scatter3DRenderer::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK17Scatter3DRenderer10metaObjectEv(
    const Scatter3DRenderer *self) {
  return self->metaObject();
}

//  void *Scatter3DRenderer::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN17Scatter3DRenderer11qt_metacastEPKc(
    Scatter3DRenderer *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int Scatter3DRenderer::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN17Scatter3DRenderer11qt_metacallEN11QMetaObject4CallEiPPv(
    Scatter3DRenderer *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString Scatter3DRenderer::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN17Scatter3DRenderer2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(Scatter3DRenderer::tr(s, c, n));
}

//  Scatter3DRenderer::~Scatter3DRenderer()
extern "C" Q_DECL_EXPORT
void ritual_ZN17Scatter3DRendererD1Ev(Scatter3DRenderer *self) {
  delete self;
}

//  void Scatter3DRenderer::updateData()
extern "C" Q_DECL_EXPORT
void ritual_ZN17Scatter3DRenderer10updateDataEv(Scatter3DRenderer *self) {
  self->updateData();
}

//  void Scatter3DRenderer::updateSeries(const QList<QAbstract3DSeries *>
//      &seriesList)
extern "C" Q_DECL_EXPORT
void ritual_ZN17Scatter3DRenderer12updateSeriesERK5QListIP17QAbstract3DSeriesE(
    Scatter3DRenderer *self,
    const QList<QAbstract3DSeries *> *seriesList) {
  self->updateSeries(*seriesList);
}

//  SeriesRenderCache *Scatter3DRenderer::createNewCache(QAbstract3DSeries
//      *series)
extern "C" Q_DECL_EXPORT
SeriesRenderCache *ritual_ZN17Scatter3DRenderer14createNewCacheEP17QAbstract3DSeries(
    Scatter3DRenderer *self,
    QAbstract3DSeries *series) {
  return self->createNewCache(series);
}

//  void Scatter3DRenderer::updateItems(const
//      QList<Scatter3DController::ChangeItem> &items)
extern "C" Q_DECL_EXPORT
void ritual_ZN17Scatter3DRenderer11updateItemsERK5QListIN19Scatter3DController10ChangeItemEE(
    Scatter3DRenderer *self,
    const QList<Scatter3DController::ChangeItem> *items) {
  self->updateItems(*items);
}

//  void Scatter3DRenderer::updateScene(Q3DScene *scene)
extern "C" Q_DECL_EXPORT
void ritual_ZN17Scatter3DRenderer11updateSceneEP8Q3DScene(
    Scatter3DRenderer *self,
    Q3DScene *scene) {
  self->updateScene(scene);
}

//  void Scatter3DRenderer::updateAxisLabels(QAbstract3DAxis::AxisOrientation
//      orientation, const QStringList &labels)
extern "C" Q_DECL_EXPORT
void ritual_ZN17Scatter3DRenderer16updateAxisLabelsEN15QAbstract3DAxis15AxisOrientationERK5QListI7QStringE(
    Scatter3DRenderer *self,
    QAbstract3DAxis::AxisOrientation orientation,
    const QList<QString> *labels) {
  self->updateAxisLabels(orientation, *labels);
}

//  void Scatter3DRenderer::updateAxisTitleVisibility(QAbstract3DAxis::AxisOr
//      ientation orientation, bool visible)
extern "C" Q_DECL_EXPORT
void ritual_ZN17Scatter3DRenderer25updateAxisTitleVisibilityEN15QAbstract3DAxis15AxisOrientationEb(
    Scatter3DRenderer *self,
    QAbstract3DAxis::AxisOrientation orientation,
    bool visible) {
  self->updateAxisTitleVisibility(orientation, visible);
}

//  void Scatter3DRenderer::updateOptimizationHint(QAbstract3DGraph::Optimiza
//      tionHints hint)
extern "C" Q_DECL_EXPORT
void ritual_ZN17Scatter3DRenderer22updateOptimizationHintE6QFlagsIN16QAbstract3DGraph16OptimizationHintEE(
    Scatter3DRenderer *self,
    int hint) {
  self->updateOptimizationHint(
      QFlags<QAbstract3DGraph::OptimizationHint>::fromInt(hint));
}

//  void Scatter3DRenderer::updateMargin(float margin)
extern "C" Q_DECL_EXPORT
void ritual_ZN17Scatter3DRenderer12updateMarginEf(
    Scatter3DRenderer *self,
    float margin) {
  self->updateMargin(margin);
}

//  QVector3D Scatter3DRenderer::convertPositionToTranslation(const QVector3D
//      &position, bool isAbsolute)
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZN17Scatter3DRenderer28convertPositionToTranslationERK9QVector3Db(
    Scatter3DRenderer *self,
    const QVector3D *position,
    bool isAbsolute) {
  return new QVector3D(
      self->convertPositionToTranslation(
          *position,
          isAbsolute));
}

//  int Scatter3DRenderer::clickedIndex() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK17Scatter3DRenderer12clickedIndexEv(
    const Scatter3DRenderer *self) {
  return self->clickedIndex();
}

//  void Scatter3DRenderer::resetClickedStatus()
extern "C" Q_DECL_EXPORT
void ritual_ZN17Scatter3DRenderer18resetClickedStatusEv(
    Scatter3DRenderer *self) {
  self->resetClickedStatus();
}

//  void Scatter3DRenderer::render(GLuint defaultFboHandle)
extern "C" Q_DECL_EXPORT
void ritual_ZN17Scatter3DRenderer6renderEj(
    Scatter3DRenderer *self,
    GLuint defaultFboHandle) {
  self->render(defaultFboHandle);
}

//  void Scatter3DRenderer::updateSelectedItem(int index, QScatter3DSeries
//      *series)
extern "C" Q_DECL_EXPORT
void ritual_ZN17Scatter3DRenderer18updateSelectedItemEiP16QScatter3DSeries(
    Scatter3DRenderer *self,
    int index,
    QScatter3DSeries *series) {
  self->updateSelectedItem(index, series);
}

//  void Scatter3DRenderer::contextCleanup()
extern "C" Q_DECL_EXPORT
void ritual_ZN17Scatter3DRenderer14contextCleanupEv(
    Scatter3DRenderer *self) {
  self->contextCleanup();
}

//  void Scatter3DRenderer::initializeOpenGL()
extern "C" Q_DECL_EXPORT
void ritual_ZN17Scatter3DRenderer16initializeOpenGLEv(
    Scatter3DRenderer *self) {
  self->initializeOpenGL();
}

//  void Scatter3DRenderer::fixCameraTarget(QVector3D &target)
extern "C" Q_DECL_EXPORT
void ritual_ZN17Scatter3DRenderer15fixCameraTargetER9QVector3D(
    Scatter3DRenderer *self,
    QVector3D *target) {
  self->fixCameraTarget(*target);
}

//  void Scatter3DRenderer::getVisibleItemBounds(QVector3D &minBounds,
//      QVector3D &maxBounds)
extern "C" Q_DECL_EXPORT
void ritual_ZN17Scatter3DRenderer20getVisibleItemBoundsER9QVector3DS1_(
    Scatter3DRenderer *self,
    QVector3D *minBounds,
    QVector3D *maxBounds) {
  self->getVisibleItemBounds(*minBounds, *maxBounds);
}

//  void Scatter3DRenderer::initShaders(const QString &vertexShader, const
//      QString &fragmentShader)
extern "C" Q_DECL_EXPORT
void ritual_ZN17Scatter3DRenderer11initShadersERK7QStringS2_(
    Scatter3DRenderer *self,
    const QString *vertexShader,
    const QString *fragmentShader) {
  self->initShaders(*vertexShader, *fragmentShader);
}

//  void Scatter3DRenderer::initGradientShaders(const QString &vertexShader,
//      const QString &fragmentShader)
extern "C" Q_DECL_EXPORT
void ritual_ZN17Scatter3DRenderer19initGradientShadersERK7QStringS2_(
    Scatter3DRenderer *self,
    const QString *vertexShader,
    const QString *fragmentShader) {
  self->initGradientShaders(*vertexShader, *fragmentShader);
}

//  void Scatter3DRenderer::initStaticSelectedItemShaders(const QString
//      &vertexShader, const QString &fragmentShader, const QString
//      &gradientVertexShader, const QString &gradientFragmentShader)
extern "C" Q_DECL_EXPORT
void ritual_ZN17Scatter3DRenderer29initStaticSelectedItemShadersERK7QStringS2_S2_S2_(
    Scatter3DRenderer *self,
    const QString *vertexShader,
    const QString *fragmentShader,
    const QString *gradientVertexShader,
    const QString *gradientFragmentShader) {
  self->initStaticSelectedItemShaders(
      *vertexShader,
      *fragmentShader,
      *gradientVertexShader,
      *gradientFragmentShader);
}

//  void
//      Scatter3DRenderer::updateShadowQuality(QAbstract3DGraph::ShadowQualit
//      y quality)
extern "C" Q_DECL_EXPORT
void ritual_ZN17Scatter3DRenderer19updateShadowQualityEN16QAbstract3DGraph13ShadowQualityE(
    Scatter3DRenderer *self,
    QAbstract3DGraph::ShadowQuality quality) {
  self->updateShadowQuality(quality);
}

//  void Scatter3DRenderer::updateTextures()
extern "C" Q_DECL_EXPORT
void ritual_ZN17Scatter3DRenderer14updateTexturesEv(
    Scatter3DRenderer *self) {
  self->updateTextures();
}

//  void Scatter3DRenderer::fixMeshFileName(QString &fileName,
//      QAbstract3DSeries::Mesh mesh)
extern "C" Q_DECL_EXPORT
void ritual_ZN17Scatter3DRenderer15fixMeshFileNameER7QStringN17QAbstract3DSeries4MeshE(
    Scatter3DRenderer *self,
    QString *fileName,
    QAbstract3DSeries::Mesh mesh) {
  self->fixMeshFileName(*fileName, mesh);
}

//  void Scatter3DRenderer::drawScene(GLuint defaultFboHandle)
extern "C" Q_DECL_EXPORT
void ritual_ZN17Scatter3DRenderer9drawSceneEj(
    Scatter3DRenderer *self,
    GLuint defaultFboHandle) {
  self->drawScene(defaultFboHandle);
}

//  void Scatter3DRenderer::drawLabels(bool drawSelection, const Q3DCamera
//      *activeCamera, const QMatrix4x4 &viewMatrix, const QMatrix4x4
//      &projectionMatrix)
extern "C" Q_DECL_EXPORT
void ritual_ZN17Scatter3DRenderer10drawLabelsEbPK9Q3DCameraRK10QMatrix4x4S5_(
    Scatter3DRenderer *self,
    bool drawSelection,
    const Q3DCamera *activeCamera,
    const QMatrix4x4 *viewMatrix,
    const QMatrix4x4 *projectionMatrix) {
  self->drawLabels(
      drawSelection,
      activeCamera,
      *viewMatrix,
      *projectionMatrix);
}

//  void Scatter3DRenderer::loadBackgroundMesh()
extern "C" Q_DECL_EXPORT
void ritual_ZN17Scatter3DRenderer18loadBackgroundMeshEv(
    Scatter3DRenderer *self) {
  self->loadBackgroundMesh();
}

//  void Scatter3DRenderer::initSelectionShader()
extern "C" Q_DECL_EXPORT
void ritual_ZN17Scatter3DRenderer19initSelectionShaderEv(
    Scatter3DRenderer *self) {
  self->initSelectionShader();
}

//  void Scatter3DRenderer::initBackgroundShaders(const QString
//      &vertexShader, const QString &fragmentShader)
extern "C" Q_DECL_EXPORT
void ritual_ZN17Scatter3DRenderer21initBackgroundShadersERK7QStringS2_(
    Scatter3DRenderer *self,
    const QString *vertexShader,
    const QString *fragmentShader) {
  self->initBackgroundShaders(*vertexShader, *fragmentShader);
}

//  void Scatter3DRenderer::initStaticPointShaders(const QString
//      &vertexShader, const QString &fragmentShader)
extern "C" Q_DECL_EXPORT
void ritual_ZN17Scatter3DRenderer22initStaticPointShadersERK7QStringS2_(
    Scatter3DRenderer *self,
    const QString *vertexShader,
    const QString *fragmentShader) {
  self->initStaticPointShaders(*vertexShader, *fragmentShader);
}

//  void Scatter3DRenderer::initSelectionBuffer()
extern "C" Q_DECL_EXPORT
void ritual_ZN17Scatter3DRenderer19initSelectionBufferEv(
    Scatter3DRenderer *self) {
  self->initSelectionBuffer();
}

//  void Scatter3DRenderer::initDepthShader()
extern "C" Q_DECL_EXPORT
void ritual_ZN17Scatter3DRenderer15initDepthShaderEv(
    Scatter3DRenderer *self) {
  self->initDepthShader();
}

//  void Scatter3DRenderer::updateDepthBuffer()
extern "C" Q_DECL_EXPORT
void ritual_ZN17Scatter3DRenderer17updateDepthBufferEv(
    Scatter3DRenderer *self) {
  self->updateDepthBuffer();
}

//  void Scatter3DRenderer::initPointShader()
extern "C" Q_DECL_EXPORT
void ritual_ZN17Scatter3DRenderer15initPointShaderEv(
    Scatter3DRenderer *self) {
  self->initPointShader();
}

//  void Scatter3DRenderer::calculateTranslation(ScatterRenderItem &item)
extern "C" Q_DECL_EXPORT
void ritual_ZN17Scatter3DRenderer20calculateTranslationER17ScatterRenderItem(
    Scatter3DRenderer *self,
    ScatterRenderItem *item) {
  self->calculateTranslation(*item);
}

//  void Scatter3DRenderer::calculateSceneScalingFactors()
extern "C" Q_DECL_EXPORT
void ritual_ZN17Scatter3DRenderer28calculateSceneScalingFactorsEv(
    Scatter3DRenderer *self) {
  self->calculateSceneScalingFactors();
}

//  void Scatter3DRenderer::updateRenderItem(const QScatterDataItem
//      &dataItem, ScatterRenderItem &renderItem)
extern "C" Q_DECL_EXPORT
void ritual_ZN17Scatter3DRenderer16updateRenderItemERK16QScatterDataItemR17ScatterRenderItem(
    Scatter3DRenderer *self,
    const QScatterDataItem *dataItem,
    ScatterRenderItem *renderItem) {
  self->updateRenderItem(*dataItem, *renderItem);
}

//  a Python function taken by a CuteScatter3DRenderer, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Scatter3DRenderer(
    Scatter3DRenderer *self,
    const char *key,
    void *call) {
  return static_cast<CuteScatter3DRenderer *>(self)->take(key, call);
}

//  the method list moc wrote for Scatter3DRenderer, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_Scatter3DRenderer() {
  return &Scatter3DRenderer::staticMetaObject;
}

//  void Scatter3DRenderer::updateData()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17Scatter3DRenderer10updateDataEv(
    Scatter3DRenderer *self) {
  self->Scatter3DRenderer::updateData();
}

//  SeriesRenderCache *Scatter3DRenderer::createNewCache(QAbstract3DSeries
//      *series)
extern "C" Q_DECL_EXPORT
SeriesRenderCache *ritual_own_ZN17Scatter3DRenderer14createNewCacheEP17QAbstract3DSeries(
    Scatter3DRenderer *self,
    QAbstract3DSeries *series) {
  return self->Scatter3DRenderer::createNewCache(series);
}

//  void Scatter3DRenderer::updateScene(Q3DScene *scene)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17Scatter3DRenderer11updateSceneEP8Q3DScene(
    Scatter3DRenderer *self,
    Q3DScene *scene) {
  self->Scatter3DRenderer::updateScene(scene);
}

//  void Scatter3DRenderer::updateAxisTitleVisibility(QAbstract3DAxis::AxisOr
//      ientation orientation, bool visible)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17Scatter3DRenderer25updateAxisTitleVisibilityEN15QAbstract3DAxis15AxisOrientationEb(
    Scatter3DRenderer *self,
    QAbstract3DAxis::AxisOrientation orientation,
    bool visible) {
  self->Scatter3DRenderer::updateAxisTitleVisibility(orientation, visible);
}

//  void Scatter3DRenderer::updateOptimizationHint(QAbstract3DGraph::Optimiza
//      tionHints hint)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17Scatter3DRenderer22updateOptimizationHintE6QFlagsIN16QAbstract3DGraph16OptimizationHintEE(
    Scatter3DRenderer *self,
    int hint) {
  self->Scatter3DRenderer::updateOptimizationHint(
      QFlags<QAbstract3DGraph::OptimizationHint>::fromInt(hint));
}

//  void Scatter3DRenderer::updateMargin(float margin)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17Scatter3DRenderer12updateMarginEf(
    Scatter3DRenderer *self,
    float margin) {
  self->Scatter3DRenderer::updateMargin(margin);
}

//  QVector3D Scatter3DRenderer::convertPositionToTranslation(const QVector3D
//      &position, bool isAbsolute)
extern "C" Q_DECL_EXPORT
QVector3D *ritual_own_ZN17Scatter3DRenderer28convertPositionToTranslationERK9QVector3Db(
    Scatter3DRenderer *self,
    const QVector3D *position,
    bool isAbsolute) {
  return new QVector3D(
      self->Scatter3DRenderer::convertPositionToTranslation(
          *position,
          isAbsolute));
}

//  void Scatter3DRenderer::render(GLuint defaultFboHandle)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17Scatter3DRenderer6renderEj(
    Scatter3DRenderer *self,
    GLuint defaultFboHandle) {
  self->Scatter3DRenderer::render(defaultFboHandle);
}

//  void Scatter3DRenderer::contextCleanup()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17Scatter3DRenderer14contextCleanupEv(
    Scatter3DRenderer *self) {
  static_cast<OwnScatter3DRenderer *>(self)->OwnScatter3DRenderer::contextCleanup();
}

//  void Scatter3DRenderer::initializeOpenGL()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17Scatter3DRenderer16initializeOpenGLEv(
    Scatter3DRenderer *self) {
  static_cast<OwnScatter3DRenderer *>(self)->OwnScatter3DRenderer::initializeOpenGL();
}

//  void Scatter3DRenderer::initShaders(const QString &vertexShader, const
//      QString &fragmentShader)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17Scatter3DRenderer11initShadersERK7QStringS2_(
    Scatter3DRenderer *self,
    const QString *vertexShader,
    const QString *fragmentShader) {
  self->Scatter3DRenderer::initShaders(*vertexShader, *fragmentShader);
}

//  void Scatter3DRenderer::initGradientShaders(const QString &vertexShader,
//      const QString &fragmentShader)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17Scatter3DRenderer19initGradientShadersERK7QStringS2_(
    Scatter3DRenderer *self,
    const QString *vertexShader,
    const QString *fragmentShader) {
  self->Scatter3DRenderer::initGradientShaders(
      *vertexShader,
      *fragmentShader);
}

//  void Scatter3DRenderer::initStaticSelectedItemShaders(const QString
//      &vertexShader, const QString &fragmentShader, const QString
//      &gradientVertexShader, const QString &gradientFragmentShader)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17Scatter3DRenderer29initStaticSelectedItemShadersERK7QStringS2_S2_S2_(
    Scatter3DRenderer *self,
    const QString *vertexShader,
    const QString *fragmentShader,
    const QString *gradientVertexShader,
    const QString *gradientFragmentShader) {
  self->Scatter3DRenderer::initStaticSelectedItemShaders(
      *vertexShader,
      *fragmentShader,
      *gradientVertexShader,
      *gradientFragmentShader);
}

//  void
//      Scatter3DRenderer::updateShadowQuality(QAbstract3DGraph::ShadowQualit
//      y quality)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17Scatter3DRenderer19updateShadowQualityEN16QAbstract3DGraph13ShadowQualityE(
    Scatter3DRenderer *self,
    QAbstract3DGraph::ShadowQuality quality) {
  self->Scatter3DRenderer::updateShadowQuality(quality);
}

//  void Scatter3DRenderer::updateTextures()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17Scatter3DRenderer14updateTexturesEv(
    Scatter3DRenderer *self) {
  self->Scatter3DRenderer::updateTextures();
}

//  void Scatter3DRenderer::initBackgroundShaders(const QString
//      &vertexShader, const QString &fragmentShader)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17Scatter3DRenderer21initBackgroundShadersERK7QStringS2_(
    Scatter3DRenderer *self,
    const QString *vertexShader,
    const QString *fragmentShader) {
  self->Scatter3DRenderer::initBackgroundShaders(
      *vertexShader,
      *fragmentShader);
}

//  void Scatter3DRenderer::initSelectionBuffer()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17Scatter3DRenderer19initSelectionBufferEv(
    Scatter3DRenderer *self) {
  self->Scatter3DRenderer::initSelectionBuffer();
}

//  void Scatter3DRenderer::updateDepthBuffer()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17Scatter3DRenderer17updateDepthBufferEv(
    Scatter3DRenderer *self) {
  self->Scatter3DRenderer::updateDepthBuffer();
}

//  void Scatter3DRenderer::selectionColorToSeriesAndIndex(const QVector4D
//      &color, int &index, QAbstract3DSeries *&series)
extern "C" Q_DECL_EXPORT
void ritual_ZN17Scatter3DRenderer30selectionColorToSeriesAndIndexERK9QVector4DRiRP17QAbstract3DSeries(
    Scatter3DRenderer *self,
    const QVector4D *color,
    int *index,
    QAbstract3DSeries **series) {
  self->selectionColorToSeriesAndIndex(*color, *index, *series);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtDataVisualization/6.12.0/QtDataVisualization/private/scatterrenderitem_p.h>

//  reads the data member ScatterRenderItem *
//      Scatter3DRenderer::m_selectedItem
extern "C" Q_DECL_EXPORT
ScatterRenderItem *ritual_get_17Scatter3DRenderer14m_selectedItem(
    Scatter3DRenderer *self) {
  return self->m_selectedItem;
}

//  writes the data member ScatterRenderItem *
//      Scatter3DRenderer::m_selectedItem
extern "C" Q_DECL_EXPORT
void ritual_set_17Scatter3DRenderer14m_selectedItem(
    Scatter3DRenderer *self,
    ScatterRenderItem *value) {
  self->m_selectedItem = value;
}

//  reads the data member bool Scatter3DRenderer::m_updateLabels
extern "C" Q_DECL_EXPORT
bool ritual_get_17Scatter3DRenderer14m_updateLabels(
    Scatter3DRenderer *self) {
  return self->m_updateLabels;
}

//  writes the data member bool Scatter3DRenderer::m_updateLabels
extern "C" Q_DECL_EXPORT
void ritual_set_17Scatter3DRenderer14m_updateLabels(
    Scatter3DRenderer *self,
    bool value) {
  self->m_updateLabels = value;
}

//  reads the data member ShaderHelper * Scatter3DRenderer::m_dotShader
extern "C" Q_DECL_EXPORT
ShaderHelper *ritual_get_17Scatter3DRenderer11m_dotShader(
    Scatter3DRenderer *self) {
  return self->m_dotShader;
}

//  writes the data member ShaderHelper * Scatter3DRenderer::m_dotShader
extern "C" Q_DECL_EXPORT
void ritual_set_17Scatter3DRenderer11m_dotShader(
    Scatter3DRenderer *self,
    ShaderHelper *value) {
  self->m_dotShader = value;
}

//  reads the data member ShaderHelper *
//      Scatter3DRenderer::m_dotGradientShader
extern "C" Q_DECL_EXPORT
ShaderHelper *ritual_get_17Scatter3DRenderer19m_dotGradientShader(
    Scatter3DRenderer *self) {
  return self->m_dotGradientShader;
}

//  writes the data member ShaderHelper *
//      Scatter3DRenderer::m_dotGradientShader
extern "C" Q_DECL_EXPORT
void ritual_set_17Scatter3DRenderer19m_dotGradientShader(
    Scatter3DRenderer *self,
    ShaderHelper *value) {
  self->m_dotGradientShader = value;
}

//  reads the data member ShaderHelper *
//      Scatter3DRenderer::m_staticSelectedItemGradientShader
extern "C" Q_DECL_EXPORT
ShaderHelper *ritual_get_17Scatter3DRenderer34m_staticSelectedItemGradientShader(
    Scatter3DRenderer *self) {
  return self->m_staticSelectedItemGradientShader;
}

//  writes the data member ShaderHelper *
//      Scatter3DRenderer::m_staticSelectedItemGradientShader
extern "C" Q_DECL_EXPORT
void ritual_set_17Scatter3DRenderer34m_staticSelectedItemGradientShader(
    Scatter3DRenderer *self,
    ShaderHelper *value) {
  self->m_staticSelectedItemGradientShader = value;
}

//  reads the data member ShaderHelper *
//      Scatter3DRenderer::m_staticSelectedItemShader
extern "C" Q_DECL_EXPORT
ShaderHelper *ritual_get_17Scatter3DRenderer26m_staticSelectedItemShader(
    Scatter3DRenderer *self) {
  return self->m_staticSelectedItemShader;
}

//  writes the data member ShaderHelper *
//      Scatter3DRenderer::m_staticSelectedItemShader
extern "C" Q_DECL_EXPORT
void ritual_set_17Scatter3DRenderer26m_staticSelectedItemShader(
    Scatter3DRenderer *self,
    ShaderHelper *value) {
  self->m_staticSelectedItemShader = value;
}

//  reads the data member ShaderHelper * Scatter3DRenderer::m_pointShader
extern "C" Q_DECL_EXPORT
ShaderHelper *ritual_get_17Scatter3DRenderer13m_pointShader(
    Scatter3DRenderer *self) {
  return self->m_pointShader;
}

//  writes the data member ShaderHelper * Scatter3DRenderer::m_pointShader
extern "C" Q_DECL_EXPORT
void ritual_set_17Scatter3DRenderer13m_pointShader(
    Scatter3DRenderer *self,
    ShaderHelper *value) {
  self->m_pointShader = value;
}

//  reads the data member ShaderHelper * Scatter3DRenderer::m_depthShader
extern "C" Q_DECL_EXPORT
ShaderHelper *ritual_get_17Scatter3DRenderer13m_depthShader(
    Scatter3DRenderer *self) {
  return self->m_depthShader;
}

//  writes the data member ShaderHelper * Scatter3DRenderer::m_depthShader
extern "C" Q_DECL_EXPORT
void ritual_set_17Scatter3DRenderer13m_depthShader(
    Scatter3DRenderer *self,
    ShaderHelper *value) {
  self->m_depthShader = value;
}

//  reads the data member ShaderHelper * Scatter3DRenderer::m_selectionShader
extern "C" Q_DECL_EXPORT
ShaderHelper *ritual_get_17Scatter3DRenderer17m_selectionShader(
    Scatter3DRenderer *self) {
  return self->m_selectionShader;
}

//  writes the data member ShaderHelper *
//      Scatter3DRenderer::m_selectionShader
extern "C" Q_DECL_EXPORT
void ritual_set_17Scatter3DRenderer17m_selectionShader(
    Scatter3DRenderer *self,
    ShaderHelper *value) {
  self->m_selectionShader = value;
}

//  reads the data member ShaderHelper *
//      Scatter3DRenderer::m_backgroundShader
extern "C" Q_DECL_EXPORT
ShaderHelper *ritual_get_17Scatter3DRenderer18m_backgroundShader(
    Scatter3DRenderer *self) {
  return self->m_backgroundShader;
}

//  writes the data member ShaderHelper *
//      Scatter3DRenderer::m_backgroundShader
extern "C" Q_DECL_EXPORT
void ritual_set_17Scatter3DRenderer18m_backgroundShader(
    Scatter3DRenderer *self,
    ShaderHelper *value) {
  self->m_backgroundShader = value;
}

//  reads the data member ShaderHelper *
//      Scatter3DRenderer::m_staticGradientPointShader
extern "C" Q_DECL_EXPORT
ShaderHelper *ritual_get_17Scatter3DRenderer27m_staticGradientPointShader(
    Scatter3DRenderer *self) {
  return self->m_staticGradientPointShader;
}

//  writes the data member ShaderHelper *
//      Scatter3DRenderer::m_staticGradientPointShader
extern "C" Q_DECL_EXPORT
void ritual_set_17Scatter3DRenderer27m_staticGradientPointShader(
    Scatter3DRenderer *self,
    ShaderHelper *value) {
  self->m_staticGradientPointShader = value;
}

//  reads the data member GLuint Scatter3DRenderer::m_bgrTexture
extern "C" Q_DECL_EXPORT
GLuint ritual_get_17Scatter3DRenderer12m_bgrTexture(
    Scatter3DRenderer *self) {
  return self->m_bgrTexture;
}

//  writes the data member GLuint Scatter3DRenderer::m_bgrTexture
extern "C" Q_DECL_EXPORT
void ritual_set_17Scatter3DRenderer12m_bgrTexture(
    Scatter3DRenderer *self,
    GLuint value) {
  self->m_bgrTexture = value;
}

//  reads the data member GLuint Scatter3DRenderer::m_selectionTexture
extern "C" Q_DECL_EXPORT
GLuint ritual_get_17Scatter3DRenderer18m_selectionTexture(
    Scatter3DRenderer *self) {
  return self->m_selectionTexture;
}

//  writes the data member GLuint Scatter3DRenderer::m_selectionTexture
extern "C" Q_DECL_EXPORT
void ritual_set_17Scatter3DRenderer18m_selectionTexture(
    Scatter3DRenderer *self,
    GLuint value) {
  self->m_selectionTexture = value;
}

//  reads the data member GLuint Scatter3DRenderer::m_depthFrameBuffer
extern "C" Q_DECL_EXPORT
GLuint ritual_get_17Scatter3DRenderer18m_depthFrameBuffer(
    Scatter3DRenderer *self) {
  return self->m_depthFrameBuffer;
}

//  writes the data member GLuint Scatter3DRenderer::m_depthFrameBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_17Scatter3DRenderer18m_depthFrameBuffer(
    Scatter3DRenderer *self,
    GLuint value) {
  self->m_depthFrameBuffer = value;
}

//  reads the data member GLuint Scatter3DRenderer::m_selectionFrameBuffer
extern "C" Q_DECL_EXPORT
GLuint ritual_get_17Scatter3DRenderer22m_selectionFrameBuffer(
    Scatter3DRenderer *self) {
  return self->m_selectionFrameBuffer;
}

//  writes the data member GLuint Scatter3DRenderer::m_selectionFrameBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_17Scatter3DRenderer22m_selectionFrameBuffer(
    Scatter3DRenderer *self,
    GLuint value) {
  self->m_selectionFrameBuffer = value;
}

//  reads the data member GLuint Scatter3DRenderer::m_selectionDepthBuffer
extern "C" Q_DECL_EXPORT
GLuint ritual_get_17Scatter3DRenderer22m_selectionDepthBuffer(
    Scatter3DRenderer *self) {
  return self->m_selectionDepthBuffer;
}

//  writes the data member GLuint Scatter3DRenderer::m_selectionDepthBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_17Scatter3DRenderer22m_selectionDepthBuffer(
    Scatter3DRenderer *self,
    GLuint value) {
  self->m_selectionDepthBuffer = value;
}

//  reads the data member GLfloat Scatter3DRenderer::m_shadowQualityToShader
extern "C" Q_DECL_EXPORT
GLfloat ritual_get_17Scatter3DRenderer23m_shadowQualityToShader(
    Scatter3DRenderer *self) {
  return self->m_shadowQualityToShader;
}

//  writes the data member GLfloat Scatter3DRenderer::m_shadowQualityToShader
extern "C" Q_DECL_EXPORT
void ritual_set_17Scatter3DRenderer23m_shadowQualityToShader(
    Scatter3DRenderer *self,
    GLfloat value) {
  self->m_shadowQualityToShader = value;
}

//  reads the data member GLint Scatter3DRenderer::m_shadowQualityMultiplier
extern "C" Q_DECL_EXPORT
GLint ritual_get_17Scatter3DRenderer25m_shadowQualityMultiplier(
    Scatter3DRenderer *self) {
  return self->m_shadowQualityMultiplier;
}

//  writes the data member GLint Scatter3DRenderer::m_shadowQualityMultiplier
extern "C" Q_DECL_EXPORT
void ritual_set_17Scatter3DRenderer25m_shadowQualityMultiplier(
    Scatter3DRenderer *self,
    GLint value) {
  self->m_shadowQualityMultiplier = value;
}

//  reads the data member float Scatter3DRenderer::m_scaleX
extern "C" Q_DECL_EXPORT
float ritual_get_17Scatter3DRenderer8m_scaleX(Scatter3DRenderer *self) {
  return self->m_scaleX;
}

//  writes the data member float Scatter3DRenderer::m_scaleX
extern "C" Q_DECL_EXPORT
void ritual_set_17Scatter3DRenderer8m_scaleX(
    Scatter3DRenderer *self,
    float value) {
  self->m_scaleX = value;
}

//  reads the data member float Scatter3DRenderer::m_scaleY
extern "C" Q_DECL_EXPORT
float ritual_get_17Scatter3DRenderer8m_scaleY(Scatter3DRenderer *self) {
  return self->m_scaleY;
}

//  writes the data member float Scatter3DRenderer::m_scaleY
extern "C" Q_DECL_EXPORT
void ritual_set_17Scatter3DRenderer8m_scaleY(
    Scatter3DRenderer *self,
    float value) {
  self->m_scaleY = value;
}

//  reads the data member float Scatter3DRenderer::m_scaleZ
extern "C" Q_DECL_EXPORT
float ritual_get_17Scatter3DRenderer8m_scaleZ(Scatter3DRenderer *self) {
  return self->m_scaleZ;
}

//  writes the data member float Scatter3DRenderer::m_scaleZ
extern "C" Q_DECL_EXPORT
void ritual_set_17Scatter3DRenderer8m_scaleZ(
    Scatter3DRenderer *self,
    float value) {
  self->m_scaleZ = value;
}

//  reads the data member int Scatter3DRenderer::m_selectedItemIndex
extern "C" Q_DECL_EXPORT
int ritual_get_17Scatter3DRenderer19m_selectedItemIndex(
    Scatter3DRenderer *self) {
  return self->m_selectedItemIndex;
}

//  writes the data member int Scatter3DRenderer::m_selectedItemIndex
extern "C" Q_DECL_EXPORT
void ritual_set_17Scatter3DRenderer19m_selectedItemIndex(
    Scatter3DRenderer *self,
    int value) {
  self->m_selectedItemIndex = value;
}

//  reads the data member ScatterSeriesRenderCache *
//      Scatter3DRenderer::m_selectedSeriesCache
extern "C" Q_DECL_EXPORT
ScatterSeriesRenderCache *ritual_get_17Scatter3DRenderer21m_selectedSeriesCache(
    Scatter3DRenderer *self) {
  return self->m_selectedSeriesCache;
}

//  writes the data member ScatterSeriesRenderCache *
//      Scatter3DRenderer::m_selectedSeriesCache
extern "C" Q_DECL_EXPORT
void ritual_set_17Scatter3DRenderer21m_selectedSeriesCache(
    Scatter3DRenderer *self,
    ScatterSeriesRenderCache *value) {
  self->m_selectedSeriesCache = value;
}

//  reads the data member ScatterSeriesRenderCache *
//      Scatter3DRenderer::m_oldSelectedSeriesCache
extern "C" Q_DECL_EXPORT
ScatterSeriesRenderCache *ritual_get_17Scatter3DRenderer24m_oldSelectedSeriesCache(
    Scatter3DRenderer *self) {
  return self->m_oldSelectedSeriesCache;
}

//  writes the data member ScatterSeriesRenderCache *
//      Scatter3DRenderer::m_oldSelectedSeriesCache
extern "C" Q_DECL_EXPORT
void ritual_set_17Scatter3DRenderer24m_oldSelectedSeriesCache(
    Scatter3DRenderer *self,
    ScatterSeriesRenderCache *value) {
  self->m_oldSelectedSeriesCache = value;
}

//  reads the data member GLfloat Scatter3DRenderer::m_dotSizeScale
extern "C" Q_DECL_EXPORT
GLfloat ritual_get_17Scatter3DRenderer14m_dotSizeScale(
    Scatter3DRenderer *self) {
  return self->m_dotSizeScale;
}

//  writes the data member GLfloat Scatter3DRenderer::m_dotSizeScale
extern "C" Q_DECL_EXPORT
void ritual_set_17Scatter3DRenderer14m_dotSizeScale(
    Scatter3DRenderer *self,
    GLfloat value) {
  self->m_dotSizeScale = value;
}

//  reads the data member ScatterRenderItem
//      Scatter3DRenderer::m_dummyRenderItem
extern "C" Q_DECL_EXPORT
ScatterRenderItem *ritual_get_17Scatter3DRenderer17m_dummyRenderItem(
    Scatter3DRenderer *self) {
  return &self->m_dummyRenderItem;
}

//  writes the data member ScatterRenderItem
//      Scatter3DRenderer::m_dummyRenderItem
extern "C" Q_DECL_EXPORT
void ritual_set_17Scatter3DRenderer17m_dummyRenderItem(
    Scatter3DRenderer *self,
    const ScatterRenderItem *value) {
  self->m_dummyRenderItem = *value;
}

//  reads the data member GLfloat Scatter3DRenderer::m_maxItemSize
extern "C" Q_DECL_EXPORT
GLfloat ritual_get_17Scatter3DRenderer13m_maxItemSize(
    Scatter3DRenderer *self) {
  return self->m_maxItemSize;
}

//  writes the data member GLfloat Scatter3DRenderer::m_maxItemSize
extern "C" Q_DECL_EXPORT
void ritual_set_17Scatter3DRenderer13m_maxItemSize(
    Scatter3DRenderer *self,
    GLfloat value) {
  self->m_maxItemSize = value;
}

//  reads the data member int Scatter3DRenderer::m_clickedIndex
extern "C" Q_DECL_EXPORT
int ritual_get_17Scatter3DRenderer14m_clickedIndex(Scatter3DRenderer *self) {
  return self->m_clickedIndex;
}

//  writes the data member int Scatter3DRenderer::m_clickedIndex
extern "C" Q_DECL_EXPORT
void ritual_set_17Scatter3DRenderer14m_clickedIndex(
    Scatter3DRenderer *self,
    int value) {
  self->m_clickedIndex = value;
}

//  reads the data member bool Scatter3DRenderer::m_havePointSeries
extern "C" Q_DECL_EXPORT
bool ritual_get_17Scatter3DRenderer17m_havePointSeries(
    Scatter3DRenderer *self) {
  return self->m_havePointSeries;
}

//  writes the data member bool Scatter3DRenderer::m_havePointSeries
extern "C" Q_DECL_EXPORT
void ritual_set_17Scatter3DRenderer17m_havePointSeries(
    Scatter3DRenderer *self,
    bool value) {
  self->m_havePointSeries = value;
}

//  reads the data member bool Scatter3DRenderer::m_haveMeshSeries
extern "C" Q_DECL_EXPORT
bool ritual_get_17Scatter3DRenderer16m_haveMeshSeries(
    Scatter3DRenderer *self) {
  return self->m_haveMeshSeries;
}

//  writes the data member bool Scatter3DRenderer::m_haveMeshSeries
extern "C" Q_DECL_EXPORT
void ritual_set_17Scatter3DRenderer16m_haveMeshSeries(
    Scatter3DRenderer *self,
    bool value) {
  self->m_haveMeshSeries = value;
}

//  reads the data member bool
//      Scatter3DRenderer::m_haveUniformColorMeshSeries
extern "C" Q_DECL_EXPORT
bool ritual_get_17Scatter3DRenderer28m_haveUniformColorMeshSeries(
    Scatter3DRenderer *self) {
  return self->m_haveUniformColorMeshSeries;
}

//  writes the data member bool
//      Scatter3DRenderer::m_haveUniformColorMeshSeries
extern "C" Q_DECL_EXPORT
void ritual_set_17Scatter3DRenderer28m_haveUniformColorMeshSeries(
    Scatter3DRenderer *self,
    bool value) {
  self->m_haveUniformColorMeshSeries = value;
}

//  reads the data member bool Scatter3DRenderer::m_haveGradientMeshSeries
extern "C" Q_DECL_EXPORT
bool ritual_get_17Scatter3DRenderer24m_haveGradientMeshSeries(
    Scatter3DRenderer *self) {
  return self->m_haveGradientMeshSeries;
}

//  writes the data member bool Scatter3DRenderer::m_haveGradientMeshSeries
extern "C" Q_DECL_EXPORT
void ritual_set_17Scatter3DRenderer24m_haveGradientMeshSeries(
    Scatter3DRenderer *self,
    bool value) {
  self->m_haveGradientMeshSeries = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void Scatter3DRenderer::fixCameraTarget(QVector3D &target)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17Scatter3DRenderer15fixCameraTargetER9QVector3D(
    Scatter3DRenderer *self,
    QVector3D *target) {
  static_cast<OwnScatter3DRenderer *>(self)->OwnScatter3DRenderer::fixCameraTarget(
      *target);
}

//  void Scatter3DRenderer::getVisibleItemBounds(QVector3D &minBounds,
//      QVector3D &maxBounds)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17Scatter3DRenderer20getVisibleItemBoundsER9QVector3DS1_(
    Scatter3DRenderer *self,
    QVector3D *minBounds,
    QVector3D *maxBounds) {
  static_cast<OwnScatter3DRenderer *>(self)->OwnScatter3DRenderer::getVisibleItemBounds(
      *minBounds,
      *maxBounds);
}

//  void Scatter3DRenderer::fixMeshFileName(QString &fileName,
//      QAbstract3DSeries::Mesh mesh)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17Scatter3DRenderer15fixMeshFileNameER7QStringN17QAbstract3DSeries4MeshE(
    Scatter3DRenderer *self,
    QString *fileName,
    QAbstract3DSeries::Mesh mesh) {
  self->Scatter3DRenderer::fixMeshFileName(*fileName, mesh);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void Scatter3DRenderer::updateSeries(const QList<QAbstract3DSeries *>
//      &seriesList)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17Scatter3DRenderer12updateSeriesERK5QListIP17QAbstract3DSeriesE(
    Scatter3DRenderer *self,
    const QList<QAbstract3DSeries *> *seriesList) {
  self->Scatter3DRenderer::updateSeries(*seriesList);
}

//  void Scatter3DRenderer::updateAxisLabels(QAbstract3DAxis::AxisOrientation
//      orientation, const QStringList &labels)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17Scatter3DRenderer16updateAxisLabelsEN15QAbstract3DAxis15AxisOrientationERK5QListI7QStringE(
    Scatter3DRenderer *self,
    QAbstract3DAxis::AxisOrientation orientation,
    const QList<QString> *labels) {
  self->Scatter3DRenderer::updateAxisLabels(orientation, *labels);
}
