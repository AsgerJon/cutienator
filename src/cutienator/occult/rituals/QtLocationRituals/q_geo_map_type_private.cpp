//  Written by dev_tooling.RitualGenerator from the records of
//  QtLocation/6.12.0/QtLocation/private/qgeomaptype_p_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtLocation/private/qlocationglobal_p.h>
#include <QtLocation/QtLocation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/private/qgeomaptype_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/private/qgeocameracapabilities_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qvariant.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/private/qgeomaptype_p.h>
#include <QtLocation/private/qgeomaptype_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtlocation/src/location/maps/qgeomaptype.cpp, line 161, as _ZN18QGeoMapTypePrivateC1Ev
inline QGeoMapTypePrivate::QGeoMapTypePrivate() = default;

//  from ../qtlocation/src/location/maps/qgeomaptype.cpp, line 163, as _ZN18QGeoMapTypePrivateC1EN11QGeoMapType8MapStyleERK7QStringS4_bbiRK10QByteArrayRK22QGeoCameraCapabilitiesRK4QMapIS2_8QVariantE
inline QGeoMapTypePrivate::QGeoMapTypePrivate(QGeoMapType::MapStyle style, const QString &name,
                                       const QString &description, bool mobile, bool night,
                                       int mapId, const QByteArray &pluginName,
                                       const QGeoCameraCapabilities &cameraCapabilities,
                                       const QVariantMap &metadata)
:   name_(name), description_(description), pluginName_(pluginName),
    cameraCapabilities_(cameraCapabilities), metadata_(metadata),
    style_(style), mapId_(mapId), mobile_(mobile), night_(night)
{
}

//  from ../qtlocation/src/location/maps/qgeomaptype.cpp, line 174, as _ZNK18QGeoMapTypePrivateeqERKS_
inline bool QGeoMapTypePrivate::operator==(const QGeoMapTypePrivate &other) const
{
    return pluginName_ == other.pluginName_ && style_ == other.style_ && name_ == other.name_ &&
           description_ == other.description_ && mobile_ == other.mobile_ && night_ == other.night_ &&
           mapId_ == other.mapId_ && cameraCapabilities_ == other.cameraCapabilities_ &&
           metadata_ == other.metadata_;
}
//  -----------------------------------------------------------------------

//  QGeoMapTypePrivate::QGeoMapTypePrivate()
extern "C" Q_DECL_EXPORT
QGeoMapTypePrivate *ritual_ZN18QGeoMapTypePrivateC1Ev() {
  return new QGeoMapTypePrivate();
}

//  QGeoMapTypePrivate::QGeoMapTypePrivate(QGeoMapType::MapStyle style, const
//      QString &name, const QString &description, bool mobile, bool night,
//      int mapId, const QByteArray &pluginName, const QGeoCameraCapabilities
//      &cameraCapabilities, const QVariantMap &metadata)
extern "C" Q_DECL_EXPORT
QGeoMapTypePrivate *ritual_ZN18QGeoMapTypePrivateC1EN11QGeoMapType8MapStyleERK7QStringS4_bbiRK10QByteArrayRK22QGeoCameraCapabilitiesRK4QMapIS2_8QVariantE(
    QGeoMapType::MapStyle style,
    const QString *name,
    const QString *description,
    bool mobile,
    bool night,
    int mapId,
    const QByteArray *pluginName,
    const QGeoCameraCapabilities *cameraCapabilities,
    const QMap<QString, QVariant> *metadata) {
  return new QGeoMapTypePrivate(
      style,
      *name,
      *description,
      mobile,
      night,
      mapId,
      *pluginName,
      *cameraCapabilities,
      *metadata);
}

//  bool QGeoMapTypePrivate::operator==(const QGeoMapTypePrivate &other)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QGeoMapTypePrivateeqERKS_(
    const QGeoMapTypePrivate *self,
    const QGeoMapTypePrivate *other) {
  return self->operator==(*other);
}

//  QGeoMapTypePrivate::~QGeoMapTypePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QGeoMapTypePrivateD1Ev(QGeoMapTypePrivate *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QGeoMapTypePrivate::QGeoMapTypePrivate(const QGeoMapTypePrivate &other)
extern "C" Q_DECL_EXPORT
QGeoMapTypePrivate *ritual_ZN18QGeoMapTypePrivateC1ERKS_(
    const QGeoMapTypePrivate *other) {
  return new QGeoMapTypePrivate(*other);
}

//  reads the data member QString QGeoMapTypePrivate::name_
extern "C" Q_DECL_EXPORT
QString *ritual_get_18QGeoMapTypePrivate5name_(QGeoMapTypePrivate *self) {
  return new QString(self->name_);
}

//  writes the data member QString QGeoMapTypePrivate::name_
extern "C" Q_DECL_EXPORT
void ritual_set_18QGeoMapTypePrivate5name_(
    QGeoMapTypePrivate *self,
    const QString *value) {
  self->name_ = *value;
}

//  reads the data member QString QGeoMapTypePrivate::description_
extern "C" Q_DECL_EXPORT
QString *ritual_get_18QGeoMapTypePrivate12description_(
    QGeoMapTypePrivate *self) {
  return new QString(self->description_);
}

//  writes the data member QString QGeoMapTypePrivate::description_
extern "C" Q_DECL_EXPORT
void ritual_set_18QGeoMapTypePrivate12description_(
    QGeoMapTypePrivate *self,
    const QString *value) {
  self->description_ = *value;
}

//  reads the data member QByteArray QGeoMapTypePrivate::pluginName_
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_18QGeoMapTypePrivate11pluginName_(
    QGeoMapTypePrivate *self) {
  return &self->pluginName_;
}

//  writes the data member QByteArray QGeoMapTypePrivate::pluginName_
extern "C" Q_DECL_EXPORT
void ritual_set_18QGeoMapTypePrivate11pluginName_(
    QGeoMapTypePrivate *self,
    const QByteArray *value) {
  self->pluginName_ = *value;
}

//  reads the data member QGeoCameraCapabilities
//      QGeoMapTypePrivate::cameraCapabilities_
extern "C" Q_DECL_EXPORT
QGeoCameraCapabilities *ritual_get_18QGeoMapTypePrivate19cameraCapabilities_(
    QGeoMapTypePrivate *self) {
  return &self->cameraCapabilities_;
}

//  writes the data member QGeoCameraCapabilities
//      QGeoMapTypePrivate::cameraCapabilities_
extern "C" Q_DECL_EXPORT
void ritual_set_18QGeoMapTypePrivate19cameraCapabilities_(
    QGeoMapTypePrivate *self,
    const QGeoCameraCapabilities *value) {
  self->cameraCapabilities_ = *value;
}

//  reads the data member QVariantMap QGeoMapTypePrivate::metadata_
extern "C" Q_DECL_EXPORT
QMap<QString, QVariant> *ritual_get_18QGeoMapTypePrivate9metadata_(
    QGeoMapTypePrivate *self) {
  return &self->metadata_;
}

//  writes the data member QVariantMap QGeoMapTypePrivate::metadata_
extern "C" Q_DECL_EXPORT
void ritual_set_18QGeoMapTypePrivate9metadata_(
    QGeoMapTypePrivate *self,
    const QMap<QString, QVariant> *value) {
  self->metadata_ = *value;
}

//  reads the data member QGeoMapType::MapStyle QGeoMapTypePrivate::style_
extern "C" Q_DECL_EXPORT
QGeoMapType::MapStyle ritual_get_18QGeoMapTypePrivate6style_(
    QGeoMapTypePrivate *self) {
  return self->style_;
}

//  writes the data member QGeoMapType::MapStyle QGeoMapTypePrivate::style_
extern "C" Q_DECL_EXPORT
void ritual_set_18QGeoMapTypePrivate6style_(
    QGeoMapTypePrivate *self,
    QGeoMapType::MapStyle value) {
  self->style_ = value;
}

//  reads the data member int QGeoMapTypePrivate::mapId_
extern "C" Q_DECL_EXPORT
int ritual_get_18QGeoMapTypePrivate6mapId_(QGeoMapTypePrivate *self) {
  return self->mapId_;
}

//  writes the data member int QGeoMapTypePrivate::mapId_
extern "C" Q_DECL_EXPORT
void ritual_set_18QGeoMapTypePrivate6mapId_(
    QGeoMapTypePrivate *self,
    int value) {
  self->mapId_ = value;
}

//  reads the data member bool QGeoMapTypePrivate::mobile_
extern "C" Q_DECL_EXPORT
bool ritual_get_18QGeoMapTypePrivate7mobile_(QGeoMapTypePrivate *self) {
  return self->mobile_;
}

//  writes the data member bool QGeoMapTypePrivate::mobile_
extern "C" Q_DECL_EXPORT
void ritual_set_18QGeoMapTypePrivate7mobile_(
    QGeoMapTypePrivate *self,
    bool value) {
  self->mobile_ = value;
}

//  reads the data member bool QGeoMapTypePrivate::night_
extern "C" Q_DECL_EXPORT
bool ritual_get_18QGeoMapTypePrivate6night_(QGeoMapTypePrivate *self) {
  return self->night_;
}

//  writes the data member bool QGeoMapTypePrivate::night_
extern "C" Q_DECL_EXPORT
void ritual_set_18QGeoMapTypePrivate6night_(
    QGeoMapTypePrivate *self,
    bool value) {
  self->night_ = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QGeoMapTypePrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGeoMapTypePrivate() {
  return new QMetaType(QMetaType::fromType<QGeoMapTypePrivate>());
}
