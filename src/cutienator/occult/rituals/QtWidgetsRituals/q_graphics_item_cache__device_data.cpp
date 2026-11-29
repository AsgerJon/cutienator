//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qgraphicsitem_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/6.12.0/QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
#include <QtWidgets/6.12.0/QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/6.12.0/QtWidgets/private/qgraphicsitem_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QGraphicsItemCache::DeviceData::DeviceData()
extern "C" Q_DECL_EXPORT
QGraphicsItemCache::DeviceData *ritual_ZN18QGraphicsItemCache10DeviceDataC1Ev() {
  return new QGraphicsItemCache::DeviceData();
}

//  QGraphicsItemCache::DeviceData::~DeviceData()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QGraphicsItemCache10DeviceDataD1Ev(
    QGraphicsItemCache::DeviceData *self) {
  delete self;
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
#include <QtGui/qtransform.h>
#include <QtCore/qpoint.h>
#include <QtGui/qpixmapcache.h>

//  QGraphicsItemCache::DeviceData::DeviceData(const
//      QGraphicsItemCache::DeviceData &other)
extern "C" Q_DECL_EXPORT
QGraphicsItemCache::DeviceData *ritual_ZN18QGraphicsItemCache10DeviceDataC1ERKS0_(
    const QGraphicsItemCache::DeviceData *other) {
  return new QGraphicsItemCache::DeviceData(*other);
}

//  reads the data member QTransform
//      QGraphicsItemCache::DeviceData::lastTransform
extern "C" Q_DECL_EXPORT
QTransform *ritual_get_18QGraphicsItemCache10DeviceData13lastTransform(
    QGraphicsItemCache::DeviceData *self) {
  return &self->lastTransform;
}

//  writes the data member QTransform
//      QGraphicsItemCache::DeviceData::lastTransform
extern "C" Q_DECL_EXPORT
void ritual_set_18QGraphicsItemCache10DeviceData13lastTransform(
    QGraphicsItemCache::DeviceData *self,
    const QTransform *value) {
  self->lastTransform = *value;
}

//  reads the data member QPoint QGraphicsItemCache::DeviceData::cacheIndent
extern "C" Q_DECL_EXPORT
QPoint *ritual_get_18QGraphicsItemCache10DeviceData11cacheIndent(
    QGraphicsItemCache::DeviceData *self) {
  return &self->cacheIndent;
}

//  writes the data member QPoint QGraphicsItemCache::DeviceData::cacheIndent
extern "C" Q_DECL_EXPORT
void ritual_set_18QGraphicsItemCache10DeviceData11cacheIndent(
    QGraphicsItemCache::DeviceData *self,
    const QPoint *value) {
  self->cacheIndent = *value;
}

//  reads the data member QPixmapCache::Key
//      QGraphicsItemCache::DeviceData::key
extern "C" Q_DECL_EXPORT
QPixmapCache::Key *ritual_get_18QGraphicsItemCache10DeviceData3key(
    QGraphicsItemCache::DeviceData *self) {
  return &self->key;
}

//  writes the data member QPixmapCache::Key
//      QGraphicsItemCache::DeviceData::key
extern "C" Q_DECL_EXPORT
void ritual_set_18QGraphicsItemCache10DeviceData3key(
    QGraphicsItemCache::DeviceData *self,
    const QPixmapCache::Key *value) {
  self->key = *value;
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)
