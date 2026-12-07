//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DExtras/6.12.0/Qt3DExtras/private/qdistancefieldglyphcache_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <Qt3DExtras/Qt3DExtras>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DExtras/private/qdistancefieldglyphcache_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qrawfont.h>
#include <QtCore/qstring.h>
#include <QtCore/QList>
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
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/extras/text/qdistancefieldglyphcache.cpp, line 20, as local:qdistancefieldglyphcache.cpp:DEFAULT_IMAGE_PADDING
#define DEFAULT_IMAGE_PADDING 1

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

//  from ../qt3d/src/extras/text/qdistancefieldglyphcache.cpp, line 268, as _ZN10Qt3DExtras24QDistanceFieldGlyphCacheC1Ev
namespace Qt3DExtras {
using namespace Qt3DCore;
inline QDistanceFieldGlyphCache::QDistanceFieldGlyphCache()
    : m_rootNode(nullptr)
{
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/text/qdistancefieldglyphcache.cpp, line 273, as _ZN10Qt3DExtras24QDistanceFieldGlyphCacheD1Ev
namespace Qt3DExtras {
using namespace Qt3DCore;
inline QDistanceFieldGlyphCache::~QDistanceFieldGlyphCache()
{
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/text/qdistancefieldglyphcache.cpp, line 277, as _ZN10Qt3DExtras24QDistanceFieldGlyphCache11setRootNodeEPN8Qt3DCore5QNodeE
namespace Qt3DExtras {
using namespace Qt3DCore;
inline void QDistanceFieldGlyphCache::setRootNode(QNode *rootNode)
{
    m_rootNode = rootNode;
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/text/qdistancefieldglyphcache.cpp, line 282, as _ZNK10Qt3DExtras24QDistanceFieldGlyphCache8rootNodeEv
namespace Qt3DExtras {
using namespace Qt3DCore;
inline QNode *QDistanceFieldGlyphCache::rootNode() const
{
    return m_rootNode;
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

//  from ../qt3d/src/extras/text/qdistancefieldglyphcache.cpp, line 287, as _ZN10Qt3DExtras24QDistanceFieldGlyphCache21doubleGlyphResolutionERK8QRawFont
namespace Qt3DExtras {
using namespace Qt3DCore;
inline bool QDistanceFieldGlyphCache::doubleGlyphResolution(const QRawFont &font)
{
    return getOrCreateDistanceFieldFont(font)->doubleGlyphResolution();
}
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

//  from ../qt3d/src/extras/text/qdistancefieldglyphcache.cpp, line 336, as _ZN10Qt3DExtras24QDistanceFieldGlyphCache10derefGlyphERK8QRawFontj
namespace Qt3DExtras {
using namespace Qt3DCore;
inline void QDistanceFieldGlyphCache::derefGlyph(const QRawFont &font, quint32 glyph)
{
    getOrCreateDistanceFieldFont(font)->derefGlyph(glyph);
}
}  // namespace Qt3DExtras
//  -----------------------------------------------------------------------

//  Qt3DExtras::QDistanceFieldGlyphCache::QDistanceFieldGlyphCache()
extern "C" Q_DECL_EXPORT
Qt3DExtras::QDistanceFieldGlyphCache *ritual_ZN10Qt3DExtras24QDistanceFieldGlyphCacheC1Ev() {
  return new Qt3DExtras::QDistanceFieldGlyphCache();
}

//  Qt3DExtras::QDistanceFieldGlyphCache::~QDistanceFieldGlyphCache()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras24QDistanceFieldGlyphCacheD1Ev(
    Qt3DExtras::QDistanceFieldGlyphCache *self) {
  delete self;
}

//  void Qt3DExtras::QDistanceFieldGlyphCache::setRootNode(Qt3DCore::QNode
//      *rootNode)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras24QDistanceFieldGlyphCache11setRootNodeEPN8Qt3DCore5QNodeE(
    Qt3DExtras::QDistanceFieldGlyphCache *self,
    Qt3DCore::QNode *rootNode) {
  self->setRootNode(rootNode);
}

//  Qt3DCore::QNode *Qt3DExtras::QDistanceFieldGlyphCache::rootNode() const
extern "C" Q_DECL_EXPORT
Qt3DCore::QNode *ritual_ZNK10Qt3DExtras24QDistanceFieldGlyphCache8rootNodeEv(
    const Qt3DExtras::QDistanceFieldGlyphCache *self) {
  return self->rootNode();
}

//  QString Qt3DExtras::QDistanceFieldGlyphCache::fontKey(const QRawFont
//      &font)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN10Qt3DExtras24QDistanceFieldGlyphCache7fontKeyERK8QRawFont(
    const QRawFont *font) {
  return new QString(Qt3DExtras::QDistanceFieldGlyphCache::fontKey(*font));
}

//  a QList<Qt3DExtras::QDistanceFieldGlyphCache::Glyph> a ritual of
//      Qt3DExtras::QDistanceFieldGlyphCache gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DExtras_QDistanceFieldGlyphCache__QList_Qt3DExtras_QDistanceFieldGlyphCache_Glyph(
    QList<Qt3DExtras::QDistanceFieldGlyphCache::Glyph> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DExtras::QDistanceFieldGlyphCache::QDistanceFieldGlyphCache(const
//      Qt3DExtras::QDistanceFieldGlyphCache &other)
extern "C" Q_DECL_EXPORT
Qt3DExtras::QDistanceFieldGlyphCache *ritual_ZN10Qt3DExtras24QDistanceFieldGlyphCacheC1ERKS0_(
    const Qt3DExtras::QDistanceFieldGlyphCache *other) {
  return new Qt3DExtras::QDistanceFieldGlyphCache(*other);
}

//  reads the data member Qt3DCore::QNode *
//      Qt3DExtras::QDistanceFieldGlyphCache::m_rootNode
extern "C" Q_DECL_EXPORT
Qt3DCore::QNode *ritual_get_10Qt3DExtras24QDistanceFieldGlyphCache10m_rootNode(
    Qt3DExtras::QDistanceFieldGlyphCache *self) {
  return self->m_rootNode;
}

//  writes the data member Qt3DCore::QNode *
//      Qt3DExtras::QDistanceFieldGlyphCache::m_rootNode
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras24QDistanceFieldGlyphCache10m_rootNode(
    Qt3DExtras::QDistanceFieldGlyphCache *self,
    Qt3DCore::QNode *value) {
  self->m_rootNode = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  bool Qt3DExtras::QDistanceFieldGlyphCache::doubleGlyphResolution(const
//      QRawFont &font)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10Qt3DExtras24QDistanceFieldGlyphCache21doubleGlyphResolutionERK8QRawFont(
    Qt3DExtras::QDistanceFieldGlyphCache *self,
    const QRawFont *font) {
  return self->doubleGlyphResolution(*font);
}

//  void Qt3DExtras::QDistanceFieldGlyphCache::derefGlyphs(const QGlyphRun
//      &run)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras24QDistanceFieldGlyphCache11derefGlyphsERK9QGlyphRun(
    Qt3DExtras::QDistanceFieldGlyphCache *self,
    const QGlyphRun *run) {
  self->derefGlyphs(*run);
}

//  void Qt3DExtras::QDistanceFieldGlyphCache::derefGlyph(const QRawFont
//      &font, quint32 glyph)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras24QDistanceFieldGlyphCache10derefGlyphERK8QRawFontj(
    Qt3DExtras::QDistanceFieldGlyphCache *self,
    const QRawFont *font,
    quint32 glyph) {
  self->derefGlyph(*font, glyph);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DExtras::QDistanceFieldGlyphCache, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DExtras_QDistanceFieldGlyphCache() {
  return new QMetaType(QMetaType::fromType<Qt3DExtras::QDistanceFieldGlyphCache>());
}
