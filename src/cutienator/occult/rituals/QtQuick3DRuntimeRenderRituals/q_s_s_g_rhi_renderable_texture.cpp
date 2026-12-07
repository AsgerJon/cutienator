//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrhicontext_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrhicontext_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool QSSGRhiRenderableTexture::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK24QSSGRhiRenderableTexture7isValidEv(
    const QSSGRhiRenderableTexture *self) {
  return self->isValid();
}

//  void QSSGRhiRenderableTexture::resetRenderTarget()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QSSGRhiRenderableTexture17resetRenderTargetEv(
    QSSGRhiRenderableTexture *self) {
  self->resetRenderTarget();
}

//  void QSSGRhiRenderableTexture::reset()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QSSGRhiRenderableTexture5resetEv(
    QSSGRhiRenderableTexture *self) {
  self->reset();
}

//  QSSGRhiRenderableTexture::~QSSGRhiRenderableTexture()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QSSGRhiRenderableTextureD1Ev(
    QSSGRhiRenderableTexture *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGRhiRenderableTexture::QSSGRhiRenderableTexture()
extern "C" Q_DECL_EXPORT
QSSGRhiRenderableTexture *ritual_ZN24QSSGRhiRenderableTextureC1Ev() {
  return new QSSGRhiRenderableTexture();
}

//  QSSGRhiRenderableTexture::QSSGRhiRenderableTexture(const
//      QSSGRhiRenderableTexture &other)
extern "C" Q_DECL_EXPORT
QSSGRhiRenderableTexture *ritual_ZN24QSSGRhiRenderableTextureC1ERKS_(
    const QSSGRhiRenderableTexture *other) {
  return new QSSGRhiRenderableTexture(*other);
}

//  reads the data member QRhiTexture * QSSGRhiRenderableTexture::texture
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_get_24QSSGRhiRenderableTexture7texture(
    QSSGRhiRenderableTexture *self) {
  return self->texture;
}

//  writes the data member QRhiTexture * QSSGRhiRenderableTexture::texture
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGRhiRenderableTexture7texture(
    QSSGRhiRenderableTexture *self,
    QRhiTexture *value) {
  self->texture = value;
}

//  reads the data member QRhiRenderBuffer *
//      QSSGRhiRenderableTexture::depthStencil
extern "C" Q_DECL_EXPORT
QRhiRenderBuffer *ritual_get_24QSSGRhiRenderableTexture12depthStencil(
    QSSGRhiRenderableTexture *self) {
  return self->depthStencil;
}

//  writes the data member QRhiRenderBuffer *
//      QSSGRhiRenderableTexture::depthStencil
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGRhiRenderableTexture12depthStencil(
    QSSGRhiRenderableTexture *self,
    QRhiRenderBuffer *value) {
  self->depthStencil = value;
}

//  reads the data member QRhiTexture *
//      QSSGRhiRenderableTexture::depthTexture
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_get_24QSSGRhiRenderableTexture12depthTexture(
    QSSGRhiRenderableTexture *self) {
  return self->depthTexture;
}

//  writes the data member QRhiTexture *
//      QSSGRhiRenderableTexture::depthTexture
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGRhiRenderableTexture12depthTexture(
    QSSGRhiRenderableTexture *self,
    QRhiTexture *value) {
  self->depthTexture = value;
}

//  reads the data member QRhiRenderPassDescriptor *
//      QSSGRhiRenderableTexture::rpDesc
extern "C" Q_DECL_EXPORT
QRhiRenderPassDescriptor *ritual_get_24QSSGRhiRenderableTexture6rpDesc(
    QSSGRhiRenderableTexture *self) {
  return self->rpDesc;
}

//  writes the data member QRhiRenderPassDescriptor *
//      QSSGRhiRenderableTexture::rpDesc
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGRhiRenderableTexture6rpDesc(
    QSSGRhiRenderableTexture *self,
    QRhiRenderPassDescriptor *value) {
  self->rpDesc = value;
}

//  reads the data member QRhiTextureRenderTarget *
//      QSSGRhiRenderableTexture::rt
extern "C" Q_DECL_EXPORT
QRhiTextureRenderTarget *ritual_get_24QSSGRhiRenderableTexture2rt(
    QSSGRhiRenderableTexture *self) {
  return self->rt;
}

//  writes the data member QRhiTextureRenderTarget *
//      QSSGRhiRenderableTexture::rt
extern "C" Q_DECL_EXPORT
void ritual_set_24QSSGRhiRenderableTexture2rt(
    QSSGRhiRenderableTexture *self,
    QRhiTextureRenderTarget *value) {
  self->rt = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRhiRenderableTexture, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRhiRenderableTexture() {
  return new QMetaType(QMetaType::fromType<QSSGRhiRenderableTexture>());
}
