//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DExtras/6.12.0/Qt3DExtras/private/qtextureatlas_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-26: moc's output for
//  'Qt3DExtras::QTextureAtlas' is pasted in, cut from what the moc of Qt
//  6.12.0 writes for its header: Qt's library keeps it to itself; added are
//  2 rituals that lean on what moc writes for a class of the part Qt keeps
//  to itself, whose ritual file carries moc's output, drafted by a copy of
//  the generator that lets those names through. A copy of a meta-object is a
//  second one: 'qobject_cast' between it and Qt's own does not match. Kept
//  as it is when the generator runs again.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <Qt3DExtras/Qt3DExtras>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DExtras/6.12.0/Qt3DExtras/private/qtextureatlas_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qrect.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qmetatype.h>
#include <QtCore/qtmochelpers.h>
#include <memory>
#include <QtCore/qxptype_traits.h>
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
//    NOASSERTION
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/extras/text/areaallocator.cpp, line 18, as local:areaallocator.cpp:SplitType
namespace Qt3DExtras {
enum SplitType
{
    VerticalSplit,
    HorizontalSplit
};
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/text/areaallocator.cpp, line 24, as local:areaallocator.cpp:maxMargin
namespace Qt3DExtras {
static const int maxMargin = 2;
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

//  from Qt3DExtras__Qt3DExtras_QTextureAtlas.cpp, line 1, as moc:Qt3DExtras::QTextureAtlas
#ifndef Q_CONSTINIT
#define Q_CONSTINIT
#endif
QT_WARNING_PUSH
QT_WARNING_DISABLE_DEPRECATED
namespace {
struct qt_meta_tag_ZN10Qt3DExtras13QTextureAtlasE_t {};
} // unnamed namespace

template <> constexpr inline auto Qt3DExtras::QTextureAtlas::qt_create_metaobjectdata<qt_meta_tag_ZN10Qt3DExtras13QTextureAtlasE_t>()
{
    namespace QMC = QtMocConstants;
    QtMocHelpers::StringRefStorage qt_stringData {
        "Qt3DExtras::QTextureAtlas"
    };

    QtMocHelpers::UintData qt_methods {
    };
    QtMocHelpers::UintData qt_properties {
    };
    QtMocHelpers::UintData qt_enums {
    };
    return QtMocHelpers::metaObjectData<QTextureAtlas, qt_meta_tag_ZN10Qt3DExtras13QTextureAtlasE_t>(QMC::MetaObjectFlag{}, qt_stringData,
            qt_methods, qt_properties, qt_enums);
}
Q_CONSTINIT const QMetaObject Qt3DExtras::QTextureAtlas::staticMetaObject = { {
    QMetaObject::SuperData::link<Qt3DRender::QAbstractTexture::staticMetaObject>(),
    qt_staticMetaObjectStaticContent<qt_meta_tag_ZN10Qt3DExtras13QTextureAtlasE_t>.stringdata,
    qt_staticMetaObjectStaticContent<qt_meta_tag_ZN10Qt3DExtras13QTextureAtlasE_t>.data,
    qt_static_metacall,
    nullptr,
    qt_staticMetaObjectRelocatingContent<qt_meta_tag_ZN10Qt3DExtras13QTextureAtlasE_t>.metaTypes,
    nullptr
} };

void Qt3DExtras::QTextureAtlas::qt_static_metacall(QObject *_o, QMetaObject::Call _c, int _id, void **_a)
{
    auto *_t = static_cast<QTextureAtlas *>(_o);
    (void)_t;
    (void)_c;
    (void)_id;
    (void)_a;
}

const QMetaObject *Qt3DExtras::QTextureAtlas::metaObject() const
{
    return QObject::d_ptr->metaObject ? QObject::d_ptr->dynamicMetaObject() : &staticMetaObject;
}

void *Qt3DExtras::QTextureAtlas::qt_metacast(const char *_clname)
{
    if (!_clname) return nullptr;
    if (!strcmp(_clname, qt_staticMetaObjectStaticContent<qt_meta_tag_ZN10Qt3DExtras13QTextureAtlasE_t>.strings))
        return static_cast<void*>(this);
    return Qt3DRender::QAbstractTexture::qt_metacast(_clname);
}

int Qt3DExtras::QTextureAtlas::qt_metacall(QMetaObject::Call _c, int _id, void **_a)
{
    _id = Qt3DRender::QAbstractTexture::qt_metacall(_c, _id, _a);
    return _id;
}
QT_WARNING_POP

//  from ../qt3d/src/extras/text/qtextureatlas.cpp, line 85, as _ZN10Qt3DExtras20QTextureAtlasPrivateC1Ev
namespace Qt3DExtras {
using namespace Qt3DCore;
inline QTextureAtlasPrivate::QTextureAtlasPrivate()
    : Qt3DRender::QAbstractTexturePrivate()
{
    m_target = Qt3DRender::QAbstractTexture::TargetAutomatic;
    m_format = Qt3DRender::QAbstractTexture::RGBA8_UNorm;
    m_width = 256;
    m_height = 256;
    m_depth = 1;
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/text/areaallocator.cpp, line 71, as _ZN10Qt3DExtras13AreaAllocator8allocateERK5QSize
namespace Qt3DExtras {
inline QRect AreaAllocator::allocate(const QSize &size)
{
    QPoint point;
    bool result = allocateInNode(size, point, QRect(QPoint(0, 0), m_size), m_root);
    return result ? QRect(point, size) : QRect();
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/text/areaallocator.cpp, line 61, as _ZN10Qt3DExtras13AreaAllocatorC1ERK5QSize
namespace Qt3DExtras {
inline AreaAllocator::AreaAllocator(const QSize &size) : m_size(size)
{
    m_root = new AreaAllocatorNode(0);
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/text/areaallocator.cpp, line 66, as _ZN10Qt3DExtras13AreaAllocatorD1Ev
namespace Qt3DExtras {
inline AreaAllocator::~AreaAllocator()
{
    delete m_root;
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/text/qtextureatlas.cpp, line 26, as _ZN10Qt3DExtras17QTextureAtlasData8addImageERKNS_12AtlasTextureERK6QImage
namespace Qt3DExtras {
using namespace Qt3DCore;
inline void QTextureAtlasData::addImage(const AtlasTexture &texture, const QImage &image)
{
    QMutexLocker lock(&m_mutex);

    Update update;
    update.textureInfo = texture;
    update.image = image;
    m_updates << update;
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/text/qtextureatlas.cpp, line 16, as _ZN10Qt3DExtras17QTextureAtlasDataC1EiiN6QImage6FormatE
namespace Qt3DExtras {
using namespace Qt3DCore;
inline QTextureAtlasData::QTextureAtlasData(int w, int h, QImage::Format fmt)
    : m_image(w, h, fmt)
{
    m_image.fill(0);
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/text/qtextureatlas.cpp, line 22, as _ZN10Qt3DExtras17QTextureAtlasDataD1Ev
namespace Qt3DExtras {
using namespace Qt3DCore;
inline QTextureAtlasData::~QTextureAtlasData()
{
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/text/qtextureatlas.cpp, line 99, as _ZN10Qt3DExtras22QTextureAtlasGeneratorC1EPKNS_20QTextureAtlasPrivateE
namespace Qt3DExtras {
using namespace Qt3DCore;
inline QTextureAtlasGenerator::QTextureAtlasGenerator(const QTextureAtlasPrivate *texAtlas)
    : m_data(texAtlas->m_data)
    , m_format(texAtlas->m_format)
    , m_pixelFormat(texAtlas->m_pixelFormat)
    , m_generation(texAtlas->m_currGen)
    , m_atlasId(texAtlas->m_id)
{
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/text/qtextureatlas.cpp, line 108, as _ZN10Qt3DExtras22QTextureAtlasGeneratorD1Ev
namespace Qt3DExtras {
using namespace Qt3DCore;
inline QTextureAtlasGenerator::~QTextureAtlasGenerator()
{
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/text/areaallocator.cpp, line 78, as _ZN10Qt3DExtras13AreaAllocator10deallocateERK5QRect
namespace Qt3DExtras {
inline bool AreaAllocator::deallocate(const QRect &rect)
{
    return deallocateInNode(rect.topLeft(), m_root);
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/text/qtextureatlas.cpp, line 95, as _ZN10Qt3DExtras20QTextureAtlasPrivateD1Ev
namespace Qt3DExtras {
using namespace Qt3DCore;
inline QTextureAtlasPrivate::~QTextureAtlasPrivate()
{
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/text/areaallocator.cpp, line 83, as _ZN10Qt3DExtras13AreaAllocator14allocateInNodeERK5QSizeR6QPointRK5QRectPNS_17AreaAllocatorNodeE
namespace Qt3DExtras {
inline bool AreaAllocator::allocateInNode(const QSize &size, QPoint &result, const QRect &currentRect, AreaAllocatorNode *node)
{
    if (size.width() > currentRect.width() || size.height() > currentRect.height())
        return false;

    if (node->isLeaf()) {
        if (node->isOccupied)
            return false;
        if (size.width() + maxMargin >= currentRect.width() && size.height() + maxMargin >= currentRect.height()) {
            //Snug fit, occupy entire rectangle.
            node->isOccupied = true;
            result = currentRect.topLeft();
            return true;
        }
        // TODO: Reuse nodes.
        // Split node.
        node->left = new AreaAllocatorNode(node);
        node->right = new AreaAllocatorNode(node);
        QRect splitRect = currentRect;
        if ((currentRect.width() - size.width()) * currentRect.height() < (currentRect.height() - size.height()) * currentRect.width()) {
            node->splitType = HorizontalSplit;
            node->split = currentRect.top() + size.height();
            splitRect.setHeight(size.height());
        } else {
            node->splitType = VerticalSplit;
            node->split = currentRect.left() + size.width();
            splitRect.setWidth(size.width());
        }
        return allocateInNode(size, result, splitRect, node->left);
    } else {
        // TODO: avoid unnecessary recursion.
        //  has been split.
        QRect leftRect = currentRect;
        QRect rightRect = currentRect;
        if (node->splitType == HorizontalSplit) {
            leftRect.setHeight(node->split - leftRect.top());
            rightRect.setTop(node->split);
        } else {
            leftRect.setWidth(node->split - leftRect.left());
            rightRect.setLeft(node->split);
        }
        if (allocateInNode(size, result, leftRect, node->left))
            return true;
        if (allocateInNode(size, result, rightRect, node->right))
            return true;
        return false;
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

//  from ../qt3d/src/extras/text/qtextureatlas.cpp, line 150, as _ZN10Qt3DExtras13QTextureAtlasC1EPN8Qt3DCore5QNodeE
namespace Qt3DExtras {
using namespace Qt3DCore;
inline QTextureAtlas::QTextureAtlas(Qt3DCore::QNode *parent)
    : QAbstractTexture(*new QTextureAtlasPrivate(), parent)
{
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/text/qtextureatlas.cpp, line 167, as _ZN10Qt3DExtras13QTextureAtlasD1Ev
namespace Qt3DExtras {
using namespace Qt3DCore;
inline QTextureAtlas::~QTextureAtlas()
{
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/text/qtextureatlas.cpp, line 155, as _ZNK10Qt3DExtras13QTextureAtlas11pixelFormatEv
namespace Qt3DExtras {
using namespace Qt3DCore;
inline QOpenGLTexture::PixelFormat QTextureAtlas::pixelFormat() const
{
    Q_D(const QTextureAtlas);
    return d->m_pixelFormat;
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/text/qtextureatlas.cpp, line 161, as _ZN10Qt3DExtras13QTextureAtlas14setPixelFormatEN14QOpenGLTexture11PixelFormatE
namespace Qt3DExtras {
using namespace Qt3DCore;
inline void QTextureAtlas::setPixelFormat(QOpenGLTexture::PixelFormat fmt)
{
    Q_D(QTextureAtlas);
    d->m_pixelFormat = fmt;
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

//  from ../qt3d/src/extras/text/qtextureatlas.cpp, line 221, as _ZNK10Qt3DExtras13QTextureAtlas8hasImageEi
namespace Qt3DExtras {
using namespace Qt3DCore;
inline bool QTextureAtlas::hasImage(TextureId id) const
{
    Q_D(const QTextureAtlas);
    return d->m_textures.contains(id);
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/text/qtextureatlas.cpp, line 233, as _ZNK10Qt3DExtras13QTextureAtlas13imagePositionEi
namespace Qt3DExtras {
using namespace Qt3DCore;
inline QRect QTextureAtlas::imagePosition(TextureId id) const
{
    Q_D(const QTextureAtlas);
    const auto it = d->m_textures.find(id);
    return (it != d->m_textures.cend()) ? it->position : QRect();
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/text/qtextureatlas.cpp, line 240, as _ZNK10Qt3DExtras13QTextureAtlas14imageTexCoordsEi
namespace Qt3DExtras {
using namespace Qt3DCore;
inline QRectF QTextureAtlas::imageTexCoords(TextureId id) const
{
    Q_D(const QTextureAtlas);
    const auto it = d->m_textures.find(id);
    if (it != d->m_textures.cend()) {
        const float w = d->m_data->width();
        const float h = d->m_data->height();
        return QRectF(static_cast<float>(it->position.x()) / w,
                      static_cast<float>(it->position.y()) / h,
                      static_cast<float>(it->position.width()) / w,
                      static_cast<float>(it->position.height()) / h);
    }
    return QRectF();
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/text/qtextureatlas.cpp, line 255, as _ZNK10Qt3DExtras13QTextureAtlas12imagePaddingEi
namespace Qt3DExtras {
using namespace Qt3DCore;
inline int QTextureAtlas::imagePadding(TextureId id) const
{
    Q_D(const QTextureAtlas);
    const auto it = d->m_textures.find(id);
    return (it != d->m_textures.cend()) ? it->padding : -1;
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/text/qtextureatlas.cpp, line 112, as _ZN10Qt3DExtras22QTextureAtlasGeneratorclEv
namespace Qt3DExtras {
using namespace Qt3DCore;
inline Qt3DRender::QTextureDataPtr QTextureAtlasGenerator::operator()()
{
    Qt3DRender::QTextureImageDataPtr texImage = Qt3DRender::QTextureImageDataPtr::create();
    texImage->setTarget(QOpenGLTexture::Target2D);
    texImage->setWidth(m_data->width());
    texImage->setHeight(m_data->height());
    texImage->setDepth(1);
    texImage->setFaces(1);
    texImage->setLayers(1);
    texImage->setMipLevels(1);
    texImage->setFormat(static_cast<QOpenGLTexture::TextureFormat>(m_format));
    texImage->setPixelFormat(m_pixelFormat);
    texImage->setPixelType(QOpenGLTexture::UInt8);

    const QByteArray bytes = m_data->createUpdatedImageData();
    texImage->setData(bytes, 1);

    Qt3DRender::QTextureDataPtr generatedData = Qt3DRender::QTextureDataPtr::create();
    generatedData->setTarget(Qt3DRender::QAbstractTexture::Target2D);
    generatedData->setFormat(m_format);
    generatedData->setWidth(m_data->width());
    generatedData->setHeight(m_data->height());
    generatedData->setDepth(1);
    generatedData->setLayers(1);
    generatedData->addImageData(texImage);

    return generatedData;
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/text/qtextureatlas.cpp, line 141, as _ZNK10Qt3DExtras22QTextureAtlasGeneratoreqERKN10Qt3DRender17QTextureGeneratorE
namespace Qt3DExtras {
using namespace Qt3DCore;
inline bool QTextureAtlasGenerator::operator==(const QTextureGenerator &other) const
{
    const QTextureAtlasGenerator *otherFunctor = Qt3DCore::functor_cast<QTextureAtlasGenerator>(&other);
    return (otherFunctor != nullptr
            && otherFunctor->m_data == m_data
            && otherFunctor->m_atlasId == m_atlasId
            && otherFunctor->m_generation == m_generation);
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/text/qtextureatlas.cpp, line 36, as _ZN10Qt3DExtras17QTextureAtlasData22createUpdatedImageDataEv
namespace Qt3DExtras {
using namespace Qt3DCore;
inline QByteArray QTextureAtlasData::createUpdatedImageData()
{
    m_mutex.lock();
    const QList<Update> updates = std::move(m_updates);
    m_mutex.unlock();

    // copy sub-images into the actual texture image
    for (const Update &update : updates) {
        const QImage &image = update.image;

        const int padding = update.textureInfo.padding;
        const QRect imgRect = update.textureInfo.position;
        const QRect alloc = imgRect.adjusted(-padding, -padding, padding, padding);

        // bytes per pixel
        if (image.depth() != m_image.depth()) {
            qWarning() << "[QTextureAtlas] Image depth does not match. Original =" << m_image.depth() << ", Sub-Image =" << image.depth();
            continue;
        }
        int bpp = image.depth() / 8;

        // copy image contents into texture image
        // use image border pixels to fill the padding region
        for (int y = alloc.top(); y <= alloc.bottom(); y++) {
            uchar *dstLine = m_image.scanLine(y);

            uchar *dstPadL = &dstLine[bpp * alloc.left()];
            uchar *dstPadR = &dstLine[bpp * imgRect.right()];
            uchar *dstImg  = &dstLine[bpp * imgRect.left()];

            // do padding with 0 in the upper/lower padding parts around the actual image
            if (y < imgRect.top() || y > imgRect.bottom()) {
                memset(dstPadL, 0, bpp * (imgRect.width() + 2 * padding));
                continue;
            }

            // copy left and right padding pixels
            memset(dstPadL, 0, bpp * padding);
            memset(dstPadR, 0, bpp * padding);

            // copy image scanline
            const int ySrc = qBound(0, y - imgRect.top(), image.height()-1);
            memcpy(dstImg, image.scanLine(ySrc), bpp * imgRect.width());
        }
    }

    return QByteArray(reinterpret_cast<const char*>(m_image.constBits()), m_image.sizeInBytes());
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/text/qtextureatlas.cpp, line 171, as _ZN10Qt3DExtras13QTextureAtlas8addImageERK6QImagei
namespace Qt3DExtras {
using namespace Qt3DCore;
inline QTextureAtlas::TextureId QTextureAtlas::addImage(const QImage &image, int padding)
{
    Q_D(QTextureAtlas);

    // lazily create image and allocator to allow setWidth/setHeight after object construction
    if (!d->m_allocator) {
        Q_ASSERT(d->m_data.isNull());

        d->m_allocator.reset(new AreaAllocator(QSize(width(), height())));
        d->m_data = QTextureAtlasDataPtr::create(width(), height(), image.format());
    }

    const QSize allocSz = image.size() + QSize(2 * padding, 2 * padding);

    // try to allocate space within image space
    const QRect alloc = d->m_allocator->allocate(allocSz);
    if (alloc.isEmpty())
        return InvalidTexture;

    const QRect imgRect = alloc.adjusted(padding, padding, -padding, -padding);
    AtlasTexture tex;
    tex.position = imgRect;
    tex.padding = padding;

    // store texture
    TextureId id = d->m_currId++;
    d->m_textures[id] = tex;
    d->m_data->addImage(tex, image);

    // update data functor
    d->m_currGen++;
    d->setDataFunctor(QTextureAtlasGeneratorPtr::create(d));

    return id;
}
}  // namespace Qt3DExtras
//  -----------------------------------------------------------------------

//  A Qt3DExtras::QTextureAtlas that Python can take functions over in. Every Qt3DExtras::QTextureAtlas
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DExtras_QTextureAtlasCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DExtras_QTextureAtlasCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DExtras_QTextureAtlasCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DExtras_QTextureAtlasCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DExtras_QTextureAtlasCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DExtras_QTextureAtlasCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DExtras_QTextureAtlasCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQt3DExtras_QTextureAtlas : public Qt3DExtras::QTextureAtlas {
public:
  using Qt3DExtras::QTextureAtlas::QTextureAtlas;
  void *taken[7] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[0]) {
      int handled = 0;
      CuteQt3DExtras_QTextureAtlasCall0 call = reinterpret_cast<CuteQt3DExtras_QTextureAtlasCall0>(taken[0]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DExtras_QTextureAtlasCall1 call = reinterpret_cast<CuteQt3DExtras_QTextureAtlasCall1>(taken[1]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQt3DExtras_QTextureAtlasCall2 call = reinterpret_cast<CuteQt3DExtras_QTextureAtlasCall2>(taken[2]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQt3DExtras_QTextureAtlasCall3 call = reinterpret_cast<CuteQt3DExtras_QTextureAtlasCall3>(taken[3]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQt3DExtras_QTextureAtlasCall4 call = reinterpret_cast<CuteQt3DExtras_QTextureAtlasCall4>(taken[4]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[5]) {
      int handled = 0;
      CuteQt3DExtras_QTextureAtlasCall5 call = reinterpret_cast<CuteQt3DExtras_QTextureAtlasCall5>(taken[5]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int handled = 0;
      CuteQt3DExtras_QTextureAtlasCall6 call = reinterpret_cast<CuteQt3DExtras_QTextureAtlasCall6>(taken[6]);
      call(this, &signal, &handled);
      if (handled) return;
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
    return cuteClassMeta ? cuteClassMeta : Qt3DExtras::QTextureAtlas::metaObject();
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
    return Qt3DExtras::QTextureAtlas::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *Qt3DExtras::QTextureAtlas::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK10Qt3DExtras13QTextureAtlas10metaObjectEv(
    const Qt3DExtras::QTextureAtlas *self) {
  return self->metaObject();
}

//  void *Qt3DExtras::QTextureAtlas::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN10Qt3DExtras13QTextureAtlas11qt_metacastEPKc(
    Qt3DExtras::QTextureAtlas *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int Qt3DExtras::QTextureAtlas::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN10Qt3DExtras13QTextureAtlas11qt_metacallEN11QMetaObject4CallEiPPv(
    Qt3DExtras::QTextureAtlas *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString Qt3DExtras::QTextureAtlas::tr(const char *s, const char *c, int
//      n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN10Qt3DExtras13QTextureAtlas2trEPKcS2_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(Qt3DExtras::QTextureAtlas::tr(s, c, n));
}

//  Qt3DExtras::QTextureAtlas::QTextureAtlas(Qt3DCore::QNode *parent)
extern "C" Q_DECL_EXPORT
Qt3DExtras::QTextureAtlas *ritual_ZN10Qt3DExtras13QTextureAtlasC1EPN8Qt3DCore5QNodeE(
    Qt3DCore::QNode *parent) {
  return new CuteQt3DExtras_QTextureAtlas(parent);
}

//  Qt3DExtras::QTextureAtlas::~QTextureAtlas()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras13QTextureAtlasD1Ev(
    Qt3DExtras::QTextureAtlas *self) {
  delete self;
}

//  QOpenGLTexture::PixelFormat Qt3DExtras::QTextureAtlas::pixelFormat()
//      const
extern "C" Q_DECL_EXPORT
QOpenGLTexture::PixelFormat ritual_ZNK10Qt3DExtras13QTextureAtlas11pixelFormatEv(
    const Qt3DExtras::QTextureAtlas *self) {
  return self->pixelFormat();
}

//  void
//      Qt3DExtras::QTextureAtlas::setPixelFormat(QOpenGLTexture::PixelFormat
//      fmt)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras13QTextureAtlas14setPixelFormatEN14QOpenGLTexture11PixelFormatE(
    Qt3DExtras::QTextureAtlas *self,
    QOpenGLTexture::PixelFormat fmt) {
  self->setPixelFormat(fmt);
}

//  void Qt3DExtras::QTextureAtlas::removeImage(TextureId id)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras13QTextureAtlas11removeImageEi(
    Qt3DExtras::QTextureAtlas *self,
    Qt3DExtras::QTextureAtlas::TextureId id) {
  self->removeImage(id);
}

//  qsizetype Qt3DExtras::QTextureAtlas::imageCount() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK10Qt3DExtras13QTextureAtlas10imageCountEv(
    const Qt3DExtras::QTextureAtlas *self) {
  return self->imageCount();
}

//  bool Qt3DExtras::QTextureAtlas::hasImage(TextureId id) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10Qt3DExtras13QTextureAtlas8hasImageEi(
    const Qt3DExtras::QTextureAtlas *self,
    Qt3DExtras::QTextureAtlas::TextureId id) {
  return self->hasImage(id);
}

//  QRect Qt3DExtras::QTextureAtlas::imagePosition(TextureId id) const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK10Qt3DExtras13QTextureAtlas13imagePositionEi(
    const Qt3DExtras::QTextureAtlas *self,
    Qt3DExtras::QTextureAtlas::TextureId id) {
  return new QRect(self->imagePosition(id));
}

//  QRectF Qt3DExtras::QTextureAtlas::imageTexCoords(TextureId id) const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK10Qt3DExtras13QTextureAtlas14imageTexCoordsEi(
    const Qt3DExtras::QTextureAtlas *self,
    Qt3DExtras::QTextureAtlas::TextureId id) {
  return new QRectF(self->imageTexCoords(id));
}

//  int Qt3DExtras::QTextureAtlas::imagePadding(TextureId id) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10Qt3DExtras13QTextureAtlas12imagePaddingEi(
    const Qt3DExtras::QTextureAtlas *self,
    Qt3DExtras::QTextureAtlas::TextureId id) {
  return self->imagePadding(id);
}

//  QTextureAtlasPrivate *Qt3DExtras::QTextureAtlas::d_func()
extern "C" Q_DECL_EXPORT
Qt3DExtras::QTextureAtlasPrivate *ritual_ZN10Qt3DExtras13QTextureAtlas6d_funcEv(
    Qt3DExtras::QTextureAtlas *self) {
  return self->d_func();
}

//  const QTextureAtlasPrivate *Qt3DExtras::QTextureAtlas::d_func() const
extern "C" Q_DECL_EXPORT
const Qt3DExtras::QTextureAtlasPrivate *ritual_ZNK10Qt3DExtras13QTextureAtlas6d_funcEv(
    const Qt3DExtras::QTextureAtlas *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQt3DExtras_QTextureAtlas, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DExtras_QTextureAtlas(
    Qt3DExtras::QTextureAtlas *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DExtras_QTextureAtlas *>(self)->take(key, call);
}

//  the method list moc wrote for Qt3DExtras::QTextureAtlas, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_Qt3DExtras_QTextureAtlas() {
  return &Qt3DExtras::QTextureAtlas::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtGui/qimage.h>

//  TextureId Qt3DExtras::QTextureAtlas::addImage(const QImage &image, int
//      padding)
extern "C" Q_DECL_EXPORT
Qt3DExtras::QTextureAtlas::TextureId ritual_ZN10Qt3DExtras13QTextureAtlas8addImageERK6QImagei(
    Qt3DExtras::QTextureAtlas *self,
    const QImage *image,
    int padding) {
  return self->addImage(*image, padding);
}
