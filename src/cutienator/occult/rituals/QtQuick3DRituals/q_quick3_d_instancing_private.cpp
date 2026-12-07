//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3D/6.12.0/QtQuick3D/private/qquick3dinstancing_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick3D/private/qtquick3dglobal_p.h>
#include <QtQuick3D/QtQuick3D>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3D/private/qquick3dinstancing_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3D/private/qquick3dinstancing_p.h>
#include <QtQuick3D/private/qquick3dscenemanager_p.h>
#include <QtQuick3DRuntimeRender/private/qssgrenderinstancetable_p.h>
#include <QtQuick3DUtils/private/qssgutils_p.h>
#include <QtCore/QXmlStreamReader>
#include <QtQml/QQmlFile>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtquick3d/src/quick3d/qquick3dinstancing.cpp, line 179, as _ZN25QQuick3DInstancingPrivateC1Ev
inline QQuick3DInstancingPrivate::QQuick3DInstancingPrivate()
    : QQuick3DObjectPrivate(QQuick3DObjectPrivate::Type::ModelInstance)
{
}
//  -----------------------------------------------------------------------

//  A QQuick3DInstancingPrivate that Python can take functions over in. Every QQuick3DInstancingPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQuick3DInstancingPrivateCall0)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQQuick3DInstancingPrivateCall1)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQQuick3DInstancingPrivate : public QQuick3DInstancingPrivate {
public:
  using QQuick3DInstancingPrivate::QQuick3DInstancingPrivate;
  void *taken[2] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN21QQuick3DObjectPrivate12updatePolishEv")) {
      taken[0] = call;
      return true;
    }
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

  //  void QQuick3DObjectPrivate::updatePolish()
  void updatePolish() override {
    if (taken[0]) {
      int handled = 0;
      CuteQQuick3DInstancingPrivateCall0 call = reinterpret_cast<CuteQQuick3DInstancingPrivateCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    QQuick3DObjectPrivate::updatePolish();
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[1]) {
      int handled = 0;
      CuteQQuick3DInstancingPrivateCall1 call = reinterpret_cast<CuteQQuick3DInstancingPrivateCall1>(taken[1]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QQuick3DInstancingPrivate::QQuick3DInstancingPrivate()
extern "C" Q_DECL_EXPORT
QQuick3DInstancingPrivate *ritual_ZN25QQuick3DInstancingPrivateC1Ev() {
  return new CuteQQuick3DInstancingPrivate();
}

//  a Python function taken by a CuteQQuick3DInstancingPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuick3DInstancingPrivate(
    QQuick3DInstancingPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuick3DInstancingPrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qvectornd.h>

//  reads the data member int
//      QQuick3DInstancingPrivate::m_instanceCountOverride
extern "C" Q_DECL_EXPORT
int ritual_get_25QQuick3DInstancingPrivate23m_instanceCountOverride(
    QQuick3DInstancingPrivate *self) {
  return self->m_instanceCountOverride;
}

//  writes the data member int
//      QQuick3DInstancingPrivate::m_instanceCountOverride
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuick3DInstancingPrivate23m_instanceCountOverride(
    QQuick3DInstancingPrivate *self,
    int value) {
  self->m_instanceCountOverride = value;
}

//  reads the data member int QQuick3DInstancingPrivate::m_instanceCount
extern "C" Q_DECL_EXPORT
int ritual_get_25QQuick3DInstancingPrivate15m_instanceCount(
    QQuick3DInstancingPrivate *self) {
  return self->m_instanceCount;
}

//  writes the data member int QQuick3DInstancingPrivate::m_instanceCount
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuick3DInstancingPrivate15m_instanceCount(
    QQuick3DInstancingPrivate *self,
    int value) {
  self->m_instanceCount = value;
}

//  reads the data member bool QQuick3DInstancingPrivate::m_hasTransparency
extern "C" Q_DECL_EXPORT
bool ritual_get_25QQuick3DInstancingPrivate17m_hasTransparency(
    QQuick3DInstancingPrivate *self) {
  return self->m_hasTransparency;
}

//  writes the data member bool QQuick3DInstancingPrivate::m_hasTransparency
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuick3DInstancingPrivate17m_hasTransparency(
    QQuick3DInstancingPrivate *self,
    bool value) {
  self->m_hasTransparency = value;
}

//  reads the data member bool
//      QQuick3DInstancingPrivate::m_instanceDataChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_25QQuick3DInstancingPrivate21m_instanceDataChanged(
    QQuick3DInstancingPrivate *self) {
  return self->m_instanceDataChanged;
}

//  writes the data member bool
//      QQuick3DInstancingPrivate::m_instanceDataChanged
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuick3DInstancingPrivate21m_instanceDataChanged(
    QQuick3DInstancingPrivate *self,
    bool value) {
  self->m_instanceDataChanged = value;
}

//  reads the data member bool
//      QQuick3DInstancingPrivate::m_instanceCountOverrideChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_25QQuick3DInstancingPrivate30m_instanceCountOverrideChanged(
    QQuick3DInstancingPrivate *self) {
  return self->m_instanceCountOverrideChanged;
}

//  writes the data member bool
//      QQuick3DInstancingPrivate::m_instanceCountOverrideChanged
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuick3DInstancingPrivate30m_instanceCountOverrideChanged(
    QQuick3DInstancingPrivate *self,
    bool value) {
  self->m_instanceCountOverrideChanged = value;
}

//  reads the data member bool
//      QQuick3DInstancingPrivate::m_depthSortingEnabled
extern "C" Q_DECL_EXPORT
bool ritual_get_25QQuick3DInstancingPrivate21m_depthSortingEnabled(
    QQuick3DInstancingPrivate *self) {
  return self->m_depthSortingEnabled;
}

//  writes the data member bool
//      QQuick3DInstancingPrivate::m_depthSortingEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuick3DInstancingPrivate21m_depthSortingEnabled(
    QQuick3DInstancingPrivate *self,
    bool value) {
  self->m_depthSortingEnabled = value;
}

//  reads the data member QVector3D
//      QQuick3DInstancingPrivate::m_shadowBoundsMinimum
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_25QQuick3DInstancingPrivate21m_shadowBoundsMinimum(
    QQuick3DInstancingPrivate *self) {
  return &self->m_shadowBoundsMinimum;
}

//  writes the data member QVector3D
//      QQuick3DInstancingPrivate::m_shadowBoundsMinimum
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuick3DInstancingPrivate21m_shadowBoundsMinimum(
    QQuick3DInstancingPrivate *self,
    const QVector3D *value) {
  self->m_shadowBoundsMinimum = *value;
}

//  reads the data member QVector3D
//      QQuick3DInstancingPrivate::m_shadowBoundsMaximum
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_25QQuick3DInstancingPrivate21m_shadowBoundsMaximum(
    QQuick3DInstancingPrivate *self) {
  return &self->m_shadowBoundsMaximum;
}

//  writes the data member QVector3D
//      QQuick3DInstancingPrivate::m_shadowBoundsMaximum
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuick3DInstancingPrivate21m_shadowBoundsMaximum(
    QQuick3DInstancingPrivate *self,
    const QVector3D *value) {
  self->m_shadowBoundsMaximum = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuick3DInstancingPrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuick3DInstancingPrivate() {
  return new QMetaType(QMetaType::fromType<QQuick3DInstancingPrivate>());
}
