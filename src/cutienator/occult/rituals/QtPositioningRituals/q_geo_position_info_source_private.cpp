//  Written by dev_tooling.RitualGenerator from the records of
//  QtPositioning/6.12.0/QtPositioning/private/qgeopositioninfosource_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtPositioning/private/qpositioningglobal_p.h>
#include <QtPositioning/qgeopositioninfosource.h>
#include <QtPositioning/QtPositioning>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPositioning/private/qgeopositioninfosource_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/QMultiHash>
#include <QtCore/QString>
#include <QtCore/QCborMap>
#include <cstring>

//  A QGeoPositionInfoSourcePrivate that Python can take functions over in. Every QGeoPositionInfoSourcePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQGeoPositionInfoSourcePrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQGeoPositionInfoSourcePrivate : public QGeoPositionInfoSourcePrivate {
public:
  using QGeoPositionInfoSourcePrivate::QGeoPositionInfoSourcePrivate;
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
      CuteQGeoPositionInfoSourcePrivateCall0 cuteCall = reinterpret_cast<CuteQGeoPositionInfoSourcePrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QGeoPositionInfoSource *QGeoPositionInfoSourcePrivate::q_func()
extern "C" Q_DECL_EXPORT
QGeoPositionInfoSource *ritual_ZN29QGeoPositionInfoSourcePrivate6q_funcEv(
    QGeoPositionInfoSourcePrivate *self) {
  return self->q_func();
}

//  const QGeoPositionInfoSource *QGeoPositionInfoSourcePrivate::q_func()
//      const
extern "C" Q_DECL_EXPORT
const QGeoPositionInfoSource *ritual_ZNK29QGeoPositionInfoSourcePrivate6q_funcEv(
    const QGeoPositionInfoSourcePrivate *self) {
  return self->q_func();
}

//  QGeoPositionInfoSourcePrivate::~QGeoPositionInfoSourcePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QGeoPositionInfoSourcePrivateD1Ev(
    QGeoPositionInfoSourcePrivate *self) {
  delete self;
}

//  void QGeoPositionInfoSourcePrivate::setPositioningMethods(QGeoPositionInf
//      oSource::PositioningMethods methods)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QGeoPositionInfoSourcePrivate21setPositioningMethodsE6QFlagsIN22QGeoPositionInfoSource17PositioningMethodEE(
    QGeoPositionInfoSourcePrivate *self,
    int methods) {
  self->setPositioningMethods(
      QFlags<QGeoPositionInfoSource::PositioningMethod>::fromInt(methods));
}

//  size_t QGeoPositionInfoSourcePrivate::_qt_property_interval_offset()
extern "C" Q_DECL_EXPORT
size_t ritual_ZN29QGeoPositionInfoSourcePrivate28_qt_property_interval_offsetEv() {
  return QGeoPositionInfoSourcePrivate::_qt_property_interval_offset();
}

//  size_t QGeoPositionInfoSourcePrivate::_qt_property_methods_offset()
extern "C" Q_DECL_EXPORT
size_t ritual_ZN29QGeoPositionInfoSourcePrivate27_qt_property_methods_offsetEv() {
  return QGeoPositionInfoSourcePrivate::_qt_property_methods_offset();
}

//  a QMultiHash<QString, QCborMap> a ritual of QGeoPositionInfoSourcePrivate
//      gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QGeoPositionInfoSourcePrivate__QMultiHash_QString_QCborMap(
    QMultiHash<QString, QCborMap> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtPositioning/private/qgeopositioninfosource_p.h>
#include <QtPositioning/qgeopositioninfosourcefactory.h>
#include <QtCore/QFile>
#include <QtCore/QPluginLoader>
#include <QtCore/QStringList>
#include <QtCore/QCryptographicHash>
#include <QtCore/private/qfactoryloader_p.h>
#include <QtCore/private/qthread_p.h>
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

//  from ../qtpositioning/src/positioning/qgeopositioninfosource.cpp, line 105, as local:qgeopositioninfosource.cpp:pluginComparator
static bool pluginComparator(const QCborMap &p1, const QCborMap &p2)
{
    const QString prio = QStringLiteral("Priority");
    if (p1.contains(prio) && !p2.contains(prio))
        return true;
    if (!p1.contains(prio) && p2.contains(prio))
        return false;
    if (p1.value(prio).isDouble() && !p2.value(prio).isDouble())
        return true;
    if (!p1.value(prio).isDouble() && p2.value(prio).isDouble())
        return false;
    return (p1.value(prio).toDouble() > p2.value(prio).toDouble());
}

//  from ../qtpositioning/src/positioning/qgeopositioninfosource.cpp, line 74, as _ZN29QGeoPositionInfoSourcePrivateD1Ev
inline QGeoPositionInfoSourcePrivate::~QGeoPositionInfoSourcePrivate()
{

}

//  -----------------------------------------------------------------------

//  QGeoPositionInfoSourcePrivate::QGeoPositionInfoSourcePrivate()
extern "C" Q_DECL_EXPORT
QGeoPositionInfoSourcePrivate *ritual_ZN29QGeoPositionInfoSourcePrivateC1Ev() {
  return new CuteQGeoPositionInfoSourcePrivate();
}

//  reads the data member QString QGeoPositionInfoSourcePrivate::sourceName
extern "C" Q_DECL_EXPORT
QString *ritual_get_29QGeoPositionInfoSourcePrivate10sourceName(
    QGeoPositionInfoSourcePrivate *self) {
  return new QString(self->sourceName);
}

//  writes the data member QString QGeoPositionInfoSourcePrivate::sourceName
extern "C" Q_DECL_EXPORT
void ritual_set_29QGeoPositionInfoSourcePrivate10sourceName(
    QGeoPositionInfoSourcePrivate *self,
    const QString *value) {
  self->sourceName = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQGeoPositionInfoSourcePrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QGeoPositionInfoSourcePrivate(
    QGeoPositionInfoSourcePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQGeoPositionInfoSourcePrivate *>(self)->take(key, call);
}

//  the QMetaType of QGeoPositionInfoSourcePrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGeoPositionInfoSourcePrivate() {
  return new QMetaType(QMetaType::fromType<QGeoPositionInfoSourcePrivate>());
}
