//  Written by hand on 2026-12-14, on his order of that day: the rituals
//  of QRhiSampler, an eldritch class: how a shader reads a texture
//  between its pixels and past its edges. Qt declares it in 'rhi/qrhi.h'
//  and hands out its objects by 'QRhi::newSampler'. The dev tooling
//  writes no ritual file for a class of that folder.
#include <QtGui/rhi/qrhi.h>

//  Filter QRhiSampler::magFilter() const
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_sampler_mag_filter(const QRhiSampler *self) {
  return static_cast<int>(self->magFilter());
}

//  void QRhiSampler::setMagFilter(Filter f)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_sampler_set_mag_filter(QRhiSampler *self, int f) {
  self->setMagFilter(static_cast<QRhiSampler::Filter>(f));
}

//  Filter QRhiSampler::minFilter() const
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_sampler_min_filter(const QRhiSampler *self) {
  return static_cast<int>(self->minFilter());
}

//  void QRhiSampler::setMinFilter(Filter f)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_sampler_set_min_filter(QRhiSampler *self, int f) {
  self->setMinFilter(static_cast<QRhiSampler::Filter>(f));
}

//  Filter QRhiSampler::mipmapMode() const
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_sampler_mipmap_mode(const QRhiSampler *self) {
  return static_cast<int>(self->mipmapMode());
}

//  void QRhiSampler::setMipmapMode(Filter f)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_sampler_set_mipmap_mode(QRhiSampler *self, int f) {
  self->setMipmapMode(static_cast<QRhiSampler::Filter>(f));
}

//  AddressMode QRhiSampler::addressU() const
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_sampler_address_u(const QRhiSampler *self) {
  return static_cast<int>(self->addressU());
}

//  void QRhiSampler::setAddressU(AddressMode mode)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_sampler_set_address_u(QRhiSampler *self, int mode) {
  self->setAddressU(static_cast<QRhiSampler::AddressMode>(mode));
}

//  AddressMode QRhiSampler::addressV() const
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_sampler_address_v(const QRhiSampler *self) {
  return static_cast<int>(self->addressV());
}

//  void QRhiSampler::setAddressV(AddressMode mode)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_sampler_set_address_v(QRhiSampler *self, int mode) {
  self->setAddressV(static_cast<QRhiSampler::AddressMode>(mode));
}

//  AddressMode QRhiSampler::addressW() const
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_sampler_address_w(const QRhiSampler *self) {
  return static_cast<int>(self->addressW());
}

//  void QRhiSampler::setAddressW(AddressMode mode)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_sampler_set_address_w(QRhiSampler *self, int mode) {
  self->setAddressW(static_cast<QRhiSampler::AddressMode>(mode));
}

//  CompareOp QRhiSampler::textureCompareOp() const
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_sampler_texture_compare_op(const QRhiSampler *self) {
  return static_cast<int>(self->textureCompareOp());
}

//  void QRhiSampler::setTextureCompareOp(CompareOp op)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_sampler_set_texture_compare_op(
    QRhiSampler *self,
    int op) {
  self->setTextureCompareOp(static_cast<QRhiSampler::CompareOp>(op));
}

//  bool QRhiSampler::create()
extern "C" Q_DECL_EXPORT
bool ritual_cute_rhi_sampler_create(QRhiSampler *self) {
  return self->create();
}
