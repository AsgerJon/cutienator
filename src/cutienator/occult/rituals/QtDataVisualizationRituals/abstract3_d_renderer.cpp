//  Written by dev_tooling.RitualGenerator from the records of QtDataVisualiz
//  ation/6.12.0/QtDataVisualization/private/abstract3drenderer_p.h, Qt
//  6.12.0.
//  Edited by hand on 2026-11-26: added are 1 rituals that lean on what moc
//  writes for a class of the part Qt keeps to itself, whose ritual file
//  carries moc's output, drafted by a copy of the generator that lets those
//  names through. A copy of a meta-object is a second one: 'qobject_cast'
//  between it and Qt's own does not match. Kept as it is when the generator
//  runs again.
#include <QtDataVisualization/6.12.0/QtDataVisualization/private/datavisualizationglobal_p.h>
#include <QtDataVisualization/QtDataVisualization>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDataVisualization/6.12.0/QtDataVisualization/private/abstract3drenderer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDataVisualization/qabstract3dseries.h>
#include <QtDataVisualization/qcustom3ditem.h>
#include <QtCore/qstring.h>
#include <QtGui/qvectornd.h>
#include <QtCore/qpoint.h>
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
#include <QtDataVisualization/private/texturehelper_p.h>
#include <QtDataVisualization/private/utils_p.h>
#include <QtGui/QImage>
#include <QtGui/QPainter>
#include <QtCore/QTime>
#include <QtDataVisualization/private/labelitem_p.h>
#include <QtDataVisualization/private/shaderhelper_p.h>
#include <QtOpenGL/QOpenGLShader>
#include <QtDataVisualization/private/drawer_p.h>
#include <QtDataVisualization/private/shaderhelper_p.h>
#include <QtDataVisualization/private/surfaceobject_p.h>
#include <QtDataVisualization/private/utils_p.h>
#include <QtDataVisualization/private/texturehelper_p.h>
#include <QtDataVisualization/private/abstract3drenderer_p.h>
#include <QtDataVisualization/private/scatterpointbufferhelper_p.h>
#include <QtGui/QMatrix4x4>
#include <QtGui/qquaternion.h>
#include <QtCore/qmath.h>
#include <QtDataVisualization/private/meshloader_p.h>
#include <QtDataVisualization/private/vertexindexer_p.h>
#include <QtDataVisualization/private/objecthelper_p.h>
#include <QtDataVisualization/private/q3dcamera_p.h>
#include <QtDataVisualization/private/utils_p.h>
#include <QtCore/qmath.h>
#include <QtDataVisualization/private/customrenderitem_p.h>
#include <QtDataVisualization/private/axisrendercache_p.h>
#include <QtGui/QFontMetrics>
#include <QtDataVisualization/private/seriesrendercache_p.h>
#include <QtDataVisualization/private/abstract3drenderer_p.h>
#include <QtDataVisualization/private/texturehelper_p.h>
#include <QtDataVisualization/private/utils_p.h>
#include <QtDataVisualization/private/qcustom3ditem_p.h>
#include <QtDataVisualization/private/qcustom3dlabel_p.h>
#include <QtDataVisualization/private/utils_p.h>
#include <QtDataVisualization/private/qvalue3daxisformatter_p.h>
#include <QtDataVisualization/private/qvalue3daxis_p.h>
#include <QtDataVisualization/private/utils_p.h>
#include <QtGui/QPainter>
#include <QtGui/QOpenGLContext>
#include <QtGui/QOffscreenSurface>
#include <QtGui/qquaternion.h>
#include <QtCore/QCoreApplication>
#include <QtCore/QRegularExpression>
#include <QtCore/QLocale>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdatavis3d/src/datavisualization/utils/objecthelper.cpp, line 16, as local:objecthelper.cpp:ObjectHelperRef
struct ObjectHelperRef {
    int refCount;
    ObjectHelper *obj;
};

//  from ../qtdatavis3d/src/datavisualization/utils/utils.cpp, line 17, as local:utils.cpp:NUM_IN_POWER
#define NUM_IN_POWER(y, x) for (;y<x;y<<=1)

//  from ../qtdatavis3d/src/datavisualization/utils/utils.cpp, line 18, as local:utils.cpp:MIN_POWER
#define MIN_POWER 2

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

//  from ../qtdatavis3d/src/datavisualization/engine/abstract3drenderer.cpp, line 345, as _ZN18Abstract3DRenderer11updateSceneEP8Q3DScene
inline void Abstract3DRenderer::updateScene(Q3DScene *scene)
{
    m_viewport = scene->d_ptr->glViewport();
    m_secondarySubViewport = scene->d_ptr->glSecondarySubViewport();

    if (m_primarySubViewport != scene->d_ptr->glPrimarySubViewport()) {
        // Resize of primary subviewport means resizing shadow and selection buffers
        m_primarySubViewport = scene->d_ptr->glPrimarySubViewport();
        handleResize();
    }

    if (m_devicePixelRatio != scene->devicePixelRatio()) {
        m_devicePixelRatio = scene->devicePixelRatio();
        handleResize();
    }

    QPoint logicalPixelPosition = scene->selectionQueryPosition();
    m_inputPosition = QPoint(logicalPixelPosition.x() * m_devicePixelRatio,
                             logicalPixelPosition.y() * m_devicePixelRatio);

    QPoint logicalGraphPosition = scene->graphPositionQuery();
    m_graphPositionQuery = QPoint(logicalGraphPosition.x() * m_devicePixelRatio,
                                  logicalGraphPosition.y() * m_devicePixelRatio);

    // Synchronize the renderer scene to controller scene
    scene->d_ptr->sync(*m_cachedScene->d_ptr);

    updateCameraViewport();

    if (Q3DScene::invalidSelectionPoint() == logicalPixelPosition) {
        updateSelectionState(SelectNone);
    } else {
        if (scene->isSlicingActive()) {
            if (scene->isPointInPrimarySubView(logicalPixelPosition))
                updateSelectionState(SelectOnOverview);
            else if (scene->isPointInSecondarySubView(logicalPixelPosition))
                updateSelectionState(SelectOnSlice);
            else
                updateSelectionState(SelectNone);
        } else {
            updateSelectionState(SelectOnScene);
        }
    }

    if (Q3DScene::invalidSelectionPoint() != logicalGraphPosition)
        m_graphPositionQueryPending = true;

    // Queue up another render when we have a query that needs resolving.
    // This is needed because QtQuick scene graph can sometimes do a sync without following it up
    // with a render.
    if (m_graphPositionQueryPending || m_selectionState != SelectNone)
        emit needRender();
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

//  from ../qtdatavis3d/src/datavisualization/engine/abstract3drenderer.cpp, line 530, as _ZN18Abstract3DRenderer12updateMarginEf
inline void Abstract3DRenderer::updateMargin(float margin)
{
    m_requestedMargin = margin;
}

//  from ../qtdatavis3d/src/datavisualization/engine/abstract3drenderer.cpp, line 684, as _ZN18Abstract3DRenderer12updateSeriesERK5QListIP17QAbstract3DSeriesE
inline void Abstract3DRenderer::updateSeries(const QList<QAbstract3DSeries *> &seriesList)
{
    for (auto cache: m_renderCacheList)
        cache->setValid(false);

    m_visibleSeriesCount = 0;
    int seriesCount = seriesList.size();
    for (int i = 0; i < seriesCount; i++) {
        QAbstract3DSeries *series = seriesList.at(i);
        SeriesRenderCache *cache = m_renderCacheList.value(series);
        bool newSeries = false;
        if (!cache) {
            cache = createNewCache(series);
            m_renderCacheList[series] = cache;
            newSeries = true;
        }
        cache->setValid(true);
        cache->populate(newSeries);
        if (cache->isVisible())
            m_visibleSeriesCount++;
    }

    // Remove non-valid objects from the cache list
    for (auto cache: m_renderCacheList) {
        if (!cache->isValid())
            cleanCache(cache);
    }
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

//  from ../qtdatavis3d/src/datavisualization/engine/abstract3drenderer.cpp, line 177, as _ZN18Abstract3DRenderer14contextCleanupEv
inline void Abstract3DRenderer::contextCleanup()
{
    if (QOpenGLContext::currentContext())
        m_textureHelper->glDeleteFramebuffers(1, &m_cursorPositionFrameBuffer);
}

//  from ../qtdatavis3d/src/datavisualization/engine/abstract3drenderer.cpp, line 755, as _ZN18Abstract3DRenderer14createNewCacheEP17QAbstract3DSeries
inline SeriesRenderCache *Abstract3DRenderer::createNewCache(QAbstract3DSeries *series)
{
    return new SeriesRenderCache(series, this);
}

//  from ../qtdatavis3d/src/datavisualization/engine/abstract3drenderer.cpp, line 571, as _ZN18Abstract3DRenderer14updateAxisTypeEN15QAbstract3DAxis15AxisOrientationENS0_8AxisTypeE
inline void Abstract3DRenderer::updateAxisType(QAbstract3DAxis::AxisOrientation orientation,
                                        QAbstract3DAxis::AxisType type)
{
    axisCacheForOrientation(orientation).setType(type);
}

//  from ../qtdatavis3d/src/datavisualization/engine/abstract3drenderer.cpp, line 399, as _ZN18Abstract3DRenderer14updateTexturesEv
inline void Abstract3DRenderer::updateTextures()
{
    m_axisCacheX.updateTextures();
    m_axisCacheY.updateTextures();
    m_axisCacheZ.updateTextures();
}

//  from ../qtdatavis3d/src/datavisualization/engine/abstract3drenderer.cpp, line 677, as _ZN18Abstract3DRenderer15fixMeshFileNameER7QStringN17QAbstract3DSeries4MeshE
inline void Abstract3DRenderer::fixMeshFileName(QString &fileName, QAbstract3DSeries::Mesh mesh)
{
    // Default implementation does nothing.
    Q_UNUSED(fileName);
    Q_UNUSED(mesh);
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

//  from ../qtdatavis3d/src/datavisualization/engine/abstract3drenderer.cpp, line 183, as _ZN18Abstract3DRenderer16initializeOpenGLEv
inline void Abstract3DRenderer::initializeOpenGL()
{
    m_context = QOpenGLContext::currentContext();

    // Set OpenGL features
    glEnable(GL_DEPTH_TEST);
    glDepthFunc(GL_LESS);
    glEnable(GL_CULL_FACE);
    glCullFace(GL_BACK);

#if !QT_CONFIG(opengles2)
    if (!m_isOpenGLES) {
        glHint(GL_PERSPECTIVE_CORRECTION_HINT, GL_NICEST);
        glHint(GL_LINE_SMOOTH_HINT, GL_NICEST);
        glHint(GL_POLYGON_SMOOTH_HINT, GL_NICEST);
    }
#endif

    m_textureHelper = new TextureHelper();
    m_drawer->initializeOpenGL();

    axisCacheForOrientation(QAbstract3DAxis::AxisOrientationX).setDrawer(m_drawer);
    axisCacheForOrientation(QAbstract3DAxis::AxisOrientationY).setDrawer(m_drawer);
    axisCacheForOrientation(QAbstract3DAxis::AxisOrientationZ).setDrawer(m_drawer);

    initLabelShaders(QStringLiteral(":/shaders/vertexLabel"),
                     QStringLiteral(":/shaders/fragmentLabel"));

    initCursorPositionShaders(QStringLiteral(":/shaders/vertexPosition"),
                              QStringLiteral(":/shaders/fragmentPositionMap"));

    loadLabelMesh();
    loadPositionMapperMesh();

    QObject::connect(m_context.data(), &QOpenGLContext::aboutToBeDestroyed,
                     this, &Abstract3DRenderer::contextCleanup);
}

//  from ../qtdatavis3d/src/datavisualization/engine/abstract3drenderer.cpp, line 583, as _ZN18Abstract3DRenderer16updateAxisLabelsEN15QAbstract3DAxis15AxisOrientationERK5QListI7QStringE
inline void Abstract3DRenderer::updateAxisLabels(QAbstract3DAxis::AxisOrientation orientation,
                                          const QStringList &labels)
{
    axisCacheForOrientation(orientation).setLabels(labels);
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

//  from ../qtdatavis3d/src/datavisualization/engine/abstract3drenderer.cpp, line 253, as _ZN18Abstract3DRenderer19initGradientShadersERK7QStringS2_
inline void Abstract3DRenderer::initGradientShaders(const QString &vertexShader,
                                             const QString &fragmentShader)
{
    // Do nothing by default
    Q_UNUSED(vertexShader);
    Q_UNUSED(fragmentShader);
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

//  from ../qtdatavis3d/src/datavisualization/engine/abstract3drenderer.cpp, line 535, as _ZN18Abstract3DRenderer22updateOptimizationHintE6QFlagsIN16QAbstract3DGraph16OptimizationHintEE
inline void Abstract3DRenderer::updateOptimizationHint(QAbstract3DGraph::OptimizationHints hint)
{
    m_cachedOptimizationHint = hint;
    for (auto cache: m_renderCacheList)
        cache->setDataDirty(true);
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

//  from ../qtdatavis3d/src/datavisualization/engine/abstract3drenderer.cpp, line 652, as _ZN18Abstract3DRenderer25updateAxisTitleVisibilityEN15QAbstract3DAxis15AxisOrientationEb
inline void Abstract3DRenderer::updateAxisTitleVisibility(QAbstract3DAxis::AxisOrientation orientation,
                                                   bool visible)
{
    AxisRenderCache &cache = axisCacheForOrientation(orientation);
    if (cache.isTitleVisible() != visible)
        cache.setTitleVisible(visible);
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

//  from ../qtdatavis3d/src/datavisualization/engine/abstract3drenderer.cpp, line 261, as _ZN18Abstract3DRenderer29initStaticSelectedItemShadersERK7QStringS2_S2_S2_
inline void Abstract3DRenderer::initStaticSelectedItemShaders(const QString &vertexShader,
                                                       const QString &fragmentShader,
                                                       const QString &gradientVertexShader,
                                                       const QString &gradientFragmentShader)
{
    // Do nothing by default
    Q_UNUSED(vertexShader);
    Q_UNUSED(fragmentShader);
    Q_UNUSED(gradientVertexShader);
    Q_UNUSED(gradientFragmentShader);
}

//  from ../qtdatavis3d/src/datavisualization/engine/abstract3drenderer.cpp, line 221, as _ZN18Abstract3DRenderer6renderEj
inline void Abstract3DRenderer::render(const GLuint defaultFboHandle)
{
    if (defaultFboHandle) {
        glDepthMask(true);
        glEnable(GL_DEPTH_TEST);
        glDepthFunc(GL_LESS);
        glEnable(GL_CULL_FACE);
        glCullFace(GL_BACK);
        glDisable(GL_BLEND); // For QtQuick2 blending is enabled by default, but we don't want it to be
    }

    // Clear the graph background to the theme color
    glViewport(m_viewport.x(),
               m_viewport.y(),
               m_viewport.width(),
               m_viewport.height());
    glScissor(m_viewport.x(),
              m_viewport.y(),
              m_viewport.width(),
              m_viewport.height());
    glEnable(GL_SCISSOR_TEST);
    QVector4D clearColor = Utils::vectorFromColor(m_cachedTheme->windowColor());
    glClearColor(clearColor.x(), clearColor.y(), clearColor.z(), 1.0f);
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT | GL_STENCIL_BUFFER_BIT);
    glDisable(GL_SCISSOR_TEST);
}

//  from ../qtdatavis3d/src/datavisualization/engine/abstract3drenderer.cpp, line 129, as _ZN18Abstract3DRendererD0Ev
inline Abstract3DRenderer::~Abstract3DRenderer()
{
    contextCleanup();
    delete m_drawer;
    delete m_cachedScene;
    delete m_cachedTheme;
    delete m_selectionLabelItem;
    delete m_customItemShader;
    delete m_volumeTextureShader;
    delete m_volumeTextureLowDefShader;
    delete m_volumeSliceFrameShader;
    delete m_volumeTextureSliceShader;
    delete m_labelShader;
    delete m_cursorPositionShader;

    for (auto cache: m_renderCacheList) {
        cache->cleanup(m_textureHelper);
        delete cache;
    }
    m_renderCacheList.clear();

    for (auto item: m_customRenderCache) {
        GLuint texture = item->texture();
        m_textureHelper->deleteTexture(&texture);
        delete item;
    }
    m_customRenderCache.clear();

    ObjectHelper::releaseObjectHelper(this, m_backgroundObj);
    ObjectHelper::releaseObjectHelper(this, m_gridLineObj);
    ObjectHelper::releaseObjectHelper(this, m_labelObj);
    ObjectHelper::releaseObjectHelper(this, m_positionMapperObj);

    if (m_textureHelper) {
        m_textureHelper->deleteTexture(&m_depthTexture);
        m_textureHelper->deleteTexture(&m_cursorPositionTexture);
        delete m_textureHelper;
    }

    m_axisCacheX.clearLabels();
    m_axisCacheY.clearLabels();
    m_axisCacheZ.clearLabels();

#if !QT_CONFIG(opengles2)
    delete m_funcs_2_1;
#endif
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

//  from ../qtdatavis3d/src/datavisualization/utils/texturehelper.cpp, line 242, as _ZN13TextureHelper20createUniformTextureERK6QColor
inline GLuint TextureHelper::createUniformTexture(const QColor &color)
{
    QImage image(QSize(int(uniformTextureWidth), int(uniformTextureHeight)),
                 QImage::Format_RGB32);
    QPainter pmp(&image);
    pmp.setBrush(QBrush(color));
    pmp.setPen(Qt::NoPen);
    pmp.drawRect(0, 0, int(uniformTextureWidth), int(uniformTextureHeight));

    return create2DTexture(image, false, true, false, true);
}

//  from ../qtdatavis3d/src/datavisualization/utils/texturehelper.cpp, line 254, as _ZN13TextureHelper21createGradientTextureERK15QLinearGradient
inline GLuint TextureHelper::createGradientTexture(const QLinearGradient &gradient)
{
    QImage image(QSize(int(gradientTextureWidth), int(gradientTextureHeight)),
                 QImage::Format_RGB32);
    QPainter pmp(&image);
    pmp.setBrush(QBrush(gradient));
    pmp.setPen(Qt::NoPen);
    pmp.drawRect(0, 0, int(gradientTextureWidth), int(gradientTextureHeight));

    return create2DTexture(image, false, true, false, true);
}

//  from ../qtdatavis3d/src/datavisualization/data/labelitem.cpp, line 8, as _ZN9LabelItemC1Ev
inline LabelItem::LabelItem()
    : m_size(QSize(0, 0)),
      m_textureId(0)
{
}

//  from ../qtdatavis3d/src/datavisualization/data/labelitem.cpp, line 40, as _ZN9LabelItem5clearEv
inline void LabelItem::clear()
{
    if (m_textureId && QOpenGLContext::currentContext())
        QOpenGLContext::currentContext()->functions()->glDeleteTextures(1, &m_textureId);
    m_textureId = 0;
    m_size = QSize(0, 0);
}

//  from ../qtdatavis3d/src/datavisualization/utils/shaderhelper.cpp, line 306, as _ZN12ShaderHelper10colorIndexEv
inline GLint ShaderHelper::colorIndex()
{
    if (!m_initialized)
        qFatal("Shader not initialized");
    return m_colorIndexUniform;
}

//  from ../qtdatavis3d/src/datavisualization/utils/shaderhelper.cpp, line 292, as _ZN12ShaderHelper10lightColorEv
inline GLint ShaderHelper::lightColor()
{
    if (!m_initialized)
        qFatal("Shader not initialized");
    return m_lightColorUniform;
}

//  from ../qtdatavis3d/src/datavisualization/utils/shaderhelper.cpp, line 334, as _ZN12ShaderHelper11sampleCountEv
inline GLint ShaderHelper::sampleCount()
{
    if (!m_initialized)
        qFatal("Shader not initialized");
    return m_sampleCountUniform;
}

//  from ../qtdatavis3d/src/datavisualization/utils/shaderhelper.cpp, line 341, as _ZN12ShaderHelper15alphaMultiplierEv
inline GLint ShaderHelper::alphaMultiplier()
{
    if (!m_initialized)
        qFatal("Shader not initialized");
    return m_alphaMultiplierUniform;
}

//  from ../qtdatavis3d/src/datavisualization/utils/shaderhelper.cpp, line 348, as _ZN12ShaderHelper15preserveOpacityEv
inline GLint ShaderHelper::preserveOpacity()
{
    if (!m_initialized)
        qFatal("Shader not initialized");
    return m_preserveOpacityUniform;
}

//  from ../qtdatavis3d/src/datavisualization/engine/drawer.cpp, line 280, as _ZN6Drawer9drawLabelERK18AbstractRenderItemRK9LabelItemRK10QMatrix4x4S8_RK9QVector3DRK11QQuaternionf6QFlagsIN16QAbstract3DGraph13SelectionFlagEEP12ShaderHelperP12ObjectHelperPK9Q3DCamerabbNS_13LabelPositionESF_IN2Qt13AlignmentFlagEEbb
inline void Drawer::drawLabel(const AbstractRenderItem &item, const LabelItem &labelItem,
                       const QMatrix4x4 &viewmatrix, const QMatrix4x4 &projectionmatrix,
                       const QVector3D &positionComp, const QQuaternion &rotation,
                       GLfloat itemHeight, QAbstract3DGraph::SelectionFlags mode,
                       ShaderHelper *shader, ObjectHelper *object,
                       const Q3DCamera *camera, bool useDepth, bool rotateAlong,
                       LabelPosition position, Qt::Alignment alignment, bool isSlicing,
                       bool isSelecting)
{
    // Draw label
    if (!labelItem.textureId())
        return; // No texture, skip

    QSize textureSize = labelItem.size();
    QMatrix4x4 modelMatrix;
    QMatrix4x4 MVPMatrix;
    GLfloat xPosition = 0.0f;
    GLfloat yPosition = 0.0f;
    GLfloat zPosition = positionComp.z();

    switch (position) {
    case LabelBelow: {
        yPosition = item.translation().y() - (positionComp.y() / 2.0f) + itemHeight - 0.1f;
        break;
    }
    case LabelLow: {
        yPosition = -positionComp.y();
        break;
    }
    case LabelMid: {
        yPosition = item.translation().y();
        break;
    }
    case LabelHigh: {
        yPosition = item.translation().y() + itemHeight / 2.0f;
        break;
    }
    case LabelOver: {
        yPosition = item.translation().y() - (positionComp.y() / 2.0f) + itemHeight + 0.1f;
        break;
    }
    case LabelBottom: {
        yPosition = -2.75f + positionComp.y();
        xPosition = 0.0f;
        break;
    }
    case LabelTop: {
        yPosition = 2.75f - positionComp.y();
        xPosition = 0.0f;
        break;
    }
    case LabelLeft: {
        yPosition = 0.0f;
        xPosition = -2.75f;
        break;
    }
    case LabelRight: {
        yPosition = 0.0f;
        xPosition = 2.75f;
        break;
    }
    }

    // Calculate scale factor to get uniform font size
    GLfloat scaleFactor = m_scaledFontSize / (GLfloat)textureSize.height();

    // Apply alignment
    QVector3D anchorPoint;

    if (alignment & Qt::AlignLeft)
        anchorPoint.setX(float(textureSize.width()) * scaleFactor);
    else if (alignment & Qt::AlignRight)
        anchorPoint.setX(float(-textureSize.width()) * scaleFactor);

    if (alignment & Qt::AlignTop)
        anchorPoint.setY(float(-textureSize.height()) * scaleFactor);
    else if (alignment & Qt::AlignBottom)
        anchorPoint.setY(float(textureSize.height()) * scaleFactor);

    if (position < LabelBottom) {
        xPosition = item.translation().x();
        if (useDepth)
            zPosition = item.translation().z();
        else if (mode.testFlag(QAbstract3DGraph::SelectionColumn) && isSlicing)
            xPosition = -(item.translation().z()) + positionComp.z(); // flip first to left
    }

    // Position label
    modelMatrix.translate(xPosition, yPosition, zPosition);

    // Rotate
    if (useDepth && !rotateAlong) {
        float yComp = float(qRadiansToDegrees(qTan(positionComp.y() / cameraDistance)));
        // Apply negative camera rotations to keep labels facing camera
        float camRotationX = camera->xRotation();
        float camRotationY = camera->yRotation();
        modelMatrix.rotate(-camRotationX, 0.0f, 1.0f, 0.0f);
        modelMatrix.rotate(-camRotationY - yComp, 1.0f, 0.0f, 0.0f);
    } else {
        modelMatrix.rotate(rotation);
    }
    modelMatrix.translate(anchorPoint);

    // Scale label based on text size
    modelMatrix.scale(QVector3D((GLfloat)textureSize.width() * scaleFactor,
                                m_scaledFontSize,
                                0.0f));

    MVPMatrix = projectionmatrix * viewmatrix * modelMatrix;

    shader->setUniformValue(shader->MVP(), MVPMatrix);

    if (isSelecting) {
        // Draw the selection object
        drawSelectionObject(shader, object);
    } else {
        // Draw the object
        drawObject(shader, object, labelItem.textureId());
    }
}

//  from ../qtdatavis3d/src/datavisualization/data/labelitem.cpp, line 24, as _ZNK9LabelItem4sizeEv
inline QSize LabelItem::size() const
{
    return m_size;
}

//  from ../qtdatavis3d/src/datavisualization/utils/objecthelper.cpp, line 28, as _ZN12ObjectHelper17resetObjectHelperEPK18Abstract3DRendererRPS_RK7QString
inline void ObjectHelper::resetObjectHelper(const Abstract3DRenderer *cacheId, ObjectHelper *&obj,
                                     const QString &meshFile)
{
    Q_ASSERT(cacheId);

    if (obj) {
        const QString &oldFile = obj->objectFile();
        if (meshFile == oldFile)
            return; // same file, do nothing
        releaseObjectHelper(cacheId, obj);
    }
    obj = getObjectHelper(cacheId, meshFile);
}

//  from ../qtdatavis3d/src/datavisualization/engine/q3dcamera.cpp, line 781, as _ZN16Q3DCameraPrivate16updateViewMatrixEf
inline void Q3DCameraPrivate::updateViewMatrix(float zoomAdjustment)
{
    if (!m_isViewMatrixUpdateActive)
        return;

    GLfloat zoom = m_zoomLevel * zoomAdjustment;
    QMatrix4x4 viewMatrix;

    // Apply to view matrix
    viewMatrix.lookAt(q_ptr->position(), m_actualTarget, m_up);
    // Compensate for translation (if d_ptr->m_target is off origin)
    viewMatrix.translate(m_actualTarget.x(), m_actualTarget.y(), m_actualTarget.z());
    // Apply rotations
    // Handle x and z rotation when y -angle is other than 0
    viewMatrix.rotate(m_xRotation, 0, qCos(qDegreesToRadians(m_yRotation)),
                      qSin(qDegreesToRadians(m_yRotation)));
    // y rotation is always "clean"
    viewMatrix.rotate(m_yRotation, 1.0f, 0.0f, 0.0f);
    // handle zoom by scaling
    viewMatrix.scale(zoom / 100.0f);
    // Compensate for translation (if d_ptr->m_target is off origin)
    viewMatrix.translate(-m_actualTarget.x(), -m_actualTarget.y(), -m_actualTarget.z());

    setViewMatrix(viewMatrix);
}

//  from ../qtdatavis3d/src/datavisualization/engine/q3dcamera.cpp, line 854, as _ZN16Q3DCameraPrivate18setBaseOrientationERK9QVector3DS2_S2_
inline void Q3DCameraPrivate::setBaseOrientation(const QVector3D &basePosition,
                                          const QVector3D &target,
                                          const QVector3D &baseUp)
{
    if (q_ptr->position() != basePosition || m_actualTarget != target || m_up != baseUp) {
        q_ptr->setPosition(basePosition);
        m_actualTarget = target;
        m_up = baseUp;
        q_ptr->setDirty(true);
    }
}

//  from ../qtdatavis3d/src/datavisualization/data/customrenderitem.cpp, line 76, as _ZN16CustomRenderItem12setMaxBoundsERK9QVector3D
inline void CustomRenderItem::setMaxBounds(const QVector3D &bounds)
{
    m_maxBounds = bounds;
    m_maxBoundsNormal = m_maxBounds;
    m_maxBoundsNormal.setY(-m_maxBoundsNormal.y());
    m_maxBoundsNormal.setZ(-m_maxBoundsNormal.z());
    m_maxBoundsNormal = 0.5f * (m_maxBoundsNormal + oneVector);
}

//  from ../qtdatavis3d/src/datavisualization/data/customrenderitem.cpp, line 67, as _ZN16CustomRenderItem12setMinBoundsERK9QVector3D
inline void CustomRenderItem::setMinBounds(const QVector3D &bounds)
{
    m_minBounds = bounds;
    m_minBoundsNormal = m_minBounds;
    m_minBoundsNormal.setY(-m_minBoundsNormal.y());
    m_minBoundsNormal.setZ(-m_minBoundsNormal.z());
    m_minBoundsNormal = 0.5f * (m_minBoundsNormal + oneVector);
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

//  from ../qtdatavis3d/src/datavisualization/utils/texturehelper.cpp, line 37, as _ZN13TextureHelperD1Ev
inline TextureHelper::~TextureHelper()
{
#if !QT_CONFIG(opengles2)
    delete m_openGlFunctions_2_1;
#endif
}

//  from ../qtdatavis3d/src/datavisualization/engine/axisrendercache.cpp, line 166, as _ZN15AxisRenderCache11clearLabelsEv
inline void AxisRenderCache::clearLabels()
{
    m_titleItem.clear();
    for (int i = 0; i < m_labels.size(); i++)
        m_labelItems[i]->clear();
}

//  from ../qtdatavis3d/src/datavisualization/engine/axisrendercache.cpp, line 147, as _ZN15AxisRenderCache14updateTexturesEv
inline void AxisRenderCache::updateTextures()
{
    m_font = m_drawer->font();

    if (m_title.isEmpty())
        m_titleItem.clear();
    else
        m_drawer->generateLabelItem(m_titleItem, m_title);

    int widest = maxLabelWidth(m_labels);

    for (int i = 0; i < m_labels.size(); i++) {
        if (m_labels.at(i).isEmpty())
            m_labelItems[i]->clear();
        else
            m_drawer->generateLabelItem(*m_labelItems[i], m_labels.at(i), widest);
    }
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

//  from ../qtdatavis3d/src/datavisualization/engine/axisrendercache.cpp, line 41, as _ZN15AxisRenderCache9setDrawerEP6Drawer
inline void AxisRenderCache::setDrawer(Drawer *drawer)
{
    m_drawer = drawer;
    m_font = m_drawer->font();
    if (m_drawer)
        updateTextures();
}

//  from ../qtdatavis3d/src/datavisualization/engine/axisrendercache.cpp, line 78, as _ZN15AxisRenderCache9setLabelsERK5QListI7QStringE
inline void AxisRenderCache::setLabels(const QStringList &labels)
{
    if (m_labels != labels) {
        int newSize(labels.size());
        int oldSize(m_labels.size());

        for (int i = newSize; i < oldSize; i++)
            delete m_labelItems.takeLast();

        m_labelItems.reserve(newSize);

        int widest = maxLabelWidth(labels);

        for (int i = 0; i < newSize; i++) {
            if (i >= oldSize)
                m_labelItems.append(new LabelItem);
            if (m_drawer) {
                if (labels.at(i).isEmpty()) {
                    m_labelItems[i]->clear();
                } else if (i >= oldSize || labels.at(i) != m_labels.at(i)
                           || m_labelItems[i]->size().width() != widest) {
                    m_drawer->generateLabelItem(*m_labelItems[i], labels.at(i), widest);
                }
            }
        }
        m_labels = labels;
    }
}

//  from ../qtdatavis3d/src/datavisualization/engine/axisrendercache.cpp, line 32, as _ZN15AxisRenderCacheD1Ev
inline AxisRenderCache::~AxisRenderCache()
{
    for (auto label: m_labelItems)
        delete label;
    m_titleItem.clear();

    delete m_formatter;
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

//  from ../qtdatavis3d/src/datavisualization/engine/q3dcamera.cpp, line 820, as _ZN16Q3DCameraPrivate13setViewMatrixERK10QMatrix4x4
inline void Q3DCameraPrivate::setViewMatrix(const QMatrix4x4 &viewMatrix)
{
    if (m_viewMatrix != viewMatrix) {
        m_viewMatrix = viewMatrix;
        q_ptr->setDirty(true);
        emit viewMatrixChanged(m_viewMatrix);
    }
}

//  from ../qtdatavis3d/src/datavisualization/engine/seriesrendercache.cpp, line 13, as _ZN17SeriesRenderCacheC1EP17QAbstract3DSeriesP18Abstract3DRenderer
inline SeriesRenderCache::SeriesRenderCache(QAbstract3DSeries *series, Abstract3DRenderer *renderer)
    : m_series(series),
      m_object(0),
      m_mesh(QAbstract3DSeries::MeshCube),
      m_baseUniformTexture(0),
      m_baseGradientTexture(0),
      m_gradientImage(0),
      m_singleHighlightGradientTexture(0),
      m_multiHighlightGradientTexture(0),
      m_valid(false),
      m_visible(false),
      m_renderer(renderer),
      m_objectDirty(true),
      m_staticObjectUVDirty(false)
{
}

//  from ../qtdatavis3d/src/datavisualization/data/qcustom3ditem.cpp, line 497, as _ZN20QCustom3DItemPrivate12textureImageEv
inline QImage QCustom3DItemPrivate::textureImage()
{
    return m_textureImage;
}

//  from ../qtdatavis3d/src/datavisualization/data/qcustom3ditem.cpp, line 502, as _ZN20QCustom3DItemPrivate17clearTextureImageEv
inline void QCustom3DItemPrivate::clearTextureImage()
{
    m_textureImage = QImage();
    m_textureFile.clear();
}

//  from ../qtdatavis3d/src/datavisualization/data/qcustom3dlabel.cpp, line 342, as _ZN21QCustom3DLabelPrivate18createTextureImageERK6QColorS2_bb
inline void QCustom3DLabelPrivate::createTextureImage(const QColor &bgrColor, const QColor &txtColor,
                                               bool background, bool borders)
{
    m_textureImage = Utils::printTextToImage(m_font, m_text, bgrColor, txtColor, background,
                                             borders, 0);
}

//  from ../qtdatavis3d/src/datavisualization/data/qcustom3dlabel.cpp, line 337, as _ZN21QCustom3DLabelPrivate18createTextureImageEv
inline void QCustom3DLabelPrivate::createTextureImage()
{
    createTextureImage(m_bgrColor, m_txtColor, m_background, m_borders);
}

//  from ../qtdatavis3d/src/datavisualization/axis/qvalue3daxisformatter.cpp, line 364, as _ZN28QValue3DAxisFormatterPrivate12populateCopyER21QValue3DAxisFormatter
inline void QValue3DAxisFormatterPrivate::populateCopy(QValue3DAxisFormatter &copy)
{
    recalculate();
    q_ptr->populateCopy(copy);
}

//  from ../qtdatavis3d/src/datavisualization/utils/utils.cpp, line 32, as _ZN5Utils15vectorFromColorERK6QColor
inline QVector4D Utils::vectorFromColor(const QColor &color)
{
    return QVector4D(color.redF(), color.greenF(), color.blueF(), color.alphaF());
}

//  from ../qtdatavis3d/src/datavisualization/engine/drawer.cpp, line 54, as _ZN6Drawer16initializeOpenGLEv
inline void Drawer::initializeOpenGL()
{
    initializeOpenGLFunctions();
    if (!m_textureHelper)
        m_textureHelper = new TextureHelper();
}

//  from ../qtdatavis3d/src/datavisualization/engine/drawer.cpp, line 61, as _ZN6Drawer8setThemeEP8Q3DTheme
inline void Drawer::setTheme(Q3DTheme *theme)
{
    m_theme = theme;
    m_scaledFontSize = 0.05f + m_theme->font().pointSizeF() / 500.0f;
    emit drawerChanged();
}

//  from ../qtdatavis3d/src/datavisualization/data/labelitem.cpp, line 14, as _ZN9LabelItemD1Ev
inline LabelItem::~LabelItem()
{
    clear();
}

//  from ../qtdatavis3d/src/datavisualization/utils/texturehelper.cpp, line 334, as _ZN13TextureHelper17convertToGLFormatERK6QImage
inline QImage TextureHelper::convertToGLFormat(const QImage &srcImage)
{
    QImage res(srcImage.size(), QImage::Format_ARGB32);
    convertToGLFormatHelper(res, srcImage.convertToFormat(QImage::Format_ARGB32), GL_RGBA);
    return res;
}

//  from ../qtdatavis3d/src/datavisualization/utils/utils.cpp, line 25, as _ZN5Utils20getNearestPowerOfTwoEj
inline GLuint Utils::getNearestPowerOfTwo(GLuint value)
{
    GLuint powOfTwoValue = MIN_POWER;
    NUM_IN_POWER(powOfTwoValue, value);
    return powOfTwoValue;
}

//  from ../qtdatavis3d/src/datavisualization/engine/seriesrendercache.cpp, line 30, as _ZN17SeriesRenderCacheD1Ev
inline SeriesRenderCache::~SeriesRenderCache()
{
}

//  from ../qtdatavis3d/src/datavisualization/engine/seriesrendercache.cpp, line 172, as _ZN17SeriesRenderCache7cleanupEP13TextureHelper
inline void SeriesRenderCache::cleanup(TextureHelper *texHelper)
{
    ObjectHelper::releaseObjectHelper(m_renderer, m_object);
    if (QOpenGLContext::currentContext()) {
        texHelper->deleteTexture(&m_baseUniformTexture);
        texHelper->deleteTexture(&m_baseGradientTexture);
        texHelper->deleteTexture(&m_singleHighlightGradientTexture);
        texHelper->deleteTexture(&m_multiHighlightGradientTexture);
    }
}

//  from ../qtdatavis3d/src/datavisualization/engine/drawer.cpp, line 407, as _ZN6Drawer17generateLabelItemER9LabelItemRK7QStringi
inline void Drawer::generateLabelItem(LabelItem &item, const QString &text, int widestLabel)
{
    initializeOpenGL();

    item.clear();

    if (!text.isEmpty()) {
        // Create labels
        // Print label into a QImage using QPainter
        QImage label = Utils::printTextToImage(m_theme->font(),
                                               text,
                                               m_theme->labelBackgroundColor(),
                                               m_theme->labelTextColor(),
                                               m_theme->isLabelBackgroundEnabled(),
                                               m_theme->isLabelBorderEnabled(),
                                               widestLabel);

        // Set label size
        item.setSize(label.size());
        // Insert text texture into label (also deletes the old texture)
        item.setTextureId(m_textureHelper->create2DTexture(label, true, true));
    }
}

//  from ../qtdatavis3d/src/datavisualization/engine/axisrendercache.cpp, line 173, as _ZNK15AxisRenderCache13maxLabelWidthERK5QListI7QStringE
inline int AxisRenderCache::maxLabelWidth(const QStringList &labels) const
{
    int labelWidth = 0;
    QFont labelFont = m_font;
    labelFont.setPointSize(textureFontSize);
    QFontMetrics labelFM(labelFont);
    for (int i = 0; i < labels.size(); i++) {
        int newWidth = labelFM.horizontalAdvance(labels.at(i));
        if (labelWidth < newWidth)
            labelWidth = newWidth;
    }
    return labelWidth;
}

//  from ../qtdatavis3d/src/datavisualization/engine/drawer.cpp, line 73, as _ZNK6Drawer4fontEv
inline QFont Drawer::font() const
{
    return m_theme->font();
}

//  from ../qtdatavis3d/src/datavisualization/axis/qvalue3daxisformatter.cpp, line 311, as _ZN28QValue3DAxisFormatterPrivate11recalculateEv
inline void QValue3DAxisFormatterPrivate::recalculate()
{
    // Only recalculate if we need to and have m_axis pointer. If we do not have
    // m_axis, either we are not attached to an axis or this is a renderer cache.
    if (m_axis && m_needsRecalculate) {
        m_min = m_axis->min();
        m_max = m_axis->max();
        m_rangeNormalizer = (m_max - m_min);

        q_ptr->recalculate();
        m_needsRecalculate = false;
    }
}

//  from ../qtdatavis3d/src/datavisualization/utils/texturehelper.cpp, line 341, as _ZN13TextureHelper23convertToGLFormatHelperER6QImageRKS0_j
inline void TextureHelper::convertToGLFormatHelper(QImage &dstImage, const QImage &srcImage,
                                            GLenum texture_format)
{
    Q_ASSERT(dstImage.depth() == 32);
    Q_ASSERT(srcImage.depth() == 32);

    if (dstImage.size() != srcImage.size()) {
        int target_width = dstImage.width();
        int target_height = dstImage.height();
        float sx = target_width / float(srcImage.width());
        float sy = target_height / float(srcImage.height());

        quint32 *dest = (quint32 *) dstImage.scanLine(0); // NB! avoid detach here
        uchar *srcPixels = (uchar *) srcImage.scanLine(srcImage.height() - 1);
        int sbpl = srcImage.bytesPerLine();
        int dbpl = dstImage.bytesPerLine();

        int ix = int(0x00010000 / sx);
        int iy = int(0x00010000 / sy);

        quint32 basex = int(0.5 * ix);
        quint32 srcy = int(0.5 * iy);

        // scale, swizzle and mirror in one loop
        while (target_height--) {
            const uint *src = (const quint32 *) (srcPixels - (srcy >> 16) * sbpl);
            int srcx = basex;
            for (int x=0; x<target_width; ++x) {
                dest[x] = qt_gl_convertToGLFormatHelper(src[srcx >> 16], texture_format);
                srcx += ix;
            }
            dest = (quint32 *)(((uchar *) dest) + dbpl);
            srcy += iy;
        }
    } else {
        const int width = srcImage.width();
        const int height = srcImage.height();
        const uint *p = (const uint*) srcImage.scanLine(srcImage.height() - 1);
        uint *q = (uint*) dstImage.scanLine(0);

#if !QT_CONFIG(opengles2)
        if (texture_format == GL_BGRA) {
#else
        if (texture_format == GL_BGRA8_EXT) {
#endif
            if (QSysInfo::ByteOrder == QSysInfo::BigEndian) {
                // mirror + swizzle
                for (int i=0; i < height; ++i) {
                    const uint *end = p + width;
                    while (p < end) {
                        *q = ((*p << 24) & 0xff000000)
                                | ((*p >> 24) & 0x000000ff)
                                | ((*p << 8) & 0x00ff0000)
                                | ((*p >> 8) & 0x0000ff00);
                        p++;
                        q++;
                    }
                    p -= 2 * width;
                }
            } else {
                const uint bytesPerLine = srcImage.bytesPerLine();
                for (int i=0; i < height; ++i) {
                    memcpy(q, p, bytesPerLine);
                    q += width;
                    p -= width;
                }
            }
        } else {
            if (QSysInfo::ByteOrder == QSysInfo::BigEndian) {
                for (int i=0; i < height; ++i) {
                    const uint *end = p + width;
                    while (p < end) {
                        *q = (*p << 8) | ((*p >> 24) & 0xff);
                        p++;
                        q++;
                    }
                    p -= 2 * width;
                }
            } else {
                for (int i=0; i < height; ++i) {
                    const uint *end = p + width;
                    while (p < end) {
                        *q = ((*p << 16) & 0xff0000) | ((*p >> 16) & 0xff) | (*p & 0xff00ff00);
                        p++;
                        q++;
                    }
                    p -= 2 * width;
                }
            }
        }
    }
}

//  from ../qtdatavis3d/src/datavisualization/engine/abstract3drenderer.cpp, line 1101, as _ZN18Abstract3DRenderer18selectionLabelItemEv
inline LabelItem &Abstract3DRenderer::selectionLabelItem()
{
    if (!m_selectionLabelItem)
        m_selectionLabelItem = new LabelItem;
    return *m_selectionLabelItem;
}

//  from ../qtdatavis3d/src/datavisualization/engine/abstract3drenderer.cpp, line 1108, as _ZN18Abstract3DRenderer17setSelectionLabelERK7QString
inline void Abstract3DRenderer::setSelectionLabel(const QString &label)
{
    if (m_selectionLabelItem)
        m_selectionLabelItem->clear();
    m_selectionLabel = label;
}

//  from ../qtdatavis3d/src/datavisualization/engine/abstract3drenderer.cpp, line 1115, as _ZN18Abstract3DRenderer14selectionLabelEv
inline QString &Abstract3DRenderer::selectionLabel()
{
    return m_selectionLabel;
}

//  from ../qtdatavis3d/src/datavisualization/engine/abstract3drenderer.cpp, line 1120, as _ZN18Abstract3DRenderer21indexToSelectionColorEi
inline QVector4D Abstract3DRenderer::indexToSelectionColor(GLint index)
{
    GLubyte idxRed = index & 0xff;
    GLubyte idxGreen = (index & 0xff00) >> 8;
    GLubyte idxBlue = (index & 0xff0000) >> 16;

    return QVector4D(idxRed, idxGreen, idxBlue, 0);
}

//  from ../qtdatavis3d/src/datavisualization/engine/abstract3drenderer.cpp, line 406, as _ZN18Abstract3DRenderer13reInitShadersEv
inline void Abstract3DRenderer::reInitShaders()
{
    if (!m_isOpenGLES) {
        if (m_cachedShadowQuality > QAbstract3DGraph::ShadowQualityNone) {
            if (m_cachedOptimizationHint.testFlag(QAbstract3DGraph::OptimizationStatic)
                    && qobject_cast<Scatter3DRenderer *>(this)) {
                initGradientShaders(QStringLiteral(":/shaders/vertexShadow"),
                                    QStringLiteral(":/shaders/fragmentShadow"));
                initStaticSelectedItemShaders(QStringLiteral(":/shaders/vertexShadow"),
                                              QStringLiteral(":/shaders/fragmentShadowNoTex"),
                                              QStringLiteral(":/shaders/vertexShadow"),
                                              QStringLiteral(":/shaders/fragmentShadowNoTexColorOnY"));
                initShaders(QStringLiteral(":/shaders/vertexShadowNoMatrices"),
                            QStringLiteral(":/shaders/fragmentShadowNoTex"));
            } else {
                initGradientShaders(QStringLiteral(":/shaders/vertexShadow"),
                                    QStringLiteral(":/shaders/fragmentShadowNoTexColorOnY"));
                initShaders(QStringLiteral(":/shaders/vertexShadow"),
                            QStringLiteral(":/shaders/fragmentShadowNoTex"));
            }
            initBackgroundShaders(QStringLiteral(":/shaders/vertexShadow"),
                                  QStringLiteral(":/shaders/fragmentShadowNoTex"));
            initCustomItemShaders(QStringLiteral(":/shaders/vertexShadow"),
                                  QStringLiteral(":/shaders/fragmentShadow"));
        } else {
            if (m_cachedOptimizationHint.testFlag(QAbstract3DGraph::OptimizationStatic)
                    && qobject_cast<Scatter3DRenderer *>(this)) {
                initGradientShaders(QStringLiteral(":/shaders/vertexTexture"),
                                    QStringLiteral(":/shaders/fragmentTexture"));
                initStaticSelectedItemShaders(QStringLiteral(":/shaders/vertex"),
                                              QStringLiteral(":/shaders/fragment"),
                                              QStringLiteral(":/shaders/vertex"),
                                              QStringLiteral(":/shaders/fragmentColorOnY"));
                initShaders(QStringLiteral(":/shaders/vertexNoMatrices"),
                            QStringLiteral(":/shaders/fragment"));
            } else {
                initGradientShaders(QStringLiteral(":/shaders/vertex"),
                                    QStringLiteral(":/shaders/fragmentColorOnY"));
                initShaders(QStringLiteral(":/shaders/vertex"),
                            QStringLiteral(":/shaders/fragment"));
            }
            initBackgroundShaders(QStringLiteral(":/shaders/vertex"),
                                  QStringLiteral(":/shaders/fragment"));
            initCustomItemShaders(QStringLiteral(":/shaders/vertexTexture"),
                                  QStringLiteral(":/shaders/fragmentTexture"));
        }
        initVolumeTextureShaders(QStringLiteral(":/shaders/vertexTexture3D"),
                                 QStringLiteral(":/shaders/fragmentTexture3D"),
                                 QStringLiteral(":/shaders/fragmentTexture3DLowDef"),
                                 QStringLiteral(":/shaders/fragmentTexture3DSlice"),
                                 QStringLiteral(":/shaders/vertexPosition"),
                                 QStringLiteral(":/shaders/fragment3DSliceFrames"));
    } else  {
        if (m_cachedOptimizationHint.testFlag(QAbstract3DGraph::OptimizationStatic)
                && qobject_cast<Scatter3DRenderer *>(this)) {
            initGradientShaders(QStringLiteral(":/shaders/vertexTexture"),
                                QStringLiteral(":/shaders/fragmentTextureES2"));
            initStaticSelectedItemShaders(QStringLiteral(":/shaders/vertex"),
                                          QStringLiteral(":/shaders/fragmentES2"),
                                          QStringLiteral(":/shaders/vertex"),
                                          QStringLiteral(":/shaders/fragmentColorOnYES2"));
            initShaders(QStringLiteral(":/shaders/vertexNoMatrices"),
                        QStringLiteral(":/shaders/fragmentES2"));
        } else {
            initGradientShaders(QStringLiteral(":/shaders/vertex"),
                                QStringLiteral(":/shaders/fragmentColorOnYES2"));
            initShaders(QStringLiteral(":/shaders/vertex"),
                        QStringLiteral(":/shaders/fragmentES2"));
        }
        initBackgroundShaders(QStringLiteral(":/shaders/vertex"),
                              QStringLiteral(":/shaders/fragmentES2"));
        initCustomItemShaders(QStringLiteral(":/shaders/vertexTexture"),
                              QStringLiteral(":/shaders/fragmentTextureES2"));
    }
}

//  from ../qtdatavis3d/src/datavisualization/engine/abstract3drenderer.cpp, line 767, as _ZN18Abstract3DRenderer23axisCacheForOrientationEN15QAbstract3DAxis15AxisOrientationE
inline AxisRenderCache &Abstract3DRenderer::axisCacheForOrientation(
        QAbstract3DAxis::AxisOrientation orientation)
{
    switch (orientation) {
    case QAbstract3DAxis::AxisOrientationX:
        return m_axisCacheX;
    case QAbstract3DAxis::AxisOrientationY:
        return m_axisCacheY;
    case QAbstract3DAxis::AxisOrientationZ:
        return m_axisCacheZ;
    default:
        qFatal("Abstract3DRenderer::axisCacheForOrientation");
        return m_axisCacheX;
    }
}

//  from ../qtdatavis3d/src/datavisualization/engine/abstract3drenderer.cpp, line 559, as _ZN18Abstract3DRenderer18calculateZoomLevelEv
inline void Abstract3DRenderer::calculateZoomLevel()
{
    // Calculate zoom level based on aspect ratio
    GLfloat div;
    GLfloat zoomAdjustment;
    div = qMin(m_primarySubViewport.width(), m_primarySubViewport.height());
    zoomAdjustment = defaultRatio
            * ((m_primarySubViewport.width() / div)
               / (m_primarySubViewport.height() / div));
    m_autoScaleAdjustment = qMin(zoomAdjustment, 1.0f); // clamp to 1.0f
}

//  from ../qtdatavis3d/src/datavisualization/engine/abstract3drenderer.cpp, line 1950, as _ZN18Abstract3DRenderer30calculatePolarBackgroundMarginEv
inline float Abstract3DRenderer::calculatePolarBackgroundMargin()
{
    // Check each extents of each angular label
    // Calculate angular position
    QList<float> &labelPositions = m_axisCacheX.formatter()->labelPositions();
    float actualLabelHeight = m_drawer->scaledFontSize() * 2.0f; // All labels are same height
    float maxNeededMargin = 0.0f;

    // Axis title needs to be accounted for
    if (m_axisCacheX.isTitleVisible())
        maxNeededMargin = 2.0f * actualLabelHeight + 3.0f * labelMargin;

    for (int label = 0; label < labelPositions.size(); label++) {
        QSize labelSize = m_axisCacheX.labelItems().at(label)->size();
        float actualLabelWidth = actualLabelHeight / labelSize.height() * labelSize.width();
        float labelPosition = labelPositions.at(label);
        qreal angle = labelPosition * M_PI * 2.0;
        float x = qAbs((m_polarRadius + labelMargin) * float(qSin(angle)))
                + actualLabelWidth - m_polarRadius + labelMargin;
        float z = qAbs(-(m_polarRadius + labelMargin) * float(qCos(angle)))
                + actualLabelHeight - m_polarRadius + labelMargin;
        float neededMargin = qMax(x, z);
        maxNeededMargin = qMax(maxNeededMargin, neededMargin);
    }

    return maxNeededMargin;
}

//  from ../qtdatavis3d/src/datavisualization/engine/abstract3drenderer.cpp, line 1978, as _ZN18Abstract3DRenderer20updateCameraViewportEv
inline void Abstract3DRenderer::updateCameraViewport()
{
    QVector3D adjustedTarget = m_cachedScene->activeCamera()->target();
    fixCameraTarget(adjustedTarget);
    if (m_oldCameraTarget != adjustedTarget) {
        QVector3D cameraBase = cameraDistanceVector + adjustedTarget;

        m_cachedScene->activeCamera()->d_ptr->setBaseOrientation(cameraBase,
                                                                 adjustedTarget,
                                                                 upVector);
        m_oldCameraTarget = adjustedTarget;
    }
    m_cachedScene->activeCamera()->d_ptr->updateViewMatrix(m_autoScaleAdjustment);
    // Set light position (i.e rotate light with activeCamera, a bit above it).
    // Check if we want to use automatic light positioning even without shadows
    if (m_cachedScene->activeLight()->isAutoPosition()
            || m_cachedShadowQuality > QAbstract3DGraph::ShadowQualityNone) {
        m_cachedScene->d_ptr->setLightPositionRelativeToCamera(defaultLightPos);
    }
}

//  from ../qtdatavis3d/src/datavisualization/engine/abstract3drenderer.cpp, line 1214, as _ZN18Abstract3DRenderer34recalculateCustomItemScalingAndPosEP16CustomRenderItem
inline void Abstract3DRenderer::recalculateCustomItemScalingAndPos(CustomRenderItem *item)
{
    if (!m_polarGraph && !item->isLabel() && !item->isScalingAbsolute()
            && !item->isPositionAbsolute()) {
        QVector3D scale = item->origScaling() / 2.0f;
        QVector3D pos = item->origPosition();
        QVector3D minBounds(pos.x() - scale.x(),
                            pos.y() - scale.y(),
                            pos.z() + scale.z());
        QVector3D maxBounds(pos.x() + scale.x(),
                            pos.y() + scale.y(),
                            pos.z() - scale.z());
        QVector3D minCorner = convertPositionToTranslation(minBounds, false);
        QVector3D maxCorner = convertPositionToTranslation(maxBounds, false);
        scale = QVector3D(qAbs(maxCorner.x() - minCorner.x()),
                          qAbs(maxCorner.y() - minCorner.y()),
                          qAbs(maxCorner.z() - minCorner.z())) / 2.0f;
        if (item->isVolume()) {
            // Only volume items need to scale and reposition according to bounds
            QVector3D minBoundsNormal = minCorner;
            QVector3D maxBoundsNormal = maxCorner;
            // getVisibleItemBounds returns bounds normalized for fragment shader [-1,1]
            // Y and Z are also flipped.
            getVisibleItemBounds(minBoundsNormal, maxBoundsNormal);
            item->setMinBounds(minBoundsNormal);
            item->setMaxBounds(maxBoundsNormal);
            // For scaling calculations, we want [0,1] normalized values
            minBoundsNormal = item->minBoundsNormal();
            maxBoundsNormal = item->maxBoundsNormal();

            // Rescale and reposition the item so that it doesn't go over the edges
            QVector3D adjScaling =
                    QVector3D(scale.x() * (maxBoundsNormal.x() - minBoundsNormal.x()),
                              scale.y() * (maxBoundsNormal.y() - minBoundsNormal.y()),
                              scale.z() * (maxBoundsNormal.z() - minBoundsNormal.z()));

            item->setScaling(adjScaling);

            QVector3D adjPos = item->origPosition();
            QVector3D dataExtents = QVector3D(maxBounds.x() - minBounds.x(),
                                              maxBounds.y() - minBounds.y(),
                                              maxBounds.z() - minBounds.z()) / 2.0f;
            adjPos.setX(adjPos.x() + (dataExtents.x() * minBoundsNormal.x())
                        - (dataExtents.x() * (1.0f - maxBoundsNormal.x())));
            adjPos.setY(adjPos.y() + (dataExtents.y() * minBoundsNormal.y())
                        - (dataExtents.y() * (1.0f - maxBoundsNormal.y())));
            adjPos.setZ(adjPos.z() + (dataExtents.z() * minBoundsNormal.z())
                        - (dataExtents.z() * (1.0f - maxBoundsNormal.z())));
            item->setPosition(adjPos);
        } else {
            // Only scale for non-volume items, and do not readjust position
            item->setScaling(scale);
            item->setPosition(item->origPosition());
        }
    } else {
        item->setScaling(item->origScaling());
        item->setPosition(item->origPosition());
        if (item->isVolume()) {
            // Y and Z need to be flipped as shader flips those axes
            item->setMinBounds(QVector3D(-1.0f, 1.0f, 1.0f));
            item->setMaxBounds(QVector3D(1.0f, -1.0f, -1.0f));
        }
    }
    QVector3D translation = convertPositionToTranslation(item->position(),
                                                         item->isPositionAbsolute());
    item->setTranslation(translation);
}
//  -----------------------------------------------------------------------

//  Only a class built on Abstract3DRenderer may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnAbstract3DRenderer : Abstract3DRenderer {
  using Abstract3DRenderer::contextCleanup;
  using Abstract3DRenderer::handleResize;
};

//  A Abstract3DRenderer that Python can take functions over in. Every Abstract3DRenderer
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteAbstract3DRendererCall0)(const void *, int *);
typedef void (*CuteAbstract3DRendererCall1)(const void *, const QList<QAbstract3DSeries *> *, int *);
typedef void (*CuteAbstract3DRendererCall2)(const void *, const QList<QCustom3DItem *> *, int *);
typedef void (*CuteAbstract3DRendererCall3)(const void *, int *);
typedef void (*CuteAbstract3DRendererCall4)(const void *, int *);
typedef void * (*CuteAbstract3DRendererCall5)(const void *, QAbstract3DSeries *, int *);
typedef void (*CuteAbstract3DRendererCall6)(const void *, SeriesRenderCache *, int *);
typedef void (*CuteAbstract3DRendererCall7)(const void *, GLuint, int *);
typedef void (*CuteAbstract3DRendererCall8)(const void *, Q3DTheme *, int *);
typedef void (*CuteAbstract3DRendererCall9)(const void *, int, int *);
typedef void (*CuteAbstract3DRendererCall10)(const void *, int, int *);
typedef void (*CuteAbstract3DRendererCall11)(const void *, Q3DScene *, int *);
typedef void (*CuteAbstract3DRendererCall12)(const void *, int *);
typedef void (*CuteAbstract3DRendererCall13)(const void *, int *);
typedef void (*CuteAbstract3DRendererCall14)(const void *, int, int *);
typedef void (*CuteAbstract3DRendererCall15)(const void *, int *);
typedef void (*CuteAbstract3DRendererCall16)(const void *, int, int *);
typedef void (*CuteAbstract3DRendererCall17)(const void *, const QString *, const QString *, int *);
typedef void (*CuteAbstract3DRendererCall18)(const void *, const QString *, const QString *, int *);
typedef void (*CuteAbstract3DRendererCall19)(const void *, const QString *, const QString *, const QString *, const QString *, int *);
typedef void (*CuteAbstract3DRendererCall20)(const void *, const QString *, const QString *, int *);
typedef void (*CuteAbstract3DRendererCall21)(const void *, const QString *, const QString *, int *);
typedef void (*CuteAbstract3DRendererCall22)(const void *, const QString *, const QString *, const QString *, const QString *, const QString *, const QString *, int *);
typedef void (*CuteAbstract3DRendererCall23)(const void *, const QString *, const QString *, int *);
typedef void (*CuteAbstract3DRendererCall24)(const void *, const QString *, const QString *, int *);
typedef void (*CuteAbstract3DRendererCall25)(const void *, int *);
typedef void (*CuteAbstract3DRendererCall26)(const void *, int, int, int *);
typedef void (*CuteAbstract3DRendererCall27)(const void *, int, const QString *, int *);
typedef void (*CuteAbstract3DRendererCall28)(const void *, int, const QList<QString> *, int *);
typedef void (*CuteAbstract3DRendererCall29)(const void *, int, float, float, int *);
typedef void (*CuteAbstract3DRendererCall30)(const void *, int, int, int *);
typedef void (*CuteAbstract3DRendererCall31)(const void *, int, int, int *);
typedef void (*CuteAbstract3DRendererCall32)(const void *, int, const QString *, int *);
typedef void (*CuteAbstract3DRendererCall33)(const void *, int, bool, int *);
typedef void (*CuteAbstract3DRendererCall34)(const void *, int, QValue3DAxisFormatter *, int *);
typedef void (*CuteAbstract3DRendererCall35)(const void *, int, float, int *);
typedef void (*CuteAbstract3DRendererCall36)(const void *, int, bool, int *);
typedef void (*CuteAbstract3DRendererCall37)(const void *, int, bool, int *);
typedef void (*CuteAbstract3DRendererCall38)(const void *, const QList<QAbstract3DSeries *> *, int *);
typedef void (*CuteAbstract3DRendererCall39)(const void *, QString *, int, int *);
typedef void * (*CuteAbstract3DRendererCall40)(const void *, QCustom3DItem *, int *);
typedef void (*CuteAbstract3DRendererCall41)(const void *, CustomRenderItem *, int *);
typedef void (*CuteAbstract3DRendererCall42)(const void *, float, int *);
typedef void (*CuteAbstract3DRendererCall43)(const void *, float, int *);
typedef void (*CuteAbstract3DRendererCall44)(const void *, bool, int *);
typedef void (*CuteAbstract3DRendererCall45)(const void *, float, int *);
typedef void (*CuteAbstract3DRendererCall46)(const void *, float, int *);
typedef const QVector3D * (*CuteAbstract3DRendererCall47)(const void *, const QVector3D *, bool, int *);
typedef void (*CuteAbstract3DRendererCall48)(const void *, int *);
typedef void (*CuteAbstract3DRendererCall49)(const void *, int *);
typedef void (*CuteAbstract3DRendererCall50)(const void *, int *);
typedef void (*CuteAbstract3DRendererCall51)(const void *, int *);
typedef void (*CuteAbstract3DRendererCall52)(const void *, int *);
typedef void (*CuteAbstract3DRendererCall53)(const void *, QVector3D *, int *);
typedef void (*CuteAbstract3DRendererCall54)(const void *, QVector3D *, QVector3D *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteAbstract3DRendererCall55)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteAbstract3DRendererCall56)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteAbstract3DRendererCall57)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteAbstract3DRendererCall58)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteAbstract3DRendererCall59)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteAbstract3DRendererCall60)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteAbstract3DRendererCall61)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteAbstract3DRenderer : public Abstract3DRenderer {
public:
  using Abstract3DRenderer::Abstract3DRenderer;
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
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer16updateCustomDataERK5QListIP13QCustom3DItemE")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer17updateCustomItemsEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer25updateCustomItemPositionsEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer14createNewCacheEP17QAbstract3DSeries")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer10cleanCacheEP17SeriesRenderCache")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer6renderEj")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer11updateThemeEP8Q3DTheme")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer19updateSelectionModeE6QFlagsIN16QAbstract3DGraph13SelectionFlagEE")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer22updateOptimizationHintE6QFlagsIN16QAbstract3DGraph16OptimizationHintEE")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer11updateSceneEP8Q3DScene")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer14updateTexturesEv")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer19initSelectionBufferEv")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer20updateSelectionStateENS_14SelectionStateE")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer17updateDepthBufferEv")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer19updateShadowQualityEN16QAbstract3DGraph13ShadowQualityE")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer11initShadersERK7QStringS2_")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer19initGradientShadersERK7QStringS2_")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer29initStaticSelectedItemShadersERK7QStringS2_S2_S2_")) {
      taken[19] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer21initBackgroundShadersERK7QStringS2_")) {
      taken[20] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer21initCustomItemShadersERK7QStringS2_")) {
      taken[21] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer24initVolumeTextureShadersERK7QStringS2_S2_S2_S2_S2_")) {
      taken[22] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer16initLabelShadersERK7QStringS2_")) {
      taken[23] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer25initCursorPositionShadersERK7QStringS2_")) {
      taken[24] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer24initCursorPositionBufferEv")) {
      taken[25] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer14updateAxisTypeEN15QAbstract3DAxis15AxisOrientationENS0_8AxisTypeE")) {
      taken[26] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer15updateAxisTitleEN15QAbstract3DAxis15AxisOrientationERK7QString")) {
      taken[27] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer16updateAxisLabelsEN15QAbstract3DAxis15AxisOrientationERK5QListI7QStringE")) {
      taken[28] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer15updateAxisRangeEN15QAbstract3DAxis15AxisOrientationEff")) {
      taken[29] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer22updateAxisSegmentCountEN15QAbstract3DAxis15AxisOrientationEi")) {
      taken[30] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer25updateAxisSubSegmentCountEN15QAbstract3DAxis15AxisOrientationEi")) {
      taken[31] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer21updateAxisLabelFormatEN15QAbstract3DAxis15AxisOrientationERK7QString")) {
      taken[32] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer18updateAxisReversedEN15QAbstract3DAxis15AxisOrientationEb")) {
      taken[33] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer19updateAxisFormatterEN15QAbstract3DAxis15AxisOrientationEP21QValue3DAxisFormatter")) {
      taken[34] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer27updateAxisLabelAutoRotationEN15QAbstract3DAxis15AxisOrientationEf")) {
      taken[35] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer25updateAxisTitleVisibilityEN15QAbstract3DAxis15AxisOrientationEb")) {
      taken[36] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer20updateAxisTitleFixedEN15QAbstract3DAxis15AxisOrientationEb")) {
      taken[37] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer18modifiedSeriesListERK5QListIP17QAbstract3DSeriesE")) {
      taken[38] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer15fixMeshFileNameER7QStringN17QAbstract3DSeries4MeshE")) {
      taken[39] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer13addCustomItemEP13QCustom3DItem")) {
      taken[40] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer16updateCustomItemEP16CustomRenderItem")) {
      taken[41] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer17updateAspectRatioEf")) {
      taken[42] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer27updateHorizontalAspectRatioEf")) {
      taken[43] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer11updatePolarEb")) {
      taken[44] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer23updateRadialLabelOffsetEf")) {
      taken[45] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer12updateMarginEf")) {
      taken[46] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer28convertPositionToTranslationERK9QVector3Db")) {
      taken[47] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer14contextCleanupEv")) {
      taken[48] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer16initializeOpenGLEv")) {
      taken[49] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer25handleShadowQualityChangeEv")) {
      taken[50] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer12handleResizeEv")) {
      taken[51] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer18lowerShadowQualityEv")) {
      taken[52] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer15fixCameraTargetER9QVector3D")) {
      taken[53] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18Abstract3DRenderer20getVisibleItemBoundsER9QVector3DS1_")) {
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

  //  void Abstract3DRenderer::updateData()
  void updateData() override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteAbstract3DRendererCall0 cuteCall = reinterpret_cast<CuteAbstract3DRendererCall0>(taken[0]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void Abstract3DRenderer::updateSeries(const QList<QAbstract3DSeries
  //      *> &seriesList)
  void updateSeries(const QList<QAbstract3DSeries *> &seriesList) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteAbstract3DRendererCall1 cuteCall = reinterpret_cast<CuteAbstract3DRendererCall1>(taken[1]);
      cuteCall(this, &seriesList, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DRenderer::updateSeries(seriesList);
  }

  //  void Abstract3DRenderer::updateCustomData(const QList<QCustom3DItem
  //      *> &customItems)
  void updateCustomData(const QList<QCustom3DItem *> &customItems) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteAbstract3DRendererCall2 cuteCall = reinterpret_cast<CuteAbstract3DRendererCall2>(taken[2]);
      cuteCall(this, &customItems, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DRenderer::updateCustomData(customItems);
  }

  //  void Abstract3DRenderer::updateCustomItems()
  void updateCustomItems() override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteAbstract3DRendererCall3 cuteCall = reinterpret_cast<CuteAbstract3DRendererCall3>(taken[3]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DRenderer::updateCustomItems();
  }

  //  void Abstract3DRenderer::updateCustomItemPositions()
  void updateCustomItemPositions() override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteAbstract3DRendererCall4 cuteCall = reinterpret_cast<CuteAbstract3DRendererCall4>(taken[4]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DRenderer::updateCustomItemPositions();
  }

  //  SeriesRenderCache
  //      *Abstract3DRenderer::createNewCache(QAbstract3DSeries *series)
  SeriesRenderCache *createNewCache(QAbstract3DSeries *series) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteAbstract3DRendererCall5 cuteCall = reinterpret_cast<CuteAbstract3DRendererCall5>(taken[5]);
      void * cuteGiven = cuteCall(this, series, &cuteHandled);
      if (cuteHandled) return static_cast<SeriesRenderCache *>(cuteGiven);
    }
    return Abstract3DRenderer::createNewCache(series);
  }

  //  void Abstract3DRenderer::cleanCache(SeriesRenderCache *cache)
  void cleanCache(SeriesRenderCache *cache) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteAbstract3DRendererCall6 cuteCall = reinterpret_cast<CuteAbstract3DRendererCall6>(taken[6]);
      cuteCall(this, cache, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DRenderer::cleanCache(cache);
  }

  //  void Abstract3DRenderer::render(GLuint defaultFboHandle)
  void render(GLuint defaultFboHandle) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteAbstract3DRendererCall7 cuteCall = reinterpret_cast<CuteAbstract3DRendererCall7>(taken[7]);
      cuteCall(this, defaultFboHandle, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DRenderer::render(defaultFboHandle);
  }

  //  void Abstract3DRenderer::updateTheme(Q3DTheme *theme)
  void updateTheme(Q3DTheme *theme) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteAbstract3DRendererCall8 cuteCall = reinterpret_cast<CuteAbstract3DRendererCall8>(taken[8]);
      cuteCall(this, theme, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DRenderer::updateTheme(theme);
  }

  //  void Abstract3DRenderer::updateSelectionMode(QAbstract3DGraph::Select
  //      ionFlags newMode)
  void updateSelectionMode(
      QAbstract3DGraph::SelectionFlags newMode) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteAbstract3DRendererCall9 cuteCall = reinterpret_cast<CuteAbstract3DRendererCall9>(taken[9]);
      cuteCall(this, static_cast<int>(newMode.toInt()), &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DRenderer::updateSelectionMode(newMode);
  }

  //  void Abstract3DRenderer::updateOptimizationHint(QAbstract3DGraph::Opt
  //      imizationHints hint)
  void updateOptimizationHint(
      QAbstract3DGraph::OptimizationHints hint) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteAbstract3DRendererCall10 cuteCall = reinterpret_cast<CuteAbstract3DRendererCall10>(taken[10]);
      cuteCall(this, static_cast<int>(hint.toInt()), &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DRenderer::updateOptimizationHint(hint);
  }

  //  void Abstract3DRenderer::updateScene(Q3DScene *scene)
  void updateScene(Q3DScene *scene) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteAbstract3DRendererCall11 cuteCall = reinterpret_cast<CuteAbstract3DRendererCall11>(taken[11]);
      cuteCall(this, scene, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DRenderer::updateScene(scene);
  }

  //  void Abstract3DRenderer::updateTextures()
  void updateTextures() override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteAbstract3DRendererCall12 cuteCall = reinterpret_cast<CuteAbstract3DRendererCall12>(taken[12]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DRenderer::updateTextures();
  }

  //  void Abstract3DRenderer::initSelectionBuffer()
  void initSelectionBuffer() override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteAbstract3DRendererCall13 cuteCall = reinterpret_cast<CuteAbstract3DRendererCall13>(taken[13]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void Abstract3DRenderer::updateSelectionState(SelectionState state)
  void updateSelectionState(
      Abstract3DRenderer::SelectionState state) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteAbstract3DRendererCall14 cuteCall = reinterpret_cast<CuteAbstract3DRendererCall14>(taken[14]);
      cuteCall(this, static_cast<int>(state), &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DRenderer::updateSelectionState(state);
  }

  //  void Abstract3DRenderer::updateDepthBuffer()
  void updateDepthBuffer() override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteAbstract3DRendererCall15 cuteCall = reinterpret_cast<CuteAbstract3DRendererCall15>(taken[15]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void Abstract3DRenderer::updateShadowQuality(QAbstract3DGraph::Shadow
  //      Quality quality)
  void updateShadowQuality(
      QAbstract3DGraph::ShadowQuality quality) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteAbstract3DRendererCall16 cuteCall = reinterpret_cast<CuteAbstract3DRendererCall16>(taken[16]);
      cuteCall(this, static_cast<int>(quality), &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void Abstract3DRenderer::initShaders(const QString &vertexShader,
  //      const QString &fragmentShader)
  void initShaders(
      const QString &vertexShader,
      const QString &fragmentShader) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteAbstract3DRendererCall17 cuteCall = reinterpret_cast<CuteAbstract3DRendererCall17>(taken[17]);
      cuteCall(this, &vertexShader, &fragmentShader, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void Abstract3DRenderer::initGradientShaders(const QString
  //      &vertexShader, const QString &fragmentShader)
  void initGradientShaders(
      const QString &vertexShader,
      const QString &fragmentShader) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteAbstract3DRendererCall18 cuteCall = reinterpret_cast<CuteAbstract3DRendererCall18>(taken[18]);
      cuteCall(this, &vertexShader, &fragmentShader, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DRenderer::initGradientShaders(vertexShader, fragmentShader);
  }

  //  void Abstract3DRenderer::initStaticSelectedItemShaders(const QString
  //      &vertexShader, const QString &fragmentShader, const QString
  //      &gradientVertexShader, const QString &gradientFragmentShader)
  void initStaticSelectedItemShaders(
      const QString &vertexShader,
      const QString &fragmentShader,
      const QString &gradientVertexShader,
      const QString &gradientFragmentShader) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteAbstract3DRendererCall19 cuteCall = reinterpret_cast<CuteAbstract3DRendererCall19>(taken[19]);
      cuteCall(this, &vertexShader, &fragmentShader, &gradientVertexShader, &gradientFragmentShader, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DRenderer::initStaticSelectedItemShaders(vertexShader, fragmentShader, gradientVertexShader, gradientFragmentShader);
  }

  //  void Abstract3DRenderer::initBackgroundShaders(const QString
  //      &vertexShader, const QString &fragmentShader)
  void initBackgroundShaders(
      const QString &vertexShader,
      const QString &fragmentShader) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteAbstract3DRendererCall20 cuteCall = reinterpret_cast<CuteAbstract3DRendererCall20>(taken[20]);
      cuteCall(this, &vertexShader, &fragmentShader, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void Abstract3DRenderer::initCustomItemShaders(const QString
  //      &vertexShader, const QString &fragmentShader)
  void initCustomItemShaders(
      const QString &vertexShader,
      const QString &fragmentShader) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteAbstract3DRendererCall21 cuteCall = reinterpret_cast<CuteAbstract3DRendererCall21>(taken[21]);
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
    if (taken[22]) {
      int cuteHandled = 0;
      CuteAbstract3DRendererCall22 cuteCall = reinterpret_cast<CuteAbstract3DRendererCall22>(taken[22]);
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
    if (taken[23]) {
      int cuteHandled = 0;
      CuteAbstract3DRendererCall23 cuteCall = reinterpret_cast<CuteAbstract3DRendererCall23>(taken[23]);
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
    if (taken[24]) {
      int cuteHandled = 0;
      CuteAbstract3DRendererCall24 cuteCall = reinterpret_cast<CuteAbstract3DRendererCall24>(taken[24]);
      cuteCall(this, &vertexShader, &fragmentShader, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DRenderer::initCursorPositionShaders(vertexShader, fragmentShader);
  }

  //  void Abstract3DRenderer::initCursorPositionBuffer()
  void initCursorPositionBuffer() override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteAbstract3DRendererCall25 cuteCall = reinterpret_cast<CuteAbstract3DRendererCall25>(taken[25]);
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
    if (taken[26]) {
      int cuteHandled = 0;
      CuteAbstract3DRendererCall26 cuteCall = reinterpret_cast<CuteAbstract3DRendererCall26>(taken[26]);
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
    if (taken[27]) {
      int cuteHandled = 0;
      CuteAbstract3DRendererCall27 cuteCall = reinterpret_cast<CuteAbstract3DRendererCall27>(taken[27]);
      cuteCall(this, static_cast<int>(orientation), &title, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DRenderer::updateAxisTitle(orientation, title);
  }

  //  void
  //      Abstract3DRenderer::updateAxisLabels(QAbstract3DAxis::AxisOrienta
  //      tion orientation, const QStringList &labels)
  void updateAxisLabels(
      QAbstract3DAxis::AxisOrientation orientation,
      const QStringList &labels) override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteAbstract3DRendererCall28 cuteCall = reinterpret_cast<CuteAbstract3DRendererCall28>(taken[28]);
      cuteCall(this, static_cast<int>(orientation), &labels, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DRenderer::updateAxisLabels(orientation, labels);
  }

  //  void
  //      Abstract3DRenderer::updateAxisRange(QAbstract3DAxis::AxisOrientat
  //      ion orientation, float min, float max)
  void updateAxisRange(
      QAbstract3DAxis::AxisOrientation orientation,
      float min,
      float max) override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteAbstract3DRendererCall29 cuteCall = reinterpret_cast<CuteAbstract3DRendererCall29>(taken[29]);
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
    if (taken[30]) {
      int cuteHandled = 0;
      CuteAbstract3DRendererCall30 cuteCall = reinterpret_cast<CuteAbstract3DRendererCall30>(taken[30]);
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
    if (taken[31]) {
      int cuteHandled = 0;
      CuteAbstract3DRendererCall31 cuteCall = reinterpret_cast<CuteAbstract3DRendererCall31>(taken[31]);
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
    if (taken[32]) {
      int cuteHandled = 0;
      CuteAbstract3DRendererCall32 cuteCall = reinterpret_cast<CuteAbstract3DRendererCall32>(taken[32]);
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
    if (taken[33]) {
      int cuteHandled = 0;
      CuteAbstract3DRendererCall33 cuteCall = reinterpret_cast<CuteAbstract3DRendererCall33>(taken[33]);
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
    if (taken[34]) {
      int cuteHandled = 0;
      CuteAbstract3DRendererCall34 cuteCall = reinterpret_cast<CuteAbstract3DRendererCall34>(taken[34]);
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
    if (taken[35]) {
      int cuteHandled = 0;
      CuteAbstract3DRendererCall35 cuteCall = reinterpret_cast<CuteAbstract3DRendererCall35>(taken[35]);
      cuteCall(this, static_cast<int>(orientation), angle, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DRenderer::updateAxisLabelAutoRotation(orientation, angle);
  }

  //  void Abstract3DRenderer::updateAxisTitleVisibility(QAbstract3DAxis::A
  //      xisOrientation orientation, bool visible)
  void updateAxisTitleVisibility(
      QAbstract3DAxis::AxisOrientation orientation,
      bool visible) override {
    if (taken[36]) {
      int cuteHandled = 0;
      CuteAbstract3DRendererCall36 cuteCall = reinterpret_cast<CuteAbstract3DRendererCall36>(taken[36]);
      cuteCall(this, static_cast<int>(orientation), visible, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DRenderer::updateAxisTitleVisibility(orientation, visible);
  }

  //  void Abstract3DRenderer::updateAxisTitleFixed(QAbstract3DAxis::AxisOr
  //      ientation orientation, bool fixed)
  void updateAxisTitleFixed(
      QAbstract3DAxis::AxisOrientation orientation,
      bool fixed) override {
    if (taken[37]) {
      int cuteHandled = 0;
      CuteAbstract3DRendererCall37 cuteCall = reinterpret_cast<CuteAbstract3DRendererCall37>(taken[37]);
      cuteCall(this, static_cast<int>(orientation), fixed, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DRenderer::updateAxisTitleFixed(orientation, fixed);
  }

  //  void Abstract3DRenderer::modifiedSeriesList(const
  //      QList<QAbstract3DSeries *> &seriesList)
  void modifiedSeriesList(
      const QList<QAbstract3DSeries *> &seriesList) override {
    if (taken[38]) {
      int cuteHandled = 0;
      CuteAbstract3DRendererCall38 cuteCall = reinterpret_cast<CuteAbstract3DRendererCall38>(taken[38]);
      cuteCall(this, &seriesList, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DRenderer::modifiedSeriesList(seriesList);
  }

  //  void Abstract3DRenderer::fixMeshFileName(QString &fileName,
  //      QAbstract3DSeries::Mesh mesh)
  void fixMeshFileName(
      QString &fileName,
      QAbstract3DSeries::Mesh mesh) override {
    if (taken[39]) {
      int cuteHandled = 0;
      CuteAbstract3DRendererCall39 cuteCall = reinterpret_cast<CuteAbstract3DRendererCall39>(taken[39]);
      cuteCall(this, &fileName, static_cast<int>(mesh), &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DRenderer::fixMeshFileName(fileName, mesh);
  }

  //  CustomRenderItem *Abstract3DRenderer::addCustomItem(QCustom3DItem
  //      *item)
  CustomRenderItem *addCustomItem(QCustom3DItem *item) override {
    if (taken[40]) {
      int cuteHandled = 0;
      CuteAbstract3DRendererCall40 cuteCall = reinterpret_cast<CuteAbstract3DRendererCall40>(taken[40]);
      void * cuteGiven = cuteCall(this, item, &cuteHandled);
      if (cuteHandled) return static_cast<CustomRenderItem *>(cuteGiven);
    }
    return Abstract3DRenderer::addCustomItem(item);
  }

  //  void Abstract3DRenderer::updateCustomItem(CustomRenderItem
  //      *renderItem)
  void updateCustomItem(CustomRenderItem *renderItem) override {
    if (taken[41]) {
      int cuteHandled = 0;
      CuteAbstract3DRendererCall41 cuteCall = reinterpret_cast<CuteAbstract3DRendererCall41>(taken[41]);
      cuteCall(this, renderItem, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DRenderer::updateCustomItem(renderItem);
  }

  //  void Abstract3DRenderer::updateAspectRatio(float ratio)
  void updateAspectRatio(float ratio) override {
    if (taken[42]) {
      int cuteHandled = 0;
      CuteAbstract3DRendererCall42 cuteCall = reinterpret_cast<CuteAbstract3DRendererCall42>(taken[42]);
      cuteCall(this, ratio, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DRenderer::updateAspectRatio(ratio);
  }

  //  void Abstract3DRenderer::updateHorizontalAspectRatio(float ratio)
  void updateHorizontalAspectRatio(float ratio) override {
    if (taken[43]) {
      int cuteHandled = 0;
      CuteAbstract3DRendererCall43 cuteCall = reinterpret_cast<CuteAbstract3DRendererCall43>(taken[43]);
      cuteCall(this, ratio, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DRenderer::updateHorizontalAspectRatio(ratio);
  }

  //  void Abstract3DRenderer::updatePolar(bool enable)
  void updatePolar(bool enable) override {
    if (taken[44]) {
      int cuteHandled = 0;
      CuteAbstract3DRendererCall44 cuteCall = reinterpret_cast<CuteAbstract3DRendererCall44>(taken[44]);
      cuteCall(this, enable, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DRenderer::updatePolar(enable);
  }

  //  void Abstract3DRenderer::updateRadialLabelOffset(float offset)
  void updateRadialLabelOffset(float offset) override {
    if (taken[45]) {
      int cuteHandled = 0;
      CuteAbstract3DRendererCall45 cuteCall = reinterpret_cast<CuteAbstract3DRendererCall45>(taken[45]);
      cuteCall(this, offset, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DRenderer::updateRadialLabelOffset(offset);
  }

  //  void Abstract3DRenderer::updateMargin(float margin)
  void updateMargin(float margin) override {
    if (taken[46]) {
      int cuteHandled = 0;
      CuteAbstract3DRendererCall46 cuteCall = reinterpret_cast<CuteAbstract3DRendererCall46>(taken[46]);
      cuteCall(this, margin, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DRenderer::updateMargin(margin);
  }

  //  QVector3D Abstract3DRenderer::convertPositionToTranslation(const
  //      QVector3D &position, bool isAbsolute)
  QVector3D convertPositionToTranslation(
      const QVector3D &position,
      bool isAbsolute) override {
    if (taken[47]) {
      int cuteHandled = 0;
      CuteAbstract3DRendererCall47 cuteCall = reinterpret_cast<CuteAbstract3DRendererCall47>(taken[47]);
      const QVector3D * cuteGiven = cuteCall(this, &position, isAbsolute, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QVector3D();
  }

  //  void Abstract3DRenderer::contextCleanup()
  void contextCleanup() override {
    if (taken[48]) {
      int cuteHandled = 0;
      CuteAbstract3DRendererCall48 cuteCall = reinterpret_cast<CuteAbstract3DRendererCall48>(taken[48]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DRenderer::contextCleanup();
  }

  //  void Abstract3DRenderer::initializeOpenGL()
  void initializeOpenGL() override {
    if (taken[49]) {
      int cuteHandled = 0;
      CuteAbstract3DRendererCall49 cuteCall = reinterpret_cast<CuteAbstract3DRendererCall49>(taken[49]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DRenderer::initializeOpenGL();
  }

  //  void Abstract3DRenderer::handleShadowQualityChange()
  void handleShadowQualityChange() override {
    if (taken[50]) {
      int cuteHandled = 0;
      CuteAbstract3DRendererCall50 cuteCall = reinterpret_cast<CuteAbstract3DRendererCall50>(taken[50]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DRenderer::handleShadowQualityChange();
  }

  //  void Abstract3DRenderer::handleResize()
  void handleResize() override {
    if (taken[51]) {
      int cuteHandled = 0;
      CuteAbstract3DRendererCall51 cuteCall = reinterpret_cast<CuteAbstract3DRendererCall51>(taken[51]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DRenderer::handleResize();
  }

  //  void Abstract3DRenderer::lowerShadowQuality()
  void lowerShadowQuality() override {
    if (taken[52]) {
      int cuteHandled = 0;
      CuteAbstract3DRendererCall52 cuteCall = reinterpret_cast<CuteAbstract3DRendererCall52>(taken[52]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DRenderer::lowerShadowQuality();
  }

  //  void Abstract3DRenderer::fixCameraTarget(QVector3D &target)
  void fixCameraTarget(QVector3D &target) override {
    if (taken[53]) {
      int cuteHandled = 0;
      CuteAbstract3DRendererCall53 cuteCall = reinterpret_cast<CuteAbstract3DRendererCall53>(taken[53]);
      cuteCall(this, &target, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void Abstract3DRenderer::getVisibleItemBounds(QVector3D &minBounds,
  //      QVector3D &maxBounds)
  void getVisibleItemBounds(
      QVector3D &minBounds,
      QVector3D &maxBounds) override {
    if (taken[54]) {
      int cuteHandled = 0;
      CuteAbstract3DRendererCall54 cuteCall = reinterpret_cast<CuteAbstract3DRendererCall54>(taken[54]);
      cuteCall(this, &minBounds, &maxBounds, &cuteHandled);
      if (cuteHandled) return;
    }
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[55]) {
      int cuteHandled = 0;
      CuteAbstract3DRendererCall55 cuteCall = reinterpret_cast<CuteAbstract3DRendererCall55>(taken[55]);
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
      CuteAbstract3DRendererCall56 cuteCall = reinterpret_cast<CuteAbstract3DRendererCall56>(taken[56]);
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
      CuteAbstract3DRendererCall57 cuteCall = reinterpret_cast<CuteAbstract3DRendererCall57>(taken[57]);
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
      CuteAbstract3DRendererCall58 cuteCall = reinterpret_cast<CuteAbstract3DRendererCall58>(taken[58]);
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
      CuteAbstract3DRendererCall59 cuteCall = reinterpret_cast<CuteAbstract3DRendererCall59>(taken[59]);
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
      CuteAbstract3DRendererCall60 cuteCall = reinterpret_cast<CuteAbstract3DRendererCall60>(taken[60]);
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
      CuteAbstract3DRendererCall61 cuteCall = reinterpret_cast<CuteAbstract3DRendererCall61>(taken[61]);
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
    return cuteClassMeta ? cuteClassMeta : Abstract3DRenderer::metaObject();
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
    return Abstract3DRenderer::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *Abstract3DRenderer::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK18Abstract3DRenderer10metaObjectEv(
    const Abstract3DRenderer *self) {
  return self->metaObject();
}

//  void *Abstract3DRenderer::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN18Abstract3DRenderer11qt_metacastEPKc(
    Abstract3DRenderer *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int Abstract3DRenderer::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN18Abstract3DRenderer11qt_metacallEN11QMetaObject4CallEiPPv(
    Abstract3DRenderer *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  Abstract3DRenderer::~Abstract3DRenderer()
extern "C" Q_DECL_EXPORT
void ritual_ZN18Abstract3DRendererD1Ev(Abstract3DRenderer *self) {
  delete self;
}

//  void Abstract3DRenderer::updateData()
extern "C" Q_DECL_EXPORT
void ritual_ZN18Abstract3DRenderer10updateDataEv(Abstract3DRenderer *self) {
  self->updateData();
}

//  void Abstract3DRenderer::updateSeries(const QList<QAbstract3DSeries *>
//      &seriesList)
extern "C" Q_DECL_EXPORT
void ritual_ZN18Abstract3DRenderer12updateSeriesERK5QListIP17QAbstract3DSeriesE(
    Abstract3DRenderer *self,
    const QList<QAbstract3DSeries *> *seriesList) {
  self->updateSeries(*seriesList);
}

//  void Abstract3DRenderer::updateCustomData(const QList<QCustom3DItem *>
//      &customItems)
extern "C" Q_DECL_EXPORT
void ritual_ZN18Abstract3DRenderer16updateCustomDataERK5QListIP13QCustom3DItemE(
    Abstract3DRenderer *self,
    const QList<QCustom3DItem *> *customItems) {
  self->updateCustomData(*customItems);
}

//  void Abstract3DRenderer::updateCustomItems()
extern "C" Q_DECL_EXPORT
void ritual_ZN18Abstract3DRenderer17updateCustomItemsEv(
    Abstract3DRenderer *self) {
  self->updateCustomItems();
}

//  void Abstract3DRenderer::updateCustomItemPositions()
extern "C" Q_DECL_EXPORT
void ritual_ZN18Abstract3DRenderer25updateCustomItemPositionsEv(
    Abstract3DRenderer *self) {
  self->updateCustomItemPositions();
}

//  SeriesRenderCache *Abstract3DRenderer::createNewCache(QAbstract3DSeries
//      *series)
extern "C" Q_DECL_EXPORT
SeriesRenderCache *ritual_ZN18Abstract3DRenderer14createNewCacheEP17QAbstract3DSeries(
    Abstract3DRenderer *self,
    QAbstract3DSeries *series) {
  return self->createNewCache(series);
}

//  void Abstract3DRenderer::cleanCache(SeriesRenderCache *cache)
extern "C" Q_DECL_EXPORT
void ritual_ZN18Abstract3DRenderer10cleanCacheEP17SeriesRenderCache(
    Abstract3DRenderer *self,
    SeriesRenderCache *cache) {
  self->cleanCache(cache);
}

//  void Abstract3DRenderer::render(GLuint defaultFboHandle)
extern "C" Q_DECL_EXPORT
void ritual_ZN18Abstract3DRenderer6renderEj(
    Abstract3DRenderer *self,
    GLuint defaultFboHandle) {
  self->render(defaultFboHandle);
}

//  void Abstract3DRenderer::updateTheme(Q3DTheme *theme)
extern "C" Q_DECL_EXPORT
void ritual_ZN18Abstract3DRenderer11updateThemeEP8Q3DTheme(
    Abstract3DRenderer *self,
    Q3DTheme *theme) {
  self->updateTheme(theme);
}

//  void
//      Abstract3DRenderer::updateSelectionMode(QAbstract3DGraph::SelectionFl
//      ags newMode)
extern "C" Q_DECL_EXPORT
void ritual_ZN18Abstract3DRenderer19updateSelectionModeE6QFlagsIN16QAbstract3DGraph13SelectionFlagEE(
    Abstract3DRenderer *self,
    int newMode) {
  self->updateSelectionMode(
      QFlags<QAbstract3DGraph::SelectionFlag>::fromInt(newMode));
}

//  void Abstract3DRenderer::updateOptimizationHint(QAbstract3DGraph::Optimiz
//      ationHints hint)
extern "C" Q_DECL_EXPORT
void ritual_ZN18Abstract3DRenderer22updateOptimizationHintE6QFlagsIN16QAbstract3DGraph16OptimizationHintEE(
    Abstract3DRenderer *self,
    int hint) {
  self->updateOptimizationHint(
      QFlags<QAbstract3DGraph::OptimizationHint>::fromInt(hint));
}

//  void Abstract3DRenderer::updateScene(Q3DScene *scene)
extern "C" Q_DECL_EXPORT
void ritual_ZN18Abstract3DRenderer11updateSceneEP8Q3DScene(
    Abstract3DRenderer *self,
    Q3DScene *scene) {
  self->updateScene(scene);
}

//  void Abstract3DRenderer::updateTextures()
extern "C" Q_DECL_EXPORT
void ritual_ZN18Abstract3DRenderer14updateTexturesEv(
    Abstract3DRenderer *self) {
  self->updateTextures();
}

//  void Abstract3DRenderer::initSelectionBuffer()
extern "C" Q_DECL_EXPORT
void ritual_ZN18Abstract3DRenderer19initSelectionBufferEv(
    Abstract3DRenderer *self) {
  self->initSelectionBuffer();
}

//  void Abstract3DRenderer::updateSelectionState(SelectionState state)
extern "C" Q_DECL_EXPORT
void ritual_ZN18Abstract3DRenderer20updateSelectionStateENS_14SelectionStateE(
    Abstract3DRenderer *self,
    Abstract3DRenderer::SelectionState state) {
  self->updateSelectionState(state);
}

//  void Abstract3DRenderer::updateDepthBuffer()
extern "C" Q_DECL_EXPORT
void ritual_ZN18Abstract3DRenderer17updateDepthBufferEv(
    Abstract3DRenderer *self) {
  self->updateDepthBuffer();
}

//  void
//      Abstract3DRenderer::updateShadowQuality(QAbstract3DGraph::ShadowQuali
//      ty quality)
extern "C" Q_DECL_EXPORT
void ritual_ZN18Abstract3DRenderer19updateShadowQualityEN16QAbstract3DGraph13ShadowQualityE(
    Abstract3DRenderer *self,
    QAbstract3DGraph::ShadowQuality quality) {
  self->updateShadowQuality(quality);
}

//  void Abstract3DRenderer::initShaders(const QString &vertexShader, const
//      QString &fragmentShader)
extern "C" Q_DECL_EXPORT
void ritual_ZN18Abstract3DRenderer11initShadersERK7QStringS2_(
    Abstract3DRenderer *self,
    const QString *vertexShader,
    const QString *fragmentShader) {
  self->initShaders(*vertexShader, *fragmentShader);
}

//  void Abstract3DRenderer::initGradientShaders(const QString &vertexShader,
//      const QString &fragmentShader)
extern "C" Q_DECL_EXPORT
void ritual_ZN18Abstract3DRenderer19initGradientShadersERK7QStringS2_(
    Abstract3DRenderer *self,
    const QString *vertexShader,
    const QString *fragmentShader) {
  self->initGradientShaders(*vertexShader, *fragmentShader);
}

//  void Abstract3DRenderer::initStaticSelectedItemShaders(const QString
//      &vertexShader, const QString &fragmentShader, const QString
//      &gradientVertexShader, const QString &gradientFragmentShader)
extern "C" Q_DECL_EXPORT
void ritual_ZN18Abstract3DRenderer29initStaticSelectedItemShadersERK7QStringS2_S2_S2_(
    Abstract3DRenderer *self,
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

//  void Abstract3DRenderer::initBackgroundShaders(const QString
//      &vertexShader, const QString &fragmentShader)
extern "C" Q_DECL_EXPORT
void ritual_ZN18Abstract3DRenderer21initBackgroundShadersERK7QStringS2_(
    Abstract3DRenderer *self,
    const QString *vertexShader,
    const QString *fragmentShader) {
  self->initBackgroundShaders(*vertexShader, *fragmentShader);
}

//  void Abstract3DRenderer::initCustomItemShaders(const QString
//      &vertexShader, const QString &fragmentShader)
extern "C" Q_DECL_EXPORT
void ritual_ZN18Abstract3DRenderer21initCustomItemShadersERK7QStringS2_(
    Abstract3DRenderer *self,
    const QString *vertexShader,
    const QString *fragmentShader) {
  self->initCustomItemShaders(*vertexShader, *fragmentShader);
}

//  void Abstract3DRenderer::initVolumeTextureShaders(const QString
//      &vertexShader, const QString &fragmentShader, const QString
//      &fragmentLowDefShader, const QString &sliceShader, const QString
//      &sliceFrameVertexShader, const QString &sliceFrameShader)
extern "C" Q_DECL_EXPORT
void ritual_ZN18Abstract3DRenderer24initVolumeTextureShadersERK7QStringS2_S2_S2_S2_S2_(
    Abstract3DRenderer *self,
    const QString *vertexShader,
    const QString *fragmentShader,
    const QString *fragmentLowDefShader,
    const QString *sliceShader,
    const QString *sliceFrameVertexShader,
    const QString *sliceFrameShader) {
  self->initVolumeTextureShaders(
      *vertexShader,
      *fragmentShader,
      *fragmentLowDefShader,
      *sliceShader,
      *sliceFrameVertexShader,
      *sliceFrameShader);
}

//  void Abstract3DRenderer::initLabelShaders(const QString &vertexShader,
//      const QString &fragmentShader)
extern "C" Q_DECL_EXPORT
void ritual_ZN18Abstract3DRenderer16initLabelShadersERK7QStringS2_(
    Abstract3DRenderer *self,
    const QString *vertexShader,
    const QString *fragmentShader) {
  self->initLabelShaders(*vertexShader, *fragmentShader);
}

//  void Abstract3DRenderer::initCursorPositionShaders(const QString
//      &vertexShader, const QString &fragmentShader)
extern "C" Q_DECL_EXPORT
void ritual_ZN18Abstract3DRenderer25initCursorPositionShadersERK7QStringS2_(
    Abstract3DRenderer *self,
    const QString *vertexShader,
    const QString *fragmentShader) {
  self->initCursorPositionShaders(*vertexShader, *fragmentShader);
}

//  void Abstract3DRenderer::initCursorPositionBuffer()
extern "C" Q_DECL_EXPORT
void ritual_ZN18Abstract3DRenderer24initCursorPositionBufferEv(
    Abstract3DRenderer *self) {
  self->initCursorPositionBuffer();
}

//  void Abstract3DRenderer::updateAxisType(QAbstract3DAxis::AxisOrientation
//      orientation, QAbstract3DAxis::AxisType type)
extern "C" Q_DECL_EXPORT
void ritual_ZN18Abstract3DRenderer14updateAxisTypeEN15QAbstract3DAxis15AxisOrientationENS0_8AxisTypeE(
    Abstract3DRenderer *self,
    QAbstract3DAxis::AxisOrientation orientation,
    QAbstract3DAxis::AxisType type) {
  self->updateAxisType(orientation, type);
}

//  void Abstract3DRenderer::updateAxisTitle(QAbstract3DAxis::AxisOrientation
//      orientation, const QString &title)
extern "C" Q_DECL_EXPORT
void ritual_ZN18Abstract3DRenderer15updateAxisTitleEN15QAbstract3DAxis15AxisOrientationERK7QString(
    Abstract3DRenderer *self,
    QAbstract3DAxis::AxisOrientation orientation,
    const QString *title) {
  self->updateAxisTitle(orientation, *title);
}

//  void
//      Abstract3DRenderer::updateAxisLabels(QAbstract3DAxis::AxisOrientation
//      orientation, const QStringList &labels)
extern "C" Q_DECL_EXPORT
void ritual_ZN18Abstract3DRenderer16updateAxisLabelsEN15QAbstract3DAxis15AxisOrientationERK5QListI7QStringE(
    Abstract3DRenderer *self,
    QAbstract3DAxis::AxisOrientation orientation,
    const QList<QString> *labels) {
  self->updateAxisLabels(orientation, *labels);
}

//  void Abstract3DRenderer::updateAxisRange(QAbstract3DAxis::AxisOrientation
//      orientation, float min, float max)
extern "C" Q_DECL_EXPORT
void ritual_ZN18Abstract3DRenderer15updateAxisRangeEN15QAbstract3DAxis15AxisOrientationEff(
    Abstract3DRenderer *self,
    QAbstract3DAxis::AxisOrientation orientation,
    float min,
    float max) {
  self->updateAxisRange(orientation, min, max);
}

//  void Abstract3DRenderer::updateAxisSegmentCount(QAbstract3DAxis::AxisOrie
//      ntation orientation, int count)
extern "C" Q_DECL_EXPORT
void ritual_ZN18Abstract3DRenderer22updateAxisSegmentCountEN15QAbstract3DAxis15AxisOrientationEi(
    Abstract3DRenderer *self,
    QAbstract3DAxis::AxisOrientation orientation,
    int count) {
  self->updateAxisSegmentCount(orientation, count);
}

//  void Abstract3DRenderer::updateAxisSubSegmentCount(QAbstract3DAxis::AxisO
//      rientation orientation, int count)
extern "C" Q_DECL_EXPORT
void ritual_ZN18Abstract3DRenderer25updateAxisSubSegmentCountEN15QAbstract3DAxis15AxisOrientationEi(
    Abstract3DRenderer *self,
    QAbstract3DAxis::AxisOrientation orientation,
    int count) {
  self->updateAxisSubSegmentCount(orientation, count);
}

//  void Abstract3DRenderer::updateAxisLabelFormat(QAbstract3DAxis::AxisOrien
//      tation orientation, const QString &format)
extern "C" Q_DECL_EXPORT
void ritual_ZN18Abstract3DRenderer21updateAxisLabelFormatEN15QAbstract3DAxis15AxisOrientationERK7QString(
    Abstract3DRenderer *self,
    QAbstract3DAxis::AxisOrientation orientation,
    const QString *format) {
  self->updateAxisLabelFormat(orientation, *format);
}

//  void
//      Abstract3DRenderer::updateAxisReversed(QAbstract3DAxis::AxisOrientati
//      on orientation, bool enable)
extern "C" Q_DECL_EXPORT
void ritual_ZN18Abstract3DRenderer18updateAxisReversedEN15QAbstract3DAxis15AxisOrientationEb(
    Abstract3DRenderer *self,
    QAbstract3DAxis::AxisOrientation orientation,
    bool enable) {
  self->updateAxisReversed(orientation, enable);
}

//  void
//      Abstract3DRenderer::updateAxisFormatter(QAbstract3DAxis::AxisOrientat
//      ion orientation, QValue3DAxisFormatter *formatter)
extern "C" Q_DECL_EXPORT
void ritual_ZN18Abstract3DRenderer19updateAxisFormatterEN15QAbstract3DAxis15AxisOrientationEP21QValue3DAxisFormatter(
    Abstract3DRenderer *self,
    QAbstract3DAxis::AxisOrientation orientation,
    QValue3DAxisFormatter *formatter) {
  self->updateAxisFormatter(orientation, formatter);
}

//  void Abstract3DRenderer::updateAxisLabelAutoRotation(QAbstract3DAxis::Axi
//      sOrientation orientation, float angle)
extern "C" Q_DECL_EXPORT
void ritual_ZN18Abstract3DRenderer27updateAxisLabelAutoRotationEN15QAbstract3DAxis15AxisOrientationEf(
    Abstract3DRenderer *self,
    QAbstract3DAxis::AxisOrientation orientation,
    float angle) {
  self->updateAxisLabelAutoRotation(orientation, angle);
}

//  void Abstract3DRenderer::updateAxisTitleVisibility(QAbstract3DAxis::AxisO
//      rientation orientation, bool visible)
extern "C" Q_DECL_EXPORT
void ritual_ZN18Abstract3DRenderer25updateAxisTitleVisibilityEN15QAbstract3DAxis15AxisOrientationEb(
    Abstract3DRenderer *self,
    QAbstract3DAxis::AxisOrientation orientation,
    bool visible) {
  self->updateAxisTitleVisibility(orientation, visible);
}

//  void
//      Abstract3DRenderer::updateAxisTitleFixed(QAbstract3DAxis::AxisOrienta
//      tion orientation, bool fixed)
extern "C" Q_DECL_EXPORT
void ritual_ZN18Abstract3DRenderer20updateAxisTitleFixedEN15QAbstract3DAxis15AxisOrientationEb(
    Abstract3DRenderer *self,
    QAbstract3DAxis::AxisOrientation orientation,
    bool fixed) {
  self->updateAxisTitleFixed(orientation, fixed);
}

//  void Abstract3DRenderer::modifiedSeriesList(const QList<QAbstract3DSeries
//      *> &seriesList)
extern "C" Q_DECL_EXPORT
void ritual_ZN18Abstract3DRenderer18modifiedSeriesListERK5QListIP17QAbstract3DSeriesE(
    Abstract3DRenderer *self,
    const QList<QAbstract3DSeries *> *seriesList) {
  self->modifiedSeriesList(*seriesList);
}

//  void Abstract3DRenderer::fixMeshFileName(QString &fileName,
//      QAbstract3DSeries::Mesh mesh)
extern "C" Q_DECL_EXPORT
void ritual_ZN18Abstract3DRenderer15fixMeshFileNameER7QStringN17QAbstract3DSeries4MeshE(
    Abstract3DRenderer *self,
    QString *fileName,
    QAbstract3DSeries::Mesh mesh) {
  self->fixMeshFileName(*fileName, mesh);
}

//  CustomRenderItem *Abstract3DRenderer::addCustomItem(QCustom3DItem *item)
extern "C" Q_DECL_EXPORT
CustomRenderItem *ritual_ZN18Abstract3DRenderer13addCustomItemEP13QCustom3DItem(
    Abstract3DRenderer *self,
    QCustom3DItem *item) {
  return self->addCustomItem(item);
}

//  void Abstract3DRenderer::updateCustomItem(CustomRenderItem *renderItem)
extern "C" Q_DECL_EXPORT
void ritual_ZN18Abstract3DRenderer16updateCustomItemEP16CustomRenderItem(
    Abstract3DRenderer *self,
    CustomRenderItem *renderItem) {
  self->updateCustomItem(renderItem);
}

//  void Abstract3DRenderer::updateAspectRatio(float ratio)
extern "C" Q_DECL_EXPORT
void ritual_ZN18Abstract3DRenderer17updateAspectRatioEf(
    Abstract3DRenderer *self,
    float ratio) {
  self->updateAspectRatio(ratio);
}

//  void Abstract3DRenderer::updateHorizontalAspectRatio(float ratio)
extern "C" Q_DECL_EXPORT
void ritual_ZN18Abstract3DRenderer27updateHorizontalAspectRatioEf(
    Abstract3DRenderer *self,
    float ratio) {
  self->updateHorizontalAspectRatio(ratio);
}

//  void Abstract3DRenderer::updatePolar(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_ZN18Abstract3DRenderer11updatePolarEb(
    Abstract3DRenderer *self,
    bool enable) {
  self->updatePolar(enable);
}

//  void Abstract3DRenderer::updateRadialLabelOffset(float offset)
extern "C" Q_DECL_EXPORT
void ritual_ZN18Abstract3DRenderer23updateRadialLabelOffsetEf(
    Abstract3DRenderer *self,
    float offset) {
  self->updateRadialLabelOffset(offset);
}

//  void Abstract3DRenderer::updateMargin(float margin)
extern "C" Q_DECL_EXPORT
void ritual_ZN18Abstract3DRenderer12updateMarginEf(
    Abstract3DRenderer *self,
    float margin) {
  self->updateMargin(margin);
}

//  QVector3D Abstract3DRenderer::convertPositionToTranslation(const
//      QVector3D &position, bool isAbsolute)
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZN18Abstract3DRenderer28convertPositionToTranslationERK9QVector3Db(
    Abstract3DRenderer *self,
    const QVector3D *position,
    bool isAbsolute) {
  return new QVector3D(
      self->convertPositionToTranslation(
          *position,
          isAbsolute));
}

//  bool Abstract3DRenderer::isClickQueryResolved() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18Abstract3DRenderer20isClickQueryResolvedEv(
    const Abstract3DRenderer *self) {
  return self->isClickQueryResolved();
}

//  void Abstract3DRenderer::clearClickQueryResolved()
extern "C" Q_DECL_EXPORT
void ritual_ZN18Abstract3DRenderer23clearClickQueryResolvedEv(
    Abstract3DRenderer *self) {
  self->clearClickQueryResolved();
}

//  QPoint Abstract3DRenderer::cachedClickQuery() const
extern "C" Q_DECL_EXPORT
QPoint *ritual_ZNK18Abstract3DRenderer16cachedClickQueryEv(
    const Abstract3DRenderer *self) {
  return new QPoint(self->cachedClickQuery());
}

//  QAbstract3DSeries *Abstract3DRenderer::clickedSeries() const
extern "C" Q_DECL_EXPORT
QAbstract3DSeries *ritual_ZNK18Abstract3DRenderer13clickedSeriesEv(
    const Abstract3DRenderer *self) {
  return self->clickedSeries();
}

//  QAbstract3DGraph::ElementType Abstract3DRenderer::clickedType()
extern "C" Q_DECL_EXPORT
QAbstract3DGraph::ElementType ritual_ZN18Abstract3DRenderer11clickedTypeEv(
    Abstract3DRenderer *self) {
  return self->clickedType();
}

//  bool Abstract3DRenderer::isGraphPositionQueryResolved() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18Abstract3DRenderer28isGraphPositionQueryResolvedEv(
    const Abstract3DRenderer *self) {
  return self->isGraphPositionQueryResolved();
}

//  void Abstract3DRenderer::clearGraphPositionQueryResolved()
extern "C" Q_DECL_EXPORT
void ritual_ZN18Abstract3DRenderer31clearGraphPositionQueryResolvedEv(
    Abstract3DRenderer *self) {
  self->clearGraphPositionQueryResolved();
}

//  QVector3D Abstract3DRenderer::queriedGraphPosition() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK18Abstract3DRenderer20queriedGraphPositionEv(
    const Abstract3DRenderer *self) {
  return new QVector3D(self->queriedGraphPosition());
}

//  QPoint Abstract3DRenderer::cachedGraphPositionQuery() const
extern "C" Q_DECL_EXPORT
QPoint *ritual_ZNK18Abstract3DRenderer24cachedGraphPositionQueryEv(
    const Abstract3DRenderer *self) {
  return new QPoint(self->cachedGraphPositionQuery());
}

//  LabelItem &Abstract3DRenderer::selectionLabelItem()
extern "C" Q_DECL_EXPORT
LabelItem *ritual_ZN18Abstract3DRenderer18selectionLabelItemEv(
    Abstract3DRenderer *self) {
  return &(self->selectionLabelItem());
}

//  void Abstract3DRenderer::setSelectionLabel(const QString &label)
extern "C" Q_DECL_EXPORT
void ritual_ZN18Abstract3DRenderer17setSelectionLabelERK7QString(
    Abstract3DRenderer *self,
    const QString *label) {
  self->setSelectionLabel(*label);
}

//  QString &Abstract3DRenderer::selectionLabel()
extern "C" Q_DECL_EXPORT
QString *ritual_ZN18Abstract3DRenderer14selectionLabelEv(
    Abstract3DRenderer *self) {
  return &(self->selectionLabel());
}

//  QVector4D Abstract3DRenderer::indexToSelectionColor(GLint index)
extern "C" Q_DECL_EXPORT
QVector4D *ritual_ZN18Abstract3DRenderer21indexToSelectionColorEi(
    Abstract3DRenderer *self,
    GLint index) {
  return new QVector4D(self->indexToSelectionColor(index));
}

//  void Abstract3DRenderer::needRender()
extern "C" Q_DECL_EXPORT
void ritual_ZN18Abstract3DRenderer10needRenderEv(Abstract3DRenderer *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "Abstract3DRenderer")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "needRender()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "needRender()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void
//      Abstract3DRenderer::requestShadowQuality(QAbstract3DGraph::ShadowQual
//      ity quality)
extern "C" Q_DECL_EXPORT
void ritual_ZN18Abstract3DRenderer20requestShadowQualityEN16QAbstract3DGraph13ShadowQualityE(
    Abstract3DRenderer *self,
    QAbstract3DGraph::ShadowQuality quality) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "Abstract3DRenderer")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "requestShadowQuality(QAbstract3DGraph::ShadowQuality)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "requestShadowQuality(QAbstract3DGraph::ShadowQuality)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(&quality)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void Abstract3DRenderer::contextCleanup()
extern "C" Q_DECL_EXPORT
void ritual_ZN18Abstract3DRenderer14contextCleanupEv(
    Abstract3DRenderer *self) {
  self->contextCleanup();
}

//  void Abstract3DRenderer::initializeOpenGL()
extern "C" Q_DECL_EXPORT
void ritual_ZN18Abstract3DRenderer16initializeOpenGLEv(
    Abstract3DRenderer *self) {
  self->initializeOpenGL();
}

//  void Abstract3DRenderer::reInitShaders()
extern "C" Q_DECL_EXPORT
void ritual_ZN18Abstract3DRenderer13reInitShadersEv(
    Abstract3DRenderer *self) {
  self->reInitShaders();
}

//  void Abstract3DRenderer::handleShadowQualityChange()
extern "C" Q_DECL_EXPORT
void ritual_ZN18Abstract3DRenderer25handleShadowQualityChangeEv(
    Abstract3DRenderer *self) {
  self->handleShadowQualityChange();
}

//  void Abstract3DRenderer::handleResize()
extern "C" Q_DECL_EXPORT
void ritual_ZN18Abstract3DRenderer12handleResizeEv(
    Abstract3DRenderer *self) {
  self->handleResize();
}

//  AxisRenderCache &Abstract3DRenderer::axisCacheForOrientation(QAbstract3DA
//      xis::AxisOrientation orientation)
extern "C" Q_DECL_EXPORT
AxisRenderCache *ritual_ZN18Abstract3DRenderer23axisCacheForOrientationEN15QAbstract3DAxis15AxisOrientationE(
    Abstract3DRenderer *self,
    QAbstract3DAxis::AxisOrientation orientation) {
  return &(self->axisCacheForOrientation(orientation));
}

//  void Abstract3DRenderer::lowerShadowQuality()
extern "C" Q_DECL_EXPORT
void ritual_ZN18Abstract3DRenderer18lowerShadowQualityEv(
    Abstract3DRenderer *self) {
  self->lowerShadowQuality();
}

//  void Abstract3DRenderer::calculateZoomLevel()
extern "C" Q_DECL_EXPORT
void ritual_ZN18Abstract3DRenderer18calculateZoomLevelEv(
    Abstract3DRenderer *self) {
  self->calculateZoomLevel();
}

//  float Abstract3DRenderer::calculatePolarBackgroundMargin()
extern "C" Q_DECL_EXPORT
float ritual_ZN18Abstract3DRenderer30calculatePolarBackgroundMarginEv(
    Abstract3DRenderer *self) {
  return self->calculatePolarBackgroundMargin();
}

//  void Abstract3DRenderer::fixCameraTarget(QVector3D &target)
extern "C" Q_DECL_EXPORT
void ritual_ZN18Abstract3DRenderer15fixCameraTargetER9QVector3D(
    Abstract3DRenderer *self,
    QVector3D *target) {
  self->fixCameraTarget(*target);
}

//  void Abstract3DRenderer::updateCameraViewport()
extern "C" Q_DECL_EXPORT
void ritual_ZN18Abstract3DRenderer20updateCameraViewportEv(
    Abstract3DRenderer *self) {
  self->updateCameraViewport();
}

//  void
//      Abstract3DRenderer::recalculateCustomItemScalingAndPos(CustomRenderIt
//      em *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN18Abstract3DRenderer34recalculateCustomItemScalingAndPosEP16CustomRenderItem(
    Abstract3DRenderer *self,
    CustomRenderItem *item) {
  self->recalculateCustomItemScalingAndPos(item);
}

//  void Abstract3DRenderer::getVisibleItemBounds(QVector3D &minBounds,
//      QVector3D &maxBounds)
extern "C" Q_DECL_EXPORT
void ritual_ZN18Abstract3DRenderer20getVisibleItemBoundsER9QVector3DS1_(
    Abstract3DRenderer *self,
    QVector3D *minBounds,
    QVector3D *maxBounds) {
  self->getVisibleItemBounds(*minBounds, *maxBounds);
}

//  Abstract3DRenderer as the QOpenGLFunctions it is built on
extern "C" Q_DECL_EXPORT
QOpenGLFunctions *ritual_cast_Abstract3DRenderer_QOpenGLFunctions(
    Abstract3DRenderer *self) {
  return static_cast<QOpenGLFunctions *>(self);
}

//  a Python function taken by a CuteAbstract3DRenderer, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Abstract3DRenderer(
    Abstract3DRenderer *self,
    const char *key,
    void *call) {
  return static_cast<CuteAbstract3DRenderer *>(self)->take(key, call);
}

//  the method list moc wrote for Abstract3DRenderer, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_Abstract3DRenderer() {
  return &Abstract3DRenderer::staticMetaObject;
}

//  void Abstract3DRenderer::updateCustomItems()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18Abstract3DRenderer17updateCustomItemsEv(
    Abstract3DRenderer *self) {
  self->Abstract3DRenderer::updateCustomItems();
}

//  void Abstract3DRenderer::updateCustomItemPositions()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18Abstract3DRenderer25updateCustomItemPositionsEv(
    Abstract3DRenderer *self) {
  self->Abstract3DRenderer::updateCustomItemPositions();
}

//  void Abstract3DRenderer::cleanCache(SeriesRenderCache *cache)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18Abstract3DRenderer10cleanCacheEP17SeriesRenderCache(
    Abstract3DRenderer *self,
    SeriesRenderCache *cache) {
  self->Abstract3DRenderer::cleanCache(cache);
}

//  void Abstract3DRenderer::render(GLuint defaultFboHandle)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18Abstract3DRenderer6renderEj(
    Abstract3DRenderer *self,
    GLuint defaultFboHandle) {
  self->Abstract3DRenderer::render(defaultFboHandle);
}

//  void
//      Abstract3DRenderer::updateSelectionMode(QAbstract3DGraph::SelectionFl
//      ags newMode)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18Abstract3DRenderer19updateSelectionModeE6QFlagsIN16QAbstract3DGraph13SelectionFlagEE(
    Abstract3DRenderer *self,
    int newMode) {
  self->Abstract3DRenderer::updateSelectionMode(
      QFlags<QAbstract3DGraph::SelectionFlag>::fromInt(newMode));
}

//  void Abstract3DRenderer::updateOptimizationHint(QAbstract3DGraph::Optimiz
//      ationHints hint)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18Abstract3DRenderer22updateOptimizationHintE6QFlagsIN16QAbstract3DGraph16OptimizationHintEE(
    Abstract3DRenderer *self,
    int hint) {
  self->Abstract3DRenderer::updateOptimizationHint(
      QFlags<QAbstract3DGraph::OptimizationHint>::fromInt(hint));
}

//  void Abstract3DRenderer::initGradientShaders(const QString &vertexShader,
//      const QString &fragmentShader)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18Abstract3DRenderer19initGradientShadersERK7QStringS2_(
    Abstract3DRenderer *self,
    const QString *vertexShader,
    const QString *fragmentShader) {
  self->Abstract3DRenderer::initGradientShaders(
      *vertexShader,
      *fragmentShader);
}

//  void Abstract3DRenderer::initStaticSelectedItemShaders(const QString
//      &vertexShader, const QString &fragmentShader, const QString
//      &gradientVertexShader, const QString &gradientFragmentShader)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18Abstract3DRenderer29initStaticSelectedItemShadersERK7QStringS2_S2_S2_(
    Abstract3DRenderer *self,
    const QString *vertexShader,
    const QString *fragmentShader,
    const QString *gradientVertexShader,
    const QString *gradientFragmentShader) {
  self->Abstract3DRenderer::initStaticSelectedItemShaders(
      *vertexShader,
      *fragmentShader,
      *gradientVertexShader,
      *gradientFragmentShader);
}

//  void Abstract3DRenderer::initCustomItemShaders(const QString
//      &vertexShader, const QString &fragmentShader)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18Abstract3DRenderer21initCustomItemShadersERK7QStringS2_(
    Abstract3DRenderer *self,
    const QString *vertexShader,
    const QString *fragmentShader) {
  self->Abstract3DRenderer::initCustomItemShaders(
      *vertexShader,
      *fragmentShader);
}

//  void Abstract3DRenderer::initVolumeTextureShaders(const QString
//      &vertexShader, const QString &fragmentShader, const QString
//      &fragmentLowDefShader, const QString &sliceShader, const QString
//      &sliceFrameVertexShader, const QString &sliceFrameShader)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18Abstract3DRenderer24initVolumeTextureShadersERK7QStringS2_S2_S2_S2_S2_(
    Abstract3DRenderer *self,
    const QString *vertexShader,
    const QString *fragmentShader,
    const QString *fragmentLowDefShader,
    const QString *sliceShader,
    const QString *sliceFrameVertexShader,
    const QString *sliceFrameShader) {
  self->Abstract3DRenderer::initVolumeTextureShaders(
      *vertexShader,
      *fragmentShader,
      *fragmentLowDefShader,
      *sliceShader,
      *sliceFrameVertexShader,
      *sliceFrameShader);
}

//  void Abstract3DRenderer::initLabelShaders(const QString &vertexShader,
//      const QString &fragmentShader)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18Abstract3DRenderer16initLabelShadersERK7QStringS2_(
    Abstract3DRenderer *self,
    const QString *vertexShader,
    const QString *fragmentShader) {
  self->Abstract3DRenderer::initLabelShaders(*vertexShader, *fragmentShader);
}

//  void Abstract3DRenderer::initCursorPositionShaders(const QString
//      &vertexShader, const QString &fragmentShader)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18Abstract3DRenderer25initCursorPositionShadersERK7QStringS2_(
    Abstract3DRenderer *self,
    const QString *vertexShader,
    const QString *fragmentShader) {
  self->Abstract3DRenderer::initCursorPositionShaders(
      *vertexShader,
      *fragmentShader);
}

//  void Abstract3DRenderer::initCursorPositionBuffer()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18Abstract3DRenderer24initCursorPositionBufferEv(
    Abstract3DRenderer *self) {
  self->Abstract3DRenderer::initCursorPositionBuffer();
}

//  void Abstract3DRenderer::updateAxisType(QAbstract3DAxis::AxisOrientation
//      orientation, QAbstract3DAxis::AxisType type)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18Abstract3DRenderer14updateAxisTypeEN15QAbstract3DAxis15AxisOrientationENS0_8AxisTypeE(
    Abstract3DRenderer *self,
    QAbstract3DAxis::AxisOrientation orientation,
    QAbstract3DAxis::AxisType type) {
  self->Abstract3DRenderer::updateAxisType(orientation, type);
}

//  void Abstract3DRenderer::updateAxisRange(QAbstract3DAxis::AxisOrientation
//      orientation, float min, float max)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18Abstract3DRenderer15updateAxisRangeEN15QAbstract3DAxis15AxisOrientationEff(
    Abstract3DRenderer *self,
    QAbstract3DAxis::AxisOrientation orientation,
    float min,
    float max) {
  self->Abstract3DRenderer::updateAxisRange(orientation, min, max);
}

//  void Abstract3DRenderer::updateAxisSegmentCount(QAbstract3DAxis::AxisOrie
//      ntation orientation, int count)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18Abstract3DRenderer22updateAxisSegmentCountEN15QAbstract3DAxis15AxisOrientationEi(
    Abstract3DRenderer *self,
    QAbstract3DAxis::AxisOrientation orientation,
    int count) {
  self->Abstract3DRenderer::updateAxisSegmentCount(orientation, count);
}

//  void Abstract3DRenderer::updateAxisSubSegmentCount(QAbstract3DAxis::AxisO
//      rientation orientation, int count)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18Abstract3DRenderer25updateAxisSubSegmentCountEN15QAbstract3DAxis15AxisOrientationEi(
    Abstract3DRenderer *self,
    QAbstract3DAxis::AxisOrientation orientation,
    int count) {
  self->Abstract3DRenderer::updateAxisSubSegmentCount(orientation, count);
}

//  void Abstract3DRenderer::updateAxisLabelFormat(QAbstract3DAxis::AxisOrien
//      tation orientation, const QString &format)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18Abstract3DRenderer21updateAxisLabelFormatEN15QAbstract3DAxis15AxisOrientationERK7QString(
    Abstract3DRenderer *self,
    QAbstract3DAxis::AxisOrientation orientation,
    const QString *format) {
  self->Abstract3DRenderer::updateAxisLabelFormat(orientation, *format);
}

//  void
//      Abstract3DRenderer::updateAxisReversed(QAbstract3DAxis::AxisOrientati
//      on orientation, bool enable)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18Abstract3DRenderer18updateAxisReversedEN15QAbstract3DAxis15AxisOrientationEb(
    Abstract3DRenderer *self,
    QAbstract3DAxis::AxisOrientation orientation,
    bool enable) {
  self->Abstract3DRenderer::updateAxisReversed(orientation, enable);
}

//  void
//      Abstract3DRenderer::updateAxisFormatter(QAbstract3DAxis::AxisOrientat
//      ion orientation, QValue3DAxisFormatter *formatter)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18Abstract3DRenderer19updateAxisFormatterEN15QAbstract3DAxis15AxisOrientationEP21QValue3DAxisFormatter(
    Abstract3DRenderer *self,
    QAbstract3DAxis::AxisOrientation orientation,
    QValue3DAxisFormatter *formatter) {
  self->Abstract3DRenderer::updateAxisFormatter(orientation, formatter);
}

//  void Abstract3DRenderer::updateAxisLabelAutoRotation(QAbstract3DAxis::Axi
//      sOrientation orientation, float angle)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18Abstract3DRenderer27updateAxisLabelAutoRotationEN15QAbstract3DAxis15AxisOrientationEf(
    Abstract3DRenderer *self,
    QAbstract3DAxis::AxisOrientation orientation,
    float angle) {
  self->Abstract3DRenderer::updateAxisLabelAutoRotation(orientation, angle);
}

//  void Abstract3DRenderer::updateAxisTitleVisibility(QAbstract3DAxis::AxisO
//      rientation orientation, bool visible)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18Abstract3DRenderer25updateAxisTitleVisibilityEN15QAbstract3DAxis15AxisOrientationEb(
    Abstract3DRenderer *self,
    QAbstract3DAxis::AxisOrientation orientation,
    bool visible) {
  self->Abstract3DRenderer::updateAxisTitleVisibility(orientation, visible);
}

//  void
//      Abstract3DRenderer::updateAxisTitleFixed(QAbstract3DAxis::AxisOrienta
//      tion orientation, bool fixed)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18Abstract3DRenderer20updateAxisTitleFixedEN15QAbstract3DAxis15AxisOrientationEb(
    Abstract3DRenderer *self,
    QAbstract3DAxis::AxisOrientation orientation,
    bool fixed) {
  self->Abstract3DRenderer::updateAxisTitleFixed(orientation, fixed);
}

//  void Abstract3DRenderer::updateAspectRatio(float ratio)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18Abstract3DRenderer17updateAspectRatioEf(
    Abstract3DRenderer *self,
    float ratio) {
  self->Abstract3DRenderer::updateAspectRatio(ratio);
}

//  void Abstract3DRenderer::updateHorizontalAspectRatio(float ratio)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18Abstract3DRenderer27updateHorizontalAspectRatioEf(
    Abstract3DRenderer *self,
    float ratio) {
  self->Abstract3DRenderer::updateHorizontalAspectRatio(ratio);
}

//  void Abstract3DRenderer::updatePolar(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18Abstract3DRenderer11updatePolarEb(
    Abstract3DRenderer *self,
    bool enable) {
  self->Abstract3DRenderer::updatePolar(enable);
}

//  void Abstract3DRenderer::updateRadialLabelOffset(float offset)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18Abstract3DRenderer23updateRadialLabelOffsetEf(
    Abstract3DRenderer *self,
    float offset) {
  self->Abstract3DRenderer::updateRadialLabelOffset(offset);
}

//  void Abstract3DRenderer::updateMargin(float margin)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18Abstract3DRenderer12updateMarginEf(
    Abstract3DRenderer *self,
    float margin) {
  self->Abstract3DRenderer::updateMargin(margin);
}

//  void Abstract3DRenderer::contextCleanup()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18Abstract3DRenderer14contextCleanupEv(
    Abstract3DRenderer *self) {
  static_cast<OwnAbstract3DRenderer *>(self)->OwnAbstract3DRenderer::contextCleanup();
}

//  void Abstract3DRenderer::handleResize()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18Abstract3DRenderer12handleResizeEv(
    Abstract3DRenderer *self) {
  static_cast<OwnAbstract3DRenderer *>(self)->OwnAbstract3DRenderer::handleResize();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qrect.h>
#include <QtCore/qlocale.h>

//  reads the data member bool Abstract3DRenderer::m_hasNegativeValues
extern "C" Q_DECL_EXPORT
bool ritual_get_18Abstract3DRenderer19m_hasNegativeValues(
    Abstract3DRenderer *self) {
  return self->m_hasNegativeValues;
}

//  writes the data member bool Abstract3DRenderer::m_hasNegativeValues
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer19m_hasNegativeValues(
    Abstract3DRenderer *self,
    bool value) {
  self->m_hasNegativeValues = value;
}

//  reads the data member Q3DTheme * Abstract3DRenderer::m_cachedTheme
extern "C" Q_DECL_EXPORT
Q3DTheme *ritual_get_18Abstract3DRenderer13m_cachedTheme(
    Abstract3DRenderer *self) {
  return self->m_cachedTheme;
}

//  writes the data member Q3DTheme * Abstract3DRenderer::m_cachedTheme
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer13m_cachedTheme(
    Abstract3DRenderer *self,
    Q3DTheme *value) {
  self->m_cachedTheme = value;
}

//  reads the data member Drawer * Abstract3DRenderer::m_drawer
extern "C" Q_DECL_EXPORT
Drawer *ritual_get_18Abstract3DRenderer8m_drawer(Abstract3DRenderer *self) {
  return self->m_drawer;
}

//  writes the data member Drawer * Abstract3DRenderer::m_drawer
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer8m_drawer(
    Abstract3DRenderer *self,
    Drawer *value) {
  self->m_drawer = value;
}

//  reads the data member QRect Abstract3DRenderer::m_viewport
extern "C" Q_DECL_EXPORT
QRect *ritual_get_18Abstract3DRenderer10m_viewport(
    Abstract3DRenderer *self) {
  return &self->m_viewport;
}

//  writes the data member QRect Abstract3DRenderer::m_viewport
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer10m_viewport(
    Abstract3DRenderer *self,
    const QRect *value) {
  self->m_viewport = *value;
}

//  reads the data member QAbstract3DGraph::ShadowQuality
//      Abstract3DRenderer::m_cachedShadowQuality
extern "C" Q_DECL_EXPORT
QAbstract3DGraph::ShadowQuality ritual_get_18Abstract3DRenderer21m_cachedShadowQuality(
    Abstract3DRenderer *self) {
  return self->m_cachedShadowQuality;
}

//  writes the data member QAbstract3DGraph::ShadowQuality
//      Abstract3DRenderer::m_cachedShadowQuality
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer21m_cachedShadowQuality(
    Abstract3DRenderer *self,
    QAbstract3DGraph::ShadowQuality value) {
  self->m_cachedShadowQuality = value;
}

//  reads the data member GLfloat Abstract3DRenderer::m_autoScaleAdjustment
extern "C" Q_DECL_EXPORT
GLfloat ritual_get_18Abstract3DRenderer21m_autoScaleAdjustment(
    Abstract3DRenderer *self) {
  return self->m_autoScaleAdjustment;
}

//  writes the data member GLfloat Abstract3DRenderer::m_autoScaleAdjustment
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer21m_autoScaleAdjustment(
    Abstract3DRenderer *self,
    GLfloat value) {
  self->m_autoScaleAdjustment = value;
}

//  reads the data member QAbstract3DGraph::SelectionFlags
//      Abstract3DRenderer::m_cachedSelectionMode
extern "C" Q_DECL_EXPORT
int ritual_get_18Abstract3DRenderer21m_cachedSelectionMode(
    Abstract3DRenderer *self) {
  return static_cast<int>(self->m_cachedSelectionMode.toInt());
}

//  writes the data member QAbstract3DGraph::SelectionFlags
//      Abstract3DRenderer::m_cachedSelectionMode
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer21m_cachedSelectionMode(
    Abstract3DRenderer *self,
    int value) {
  self->m_cachedSelectionMode = QFlags<QAbstract3DGraph::SelectionFlag>::fromInt(value);
}

//  reads the data member QAbstract3DGraph::OptimizationHints
//      Abstract3DRenderer::m_cachedOptimizationHint
extern "C" Q_DECL_EXPORT
int ritual_get_18Abstract3DRenderer24m_cachedOptimizationHint(
    Abstract3DRenderer *self) {
  return static_cast<int>(self->m_cachedOptimizationHint.toInt());
}

//  writes the data member QAbstract3DGraph::OptimizationHints
//      Abstract3DRenderer::m_cachedOptimizationHint
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer24m_cachedOptimizationHint(
    Abstract3DRenderer *self,
    int value) {
  self->m_cachedOptimizationHint = QFlags<QAbstract3DGraph::OptimizationHint>::fromInt(value);
}

//  reads the data member TextureHelper * Abstract3DRenderer::m_textureHelper
extern "C" Q_DECL_EXPORT
TextureHelper *ritual_get_18Abstract3DRenderer15m_textureHelper(
    Abstract3DRenderer *self) {
  return self->m_textureHelper;
}

//  writes the data member TextureHelper *
//      Abstract3DRenderer::m_textureHelper
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer15m_textureHelper(
    Abstract3DRenderer *self,
    TextureHelper *value) {
  self->m_textureHelper = value;
}

//  reads the data member GLuint Abstract3DRenderer::m_depthTexture
extern "C" Q_DECL_EXPORT
GLuint ritual_get_18Abstract3DRenderer14m_depthTexture(
    Abstract3DRenderer *self) {
  return self->m_depthTexture;
}

//  writes the data member GLuint Abstract3DRenderer::m_depthTexture
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer14m_depthTexture(
    Abstract3DRenderer *self,
    GLuint value) {
  self->m_depthTexture = value;
}

//  reads the data member Q3DScene * Abstract3DRenderer::m_cachedScene
extern "C" Q_DECL_EXPORT
Q3DScene *ritual_get_18Abstract3DRenderer13m_cachedScene(
    Abstract3DRenderer *self) {
  return self->m_cachedScene;
}

//  writes the data member Q3DScene * Abstract3DRenderer::m_cachedScene
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer13m_cachedScene(
    Abstract3DRenderer *self,
    Q3DScene *value) {
  self->m_cachedScene = value;
}

//  reads the data member bool Abstract3DRenderer::m_selectionDirty
extern "C" Q_DECL_EXPORT
bool ritual_get_18Abstract3DRenderer16m_selectionDirty(
    Abstract3DRenderer *self) {
  return self->m_selectionDirty;
}

//  writes the data member bool Abstract3DRenderer::m_selectionDirty
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer16m_selectionDirty(
    Abstract3DRenderer *self,
    bool value) {
  self->m_selectionDirty = value;
}

//  reads the data member SelectionState Abstract3DRenderer::m_selectionState
extern "C" Q_DECL_EXPORT
Abstract3DRenderer::SelectionState ritual_get_18Abstract3DRenderer16m_selectionState(
    Abstract3DRenderer *self) {
  return self->m_selectionState;
}

//  writes the data member SelectionState
//      Abstract3DRenderer::m_selectionState
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer16m_selectionState(
    Abstract3DRenderer *self,
    Abstract3DRenderer::SelectionState value) {
  self->m_selectionState = value;
}

//  reads the data member QPoint Abstract3DRenderer::m_inputPosition
extern "C" Q_DECL_EXPORT
QPoint *ritual_get_18Abstract3DRenderer15m_inputPosition(
    Abstract3DRenderer *self) {
  return &self->m_inputPosition;
}

//  writes the data member QPoint Abstract3DRenderer::m_inputPosition
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer15m_inputPosition(
    Abstract3DRenderer *self,
    const QPoint *value) {
  self->m_inputPosition = *value;
}

//  reads the data member QList<QCustom3DItem *>
//      Abstract3DRenderer::m_customItemDrawOrder
extern "C" Q_DECL_EXPORT
QList<QCustom3DItem *> *ritual_get_18Abstract3DRenderer21m_customItemDrawOrder(
    Abstract3DRenderer *self) {
  return &self->m_customItemDrawOrder;
}

//  writes the data member QList<QCustom3DItem *>
//      Abstract3DRenderer::m_customItemDrawOrder
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer21m_customItemDrawOrder(
    Abstract3DRenderer *self,
    const QList<QCustom3DItem *> *value) {
  self->m_customItemDrawOrder = *value;
}

//  reads the data member QRect Abstract3DRenderer::m_primarySubViewport
extern "C" Q_DECL_EXPORT
QRect *ritual_get_18Abstract3DRenderer20m_primarySubViewport(
    Abstract3DRenderer *self) {
  return &self->m_primarySubViewport;
}

//  writes the data member QRect Abstract3DRenderer::m_primarySubViewport
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer20m_primarySubViewport(
    Abstract3DRenderer *self,
    const QRect *value) {
  self->m_primarySubViewport = *value;
}

//  reads the data member QRect Abstract3DRenderer::m_secondarySubViewport
extern "C" Q_DECL_EXPORT
QRect *ritual_get_18Abstract3DRenderer22m_secondarySubViewport(
    Abstract3DRenderer *self) {
  return &self->m_secondarySubViewport;
}

//  writes the data member QRect Abstract3DRenderer::m_secondarySubViewport
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer22m_secondarySubViewport(
    Abstract3DRenderer *self,
    const QRect *value) {
  self->m_secondarySubViewport = *value;
}

//  reads the data member float Abstract3DRenderer::m_devicePixelRatio
extern "C" Q_DECL_EXPORT
float ritual_get_18Abstract3DRenderer18m_devicePixelRatio(
    Abstract3DRenderer *self) {
  return self->m_devicePixelRatio;
}

//  writes the data member float Abstract3DRenderer::m_devicePixelRatio
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer18m_devicePixelRatio(
    Abstract3DRenderer *self,
    float value) {
  self->m_devicePixelRatio = value;
}

//  reads the data member bool Abstract3DRenderer::m_selectionLabelDirty
extern "C" Q_DECL_EXPORT
bool ritual_get_18Abstract3DRenderer21m_selectionLabelDirty(
    Abstract3DRenderer *self) {
  return self->m_selectionLabelDirty;
}

//  writes the data member bool Abstract3DRenderer::m_selectionLabelDirty
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer21m_selectionLabelDirty(
    Abstract3DRenderer *self,
    bool value) {
  self->m_selectionLabelDirty = value;
}

//  reads the data member bool Abstract3DRenderer::m_clickResolved
extern "C" Q_DECL_EXPORT
bool ritual_get_18Abstract3DRenderer15m_clickResolved(
    Abstract3DRenderer *self) {
  return self->m_clickResolved;
}

//  writes the data member bool Abstract3DRenderer::m_clickResolved
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer15m_clickResolved(
    Abstract3DRenderer *self,
    bool value) {
  self->m_clickResolved = value;
}

//  reads the data member bool
//      Abstract3DRenderer::m_graphPositionQueryPending
extern "C" Q_DECL_EXPORT
bool ritual_get_18Abstract3DRenderer27m_graphPositionQueryPending(
    Abstract3DRenderer *self) {
  return self->m_graphPositionQueryPending;
}

//  writes the data member bool
//      Abstract3DRenderer::m_graphPositionQueryPending
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer27m_graphPositionQueryPending(
    Abstract3DRenderer *self,
    bool value) {
  self->m_graphPositionQueryPending = value;
}

//  reads the data member bool
//      Abstract3DRenderer::m_graphPositionQueryResolved
extern "C" Q_DECL_EXPORT
bool ritual_get_18Abstract3DRenderer28m_graphPositionQueryResolved(
    Abstract3DRenderer *self) {
  return self->m_graphPositionQueryResolved;
}

//  writes the data member bool
//      Abstract3DRenderer::m_graphPositionQueryResolved
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer28m_graphPositionQueryResolved(
    Abstract3DRenderer *self,
    bool value) {
  self->m_graphPositionQueryResolved = value;
}

//  reads the data member QAbstract3DSeries *
//      Abstract3DRenderer::m_clickedSeries
extern "C" Q_DECL_EXPORT
QAbstract3DSeries *ritual_get_18Abstract3DRenderer15m_clickedSeries(
    Abstract3DRenderer *self) {
  return self->m_clickedSeries;
}

//  writes the data member QAbstract3DSeries *
//      Abstract3DRenderer::m_clickedSeries
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer15m_clickedSeries(
    Abstract3DRenderer *self,
    QAbstract3DSeries *value) {
  self->m_clickedSeries = value;
}

//  reads the data member QAbstract3DGraph::ElementType
//      Abstract3DRenderer::m_clickedType
extern "C" Q_DECL_EXPORT
QAbstract3DGraph::ElementType ritual_get_18Abstract3DRenderer13m_clickedType(
    Abstract3DRenderer *self) {
  return self->m_clickedType;
}

//  writes the data member QAbstract3DGraph::ElementType
//      Abstract3DRenderer::m_clickedType
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer13m_clickedType(
    Abstract3DRenderer *self,
    QAbstract3DGraph::ElementType value) {
  self->m_clickedType = value;
}

//  reads the data member int Abstract3DRenderer::m_selectedLabelIndex
extern "C" Q_DECL_EXPORT
int ritual_get_18Abstract3DRenderer20m_selectedLabelIndex(
    Abstract3DRenderer *self) {
  return self->m_selectedLabelIndex;
}

//  writes the data member int Abstract3DRenderer::m_selectedLabelIndex
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer20m_selectedLabelIndex(
    Abstract3DRenderer *self,
    int value) {
  self->m_selectedLabelIndex = value;
}

//  reads the data member int Abstract3DRenderer::m_selectedCustomItemIndex
extern "C" Q_DECL_EXPORT
int ritual_get_18Abstract3DRenderer25m_selectedCustomItemIndex(
    Abstract3DRenderer *self) {
  return self->m_selectedCustomItemIndex;
}

//  writes the data member int Abstract3DRenderer::m_selectedCustomItemIndex
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer25m_selectedCustomItemIndex(
    Abstract3DRenderer *self,
    int value) {
  self->m_selectedCustomItemIndex = value;
}

//  reads the data member QVector3D
//      Abstract3DRenderer::m_queriedGraphPosition
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_18Abstract3DRenderer22m_queriedGraphPosition(
    Abstract3DRenderer *self) {
  return &self->m_queriedGraphPosition;
}

//  writes the data member QVector3D
//      Abstract3DRenderer::m_queriedGraphPosition
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer22m_queriedGraphPosition(
    Abstract3DRenderer *self,
    const QVector3D *value) {
  self->m_queriedGraphPosition = *value;
}

//  reads the data member QPoint Abstract3DRenderer::m_graphPositionQuery
extern "C" Q_DECL_EXPORT
QPoint *ritual_get_18Abstract3DRenderer20m_graphPositionQuery(
    Abstract3DRenderer *self) {
  return &self->m_graphPositionQuery;
}

//  writes the data member QPoint Abstract3DRenderer::m_graphPositionQuery
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer20m_graphPositionQuery(
    Abstract3DRenderer *self,
    const QPoint *value) {
  self->m_graphPositionQuery = *value;
}

//  reads the data member QString Abstract3DRenderer::m_selectionLabel
extern "C" Q_DECL_EXPORT
QString *ritual_get_18Abstract3DRenderer16m_selectionLabel(
    Abstract3DRenderer *self) {
  return new QString(self->m_selectionLabel);
}

//  writes the data member QString Abstract3DRenderer::m_selectionLabel
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer16m_selectionLabel(
    Abstract3DRenderer *self,
    const QString *value) {
  self->m_selectionLabel = *value;
}

//  reads the data member LabelItem *
//      Abstract3DRenderer::m_selectionLabelItem
extern "C" Q_DECL_EXPORT
LabelItem *ritual_get_18Abstract3DRenderer20m_selectionLabelItem(
    Abstract3DRenderer *self) {
  return self->m_selectionLabelItem;
}

//  writes the data member LabelItem *
//      Abstract3DRenderer::m_selectionLabelItem
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer20m_selectionLabelItem(
    Abstract3DRenderer *self,
    LabelItem *value) {
  self->m_selectionLabelItem = value;
}

//  reads the data member int Abstract3DRenderer::m_visibleSeriesCount
extern "C" Q_DECL_EXPORT
int ritual_get_18Abstract3DRenderer20m_visibleSeriesCount(
    Abstract3DRenderer *self) {
  return self->m_visibleSeriesCount;
}

//  writes the data member int Abstract3DRenderer::m_visibleSeriesCount
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer20m_visibleSeriesCount(
    Abstract3DRenderer *self,
    int value) {
  self->m_visibleSeriesCount = value;
}

//  reads the data member ShaderHelper *
//      Abstract3DRenderer::m_customItemShader
extern "C" Q_DECL_EXPORT
ShaderHelper *ritual_get_18Abstract3DRenderer18m_customItemShader(
    Abstract3DRenderer *self) {
  return self->m_customItemShader;
}

//  writes the data member ShaderHelper *
//      Abstract3DRenderer::m_customItemShader
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer18m_customItemShader(
    Abstract3DRenderer *self,
    ShaderHelper *value) {
  self->m_customItemShader = value;
}

//  reads the data member ShaderHelper *
//      Abstract3DRenderer::m_volumeTextureShader
extern "C" Q_DECL_EXPORT
ShaderHelper *ritual_get_18Abstract3DRenderer21m_volumeTextureShader(
    Abstract3DRenderer *self) {
  return self->m_volumeTextureShader;
}

//  writes the data member ShaderHelper *
//      Abstract3DRenderer::m_volumeTextureShader
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer21m_volumeTextureShader(
    Abstract3DRenderer *self,
    ShaderHelper *value) {
  self->m_volumeTextureShader = value;
}

//  reads the data member ShaderHelper *
//      Abstract3DRenderer::m_volumeTextureLowDefShader
extern "C" Q_DECL_EXPORT
ShaderHelper *ritual_get_18Abstract3DRenderer27m_volumeTextureLowDefShader(
    Abstract3DRenderer *self) {
  return self->m_volumeTextureLowDefShader;
}

//  writes the data member ShaderHelper *
//      Abstract3DRenderer::m_volumeTextureLowDefShader
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer27m_volumeTextureLowDefShader(
    Abstract3DRenderer *self,
    ShaderHelper *value) {
  self->m_volumeTextureLowDefShader = value;
}

//  reads the data member ShaderHelper *
//      Abstract3DRenderer::m_volumeTextureSliceShader
extern "C" Q_DECL_EXPORT
ShaderHelper *ritual_get_18Abstract3DRenderer26m_volumeTextureSliceShader(
    Abstract3DRenderer *self) {
  return self->m_volumeTextureSliceShader;
}

//  writes the data member ShaderHelper *
//      Abstract3DRenderer::m_volumeTextureSliceShader
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer26m_volumeTextureSliceShader(
    Abstract3DRenderer *self,
    ShaderHelper *value) {
  self->m_volumeTextureSliceShader = value;
}

//  reads the data member ShaderHelper *
//      Abstract3DRenderer::m_volumeSliceFrameShader
extern "C" Q_DECL_EXPORT
ShaderHelper *ritual_get_18Abstract3DRenderer24m_volumeSliceFrameShader(
    Abstract3DRenderer *self) {
  return self->m_volumeSliceFrameShader;
}

//  writes the data member ShaderHelper *
//      Abstract3DRenderer::m_volumeSliceFrameShader
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer24m_volumeSliceFrameShader(
    Abstract3DRenderer *self,
    ShaderHelper *value) {
  self->m_volumeSliceFrameShader = value;
}

//  reads the data member ShaderHelper * Abstract3DRenderer::m_labelShader
extern "C" Q_DECL_EXPORT
ShaderHelper *ritual_get_18Abstract3DRenderer13m_labelShader(
    Abstract3DRenderer *self) {
  return self->m_labelShader;
}

//  writes the data member ShaderHelper * Abstract3DRenderer::m_labelShader
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer13m_labelShader(
    Abstract3DRenderer *self,
    ShaderHelper *value) {
  self->m_labelShader = value;
}

//  reads the data member ShaderHelper *
//      Abstract3DRenderer::m_cursorPositionShader
extern "C" Q_DECL_EXPORT
ShaderHelper *ritual_get_18Abstract3DRenderer22m_cursorPositionShader(
    Abstract3DRenderer *self) {
  return self->m_cursorPositionShader;
}

//  writes the data member ShaderHelper *
//      Abstract3DRenderer::m_cursorPositionShader
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer22m_cursorPositionShader(
    Abstract3DRenderer *self,
    ShaderHelper *value) {
  self->m_cursorPositionShader = value;
}

//  reads the data member GLuint
//      Abstract3DRenderer::m_cursorPositionFrameBuffer
extern "C" Q_DECL_EXPORT
GLuint ritual_get_18Abstract3DRenderer27m_cursorPositionFrameBuffer(
    Abstract3DRenderer *self) {
  return self->m_cursorPositionFrameBuffer;
}

//  writes the data member GLuint
//      Abstract3DRenderer::m_cursorPositionFrameBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer27m_cursorPositionFrameBuffer(
    Abstract3DRenderer *self,
    GLuint value) {
  self->m_cursorPositionFrameBuffer = value;
}

//  reads the data member GLuint Abstract3DRenderer::m_cursorPositionTexture
extern "C" Q_DECL_EXPORT
GLuint ritual_get_18Abstract3DRenderer23m_cursorPositionTexture(
    Abstract3DRenderer *self) {
  return self->m_cursorPositionTexture;
}

//  writes the data member GLuint Abstract3DRenderer::m_cursorPositionTexture
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer23m_cursorPositionTexture(
    Abstract3DRenderer *self,
    GLuint value) {
  self->m_cursorPositionTexture = value;
}

//  reads the data member bool Abstract3DRenderer::m_useOrthoProjection
extern "C" Q_DECL_EXPORT
bool ritual_get_18Abstract3DRenderer20m_useOrthoProjection(
    Abstract3DRenderer *self) {
  return self->m_useOrthoProjection;
}

//  writes the data member bool Abstract3DRenderer::m_useOrthoProjection
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer20m_useOrthoProjection(
    Abstract3DRenderer *self,
    bool value) {
  self->m_useOrthoProjection = value;
}

//  reads the data member bool Abstract3DRenderer::m_xFlipped
extern "C" Q_DECL_EXPORT
bool ritual_get_18Abstract3DRenderer10m_xFlipped(Abstract3DRenderer *self) {
  return self->m_xFlipped;
}

//  writes the data member bool Abstract3DRenderer::m_xFlipped
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer10m_xFlipped(
    Abstract3DRenderer *self,
    bool value) {
  self->m_xFlipped = value;
}

//  reads the data member bool Abstract3DRenderer::m_yFlipped
extern "C" Q_DECL_EXPORT
bool ritual_get_18Abstract3DRenderer10m_yFlipped(Abstract3DRenderer *self) {
  return self->m_yFlipped;
}

//  writes the data member bool Abstract3DRenderer::m_yFlipped
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer10m_yFlipped(
    Abstract3DRenderer *self,
    bool value) {
  self->m_yFlipped = value;
}

//  reads the data member bool Abstract3DRenderer::m_zFlipped
extern "C" Q_DECL_EXPORT
bool ritual_get_18Abstract3DRenderer10m_zFlipped(Abstract3DRenderer *self) {
  return self->m_zFlipped;
}

//  writes the data member bool Abstract3DRenderer::m_zFlipped
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer10m_zFlipped(
    Abstract3DRenderer *self,
    bool value) {
  self->m_zFlipped = value;
}

//  reads the data member bool Abstract3DRenderer::m_yFlippedForGrid
extern "C" Q_DECL_EXPORT
bool ritual_get_18Abstract3DRenderer17m_yFlippedForGrid(
    Abstract3DRenderer *self) {
  return self->m_yFlippedForGrid;
}

//  writes the data member bool Abstract3DRenderer::m_yFlippedForGrid
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer17m_yFlippedForGrid(
    Abstract3DRenderer *self,
    bool value) {
  self->m_yFlippedForGrid = value;
}

//  reads the data member ObjectHelper * Abstract3DRenderer::m_backgroundObj
extern "C" Q_DECL_EXPORT
ObjectHelper *ritual_get_18Abstract3DRenderer15m_backgroundObj(
    Abstract3DRenderer *self) {
  return self->m_backgroundObj;
}

//  writes the data member ObjectHelper * Abstract3DRenderer::m_backgroundObj
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer15m_backgroundObj(
    Abstract3DRenderer *self,
    ObjectHelper *value) {
  self->m_backgroundObj = value;
}

//  reads the data member ObjectHelper * Abstract3DRenderer::m_gridLineObj
extern "C" Q_DECL_EXPORT
ObjectHelper *ritual_get_18Abstract3DRenderer13m_gridLineObj(
    Abstract3DRenderer *self) {
  return self->m_gridLineObj;
}

//  writes the data member ObjectHelper * Abstract3DRenderer::m_gridLineObj
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer13m_gridLineObj(
    Abstract3DRenderer *self,
    ObjectHelper *value) {
  self->m_gridLineObj = value;
}

//  reads the data member ObjectHelper * Abstract3DRenderer::m_labelObj
extern "C" Q_DECL_EXPORT
ObjectHelper *ritual_get_18Abstract3DRenderer10m_labelObj(
    Abstract3DRenderer *self) {
  return self->m_labelObj;
}

//  writes the data member ObjectHelper * Abstract3DRenderer::m_labelObj
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer10m_labelObj(
    Abstract3DRenderer *self,
    ObjectHelper *value) {
  self->m_labelObj = value;
}

//  reads the data member ObjectHelper *
//      Abstract3DRenderer::m_positionMapperObj
extern "C" Q_DECL_EXPORT
ObjectHelper *ritual_get_18Abstract3DRenderer19m_positionMapperObj(
    Abstract3DRenderer *self) {
  return self->m_positionMapperObj;
}

//  writes the data member ObjectHelper *
//      Abstract3DRenderer::m_positionMapperObj
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer19m_positionMapperObj(
    Abstract3DRenderer *self,
    ObjectHelper *value) {
  self->m_positionMapperObj = value;
}

//  reads the data member float Abstract3DRenderer::m_graphAspectRatio
extern "C" Q_DECL_EXPORT
float ritual_get_18Abstract3DRenderer18m_graphAspectRatio(
    Abstract3DRenderer *self) {
  return self->m_graphAspectRatio;
}

//  writes the data member float Abstract3DRenderer::m_graphAspectRatio
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer18m_graphAspectRatio(
    Abstract3DRenderer *self,
    float value) {
  self->m_graphAspectRatio = value;
}

//  reads the data member float
//      Abstract3DRenderer::m_graphHorizontalAspectRatio
extern "C" Q_DECL_EXPORT
float ritual_get_18Abstract3DRenderer28m_graphHorizontalAspectRatio(
    Abstract3DRenderer *self) {
  return self->m_graphHorizontalAspectRatio;
}

//  writes the data member float
//      Abstract3DRenderer::m_graphHorizontalAspectRatio
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer28m_graphHorizontalAspectRatio(
    Abstract3DRenderer *self,
    float value) {
  self->m_graphHorizontalAspectRatio = value;
}

//  reads the data member bool Abstract3DRenderer::m_polarGraph
extern "C" Q_DECL_EXPORT
bool ritual_get_18Abstract3DRenderer12m_polarGraph(
    Abstract3DRenderer *self) {
  return self->m_polarGraph;
}

//  writes the data member bool Abstract3DRenderer::m_polarGraph
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer12m_polarGraph(
    Abstract3DRenderer *self,
    bool value) {
  self->m_polarGraph = value;
}

//  reads the data member float Abstract3DRenderer::m_radialLabelOffset
extern "C" Q_DECL_EXPORT
float ritual_get_18Abstract3DRenderer19m_radialLabelOffset(
    Abstract3DRenderer *self) {
  return self->m_radialLabelOffset;
}

//  writes the data member float Abstract3DRenderer::m_radialLabelOffset
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer19m_radialLabelOffset(
    Abstract3DRenderer *self,
    float value) {
  self->m_radialLabelOffset = value;
}

//  reads the data member float Abstract3DRenderer::m_polarRadius
extern "C" Q_DECL_EXPORT
float ritual_get_18Abstract3DRenderer13m_polarRadius(
    Abstract3DRenderer *self) {
  return self->m_polarRadius;
}

//  writes the data member float Abstract3DRenderer::m_polarRadius
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer13m_polarRadius(
    Abstract3DRenderer *self,
    float value) {
  self->m_polarRadius = value;
}

//  reads the data member QQuaternion
//      Abstract3DRenderer::m_xRightAngleRotation
extern "C" Q_DECL_EXPORT
QQuaternion *ritual_get_18Abstract3DRenderer21m_xRightAngleRotation(
    Abstract3DRenderer *self) {
  return &self->m_xRightAngleRotation;
}

//  writes the data member QQuaternion
//      Abstract3DRenderer::m_xRightAngleRotation
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer21m_xRightAngleRotation(
    Abstract3DRenderer *self,
    const QQuaternion *value) {
  self->m_xRightAngleRotation = *value;
}

//  reads the data member QQuaternion
//      Abstract3DRenderer::m_yRightAngleRotation
extern "C" Q_DECL_EXPORT
QQuaternion *ritual_get_18Abstract3DRenderer21m_yRightAngleRotation(
    Abstract3DRenderer *self) {
  return &self->m_yRightAngleRotation;
}

//  writes the data member QQuaternion
//      Abstract3DRenderer::m_yRightAngleRotation
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer21m_yRightAngleRotation(
    Abstract3DRenderer *self,
    const QQuaternion *value) {
  self->m_yRightAngleRotation = *value;
}

//  reads the data member QQuaternion
//      Abstract3DRenderer::m_zRightAngleRotation
extern "C" Q_DECL_EXPORT
QQuaternion *ritual_get_18Abstract3DRenderer21m_zRightAngleRotation(
    Abstract3DRenderer *self) {
  return &self->m_zRightAngleRotation;
}

//  writes the data member QQuaternion
//      Abstract3DRenderer::m_zRightAngleRotation
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer21m_zRightAngleRotation(
    Abstract3DRenderer *self,
    const QQuaternion *value) {
  self->m_zRightAngleRotation = *value;
}

//  reads the data member QQuaternion
//      Abstract3DRenderer::m_xRightAngleRotationNeg
extern "C" Q_DECL_EXPORT
QQuaternion *ritual_get_18Abstract3DRenderer24m_xRightAngleRotationNeg(
    Abstract3DRenderer *self) {
  return &self->m_xRightAngleRotationNeg;
}

//  writes the data member QQuaternion
//      Abstract3DRenderer::m_xRightAngleRotationNeg
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer24m_xRightAngleRotationNeg(
    Abstract3DRenderer *self,
    const QQuaternion *value) {
  self->m_xRightAngleRotationNeg = *value;
}

//  reads the data member QQuaternion
//      Abstract3DRenderer::m_yRightAngleRotationNeg
extern "C" Q_DECL_EXPORT
QQuaternion *ritual_get_18Abstract3DRenderer24m_yRightAngleRotationNeg(
    Abstract3DRenderer *self) {
  return &self->m_yRightAngleRotationNeg;
}

//  writes the data member QQuaternion
//      Abstract3DRenderer::m_yRightAngleRotationNeg
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer24m_yRightAngleRotationNeg(
    Abstract3DRenderer *self,
    const QQuaternion *value) {
  self->m_yRightAngleRotationNeg = *value;
}

//  reads the data member QQuaternion
//      Abstract3DRenderer::m_zRightAngleRotationNeg
extern "C" Q_DECL_EXPORT
QQuaternion *ritual_get_18Abstract3DRenderer24m_zRightAngleRotationNeg(
    Abstract3DRenderer *self) {
  return &self->m_zRightAngleRotationNeg;
}

//  writes the data member QQuaternion
//      Abstract3DRenderer::m_zRightAngleRotationNeg
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer24m_zRightAngleRotationNeg(
    Abstract3DRenderer *self,
    const QQuaternion *value) {
  self->m_zRightAngleRotationNeg = *value;
}

//  reads the data member QQuaternion Abstract3DRenderer::m_xFlipRotation
extern "C" Q_DECL_EXPORT
QQuaternion *ritual_get_18Abstract3DRenderer15m_xFlipRotation(
    Abstract3DRenderer *self) {
  return &self->m_xFlipRotation;
}

//  writes the data member QQuaternion Abstract3DRenderer::m_xFlipRotation
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer15m_xFlipRotation(
    Abstract3DRenderer *self,
    const QQuaternion *value) {
  self->m_xFlipRotation = *value;
}

//  reads the data member QQuaternion Abstract3DRenderer::m_zFlipRotation
extern "C" Q_DECL_EXPORT
QQuaternion *ritual_get_18Abstract3DRenderer15m_zFlipRotation(
    Abstract3DRenderer *self) {
  return &self->m_zFlipRotation;
}

//  writes the data member QQuaternion Abstract3DRenderer::m_zFlipRotation
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer15m_zFlipRotation(
    Abstract3DRenderer *self,
    const QQuaternion *value) {
  self->m_zFlipRotation = *value;
}

//  reads the data member float Abstract3DRenderer::m_requestedMargin
extern "C" Q_DECL_EXPORT
float ritual_get_18Abstract3DRenderer17m_requestedMargin(
    Abstract3DRenderer *self) {
  return self->m_requestedMargin;
}

//  writes the data member float Abstract3DRenderer::m_requestedMargin
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer17m_requestedMargin(
    Abstract3DRenderer *self,
    float value) {
  self->m_requestedMargin = value;
}

//  reads the data member float Abstract3DRenderer::m_vBackgroundMargin
extern "C" Q_DECL_EXPORT
float ritual_get_18Abstract3DRenderer19m_vBackgroundMargin(
    Abstract3DRenderer *self) {
  return self->m_vBackgroundMargin;
}

//  writes the data member float Abstract3DRenderer::m_vBackgroundMargin
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer19m_vBackgroundMargin(
    Abstract3DRenderer *self,
    float value) {
  self->m_vBackgroundMargin = value;
}

//  reads the data member float Abstract3DRenderer::m_hBackgroundMargin
extern "C" Q_DECL_EXPORT
float ritual_get_18Abstract3DRenderer19m_hBackgroundMargin(
    Abstract3DRenderer *self) {
  return self->m_hBackgroundMargin;
}

//  writes the data member float Abstract3DRenderer::m_hBackgroundMargin
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer19m_hBackgroundMargin(
    Abstract3DRenderer *self,
    float value) {
  self->m_hBackgroundMargin = value;
}

//  reads the data member float Abstract3DRenderer::m_scaleXWithBackground
extern "C" Q_DECL_EXPORT
float ritual_get_18Abstract3DRenderer22m_scaleXWithBackground(
    Abstract3DRenderer *self) {
  return self->m_scaleXWithBackground;
}

//  writes the data member float Abstract3DRenderer::m_scaleXWithBackground
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer22m_scaleXWithBackground(
    Abstract3DRenderer *self,
    float value) {
  self->m_scaleXWithBackground = value;
}

//  reads the data member float Abstract3DRenderer::m_scaleYWithBackground
extern "C" Q_DECL_EXPORT
float ritual_get_18Abstract3DRenderer22m_scaleYWithBackground(
    Abstract3DRenderer *self) {
  return self->m_scaleYWithBackground;
}

//  writes the data member float Abstract3DRenderer::m_scaleYWithBackground
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer22m_scaleYWithBackground(
    Abstract3DRenderer *self,
    float value) {
  self->m_scaleYWithBackground = value;
}

//  reads the data member float Abstract3DRenderer::m_scaleZWithBackground
extern "C" Q_DECL_EXPORT
float ritual_get_18Abstract3DRenderer22m_scaleZWithBackground(
    Abstract3DRenderer *self) {
  return self->m_scaleZWithBackground;
}

//  writes the data member float Abstract3DRenderer::m_scaleZWithBackground
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer22m_scaleZWithBackground(
    Abstract3DRenderer *self,
    float value) {
  self->m_scaleZWithBackground = value;
}

//  reads the data member QVector3D Abstract3DRenderer::m_oldCameraTarget
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_18Abstract3DRenderer17m_oldCameraTarget(
    Abstract3DRenderer *self) {
  return &self->m_oldCameraTarget;
}

//  writes the data member QVector3D Abstract3DRenderer::m_oldCameraTarget
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer17m_oldCameraTarget(
    Abstract3DRenderer *self,
    const QVector3D *value) {
  self->m_oldCameraTarget = *value;
}

//  reads the data member bool Abstract3DRenderer::m_reflectionEnabled
extern "C" Q_DECL_EXPORT
bool ritual_get_18Abstract3DRenderer19m_reflectionEnabled(
    Abstract3DRenderer *self) {
  return self->m_reflectionEnabled;
}

//  writes the data member bool Abstract3DRenderer::m_reflectionEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer19m_reflectionEnabled(
    Abstract3DRenderer *self,
    bool value) {
  self->m_reflectionEnabled = value;
}

//  reads the data member qreal Abstract3DRenderer::m_reflectivity
extern "C" Q_DECL_EXPORT
qreal ritual_get_18Abstract3DRenderer14m_reflectivity(
    Abstract3DRenderer *self) {
  return self->m_reflectivity;
}

//  writes the data member qreal Abstract3DRenderer::m_reflectivity
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer14m_reflectivity(
    Abstract3DRenderer *self,
    qreal value) {
  self->m_reflectivity = value;
}

//  reads the data member QLocale Abstract3DRenderer::m_locale
extern "C" Q_DECL_EXPORT
QLocale *ritual_get_18Abstract3DRenderer8m_locale(Abstract3DRenderer *self) {
  return &self->m_locale;
}

//  writes the data member QLocale Abstract3DRenderer::m_locale
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer8m_locale(
    Abstract3DRenderer *self,
    const QLocale *value) {
  self->m_locale = *value;
}

#if !QT_CONFIG(opengles2)
//  reads the data member QOpenGLFunctions_2_1 *
//      Abstract3DRenderer::m_funcs_2_1
extern "C" Q_DECL_EXPORT
QOpenGLFunctions_2_1 *ritual_get_18Abstract3DRenderer11m_funcs_2_1(
    Abstract3DRenderer *self) {
  return self->m_funcs_2_1;
}
#endif  // !QT_CONFIG(opengles2)

#if !QT_CONFIG(opengles2)
//  writes the data member QOpenGLFunctions_2_1 *
//      Abstract3DRenderer::m_funcs_2_1
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer11m_funcs_2_1(
    Abstract3DRenderer *self,
    QOpenGLFunctions_2_1 *value) {
  self->m_funcs_2_1 = value;
}
#endif  // !QT_CONFIG(opengles2)

//  reads the data member bool Abstract3DRenderer::m_isOpenGLES
extern "C" Q_DECL_EXPORT
bool ritual_get_18Abstract3DRenderer12m_isOpenGLES(
    Abstract3DRenderer *self) {
  return self->m_isOpenGLES;
}

//  writes the data member bool Abstract3DRenderer::m_isOpenGLES
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer12m_isOpenGLES(
    Abstract3DRenderer *self,
    bool value) {
  self->m_isOpenGLES = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-01 (finishing):
//  functions Qt calls itself taking a type Qt keeps for its class.

//  void Abstract3DRenderer::updateSelectionState(SelectionState state)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18Abstract3DRenderer20updateSelectionStateENS_14SelectionStateE(
    Abstract3DRenderer *self,
    Abstract3DRenderer::SelectionState state) {
  self->Abstract3DRenderer::updateSelectionState(state);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void Abstract3DRenderer::fixMeshFileName(QString &fileName,
//      QAbstract3DSeries::Mesh mesh)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18Abstract3DRenderer15fixMeshFileNameER7QStringN17QAbstract3DSeries4MeshE(
    Abstract3DRenderer *self,
    QString *fileName,
    QAbstract3DSeries::Mesh mesh) {
  self->Abstract3DRenderer::fixMeshFileName(*fileName, mesh);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void Abstract3DRenderer::updateSeries(const QList<QAbstract3DSeries *>
//      &seriesList)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18Abstract3DRenderer12updateSeriesERK5QListIP17QAbstract3DSeriesE(
    Abstract3DRenderer *self,
    const QList<QAbstract3DSeries *> *seriesList) {
  self->Abstract3DRenderer::updateSeries(*seriesList);
}

//  void Abstract3DRenderer::updateCustomData(const QList<QCustom3DItem *>
//      &customItems)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18Abstract3DRenderer16updateCustomDataERK5QListIP13QCustom3DItemE(
    Abstract3DRenderer *self,
    const QList<QCustom3DItem *> *customItems) {
  self->Abstract3DRenderer::updateCustomData(*customItems);
}

//  void Abstract3DRenderer::modifiedSeriesList(const QList<QAbstract3DSeries
//      *> &seriesList)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18Abstract3DRenderer18modifiedSeriesListERK5QListIP17QAbstract3DSeriesE(
    Abstract3DRenderer *self,
    const QList<QAbstract3DSeries *> *seriesList) {
  self->Abstract3DRenderer::modifiedSeriesList(*seriesList);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtDataVisualization/6.12.0/QtDataVisualization/private/seriesrendercache_p.h>
#include <QtDataVisualization/6.12.0/QtDataVisualization/private/customrenderitem_p.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  reads the data member QHash<QAbstract3DSeries *, SeriesRenderCache *>
//      Abstract3DRenderer::m_renderCacheList
extern "C" Q_DECL_EXPORT
QHash<QAbstract3DSeries *, SeriesRenderCache *> *ritual_get_18Abstract3DRenderer17m_renderCacheList(
    Abstract3DRenderer *self) {
  return &self->m_renderCacheList;
}

//  writes the data member QHash<QAbstract3DSeries *, SeriesRenderCache *>
//      Abstract3DRenderer::m_renderCacheList
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer17m_renderCacheList(
    Abstract3DRenderer *self,
    const QHash<QAbstract3DSeries *, SeriesRenderCache *> *value) {
  self->m_renderCacheList = *value;
}

//  reads the data member CustomRenderItemArray
//      Abstract3DRenderer::m_customRenderCache
extern "C" Q_DECL_EXPORT
QHash<QCustom3DItem *, CustomRenderItem *> *ritual_get_18Abstract3DRenderer19m_customRenderCache(
    Abstract3DRenderer *self) {
  return &self->m_customRenderCache;
}

//  writes the data member CustomRenderItemArray
//      Abstract3DRenderer::m_customRenderCache
extern "C" Q_DECL_EXPORT
void ritual_set_18Abstract3DRenderer19m_customRenderCache(
    Abstract3DRenderer *self,
    const QHash<QCustom3DItem *, CustomRenderItem *> *value) {
  self->m_customRenderCache = *value;
}
