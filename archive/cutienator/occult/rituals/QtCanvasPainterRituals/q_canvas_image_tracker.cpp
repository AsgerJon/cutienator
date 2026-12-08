//  Written by dev_tooling.RitualGenerator from the records of
//  QtCanvasPainter/6.12.0/QtCanvasPainter/private/qcanvaspainter_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCanvasPainter/QtCanvasPainter>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCanvasPainter/private/qcpainterengine_p.h>
#include <QtCanvasPainter/private/qcdistancefieldglyphcache_p.h>
#include <QtCanvasPainter/private/qcanvaspainter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCanvasPainter/qcanvasimage.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCanvasPainter/private/qcpainterengine_p.h>
#include <QtCanvasPainter/private/qcpainterrhirenderer_p.h>
#include <QtCanvasPainter/qcanvascustombrush.h>
#include <QtCanvasPainter/private/qcanvascustombrush_p.h>
#ifndef QCPAINTER_DISABLE_TEXT_SUPPORT
#include <QtCanvasPainter/private/qctextlayout_p.h>
#include <QtGui/private/qdistancefield_p.h>
#endif
#include <QtCore/qdebug.h>
#include <float.h>
#include <QtGui/private/qvectorpath_p.h>
#include <QtCanvasPainter/qcanvaspainter.h>
#include <QtCanvasPainter/private/qcanvaspainter_p.h>
#include <QtGui/rhi/qrhi.h>
#include <QtCanvasPainter/qcanvasbrush.h>
#include <QtCanvasPainter/qcanvascustombrush.h>
#include <QtCanvasPainter/private/qcanvasimage_p.h>
#include <QtCanvasPainter/qcanvasboxshadow.h>
#include <QtCore/QLoggingCategory>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtcanvaspainter/src/canvaspainter/engine/qcpainterrhirenderer.cpp, line 135, as local:qcpainterrhirenderer.cpp:QCRHIVertUniforms
struct QCRHIVertUniforms {
    // Total size 256 bytes.
    // This is often the minimum uniform buffer offset alignment.
    float vertMat[12]; // matrices are actually 3 vec4s
    float unused[52];
};

//  from ../qtcanvaspainter/src/canvaspainter/engine/qcpainterrhirenderer.cpp, line 321, as local:qcpainterrhirenderer.cpp:QCRHISrbKey
struct QCRHISrbKey {
    int passId;
    int imageId;
    int fontId;
};

//  from ../qtcanvaspainter/src/canvaspainter/engine/qcpainterengine.cpp, line 362, as _ZN15QCPainterEngine11deleteImageEi
inline bool QCPainterEngine::deleteImage(int imageId)
{
    return m_renderer->renderDeleteTexture(imageId);
}

//  from ../qtcanvaspainter/src/canvaspainter/qcanvaspainter.cpp, line 2933, as _ZN19QCanvasImageTracker24removeTemporaryResourcesEv
inline void QCanvasImageTracker::removeTemporaryResources()
{
    m_doingResourcesRemoval = true;
}

//  from ../qtcanvaspainter/src/canvaspainter/qcanvaspainter.cpp, line 2939, as _ZN19QCanvasImageTracker15removeTextureIdEi
inline void QCanvasImageTracker::removeTextureId(int imageId)
{
    for (auto i = m_data.cbegin(), end = m_data.cend(); i != end; ++i) {
        if (i.value().id() == imageId) {
            m_cleanupTextures << i.value();
            break;
        }
    }
}

//  from ../qtcanvaspainter/src/canvaspainter/qcanvaspainter.cpp, line 2989, as _ZN19QCanvasImageTracker17markTextureIdUsedEi
inline void QCanvasImageTracker::markTextureIdUsed(int imageId)
{
    if (imageId > 0 && !m_usedTextureIDs.contains(imageId))
        m_usedTextureIDs << imageId;
}

//  from ../qtcanvaspainter/src/canvaspainter/qcanvaspainter.cpp, line 2979, as _ZN19QCanvasImageTracker5clearEv
inline void QCanvasImageTracker::clear()
{
    m_data.clear();
    m_cleanupTextures.clear();
    m_usedTextureIDs.clear();
    m_dataAmount = 0;
    m_doingResourcesRemoval = false;
}
//  -----------------------------------------------------------------------

//  bool QCanvasImageTracker::contains(qint64 key) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QCanvasImageTracker8containsEx(
    const QCanvasImageTracker *self,
    qint64 key) {
  return self->contains(key);
}

//  QCanvasImage QCanvasImageTracker::image(qint64 key) const
extern "C" Q_DECL_EXPORT
QCanvasImage *ritual_ZNK19QCanvasImageTracker5imageEx(
    const QCanvasImageTracker *self,
    qint64 key) {
  return new QCanvasImage(self->image(key));
}

//  int QCanvasImageTracker::textureId(qint64 key) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK19QCanvasImageTracker9textureIdEx(
    const QCanvasImageTracker *self,
    qint64 key) {
  return self->textureId(key);
}

//  void QCanvasImageTracker::insert(qint64 key, const QCanvasImage &image)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QCanvasImageTracker6insertExRK12QCanvasImage(
    QCanvasImageTracker *self,
    qint64 key,
    const QCanvasImage *image) {
  self->insert(key, *image);
}

//  qsizetype QCanvasImageTracker::dataAmount() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK19QCanvasImageTracker10dataAmountEv(
    const QCanvasImageTracker *self) {
  return self->dataAmount();
}

//  qsizetype QCanvasImageTracker::size() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK19QCanvasImageTracker4sizeEv(
    const QCanvasImageTracker *self) {
  return self->size();
}

//  void QCanvasImageTracker::removeTemporaryResources()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QCanvasImageTracker24removeTemporaryResourcesEv(
    QCanvasImageTracker *self) {
  self->removeTemporaryResources();
}

//  void QCanvasImageTracker::removeTextureId(int imageId)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QCanvasImageTracker15removeTextureIdEi(
    QCanvasImageTracker *self,
    int imageId) {
  self->removeTextureId(imageId);
}

//  void QCanvasImageTracker::markTextureIdUsed(int imageId)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QCanvasImageTracker17markTextureIdUsedEi(
    QCanvasImageTracker *self,
    int imageId) {
  self->markTextureIdUsed(imageId);
}

//  void QCanvasImageTracker::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QCanvasImageTracker5clearEv(QCanvasImageTracker *self) {
  self->clear();
}

//  QCanvasImageTracker::~QCanvasImageTracker()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QCanvasImageTrackerD1Ev(QCanvasImageTracker *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QCanvasImageTracker::QCanvasImageTracker()
extern "C" Q_DECL_EXPORT
QCanvasImageTracker *ritual_ZN19QCanvasImageTrackerC1Ev() {
  return new QCanvasImageTracker();
}

//  QCanvasImageTracker::QCanvasImageTracker(const QCanvasImageTracker
//      &other)
extern "C" Q_DECL_EXPORT
QCanvasImageTracker *ritual_ZN19QCanvasImageTrackerC1ERKS_(
    const QCanvasImageTracker *other) {
  return new QCanvasImageTracker(*other);
}

//  reads the data member QCanvasPainterPrivate *
//      QCanvasImageTracker::m_painterPrivate
extern "C" Q_DECL_EXPORT
QCanvasPainterPrivate *ritual_get_19QCanvasImageTracker16m_painterPrivate(
    QCanvasImageTracker *self) {
  return self->m_painterPrivate;
}

//  writes the data member QCanvasPainterPrivate *
//      QCanvasImageTracker::m_painterPrivate
extern "C" Q_DECL_EXPORT
void ritual_set_19QCanvasImageTracker16m_painterPrivate(
    QCanvasImageTracker *self,
    QCanvasPainterPrivate *value) {
  self->m_painterPrivate = value;
}

//  reads the data member QList<QCanvasImage>
//      QCanvasImageTracker::m_cleanupTextures
extern "C" Q_DECL_EXPORT
QList<QCanvasImage> *ritual_get_19QCanvasImageTracker17m_cleanupTextures(
    QCanvasImageTracker *self) {
  return &self->m_cleanupTextures;
}

//  writes the data member QList<QCanvasImage>
//      QCanvasImageTracker::m_cleanupTextures
extern "C" Q_DECL_EXPORT
void ritual_set_19QCanvasImageTracker17m_cleanupTextures(
    QCanvasImageTracker *self,
    const QList<QCanvasImage> *value) {
  self->m_cleanupTextures = *value;
}

//  reads the data member QList<int> QCanvasImageTracker::m_usedTextureIDs
extern "C" Q_DECL_EXPORT
QList<int> *ritual_get_19QCanvasImageTracker16m_usedTextureIDs(
    QCanvasImageTracker *self) {
  return &self->m_usedTextureIDs;
}

//  writes the data member QList<int> QCanvasImageTracker::m_usedTextureIDs
extern "C" Q_DECL_EXPORT
void ritual_set_19QCanvasImageTracker16m_usedTextureIDs(
    QCanvasImageTracker *self,
    const QList<int> *value) {
  self->m_usedTextureIDs = *value;
}

//  reads the data member qsizetype QCanvasImageTracker::m_dataAmount
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_19QCanvasImageTracker12m_dataAmount(
    QCanvasImageTracker *self) {
  return self->m_dataAmount;
}

//  writes the data member qsizetype QCanvasImageTracker::m_dataAmount
extern "C" Q_DECL_EXPORT
void ritual_set_19QCanvasImageTracker12m_dataAmount(
    QCanvasImageTracker *self,
    qsizetype value) {
  self->m_dataAmount = value;
}

//  reads the data member bool QCanvasImageTracker::m_doingResourcesRemoval
extern "C" Q_DECL_EXPORT
bool ritual_get_19QCanvasImageTracker23m_doingResourcesRemoval(
    QCanvasImageTracker *self) {
  return self->m_doingResourcesRemoval;
}

//  writes the data member bool QCanvasImageTracker::m_doingResourcesRemoval
extern "C" Q_DECL_EXPORT
void ritual_set_19QCanvasImageTracker23m_doingResourcesRemoval(
    QCanvasImageTracker *self,
    bool value) {
  self->m_doingResourcesRemoval = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  reads the data member QHash<qint64, QCanvasImage>
//      QCanvasImageTracker::m_data
extern "C" Q_DECL_EXPORT
QHash<long long, QCanvasImage> *ritual_get_19QCanvasImageTracker6m_data(
    QCanvasImageTracker *self) {
  return &self->m_data;
}

//  writes the data member QHash<qint64, QCanvasImage>
//      QCanvasImageTracker::m_data
extern "C" Q_DECL_EXPORT
void ritual_set_19QCanvasImageTracker6m_data(
    QCanvasImageTracker *self,
    const QHash<long long, QCanvasImage> *value) {
  self->m_data = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCanvasImageTracker, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCanvasImageTracker() {
  return new QMetaType(QMetaType::fromType<QCanvasImageTracker>());
}
