//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderableimage_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrenderableimage_p.h>
#include <QtQuick3DRuntimeRender/private/qssgrenderimagetexture_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRenderableImage::QSSGRenderableImage(Type inMapType, const
//      QSSGRenderImage &inImageNode, const QSSGRenderImageTexture
//      &inTexture)
extern "C" Q_DECL_EXPORT
QSSGRenderableImage *ritual_ZN19QSSGRenderableImageC1ENS_4TypeERK15QSSGRenderImageRK22QSSGRenderImageTexture(
    QSSGRenderableImage::Type inMapType,
    const QSSGRenderImage *inImageNode,
    const QSSGRenderImageTexture *inTexture) {
  return new QSSGRenderableImage(inMapType, *inImageNode, *inTexture);
}

//  QSSGRenderableImage::~QSSGRenderableImage()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSSGRenderableImageD1Ev(QSSGRenderableImage *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGRenderableImage::QSSGRenderableImage(const QSSGRenderableImage
//      &other)
extern "C" Q_DECL_EXPORT
QSSGRenderableImage *ritual_ZN19QSSGRenderableImageC1ERKS_(
    const QSSGRenderableImage *other) {
  return new QSSGRenderableImage(*other);
}

//  reads the data member const QSSGRenderImage &
//      QSSGRenderableImage::m_imageNode
extern "C" Q_DECL_EXPORT
const QSSGRenderImage *ritual_get_19QSSGRenderableImage11m_imageNode(
    QSSGRenderableImage *self) {
  return &(self->m_imageNode);
}

//  reads the data member QSSGRenderImageTexture
//      QSSGRenderableImage::m_texture
extern "C" Q_DECL_EXPORT
QSSGRenderImageTexture *ritual_get_19QSSGRenderableImage9m_texture(
    QSSGRenderableImage *self) {
  return &self->m_texture;
}

//  writes the data member QSSGRenderImageTexture
//      QSSGRenderableImage::m_texture
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRenderableImage9m_texture(
    QSSGRenderableImage *self,
    const QSSGRenderImageTexture *value) {
  self->m_texture = *value;
}

//  reads the data member QSSGRenderableImage *
//      QSSGRenderableImage::m_nextImage
extern "C" Q_DECL_EXPORT
QSSGRenderableImage *ritual_get_19QSSGRenderableImage11m_nextImage(
    QSSGRenderableImage *self) {
  return self->m_nextImage;
}

//  writes the data member QSSGRenderableImage *
//      QSSGRenderableImage::m_nextImage
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRenderableImage11m_nextImage(
    QSSGRenderableImage *self,
    QSSGRenderableImage *value) {
  self->m_nextImage = value;
}

//  reads the data member Type QSSGRenderableImage::m_mapType
extern "C" Q_DECL_EXPORT
QSSGRenderableImage::Type ritual_get_19QSSGRenderableImage9m_mapType(
    QSSGRenderableImage *self) {
  return self->m_mapType;
}

//  writes the data member Type QSSGRenderableImage::m_mapType
extern "C" Q_DECL_EXPORT
void ritual_set_19QSSGRenderableImage9m_mapType(
    QSSGRenderableImage *self,
    QSSGRenderableImage::Type value) {
  self->m_mapType = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRenderableImage, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRenderableImage() {
  return new QMetaType(QMetaType::fromType<QSSGRenderableImage>());
}
