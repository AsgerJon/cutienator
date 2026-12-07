//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/attachmentpack_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/attachmentpack_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DRender::Render::AttachmentPack::AttachmentPack()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::AttachmentPack *ritual_ZN10Qt3DRender6Render14AttachmentPackC1Ev() {
  return new Qt3DRender::Render::AttachmentPack();
}

//  Qt3DRender::Render::AttachmentPack::AttachmentPack(const RenderTarget
//      *target, AttachmentManager *attachmentManager, const
//      QList<QRenderTargetOutput::AttachmentPoint> &drawBuffers)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::AttachmentPack *ritual_ZN10Qt3DRender6Render14AttachmentPackC1EPKNS0_12RenderTargetEPNS0_17AttachmentManagerERK5QListINS_19QRenderTargetOutput15AttachmentPointEE(
    const Qt3DRender::Render::RenderTarget *target,
    Qt3DRender::Render::AttachmentManager *attachmentManager,
    const QList<Qt3DRender::QRenderTargetOutput::AttachmentPoint> *drawBuffers) {
  return new Qt3DRender::Render::AttachmentPack(
      target,
      attachmentManager,
      *drawBuffers);
}

//  const std::vector<Attachment>
//      &Qt3DRender::Render::AttachmentPack::attachments() const
extern "C" Q_DECL_EXPORT
const std::vector<Qt3DRender::Render::Attachment> *ritual_ZNK10Qt3DRender6Render14AttachmentPack11attachmentsEv(
    const Qt3DRender::Render::AttachmentPack *self) {
  return &(self->attachments());
}

//  const std::vector<QRenderTargetOutput::AttachmentPoint>
//      &Qt3DRender::Render::AttachmentPack::getDrawBuffers() const
extern "C" Q_DECL_EXPORT
const std::vector<Qt3DRender::QRenderTargetOutput::AttachmentPoint> *ritual_ZNK10Qt3DRender6Render14AttachmentPack14getDrawBuffersEv(
    const Qt3DRender::Render::AttachmentPack *self) {
  return &(self->getDrawBuffers());
}

//  int Qt3DRender::Render::AttachmentPack::getDrawBufferIndex(QRenderTargetO
//      utput::AttachmentPoint attachmentPoint) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10Qt3DRender6Render14AttachmentPack18getDrawBufferIndexENS_19QRenderTargetOutput15AttachmentPointE(
    const Qt3DRender::Render::AttachmentPack *self,
    Qt3DRender::QRenderTargetOutput::AttachmentPoint attachmentPoint) {
  return self->getDrawBufferIndex(attachmentPoint);
}

//  Qt3DRender::Render::AttachmentPack::~AttachmentPack()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render14AttachmentPackD1Ev(
    Qt3DRender::Render::AttachmentPack *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DRender::Render::AttachmentPack::AttachmentPack(const
//      Qt3DRender::Render::AttachmentPack &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::AttachmentPack *ritual_ZN10Qt3DRender6Render14AttachmentPackC1ERKS1_(
    const Qt3DRender::Render::AttachmentPack *other) {
  return new Qt3DRender::Render::AttachmentPack(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::AttachmentPack, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_AttachmentPack() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::AttachmentPack>());
}
