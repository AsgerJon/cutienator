//  Written by dev_tooling.RitualGenerator from the records of
//  QtRemoteObjects/6.12.0/QtRemoteObjects/private/qremoteobjectnode_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtRemoteObjects/qremoteobjectnode.h>
#include <QtRemoteObjects/QtRemoteObjects>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtRemoteObjects/private/qremoteobjectnode_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qmetaobjectbuilder_p.h>
#include <QtRemoteObjects/private/qremoteobjectcontainers_p.h>
#include <QtRemoteObjects/qremoteobjectnode.h>
#include <QtRemoteObjects/private/qremoteobjectnode_p.h>
#include <QtRemoteObjects/qremoteobjectregistry.h>
#include <QtRemoteObjects/qremoteobjectdynamicreplica.h>
#include <QtRemoteObjects/private/qremoteobjectpacket_p.h>
#include <QtRemoteObjects/private/qremoteobjectregistrysource_p.h>
#include <QtRemoteObjects/private/qremoteobjectreplica_p.h>
#include <QtRemoteObjects/private/qremoteobjectsource_p.h>
#include <QtRemoteObjects/private/qremoteobjectabstractitemmodelreplica_p.h>
#include <QtRemoteObjects/private/qremoteobjectabstractitemmodeladapter_p.h>
#include <QtCore/qabstractitemmodel.h>
#include <memory>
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

using namespace QRemoteObjectStringLiterals;

//  from ../qtremoteobjects/src/remoteobjects/qremoteobjectnode.cpp, line 767, as _ZN42QRemoteObjectAbstractPersistedStorePrivateD1Ev
inline QRemoteObjectAbstractPersistedStorePrivate::~QRemoteObjectAbstractPersistedStorePrivate()
{
}

//  from ../qtremoteobjects/src/remoteobjects/qremoteobjectnode.cpp, line 763, as _ZN42QRemoteObjectAbstractPersistedStorePrivateC1Ev
inline QRemoteObjectAbstractPersistedStorePrivate::QRemoteObjectAbstractPersistedStorePrivate()
{
}
//  -----------------------------------------------------------------------

//  A QRemoteObjectAbstractPersistedStorePrivate that Python can take functions over in. Every QRemoteObjectAbstractPersistedStorePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQRemoteObjectAbstractPersistedStorePrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQRemoteObjectAbstractPersistedStorePrivate : public QRemoteObjectAbstractPersistedStorePrivate {
public:
  using QRemoteObjectAbstractPersistedStorePrivate::QRemoteObjectAbstractPersistedStorePrivate;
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
      CuteQRemoteObjectAbstractPersistedStorePrivateCall0 cuteCall = reinterpret_cast<CuteQRemoteObjectAbstractPersistedStorePrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QRemoteObjectAbstractPersistedStorePrivate::QRemoteObjectAbstractPersiste
//      dStorePrivate()
extern "C" Q_DECL_EXPORT
QRemoteObjectAbstractPersistedStorePrivate *ritual_ZN42QRemoteObjectAbstractPersistedStorePrivateC1Ev() {
  return new CuteQRemoteObjectAbstractPersistedStorePrivate();
}

//  QRemoteObjectAbstractPersistedStorePrivate::~QRemoteObjectAbstractPersist
//      edStorePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN42QRemoteObjectAbstractPersistedStorePrivateD1Ev(
    QRemoteObjectAbstractPersistedStorePrivate *self) {
  delete self;
}

//  QRemoteObjectAbstractPersistedStore
//      *QRemoteObjectAbstractPersistedStorePrivate::q_func()
extern "C" Q_DECL_EXPORT
QRemoteObjectAbstractPersistedStore *ritual_ZN42QRemoteObjectAbstractPersistedStorePrivate6q_funcEv(
    QRemoteObjectAbstractPersistedStorePrivate *self) {
  return self->q_func();
}

//  const QRemoteObjectAbstractPersistedStore
//      *QRemoteObjectAbstractPersistedStorePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QRemoteObjectAbstractPersistedStore *ritual_ZNK42QRemoteObjectAbstractPersistedStorePrivate6q_funcEv(
    const QRemoteObjectAbstractPersistedStorePrivate *self) {
  return self->q_func();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a
//      CuteQRemoteObjectAbstractPersistedStorePrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QRemoteObjectAbstractPersistedStorePrivate(
    QRemoteObjectAbstractPersistedStorePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQRemoteObjectAbstractPersistedStorePrivate *>(self)->take(key, call);
}

//  the QMetaType of QRemoteObjectAbstractPersistedStorePrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRemoteObjectAbstractPersistedStorePrivate() {
  return new QMetaType(QMetaType::fromType<QRemoteObjectAbstractPersistedStorePrivate>());
}
