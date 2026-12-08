//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/attachmentpack_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/attachmentpack_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DRender::Render::Attachment::Attachment()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::Attachment *ritual_ZN10Qt3DRender6Render10AttachmentC1Ev() {
  return new Qt3DRender::Render::Attachment();
}

//  Qt3DRender::Render::Attachment::~Attachment()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render10AttachmentD1Ev(
    Qt3DRender::Render::Attachment *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <Qt3DCore/qnodeid.h>

//  Qt3DRender::Render::Attachment::Attachment(const
//      Qt3DRender::Render::Attachment &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::Attachment *ritual_ZN10Qt3DRender6Render10AttachmentC1ERKS1_(
    const Qt3DRender::Render::Attachment *other) {
  return new Qt3DRender::Render::Attachment(*other);
}

//  reads the data member QString Qt3DRender::Render::Attachment::m_name
extern "C" Q_DECL_EXPORT
QString *ritual_get_10Qt3DRender6Render10Attachment6m_name(
    Qt3DRender::Render::Attachment *self) {
  return new QString(self->m_name);
}

//  writes the data member QString Qt3DRender::Render::Attachment::m_name
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render10Attachment6m_name(
    Qt3DRender::Render::Attachment *self,
    const QString *value) {
  self->m_name = *value;
}

//  reads the data member int Qt3DRender::Render::Attachment::m_mipLevel
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender6Render10Attachment10m_mipLevel(
    Qt3DRender::Render::Attachment *self) {
  return self->m_mipLevel;
}

//  writes the data member int Qt3DRender::Render::Attachment::m_mipLevel
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render10Attachment10m_mipLevel(
    Qt3DRender::Render::Attachment *self,
    int value) {
  self->m_mipLevel = value;
}

//  reads the data member int Qt3DRender::Render::Attachment::m_layer
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender6Render10Attachment7m_layer(
    Qt3DRender::Render::Attachment *self) {
  return self->m_layer;
}

//  writes the data member int Qt3DRender::Render::Attachment::m_layer
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render10Attachment7m_layer(
    Qt3DRender::Render::Attachment *self,
    int value) {
  self->m_layer = value;
}

//  reads the data member Qt3DCore::QNodeId
//      Qt3DRender::Render::Attachment::m_textureUuid
extern "C" Q_DECL_EXPORT
Qt3DCore::QNodeId *ritual_get_10Qt3DRender6Render10Attachment13m_textureUuid(
    Qt3DRender::Render::Attachment *self) {
  return &self->m_textureUuid;
}

//  writes the data member Qt3DCore::QNodeId
//      Qt3DRender::Render::Attachment::m_textureUuid
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render10Attachment13m_textureUuid(
    Qt3DRender::Render::Attachment *self,
    const Qt3DCore::QNodeId *value) {
  self->m_textureUuid = *value;
}

//  reads the data member QRenderTargetOutput::AttachmentPoint
//      Qt3DRender::Render::Attachment::m_point
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderTargetOutput::AttachmentPoint ritual_get_10Qt3DRender6Render10Attachment7m_point(
    Qt3DRender::Render::Attachment *self) {
  return self->m_point;
}

//  writes the data member QRenderTargetOutput::AttachmentPoint
//      Qt3DRender::Render::Attachment::m_point
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render10Attachment7m_point(
    Qt3DRender::Render::Attachment *self,
    Qt3DRender::QRenderTargetOutput::AttachmentPoint value) {
  self->m_point = value;
}

//  reads the data member QAbstractTexture::CubeMapFace
//      Qt3DRender::Render::Attachment::m_face
extern "C" Q_DECL_EXPORT
Qt3DRender::QAbstractTexture::CubeMapFace ritual_get_10Qt3DRender6Render10Attachment6m_face(
    Qt3DRender::Render::Attachment *self) {
  return self->m_face;
}

//  writes the data member QAbstractTexture::CubeMapFace
//      Qt3DRender::Render::Attachment::m_face
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render10Attachment6m_face(
    Qt3DRender::Render::Attachment *self,
    Qt3DRender::QAbstractTexture::CubeMapFace value) {
  self->m_face = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::Attachment, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_Attachment() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::Attachment>());
}
