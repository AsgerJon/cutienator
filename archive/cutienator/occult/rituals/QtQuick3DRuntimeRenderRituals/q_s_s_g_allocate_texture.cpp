//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendercommands_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrendercommands_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DUtils/QtQuick3DUtils>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DUtils/private/qssgrenderbasetypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGAllocateTexture::QSSGAllocateTexture()
extern "C" Q_DECL_EXPORT
QSSGAllocateTexture *ritual_ZN19QSSGAllocateTextureC1Ev() {
  return new QSSGAllocateTexture();
}

//  QSSGAllocateTexture::QSSGAllocateTexture(QSSGRenderTextureFormat
//      inFormat)
extern "C" Q_DECL_EXPORT
QSSGAllocateTexture *ritual_ZN19QSSGAllocateTextureC1E23QSSGRenderTextureFormat(
    const QSSGRenderTextureFormat *inFormat) {
  return new QSSGAllocateTexture(*inFormat);
}

//  const QSSGManagedRhiTexturePtr &QSSGAllocateTexture::texture() const
extern "C" Q_DECL_EXPORT
const QSSGManagedRhiTexturePtr *ritual_ZNK19QSSGAllocateTexture7textureEv(
    const QSSGAllocateTexture *self) {
  return &(self->texture());
}

//  void QSSGAllocateTexture::setTexture(const QSSGManagedRhiTexturePtr &tex)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGAllocateTexture10setTextureERKSt10unique_ptrI21QSSGManagedRhiTextureSt14default_deleteIS1_EE(
    QSSGAllocateTexture *self,
    const QSSGManagedRhiTexturePtr *tex) {
  self->setTexture(*tex);
}

//  QSSGRenderTextureFormat QSSGAllocateTexture::format() const
extern "C" Q_DECL_EXPORT
QSSGRenderTextureFormat *ritual_ZNK19QSSGAllocateTexture6formatEv(
    const QSSGAllocateTexture *self) {
  return new QSSGRenderTextureFormat(self->format());
}

//  void QSSGAllocateTexture::setFormat(QSSGRenderTextureFormat format)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGAllocateTexture9setFormatE23QSSGRenderTextureFormat(
    QSSGAllocateTexture *self,
    const QSSGRenderTextureFormat *format) {
  self->setFormat(*format);
}

//  void QSSGAllocateTexture::addDebug(QDebug &stream) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK19QSSGAllocateTexture8addDebugER6QDebug(
    const QSSGAllocateTexture *self,
    QDebug *stream) {
  self->addDebug(*stream);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QSSGRenderTextureFormat
//      QSSGAllocateTexture::m_format
extern "C" Q_DECL_EXPORT
QSSGRenderTextureFormat *ritual_get_19QSSGAllocateTexture8m_format(
    QSSGAllocateTexture *self) {
  return &self->m_format;
}

//  writes the data member QSSGRenderTextureFormat
//      QSSGAllocateTexture::m_format
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGAllocateTexture8m_format(
    QSSGAllocateTexture *self,
    const QSSGRenderTextureFormat *value) {
  self->m_format = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGAllocateTexture, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGAllocateTexture() {
  return new QMetaType(QMetaType::fromType<QSSGAllocateTexture>());
}
