//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qtexturedataupdate_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qtexturedataupdate_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt3DRender::QTextureDataUpdatePrivate::~QTextureDataUpdatePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender25QTextureDataUpdatePrivateD1Ev(
    Qt3DRender::QTextureDataUpdatePrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DRender::QTextureDataUpdatePrivate::QTextureDataUpdatePrivate()
extern "C" Q_DECL_EXPORT
Qt3DRender::QTextureDataUpdatePrivate *ritual_ZN10Qt3DRender25QTextureDataUpdatePrivateC1Ev() {
  return new Qt3DRender::QTextureDataUpdatePrivate();
}

//  Qt3DRender::QTextureDataUpdatePrivate::QTextureDataUpdatePrivate(const
//      Qt3DRender::QTextureDataUpdatePrivate &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::QTextureDataUpdatePrivate *ritual_ZN10Qt3DRender25QTextureDataUpdatePrivateC1ERKS0_(
    const Qt3DRender::QTextureDataUpdatePrivate *other) {
  return new Qt3DRender::QTextureDataUpdatePrivate(*other);
}

//  reads the data member int Qt3DRender::QTextureDataUpdatePrivate::m_x
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender25QTextureDataUpdatePrivate3m_x(
    Qt3DRender::QTextureDataUpdatePrivate *self) {
  return self->m_x;
}

//  writes the data member int Qt3DRender::QTextureDataUpdatePrivate::m_x
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender25QTextureDataUpdatePrivate3m_x(
    Qt3DRender::QTextureDataUpdatePrivate *self,
    int value) {
  self->m_x = value;
}

//  reads the data member int Qt3DRender::QTextureDataUpdatePrivate::m_y
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender25QTextureDataUpdatePrivate3m_y(
    Qt3DRender::QTextureDataUpdatePrivate *self) {
  return self->m_y;
}

//  writes the data member int Qt3DRender::QTextureDataUpdatePrivate::m_y
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender25QTextureDataUpdatePrivate3m_y(
    Qt3DRender::QTextureDataUpdatePrivate *self,
    int value) {
  self->m_y = value;
}

//  reads the data member int Qt3DRender::QTextureDataUpdatePrivate::m_z
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender25QTextureDataUpdatePrivate3m_z(
    Qt3DRender::QTextureDataUpdatePrivate *self) {
  return self->m_z;
}

//  writes the data member int Qt3DRender::QTextureDataUpdatePrivate::m_z
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender25QTextureDataUpdatePrivate3m_z(
    Qt3DRender::QTextureDataUpdatePrivate *self,
    int value) {
  self->m_z = value;
}

//  reads the data member int Qt3DRender::QTextureDataUpdatePrivate::m_layer
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender25QTextureDataUpdatePrivate7m_layer(
    Qt3DRender::QTextureDataUpdatePrivate *self) {
  return self->m_layer;
}

//  writes the data member int Qt3DRender::QTextureDataUpdatePrivate::m_layer
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender25QTextureDataUpdatePrivate7m_layer(
    Qt3DRender::QTextureDataUpdatePrivate *self,
    int value) {
  self->m_layer = value;
}

//  reads the data member int
//      Qt3DRender::QTextureDataUpdatePrivate::m_mipLevel
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender25QTextureDataUpdatePrivate10m_mipLevel(
    Qt3DRender::QTextureDataUpdatePrivate *self) {
  return self->m_mipLevel;
}

//  writes the data member int
//      Qt3DRender::QTextureDataUpdatePrivate::m_mipLevel
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender25QTextureDataUpdatePrivate10m_mipLevel(
    Qt3DRender::QTextureDataUpdatePrivate *self,
    int value) {
  self->m_mipLevel = value;
}

//  reads the data member QAbstractTexture::CubeMapFace
//      Qt3DRender::QTextureDataUpdatePrivate::m_face
extern "C" Q_DECL_EXPORT
Qt3DRender::QAbstractTexture::CubeMapFace ritual_get_10Qt3DRender25QTextureDataUpdatePrivate6m_face(
    Qt3DRender::QTextureDataUpdatePrivate *self) {
  return self->m_face;
}

//  writes the data member QAbstractTexture::CubeMapFace
//      Qt3DRender::QTextureDataUpdatePrivate::m_face
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender25QTextureDataUpdatePrivate6m_face(
    Qt3DRender::QTextureDataUpdatePrivate *self,
    Qt3DRender::QAbstractTexture::CubeMapFace value) {
  self->m_face = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <Qt3DRender/qtextureimagedata.h>

//  reads the data member QTextureImageDataPtr
//      Qt3DRender::QTextureDataUpdatePrivate::m_data
extern "C" Q_DECL_EXPORT
QSharedPointer<Qt3DRender::QTextureImageData> *ritual_get_10Qt3DRender25QTextureDataUpdatePrivate6m_data(
    Qt3DRender::QTextureDataUpdatePrivate *self) {
  return new QSharedPointer<Qt3DRender::QTextureImageData>(self->m_data);
}

//  writes the data member QTextureImageDataPtr
//      Qt3DRender::QTextureDataUpdatePrivate::m_data
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender25QTextureDataUpdatePrivate6m_data(
    Qt3DRender::QTextureDataUpdatePrivate *self,
    const QSharedPointer<Qt3DRender::QTextureImageData> *value) {
  self->m_data = value ? *value : QSharedPointer<Qt3DRender::QTextureImageData>();
}

//  a QSharedPointer<Qt3DRender::QTextureImageData> Python holds (get)
extern "C" Q_DECL_EXPORT
Qt3DRender::QTextureImageData *ritual_get_Qt3DRender_QTextureDataUpdatePrivate__qsp_Qt3DRender_QTextureImageData(
    QSharedPointer<Qt3DRender::QTextureImageData> *self) {
  return self->get();
}

//  a QSharedPointer<Qt3DRender::QTextureImageData> Python holds (share)
extern "C" Q_DECL_EXPORT
QSharedPointer<Qt3DRender::QTextureImageData> *ritual_share_Qt3DRender_QTextureDataUpdatePrivate__qsp_Qt3DRender_QTextureImageData(
    Qt3DRender::QTextureImageData *self) {
  return new QSharedPointer<Qt3DRender::QTextureImageData>(self);
}

//  a QSharedPointer<Qt3DRender::QTextureImageData> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DRender_QTextureDataUpdatePrivate__qsp_Qt3DRender_QTextureImageData(
    QSharedPointer<Qt3DRender::QTextureImageData> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::QTextureDataUpdatePrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_QTextureDataUpdatePrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::QTextureDataUpdatePrivate>());
}
