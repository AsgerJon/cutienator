//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendercommands_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrendercommands_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>

//  QSSGDepthTextureAttachment::QSSGDepthTextureAttachment(const QByteArray
//      &name)
extern "C" Q_DECL_EXPORT
QSSGDepthTextureAttachment *ritual_ZN26QSSGDepthTextureAttachmentC1ERK10QByteArray(
    const QByteArray *name) {
  return new QSSGDepthTextureAttachment(*name);
}

//  void QSSGDepthTextureAttachment::addDebug(QDebug &stream) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK26QSSGDepthTextureAttachment8addDebugER6QDebug(
    const QSSGDepthTextureAttachment *self,
    QDebug *stream) {
  self->addDebug(*stream);
}

//  QSSGDepthTextureAttachment::~QSSGDepthTextureAttachment()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QSSGDepthTextureAttachmentD1Ev(
    QSSGDepthTextureAttachment *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGDepthTextureAttachment::QSSGDepthTextureAttachment(const
//      QSSGDepthTextureAttachment &other)
extern "C" Q_DECL_EXPORT
QSSGDepthTextureAttachment *ritual_ZN26QSSGDepthTextureAttachmentC1ERKS_(
    const QSSGDepthTextureAttachment *other) {
  return new QSSGDepthTextureAttachment(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGDepthTextureAttachment, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGDepthTextureAttachment() {
  return new QMetaType(QMetaType::fromType<QSSGDepthTextureAttachment>());
}
