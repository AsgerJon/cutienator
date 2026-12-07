//  Written by dev_tooling.RitualGenerator from the records of
//  QtLocation/6.12.0/QtLocation/private/qgeofiletilecache_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtLocation/private/qlocationglobal_p.h>
#include <QtLocation/QtLocation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/private/qgeofiletilecache_p.h>
#include <QtLocation/private/qgeotilespec_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/QSharedPointer>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/private/qgeofiletilecache_p.h>
#include <QtLocation/private/qgeotilespec_p.h>
#include <QtLocation/private/qgeomappingmanager_p.h>
#include <QtCore/QDir>
#include <QtCore/QStandardPaths>
#include <QtCore/QMetaType>
#include <QtGui/QPixmap>
#include <QtCore/QDebug>
#include <QtCore/qsavefile.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

using namespace Qt::StringLiterals;

//  from ../qtlocation/src/location/maps/qgeofiletilecache.cpp, line 51, as _ZN18QGeoCachedTileDiskD1Ev
inline QGeoCachedTileDisk::~QGeoCachedTileDisk()
{
    if (cache)
        cache->evictFromDiskCache(this);
}
//  -----------------------------------------------------------------------

//  void QCache3QTileEvictionPolicy::aboutToBeRemoved(const QGeoTileSpec
//      &key, QSharedPointer<QGeoCachedTileDisk> obj)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QCache3QTileEvictionPolicy16aboutToBeRemovedERK12QGeoTileSpec14QSharedPointerI18QGeoCachedTileDiskE(
    QCache3QTileEvictionPolicy *self,
    const QGeoTileSpec *key,
    const QSharedPointer<QGeoCachedTileDisk> *obj) {
  self->aboutToBeRemoved(*key, *obj);
}

//  void QCache3QTileEvictionPolicy::aboutToBeEvicted(const QGeoTileSpec
//      &key, QSharedPointer<QGeoCachedTileDisk> obj)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QCache3QTileEvictionPolicy16aboutToBeEvictedERK12QGeoTileSpec14QSharedPointerI18QGeoCachedTileDiskE(
    QCache3QTileEvictionPolicy *self,
    const QGeoTileSpec *key,
    const QSharedPointer<QGeoCachedTileDisk> *obj) {
  self->aboutToBeEvicted(*key, *obj);
}

//  QCache3QTileEvictionPolicy::~QCache3QTileEvictionPolicy()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QCache3QTileEvictionPolicyD1Ev(
    QCache3QTileEvictionPolicy *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QCache3QTileEvictionPolicy::QCache3QTileEvictionPolicy()
extern "C" Q_DECL_EXPORT
QCache3QTileEvictionPolicy *ritual_ZN26QCache3QTileEvictionPolicyC1Ev() {
  return new QCache3QTileEvictionPolicy();
}

//  QCache3QTileEvictionPolicy::QCache3QTileEvictionPolicy(const
//      QCache3QTileEvictionPolicy &other)
extern "C" Q_DECL_EXPORT
QCache3QTileEvictionPolicy *ritual_ZN26QCache3QTileEvictionPolicyC1ERKS_(
    const QCache3QTileEvictionPolicy *other) {
  return new QCache3QTileEvictionPolicy(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  a QSharedPointer<QGeoCachedTileDisk> Python holds (get)
extern "C" Q_DECL_EXPORT
QGeoCachedTileDisk *ritual_get_QCache3QTileEvictionPolicy__qsp_QGeoCachedTileDisk(
    QSharedPointer<QGeoCachedTileDisk> *self) {
  return self->get();
}

//  a QSharedPointer<QGeoCachedTileDisk> Python holds (share)
extern "C" Q_DECL_EXPORT
QSharedPointer<QGeoCachedTileDisk> *ritual_share_QCache3QTileEvictionPolicy__qsp_QGeoCachedTileDisk(
    QGeoCachedTileDisk *self) {
  return new QSharedPointer<QGeoCachedTileDisk>(self);
}

//  a QSharedPointer<QGeoCachedTileDisk> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_QCache3QTileEvictionPolicy__qsp_QGeoCachedTileDisk(
    QSharedPointer<QGeoCachedTileDisk> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCache3QTileEvictionPolicy, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCache3QTileEvictionPolicy() {
  return new QMetaType(QMetaType::fromType<QCache3QTileEvictionPolicy>());
}
