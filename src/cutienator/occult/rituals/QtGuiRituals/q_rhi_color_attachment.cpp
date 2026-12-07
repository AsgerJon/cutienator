//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/rhi/qrhi.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/rhi/qrhi.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QRhiColorAttachment::QRhiColorAttachment()
extern "C" Q_DECL_EXPORT
QRhiColorAttachment *ritual_ZN19QRhiColorAttachmentC1Ev() {
  return new QRhiColorAttachment();
}

//  QRhiColorAttachment::QRhiColorAttachment(QRhiTexture *texture)
extern "C" Q_DECL_EXPORT
QRhiColorAttachment *ritual_ZN19QRhiColorAttachmentC1EP11QRhiTexture(
    QRhiTexture *texture) {
  return new QRhiColorAttachment(texture);
}

//  QRhiColorAttachment::QRhiColorAttachment(QRhiRenderBuffer *renderBuffer)
extern "C" Q_DECL_EXPORT
QRhiColorAttachment *ritual_ZN19QRhiColorAttachmentC1EP16QRhiRenderBuffer(
    QRhiRenderBuffer *renderBuffer) {
  return new QRhiColorAttachment(renderBuffer);
}

//  QRhiTexture *QRhiColorAttachment::texture() const
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_ZNK19QRhiColorAttachment7textureEv(
    const QRhiColorAttachment *self) {
  return self->texture();
}

//  void QRhiColorAttachment::setTexture(QRhiTexture *tex)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QRhiColorAttachment10setTextureEP11QRhiTexture(
    QRhiColorAttachment *self,
    QRhiTexture *tex) {
  self->setTexture(tex);
}

//  QRhiRenderBuffer *QRhiColorAttachment::renderBuffer() const
extern "C" Q_DECL_EXPORT
QRhiRenderBuffer *ritual_ZNK19QRhiColorAttachment12renderBufferEv(
    const QRhiColorAttachment *self) {
  return self->renderBuffer();
}

//  void QRhiColorAttachment::setRenderBuffer(QRhiRenderBuffer *rb)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QRhiColorAttachment15setRenderBufferEP16QRhiRenderBuffer(
    QRhiColorAttachment *self,
    QRhiRenderBuffer *rb) {
  self->setRenderBuffer(rb);
}

//  int QRhiColorAttachment::layer() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK19QRhiColorAttachment5layerEv(
    const QRhiColorAttachment *self) {
  return self->layer();
}

//  void QRhiColorAttachment::setLayer(int layer)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QRhiColorAttachment8setLayerEi(
    QRhiColorAttachment *self,
    int layer) {
  self->setLayer(layer);
}

//  int QRhiColorAttachment::level() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK19QRhiColorAttachment5levelEv(
    const QRhiColorAttachment *self) {
  return self->level();
}

//  void QRhiColorAttachment::setLevel(int level)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QRhiColorAttachment8setLevelEi(
    QRhiColorAttachment *self,
    int level) {
  self->setLevel(level);
}

//  QRhiTexture *QRhiColorAttachment::resolveTexture() const
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_ZNK19QRhiColorAttachment14resolveTextureEv(
    const QRhiColorAttachment *self) {
  return self->resolveTexture();
}

//  void QRhiColorAttachment::setResolveTexture(QRhiTexture *tex)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QRhiColorAttachment17setResolveTextureEP11QRhiTexture(
    QRhiColorAttachment *self,
    QRhiTexture *tex) {
  self->setResolveTexture(tex);
}

//  int QRhiColorAttachment::resolveLayer() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK19QRhiColorAttachment12resolveLayerEv(
    const QRhiColorAttachment *self) {
  return self->resolveLayer();
}

//  void QRhiColorAttachment::setResolveLayer(int layer)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QRhiColorAttachment15setResolveLayerEi(
    QRhiColorAttachment *self,
    int layer) {
  self->setResolveLayer(layer);
}

//  int QRhiColorAttachment::resolveLevel() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK19QRhiColorAttachment12resolveLevelEv(
    const QRhiColorAttachment *self) {
  return self->resolveLevel();
}

//  void QRhiColorAttachment::setResolveLevel(int level)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QRhiColorAttachment15setResolveLevelEi(
    QRhiColorAttachment *self,
    int level) {
  self->setResolveLevel(level);
}

//  int QRhiColorAttachment::multiViewCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK19QRhiColorAttachment14multiViewCountEv(
    const QRhiColorAttachment *self) {
  return self->multiViewCount();
}

//  void QRhiColorAttachment::setMultiViewCount(int count)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QRhiColorAttachment17setMultiViewCountEi(
    QRhiColorAttachment *self,
    int count) {
  self->setMultiViewCount(count);
}

//  QRhiColorAttachment::~QRhiColorAttachment()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QRhiColorAttachmentD1Ev(QRhiColorAttachment *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QRhiColorAttachment::QRhiColorAttachment(const QRhiColorAttachment
//      &other)
extern "C" Q_DECL_EXPORT
QRhiColorAttachment *ritual_ZN19QRhiColorAttachmentC1ERKS_(
    const QRhiColorAttachment *other) {
  return new QRhiColorAttachment(*other);
}

//  reads the data member QRhiTexture * QRhiColorAttachment::m_texture
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_get_19QRhiColorAttachment9m_texture(
    QRhiColorAttachment *self) {
  return self->m_texture;
}

//  writes the data member QRhiTexture * QRhiColorAttachment::m_texture
extern "C" Q_DECL_EXPORT
void ritual_set_19QRhiColorAttachment9m_texture(
    QRhiColorAttachment *self,
    QRhiTexture *value) {
  self->m_texture = value;
}

//  reads the data member QRhiRenderBuffer *
//      QRhiColorAttachment::m_renderBuffer
extern "C" Q_DECL_EXPORT
QRhiRenderBuffer *ritual_get_19QRhiColorAttachment14m_renderBuffer(
    QRhiColorAttachment *self) {
  return self->m_renderBuffer;
}

//  writes the data member QRhiRenderBuffer *
//      QRhiColorAttachment::m_renderBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_19QRhiColorAttachment14m_renderBuffer(
    QRhiColorAttachment *self,
    QRhiRenderBuffer *value) {
  self->m_renderBuffer = value;
}

//  reads the data member int QRhiColorAttachment::m_layer
extern "C" Q_DECL_EXPORT
int ritual_get_19QRhiColorAttachment7m_layer(QRhiColorAttachment *self) {
  return self->m_layer;
}

//  writes the data member int QRhiColorAttachment::m_layer
extern "C" Q_DECL_EXPORT
void ritual_set_19QRhiColorAttachment7m_layer(
    QRhiColorAttachment *self,
    int value) {
  self->m_layer = value;
}

//  reads the data member int QRhiColorAttachment::m_level
extern "C" Q_DECL_EXPORT
int ritual_get_19QRhiColorAttachment7m_level(QRhiColorAttachment *self) {
  return self->m_level;
}

//  writes the data member int QRhiColorAttachment::m_level
extern "C" Q_DECL_EXPORT
void ritual_set_19QRhiColorAttachment7m_level(
    QRhiColorAttachment *self,
    int value) {
  self->m_level = value;
}

//  reads the data member QRhiTexture * QRhiColorAttachment::m_resolveTexture
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_get_19QRhiColorAttachment16m_resolveTexture(
    QRhiColorAttachment *self) {
  return self->m_resolveTexture;
}

//  writes the data member QRhiTexture *
//      QRhiColorAttachment::m_resolveTexture
extern "C" Q_DECL_EXPORT
void ritual_set_19QRhiColorAttachment16m_resolveTexture(
    QRhiColorAttachment *self,
    QRhiTexture *value) {
  self->m_resolveTexture = value;
}

//  reads the data member int QRhiColorAttachment::m_resolveLayer
extern "C" Q_DECL_EXPORT
int ritual_get_19QRhiColorAttachment14m_resolveLayer(
    QRhiColorAttachment *self) {
  return self->m_resolveLayer;
}

//  writes the data member int QRhiColorAttachment::m_resolveLayer
extern "C" Q_DECL_EXPORT
void ritual_set_19QRhiColorAttachment14m_resolveLayer(
    QRhiColorAttachment *self,
    int value) {
  self->m_resolveLayer = value;
}

//  reads the data member int QRhiColorAttachment::m_resolveLevel
extern "C" Q_DECL_EXPORT
int ritual_get_19QRhiColorAttachment14m_resolveLevel(
    QRhiColorAttachment *self) {
  return self->m_resolveLevel;
}

//  writes the data member int QRhiColorAttachment::m_resolveLevel
extern "C" Q_DECL_EXPORT
void ritual_set_19QRhiColorAttachment14m_resolveLevel(
    QRhiColorAttachment *self,
    int value) {
  self->m_resolveLevel = value;
}

//  reads the data member int QRhiColorAttachment::m_multiViewCount
extern "C" Q_DECL_EXPORT
int ritual_get_19QRhiColorAttachment16m_multiViewCount(
    QRhiColorAttachment *self) {
  return self->m_multiViewCount;
}

//  writes the data member int QRhiColorAttachment::m_multiViewCount
extern "C" Q_DECL_EXPORT
void ritual_set_19QRhiColorAttachment16m_multiViewCount(
    QRhiColorAttachment *self,
    int value) {
  self->m_multiViewCount = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRhiColorAttachment, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiColorAttachment() {
  return new QMetaType(QMetaType::fromType<QRhiColorAttachment>());
}
