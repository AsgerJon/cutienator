//  Written by dev_tooling.RitualGenerator from the records of
//  QtDBus/6.12.0/QtDBus/private/qdbusabstractadaptor_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtDBus/qtdbusglobal.h>
#include <QtDBus/private/qtdbusglobal_p.h>
#if !defined(QT_NO_DBUS)
#include <QtDBus/private/qtdbusglobal_p.h>
#include <QtDBus/qdbusabstractadaptor.h>
#include <QtDBus/QtDBus>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDBus/private/qdbusabstractadaptor_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDBus/qdbusabstractadaptor.h>
#include <QtDBus/private/qdbusabstractadaptor_p.h>
#include <QtCore/qcoreapplication.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qset.h>
#include <QtCore/qthread.h>
#include <QtDBus/qdbusconnection.h>
#include <QtDBus/private/qdbusconnection_p.h>  // for qDBusParametersForMethod
#include <QtDBus/private/qdbusmetatype_p.h>
#include <algorithm>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/dbus/qdbusabstractadaptor.cpp, line 60, as _ZN27QDBusAbstractAdaptorPrivate24retrieveIntrospectionXmlEP20QDBusAbstractAdaptor
#if !defined(QT_NO_DBUS)
inline QString QDBusAbstractAdaptorPrivate::retrieveIntrospectionXml(QDBusAbstractAdaptor *adaptor)
{
    return adaptor->d_func()->xml;
}
#endif  // !defined(QT_NO_DBUS)

//  from src/dbus/qdbusabstractadaptor.cpp, line 65, as _ZN27QDBusAbstractAdaptorPrivate20saveIntrospectionXmlEP20QDBusAbstractAdaptorRK7QString
#if !defined(QT_NO_DBUS)
inline void QDBusAbstractAdaptorPrivate::saveIntrospectionXml(QDBusAbstractAdaptor *adaptor,
                                                       const QString &xml)
{
    adaptor->d_func()->xml = xml;
}
#endif  // !defined(QT_NO_DBUS)
//  -----------------------------------------------------------------------

//  A QDBusAbstractAdaptorPrivate that Python can take functions over in. Every QDBusAbstractAdaptorPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQDBusAbstractAdaptorPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQDBusAbstractAdaptorPrivate : public QDBusAbstractAdaptorPrivate {
public:
  using QDBusAbstractAdaptorPrivate::QDBusAbstractAdaptorPrivate;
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
      CuteQDBusAbstractAdaptorPrivateCall0 cuteCall = reinterpret_cast<CuteQDBusAbstractAdaptorPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QDBusAbstractAdaptor *QDBusAbstractAdaptorPrivate::q_func()
extern "C" Q_DECL_EXPORT
QDBusAbstractAdaptor *ritual_ZN27QDBusAbstractAdaptorPrivate6q_funcEv(
    QDBusAbstractAdaptorPrivate *self) {
  return self->q_func();
}

//  const QDBusAbstractAdaptor *QDBusAbstractAdaptorPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QDBusAbstractAdaptor *ritual_ZNK27QDBusAbstractAdaptorPrivate6q_funcEv(
    const QDBusAbstractAdaptorPrivate *self) {
  return self->q_func();
}

//  QDBusAbstractAdaptorPrivate::QDBusAbstractAdaptorPrivate()
extern "C" Q_DECL_EXPORT
QDBusAbstractAdaptorPrivate *ritual_ZN27QDBusAbstractAdaptorPrivateC1Ev() {
  return new CuteQDBusAbstractAdaptorPrivate();
}

#if !defined(QT_NO_DBUS)
//  QString QDBusAbstractAdaptorPrivate::retrieveIntrospectionXml(QDBusAbstra
//      ctAdaptor *adaptor)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN27QDBusAbstractAdaptorPrivate24retrieveIntrospectionXmlEP20QDBusAbstractAdaptor(
    QDBusAbstractAdaptor *adaptor) {
  return new QString(
      QDBusAbstractAdaptorPrivate::retrieveIntrospectionXml(
          adaptor));
}
#endif  // !defined(QT_NO_DBUS)

#if !defined(QT_NO_DBUS)
//  void
//      QDBusAbstractAdaptorPrivate::saveIntrospectionXml(QDBusAbstractAdapto
//      r *adaptor, const QString &xml)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QDBusAbstractAdaptorPrivate20saveIntrospectionXmlEP20QDBusAbstractAdaptorRK7QString(
    QDBusAbstractAdaptor *adaptor,
    const QString *xml) {
  QDBusAbstractAdaptorPrivate::saveIntrospectionXml(adaptor, *xml);
}
#endif  // !defined(QT_NO_DBUS)

#endif  // !defined(QT_NO_DBUS)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_DBUS)

//  reads the data member QString QDBusAbstractAdaptorPrivate::xml
extern "C" Q_DECL_EXPORT
QString *ritual_get_27QDBusAbstractAdaptorPrivate3xml(
    QDBusAbstractAdaptorPrivate *self) {
  return new QString(self->xml);
}

//  writes the data member QString QDBusAbstractAdaptorPrivate::xml
extern "C" Q_DECL_EXPORT
void ritual_set_27QDBusAbstractAdaptorPrivate3xml(
    QDBusAbstractAdaptorPrivate *self,
    const QString *value) {
  self->xml = *value;
}

//  reads the data member bool QDBusAbstractAdaptorPrivate::autoRelaySignals
extern "C" Q_DECL_EXPORT
bool ritual_get_27QDBusAbstractAdaptorPrivate16autoRelaySignals(
    QDBusAbstractAdaptorPrivate *self) {
  return self->autoRelaySignals;
}

//  writes the data member bool QDBusAbstractAdaptorPrivate::autoRelaySignals
extern "C" Q_DECL_EXPORT
void ritual_set_27QDBusAbstractAdaptorPrivate16autoRelaySignals(
    QDBusAbstractAdaptorPrivate *self,
    bool value) {
  self->autoRelaySignals = value;
}

#endif  // !defined(QT_NO_DBUS)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_DBUS)

//  a Python function taken by a CuteQDBusAbstractAdaptorPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QDBusAbstractAdaptorPrivate(
    QDBusAbstractAdaptorPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQDBusAbstractAdaptorPrivate *>(self)->take(key, call);
}

//  the QMetaType of QDBusAbstractAdaptorPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDBusAbstractAdaptorPrivate() {
  return new QMetaType(QMetaType::fromType<QDBusAbstractAdaptorPrivate>());
}

#endif  // !defined(QT_NO_DBUS)
