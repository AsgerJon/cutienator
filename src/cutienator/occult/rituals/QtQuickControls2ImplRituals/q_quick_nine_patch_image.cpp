//  Written by dev_tooling.RitualGenerator from the records of QtQuickControl
//  s2Impl/6.12.0/QtQuickControls2Impl/private/qquickninepatchimage_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuickControls2Impl/6.12.0/QtQuickControls2Impl/private/qtquickcontrols2implglobal_p.h>
#include <QtQuickControls2Impl/QtQuickControls2Impl>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickControls2Impl/6.12.0/QtQuickControls2Impl/private/qquickninepatchimage_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickControls2Impl/private/qquickninepatchimage_p.h>
#include <QtCore/qfileinfo.h>
#include <QtQuick/qsggeometry.h>
#include <QtQuick/qsgtexturematerial.h>
#include <QtQuick/private/qsgnode_p.h>
#include <QtQuick/private/qquickimage_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quickcontrolsimpl/qquickninepatchimage.cpp, line 15, as local:qquickninepatchimage.cpp:QQuickNinePatchData
struct QQuickNinePatchData
{
    QList<qreal> coordsForSize(qreal count) const;

    inline bool isNull() const { return data.isEmpty(); }
    inline int count() const { return data.size(); }
    inline qreal at(int index) const { return data.at(index); }
    inline qreal size() const { return data.last(); }

    void fill(const QList<qreal> &coords, qreal count);
    void clear();

private:
    bool inverted = false;
    QList<qreal> data;
};

//  from ../qtdeclarative/src/quickcontrolsimpl/qquickninepatchimage.cpp, line 32, as local:qquickninepatchimage.cpp:QQuickNinePatchData::coordsForSize
inline QList<qreal> QQuickNinePatchData::coordsForSize(qreal size) const
{
    // n = number of stretchable sections
    // We have to compensate when adding 0 and/or
    // the source image width to the divs vector.
    const int l = data.size();
    const int n = (inverted ? l - 1 : l) / 2;
    const qreal stretch = (size - data.last()) / n;

    QList<qreal> coords;
    coords.reserve(l);
    coords.append(0);

    bool stretched = !inverted;
    for (int i = 1; i < l; ++i) {
        qreal advance = data[i] - data[i - 1];
        if (stretched)
            advance += stretch;
        coords.append(coords.last() + advance);

        stretched = !stretched;
    }

    return coords;
}

//  from ../qtdeclarative/src/quickcontrolsimpl/qquickninepatchimage.cpp, line 61, as local:qquickninepatchimage.cpp:QQuickNinePatchData::fill
inline void QQuickNinePatchData::fill(const QList<qreal> &coords, qreal size)
{
    data.clear();
    inverted = coords.isEmpty() || coords.first() != 0;

    // Reserve an extra item in case we need to add the image width/height
    if (inverted) {
        data.reserve(coords.size() + 2);
        data.append(0);
    } else {
        data.reserve(coords.size() + 1);
    }

    data += coords;
    data.append(size);
}

//  from ../qtdeclarative/src/quickcontrolsimpl/qquickninepatchimage.cpp, line 78, as local:qquickninepatchimage.cpp:QQuickNinePatchData::clear
inline void QQuickNinePatchData::clear()
{
    data.clear();
}

//  from ../qtdeclarative/src/quickcontrolsimpl/qquickninepatchimage.cpp, line 83, as local:qquickninepatchimage.cpp:QQuickNinePatchNode
class QQuickNinePatchNode : public QSGGeometryNode
{
public:
    QQuickNinePatchNode();
    ~QQuickNinePatchNode();

    void initialize(QSGTexture *texture, const QSizeF &targetSize, const QSize &sourceSize,
                    const QQuickNinePatchData &xDivs, const QQuickNinePatchData &yDivs, qreal dpr);

private:
    QSGGeometry m_geometry;
    QSGTextureMaterial m_material;
};

//  from ../qtdeclarative/src/quickcontrolsimpl/qquickninepatchimage.cpp, line 97, as local:qquickninepatchimage.cpp:QQuickNinePatchNode::QQuickNinePatchNode
inline QQuickNinePatchNode::QQuickNinePatchNode()
    : m_geometry(QSGGeometry::defaultAttributes_TexturedPoint2D(), 4)
{
    m_geometry.setDrawingMode(QSGGeometry::DrawTriangles);
    setGeometry(&m_geometry);
    setMaterial(&m_material);
}

//  from ../qtdeclarative/src/quickcontrolsimpl/qquickninepatchimage.cpp, line 105, as local:qquickninepatchimage.cpp:QQuickNinePatchNode::~QQuickNinePatchNode
inline QQuickNinePatchNode::~QQuickNinePatchNode()
{
    delete m_material.texture();
}

//  from ../qtdeclarative/src/quickcontrolsimpl/qquickninepatchimage.cpp, line 110, as local:qquickninepatchimage.cpp:QQuickNinePatchNode::initialize
inline void QQuickNinePatchNode::initialize(QSGTexture *texture, const QSizeF &targetSize, const QSize &sourceSize,
                                     const QQuickNinePatchData &xDivs, const QQuickNinePatchData &yDivs, qreal dpr)
{
    delete m_material.texture();
    m_material.setTexture(texture);

    const int xlen = xDivs.count();
    const int ylen = yDivs.count();

    if (xlen > 0 && ylen > 0) {
        const int quads = (xlen - 1) * (ylen - 1);
        static const int verticesPerQuad = 6;
        m_geometry.allocate(xlen * ylen, verticesPerQuad * quads);

        QSGGeometry::TexturedPoint2D *vertices = m_geometry.vertexDataAsTexturedPoint2D();
        QList<qreal> xCoords = xDivs.coordsForSize(targetSize.width());
        QList<qreal> yCoords = yDivs.coordsForSize(targetSize.height());

        for (int y = 0; y < ylen; ++y) {
            for (int x = 0; x < xlen; ++x, ++vertices)
                vertices->set(xCoords[x] / dpr, yCoords[y] / dpr,
                              xDivs.at(x) / sourceSize.width(),
                              yDivs.at(y) / sourceSize.height());
        }

        quint16 *indices = m_geometry.indexDataAsUShort();
        int n = quads;
        for (int q = 0; n--; ++q) {
            if ((q + 1) % xlen == 0) // next row
                ++q;
            // Bottom-left half quad triangle
            indices[0] = q;
            indices[1] = q + xlen;
            indices[2] = q + xlen + 1;

            // Top-right half quad triangle
            indices[3] = q;
            indices[4] = q + xlen + 1;
            indices[5] = q + 1;

            indices += verticesPerQuad;
        }
    }

    markDirty(QSGNode::DirtyGeometry | QSGNode::DirtyMaterial);
}

//  from ../qtdeclarative/src/quickcontrolsimpl/qquickninepatchimage.cpp, line 157, as local:qquickninepatchimage.cpp:QQuickNinePatchImagePrivate
class QQuickNinePatchImagePrivate : public QQuickImagePrivate
{
    Q_DECLARE_PUBLIC(QQuickNinePatchImage)

public:
    void updatePatches();
    void updatePaddings(const QSizeF &size, const QList<qreal> &horizontal, const QList<qreal> &vertical);
    void updateInsets(const QList<qreal> &horizontal, const QList<qreal> &vertical);

    bool resetNode = false;
    qreal topPadding = 0;
    qreal leftPadding = 0;
    qreal rightPadding = 0;
    qreal bottomPadding = 0;
    qreal topInset = 0;
    qreal leftInset = 0;
    qreal rightInset = 0;
    qreal bottomInset = 0;

    QImage ninePatch;
    QQuickNinePatchData xDivs;
    QQuickNinePatchData yDivs;
};

//  from ../qtdeclarative/src/quickcontrolsimpl/qquickninepatchimage.cpp, line 206, as local:qquickninepatchimage.cpp:readCoords
static QList<qreal> readCoords(const QRgb *data, int from, int count, int offset, QRgb color)
{
    int p1 = -1;
    QList<qreal> coords;
    for (int i = 0; i < count; ++i) {
        int p2 = from + i * offset;
        if (data[p2] == color) {
            // colored pixel
            if (p1 == -1) {
                // This is the start of a 9-patch line.
                p1 = i;
            }
        } else {
            // empty pixel
            if (p1 != -1) {
                // This is the end of a 9-patch line; add the start and end indices as coordinates...
                coords << p1 << i;
                // ... and reset p1 so that we can search for the next one.
                p1 = -1;
            }
        }
    }
    return coords;
}

//  from ../qtdeclarative/src/quickcontrolsimpl/qquickninepatchimage.cpp, line 262, as local:qquickninepatchimage.cpp:QQuickNinePatchImagePrivate::updatePaddings
inline void QQuickNinePatchImagePrivate::updatePaddings(const QSizeF &size, const QList<qreal> &horizontal, const QList<qreal> &vertical)
{
    Q_Q(QQuickNinePatchImage);
    qreal oldTopPadding = topPadding;
    qreal oldLeftPadding = leftPadding;
    qreal oldRightPadding = rightPadding;
    qreal oldBottomPadding = bottomPadding;

    if (horizontal.size() >= 2) {
        leftPadding = horizontal.first();
        rightPadding = size.width() - horizontal.last() - 2;
    } else {
        leftPadding = 0;
        rightPadding = 0;
    }

    if (vertical.size() >= 2) {
        topPadding = vertical.first();
        bottomPadding = size.height() - vertical.last() - 2;
    } else {
        topPadding = 0;
        bottomPadding = 0;
    }

    if (!qFuzzyCompare(oldTopPadding, topPadding))
        emit q->topPaddingChanged();
    if (!qFuzzyCompare(oldBottomPadding, bottomPadding))
        emit q->bottomPaddingChanged();
    if (!qFuzzyCompare(oldLeftPadding, leftPadding))
        emit q->leftPaddingChanged();
    if (!qFuzzyCompare(oldRightPadding, rightPadding))
        emit q->rightPaddingChanged();
}

//  from ../qtdeclarative/src/quickcontrolsimpl/qquickninepatchimage.cpp, line 296, as local:qquickninepatchimage.cpp:QQuickNinePatchImagePrivate::updateInsets
inline void QQuickNinePatchImagePrivate::updateInsets(const QList<qreal> &horizontal, const QList<qreal> &vertical)
{
    Q_Q(QQuickNinePatchImage);
    qreal oldTopInset = topInset;
    qreal oldLeftInset = leftInset;
    qreal oldRightInset = rightInset;
    qreal oldBottomInset = bottomInset;

    if (horizontal.size() >= 2 && horizontal.first() == 0)
        leftInset = horizontal.at(1);
    else
        leftInset = 0;

    if (horizontal.size() == 2 && horizontal.first() > 0)
        rightInset = horizontal.last() - horizontal.first();
    else if (horizontal.size() == 4)
        rightInset = horizontal.last() - horizontal.at(2);
    else
        rightInset = 0;

    if (vertical.size() >= 2 && vertical.first() == 0)
        topInset = vertical.at(1);
    else
        topInset = 0;

    if (vertical.size() == 2 && vertical.first() > 0)
        bottomInset = vertical.last() - vertical.first();
    else if (vertical.size() == 4)
        bottomInset = vertical.last() - vertical.at(2);
    else
        bottomInset = 0;

    if (!qFuzzyCompare(oldTopInset, topInset))
        emit q->topInsetChanged();
    if (!qFuzzyCompare(oldBottomInset, bottomInset))
        emit q->bottomInsetChanged();
    if (!qFuzzyCompare(oldLeftInset, leftInset))
        emit q->leftInsetChanged();
    if (!qFuzzyCompare(oldRightInset, rightInset))
        emit q->rightInsetChanged();
}

//  from ../qtdeclarative/src/quickcontrolsimpl/qquickninepatchimage.cpp, line 436, as _ZN20QQuickNinePatchImage15updatePaintNodeEP7QSGNodePN10QQuickItem19UpdatePaintNodeDataE
inline QSGNode *QQuickNinePatchImage::updatePaintNode(QSGNode *oldNode, UpdatePaintNodeData *data)
{
    Q_D(QQuickNinePatchImage);
    Q_UNUSED(data);

    if (d->resetNode) {
        delete oldNode;
        oldNode = nullptr;
        d->resetNode = false;
    }

    if (d->ninePatch.isNull())
        return QQuickImage::updatePaintNode(oldNode, data);

    QSizeF sz = size();
    QImage image = d->currentPix->image();
    if (!sz.isValid() || image.isNull()) {
        if (d->provider)
            d->provider->updateTexture(nullptr);
        delete oldNode;
        return nullptr;
    }

    QQuickNinePatchNode *patchNode = static_cast<QQuickNinePatchNode *>(oldNode);
    if (!patchNode)
        patchNode = new QQuickNinePatchNode;

#ifdef QSG_RUNTIME_DESCRIPTION
    qsgnode_set_description(patchNode, QString::fromLatin1("QQuickNinePatchImage: '%1'").arg(d->url.toString()));
#endif

    // The image may wrap non-owned data (due to pixmapChange). Ensure we never
    // pass such an image to the scenegraph, because with a separate render
    // thread the data may become invalid (in a subsequent pixmapChange on the
    // gui thread) by the time the renderer gets to do something with the QImage
    // passed in here.
    image.detach();

    QSGTexture *texture = window()->createTextureFromImage(image);
    patchNode->initialize(texture, sz * d->devicePixelRatio, image.size(), d->xDivs, d->yDivs, d->devicePixelRatio);
    auto patchNodeMaterial = static_cast<QSGTextureMaterial *>(patchNode->material());
    patchNodeMaterial->setFiltering(d->smooth ? QSGTexture::Linear : QSGTexture::Nearest);
    return patchNode;
}

//  from ../qtdeclarative/src/quickcontrolsimpl/qquickninepatchimage.cpp, line 345, as _ZNK20QQuickNinePatchImage10topPaddingEv
inline qreal QQuickNinePatchImage::topPadding() const
{
    Q_D(const QQuickNinePatchImage);
    return d->topPadding / d->devicePixelRatio;
}

//  from ../qtdeclarative/src/quickcontrolsimpl/qquickninepatchimage.cpp, line 351, as _ZNK20QQuickNinePatchImage11leftPaddingEv
inline qreal QQuickNinePatchImage::leftPadding() const
{
    Q_D(const QQuickNinePatchImage);
    return d->leftPadding / d->devicePixelRatio;
}

//  from ../qtdeclarative/src/quickcontrolsimpl/qquickninepatchimage.cpp, line 357, as _ZNK20QQuickNinePatchImage12rightPaddingEv
inline qreal QQuickNinePatchImage::rightPadding() const
{
    Q_D(const QQuickNinePatchImage);
    return d->rightPadding / d->devicePixelRatio;
}

//  from ../qtdeclarative/src/quickcontrolsimpl/qquickninepatchimage.cpp, line 363, as _ZNK20QQuickNinePatchImage13bottomPaddingEv
inline qreal QQuickNinePatchImage::bottomPadding() const
{
    Q_D(const QQuickNinePatchImage);
    return d->bottomPadding / d->devicePixelRatio;
}

//  from ../qtdeclarative/src/quickcontrolsimpl/qquickninepatchimage.cpp, line 369, as _ZNK20QQuickNinePatchImage8topInsetEv
inline qreal QQuickNinePatchImage::topInset() const
{
    Q_D(const QQuickNinePatchImage);
    return d->topInset / d->devicePixelRatio;
}

//  from ../qtdeclarative/src/quickcontrolsimpl/qquickninepatchimage.cpp, line 375, as _ZNK20QQuickNinePatchImage9leftInsetEv
inline qreal QQuickNinePatchImage::leftInset() const
{
    Q_D(const QQuickNinePatchImage);
    return d->leftInset / d->devicePixelRatio;
}

//  from ../qtdeclarative/src/quickcontrolsimpl/qquickninepatchimage.cpp, line 381, as _ZNK20QQuickNinePatchImage10rightInsetEv
inline qreal QQuickNinePatchImage::rightInset() const
{
    Q_D(const QQuickNinePatchImage);
    return d->rightInset / d->devicePixelRatio;
}

//  from ../qtdeclarative/src/quickcontrolsimpl/qquickninepatchimage.cpp, line 387, as _ZNK20QQuickNinePatchImage11bottomInsetEv
inline qreal QQuickNinePatchImage::bottomInset() const
{
    Q_D(const QQuickNinePatchImage);
    return d->bottomInset / d->devicePixelRatio;
}
//  -----------------------------------------------------------------------

//  const QMetaObject *QQuickNinePatchImage::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK20QQuickNinePatchImage10metaObjectEv(
    const QQuickNinePatchImage *self) {
  return self->metaObject();
}

//  void *QQuickNinePatchImage::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN20QQuickNinePatchImage11qt_metacastEPKc(
    QQuickNinePatchImage *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickNinePatchImage::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN20QQuickNinePatchImage11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickNinePatchImage *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  void QQuickNinePatchImage::topPaddingChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickNinePatchImage17topPaddingChangedEv(
    QQuickNinePatchImage *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QQuickNinePatchImage")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "topPaddingChanged()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "topPaddingChanged()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QQuickNinePatchImage::leftPaddingChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickNinePatchImage18leftPaddingChangedEv(
    QQuickNinePatchImage *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QQuickNinePatchImage")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "leftPaddingChanged()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "leftPaddingChanged()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QQuickNinePatchImage::rightPaddingChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickNinePatchImage19rightPaddingChangedEv(
    QQuickNinePatchImage *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QQuickNinePatchImage")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "rightPaddingChanged()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "rightPaddingChanged()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QQuickNinePatchImage::bottomPaddingChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickNinePatchImage20bottomPaddingChangedEv(
    QQuickNinePatchImage *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QQuickNinePatchImage")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "bottomPaddingChanged()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "bottomPaddingChanged()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QQuickNinePatchImage::topInsetChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickNinePatchImage15topInsetChangedEv(
    QQuickNinePatchImage *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QQuickNinePatchImage")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "topInsetChanged()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "topInsetChanged()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QQuickNinePatchImage::leftInsetChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickNinePatchImage16leftInsetChangedEv(
    QQuickNinePatchImage *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QQuickNinePatchImage")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "leftInsetChanged()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "leftInsetChanged()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QQuickNinePatchImage::rightInsetChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickNinePatchImage17rightInsetChangedEv(
    QQuickNinePatchImage *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QQuickNinePatchImage")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "rightInsetChanged()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "rightInsetChanged()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QQuickNinePatchImage::bottomInsetChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickNinePatchImage18bottomInsetChangedEv(
    QQuickNinePatchImage *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QQuickNinePatchImage")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "bottomInsetChanged()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "bottomInsetChanged()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QQuickNinePatchImage::pixmapChange()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QQuickNinePatchImage12pixmapChangeEv(
    QQuickNinePatchImage *self) {
  self->pixmapChange();
}

//  QSGNode *QQuickNinePatchImage::updatePaintNode(QSGNode *oldNode,
//      UpdatePaintNodeData *data)
extern "C" Q_DECL_EXPORT
QSGNode *ritual_ZN20QQuickNinePatchImage15updatePaintNodeEP7QSGNodePN10QQuickItem19UpdatePaintNodeDataE(
    QQuickNinePatchImage *self,
    QSGNode *oldNode,
    QQuickItem::UpdatePaintNodeData *data) {
  return self->updatePaintNode(oldNode, data);
}

//  QQuickNinePatchImagePrivate *QQuickNinePatchImage::d_func()
extern "C" Q_DECL_EXPORT
QQuickNinePatchImagePrivate *ritual_ZN20QQuickNinePatchImage6d_funcEv(
    QQuickNinePatchImage *self) {
  return self->d_func();
}

//  const QQuickNinePatchImagePrivate *QQuickNinePatchImage::d_func() const
extern "C" Q_DECL_EXPORT
const QQuickNinePatchImagePrivate *ritual_ZNK20QQuickNinePatchImage6d_funcEv(
    const QQuickNinePatchImage *self) {
  return self->d_func();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  qreal QQuickNinePatchImage::topPadding() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK20QQuickNinePatchImage10topPaddingEv(
    const QQuickNinePatchImage *self) {
  return self->topPadding();
}

//  qreal QQuickNinePatchImage::leftPadding() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK20QQuickNinePatchImage11leftPaddingEv(
    const QQuickNinePatchImage *self) {
  return self->leftPadding();
}

//  qreal QQuickNinePatchImage::rightPadding() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK20QQuickNinePatchImage12rightPaddingEv(
    const QQuickNinePatchImage *self) {
  return self->rightPadding();
}

//  qreal QQuickNinePatchImage::bottomPadding() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK20QQuickNinePatchImage13bottomPaddingEv(
    const QQuickNinePatchImage *self) {
  return self->bottomPadding();
}

//  qreal QQuickNinePatchImage::topInset() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK20QQuickNinePatchImage8topInsetEv(
    const QQuickNinePatchImage *self) {
  return self->topInset();
}

//  qreal QQuickNinePatchImage::leftInset() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK20QQuickNinePatchImage9leftInsetEv(
    const QQuickNinePatchImage *self) {
  return self->leftInset();
}

//  qreal QQuickNinePatchImage::rightInset() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK20QQuickNinePatchImage10rightInsetEv(
    const QQuickNinePatchImage *self) {
  return self->rightInset();
}

//  qreal QQuickNinePatchImage::bottomInset() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK20QQuickNinePatchImage11bottomInsetEv(
    const QQuickNinePatchImage *self) {
  return self->bottomInset();
}
