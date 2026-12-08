//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qrangemodel_impl.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#if QT_CONFIG(rangemodel)
#if !defined(Q_QDOC)
#include <QtCore/qrangemodel.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>
#include <QtCore/qmetatype.h>

//  void QRangeModelDetails::PropertyCache::invalidateCaches()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QRangeModelDetails13PropertyCache16invalidateCachesEv(
    QRangeModelDetails::PropertyCache *self) {
  self->invalidateCaches();
}

//  QRangeModelDetails::PropertyCache::~PropertyCache()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QRangeModelDetails13PropertyCacheD1Ev(
    QRangeModelDetails::PropertyCache *self) {
  delete self;
}

//  QRangeModelDetails::PropertyCache::PropertyCache()
extern "C" Q_DECL_EXPORT
QRangeModelDetails::PropertyCache *ritual_ZN18QRangeModelDetails13PropertyCacheC1Ev() {
  return new QRangeModelDetails::PropertyCache();
}

//  QRangeModelDetails::PropertyCache::PropertyCache(const
//      QRangeModelDetails::PropertyCache &other)
extern "C" Q_DECL_EXPORT
QRangeModelDetails::PropertyCache *ritual_ZN18QRangeModelDetails13PropertyCacheC1ERKS0_(
    const QRangeModelDetails::PropertyCache *other) {
  return new QRangeModelDetails::PropertyCache(*other);
}

//  reads the data member QHash<int, QMetaProperty>
//      QRangeModelDetails::PropertyCache::properties
extern "C" Q_DECL_EXPORT
QHash<int, QMetaProperty> *ritual_get_18QRangeModelDetails13PropertyCache10properties(
    QRangeModelDetails::PropertyCache *self) {
  return &self->properties;
}

//  writes the data member QHash<int, QMetaProperty>
//      QRangeModelDetails::PropertyCache::properties
extern "C" Q_DECL_EXPORT
void ritual_set_18QRangeModelDetails13PropertyCache10properties(
    QRangeModelDetails::PropertyCache *self,
    const QHash<int, QMetaProperty> *value) {
  self->properties = *value;
}

//  the QMetaType of QRangeModelDetails::PropertyCache, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRangeModelDetails_PropertyCache() {
  return new QMetaType(QMetaType::fromType<QRangeModelDetails::PropertyCache>());
}

#endif  // !defined(Q_QDOC)
#endif  // QT_CONFIG(rangemodel)
