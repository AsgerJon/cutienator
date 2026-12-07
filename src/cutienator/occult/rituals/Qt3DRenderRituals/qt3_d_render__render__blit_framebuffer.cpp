//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/blitframebuffer_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/blitframebuffer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/qnodeid.h>
#include <QtCore/qrect.h>

//  Qt3DRender::Render::BlitFramebuffer::BlitFramebuffer()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::BlitFramebuffer *ritual_ZN10Qt3DRender6Render15BlitFramebufferC1Ev() {
  return new Qt3DRender::Render::BlitFramebuffer();
}

//  void Qt3DRender::Render::BlitFramebuffer::syncFromFrontEnd(const
//      Qt3DCore::QNode *frontEnd, bool firstTime)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render15BlitFramebuffer16syncFromFrontEndEPKN8Qt3DCore5QNodeEb(
    Qt3DRender::Render::BlitFramebuffer *self,
    const Qt3DCore::QNode *frontEnd,
    bool firstTime) {
  self->syncFromFrontEnd(frontEnd, firstTime);
}

//  Qt3DCore::QNodeId
//      Qt3DRender::Render::BlitFramebuffer::sourceRenderTargetId() const
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_ZNK10Qt3DRender6Render15BlitFramebuffer20sourceRenderTargetIdEv(
    const Qt3DRender::Render::BlitFramebuffer *self) {
  return new Qt3DCore::QNodeId(self->sourceRenderTargetId());
}

//  Qt3DCore::QNodeId
//      Qt3DRender::Render::BlitFramebuffer::destinationRenderTargetId()
//      const
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_ZNK10Qt3DRender6Render15BlitFramebuffer25destinationRenderTargetIdEv(
    const Qt3DRender::Render::BlitFramebuffer *self) {
  return new Qt3DCore::QNodeId(self->destinationRenderTargetId());
}

//  QRect Qt3DRender::Render::BlitFramebuffer::sourceRect() const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK10Qt3DRender6Render15BlitFramebuffer10sourceRectEv(
    const Qt3DRender::Render::BlitFramebuffer *self) {
  return new QRect(self->sourceRect());
}

//  QRect Qt3DRender::Render::BlitFramebuffer::destinationRect() const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK10Qt3DRender6Render15BlitFramebuffer15destinationRectEv(
    const Qt3DRender::Render::BlitFramebuffer *self) {
  return new QRect(self->destinationRect());
}

//  Qt3DRender::QRenderTargetOutput::AttachmentPoint
//      Qt3DRender::Render::BlitFramebuffer::sourceAttachmentPoint() const
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderTargetOutput::AttachmentPoint ritual_ZNK10Qt3DRender6Render15BlitFramebuffer21sourceAttachmentPointEv(
    const Qt3DRender::Render::BlitFramebuffer *self) {
  return self->sourceAttachmentPoint();
}

//  Qt3DRender::QRenderTargetOutput::AttachmentPoint
//      Qt3DRender::Render::BlitFramebuffer::destinationAttachmentPoint()
//      const
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderTargetOutput::AttachmentPoint ritual_ZNK10Qt3DRender6Render15BlitFramebuffer26destinationAttachmentPointEv(
    const Qt3DRender::Render::BlitFramebuffer *self) {
  return self->destinationAttachmentPoint();
}

//  QBlitFramebuffer::InterpolationMethod
//      Qt3DRender::Render::BlitFramebuffer::interpolationMethod() const
extern "C" Q_DECL_EXPORT
Qt3DRender::QBlitFramebuffer::InterpolationMethod ritual_ZNK10Qt3DRender6Render15BlitFramebuffer19interpolationMethodEv(
    const Qt3DRender::Render::BlitFramebuffer *self) {
  return self->interpolationMethod();
}

//  void Qt3DRender::Render::BlitFramebuffer::syncFromFrontEnd(const
//      Qt3DCore::QNode *frontEnd, bool firstTime)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10Qt3DRender6Render15BlitFramebuffer16syncFromFrontEndEPKN8Qt3DCore5QNodeEb(
    Qt3DRender::Render::BlitFramebuffer *self,
    const Qt3DCore::QNode *frontEnd,
    bool firstTime) {
  self->Qt3DRender::Render::BlitFramebuffer::syncFromFrontEnd(
      frontEnd,
      firstTime);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member Qt3DCore::QNodeId
//      Qt3DRender::Render::BlitFramebuffer::m_sourceRenderTargetId
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_get_10Qt3DRender6Render15BlitFramebuffer22m_sourceRenderTargetId(
    Qt3DRender::Render::BlitFramebuffer *self) {
  return &self->m_sourceRenderTargetId;
}

//  writes the data member Qt3DCore::QNodeId
//      Qt3DRender::Render::BlitFramebuffer::m_sourceRenderTargetId
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render15BlitFramebuffer22m_sourceRenderTargetId(
    Qt3DRender::Render::BlitFramebuffer *self,
    const Qt3DCore::QNodeId *value) {
  self->m_sourceRenderTargetId = *value;
}

//  reads the data member Qt3DCore::QNodeId
//      Qt3DRender::Render::BlitFramebuffer::m_destinationRenderTargetId
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_get_10Qt3DRender6Render15BlitFramebuffer27m_destinationRenderTargetId(
    Qt3DRender::Render::BlitFramebuffer *self) {
  return &self->m_destinationRenderTargetId;
}

//  writes the data member Qt3DCore::QNodeId
//      Qt3DRender::Render::BlitFramebuffer::m_destinationRenderTargetId
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render15BlitFramebuffer27m_destinationRenderTargetId(
    Qt3DRender::Render::BlitFramebuffer *self,
    const Qt3DCore::QNodeId *value) {
  self->m_destinationRenderTargetId = *value;
}

//  reads the data member QRect
//      Qt3DRender::Render::BlitFramebuffer::m_sourceRect
extern "C" Q_DECL_EXPORT
QRect *ritual_get_10Qt3DRender6Render15BlitFramebuffer12m_sourceRect(
    Qt3DRender::Render::BlitFramebuffer *self) {
  return &self->m_sourceRect;
}

//  writes the data member QRect
//      Qt3DRender::Render::BlitFramebuffer::m_sourceRect
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render15BlitFramebuffer12m_sourceRect(
    Qt3DRender::Render::BlitFramebuffer *self,
    const QRect *value) {
  self->m_sourceRect = *value;
}

//  reads the data member QRect
//      Qt3DRender::Render::BlitFramebuffer::m_destinationRect
extern "C" Q_DECL_EXPORT
QRect *ritual_get_10Qt3DRender6Render15BlitFramebuffer17m_destinationRect(
    Qt3DRender::Render::BlitFramebuffer *self) {
  return &self->m_destinationRect;
}

//  writes the data member QRect
//      Qt3DRender::Render::BlitFramebuffer::m_destinationRect
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render15BlitFramebuffer17m_destinationRect(
    Qt3DRender::Render::BlitFramebuffer *self,
    const QRect *value) {
  self->m_destinationRect = *value;
}

//  reads the data member Qt3DRender::QRenderTargetOutput::AttachmentPoint
//      Qt3DRender::Render::BlitFramebuffer::m_sourceAttachmentPoint
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderTargetOutput::AttachmentPoint ritual_get_10Qt3DRender6Render15BlitFramebuffer23m_sourceAttachmentPoint(
    Qt3DRender::Render::BlitFramebuffer *self) {
  return self->m_sourceAttachmentPoint;
}

//  writes the data member Qt3DRender::QRenderTargetOutput::AttachmentPoint
//      Qt3DRender::Render::BlitFramebuffer::m_sourceAttachmentPoint
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render15BlitFramebuffer23m_sourceAttachmentPoint(
    Qt3DRender::Render::BlitFramebuffer *self,
    Qt3DRender::QRenderTargetOutput::AttachmentPoint value) {
  self->m_sourceAttachmentPoint = value;
}

//  reads the data member Qt3DRender::QRenderTargetOutput::AttachmentPoint
//      Qt3DRender::Render::BlitFramebuffer::m_destinationAttachmentPoint
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderTargetOutput::AttachmentPoint ritual_get_10Qt3DRender6Render15BlitFramebuffer28m_destinationAttachmentPoint(
    Qt3DRender::Render::BlitFramebuffer *self) {
  return self->m_destinationAttachmentPoint;
}

//  writes the data member Qt3DRender::QRenderTargetOutput::AttachmentPoint
//      Qt3DRender::Render::BlitFramebuffer::m_destinationAttachmentPoint
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render15BlitFramebuffer28m_destinationAttachmentPoint(
    Qt3DRender::Render::BlitFramebuffer *self,
    Qt3DRender::QRenderTargetOutput::AttachmentPoint value) {
  self->m_destinationAttachmentPoint = value;
}

//  reads the data member QBlitFramebuffer::InterpolationMethod
//      Qt3DRender::Render::BlitFramebuffer::m_interpolationMethod
extern "C" Q_DECL_EXPORT
Qt3DRender::QBlitFramebuffer::InterpolationMethod ritual_get_10Qt3DRender6Render15BlitFramebuffer21m_interpolationMethod(
    Qt3DRender::Render::BlitFramebuffer *self) {
  return self->m_interpolationMethod;
}

//  writes the data member QBlitFramebuffer::InterpolationMethod
//      Qt3DRender::Render::BlitFramebuffer::m_interpolationMethod
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render15BlitFramebuffer21m_interpolationMethod(
    Qt3DRender::Render::BlitFramebuffer *self,
    Qt3DRender::QBlitFramebuffer::InterpolationMethod value) {
  self->m_interpolationMethod = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::BlitFramebuffer, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_BlitFramebuffer() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::BlitFramebuffer>());
}
