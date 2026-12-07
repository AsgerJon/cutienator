//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/texture_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/texture_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool Qt3DRender::Render::TextureProperties::operator==(const
//      TextureProperties &o) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10Qt3DRender6Render17TexturePropertieseqERKS1_(
    const Qt3DRender::Render::TextureProperties *self,
    const Qt3DRender::Render::TextureProperties *o) {
  return self->operator==(*o);
}

//  bool Qt3DRender::Render::TextureProperties::operator!=(const
//      TextureProperties &o) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10Qt3DRender6Render17TexturePropertiesneERKS1_(
    const Qt3DRender::Render::TextureProperties *self,
    const Qt3DRender::Render::TextureProperties *o) {
  return self->operator!=(*o);
}

//  Qt3DRender::Render::TextureProperties::~TextureProperties()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render17TexturePropertiesD1Ev(
    Qt3DRender::Render::TextureProperties *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DRender::Render::TextureProperties::TextureProperties()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::TextureProperties *ritual_ZN10Qt3DRender6Render17TexturePropertiesC1Ev() {
  return new Qt3DRender::Render::TextureProperties();
}

//  Qt3DRender::Render::TextureProperties::TextureProperties(const
//      Qt3DRender::Render::TextureProperties &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::TextureProperties *ritual_ZN10Qt3DRender6Render17TexturePropertiesC1ERKS1_(
    const Qt3DRender::Render::TextureProperties *other) {
  return new Qt3DRender::Render::TextureProperties(*other);
}

//  reads the data member int Qt3DRender::Render::TextureProperties::width
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender6Render17TextureProperties5width(
    Qt3DRender::Render::TextureProperties *self) {
  return self->width;
}

//  writes the data member int Qt3DRender::Render::TextureProperties::width
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render17TextureProperties5width(
    Qt3DRender::Render::TextureProperties *self,
    int value) {
  self->width = value;
}

//  reads the data member int Qt3DRender::Render::TextureProperties::height
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender6Render17TextureProperties6height(
    Qt3DRender::Render::TextureProperties *self) {
  return self->height;
}

//  writes the data member int Qt3DRender::Render::TextureProperties::height
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render17TextureProperties6height(
    Qt3DRender::Render::TextureProperties *self,
    int value) {
  self->height = value;
}

//  reads the data member int Qt3DRender::Render::TextureProperties::depth
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender6Render17TextureProperties5depth(
    Qt3DRender::Render::TextureProperties *self) {
  return self->depth;
}

//  writes the data member int Qt3DRender::Render::TextureProperties::depth
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render17TextureProperties5depth(
    Qt3DRender::Render::TextureProperties *self,
    int value) {
  self->depth = value;
}

//  reads the data member int Qt3DRender::Render::TextureProperties::layers
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender6Render17TextureProperties6layers(
    Qt3DRender::Render::TextureProperties *self) {
  return self->layers;
}

//  writes the data member int Qt3DRender::Render::TextureProperties::layers
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render17TextureProperties6layers(
    Qt3DRender::Render::TextureProperties *self,
    int value) {
  self->layers = value;
}

//  reads the data member int
//      Qt3DRender::Render::TextureProperties::mipLevels
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender6Render17TextureProperties9mipLevels(
    Qt3DRender::Render::TextureProperties *self) {
  return self->mipLevels;
}

//  writes the data member int
//      Qt3DRender::Render::TextureProperties::mipLevels
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render17TextureProperties9mipLevels(
    Qt3DRender::Render::TextureProperties *self,
    int value) {
  self->mipLevels = value;
}

//  reads the data member int Qt3DRender::Render::TextureProperties::samples
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender6Render17TextureProperties7samples(
    Qt3DRender::Render::TextureProperties *self) {
  return self->samples;
}

//  writes the data member int Qt3DRender::Render::TextureProperties::samples
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render17TextureProperties7samples(
    Qt3DRender::Render::TextureProperties *self,
    int value) {
  self->samples = value;
}

//  reads the data member QAbstractTexture::Target
//      Qt3DRender::Render::TextureProperties::target
extern "C" Q_DECL_EXPORT
Qt3DRender::QAbstractTexture::Target ritual_get_10Qt3DRender6Render17TextureProperties6target(
    Qt3DRender::Render::TextureProperties *self) {
  return self->target;
}

//  writes the data member QAbstractTexture::Target
//      Qt3DRender::Render::TextureProperties::target
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render17TextureProperties6target(
    Qt3DRender::Render::TextureProperties *self,
    Qt3DRender::QAbstractTexture::Target value) {
  self->target = value;
}

//  reads the data member QAbstractTexture::TextureFormat
//      Qt3DRender::Render::TextureProperties::format
extern "C" Q_DECL_EXPORT
Qt3DRender::QAbstractTexture::TextureFormat ritual_get_10Qt3DRender6Render17TextureProperties6format(
    Qt3DRender::Render::TextureProperties *self) {
  return self->format;
}

//  writes the data member QAbstractTexture::TextureFormat
//      Qt3DRender::Render::TextureProperties::format
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render17TextureProperties6format(
    Qt3DRender::Render::TextureProperties *self,
    Qt3DRender::QAbstractTexture::TextureFormat value) {
  self->format = value;
}

//  reads the data member bool
//      Qt3DRender::Render::TextureProperties::generateMipMaps
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DRender6Render17TextureProperties15generateMipMaps(
    Qt3DRender::Render::TextureProperties *self) {
  return self->generateMipMaps;
}

//  writes the data member bool
//      Qt3DRender::Render::TextureProperties::generateMipMaps
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render17TextureProperties15generateMipMaps(
    Qt3DRender::Render::TextureProperties *self,
    bool value) {
  self->generateMipMaps = value;
}

//  reads the data member QAbstractTexture::Status
//      Qt3DRender::Render::TextureProperties::status
extern "C" Q_DECL_EXPORT
Qt3DRender::QAbstractTexture::Status ritual_get_10Qt3DRender6Render17TextureProperties6status(
    Qt3DRender::Render::TextureProperties *self) {
  return self->status;
}

//  writes the data member QAbstractTexture::Status
//      Qt3DRender::Render::TextureProperties::status
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender6Render17TextureProperties6status(
    Qt3DRender::Render::TextureProperties *self,
    Qt3DRender::QAbstractTexture::Status value) {
  self->status = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::TextureProperties, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_TextureProperties() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::TextureProperties>());
}
