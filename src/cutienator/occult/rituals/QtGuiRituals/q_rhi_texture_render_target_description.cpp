//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/rhi/qrhi.h, Qt 6.12.0. Changes made here are lost.
//  Edited by hand on 2026-12-06: ritual_cute_rhi_set_color_attachments.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/rhi/qrhi.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QRhiTextureRenderTargetDescription::QRhiTextureRenderTargetDescription()
extern "C" Q_DECL_EXPORT
QRhiTextureRenderTargetDescription *ritual_ZN34QRhiTextureRenderTargetDescriptionC1Ev() {
  return new QRhiTextureRenderTargetDescription();
}

//  QRhiTextureRenderTargetDescription::QRhiTextureRenderTargetDescription(co
//      nst QRhiColorAttachment &colorAttachment)
extern "C" Q_DECL_EXPORT
QRhiTextureRenderTargetDescription *ritual_ZN34QRhiTextureRenderTargetDescriptionC1ERK19QRhiColorAttachment(
    const QRhiColorAttachment *colorAttachment) {
  return new QRhiTextureRenderTargetDescription(*colorAttachment);
}

//  QRhiTextureRenderTargetDescription::QRhiTextureRenderTargetDescription(co
//      nst QRhiColorAttachment &colorAttachment, QRhiRenderBuffer
//      *depthStencilBuffer)
extern "C" Q_DECL_EXPORT
QRhiTextureRenderTargetDescription *ritual_ZN34QRhiTextureRenderTargetDescriptionC1ERK19QRhiColorAttachmentP16QRhiRenderBuffer(
    const QRhiColorAttachment *colorAttachment,
    QRhiRenderBuffer *depthStencilBuffer) {
  return new QRhiTextureRenderTargetDescription(
      *colorAttachment,
      depthStencilBuffer);
}

//  QRhiTextureRenderTargetDescription::QRhiTextureRenderTargetDescription(co
//      nst QRhiColorAttachment &colorAttachment, QRhiTexture *depthTexture)
extern "C" Q_DECL_EXPORT
QRhiTextureRenderTargetDescription *ritual_ZN34QRhiTextureRenderTargetDescriptionC1ERK19QRhiColorAttachmentP11QRhiTexture(
    const QRhiColorAttachment *colorAttachment,
    QRhiTexture *depthTexture) {
  return new QRhiTextureRenderTargetDescription(
      *colorAttachment,
      depthTexture);
}

//  void QRhiTextureRenderTargetDescription::setColorAttachments(std::initial
//      izer_list<QRhiColorAttachment> list)
extern "C" Q_DECL_EXPORT
void ritual_ZN34QRhiTextureRenderTargetDescription19setColorAttachmentsESt16initializer_listI19QRhiColorAttachmentE(
    QRhiTextureRenderTargetDescription *self,
    const std::initializer_list<QRhiColorAttachment> *list) {
  self->setColorAttachments(*list);
}

//  const QRhiColorAttachment
//      *QRhiTextureRenderTargetDescription::cbeginColorAttachments() const
extern "C" Q_DECL_EXPORT
const QRhiColorAttachment *ritual_ZNK34QRhiTextureRenderTargetDescription22cbeginColorAttachmentsEv(
    const QRhiTextureRenderTargetDescription *self) {
  return self->cbeginColorAttachments();
}

//  const QRhiColorAttachment
//      *QRhiTextureRenderTargetDescription::cendColorAttachments() const
extern "C" Q_DECL_EXPORT
const QRhiColorAttachment *ritual_ZNK34QRhiTextureRenderTargetDescription20cendColorAttachmentsEv(
    const QRhiTextureRenderTargetDescription *self) {
  return self->cendColorAttachments();
}

//  const QRhiColorAttachment
//      *QRhiTextureRenderTargetDescription::colorAttachmentAt(qsizetype
//      index) const
extern "C" Q_DECL_EXPORT
const QRhiColorAttachment *ritual_ZNK34QRhiTextureRenderTargetDescription17colorAttachmentAtEx(
    const QRhiTextureRenderTargetDescription *self,
    qsizetype index) {
  return self->colorAttachmentAt(index);
}

//  qsizetype QRhiTextureRenderTargetDescription::colorAttachmentCount()
//      const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK34QRhiTextureRenderTargetDescription20colorAttachmentCountEv(
    const QRhiTextureRenderTargetDescription *self) {
  return self->colorAttachmentCount();
}

//  QRhiRenderBuffer
//      *QRhiTextureRenderTargetDescription::depthStencilBuffer() const
extern "C" Q_DECL_EXPORT
QRhiRenderBuffer *ritual_ZNK34QRhiTextureRenderTargetDescription18depthStencilBufferEv(
    const QRhiTextureRenderTargetDescription *self) {
  return self->depthStencilBuffer();
}

//  void QRhiTextureRenderTargetDescription::setDepthStencilBuffer(QRhiRender
//      Buffer *renderBuffer)
extern "C" Q_DECL_EXPORT
void ritual_ZN34QRhiTextureRenderTargetDescription21setDepthStencilBufferEP16QRhiRenderBuffer(
    QRhiTextureRenderTargetDescription *self,
    QRhiRenderBuffer *renderBuffer) {
  self->setDepthStencilBuffer(renderBuffer);
}

//  QRhiTexture *QRhiTextureRenderTargetDescription::depthTexture() const
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_ZNK34QRhiTextureRenderTargetDescription12depthTextureEv(
    const QRhiTextureRenderTargetDescription *self) {
  return self->depthTexture();
}

//  void QRhiTextureRenderTargetDescription::setDepthTexture(QRhiTexture
//      *texture)
extern "C" Q_DECL_EXPORT
void ritual_ZN34QRhiTextureRenderTargetDescription15setDepthTextureEP11QRhiTexture(
    QRhiTextureRenderTargetDescription *self,
    QRhiTexture *texture) {
  self->setDepthTexture(texture);
}

//  int QRhiTextureRenderTargetDescription::depthLayer() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK34QRhiTextureRenderTargetDescription10depthLayerEv(
    const QRhiTextureRenderTargetDescription *self) {
  return self->depthLayer();
}

//  void QRhiTextureRenderTargetDescription::setDepthLayer(int depthLayer)
extern "C" Q_DECL_EXPORT
void ritual_ZN34QRhiTextureRenderTargetDescription13setDepthLayerEi(
    QRhiTextureRenderTargetDescription *self,
    int depthLayer) {
  self->setDepthLayer(depthLayer);
}

//  QRhiTexture *QRhiTextureRenderTargetDescription::depthResolveTexture()
//      const
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_ZNK34QRhiTextureRenderTargetDescription19depthResolveTextureEv(
    const QRhiTextureRenderTargetDescription *self) {
  return self->depthResolveTexture();
}

//  void
//      QRhiTextureRenderTargetDescription::setDepthResolveTexture(QRhiTextur
//      e *tex)
extern "C" Q_DECL_EXPORT
void ritual_ZN34QRhiTextureRenderTargetDescription22setDepthResolveTextureEP11QRhiTexture(
    QRhiTextureRenderTargetDescription *self,
    QRhiTexture *tex) {
  self->setDepthResolveTexture(tex);
}

//  QRhiShadingRateMap *QRhiTextureRenderTargetDescription::shadingRateMap()
//      const
extern "C" Q_DECL_EXPORT
QRhiShadingRateMap *ritual_ZNK34QRhiTextureRenderTargetDescription14shadingRateMapEv(
    const QRhiTextureRenderTargetDescription *self) {
  return self->shadingRateMap();
}

//  void
//      QRhiTextureRenderTargetDescription::setShadingRateMap(QRhiShadingRate
//      Map *map)
extern "C" Q_DECL_EXPORT
void ritual_ZN34QRhiTextureRenderTargetDescription17setShadingRateMapEP18QRhiShadingRateMap(
    QRhiTextureRenderTargetDescription *self,
    QRhiShadingRateMap *map) {
  self->setShadingRateMap(map);
}

//  QRhiTextureRenderTargetDescription::~QRhiTextureRenderTargetDescription()
extern "C" Q_DECL_EXPORT
void ritual_ZN34QRhiTextureRenderTargetDescriptionD1Ev(
    QRhiTextureRenderTargetDescription *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QRhiTextureRenderTargetDescription::QRhiTextureRenderTargetDescription(co
//      nst QRhiTextureRenderTargetDescription &other)
extern "C" Q_DECL_EXPORT
QRhiTextureRenderTargetDescription *ritual_ZN34QRhiTextureRenderTargetDescriptionC1ERKS_(
    const QRhiTextureRenderTargetDescription *other) {
  return new QRhiTextureRenderTargetDescription(*other);
}

//  reads the data member QRhiRenderBuffer *
//      QRhiTextureRenderTargetDescription::m_depthStencilBuffer
extern "C" Q_DECL_EXPORT
QRhiRenderBuffer *ritual_get_34QRhiTextureRenderTargetDescription20m_depthStencilBuffer(
    QRhiTextureRenderTargetDescription *self) {
  return self->m_depthStencilBuffer;
}

//  writes the data member QRhiRenderBuffer *
//      QRhiTextureRenderTargetDescription::m_depthStencilBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_34QRhiTextureRenderTargetDescription20m_depthStencilBuffer(
    QRhiTextureRenderTargetDescription *self,
    QRhiRenderBuffer *value) {
  self->m_depthStencilBuffer = value;
}

//  reads the data member QRhiTexture *
//      QRhiTextureRenderTargetDescription::m_depthTexture
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_get_34QRhiTextureRenderTargetDescription14m_depthTexture(
    QRhiTextureRenderTargetDescription *self) {
  return self->m_depthTexture;
}

//  writes the data member QRhiTexture *
//      QRhiTextureRenderTargetDescription::m_depthTexture
extern "C" Q_DECL_EXPORT
void ritual_set_34QRhiTextureRenderTargetDescription14m_depthTexture(
    QRhiTextureRenderTargetDescription *self,
    QRhiTexture *value) {
  self->m_depthTexture = value;
}

//  reads the data member QRhiTexture *
//      QRhiTextureRenderTargetDescription::m_depthResolveTexture
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_get_34QRhiTextureRenderTargetDescription21m_depthResolveTexture(
    QRhiTextureRenderTargetDescription *self) {
  return self->m_depthResolveTexture;
}

//  writes the data member QRhiTexture *
//      QRhiTextureRenderTargetDescription::m_depthResolveTexture
extern "C" Q_DECL_EXPORT
void ritual_set_34QRhiTextureRenderTargetDescription21m_depthResolveTexture(
    QRhiTextureRenderTargetDescription *self,
    QRhiTexture *value) {
  self->m_depthResolveTexture = value;
}

//  reads the data member QRhiShadingRateMap *
//      QRhiTextureRenderTargetDescription::m_shadingRateMap
extern "C" Q_DECL_EXPORT
QRhiShadingRateMap *ritual_get_34QRhiTextureRenderTargetDescription16m_shadingRateMap(
    QRhiTextureRenderTargetDescription *self) {
  return self->m_shadingRateMap;
}

//  writes the data member QRhiShadingRateMap *
//      QRhiTextureRenderTargetDescription::m_shadingRateMap
extern "C" Q_DECL_EXPORT
void ritual_set_34QRhiTextureRenderTargetDescription16m_shadingRateMap(
    QRhiTextureRenderTargetDescription *self,
    QRhiShadingRateMap *value) {
  self->m_shadingRateMap = value;
}

//  reads the data member int
//      QRhiTextureRenderTargetDescription::m_depthLayer
extern "C" Q_DECL_EXPORT
int ritual_get_34QRhiTextureRenderTargetDescription12m_depthLayer(
    QRhiTextureRenderTargetDescription *self) {
  return self->m_depthLayer;
}

//  writes the data member int
//      QRhiTextureRenderTargetDescription::m_depthLayer
extern "C" Q_DECL_EXPORT
void ritual_set_34QRhiTextureRenderTargetDescription12m_depthLayer(
    QRhiTextureRenderTargetDescription *self,
    int value) {
  self->m_depthLayer = value;
}

//  QRhiTextureRenderTargetDescription::setColorAttachments<InputIterator>(
//  first, last), written by hand on 2026-12-06. Python hands the addresses
//  of the objects of one iterable and their count; Qt's template runs over
//  copies made here and copies each into Qt's own container, so Python
//  keeps its own. The copies are made first: Qt's template empties its
//  container before it reads, and an object handed over may live in that
//  very container, as one that 'colorAttachmentAt' gave.
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_set_color_attachments(
    QRhiTextureRenderTargetDescription *self,
    const QRhiColorAttachment *const *items,
    qsizetype count) {
  QVarLengthArray<QRhiColorAttachment, 8> copies;
  for (qsizetype i = 0; i < count; ++i)
    copies.append(*items[i]);
  self->setColorAttachments(copies.cbegin(), copies.cend());
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRhiTextureRenderTargetDescription, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiTextureRenderTargetDescription() {
  return new QMetaType(QMetaType::fromType<QRhiTextureRenderTargetDescription>());
}
