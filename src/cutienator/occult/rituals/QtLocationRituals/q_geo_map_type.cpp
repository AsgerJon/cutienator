//  Written by hand on 2026-12-17, whole, and kept by hand; see
//  bin/dev_tooling/by_hand.txt. Qt declares QGeoMapType in
//  QtLocation/private/qgeomaptype_p.h. Each ritual is on a
//  public function of the class alone.
#include <QtLocation/qgeoserviceprovider.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/private/qgeomaptype_p.h>
#include <QtLocation/private/qgeocameracapabilities_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>

//  QGeoMapType::QGeoMapType()
extern "C" Q_DECL_EXPORT
QGeoMapType *ritual_cute_geo_map_type_new() {
  return new QGeoMapType();
}

//  QGeoMapType::QGeoMapType(const QGeoMapType &other)
extern "C" Q_DECL_EXPORT
QGeoMapType *ritual_cute_geo_map_type_copy(
    const QGeoMapType *other) {
  return new QGeoMapType(*other);
}

//  QGeoMapType::~QGeoMapType()
extern "C" Q_DECL_EXPORT
void ritual_cute_geo_map_type_drop(QGeoMapType *self) {
  delete self;
}

//  bool operator==(const QGeoMapType &lhs,
//      const QGeoMapType &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_cute_geo_map_type_equal(
    const QGeoMapType *lhs,
    const QGeoMapType *rhs) {
  return *lhs == *rhs;
}

//  QGeoMapType::MapStyle QGeoMapType::style() const
extern "C" Q_DECL_EXPORT
int ritual_cute_geo_map_type_style(const QGeoMapType *self) {
  return static_cast<int>(self->style());
}

//  QString QGeoMapType::name() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_geo_map_type_name(const QGeoMapType *self) {
  return new QString(self->name());
}

//  QString QGeoMapType::description() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_geo_map_type_description(const QGeoMapType *self) {
  return new QString(self->description());
}

//  bool QGeoMapType::mobile() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_geo_map_type_mobile(const QGeoMapType *self) {
  return self->mobile();
}

//  bool QGeoMapType::night() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_geo_map_type_night(const QGeoMapType *self) {
  return self->night();
}

//  int QGeoMapType::mapId() const
extern "C" Q_DECL_EXPORT
int ritual_cute_geo_map_type_map_id(const QGeoMapType *self) {
  return self->mapId();
}

//  QByteArray QGeoMapType::pluginName() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_cute_geo_map_type_plugin_name(const QGeoMapType *self) {
  return new QByteArray(self->pluginName());
}

//  QGeoCameraCapabilities QGeoMapType::cameraCapabilities() const
extern "C" Q_DECL_EXPORT
QGeoCameraCapabilities *ritual_cute_geo_map_type_camera_capabilities(
    const QGeoMapType *self) {
  return new QGeoCameraCapabilities(self->cameraCapabilities());
}

//  QVariantMap QGeoMapType::metadata() const
extern "C" Q_DECL_EXPORT
QVariantMap *ritual_cute_geo_map_type_metadata(const QGeoMapType *self) {
  return new QVariantMap(self->metadata());
}

//  QGeoMapType::QGeoMapType(QGeoMapType::MapStyle style, const QString
//      &name, const QString &description, bool mobile, bool night, int
//      mapId, const QByteArray &pluginName, const QGeoCameraCapabilities
//      &cameraCapabilities, const QVariantMap &metadata)
extern "C" Q_DECL_EXPORT
QGeoMapType *ritual_cute_geo_map_type_new_of(
    int style,
    const QString *name,
    const QString *description,
    bool mobile,
    bool night,
    int mapId,
    const QByteArray *pluginName,
    const QGeoCameraCapabilities *cameraCapabilities,
    const QVariantMap *metadata) {
  return new QGeoMapType(
      static_cast<QGeoMapType::MapStyle>(style), *name, *description,
      mobile, night, mapId, *pluginName, *cameraCapabilities, *metadata);
}

//  QList<QGeoMapType>::QList()
extern "C" Q_DECL_EXPORT
QList<QGeoMapType> *ritual_cute_geo_map_type_list_make() {
  return new QList<QGeoMapType>();
}

//  the QMetaType of QList<QGeoMapType>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_cute_geo_map_type_list_meta_type() {
  return new QMetaType(
      QMetaType::fromType<QList<QGeoMapType>>());
}

//  the QMetaSequence of QList<QGeoMapType>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_cute_geo_map_type_list_meta_sequence() {
  return new QMetaSequence(
      QMetaSequence::fromContainer<QList<QGeoMapType>>());
}

//  void QList<QGeoMapType>::append(const QGeoMapType &value)
extern "C" Q_DECL_EXPORT
void ritual_cute_geo_map_type_list_add(
    QList<QGeoMapType> *self,
    const QGeoMapType *element) {
  self->append(*element);
}

//  qsizetype QList<QGeoMapType>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_cute_geo_map_type_list_size(
    const QList<QGeoMapType> *self) {
  return self->size();
}

//  const QGeoMapType &QList<QGeoMapType>::at(qsizetype i) const
//  Gives a copy, which Python owns.
extern "C" Q_DECL_EXPORT
QGeoMapType *ritual_cute_geo_map_type_list_at(
    const QList<QGeoMapType> *self,
    long long index) {
  return new QGeoMapType(self->at(index));
}

//  QList<QGeoMapType>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_cute_geo_map_type_list_drop(QList<QGeoMapType> *self) {
  delete self;
}
