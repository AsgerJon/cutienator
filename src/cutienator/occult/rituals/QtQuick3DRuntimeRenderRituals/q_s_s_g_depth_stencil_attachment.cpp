//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendercommands_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrendercommands_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGDepthStencilAttachment::QSSGDepthStencilAttachment()
extern "C" Q_DECL_EXPORT
QSSGDepthStencilAttachment *ritual_ZN26QSSGDepthStencilAttachmentC1Ev() {
  return new QSSGDepthStencilAttachment();
}

//  void QSSGDepthStencilAttachment::addDebug(QDebug &stream) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK26QSSGDepthStencilAttachment8addDebugER6QDebug(
    const QSSGDepthStencilAttachment *self,
    QDebug *stream) {
  self->addDebug(*stream);
}

//  QSSGDepthStencilAttachment::~QSSGDepthStencilAttachment()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QSSGDepthStencilAttachmentD1Ev(
    QSSGDepthStencilAttachment *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGDepthStencilAttachment::QSSGDepthStencilAttachment(const
//      QSSGDepthStencilAttachment &other)
extern "C" Q_DECL_EXPORT
QSSGDepthStencilAttachment *ritual_ZN26QSSGDepthStencilAttachmentC1ERKS_(
    const QSSGDepthStencilAttachment *other) {
  return new QSSGDepthStencilAttachment(*other);
}

//  reads the data member QRhiTexture::Format
//      QSSGDepthStencilAttachment::m_format
extern "C" Q_DECL_EXPORT
QRhiTexture::Format ritual_get_26QSSGDepthStencilAttachment8m_format(
    QSSGDepthStencilAttachment *self) {
  return self->m_format;
}

//  writes the data member QRhiTexture::Format
//      QSSGDepthStencilAttachment::m_format
extern "C" Q_DECL_EXPORT
void ritual_set_26QSSGDepthStencilAttachment8m_format(
    QSSGDepthStencilAttachment *self,
    QRhiTexture::Format value) {
  self->m_format = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGDepthStencilAttachment, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGDepthStencilAttachment() {
  return new QMetaType(QMetaType::fromType<QSSGDepthStencilAttachment>());
}
