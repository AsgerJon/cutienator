//  Written by dev_tooling.RitualGenerator from the records of
//  QtPositioning/6.12.0/QtPositioning/private/qgeosatelliteinfo_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtPositioning/private/qpositioningglobal_p.h>
#include <QtPositioning/QtPositioning>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPositioning/private/qgeosatelliteinfo_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPositioning/qgeosatelliteinfo.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPositioning/qgeosatelliteinfo.h>
#include <QtPositioning/private/qgeosatelliteinfo_p.h>
#include <QtCore/QHash>
#include <QtCore/QDebug>
#include <QtCore/QDataStream>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtpositioning/src/positioning/qgeosatelliteinfo.cpp, line 387, as _ZN24QGeoSatelliteInfoPrivateD1Ev
inline QGeoSatelliteInfoPrivate::~QGeoSatelliteInfoPrivate() {}

//  from ../qtpositioning/src/positioning/qgeosatelliteinfo.cpp, line 373, as _ZN24QGeoSatelliteInfoPrivateC1Ev
inline QGeoSatelliteInfoPrivate::QGeoSatelliteInfoPrivate() : QSharedData()
{

}

//  from ../qtpositioning/src/positioning/qgeosatelliteinfo.cpp, line 378, as _ZN24QGeoSatelliteInfoPrivateC1ERKS_
inline QGeoSatelliteInfoPrivate::QGeoSatelliteInfoPrivate(const QGeoSatelliteInfoPrivate &other)
    : QSharedData(other)
{
    signal = other.signal;
    satId = other.satId;
    system = other.system;
    doubleAttribs = other.doubleAttribs;
}

//  from ../qtpositioning/src/positioning/qgeosatelliteinfo.cpp, line 389, as _ZNK24QGeoSatelliteInfoPrivateeqERKS_
inline bool QGeoSatelliteInfoPrivate::operator==(const QGeoSatelliteInfoPrivate &other) const
{
    return signal == other.signal
           && satId == other.satId
           && system == other.system
           && doubleAttribs == other.doubleAttribs;
}

//  from ../qtpositioning/src/positioning/qgeosatelliteinfo.cpp, line 397, as _ZN24QGeoSatelliteInfoPrivate3getERK17QGeoSatelliteInfo
inline QGeoSatelliteInfoPrivate *QGeoSatelliteInfoPrivate::get(const QGeoSatelliteInfo &info)
{
    return info.d.data();
}
//  -----------------------------------------------------------------------

//  QGeoSatelliteInfoPrivate::QGeoSatelliteInfoPrivate()
extern "C" Q_DECL_EXPORT
QGeoSatelliteInfoPrivate *ritual_ZN24QGeoSatelliteInfoPrivateC1Ev() {
  return new QGeoSatelliteInfoPrivate();
}

//  QGeoSatelliteInfoPrivate::QGeoSatelliteInfoPrivate(const
//      QGeoSatelliteInfoPrivate &other)
extern "C" Q_DECL_EXPORT
QGeoSatelliteInfoPrivate *ritual_ZN24QGeoSatelliteInfoPrivateC1ERKS_(
    const QGeoSatelliteInfoPrivate *other) {
  return new QGeoSatelliteInfoPrivate(*other);
}

//  QGeoSatelliteInfoPrivate::~QGeoSatelliteInfoPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QGeoSatelliteInfoPrivateD1Ev(
    QGeoSatelliteInfoPrivate *self) {
  delete self;
}

//  bool QGeoSatelliteInfoPrivate::operator==(const QGeoSatelliteInfoPrivate
//      &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK24QGeoSatelliteInfoPrivateeqERKS_(
    const QGeoSatelliteInfoPrivate *self,
    const QGeoSatelliteInfoPrivate *other) {
  return self->operator==(*other);
}

//  QGeoSatelliteInfoPrivate *QGeoSatelliteInfoPrivate::get(const
//      QGeoSatelliteInfo &info)
extern "C" Q_DECL_EXPORT
QGeoSatelliteInfoPrivate *ritual_ZN24QGeoSatelliteInfoPrivate3getERK17QGeoSatelliteInfo(
    const QGeoSatelliteInfo *info) {
  return QGeoSatelliteInfoPrivate::get(*info);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member int QGeoSatelliteInfoPrivate::signal
extern "C" Q_DECL_EXPORT
int ritual_get_24QGeoSatelliteInfoPrivate6signal(
    QGeoSatelliteInfoPrivate *self) {
  return self->signal;
}

//  writes the data member int QGeoSatelliteInfoPrivate::signal
extern "C" Q_DECL_EXPORT
void ritual_set_24QGeoSatelliteInfoPrivate6signal(
    QGeoSatelliteInfoPrivate *self,
    int value) {
  self->signal = value;
}

//  reads the data member int QGeoSatelliteInfoPrivate::satId
extern "C" Q_DECL_EXPORT
int ritual_get_24QGeoSatelliteInfoPrivate5satId(
    QGeoSatelliteInfoPrivate *self) {
  return self->satId;
}

//  writes the data member int QGeoSatelliteInfoPrivate::satId
extern "C" Q_DECL_EXPORT
void ritual_set_24QGeoSatelliteInfoPrivate5satId(
    QGeoSatelliteInfoPrivate *self,
    int value) {
  self->satId = value;
}

//  reads the data member QGeoSatelliteInfo::SatelliteSystem
//      QGeoSatelliteInfoPrivate::system
extern "C" Q_DECL_EXPORT
QGeoSatelliteInfo::SatelliteSystem ritual_get_24QGeoSatelliteInfoPrivate6system(
    QGeoSatelliteInfoPrivate *self) {
  return self->system;
}

//  writes the data member QGeoSatelliteInfo::SatelliteSystem
//      QGeoSatelliteInfoPrivate::system
extern "C" Q_DECL_EXPORT
void ritual_set_24QGeoSatelliteInfoPrivate6system(
    QGeoSatelliteInfoPrivate *self,
    QGeoSatelliteInfo::SatelliteSystem value) {
  self->system = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  reads the data member QHash<QGeoSatelliteInfo::Attribute, qreal>
//      QGeoSatelliteInfoPrivate::doubleAttribs
extern "C" Q_DECL_EXPORT
QHash<QGeoSatelliteInfo::Attribute, double> *ritual_get_24QGeoSatelliteInfoPrivate13doubleAttribs(
    QGeoSatelliteInfoPrivate *self) {
  return &self->doubleAttribs;
}

//  writes the data member QHash<QGeoSatelliteInfo::Attribute, qreal>
//      QGeoSatelliteInfoPrivate::doubleAttribs
extern "C" Q_DECL_EXPORT
void ritual_set_24QGeoSatelliteInfoPrivate13doubleAttribs(
    QGeoSatelliteInfoPrivate *self,
    const QHash<QGeoSatelliteInfo::Attribute, double> *value) {
  self->doubleAttribs = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QGeoSatelliteInfoPrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGeoSatelliteInfoPrivate() {
  return new QMetaType(QMetaType::fromType<QGeoSatelliteInfoPrivate>());
}
