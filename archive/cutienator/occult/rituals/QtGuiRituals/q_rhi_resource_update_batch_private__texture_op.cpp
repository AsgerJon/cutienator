//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qrhi_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qrhi_p.h>
#include <QtGui/rhi/qrhi.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  TextureOp QRhiResourceUpdateBatchPrivate::TextureOp::upload(QRhiTexture
//      *tex, const QRhiTextureUploadDescription &desc)
extern "C" Q_DECL_EXPORT
QRhiResourceUpdateBatchPrivate::TextureOp *ritual_ZN30QRhiResourceUpdateBatchPrivate9TextureOp6uploadEP11QRhiTextureRK28QRhiTextureUploadDescription(
    QRhiTexture *tex,
    const QRhiTextureUploadDescription *desc) {
  return new QRhiResourceUpdateBatchPrivate::TextureOp(
      QRhiResourceUpdateBatchPrivate::TextureOp::upload(
          tex,
          *desc));
}

//  TextureOp QRhiResourceUpdateBatchPrivate::TextureOp::copy(QRhiTexture
//      *dst, QRhiTexture *src, const QRhiTextureCopyDescription &desc)
extern "C" Q_DECL_EXPORT
QRhiResourceUpdateBatchPrivate::TextureOp *ritual_ZN30QRhiResourceUpdateBatchPrivate9TextureOp4copyEP11QRhiTextureS2_RK26QRhiTextureCopyDescription(
    QRhiTexture *dst,
    QRhiTexture *src,
    const QRhiTextureCopyDescription *desc) {
  return new QRhiResourceUpdateBatchPrivate::TextureOp(
      QRhiResourceUpdateBatchPrivate::TextureOp::copy(
          dst,
          src,
          *desc));
}

//  TextureOp QRhiResourceUpdateBatchPrivate::TextureOp::read(const
//      QRhiReadbackDescription &rb, QRhiReadbackResult *result)
extern "C" Q_DECL_EXPORT
QRhiResourceUpdateBatchPrivate::TextureOp *ritual_ZN30QRhiResourceUpdateBatchPrivate9TextureOp4readERK23QRhiReadbackDescriptionP18QRhiReadbackResult(
    const QRhiReadbackDescription *rb,
    QRhiReadbackResult *result) {
  return new QRhiResourceUpdateBatchPrivate::TextureOp(
      QRhiResourceUpdateBatchPrivate::TextureOp::read(
          *rb,
          result));
}

//  TextureOp QRhiResourceUpdateBatchPrivate::TextureOp::genMips(QRhiTexture
//      *tex)
extern "C" Q_DECL_EXPORT
QRhiResourceUpdateBatchPrivate::TextureOp *ritual_ZN30QRhiResourceUpdateBatchPrivate9TextureOp7genMipsEP11QRhiTexture(
    QRhiTexture *tex) {
  return new QRhiResourceUpdateBatchPrivate::TextureOp(
      QRhiResourceUpdateBatchPrivate::TextureOp::genMips(
          tex));
}

//  QRhiResourceUpdateBatchPrivate::TextureOp::~TextureOp()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QRhiResourceUpdateBatchPrivate9TextureOpD1Ev(
    QRhiResourceUpdateBatchPrivate::TextureOp *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QRhiResourceUpdateBatchPrivate::TextureOp::TextureOp()
extern "C" Q_DECL_EXPORT
QRhiResourceUpdateBatchPrivate::TextureOp *ritual_ZN30QRhiResourceUpdateBatchPrivate9TextureOpC1Ev() {
  return new QRhiResourceUpdateBatchPrivate::TextureOp();
}

//  QRhiResourceUpdateBatchPrivate::TextureOp::TextureOp(const
//      QRhiResourceUpdateBatchPrivate::TextureOp &other)
extern "C" Q_DECL_EXPORT
QRhiResourceUpdateBatchPrivate::TextureOp *ritual_ZN30QRhiResourceUpdateBatchPrivate9TextureOpC1ERKS0_(
    const QRhiResourceUpdateBatchPrivate::TextureOp *other) {
  return new QRhiResourceUpdateBatchPrivate::TextureOp(*other);
}

//  reads the data member Type
//      QRhiResourceUpdateBatchPrivate::TextureOp::type
extern "C" Q_DECL_EXPORT
QRhiResourceUpdateBatchPrivate::TextureOp::Type ritual_get_30QRhiResourceUpdateBatchPrivate9TextureOp4type(
    QRhiResourceUpdateBatchPrivate::TextureOp *self) {
  return self->type;
}

//  writes the data member Type
//      QRhiResourceUpdateBatchPrivate::TextureOp::type
extern "C" Q_DECL_EXPORT
void ritual_set_30QRhiResourceUpdateBatchPrivate9TextureOp4type(
    QRhiResourceUpdateBatchPrivate::TextureOp *self,
    QRhiResourceUpdateBatchPrivate::TextureOp::Type value) {
  self->type = value;
}

//  reads the data member QRhiTexture *
//      QRhiResourceUpdateBatchPrivate::TextureOp::dst
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_get_30QRhiResourceUpdateBatchPrivate9TextureOp3dst(
    QRhiResourceUpdateBatchPrivate::TextureOp *self) {
  return self->dst;
}

//  writes the data member QRhiTexture *
//      QRhiResourceUpdateBatchPrivate::TextureOp::dst
extern "C" Q_DECL_EXPORT
void ritual_set_30QRhiResourceUpdateBatchPrivate9TextureOp3dst(
    QRhiResourceUpdateBatchPrivate::TextureOp *self,
    QRhiTexture *value) {
  self->dst = value;
}

//  reads the data member QRhiTexture *
//      QRhiResourceUpdateBatchPrivate::TextureOp::src
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_get_30QRhiResourceUpdateBatchPrivate9TextureOp3src(
    QRhiResourceUpdateBatchPrivate::TextureOp *self) {
  return self->src;
}

//  writes the data member QRhiTexture *
//      QRhiResourceUpdateBatchPrivate::TextureOp::src
extern "C" Q_DECL_EXPORT
void ritual_set_30QRhiResourceUpdateBatchPrivate9TextureOp3src(
    QRhiResourceUpdateBatchPrivate::TextureOp *self,
    QRhiTexture *value) {
  self->src = value;
}

//  reads the data member QRhiTextureCopyDescription
//      QRhiResourceUpdateBatchPrivate::TextureOp::desc
extern "C" Q_DECL_EXPORT
QRhiTextureCopyDescription *ritual_get_30QRhiResourceUpdateBatchPrivate9TextureOp4desc(
    QRhiResourceUpdateBatchPrivate::TextureOp *self) {
  return &self->desc;
}

//  writes the data member QRhiTextureCopyDescription
//      QRhiResourceUpdateBatchPrivate::TextureOp::desc
extern "C" Q_DECL_EXPORT
void ritual_set_30QRhiResourceUpdateBatchPrivate9TextureOp4desc(
    QRhiResourceUpdateBatchPrivate::TextureOp *self,
    const QRhiTextureCopyDescription *value) {
  self->desc = *value;
}

//  reads the data member QRhiReadbackDescription
//      QRhiResourceUpdateBatchPrivate::TextureOp::rb
extern "C" Q_DECL_EXPORT
QRhiReadbackDescription *ritual_get_30QRhiResourceUpdateBatchPrivate9TextureOp2rb(
    QRhiResourceUpdateBatchPrivate::TextureOp *self) {
  return &self->rb;
}

//  writes the data member QRhiReadbackDescription
//      QRhiResourceUpdateBatchPrivate::TextureOp::rb
extern "C" Q_DECL_EXPORT
void ritual_set_30QRhiResourceUpdateBatchPrivate9TextureOp2rb(
    QRhiResourceUpdateBatchPrivate::TextureOp *self,
    const QRhiReadbackDescription *value) {
  self->rb = *value;
}

//  reads the data member QRhiReadbackResult *
//      QRhiResourceUpdateBatchPrivate::TextureOp::result
extern "C" Q_DECL_EXPORT
QRhiReadbackResult *ritual_get_30QRhiResourceUpdateBatchPrivate9TextureOp6result(
    QRhiResourceUpdateBatchPrivate::TextureOp *self) {
  return self->result;
}

//  writes the data member QRhiReadbackResult *
//      QRhiResourceUpdateBatchPrivate::TextureOp::result
extern "C" Q_DECL_EXPORT
void ritual_set_30QRhiResourceUpdateBatchPrivate9TextureOp6result(
    QRhiResourceUpdateBatchPrivate::TextureOp *self,
    QRhiReadbackResult *value) {
  self->result = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRhiResourceUpdateBatchPrivate::TextureOp, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiResourceUpdateBatchPrivate_TextureOp() {
  return new QMetaType(QMetaType::fromType<QRhiResourceUpdateBatchPrivate::TextureOp>());
}
