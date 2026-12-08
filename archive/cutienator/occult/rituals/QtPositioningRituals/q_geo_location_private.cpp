//  Written by dev_tooling.RitualGenerator from the records of
//  QtPositioning/6.12.0/QtPositioning/private/qgeolocation_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtPositioning/private/qpositioningglobal_p.h>
#include <QtPositioning/QtPositioning>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPositioning/private/qgeolocation_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPositioning/qgeolocation.h>
#include <QtPositioning/private/qgeolocation_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtpositioning/src/positioning/qgeolocation.cpp, line 12, as _ZN19QGeoLocationPrivateC1Ev
inline QGeoLocationPrivate::QGeoLocationPrivate()
    : QSharedData()
{
}

//  from ../qtpositioning/src/positioning/qgeolocation.cpp, line 17, as _ZN19QGeoLocationPrivateC1ERKS_
inline QGeoLocationPrivate::QGeoLocationPrivate(const QGeoLocationPrivate &other)
    : QSharedData()
{
    this->address = other.address;
    this->coordinate = other.coordinate;
    this->viewport = other.viewport;
    this->extendedAttributes = other.extendedAttributes;
}

//  from ../qtpositioning/src/positioning/qgeolocation.cpp, line 26, as _ZN19QGeoLocationPrivateD1Ev
inline QGeoLocationPrivate::~QGeoLocationPrivate()
{
}

//  from ../qtpositioning/src/positioning/qgeolocation.cpp, line 30, as _ZNK19QGeoLocationPrivateeqERKS_
inline bool QGeoLocationPrivate::operator==(const QGeoLocationPrivate &other) const
{
    return  (this->address == other.address
            && this->coordinate == other.coordinate
            && this->viewport == other.viewport
            && this->extendedAttributes == other.extendedAttributes);

}

//  from ../qtpositioning/src/positioning/qgeolocation.cpp, line 39, as _ZNK19QGeoLocationPrivate7isEmptyEv
inline bool QGeoLocationPrivate::isEmpty() const
{
    return (address.isEmpty()
            && !coordinate.isValid()
            && viewport.isEmpty()
            && extendedAttributes.isEmpty());
}
//  -----------------------------------------------------------------------

//  QGeoLocationPrivate::QGeoLocationPrivate()
extern "C" Q_DECL_EXPORT
QGeoLocationPrivate *ritual_ZN19QGeoLocationPrivateC1Ev() {
  return new QGeoLocationPrivate();
}

//  QGeoLocationPrivate::QGeoLocationPrivate(const QGeoLocationPrivate
//      &other)
extern "C" Q_DECL_EXPORT
QGeoLocationPrivate *ritual_ZN19QGeoLocationPrivateC1ERKS_(
    const QGeoLocationPrivate *other) {
  return new QGeoLocationPrivate(*other);
}

//  QGeoLocationPrivate::~QGeoLocationPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QGeoLocationPrivateD1Ev(QGeoLocationPrivate *self) {
  delete self;
}

//  bool QGeoLocationPrivate::operator==(const QGeoLocationPrivate &other)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QGeoLocationPrivateeqERKS_(
    const QGeoLocationPrivate *self,
    const QGeoLocationPrivate *other) {
  return self->operator==(*other);
}

//  bool QGeoLocationPrivate::isEmpty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QGeoLocationPrivate7isEmptyEv(
    const QGeoLocationPrivate *self) {
  return self->isEmpty();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtPositioning/qgeoaddress.h>
#include <QtPositioning/qgeocoordinate.h>
#include <QtPositioning/qgeoshape.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  reads the data member QGeoAddress QGeoLocationPrivate::address
extern "C" Q_DECL_EXPORT
QGeoAddress *ritual_get_19QGeoLocationPrivate7address(
    QGeoLocationPrivate *self) {
  return &self->address;
}

//  writes the data member QGeoAddress QGeoLocationPrivate::address
extern "C" Q_DECL_EXPORT
void ritual_set_19QGeoLocationPrivate7address(
    QGeoLocationPrivate *self,
    const QGeoAddress *value) {
  self->address = *value;
}

//  reads the data member QGeoCoordinate QGeoLocationPrivate::coordinate
extern "C" Q_DECL_EXPORT
QGeoCoordinate *ritual_get_19QGeoLocationPrivate10coordinate(
    QGeoLocationPrivate *self) {
  return &self->coordinate;
}

//  writes the data member QGeoCoordinate QGeoLocationPrivate::coordinate
extern "C" Q_DECL_EXPORT
void ritual_set_19QGeoLocationPrivate10coordinate(
    QGeoLocationPrivate *self,
    const QGeoCoordinate *value) {
  self->coordinate = *value;
}

//  reads the data member QGeoShape QGeoLocationPrivate::viewport
extern "C" Q_DECL_EXPORT
QGeoShape *ritual_get_19QGeoLocationPrivate8viewport(
    QGeoLocationPrivate *self) {
  return &self->viewport;
}

//  writes the data member QGeoShape QGeoLocationPrivate::viewport
extern "C" Q_DECL_EXPORT
void ritual_set_19QGeoLocationPrivate8viewport(
    QGeoLocationPrivate *self,
    const QGeoShape *value) {
  self->viewport = *value;
}

//  reads the data member QVariantMap QGeoLocationPrivate::extendedAttributes
extern "C" Q_DECL_EXPORT
QMap<QString, QVariant> *ritual_get_19QGeoLocationPrivate18extendedAttributes(
    QGeoLocationPrivate *self) {
  return &self->extendedAttributes;
}

//  writes the data member QVariantMap
//      QGeoLocationPrivate::extendedAttributes
extern "C" Q_DECL_EXPORT
void ritual_set_19QGeoLocationPrivate18extendedAttributes(
    QGeoLocationPrivate *self,
    const QMap<QString, QVariant> *value) {
  self->extendedAttributes = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QGeoLocationPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGeoLocationPrivate() {
  return new QMetaType(QMetaType::fromType<QGeoLocationPrivate>());
}
