//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qrangemodel_impl.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#if QT_CONFIG(rangemodel)
#if !defined(Q_QDOC)
#include <QtCore/qrangemodel.h>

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

#endif  // !defined(Q_QDOC)
#endif  // QT_CONFIG(rangemodel)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(rangemodel)
#if !defined(Q_QDOC)
#include <QtCore/qmetaobject.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  QRangeModelDetails::PropertyCache::PropertyCache()
extern "C" Q_DECL_EXPORT
QRangeModelDetails::PropertyCache *ritual_ZN18QRangeModelDetails13PropertyCacheC1Ev() {
  return new QRangeModelDetails::PropertyCache();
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

#endif  // !defined(Q_QDOC)
#endif  // QT_CONFIG(rangemodel)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(rangemodel)
#if !defined(Q_QDOC)

//  the QMetaType of QRangeModelDetails::PropertyCache, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRangeModelDetails_PropertyCache() {
  return new QMetaType(QMetaType::fromType<QRangeModelDetails::PropertyCache>());
}

#endif  // !defined(Q_QDOC)
#endif  // QT_CONFIG(rangemodel)
