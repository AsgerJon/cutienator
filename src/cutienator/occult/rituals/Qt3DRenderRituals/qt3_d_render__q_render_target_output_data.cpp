//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qrendertargetoutput_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qrendertargetoutput_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DRender::QRenderTargetOutputData::~QRenderTargetOutputData()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender23QRenderTargetOutputDataD1Ev(
    Qt3DRender::QRenderTargetOutputData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <Qt3DCore/qnodeid.h>

//  Qt3DRender::QRenderTargetOutputData::QRenderTargetOutputData()
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderTargetOutputData *ritual_ZN10Qt3DRender23QRenderTargetOutputDataC1Ev() {
  return new Qt3DRender::QRenderTargetOutputData();
}

//  Qt3DRender::QRenderTargetOutputData::QRenderTargetOutputData(const
//      Qt3DRender::QRenderTargetOutputData &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderTargetOutputData *ritual_ZN10Qt3DRender23QRenderTargetOutputDataC1ERKS0_(
    const Qt3DRender::QRenderTargetOutputData *other) {
  return new Qt3DRender::QRenderTargetOutputData(*other);
}

//  reads the data member Qt3DCore::QNodeId
//      Qt3DRender::QRenderTargetOutputData::textureId
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_get_10Qt3DRender23QRenderTargetOutputData9textureId(
    Qt3DRender::QRenderTargetOutputData *self) {
  return &self->textureId;
}

//  writes the data member Qt3DCore::QNodeId
//      Qt3DRender::QRenderTargetOutputData::textureId
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender23QRenderTargetOutputData9textureId(
    Qt3DRender::QRenderTargetOutputData *self,
    const Qt3DCore::QNodeId *value) {
  self->textureId = *value;
}

//  reads the data member QRenderTargetOutput::AttachmentPoint
//      Qt3DRender::QRenderTargetOutputData::attachmentPoint
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderTargetOutput::AttachmentPoint ritual_get_10Qt3DRender23QRenderTargetOutputData15attachmentPoint(
    Qt3DRender::QRenderTargetOutputData *self) {
  return self->attachmentPoint;
}

//  writes the data member QRenderTargetOutput::AttachmentPoint
//      Qt3DRender::QRenderTargetOutputData::attachmentPoint
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender23QRenderTargetOutputData15attachmentPoint(
    Qt3DRender::QRenderTargetOutputData *self,
    Qt3DRender::QRenderTargetOutput::AttachmentPoint value) {
  self->attachmentPoint = value;
}

//  reads the data member int Qt3DRender::QRenderTargetOutputData::mipLevel
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender23QRenderTargetOutputData8mipLevel(
    Qt3DRender::QRenderTargetOutputData *self) {
  return self->mipLevel;
}

//  writes the data member int Qt3DRender::QRenderTargetOutputData::mipLevel
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender23QRenderTargetOutputData8mipLevel(
    Qt3DRender::QRenderTargetOutputData *self,
    int value) {
  self->mipLevel = value;
}

//  reads the data member int Qt3DRender::QRenderTargetOutputData::layer
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender23QRenderTargetOutputData5layer(
    Qt3DRender::QRenderTargetOutputData *self) {
  return self->layer;
}

//  writes the data member int Qt3DRender::QRenderTargetOutputData::layer
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender23QRenderTargetOutputData5layer(
    Qt3DRender::QRenderTargetOutputData *self,
    int value) {
  self->layer = value;
}

//  reads the data member QAbstractTexture::CubeMapFace
//      Qt3DRender::QRenderTargetOutputData::face
extern "C" Q_DECL_EXPORT
Qt3DRender::QAbstractTexture::CubeMapFace ritual_get_10Qt3DRender23QRenderTargetOutputData4face(
    Qt3DRender::QRenderTargetOutputData *self) {
  return self->face;
}

//  writes the data member QAbstractTexture::CubeMapFace
//      Qt3DRender::QRenderTargetOutputData::face
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender23QRenderTargetOutputData4face(
    Qt3DRender::QRenderTargetOutputData *self,
    Qt3DRender::QAbstractTexture::CubeMapFace value) {
  self->face = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::QRenderTargetOutputData, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_QRenderTargetOutputData() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::QRenderTargetOutputData>());
}
