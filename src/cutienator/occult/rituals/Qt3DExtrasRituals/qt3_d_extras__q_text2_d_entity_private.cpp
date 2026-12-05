//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DExtras/6.12.0/Qt3DExtras/private/qtext2dentity_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <Qt3DExtras/Qt3DExtras>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DExtras/6.12.0/Qt3DExtras/private/qtext2dentity_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qrawfont.h>
#include <QtGui/qglyphrun.h>
#include <QtGui/private/qrawfont_p.h>
#include <Qt3DExtras/private/qdistancefieldglyphcache_p.h>
#include <Qt3DExtras/private/qtextureatlas_p.h>
#include <QtGui/qpainterpath.h>
#include <QtGui/qfont.h>
#include <QtGui/qpainterpath.h>
#include <QtGui/private/qdistancefield_p.h>
#include <Qt3DCore/private/qnode_p.h>
#include <Qt3DExtras/private/qtextureatlas_p.h>
#include <Qt3DExtras/private/qtextureatlas_p.h>
#include <Qt3DExtras/private/qtextureatlas_p_p.h>
#include <Qt3DRender/qtexturedata.h>
#include <Qt3DRender/qabstracttextureimage.h>
#include <Qt3DExtras/private/areaallocator_p.h>
#include <QtCore/qglobal.h>
#include <QtCore/qrect.h>
#include <QtCore/qpoint.h>
#include <Qt3DExtras/qtext2dentity.h>
#include <Qt3DExtras/private/qtext2dentity_p.h>
#include <Qt3DExtras/private/qtext2dmaterial_p.h>
#include <QtGui/qtextlayout.h>
#include <QtGui/qglyphrun.h>
#include <QtGui/private/qdistancefield_p.h>
#include <QtGui/private/qtextureglyphcache_p.h>
#include <QtGui/private/qfont_p.h>
#include <QtGui/private/qdistancefield_p.h>
#include <Qt3DCore/qbuffer.h>
#include <Qt3DCore/qattribute.h>
#include <Qt3DCore/qgeometry.h>
#include <Qt3DRender/qmaterial.h>
#include <Qt3DRender/qgeometryrenderer.h>
#include <Qt3DCore/private/qscene_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

using namespace Qt3DCore;
using namespace Qt3DCore;
using namespace Qt3DCore;
using namespace Qt3DCore;
using namespace Qt3DCore;
using namespace Qt3DCore;
using namespace Qt3DCore;
using namespace Qt3DCore;
using namespace Qt3DCore;
using namespace Qt3DCore;
using namespace Qt3DCore;
using namespace Qt3DCore;
using namespace Qt3DCore;
using namespace Qt3DCore;
using namespace Qt3DCore;
using namespace Qt3DCore;
using namespace Qt3DCore;

//  from ../qt3d/src/extras/text/qdistancefieldglyphcache.cpp, line 20, as local:qdistancefieldglyphcache.cpp:DEFAULT_IMAGE_PADDING
#define DEFAULT_IMAGE_PADDING 1

//  from ../qt3d/src/extras/text/qtext2dentity.cpp, line 27, as local:qtext2dentity.cpp:scaleRectF
namespace {
inline constexpr QRectF scaleRectF(const QRectF &rect, qreal scale)
{
    return QRectF(rect.left() * scale, rect.top() * scale, rect.width() * scale, rect.height() * scale);
}
}  // namespace

//  from ../qt3d/src/extras/text/qtext2dentity.cpp, line 183, as local:qtext2dentity.cpp:RenderData
namespace Qt3DExtras {
struct RenderData {
    int vertexCount = 0;
    std::vector<float> vertex;
    std::vector<quint16> index;
};
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/text/qtext2dentity.cpp, line 125, as _ZN10Qt3DExtras20QText2DEntityPrivate8setSceneEPN8Qt3DCore6QSceneE
namespace Qt3DExtras {
inline void QText2DEntityPrivate::setScene(Qt3DCore::QScene *scene)
{
    if (scene == m_scene)
        return;

    // Unref old glyph cache if it exists
    if (m_scene != nullptr) {
        // Ensure we don't keep reference to glyphs
        // if we are changing the cache
        if (m_glyphCache != nullptr)
            clearCurrentGlyphRuns();

        m_glyphCache = nullptr;

        QText2DEntityPrivate::CacheEntry &entry = QText2DEntityPrivate::m_glyphCacheInstances[m_scene];
        --entry.count;
        if (entry.count == 0 && entry.glyphCache != nullptr) {

            delete entry.glyphCache;
            entry.glyphCache = nullptr;
        }
    }

    QEntityPrivate::setScene(scene);

    // Ref new glyph cache is scene is valid
    if (scene != nullptr) {
        QText2DEntityPrivate::CacheEntry &entry = QText2DEntityPrivate::m_glyphCacheInstances[scene];
        if (entry.glyphCache == nullptr) {
            entry.glyphCache = new QDistanceFieldGlyphCache();
            entry.glyphCache->setRootNode(scene->rootNode());
        }
        m_glyphCache = entry.glyphCache;
        ++entry.count;
        // Update to populate glyphCache if needed
        updateGlyphs();
    }
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/text/qtext2dentity.cpp, line 189, as _ZN10Qt3DExtras20QText2DEntityPrivate19setCurrentGlyphRunsERK5QListI9QGlyphRunE
namespace Qt3DExtras {
inline void QText2DEntityPrivate::setCurrentGlyphRuns(const QList<QGlyphRun> &runs)
{
    // For each distinct texture, we need a separate DistanceFieldTextRenderer,
    // for which we need vertex and index data
    QHash<Qt3DRender::QAbstractTexture*, RenderData> renderData;
    const qreal scale = computeActualScale();

    // process glyph runs
    for (const QGlyphRun &run : runs) {
        const auto glyphs = run.glyphIndexes();
        const auto pos = run.positions();

        Q_ASSERT(glyphs.size() == pos.size());

        const bool doubleGlyphResolution = m_glyphCache->doubleGlyphResolution(run.rawFont());

        // faithfully copied from QSGDistanceFieldGlyphNode::updateGeometry()
        const qreal pixelSize = run.rawFont().pixelSize();
        const qreal fontScale = pixelSize / QT_DISTANCEFIELD_BASEFONTSIZE(doubleGlyphResolution);
        const qreal margin = QT_DISTANCEFIELD_RADIUS(doubleGlyphResolution) / QT_DISTANCEFIELD_SCALE(doubleGlyphResolution) * fontScale;

        for (int i = 0; i < glyphs.size(); i++) {
            const QDistanceFieldGlyphCache::Glyph &dfield = m_glyphCache->refGlyph(run.rawFont(), glyphs[i]);

            if (!dfield.texture)
                continue;

            RenderData &data = renderData[dfield.texture];

            // faithfully copied from QSGDistanceFieldGlyphNode::updateGeometry()
            QRectF metrics = scaleRectF(dfield.glyphPathBoundingRect, fontScale);
            metrics.adjust(-margin, margin, margin, 3*margin);

            const qreal top = 0.0;
            const qreal left = 0.0;
            const qreal right = qreal(m_width);
            const qreal bottom = qreal(m_height);

            qreal x1 = left + scale * (pos[i].x() + metrics.left());
            qreal y2 = bottom - scale * (pos[i].y() - metrics.top());
            qreal x2 = x1 + scale * metrics.width();
            qreal y1 = y2 - scale * metrics.height();

            // only draw glyphs that are at least partly visible
            if (y2 < top || x1 > right)
                continue;

            QRectF texCoords = dfield.texCoords;

            // if a glyph is only partly visible within the given rectangle,
            // cut it in half and adjust tex coords
            if (y1 < top) {
                const auto insideRatio = (top - y2) / (y1 - y2);
                y1 = top;
                texCoords.setHeight(texCoords.height() * insideRatio);
            }

            // do the same thing horizontally
            if (x2 > right) {
                const auto insideRatio = (right - x1) / (x2 - x1);
                x2 = right;
                texCoords.setWidth(texCoords.width() * insideRatio);
            }

            for (auto v: std::vector<qreal>{x1, y1, qreal(i), texCoords.left(), texCoords.bottom()})
                data.vertex.push_back(float(v));
            for (auto v: std::vector<qreal>{x1, y2, qreal(i), texCoords.left(), texCoords.top()})
                data.vertex.push_back(float(v));
            for (auto v: std::vector<qreal>{x2, y1, qreal(i), texCoords.right(), texCoords.bottom()})
                data.vertex.push_back(float(v));
            for (auto v: std::vector<qreal>{x2, y2, qreal(i), texCoords.right(), texCoords.top()})
                data.vertex.push_back(float(v));

            for (int i: std::vector<int>{data.vertexCount, data.vertexCount + 3, data.vertexCount + 1})
                data.index.push_back(quint16(i));
            for (int i: std::vector<int>{data.vertexCount, data.vertexCount + 2, data.vertexCount + 3})
                data.index.push_back(quint16(i));

            data.vertexCount += 4;
        }
    }

    // de-ref all glyphs for previous QGlyphRuns
    for (int i = 0; i < m_currentGlyphRuns.size(); i++)
        m_glyphCache->derefGlyphs(m_currentGlyphRuns[i]);
    m_currentGlyphRuns = runs;

    // make sure we have the correct number of DistanceFieldTextRenderers
    // TODO: we might keep one renderer at all times, so we won't delete and
    // re-allocate one every time the text changes from an empty to a non-empty string
    // and vice-versa
    while (m_renderers.size() > renderData.size())
        delete m_renderers.takeLast();

    while (m_renderers.size() < renderData.size()) {
        DistanceFieldTextRenderer *renderer = new DistanceFieldTextRenderer();
        renderer->setColor(m_color);
        renderer->setParent(q_func());
        m_renderers << renderer;
    }

    Q_ASSERT(m_renderers.size() == renderData.size());

    // assign vertex data for all textures to the renderers
    int rendererIdx = 0;
    for (auto it = renderData.begin(); it != renderData.end(); ++it)
        m_renderers[rendererIdx++]->setGlyphData(it.key(), it.value().vertex, it.value().index);
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/text/qtext2dentity.cpp, line 121, as _ZN10Qt3DExtras20QText2DEntityPrivateD1Ev
namespace Qt3DExtras {
inline QText2DEntityPrivate::~QText2DEntityPrivate()
{
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/text/qtext2dentity.cpp, line 174, as _ZNK10Qt3DExtras20QText2DEntityPrivate18computeActualScaleEv
namespace Qt3DExtras {
inline qreal QText2DEntityPrivate::computeActualScale() const
{
    // scale font based on fontScale property and given QFont
    float scale = 1.0f;
    if (m_font.pointSizeF() > 0)
        scale *= m_font.pointSizeF() / m_scaledFont.pointSizeF();
    return scale;
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/text/areaallocator.cpp, line 18, as local:areaallocator.cpp:SplitType
namespace Qt3DExtras {
enum SplitType
{
    VerticalSplit,
    HorizontalSplit
};
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/text/areaallocator.cpp, line 26, as local:areaallocator.cpp:AreaAllocatorNode
namespace Qt3DExtras {
struct AreaAllocatorNode
{
    AreaAllocatorNode(AreaAllocatorNode *parent);
    ~AreaAllocatorNode();
    inline bool isLeaf();

    AreaAllocatorNode *parent;
    AreaAllocatorNode *left;
    AreaAllocatorNode *right;
    int split; // only valid for inner nodes.
    SplitType splitType;
    bool isOccupied; // only valid for leaf nodes.
};
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/text/areaallocator.cpp, line 40, as local:areaallocator.cpp:AreaAllocatorNode::AreaAllocatorNode
namespace Qt3DExtras {
inline AreaAllocatorNode::AreaAllocatorNode(AreaAllocatorNode *parent)
    : parent(parent)
    , left(0)
    , right(0)
    , isOccupied(false)
{
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/text/areaallocator.cpp, line 48, as local:areaallocator.cpp:AreaAllocatorNode::~AreaAllocatorNode
namespace Qt3DExtras {
inline AreaAllocatorNode::~AreaAllocatorNode()
{
    delete left;
    delete right;
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/text/areaallocator.cpp, line 54, as local:areaallocator.cpp:AreaAllocatorNode::isLeaf
namespace Qt3DExtras {
inline bool AreaAllocatorNode::isLeaf()
{
    Q_ASSERT((left != 0) == (right != 0));
    return !left;
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/text/qdistancefieldglyphcache.cpp, line 28, as local:qdistancefieldglyphcache.cpp:StoredGlyph
namespace Qt3DExtras {
using namespace Qt3DCore;
class StoredGlyph {
public:
    StoredGlyph() = default;
    StoredGlyph(const QRawFont &font, quint32 glyph, bool doubleResolution);

    int refCount() const { return int(m_ref); }
    void ref() { ++m_ref; }
    int deref() { m_ref = std::max(m_ref - 1, quint32(0)); return int(m_ref); }

    bool addToTextureAtlas(QTextureAtlas *atlas);
    void removeFromTextureAtlas();

    QTextureAtlas *atlas() const { return m_atlas; }
    QRectF glyphPathBoundingRect() const { return m_glyphPathBoundingRect; }
    QRectF texCoords() const;

private:
    quint32 m_ref = 0;
    QTextureAtlas *m_atlas = nullptr;
    QTextureAtlas::TextureId m_atlasEntry = QTextureAtlas::InvalidTexture;
    QRectF m_glyphPathBoundingRect;
    QImage m_distanceFieldImage;    // only used until added to texture atlas
};
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/text/qdistancefieldglyphcache.cpp, line 56, as local:qdistancefieldglyphcache.cpp:DistanceFieldFont
namespace Qt3DExtras {
using namespace Qt3DCore;
class DistanceFieldFont
{
public:
    DistanceFieldFont(const QRawFont &font, bool doubleRes, Qt3DCore::QNode *parent);
    ~DistanceFieldFont();

    StoredGlyph findGlyph(quint32 glyph) const;
    StoredGlyph refGlyph(quint32 glyph);
    void derefGlyph(quint32 glyph);

    bool doubleGlyphResolution() const { return m_doubleGlyphResolution; }

private:
    QRawFont m_font;
    bool m_doubleGlyphResolution;
    Qt3DCore::QNode *m_parentNode; // parent node for the QTextureAtlasses

    QHash<quint32, StoredGlyph> m_glyphs;

    QList<QTextureAtlas*> m_atlasses;
};
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/text/qdistancefieldglyphcache.cpp, line 78, as local:qdistancefieldglyphcache.cpp:StoredGlyph::StoredGlyph
namespace Qt3DExtras {
using namespace Qt3DCore;
inline StoredGlyph::StoredGlyph(const QRawFont &font, quint32 glyph, bool doubleResolution)
    : m_ref(1)
    , m_atlas(nullptr)
    , m_atlasEntry(QTextureAtlas::InvalidTexture)
{
    // create new single-channel distance field image for given glyph
    const QPainterPath path = font.pathForGlyph(glyph);
    const QDistanceField dfield(font, glyph, doubleResolution);
    m_distanceFieldImage = dfield.toImage(QImage::Format_Alpha8);

    // scale bounding rect down (as in QSGDistanceFieldGlyphCache::glyphData())
    const QRectF pathBound = path.boundingRect();
    float f = 1.0f / QT_DISTANCEFIELD_SCALE(doubleResolution);
    m_glyphPathBoundingRect = QRectF(pathBound.left() * f, -pathBound.top() * f, pathBound.width() * f, pathBound.height() * f);
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/text/qdistancefieldglyphcache.cpp, line 94, as local:qdistancefieldglyphcache.cpp:StoredGlyph::addToTextureAtlas
namespace Qt3DExtras {
using namespace Qt3DCore;
inline bool StoredGlyph::addToTextureAtlas(QTextureAtlas *atlas)
{
    if (m_atlas || m_distanceFieldImage.isNull())
        return false;

    const auto texId = atlas->addImage(m_distanceFieldImage, DEFAULT_IMAGE_PADDING);
    if (texId != QTextureAtlas::InvalidTexture) {
        m_atlas = atlas;
        m_atlasEntry = texId;
        m_distanceFieldImage = QImage();    // free glyph image data
        return true;
    }

    return false;
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/text/qdistancefieldglyphcache.cpp, line 110, as local:qdistancefieldglyphcache.cpp:StoredGlyph::removeFromTextureAtlas
namespace Qt3DExtras {
using namespace Qt3DCore;
inline void StoredGlyph::removeFromTextureAtlas()
{
    if (m_atlas) {
        m_atlas->removeImage(m_atlasEntry);
        m_atlas = nullptr;
        m_atlasEntry = QTextureAtlas::InvalidTexture;
    }
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/text/qdistancefieldglyphcache.cpp, line 119, as local:qdistancefieldglyphcache.cpp:StoredGlyph::texCoords
namespace Qt3DExtras {
using namespace Qt3DCore;
inline QRectF StoredGlyph::texCoords() const
{
    return m_atlas ? m_atlas->imageTexCoords(m_atlasEntry) : QRectF();
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/text/qdistancefieldglyphcache.cpp, line 124, as local:qdistancefieldglyphcache.cpp:DistanceFieldFont::DistanceFieldFont
namespace Qt3DExtras {
using namespace Qt3DCore;
inline DistanceFieldFont::DistanceFieldFont(const QRawFont &font, bool doubleRes, Qt3DCore::QNode *parent)
    : m_font(font)
    , m_doubleGlyphResolution(doubleRes)
    , m_parentNode(parent)
{
    Q_ASSERT(m_parentNode);
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/text/qdistancefieldglyphcache.cpp, line 132, as local:qdistancefieldglyphcache.cpp:DistanceFieldFont::~DistanceFieldFont
namespace Qt3DExtras {
using namespace Qt3DCore;
inline DistanceFieldFont::~DistanceFieldFont()
{
    qDeleteAll(m_atlasses);
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/text/qdistancefieldglyphcache.cpp, line 137, as local:qdistancefieldglyphcache.cpp:DistanceFieldFont::findGlyph
namespace Qt3DExtras {
using namespace Qt3DCore;
inline StoredGlyph DistanceFieldFont::findGlyph(quint32 glyph) const
{
    const auto it = m_glyphs.find(glyph);
    return (it != m_glyphs.cend()) ? it.value() : StoredGlyph();
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/text/qdistancefieldglyphcache.cpp, line 143, as local:qdistancefieldglyphcache.cpp:DistanceFieldFont::refGlyph
namespace Qt3DExtras {
using namespace Qt3DCore;
inline StoredGlyph DistanceFieldFont::refGlyph(quint32 glyph)
{
    // if glyph already exists, just increase ref-count
    auto it = m_glyphs.find(glyph);
    if (it != m_glyphs.end()) {
        it.value().ref();
        return it.value();
    }

    // need to create new glyph
    StoredGlyph storedGlyph(m_font, glyph, m_doubleGlyphResolution);

    // see if one of the existing atlasses can hold the distance field image
    for (int i = 0; i < m_atlasses.size(); i++)
        if (storedGlyph.addToTextureAtlas(m_atlasses[i]))
            break;

    // if no texture atlas is big enough (or no exists yet), allocate a new one
    if (!storedGlyph.atlas()) {
        // this should be enough to store 40-60 glyphs, which should be sufficient for most
        // scenarios
        const int size = m_doubleGlyphResolution ? 512 : 256;

        QTextureAtlas *atlas = new QTextureAtlas();
        atlas->setWidth(size);
        atlas->setHeight(size);
        atlas->setFormat(Qt3DRender::QAbstractTexture::R8_UNorm);
        atlas->setPixelFormat(QOpenGLTexture::Red);
        atlas->setMinificationFilter(Qt3DRender::QAbstractTexture::Linear);
        atlas->setMagnificationFilter(Qt3DRender::QAbstractTexture::Linear);
        atlas->setParent(m_parentNode);
        m_atlasses << atlas;

        if (!storedGlyph.addToTextureAtlas(atlas))
            qWarning() << Q_FUNC_INFO << "Couldn't add glyph to newly allocated atlas. Glyph could be huge?";
    }

    m_glyphs.insert(glyph, storedGlyph);
    return storedGlyph;
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/text/qdistancefieldglyphcache.cpp, line 184, as local:qdistancefieldglyphcache.cpp:DistanceFieldFont::derefGlyph
namespace Qt3DExtras {
using namespace Qt3DCore;
inline void DistanceFieldFont::derefGlyph(quint32 glyph)
{
    auto it = m_glyphs.find(glyph);
    if (it == m_glyphs.end())
        return;

    // TODO
    // possible optimization: keep unreferenced glyphs as the texture atlas
    // still has space. only if a new glyph needs to be allocated, and there
    // is no more space within the atlas, then we can actually remove the glyphs
    // from the atlasses.

    // remove glyph if no refs anymore
    if (it.value().deref() <= 0) {
        QTextureAtlas *atlas = it.value().atlas();
        it.value().removeFromTextureAtlas();

        // remove atlas, if it contains no glyphs anymore
        if (atlas && atlas->imageCount() == 0) {
            Q_ASSERT(m_atlasses.contains(atlas));

            m_atlasses.removeAll(atlas);

            // This function might have been called as a result of destroying
            // the scene root which traverses the entire scene tree. Calling
            // delete on the atlas here could lead to dangling pointers in the
            // least of children being traversed for destruction.
            atlas->deleteLater();
        }

        m_glyphs.erase(it);
    }
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/text/qdistancefieldglyphcache.cpp, line 293, as local:qdistancefieldglyphcache.cpp:refAndGetGlyph
namespace Qt3DExtras {
using namespace Qt3DCore;
namespace {
inline QDistanceFieldGlyphCache::Glyph refAndGetGlyph(DistanceFieldFont *dff, quint32 glyph)
{
    QDistanceFieldGlyphCache::Glyph ret;

    if (dff) {
        const auto entry = dff->refGlyph(glyph);

        Q_ASSERT(entry.atlas());
        ret.glyphPathBoundingRect = entry.glyphPathBoundingRect();
        ret.texCoords = entry.texCoords();
        ret.texture = entry.atlas();
    }

    return ret;
}
}  // namespace
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/text/qdistancefieldglyphcache.cpp, line 327, as _ZN10Qt3DExtras24QDistanceFieldGlyphCache11derefGlyphsERK9QGlyphRun
namespace Qt3DExtras {
using namespace Qt3DCore;
inline void QDistanceFieldGlyphCache::derefGlyphs(const QGlyphRun &run)
{
    DistanceFieldFont *dff = getOrCreateDistanceFieldFont(run.rawFont());

    const auto glyphs = run.glyphIndexes();
    for (quint32 glyph : glyphs)
        dff->derefGlyph(glyph);
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/text/qtextureatlas.cpp, line 207, as _ZN10Qt3DExtras13QTextureAtlas11removeImageEi
namespace Qt3DExtras {
using namespace Qt3DCore;
inline void QTextureAtlas::removeImage(TextureId id)
{
    Q_D(QTextureAtlas);
    auto it = d->m_textures.find(id);
    if (it != d->m_textures.end()) {
        QRect imgRect = it->position;
        imgRect.adjust(-it->padding, -it->padding, 2*it->padding, 2*it->padding);

        if (d->m_allocator)
            d->m_allocator->deallocate(imgRect);
        d->m_textures.erase(it);
    }
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/text/qdistancefieldglyphcache.cpp, line 241, as _ZN10Qt3DExtras24QDistanceFieldGlyphCache28getOrCreateDistanceFieldFontERK8QRawFont
namespace Qt3DExtras {
using namespace Qt3DCore;
inline DistanceFieldFont* QDistanceFieldGlyphCache::getOrCreateDistanceFieldFont(const QRawFont &font)
{
    // return, if font already exists (make sure to only create one DistanceFieldFont for
    // each unique QRawFont, by building a hash on the QRawFont that ignores the font size)
    const QString key = fontKey(font);
    const auto it = m_fonts.constFind(key);
    if (it != m_fonts.cend())
        return it.value();

    // logic taken from QSGDistanceFieldGlyphCache::QSGDistanceFieldGlyphCache
    QRawFontPrivate *fontD = QRawFontPrivate::get(font);
    const int glyphCount = fontD->fontEngine->glyphCount();
    const bool useDoubleRes = qt_fontHasNarrowOutlines(font) && glyphCount < QT_DISTANCEFIELD_HIGHGLYPHCOUNT();

    // only keep one FontCache with a fixed pixel size for each distinct font type
    QRawFont actualFont = font;
    actualFont.setPixelSize(QT_DISTANCEFIELD_BASEFONTSIZE(useDoubleRes) * QT_DISTANCEFIELD_SCALE(useDoubleRes));

    // create new font cache
    // we set the parent node to nullptr, since the parent node of QTextureAtlasses
    // will be set when we pass them to QText2DMaterial later
    Q_ASSERT(m_rootNode);
    DistanceFieldFont *dff = new DistanceFieldFont(actualFont, useDoubleRes, m_rootNode);
    m_fonts.insert(key, dff);
    return dff;
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/text/qtextureatlas.cpp, line 227, as _ZNK10Qt3DExtras13QTextureAtlas10imageCountEv
namespace Qt3DExtras {
using namespace Qt3DCore;
inline qsizetype QTextureAtlas::imageCount() const
{
    Q_D(const QTextureAtlas);
    return d->m_textures.size();
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/text/areaallocator.cpp, line 78, as _ZN10Qt3DExtras13AreaAllocator10deallocateERK5QRect
namespace Qt3DExtras {
inline bool AreaAllocator::deallocate(const QRect &rect)
{
    return deallocateInNode(rect.topLeft(), m_root);
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/text/qdistancefieldglyphcache.cpp, line 221, as _ZN10Qt3DExtras24QDistanceFieldGlyphCache7fontKeyERK8QRawFont
namespace Qt3DExtras {
using namespace Qt3DCore;
inline QString QDistanceFieldGlyphCache::fontKey(const QRawFont &font)
{
    QFontEngine *fe = QRawFontPrivate::get(font)->fontEngine;
    if (!fe->faceId().filename.isEmpty()) {
        QByteArray keyName = fe->faceId().filename;
        if (font.style() != QFont::StyleNormal)
            keyName += QByteArray(" I");
        if (font.weight() != QFont::Normal)
            keyName += ' ' + QByteArray::number(font.weight());
        keyName += QByteArray(" DF");
        return QString::fromUtf8(keyName);
    } else {
        return QString::fromLatin1("%1_%2_%3_%4")
                  .arg(font.familyName())
                  .arg(font.styleName())
                  .arg(font.weight())
                  .arg(font.style());
    }
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/text/areaallocator.cpp, line 132, as _ZN10Qt3DExtras13AreaAllocator16deallocateInNodeERK6QPointPNS_17AreaAllocatorNodeE
namespace Qt3DExtras {
inline bool AreaAllocator::deallocateInNode(const QPoint &pos, AreaAllocatorNode *node)
{
    while (!node->isLeaf()) {
        //  has been split.
        int cmp = node->splitType == HorizontalSplit ? pos.y() : pos.x();
        node = cmp < node->split ? node->left : node->right;
    }
    if (!node->isOccupied)
        return false;
    node->isOccupied = false;
    mergeNodeWithNeighbors(node);
    return true;
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/text/areaallocator.cpp, line 146, as _ZN10Qt3DExtras13AreaAllocator22mergeNodeWithNeighborsEPNS_17AreaAllocatorNodeE
namespace Qt3DExtras {
inline void AreaAllocator::mergeNodeWithNeighbors(AreaAllocatorNode *node)
{
    bool done = false;
    AreaAllocatorNode *parent = 0;
    AreaAllocatorNode *current = 0;
    AreaAllocatorNode *sibling;
    while (!done) {
        Q_ASSERT(node->isLeaf());
        Q_ASSERT(!node->isOccupied);
        if (node->parent == 0)
            return; // No neighbors.

        SplitType splitType = SplitType(node->parent->splitType);
        done = true;

        /* Special case. Might be faster than going through the general code path.
        // Merge with sibling.
        parent = node->parent;
        sibling = (node == parent->left ? parent->right : parent->left);
        if (sibling->isLeaf() && !sibling->isOccupied) {
            Q_ASSERT(!sibling->right);
            node = parent;
            parent->isOccupied = false;
            delete parent->left;
            delete parent->right;
            parent->left = parent->right = 0;
            done = false;
            continue;
        }
        */

        // Merge with left neighbor.
        current = node;
        parent = current->parent;
        while (parent && current == parent->left && parent->splitType == splitType) {
            current = parent;
            parent = parent->parent;
        }

        if (parent && parent->splitType == splitType) {
            Q_ASSERT(current == parent->right);
            Q_ASSERT(parent->left);

            AreaAllocatorNode *neighbor = parent->left;
            while (neighbor->right && neighbor->splitType == splitType)
                neighbor = neighbor->right;

            if (neighbor->isLeaf() && neighbor->parent->splitType == splitType && !neighbor->isOccupied) {
                // Left neighbor can be merged.
                parent->split = neighbor->parent->split;

                parent = neighbor->parent;
                sibling = neighbor == parent->left ? parent->right : parent->left;
                AreaAllocatorNode **nodeRef = &m_root;
                if (parent->parent) {
                    if (parent == parent->parent->left)
                        nodeRef = &parent->parent->left;
                    else
                        nodeRef = &parent->parent->right;
                }
                sibling->parent = parent->parent;
                *nodeRef = sibling;
                parent->left = parent->right = 0;
                delete parent;
                delete neighbor;
                done = false;
            }
        }

        // Merge with right neighbor.
        current = node;
        parent = current->parent;
        while (parent && current == parent->right && parent->splitType == splitType) {
            current = parent;
            parent = parent->parent;
        }

        if (parent && parent->splitType == splitType) {
            Q_ASSERT(current == parent->left);
            Q_ASSERT(parent->right);

            AreaAllocatorNode *neighbor = parent->right;
            while (neighbor->left && neighbor->splitType == splitType)
                neighbor = neighbor->left;

            if (neighbor->isLeaf() && neighbor->parent->splitType == splitType && !neighbor->isOccupied) {
                // Right neighbor can be merged.
                parent->split = neighbor->parent->split;

                parent = neighbor->parent;
                sibling = neighbor == parent->left ? parent->right : parent->left;
                AreaAllocatorNode **nodeRef = &m_root;
                if (parent->parent) {
                    if (parent == parent->parent->left)
                        nodeRef = &parent->parent->left;
                    else
                        nodeRef = &parent->parent->right;
                }
                sibling->parent = parent->parent;
                *nodeRef = sibling;
                parent->left = parent->right = 0;
                delete parent;
                delete neighbor;
                done = false;
            }
        }
    } // end while (!done)
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/text/qtext2dentity.cpp, line 298, as _ZN10Qt3DExtras20QText2DEntityPrivate21clearCurrentGlyphRunsEv
namespace Qt3DExtras {
inline void QText2DEntityPrivate::clearCurrentGlyphRuns()
{
    for (int i = 0; i < m_currentGlyphRuns.size(); i++)
        m_glyphCache->derefGlyphs(m_currentGlyphRuns[i]);
    m_currentGlyphRuns.clear();
}
}  // namespace Qt3DExtras
//  -----------------------------------------------------------------------

//  A Qt3DExtras::QText2DEntityPrivate that Python can take functions over in. Every Qt3DExtras::QText2DEntityPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DExtras_QText2DEntityPrivateCall0)(const void *, Qt3DCore::QScene *, int *);
typedef void (*CuteQt3DExtras_QText2DEntityPrivateCall1)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DExtras_QText2DEntityPrivateCall2)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DExtras_QText2DEntityPrivate : public Qt3DExtras::QText2DEntityPrivate {
public:
  using Qt3DExtras::QText2DEntityPrivate::QText2DEntityPrivate;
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

  //  void Qt3DExtras::QText2DEntityPrivate::setScene(Qt3DCore::QScene
  //      *scene)
  void setScene(Qt3DCore::QScene *scene) override {
    if (taken[0]) {
      int handled = 0;
      CuteQt3DExtras_QText2DEntityPrivateCall0 call = reinterpret_cast<CuteQt3DExtras_QText2DEntityPrivateCall0>(taken[0]);
      call(this, scene, &handled);
      if (handled) return;
    }
    Qt3DExtras::QText2DEntityPrivate::setScene(scene);
  }

  //  void Qt3DCore::QNodePrivate::update()
  void update() override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DExtras_QText2DEntityPrivateCall1 call = reinterpret_cast<CuteQt3DExtras_QText2DEntityPrivateCall1>(taken[1]);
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
      CuteQt3DExtras_QText2DEntityPrivateCall2 call = reinterpret_cast<CuteQt3DExtras_QText2DEntityPrivateCall2>(taken[2]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DExtras::QText2DEntityPrivate::~QText2DEntityPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras20QText2DEntityPrivateD1Ev(
    Qt3DExtras::QText2DEntityPrivate *self) {
  delete self;
}

//  QText2DEntity *Qt3DExtras::QText2DEntityPrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DExtras::QText2DEntity *ritual_ZN10Qt3DExtras20QText2DEntityPrivate6q_funcEv(
    Qt3DExtras::QText2DEntityPrivate *self) {
  return self->q_func();
}

//  const QText2DEntity *Qt3DExtras::QText2DEntityPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Qt3DExtras::QText2DEntity *ritual_ZNK10Qt3DExtras20QText2DEntityPrivate6q_funcEv(
    const Qt3DExtras::QText2DEntityPrivate *self) {
  return self->q_func();
}

//  void Qt3DExtras::QText2DEntityPrivate::setScene(Qt3DCore::QScene *scene)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras20QText2DEntityPrivate8setSceneEPN8Qt3DCore6QSceneE(
    Qt3DExtras::QText2DEntityPrivate *self,
    Qt3DCore::QScene *scene) {
  self->setScene(scene);
}

//  qreal Qt3DExtras::QText2DEntityPrivate::computeActualScale() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK10Qt3DExtras20QText2DEntityPrivate18computeActualScaleEv(
    const Qt3DExtras::QText2DEntityPrivate *self) {
  return self->computeActualScale();
}

//  a Python function taken by a CuteQt3DExtras_QText2DEntityPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DExtras_QText2DEntityPrivate(
    Qt3DExtras::QText2DEntityPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DExtras_QText2DEntityPrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qfont.h>
#include <QtGui/qcolor.h>
#include <QtCore/qstring.h>
#include <Qt3DExtras/6.12.0/Qt3DExtras/private/distancefieldtextrenderer_p.h>
#include <QtCore/qlist.h>

//  reads the data member QList<QGlyphRun>
//      Qt3DExtras::QText2DEntityPrivate::m_currentGlyphRuns
extern "C" Q_DECL_EXPORT
QList<QGlyphRun> *ritual_get_10Qt3DExtras20QText2DEntityPrivate18m_currentGlyphRuns(
    Qt3DExtras::QText2DEntityPrivate *self) {
  return &self->m_currentGlyphRuns;
}

//  writes the data member QList<QGlyphRun>
//      Qt3DExtras::QText2DEntityPrivate::m_currentGlyphRuns
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras20QText2DEntityPrivate18m_currentGlyphRuns(
    Qt3DExtras::QText2DEntityPrivate *self,
    const QList<QGlyphRun> *value) {
  self->m_currentGlyphRuns = *value;
}

//  reads the data member QDistanceFieldGlyphCache *
//      Qt3DExtras::QText2DEntityPrivate::m_glyphCache
extern "C" Q_DECL_EXPORT
Qt3DExtras::QDistanceFieldGlyphCache *ritual_get_10Qt3DExtras20QText2DEntityPrivate12m_glyphCache(
    Qt3DExtras::QText2DEntityPrivate *self) {
  return self->m_glyphCache;
}

//  writes the data member QDistanceFieldGlyphCache *
//      Qt3DExtras::QText2DEntityPrivate::m_glyphCache
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras20QText2DEntityPrivate12m_glyphCache(
    Qt3DExtras::QText2DEntityPrivate *self,
    Qt3DExtras::QDistanceFieldGlyphCache *value) {
  self->m_glyphCache = value;
}

//  reads the data member QFont Qt3DExtras::QText2DEntityPrivate::m_font
extern "C" Q_DECL_EXPORT
QFont *ritual_get_10Qt3DExtras20QText2DEntityPrivate6m_font(
    Qt3DExtras::QText2DEntityPrivate *self) {
  return &self->m_font;
}

//  writes the data member QFont Qt3DExtras::QText2DEntityPrivate::m_font
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras20QText2DEntityPrivate6m_font(
    Qt3DExtras::QText2DEntityPrivate *self,
    const QFont *value) {
  self->m_font = *value;
}

//  reads the data member QFont
//      Qt3DExtras::QText2DEntityPrivate::m_scaledFont
extern "C" Q_DECL_EXPORT
QFont *ritual_get_10Qt3DExtras20QText2DEntityPrivate12m_scaledFont(
    Qt3DExtras::QText2DEntityPrivate *self) {
  return &self->m_scaledFont;
}

//  writes the data member QFont
//      Qt3DExtras::QText2DEntityPrivate::m_scaledFont
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras20QText2DEntityPrivate12m_scaledFont(
    Qt3DExtras::QText2DEntityPrivate *self,
    const QFont *value) {
  self->m_scaledFont = *value;
}

//  reads the data member QColor Qt3DExtras::QText2DEntityPrivate::m_color
extern "C" Q_DECL_EXPORT
QColor *ritual_get_10Qt3DExtras20QText2DEntityPrivate7m_color(
    Qt3DExtras::QText2DEntityPrivate *self) {
  return &self->m_color;
}

//  writes the data member QColor Qt3DExtras::QText2DEntityPrivate::m_color
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras20QText2DEntityPrivate7m_color(
    Qt3DExtras::QText2DEntityPrivate *self,
    const QColor *value) {
  self->m_color = *value;
}

//  reads the data member QString Qt3DExtras::QText2DEntityPrivate::m_text
extern "C" Q_DECL_EXPORT
QString *ritual_get_10Qt3DExtras20QText2DEntityPrivate6m_text(
    Qt3DExtras::QText2DEntityPrivate *self) {
  return new QString(self->m_text);
}

//  writes the data member QString Qt3DExtras::QText2DEntityPrivate::m_text
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras20QText2DEntityPrivate6m_text(
    Qt3DExtras::QText2DEntityPrivate *self,
    const QString *value) {
  self->m_text = *value;
}

//  reads the data member float Qt3DExtras::QText2DEntityPrivate::m_width
extern "C" Q_DECL_EXPORT
float ritual_get_10Qt3DExtras20QText2DEntityPrivate7m_width(
    Qt3DExtras::QText2DEntityPrivate *self) {
  return self->m_width;
}

//  writes the data member float Qt3DExtras::QText2DEntityPrivate::m_width
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras20QText2DEntityPrivate7m_width(
    Qt3DExtras::QText2DEntityPrivate *self,
    float value) {
  self->m_width = value;
}

//  reads the data member float Qt3DExtras::QText2DEntityPrivate::m_height
extern "C" Q_DECL_EXPORT
float ritual_get_10Qt3DExtras20QText2DEntityPrivate8m_height(
    Qt3DExtras::QText2DEntityPrivate *self) {
  return self->m_height;
}

//  writes the data member float Qt3DExtras::QText2DEntityPrivate::m_height
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras20QText2DEntityPrivate8m_height(
    Qt3DExtras::QText2DEntityPrivate *self,
    float value) {
  self->m_height = value;
}

//  reads the data member Qt::Alignment
//      Qt3DExtras::QText2DEntityPrivate::m_alignment
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DExtras20QText2DEntityPrivate11m_alignment(
    Qt3DExtras::QText2DEntityPrivate *self) {
  return static_cast<int>(self->m_alignment.toInt());
}

//  writes the data member Qt::Alignment
//      Qt3DExtras::QText2DEntityPrivate::m_alignment
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras20QText2DEntityPrivate11m_alignment(
    Qt3DExtras::QText2DEntityPrivate *self,
    int value) {
  self->m_alignment = QFlags<Qt::AlignmentFlag>::fromInt(value);
}

//  reads the data member QList<DistanceFieldTextRenderer *>
//      Qt3DExtras::QText2DEntityPrivate::m_renderers
extern "C" Q_DECL_EXPORT
QList<Qt3DExtras::DistanceFieldTextRenderer *> *ritual_get_10Qt3DExtras20QText2DEntityPrivate11m_renderers(
    Qt3DExtras::QText2DEntityPrivate *self) {
  return &self->m_renderers;
}

//  writes the data member QList<DistanceFieldTextRenderer *>
//      Qt3DExtras::QText2DEntityPrivate::m_renderers
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras20QText2DEntityPrivate11m_renderers(
    Qt3DExtras::QText2DEntityPrivate *self,
    const QList<Qt3DExtras::DistanceFieldTextRenderer *> *value) {
  self->m_renderers = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void Qt3DExtras::QText2DEntityPrivate::clearCurrentGlyphRuns()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras20QText2DEntityPrivate21clearCurrentGlyphRunsEv(
    Qt3DExtras::QText2DEntityPrivate *self) {
  self->clearCurrentGlyphRuns();
}
