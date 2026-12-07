//  Written by dev_tooling.RitualGenerator from the records of
//  QtScxml/6.12.0/QtScxml/private/qscxmlinvokableservice_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtScxml/private/qscxmlglobals_p.h>
#include <QtScxml/QtScxml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtScxml/private/qscxmlinvokableservice_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtScxml/qscxmlexecutablecontent.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtScxml/private/qscxmlglobals_p.h>
#include <QtScxml/private/qscxmlinvokableservice_p.h>
#include <QtScxml/private/qscxmlstatemachine_p.h>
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

//  from ../qtscxml/src/scxml/qscxmlinvokableservice.cpp, line 124, as _ZN36QScxmlInvokableServiceFactoryPrivateC1ERKN23QScxmlExecutableContent10InvokeInfoERK5QListIiERKS4_INS0_13ParameterInfoEE
inline QScxmlInvokableServiceFactoryPrivate::QScxmlInvokableServiceFactoryPrivate(
        const QScxmlExecutableContent::InvokeInfo &invokeInfo,
        const QList<QScxmlExecutableContent::StringId> &namelist,
        const QList<QScxmlExecutableContent::ParameterInfo> &parameters)
    : invokeInfo(invokeInfo)
    , names(namelist)
    , parameters(parameters)
{}
//  -----------------------------------------------------------------------

//  A QScxmlInvokableServiceFactoryPrivate that Python can take functions over in. Every QScxmlInvokableServiceFactoryPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQScxmlInvokableServiceFactoryPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQScxmlInvokableServiceFactoryPrivate : public QScxmlInvokableServiceFactoryPrivate {
public:
  using QScxmlInvokableServiceFactoryPrivate::QScxmlInvokableServiceFactoryPrivate;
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
      CuteQScxmlInvokableServiceFactoryPrivateCall0 cuteCall = reinterpret_cast<CuteQScxmlInvokableServiceFactoryPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QScxmlInvokableServiceFactoryPrivate::QScxmlInvokableServiceFactoryPrivat
//      e(const QScxmlExecutableContent::InvokeInfo &invokeInfo, const
//      QList<QScxmlExecutableContent::StringId> &names, const
//      QList<QScxmlExecutableContent::ParameterInfo> &parameters)
extern "C" Q_DECL_EXPORT
QScxmlInvokableServiceFactoryPrivate *ritual_ZN36QScxmlInvokableServiceFactoryPrivateC1ERKN23QScxmlExecutableContent10InvokeInfoERK5QListIiERKS4_INS0_13ParameterInfoEE(
    const QScxmlExecutableContent::InvokeInfo *invokeInfo,
    const QList<QScxmlExecutableContent::StringId> *names,
    const QList<QScxmlExecutableContent::ParameterInfo> *parameters) {
  return new CuteQScxmlInvokableServiceFactoryPrivate(
      *invokeInfo,
      *names,
      *parameters);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  reads the data member QScxmlExecutableContent::InvokeInfo
//      QScxmlInvokableServiceFactoryPrivate::invokeInfo
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::InvokeInfo *ritual_get_36QScxmlInvokableServiceFactoryPrivate10invokeInfo(
    QScxmlInvokableServiceFactoryPrivate *self) {
  return &self->invokeInfo;
}

//  writes the data member QScxmlExecutableContent::InvokeInfo
//      QScxmlInvokableServiceFactoryPrivate::invokeInfo
extern "C" Q_DECL_EXPORT
void ritual_set_36QScxmlInvokableServiceFactoryPrivate10invokeInfo(
    QScxmlInvokableServiceFactoryPrivate *self,
    const QScxmlExecutableContent::InvokeInfo *value) {
  self->invokeInfo = *value;
}

//  reads the data member QList<QScxmlExecutableContent::StringId>
//      QScxmlInvokableServiceFactoryPrivate::names
extern "C" Q_DECL_EXPORT
QList<int> *ritual_get_36QScxmlInvokableServiceFactoryPrivate5names(
    QScxmlInvokableServiceFactoryPrivate *self) {
  return &self->names;
}

//  writes the data member QList<QScxmlExecutableContent::StringId>
//      QScxmlInvokableServiceFactoryPrivate::names
extern "C" Q_DECL_EXPORT
void ritual_set_36QScxmlInvokableServiceFactoryPrivate5names(
    QScxmlInvokableServiceFactoryPrivate *self,
    const QList<int> *value) {
  self->names = *value;
}

//  reads the data member QList<QScxmlExecutableContent::ParameterInfo>
//      QScxmlInvokableServiceFactoryPrivate::parameters
extern "C" Q_DECL_EXPORT
QList<QScxmlExecutableContent::ParameterInfo> *ritual_get_36QScxmlInvokableServiceFactoryPrivate10parameters(
    QScxmlInvokableServiceFactoryPrivate *self) {
  return &self->parameters;
}

//  writes the data member QList<QScxmlExecutableContent::ParameterInfo>
//      QScxmlInvokableServiceFactoryPrivate::parameters
extern "C" Q_DECL_EXPORT
void ritual_set_36QScxmlInvokableServiceFactoryPrivate10parameters(
    QScxmlInvokableServiceFactoryPrivate *self,
    const QList<QScxmlExecutableContent::ParameterInfo> *value) {
  self->parameters = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQScxmlInvokableServiceFactoryPrivate,
//      for the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QScxmlInvokableServiceFactoryPrivate(
    QScxmlInvokableServiceFactoryPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQScxmlInvokableServiceFactoryPrivate *>(self)->take(key, call);
}

//  the QMetaType of QScxmlInvokableServiceFactoryPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QScxmlInvokableServiceFactoryPrivate() {
  return new QMetaType(QMetaType::fromType<QScxmlInvokableServiceFactoryPrivate>());
}
