//  Written by dev_tooling.RitualGenerator from the records of
//  QtPositioning/6.12.0/QtPositioning/private/qgeosatelliteinfosource_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtPositioning/private/qpositioningglobal_p.h>
#include <QtPositioning/QtPositioning>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPositioning/private/qgeosatelliteinfosource_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  A QGeoSatelliteInfoSourcePrivate that Python can take functions over in. Every QGeoSatelliteInfoSourcePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQGeoSatelliteInfoSourcePrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQGeoSatelliteInfoSourcePrivate : public QGeoSatelliteInfoSourcePrivate {
public:
  using QGeoSatelliteInfoSourcePrivate::QGeoSatelliteInfoSourcePrivate;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQGeoSatelliteInfoSourcePrivateCall0 cuteCall = reinterpret_cast<CuteQGeoSatelliteInfoSourcePrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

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
  return new CuteQGeoSatelliteInfoSourcePrivate();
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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQGeoSatelliteInfoSourcePrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QGeoSatelliteInfoSourcePrivate(
    QGeoSatelliteInfoSourcePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQGeoSatelliteInfoSourcePrivate *>(self)->take(key, call);
}

//  the QMetaType of QGeoSatelliteInfoSourcePrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGeoSatelliteInfoSourcePrivate() {
  return new QMetaType(QMetaType::fromType<QGeoSatelliteInfoSourcePrivate>());
}
