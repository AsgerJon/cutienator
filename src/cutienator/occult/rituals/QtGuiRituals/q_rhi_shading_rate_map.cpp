//  Written by hand on 2026-12-15, on his order of 2026-12-14: the rituals of
//  QRhiShadingRateMap, an eldritch class: how finely each part of what a
//  pass draws into is shaded. Qt declares it in 'rhi/qrhi.h', makes its
//  objects in 'QRhi::newShadingRateMap' and takes them in
//  QRhiTextureRenderTargetDescription. The dev tooling writes no ritual file
//  for a class of that folder.
#include <QtGui/rhi/qrhi.h>

//  bool QRhiShadingRateMap::createFrom(NativeShadingRateMap src)
extern "C" Q_DECL_EXPORT
bool ritual_cute_rhi_shading_rate_map_create_from(
    QRhiShadingRateMap *self,
    const QRhiShadingRateMap::NativeShadingRateMap *src) {
  return self->createFrom(*src);
}

//  bool QRhiShadingRateMap::createFrom(QRhiTexture *src)
extern "C" Q_DECL_EXPORT
bool ritual_cute_rhi_shading_rate_map_create_from_texture(
    QRhiShadingRateMap *self,
    QRhiTexture *src) {
  return self->createFrom(src);
}
