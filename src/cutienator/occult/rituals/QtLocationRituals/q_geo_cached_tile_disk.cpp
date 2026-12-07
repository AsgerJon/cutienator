//  Written by dev_tooling.RitualGenerator from the records of
//  QtLocation/6.12.0/QtLocation/private/qgeofiletilecache_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtLocation/private/qlocationglobal_p.h>
#include <QtLocation/QtLocation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/private/qgeofiletilecache_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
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

//  QGeoCachedTileDisk::~QGeoCachedTileDisk()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QGeoCachedTileDiskD1Ev(QGeoCachedTileDisk *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtLocation/private/qgeotilespec_p.h>
#include <QtCore/qstring.h>

//  QGeoCachedTileDisk::QGeoCachedTileDisk()
extern "C" Q_DECL_EXPORT
QGeoCachedTileDisk *ritual_ZN18QGeoCachedTileDiskC1Ev() {
  return new QGeoCachedTileDisk();
}

//  QGeoCachedTileDisk::QGeoCachedTileDisk(const QGeoCachedTileDisk &other)
extern "C" Q_DECL_EXPORT
QGeoCachedTileDisk *ritual_ZN18QGeoCachedTileDiskC1ERKS_(
    const QGeoCachedTileDisk *other) {
  return new QGeoCachedTileDisk(*other);
}

//  reads the data member QGeoTileSpec QGeoCachedTileDisk::spec
extern "C" Q_DECL_EXPORT
QGeoTileSpec *ritual_get_18QGeoCachedTileDisk4spec(
    QGeoCachedTileDisk *self) {
  return &self->spec;
}

//  writes the data member QGeoTileSpec QGeoCachedTileDisk::spec
extern "C" Q_DECL_EXPORT
void ritual_set_18QGeoCachedTileDisk4spec(
    QGeoCachedTileDisk *self,
    const QGeoTileSpec *value) {
  self->spec = *value;
}

//  reads the data member QString QGeoCachedTileDisk::filename
extern "C" Q_DECL_EXPORT
QString *ritual_get_18QGeoCachedTileDisk8filename(QGeoCachedTileDisk *self) {
  return new QString(self->filename);
}

//  writes the data member QString QGeoCachedTileDisk::filename
extern "C" Q_DECL_EXPORT
void ritual_set_18QGeoCachedTileDisk8filename(
    QGeoCachedTileDisk *self,
    const QString *value) {
  self->filename = *value;
}

//  reads the data member QString QGeoCachedTileDisk::format
extern "C" Q_DECL_EXPORT
QString *ritual_get_18QGeoCachedTileDisk6format(QGeoCachedTileDisk *self) {
  return new QString(self->format);
}

//  writes the data member QString QGeoCachedTileDisk::format
extern "C" Q_DECL_EXPORT
void ritual_set_18QGeoCachedTileDisk6format(
    QGeoCachedTileDisk *self,
    const QString *value) {
  self->format = *value;
}

//  reads the data member QGeoFileTileCache * QGeoCachedTileDisk::cache
extern "C" Q_DECL_EXPORT
QGeoFileTileCache *ritual_get_18QGeoCachedTileDisk5cache(
    QGeoCachedTileDisk *self) {
  return self->cache;
}

//  writes the data member QGeoFileTileCache * QGeoCachedTileDisk::cache
extern "C" Q_DECL_EXPORT
void ritual_set_18QGeoCachedTileDisk5cache(
    QGeoCachedTileDisk *self,
    QGeoFileTileCache *value) {
  self->cache = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QGeoCachedTileDisk, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGeoCachedTileDisk() {
  return new QMetaType(QMetaType::fromType<QGeoCachedTileDisk>());
}
