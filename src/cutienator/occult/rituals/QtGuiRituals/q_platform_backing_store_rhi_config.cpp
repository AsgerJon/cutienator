//  Written by hand on 2026-12-15, on his order of 2026-12-14: the rituals of
//  QPlatformBackingStoreRhiConfig: by which graphics API a
//  QPlatformBackingStore is to draw. Qt declares it in
//  'qpa/qplatformbackingstore.h'. The dev tooling writes no ritual file for
//  a class of that folder.
#include <QtGui/qpa/qplatformbackingstore.h>

//  QPlatformBackingStoreRhiConfig::QPlatformBackingStoreRhiConfig()
extern "C" Q_DECL_EXPORT
QPlatformBackingStoreRhiConfig *ritual_cute_store_rhi_config_new() {
  return new QPlatformBackingStoreRhiConfig();
}

//  QPlatformBackingStoreRhiConfig::QPlatformBackingStoreRhiConfig(Api api)
extern "C" Q_DECL_EXPORT
QPlatformBackingStoreRhiConfig *ritual_cute_store_rhi_config_new_of_api(
    int api) {
  return new QPlatformBackingStoreRhiConfig(
      static_cast<QPlatformBackingStoreRhiConfig::Api>(api));
}

//  QPlatformBackingStoreRhiConfig::QPlatformBackingStoreRhiConfig(const
//      QPlatformBackingStoreRhiConfig &other)
extern "C" Q_DECL_EXPORT
QPlatformBackingStoreRhiConfig *ritual_cute_store_rhi_config_copy(
    const QPlatformBackingStoreRhiConfig *other) {
  return new QPlatformBackingStoreRhiConfig(*other);
}

//  QPlatformBackingStoreRhiConfig::~QPlatformBackingStoreRhiConfig()
extern "C" Q_DECL_EXPORT
void ritual_cute_store_rhi_config_drop(
    QPlatformBackingStoreRhiConfig *self) {
  delete self;
}

//  bool QPlatformBackingStoreRhiConfig::isEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_store_rhi_config_is_enabled(
    const QPlatformBackingStoreRhiConfig *self) {
  return self->isEnabled();
}

//  void QPlatformBackingStoreRhiConfig::setEnabled(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_cute_store_rhi_config_set_enabled(
    QPlatformBackingStoreRhiConfig *self,
    bool enable) {
  self->setEnabled(enable);
}

//  Api QPlatformBackingStoreRhiConfig::api() const
extern "C" Q_DECL_EXPORT
int ritual_cute_store_rhi_config_api(
    const QPlatformBackingStoreRhiConfig *self) {
  return static_cast<int>(self->api());
}

//  void QPlatformBackingStoreRhiConfig::setApi(Api api)
extern "C" Q_DECL_EXPORT
void ritual_cute_store_rhi_config_set_api(
    QPlatformBackingStoreRhiConfig *self,
    int api) {
  self->setApi(
      static_cast<QPlatformBackingStoreRhiConfig::Api>(api));
}

//  bool QPlatformBackingStoreRhiConfig::isDebugLayerEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_store_rhi_config_is_debug_layer_enabled(
    const QPlatformBackingStoreRhiConfig *self) {
  return self->isDebugLayerEnabled();
}

//  void QPlatformBackingStoreRhiConfig::setDebugLayer(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_cute_store_rhi_config_set_debug_layer(
    QPlatformBackingStoreRhiConfig *self,
    bool enable) {
  self->setDebugLayer(enable);
}

//  bool operator==(const QPlatformBackingStoreRhiConfig &a, const
//      QPlatformBackingStoreRhiConfig &b)
extern "C" Q_DECL_EXPORT
bool ritual_cute_store_rhi_config_equal(
    const QPlatformBackingStoreRhiConfig *a,
    const QPlatformBackingStoreRhiConfig *b) {
  return *a == *b;
}
