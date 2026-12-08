//  Written by dev_tooling.RitualGenerator from the records of
//  QtLocation/6.12.0/QtLocation/private/qgeomappingmanagerengine_p_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtLocation/private/qlocationglobal_p.h>
#include <QtLocation/QtLocation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/private/qgeomappingmanagerengine_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/private/qgeomappingmanagerengine_p.h>
#include <QtLocation/private/qgeomappingmanagerengine_p_p.h>
#include <QtLocation/private/qgeotiledmapreply_p.h>
#include <QtLocation/private/qgeotilespec_p.h>
#include <QtLocation/private/qgeocameracapabilities_p.h>
#include <QtLocation/private/qgeomaptype_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtlocation/src/location/maps/qgeomappingmanagerengine.cpp, line 180, as _ZN31QGeoMappingManagerEnginePrivateC1Ev
inline QGeoMappingManagerEnginePrivate::QGeoMappingManagerEnginePrivate() = default;

//  from ../qtlocation/src/location/maps/qgeomappingmanagerengine.cpp, line 181, as _ZN31QGeoMappingManagerEnginePrivateD1Ev
inline QGeoMappingManagerEnginePrivate::~QGeoMappingManagerEnginePrivate() = default;
//  -----------------------------------------------------------------------

//  QGeoMappingManagerEnginePrivate::QGeoMappingManagerEnginePrivate()
extern "C" Q_DECL_EXPORT
QGeoMappingManagerEnginePrivate *ritual_ZN31QGeoMappingManagerEnginePrivateC1Ev() {
  return new QGeoMappingManagerEnginePrivate();
}

//  QGeoMappingManagerEnginePrivate::~QGeoMappingManagerEnginePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN31QGeoMappingManagerEnginePrivateD1Ev(
    QGeoMappingManagerEnginePrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtLocation/private/qgeomaptype_p.h>
#include <QtCore/qlocale.h>
#include <QtLocation/private/qgeocameracapabilities_p.h>
#include <QtCore/qlist.h>

//  reads the data member QString
//      QGeoMappingManagerEnginePrivate::managerName
extern "C" Q_DECL_EXPORT
QString *ritual_get_31QGeoMappingManagerEnginePrivate11managerName(
    QGeoMappingManagerEnginePrivate *self) {
  return new QString(self->managerName);
}

//  writes the data member QString
//      QGeoMappingManagerEnginePrivate::managerName
extern "C" Q_DECL_EXPORT
void ritual_set_31QGeoMappingManagerEnginePrivate11managerName(
    QGeoMappingManagerEnginePrivate *self,
    const QString *value) {
  self->managerName = *value;
}

//  reads the data member QList<QGeoMapType>
//      QGeoMappingManagerEnginePrivate::supportedMapTypes
extern "C" Q_DECL_EXPORT
QList<QGeoMapType> *ritual_get_31QGeoMappingManagerEnginePrivate17supportedMapTypes(
    QGeoMappingManagerEnginePrivate *self) {
  return &self->supportedMapTypes;
}

//  writes the data member QList<QGeoMapType>
//      QGeoMappingManagerEnginePrivate::supportedMapTypes
extern "C" Q_DECL_EXPORT
void ritual_set_31QGeoMappingManagerEnginePrivate17supportedMapTypes(
    QGeoMappingManagerEnginePrivate *self,
    const QList<QGeoMapType> *value) {
  self->supportedMapTypes = *value;
}

//  reads the data member QLocale QGeoMappingManagerEnginePrivate::locale
extern "C" Q_DECL_EXPORT
QLocale *ritual_get_31QGeoMappingManagerEnginePrivate6locale(
    QGeoMappingManagerEnginePrivate *self) {
  return &self->locale;
}

//  writes the data member QLocale QGeoMappingManagerEnginePrivate::locale
extern "C" Q_DECL_EXPORT
void ritual_set_31QGeoMappingManagerEnginePrivate6locale(
    QGeoMappingManagerEnginePrivate *self,
    const QLocale *value) {
  self->locale = *value;
}

//  reads the data member QGeoCameraCapabilities
//      QGeoMappingManagerEnginePrivate::capabilities_
extern "C" Q_DECL_EXPORT
QGeoCameraCapabilities *ritual_get_31QGeoMappingManagerEnginePrivate13capabilities_(
    QGeoMappingManagerEnginePrivate *self) {
  return &self->capabilities_;
}

//  writes the data member QGeoCameraCapabilities
//      QGeoMappingManagerEnginePrivate::capabilities_
extern "C" Q_DECL_EXPORT
void ritual_set_31QGeoMappingManagerEnginePrivate13capabilities_(
    QGeoMappingManagerEnginePrivate *self,
    const QGeoCameraCapabilities *value) {
  self->capabilities_ = *value;
}

//  reads the data member bool QGeoMappingManagerEnginePrivate::initialized
extern "C" Q_DECL_EXPORT
bool ritual_get_31QGeoMappingManagerEnginePrivate11initialized(
    QGeoMappingManagerEnginePrivate *self) {
  return self->initialized;
}

//  writes the data member bool QGeoMappingManagerEnginePrivate::initialized
extern "C" Q_DECL_EXPORT
void ritual_set_31QGeoMappingManagerEnginePrivate11initialized(
    QGeoMappingManagerEnginePrivate *self,
    bool value) {
  self->initialized = value;
}

//  reads the data member int QGeoMappingManagerEnginePrivate::managerVersion
extern "C" Q_DECL_EXPORT
int ritual_get_31QGeoMappingManagerEnginePrivate14managerVersion(
    QGeoMappingManagerEnginePrivate *self) {
  return self->managerVersion;
}

//  writes the data member int
//      QGeoMappingManagerEnginePrivate::managerVersion
extern "C" Q_DECL_EXPORT
void ritual_set_31QGeoMappingManagerEnginePrivate14managerVersion(
    QGeoMappingManagerEnginePrivate *self,
    int value) {
  self->managerVersion = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QGeoMappingManagerEnginePrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGeoMappingManagerEnginePrivate() {
  return new QMetaType(QMetaType::fromType<QGeoMappingManagerEnginePrivate>());
}
