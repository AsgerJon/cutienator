//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendercommands_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrendercommands_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <QtQuick3DUtils/QtQuick3DUtils>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DUtils/private/qssgrenderbasetypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGColorAttachment::QSSGColorAttachment(const QByteArray &name)
extern "C" Q_DECL_EXPORT
QSSGColorAttachment *ritual_ZN19QSSGColorAttachmentC1ERK10QByteArray(
    const QByteArray *name) {
  return new QSSGColorAttachment(*name);
}

//  void QSSGColorAttachment::addDebug(QDebug &stream) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK19QSSGColorAttachment8addDebugER6QDebug(
    const QSSGColorAttachment *self,
    QDebug *stream) {
  self->addDebug(*stream);
}

//  QSSGRenderTextureFormat QSSGColorAttachment::format() const
extern "C" Q_DECL_EXPORT
QSSGRenderTextureFormat *ritual_ZNK19QSSGColorAttachment6formatEv(
    const QSSGColorAttachment *self) {
  return new QSSGRenderTextureFormat(self->format());
}

//  QSSGColorAttachment::QSSGColorAttachment(const QByteArray &name,
//      CommandType type)
extern "C" Q_DECL_EXPORT
QSSGColorAttachment *ritual_ZN19QSSGColorAttachmentC1ERK10QByteArray11CommandType(
    const QByteArray *name,
    CommandType type) {
  return new QSSGColorAttachment(*name, type);
}

//  QSSGColorAttachment::~QSSGColorAttachment()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGColorAttachmentD1Ev(QSSGColorAttachment *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGColorAttachment::QSSGColorAttachment(const QSSGColorAttachment
//      &other)
extern "C" Q_DECL_EXPORT
QSSGColorAttachment *ritual_ZN19QSSGColorAttachmentC1ERKS_(
    const QSSGColorAttachment *other) {
  return new QSSGColorAttachment(*other);
}

//  reads the data member QByteArray QSSGColorAttachment::m_name
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_19QSSGColorAttachment6m_name(
    QSSGColorAttachment *self) {
  return &self->m_name;
}

//  writes the data member QByteArray QSSGColorAttachment::m_name
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGColorAttachment6m_name(
    QSSGColorAttachment *self,
    const QByteArray *value) {
  self->m_name = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  reads the data member QSSGAllocateTexturePtr
//      QSSGColorAttachment::m_textureCmd
extern "C" Q_DECL_EXPORT
std::shared_ptr<QSSGAllocateTexture> *ritual_get_19QSSGColorAttachment12m_textureCmd(
    QSSGColorAttachment *self) {
  return new std::shared_ptr<QSSGAllocateTexture>(self->m_textureCmd);
}

//  writes the data member QSSGAllocateTexturePtr
//      QSSGColorAttachment::m_textureCmd
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGColorAttachment12m_textureCmd(
    QSSGColorAttachment *self,
    const std::shared_ptr<QSSGAllocateTexture> *value) {
  self->m_textureCmd = value ? *value : std::shared_ptr<QSSGAllocateTexture>();
}

//  a std::shared_ptr<QSSGAllocateTexture> Python holds (get)
extern "C" Q_DECL_EXPORT
QSSGAllocateTexture *ritual_get_QSSGColorAttachment__ssp_QSSGAllocateTexture(
    std::shared_ptr<QSSGAllocateTexture> *self) {
  return self->get();
}

//  a std::shared_ptr<QSSGAllocateTexture> Python holds (share)
extern "C" Q_DECL_EXPORT
std::shared_ptr<QSSGAllocateTexture> *ritual_share_QSSGColorAttachment__ssp_QSSGAllocateTexture(
    QSSGAllocateTexture *self) {
  return new std::shared_ptr<QSSGAllocateTexture>(self);
}

//  a std::shared_ptr<QSSGAllocateTexture> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_QSSGColorAttachment__ssp_QSSGAllocateTexture(
    std::shared_ptr<QSSGAllocateTexture> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGColorAttachment, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGColorAttachment() {
  return new QMetaType(QMetaType::fromType<QSSGColorAttachment>());
}
