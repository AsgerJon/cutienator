//  Written by dev_tooling.RitualGenerator from the records of
//  QtPositioning/6.12.0/QtPositioning/private/qgeopositioninfo_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtPositioning/private/qpositioningglobal_p.h>
#include <QtPositioning/QtPositioning>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPositioning/private/qgeopositioninfo_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPositioning/qgeopositioninfo.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPositioning/qgeopositioninfo.h>
#include <QtPositioning/private/qgeopositioninfo_p.h>
#include <QtCore/QHash>
#include <QtCore/QDebug>
#include <QtCore/QDataStream>
#include <QtCore/QtNumeric>
#include <algorithm>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtpositioning/src/positioning/qgeopositioninfo.cpp, line 390, as _ZN23QGeoPositionInfoPrivateD1Ev
inline QGeoPositionInfoPrivate::~QGeoPositionInfoPrivate()
{

}

//  from ../qtpositioning/src/positioning/qgeopositioninfo.cpp, line 378, as _ZN23QGeoPositionInfoPrivateC1Ev
inline QGeoPositionInfoPrivate::QGeoPositionInfoPrivate() : QSharedData()
{
}

//  from ../qtpositioning/src/positioning/qgeopositioninfo.cpp, line 382, as _ZN23QGeoPositionInfoPrivateC1ERKS_
inline QGeoPositionInfoPrivate::QGeoPositionInfoPrivate(const QGeoPositionInfoPrivate &other)
    : QSharedData(other),
      timestamp(other.timestamp),
      coord(other.coord),
      doubleAttribs(other.doubleAttribs)
{
}

//  from ../qtpositioning/src/positioning/qgeopositioninfo.cpp, line 395, as _ZNK23QGeoPositionInfoPrivateeqERKS_
inline bool QGeoPositionInfoPrivate::operator==(const QGeoPositionInfoPrivate &other) const
{
    return timestamp == other.timestamp
           && coord == other.coord
            && doubleAttribs == other.doubleAttribs;
}

//  from ../qtpositioning/src/positioning/qgeopositioninfo.cpp, line 402, as _ZN23QGeoPositionInfoPrivate3getERK16QGeoPositionInfo
inline QGeoPositionInfoPrivate *QGeoPositionInfoPrivate::get(const QGeoPositionInfo &info)
{
    return info.d.data();
}
//  -----------------------------------------------------------------------

//  QGeoPositionInfoPrivate::QGeoPositionInfoPrivate()
extern "C" Q_DECL_EXPORT
QGeoPositionInfoPrivate *ritual_ZN23QGeoPositionInfoPrivateC1Ev() {
  return new QGeoPositionInfoPrivate();
}

//  QGeoPositionInfoPrivate::QGeoPositionInfoPrivate(const
//      QGeoPositionInfoPrivate &other)
extern "C" Q_DECL_EXPORT
QGeoPositionInfoPrivate *ritual_ZN23QGeoPositionInfoPrivateC1ERKS_(
    const QGeoPositionInfoPrivate *other) {
  return new QGeoPositionInfoPrivate(*other);
}

//  QGeoPositionInfoPrivate::~QGeoPositionInfoPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QGeoPositionInfoPrivateD1Ev(QGeoPositionInfoPrivate *self) {
  delete self;
}

//  bool QGeoPositionInfoPrivate::operator==(const QGeoPositionInfoPrivate
//      &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK23QGeoPositionInfoPrivateeqERKS_(
    const QGeoPositionInfoPrivate *self,
    const QGeoPositionInfoPrivate *other) {
  return self->operator==(*other);
}

//  QGeoPositionInfoPrivate *QGeoPositionInfoPrivate::get(const
//      QGeoPositionInfo &info)
extern "C" Q_DECL_EXPORT
QGeoPositionInfoPrivate *ritual_ZN23QGeoPositionInfoPrivate3getERK16QGeoPositionInfo(
    const QGeoPositionInfo *info) {
  return QGeoPositionInfoPrivate::get(*info);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qdatetime.h>
#include <QtPositioning/qgeocoordinate.h>

//  reads the data member QDateTime QGeoPositionInfoPrivate::timestamp
extern "C" Q_DECL_EXPORT
QDateTime *ritual_get_23QGeoPositionInfoPrivate9timestamp(
    QGeoPositionInfoPrivate *self) {
  return &self->timestamp;
}

//  writes the data member QDateTime QGeoPositionInfoPrivate::timestamp
extern "C" Q_DECL_EXPORT
void ritual_set_23QGeoPositionInfoPrivate9timestamp(
    QGeoPositionInfoPrivate *self,
    const QDateTime *value) {
  self->timestamp = *value;
}

//  reads the data member QGeoCoordinate QGeoPositionInfoPrivate::coord
extern "C" Q_DECL_EXPORT
QGeoCoordinate *ritual_get_23QGeoPositionInfoPrivate5coord(
    QGeoPositionInfoPrivate *self) {
  return &self->coord;
}

//  writes the data member QGeoCoordinate QGeoPositionInfoPrivate::coord
extern "C" Q_DECL_EXPORT
void ritual_set_23QGeoPositionInfoPrivate5coord(
    QGeoPositionInfoPrivate *self,
    const QGeoCoordinate *value) {
  self->coord = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  reads the data member QHash<QGeoPositionInfo::Attribute, qreal>
//      QGeoPositionInfoPrivate::doubleAttribs
extern "C" Q_DECL_EXPORT
QHash<QGeoPositionInfo::Attribute, double> *ritual_get_23QGeoPositionInfoPrivate13doubleAttribs(
    QGeoPositionInfoPrivate *self) {
  return &self->doubleAttribs;
}

//  writes the data member QHash<QGeoPositionInfo::Attribute, qreal>
//      QGeoPositionInfoPrivate::doubleAttribs
extern "C" Q_DECL_EXPORT
void ritual_set_23QGeoPositionInfoPrivate13doubleAttribs(
    QGeoPositionInfoPrivate *self,
    const QHash<QGeoPositionInfo::Attribute, double> *value) {
  self->doubleAttribs = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QGeoPositionInfoPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGeoPositionInfoPrivate() {
  return new QMetaType(QMetaType::fromType<QGeoPositionInfoPrivate>());
}
