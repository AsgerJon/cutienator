//  Written by dev_tooling.RitualGenerator from the records of
//  QtPositioning/6.12.0/QtPositioning/private/qgeosatelliteinfosource_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtPositioning/6.12.0/QtPositioning/private/qpositioningglobal_p.h>
#include <QtPositioning/QtPositioning>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPositioning/6.12.0/QtPositioning/private/qgeosatelliteinfosource_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QGeoSatelliteInfoSourcePrivate::~QGeoSatelliteInfoSourcePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QGeoSatelliteInfoSourcePrivateD1Ev(
    QGeoSatelliteInfoSourcePrivate *self) {
  delete self;
}

//  size_t QGeoSatelliteInfoSourcePrivate::_qt_property_interval_offset()
extern "C" Q_DECL_EXPORT
size_t ritual_ZN30QGeoSatelliteInfoSourcePrivate28_qt_property_interval_offsetEv() {
  return QGeoSatelliteInfoSourcePrivate::_qt_property_interval_offset();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPositioning/qgeosatelliteinfosource.h>
#include <QtPositioning/private/qgeosatelliteinfosource_p.h>
#include <QtPositioning/qgeopositioninfosourcefactory.h>
#include <QtPositioning/private/qgeopositioninfosource_p.h>
#include <QtCore/QPluginLoader>
#include <QtCore/QStringList>
#include <QtCore/QCryptographicHash>
#include <QtCore/private/qfactoryloader_p.h>
#include <QtCore/QFile>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtpositioning/src/positioning/qgeosatelliteinfosource.cpp, line 56, as _ZN30QGeoSatelliteInfoSourcePrivateD1Ev
inline QGeoSatelliteInfoSourcePrivate::~QGeoSatelliteInfoSourcePrivate()
{

}

//  -----------------------------------------------------------------------

//  QGeoSatelliteInfoSourcePrivate::QGeoSatelliteInfoSourcePrivate()
extern "C" Q_DECL_EXPORT
QGeoSatelliteInfoSourcePrivate *ritual_ZN30QGeoSatelliteInfoSourcePrivateC1Ev() {
  return new QGeoSatelliteInfoSourcePrivate();
}

//  reads the data member QString
//      QGeoSatelliteInfoSourcePrivate::providerName
extern "C" Q_DECL_EXPORT
QString *ritual_get_30QGeoSatelliteInfoSourcePrivate12providerName(
    QGeoSatelliteInfoSourcePrivate *self) {
  return new QString(self->providerName);
}

//  writes the data member QString
//      QGeoSatelliteInfoSourcePrivate::providerName
extern "C" Q_DECL_EXPORT
void ritual_set_30QGeoSatelliteInfoSourcePrivate12providerName(
    QGeoSatelliteInfoSourcePrivate *self,
    const QString *value) {
  self->providerName = *value;
}
