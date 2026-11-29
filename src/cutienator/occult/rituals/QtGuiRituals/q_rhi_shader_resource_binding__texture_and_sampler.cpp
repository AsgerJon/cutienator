//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/rhi/qrhi.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/rhi/qrhi.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QRhiShaderResourceBinding::TextureAndSampler::~TextureAndSampler()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QRhiShaderResourceBinding17TextureAndSamplerD1Ev(
    QRhiShaderResourceBinding::TextureAndSampler *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QRhiShaderResourceBinding::TextureAndSampler::TextureAndSampler()
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBinding::TextureAndSampler *ritual_ZN25QRhiShaderResourceBinding17TextureAndSamplerC1Ev() {
  return new QRhiShaderResourceBinding::TextureAndSampler();
}

//  QRhiShaderResourceBinding::TextureAndSampler::TextureAndSampler(const
//      QRhiShaderResourceBinding::TextureAndSampler &other)
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBinding::TextureAndSampler *ritual_ZN25QRhiShaderResourceBinding17TextureAndSamplerC1ERKS0_(
    const QRhiShaderResourceBinding::TextureAndSampler *other) {
  return new QRhiShaderResourceBinding::TextureAndSampler(*other);
}

//  reads the data member QRhiTexture *
//      QRhiShaderResourceBinding::TextureAndSampler::tex
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_get_25QRhiShaderResourceBinding17TextureAndSampler3tex(
    QRhiShaderResourceBinding::TextureAndSampler *self) {
  return self->tex;
}

//  writes the data member QRhiTexture *
//      QRhiShaderResourceBinding::TextureAndSampler::tex
extern "C" Q_DECL_EXPORT
void ritual_set_25QRhiShaderResourceBinding17TextureAndSampler3tex(
    QRhiShaderResourceBinding::TextureAndSampler *self,
    QRhiTexture *value) {
  self->tex = value;
}

//  reads the data member QRhiSampler *
//      QRhiShaderResourceBinding::TextureAndSampler::sampler
extern "C" Q_DECL_EXPORT
QRhiSampler *ritual_get_25QRhiShaderResourceBinding17TextureAndSampler7sampler(
    QRhiShaderResourceBinding::TextureAndSampler *self) {
  return self->sampler;
}

//  writes the data member QRhiSampler *
//      QRhiShaderResourceBinding::TextureAndSampler::sampler
extern "C" Q_DECL_EXPORT
void ritual_set_25QRhiShaderResourceBinding17TextureAndSampler7sampler(
    QRhiShaderResourceBinding::TextureAndSampler *self,
    QRhiSampler *value) {
  self->sampler = value;
}
