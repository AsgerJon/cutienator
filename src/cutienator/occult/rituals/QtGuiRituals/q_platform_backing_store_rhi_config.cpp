//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/qpa/qplatformbackingstore.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpa/qplatformbackingstore.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QPlatformBackingStoreRhiConfig::QPlatformBackingStoreRhiConfig()
extern "C" Q_DECL_EXPORT
QPlatformBackingStoreRhiConfig *ritual_ZN30QPlatformBackingStoreRhiConfigC1Ev() {
  return new QPlatformBackingStoreRhiConfig();
}

//  QPlatformBackingStoreRhiConfig::QPlatformBackingStoreRhiConfig(Api api)
extern "C" Q_DECL_EXPORT
QPlatformBackingStoreRhiConfig *ritual_ZN30QPlatformBackingStoreRhiConfigC1ENS_3ApiE(
    QPlatformBackingStoreRhiConfig::Api api) {
  return new QPlatformBackingStoreRhiConfig(api);
}

//  bool QPlatformBackingStoreRhiConfig::isEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK30QPlatformBackingStoreRhiConfig9isEnabledEv(
    const QPlatformBackingStoreRhiConfig *self) {
  return self->isEnabled();
}

//  void QPlatformBackingStoreRhiConfig::setEnabled(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_ZN30QPlatformBackingStoreRhiConfig10setEnabledEb(
    QPlatformBackingStoreRhiConfig *self,
    bool enable) {
  self->setEnabled(enable);
}

//  Api QPlatformBackingStoreRhiConfig::api() const
extern "C" Q_DECL_EXPORT
QPlatformBackingStoreRhiConfig::Api ritual_ZNK30QPlatformBackingStoreRhiConfig3apiEv(
    const QPlatformBackingStoreRhiConfig *self) {
  return self->api();
}

//  void QPlatformBackingStoreRhiConfig::setApi(Api api)
extern "C" Q_DECL_EXPORT
void ritual_ZN30QPlatformBackingStoreRhiConfig6setApiENS_3ApiE(
    QPlatformBackingStoreRhiConfig *self,
    QPlatformBackingStoreRhiConfig::Api api) {
  self->setApi(api);
}

//  bool QPlatformBackingStoreRhiConfig::isDebugLayerEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK30QPlatformBackingStoreRhiConfig19isDebugLayerEnabledEv(
    const QPlatformBackingStoreRhiConfig *self) {
  return self->isDebugLayerEnabled();
}

//  void QPlatformBackingStoreRhiConfig::setDebugLayer(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_ZN30QPlatformBackingStoreRhiConfig13setDebugLayerEb(
    QPlatformBackingStoreRhiConfig *self,
    bool enable) {
  self->setDebugLayer(enable);
}

//  bool operator==(const QPlatformBackingStoreRhiConfig &a, const
//      QPlatformBackingStoreRhiConfig &b)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK30QPlatformBackingStoreRhiConfigS1_(
    const QPlatformBackingStoreRhiConfig *a,
    const QPlatformBackingStoreRhiConfig *b) {
  return operator==(*a, *b);
}

//  QPlatformBackingStoreRhiConfig::~QPlatformBackingStoreRhiConfig()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QPlatformBackingStoreRhiConfigD1Ev(
    QPlatformBackingStoreRhiConfig *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QPlatformBackingStoreRhiConfig::QPlatformBackingStoreRhiConfig(const
//      QPlatformBackingStoreRhiConfig &other)
extern "C" Q_DECL_EXPORT
QPlatformBackingStoreRhiConfig *ritual_ZN30QPlatformBackingStoreRhiConfigC1ERKS_(
    const QPlatformBackingStoreRhiConfig *other) {
  return new QPlatformBackingStoreRhiConfig(*other);
}

//  reads the data member bool QPlatformBackingStoreRhiConfig::m_enable
extern "C" Q_DECL_EXPORT
bool ritual_get_30QPlatformBackingStoreRhiConfig8m_enable(
    QPlatformBackingStoreRhiConfig *self) {
  return self->m_enable;
}

//  writes the data member bool QPlatformBackingStoreRhiConfig::m_enable
extern "C" Q_DECL_EXPORT
void ritual_set_30QPlatformBackingStoreRhiConfig8m_enable(
    QPlatformBackingStoreRhiConfig *self,
    bool value) {
  self->m_enable = value;
}

//  reads the data member Api QPlatformBackingStoreRhiConfig::m_api
extern "C" Q_DECL_EXPORT
QPlatformBackingStoreRhiConfig::Api ritual_get_30QPlatformBackingStoreRhiConfig5m_api(
    QPlatformBackingStoreRhiConfig *self) {
  return self->m_api;
}

//  writes the data member Api QPlatformBackingStoreRhiConfig::m_api
extern "C" Q_DECL_EXPORT
void ritual_set_30QPlatformBackingStoreRhiConfig5m_api(
    QPlatformBackingStoreRhiConfig *self,
    QPlatformBackingStoreRhiConfig::Api value) {
  self->m_api = value;
}

//  reads the data member bool QPlatformBackingStoreRhiConfig::m_debugLayer
extern "C" Q_DECL_EXPORT
bool ritual_get_30QPlatformBackingStoreRhiConfig12m_debugLayer(
    QPlatformBackingStoreRhiConfig *self) {
  return self->m_debugLayer;
}

//  writes the data member bool QPlatformBackingStoreRhiConfig::m_debugLayer
extern "C" Q_DECL_EXPORT
void ritual_set_30QPlatformBackingStoreRhiConfig12m_debugLayer(
    QPlatformBackingStoreRhiConfig *self,
    bool value) {
  self->m_debugLayer = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPlatformBackingStoreRhiConfig, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPlatformBackingStoreRhiConfig() {
  return new QMetaType(QMetaType::fromType<QPlatformBackingStoreRhiConfig>());
}

//  the meta-object moc wrote for QPlatformBackingStoreRhiConfig, which Qt
//      marks Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QPlatformBackingStoreRhiConfig() {
  return &QPlatformBackingStoreRhiConfig::staticMetaObject;
}
