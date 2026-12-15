//  Written by hand on 2026-12-15, on his order of 2026-12-14: the rituals of
//  QRhiShadingRateMap::NativeShadingRateMap, a struct Qt writes inside
//  QRhiShadingRateMap: what a map of shading rates another library made is
//  to the graphics API, as a number that API knows it by. Qt declares it in
//  'rhi/qrhi.h' and takes its objects in 'QRhiShadingRateMap::createFrom'.
//  It has one data member alone, read and written by rituals of its own. The
//  dev tooling writes no ritual file for a class of that folder.
#include <QtGui/rhi/qrhi.h>

//  QRhiShadingRateMap::NativeShadingRateMap::NativeShadingRateMap(), which
//      the compiler writes; made with '()', so every data member is zero
extern "C" Q_DECL_EXPORT
QRhiShadingRateMap::NativeShadingRateMap *
ritual_cute_rhi_native_shading_rate_map_new() {
  return new QRhiShadingRateMap::NativeShadingRateMap();
}

//  QRhiShadingRateMap::NativeShadingRateMap::NativeShadingRateMap(const
//      QRhiShadingRateMap::NativeShadingRateMap &other), which the compiler
//      writes
extern "C" Q_DECL_EXPORT
QRhiShadingRateMap::NativeShadingRateMap *
ritual_cute_rhi_native_shading_rate_map_copy(
    const QRhiShadingRateMap::NativeShadingRateMap *other) {
  return new QRhiShadingRateMap::NativeShadingRateMap(*other);
}

//  QRhiShadingRateMap::NativeShadingRateMap::~NativeShadingRateMap(), which
//      the compiler writes
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_native_shading_rate_map_drop(
    QRhiShadingRateMap::NativeShadingRateMap *self) {
  delete self;
}

//  reads the data member quint64
//      QRhiShadingRateMap::NativeShadingRateMap::object
extern "C" Q_DECL_EXPORT
quint64 ritual_cute_rhi_native_shading_rate_map_object(
    const QRhiShadingRateMap::NativeShadingRateMap *self) {
  return self->object;
}

//  writes the data member quint64
//      QRhiShadingRateMap::NativeShadingRateMap::object
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_native_shading_rate_map_set_object(
    QRhiShadingRateMap::NativeShadingRateMap *self,
    quint64 value) {
  self->object = value;
}
