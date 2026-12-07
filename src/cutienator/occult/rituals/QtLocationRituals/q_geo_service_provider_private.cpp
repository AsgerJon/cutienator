//  Written by dev_tooling.RitualGenerator from the records of
//  QtLocation/6.12.0/QtLocation/private/qgeoserviceprovider_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtLocation/private/qlocationglobal_p.h>
#include <QtLocation/QtLocation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/private/qgeoserviceprovider_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/QMultiHash>
#include <QtCore/QString>
#include <QtCore/QCborMap>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/qgeoserviceprovider.h>
#include <QtLocation/private/qgeoserviceprovider_p.h>
#include <QtLocation/qgeoserviceproviderfactory.h>
#include <QtLocation/qgeocodingmanager.h>
#include <QtLocation/private/qgeomappingmanager_p.h>
#include <QtLocation/qgeoroutingmanager.h>
#include <QtLocation/qplacemanager.h>
#include <QtLocation/qgeocodingmanagerengine.h>
#include <QtLocation/private/qgeomappingmanagerengine_p.h>
#include <QtLocation/qgeoroutingmanagerengine.h>
#include <QtLocation/qplacemanagerengine.h>
#include <QtLocation/private/qplacemanagerengine_p.h>
#include <QtCore/QList>
#include <QtCore/QString>
#include <QtCore/QVariant>
#include <QtCore/QCborArray>
#include <QtCore/QDebug>
#include <QtCore/QStringList>
#include <QtCore/QCoreApplication>
#include <QtCore/QObject>
#include <QtCore/QMetaObject>
#include <QtCore/QMetaEnum>
#include <QtCore/private/qfactoryloader_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtlocation/src/location/maps/qgeoserviceprovider.cpp, line 691, as _ZN26QGeoServiceProviderPrivateC1Ev
inline QGeoServiceProviderPrivate::QGeoServiceProviderPrivate()
{
    metaData.insert(QStringLiteral("index"), -1);
}

//  from ../qtlocation/src/location/maps/qgeoserviceprovider.cpp, line 696, as _ZN26QGeoServiceProviderPrivateD1Ev
inline QGeoServiceProviderPrivate::~QGeoServiceProviderPrivate()
{
}

//  from ../qtlocation/src/location/maps/qgeoserviceprovider.cpp, line 700, as _ZN26QGeoServiceProviderPrivate6unloadEv
inline void QGeoServiceProviderPrivate::unload()
{
    geocodingManager.reset();
    routingManager.reset();
    mappingManager.reset();
    placeManager.reset();

    factory = nullptr;
    error = QGeoServiceProvider::NoError;
    errorString = QLatin1String("");
    metaData = QCborMap();
    metaData.insert(QStringLiteral("index"), -1);
}
//  -----------------------------------------------------------------------

//  QGeoServiceProviderPrivate::QGeoServiceProviderPrivate()
extern "C" Q_DECL_EXPORT
QGeoServiceProviderPrivate *ritual_ZN26QGeoServiceProviderPrivateC1Ev() {
  return new QGeoServiceProviderPrivate();
}

//  QGeoServiceProviderPrivate::~QGeoServiceProviderPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QGeoServiceProviderPrivateD1Ev(
    QGeoServiceProviderPrivate *self) {
  delete self;
}

//  void QGeoServiceProviderPrivate::unload()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QGeoServiceProviderPrivate6unloadEv(
    QGeoServiceProviderPrivate *self) {
  self->unload();
}

//  a QMultiHash<QString, QCborMap> a ritual of QGeoServiceProviderPrivate
//      gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QGeoServiceProviderPrivate__QMultiHash_QString_QCborMap(
    QMultiHash<QString, QCborMap> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qcbormap.h>
#include <QtCore/qvariant.h>
#include <QtCore/qstring.h>
#include <QtCore/qlocale.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  reads the data member QGeoServiceProviderFactory *
//      QGeoServiceProviderPrivate::factory
extern "C" Q_DECL_EXPORT
QGeoServiceProviderFactory *ritual_get_26QGeoServiceProviderPrivate7factory(
    QGeoServiceProviderPrivate *self) {
  return self->factory;
}

//  writes the data member QGeoServiceProviderFactory *
//      QGeoServiceProviderPrivate::factory
extern "C" Q_DECL_EXPORT
void ritual_set_26QGeoServiceProviderPrivate7factory(
    QGeoServiceProviderPrivate *self,
    QGeoServiceProviderFactory *value) {
  self->factory = value;
}

//  reads the data member QCborMap QGeoServiceProviderPrivate::metaData
extern "C" Q_DECL_EXPORT
QCborMap *ritual_get_26QGeoServiceProviderPrivate8metaData(
    QGeoServiceProviderPrivate *self) {
  return &self->metaData;
}

//  writes the data member QCborMap QGeoServiceProviderPrivate::metaData
extern "C" Q_DECL_EXPORT
void ritual_set_26QGeoServiceProviderPrivate8metaData(
    QGeoServiceProviderPrivate *self,
    const QCborMap *value) {
  self->metaData = *value;
}

//  reads the data member QVariantMap
//      QGeoServiceProviderPrivate::parameterMap
extern "C" Q_DECL_EXPORT
QMap<QString, QVariant> *ritual_get_26QGeoServiceProviderPrivate12parameterMap(
    QGeoServiceProviderPrivate *self) {
  return &self->parameterMap;
}

//  writes the data member QVariantMap
//      QGeoServiceProviderPrivate::parameterMap
extern "C" Q_DECL_EXPORT
void ritual_set_26QGeoServiceProviderPrivate12parameterMap(
    QGeoServiceProviderPrivate *self,
    const QMap<QString, QVariant> *value) {
  self->parameterMap = *value;
}

//  reads the data member QVariantMap
//      QGeoServiceProviderPrivate::cleanedParameterMap
extern "C" Q_DECL_EXPORT
QMap<QString, QVariant> *ritual_get_26QGeoServiceProviderPrivate19cleanedParameterMap(
    QGeoServiceProviderPrivate *self) {
  return &self->cleanedParameterMap;
}

//  writes the data member QVariantMap
//      QGeoServiceProviderPrivate::cleanedParameterMap
extern "C" Q_DECL_EXPORT
void ritual_set_26QGeoServiceProviderPrivate19cleanedParameterMap(
    QGeoServiceProviderPrivate *self,
    const QMap<QString, QVariant> *value) {
  self->cleanedParameterMap = *value;
}

//  reads the data member bool QGeoServiceProviderPrivate::experimental
extern "C" Q_DECL_EXPORT
bool ritual_get_26QGeoServiceProviderPrivate12experimental(
    QGeoServiceProviderPrivate *self) {
  return self->experimental;
}

//  writes the data member bool QGeoServiceProviderPrivate::experimental
extern "C" Q_DECL_EXPORT
void ritual_set_26QGeoServiceProviderPrivate12experimental(
    QGeoServiceProviderPrivate *self,
    bool value) {
  self->experimental = value;
}

//  reads the data member QQmlEngine * QGeoServiceProviderPrivate::qmlEngine
extern "C" Q_DECL_EXPORT
QQmlEngine *ritual_get_26QGeoServiceProviderPrivate9qmlEngine(
    QGeoServiceProviderPrivate *self) {
  return self->qmlEngine;
}

//  writes the data member QQmlEngine * QGeoServiceProviderPrivate::qmlEngine
extern "C" Q_DECL_EXPORT
void ritual_set_26QGeoServiceProviderPrivate9qmlEngine(
    QGeoServiceProviderPrivate *self,
    QQmlEngine *value) {
  self->qmlEngine = value;
}

//  reads the data member QGeoServiceProvider::Error
//      QGeoServiceProviderPrivate::geocodeError
extern "C" Q_DECL_EXPORT
QGeoServiceProvider::Error ritual_get_26QGeoServiceProviderPrivate12geocodeError(
    QGeoServiceProviderPrivate *self) {
  return self->geocodeError;
}

//  writes the data member QGeoServiceProvider::Error
//      QGeoServiceProviderPrivate::geocodeError
extern "C" Q_DECL_EXPORT
void ritual_set_26QGeoServiceProviderPrivate12geocodeError(
    QGeoServiceProviderPrivate *self,
    QGeoServiceProvider::Error value) {
  self->geocodeError = value;
}

//  reads the data member QGeoServiceProvider::Error
//      QGeoServiceProviderPrivate::routingError
extern "C" Q_DECL_EXPORT
QGeoServiceProvider::Error ritual_get_26QGeoServiceProviderPrivate12routingError(
    QGeoServiceProviderPrivate *self) {
  return self->routingError;
}

//  writes the data member QGeoServiceProvider::Error
//      QGeoServiceProviderPrivate::routingError
extern "C" Q_DECL_EXPORT
void ritual_set_26QGeoServiceProviderPrivate12routingError(
    QGeoServiceProviderPrivate *self,
    QGeoServiceProvider::Error value) {
  self->routingError = value;
}

//  reads the data member QGeoServiceProvider::Error
//      QGeoServiceProviderPrivate::mappingError
extern "C" Q_DECL_EXPORT
QGeoServiceProvider::Error ritual_get_26QGeoServiceProviderPrivate12mappingError(
    QGeoServiceProviderPrivate *self) {
  return self->mappingError;
}

//  writes the data member QGeoServiceProvider::Error
//      QGeoServiceProviderPrivate::mappingError
extern "C" Q_DECL_EXPORT
void ritual_set_26QGeoServiceProviderPrivate12mappingError(
    QGeoServiceProviderPrivate *self,
    QGeoServiceProvider::Error value) {
  self->mappingError = value;
}

//  reads the data member QGeoServiceProvider::Error
//      QGeoServiceProviderPrivate::placeError
extern "C" Q_DECL_EXPORT
QGeoServiceProvider::Error ritual_get_26QGeoServiceProviderPrivate10placeError(
    QGeoServiceProviderPrivate *self) {
  return self->placeError;
}

//  writes the data member QGeoServiceProvider::Error
//      QGeoServiceProviderPrivate::placeError
extern "C" Q_DECL_EXPORT
void ritual_set_26QGeoServiceProviderPrivate10placeError(
    QGeoServiceProviderPrivate *self,
    QGeoServiceProvider::Error value) {
  self->placeError = value;
}

//  reads the data member QGeoServiceProvider::Error
//      QGeoServiceProviderPrivate::navigationError
extern "C" Q_DECL_EXPORT
QGeoServiceProvider::Error ritual_get_26QGeoServiceProviderPrivate15navigationError(
    QGeoServiceProviderPrivate *self) {
  return self->navigationError;
}

//  writes the data member QGeoServiceProvider::Error
//      QGeoServiceProviderPrivate::navigationError
extern "C" Q_DECL_EXPORT
void ritual_set_26QGeoServiceProviderPrivate15navigationError(
    QGeoServiceProviderPrivate *self,
    QGeoServiceProvider::Error value) {
  self->navigationError = value;
}

//  reads the data member QString
//      QGeoServiceProviderPrivate::geocodeErrorString
extern "C" Q_DECL_EXPORT
QString *ritual_get_26QGeoServiceProviderPrivate18geocodeErrorString(
    QGeoServiceProviderPrivate *self) {
  return new QString(self->geocodeErrorString);
}

//  writes the data member QString
//      QGeoServiceProviderPrivate::geocodeErrorString
extern "C" Q_DECL_EXPORT
void ritual_set_26QGeoServiceProviderPrivate18geocodeErrorString(
    QGeoServiceProviderPrivate *self,
    const QString *value) {
  self->geocodeErrorString = *value;
}

//  reads the data member QString
//      QGeoServiceProviderPrivate::routingErrorString
extern "C" Q_DECL_EXPORT
QString *ritual_get_26QGeoServiceProviderPrivate18routingErrorString(
    QGeoServiceProviderPrivate *self) {
  return new QString(self->routingErrorString);
}

//  writes the data member QString
//      QGeoServiceProviderPrivate::routingErrorString
extern "C" Q_DECL_EXPORT
void ritual_set_26QGeoServiceProviderPrivate18routingErrorString(
    QGeoServiceProviderPrivate *self,
    const QString *value) {
  self->routingErrorString = *value;
}

//  reads the data member QString
//      QGeoServiceProviderPrivate::mappingErrorString
extern "C" Q_DECL_EXPORT
QString *ritual_get_26QGeoServiceProviderPrivate18mappingErrorString(
    QGeoServiceProviderPrivate *self) {
  return new QString(self->mappingErrorString);
}

//  writes the data member QString
//      QGeoServiceProviderPrivate::mappingErrorString
extern "C" Q_DECL_EXPORT
void ritual_set_26QGeoServiceProviderPrivate18mappingErrorString(
    QGeoServiceProviderPrivate *self,
    const QString *value) {
  self->mappingErrorString = *value;
}

//  reads the data member QString
//      QGeoServiceProviderPrivate::placeErrorString
extern "C" Q_DECL_EXPORT
QString *ritual_get_26QGeoServiceProviderPrivate16placeErrorString(
    QGeoServiceProviderPrivate *self) {
  return new QString(self->placeErrorString);
}

//  writes the data member QString
//      QGeoServiceProviderPrivate::placeErrorString
extern "C" Q_DECL_EXPORT
void ritual_set_26QGeoServiceProviderPrivate16placeErrorString(
    QGeoServiceProviderPrivate *self,
    const QString *value) {
  self->placeErrorString = *value;
}

//  reads the data member QString
//      QGeoServiceProviderPrivate::navigationErrorString
extern "C" Q_DECL_EXPORT
QString *ritual_get_26QGeoServiceProviderPrivate21navigationErrorString(
    QGeoServiceProviderPrivate *self) {
  return new QString(self->navigationErrorString);
}

//  writes the data member QString
//      QGeoServiceProviderPrivate::navigationErrorString
extern "C" Q_DECL_EXPORT
void ritual_set_26QGeoServiceProviderPrivate21navigationErrorString(
    QGeoServiceProviderPrivate *self,
    const QString *value) {
  self->navigationErrorString = *value;
}

//  reads the data member QGeoServiceProvider::Error
//      QGeoServiceProviderPrivate::error
extern "C" Q_DECL_EXPORT
QGeoServiceProvider::Error ritual_get_26QGeoServiceProviderPrivate5error(
    QGeoServiceProviderPrivate *self) {
  return self->error;
}

//  writes the data member QGeoServiceProvider::Error
//      QGeoServiceProviderPrivate::error
extern "C" Q_DECL_EXPORT
void ritual_set_26QGeoServiceProviderPrivate5error(
    QGeoServiceProviderPrivate *self,
    QGeoServiceProvider::Error value) {
  self->error = value;
}

//  reads the data member QString QGeoServiceProviderPrivate::errorString
extern "C" Q_DECL_EXPORT
QString *ritual_get_26QGeoServiceProviderPrivate11errorString(
    QGeoServiceProviderPrivate *self) {
  return new QString(self->errorString);
}

//  writes the data member QString QGeoServiceProviderPrivate::errorString
extern "C" Q_DECL_EXPORT
void ritual_set_26QGeoServiceProviderPrivate11errorString(
    QGeoServiceProviderPrivate *self,
    const QString *value) {
  self->errorString = *value;
}

//  reads the data member QString QGeoServiceProviderPrivate::providerName
extern "C" Q_DECL_EXPORT
QString *ritual_get_26QGeoServiceProviderPrivate12providerName(
    QGeoServiceProviderPrivate *self) {
  return new QString(self->providerName);
}

//  writes the data member QString QGeoServiceProviderPrivate::providerName
extern "C" Q_DECL_EXPORT
void ritual_set_26QGeoServiceProviderPrivate12providerName(
    QGeoServiceProviderPrivate *self,
    const QString *value) {
  self->providerName = *value;
}

//  reads the data member QLocale QGeoServiceProviderPrivate::locale
extern "C" Q_DECL_EXPORT
QLocale *ritual_get_26QGeoServiceProviderPrivate6locale(
    QGeoServiceProviderPrivate *self) {
  return &self->locale;
}

//  writes the data member QLocale QGeoServiceProviderPrivate::locale
extern "C" Q_DECL_EXPORT
void ritual_set_26QGeoServiceProviderPrivate6locale(
    QGeoServiceProviderPrivate *self,
    const QLocale *value) {
  self->locale = *value;
}

//  reads the data member bool QGeoServiceProviderPrivate::localeSet
extern "C" Q_DECL_EXPORT
bool ritual_get_26QGeoServiceProviderPrivate9localeSet(
    QGeoServiceProviderPrivate *self) {
  return self->localeSet;
}

//  writes the data member bool QGeoServiceProviderPrivate::localeSet
extern "C" Q_DECL_EXPORT
void ritual_set_26QGeoServiceProviderPrivate9localeSet(
    QGeoServiceProviderPrivate *self,
    bool value) {
  self->localeSet = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QGeoServiceProviderPrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGeoServiceProviderPrivate() {
  return new QMetaType(QMetaType::fromType<QGeoServiceProviderPrivate>());
}
