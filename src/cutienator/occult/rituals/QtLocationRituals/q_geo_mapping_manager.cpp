//  Written by hand on 2026-12-17, whole, and kept by hand; see
//  bin/dev_tooling/by_hand.txt. Qt declares QGeoMappingManager in
//  QtLocation/private/qgeomappingmanager_p.h. Each ritual is on a
//  public function of the class alone.
#include <QtLocation/qgeoserviceprovider.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/private/qgeomappingmanager_p.h>
#include <QtLocation/private/qgeomap_p.h>
#include <QtLocation/private/qgeomaptype_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qlocale.h>

//  QString QGeoMappingManager::managerName() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_geo_mapping_manager_manager_name(
    const QGeoMappingManager *self) {
  return new QString(self->managerName());
}

//  int QGeoMappingManager::managerVersion() const
extern "C" Q_DECL_EXPORT
int ritual_cute_geo_mapping_manager_manager_version(
    const QGeoMappingManager *self) {
  return self->managerVersion();
}

//  QGeoMap *QGeoMappingManager::createMap(QObject *parent)
extern "C" Q_DECL_EXPORT
QGeoMap *ritual_cute_geo_mapping_manager_create_map(
    QGeoMappingManager *self,
    QObject *parent) {
  return self->createMap(parent);
}

//  QList<QGeoMapType> QGeoMappingManager::supportedMapTypes() const
extern "C" Q_DECL_EXPORT
QList<QGeoMapType> *ritual_cute_geo_mapping_manager_supported_map_types(
    const QGeoMappingManager *self) {
  return new QList<QGeoMapType>(self->supportedMapTypes());
}

//  bool QGeoMappingManager::isInitialized() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_geo_mapping_manager_is_initialized(
    const QGeoMappingManager *self) {
  return self->isInitialized();
}

//  void QGeoMappingManager::setLocale(const QLocale &locale)
extern "C" Q_DECL_EXPORT
void ritual_cute_geo_mapping_manager_set_locale(
    QGeoMappingManager *self,
    const QLocale *locale) {
  self->setLocale(*locale);
}

//  QLocale QGeoMappingManager::locale() const
extern "C" Q_DECL_EXPORT
QLocale *ritual_cute_geo_mapping_manager_locale(
    const QGeoMappingManager *self) {
  return new QLocale(self->locale());
}

//  void QGeoMappingManager::initialized()
extern "C" Q_DECL_EXPORT
void ritual_cute_geo_mapping_manager_initialized(QGeoMappingManager *self) {
  self->initialized();
}

//  void QGeoMappingManager::supportedMapTypesChanged()
extern "C" Q_DECL_EXPORT
void ritual_cute_geo_mapping_manager_supported_map_types_changed(
    QGeoMappingManager *self) {
  self->supportedMapTypesChanged();
}
