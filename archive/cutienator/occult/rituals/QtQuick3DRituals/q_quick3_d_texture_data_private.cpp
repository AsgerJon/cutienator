//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3D/6.12.0/QtQuick3D/private/qquick3dtexturedata_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick3D/private/qtquick3dglobal_p.h>
#include <QtQuick3D/QtQuick3D>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3D/private/qquick3dtexturedata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3D/qquick3dtexturedata.h>
#include <QtQuick3D/private/qquick3dtexturedata_p.h>
#include <QtQuick3DUtils/private/qssgutils_p.h>
#include <QtQuick3DRuntimeRender/private/qssgrendertexturedata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtquick3d/src/quick3d/qquick3dtexturedata.cpp, line 218, as _ZN26QQuick3DTextureDataPrivateC1Ev
inline QQuick3DTextureDataPrivate::QQuick3DTextureDataPrivate()
    : QQuick3DObjectPrivate(QQuick3DTextureDataPrivate::Type::TextureData)
{

}
//  -----------------------------------------------------------------------

//  A QQuick3DTextureDataPrivate that Python can take functions over in. Every QQuick3DTextureDataPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQuick3DTextureDataPrivateCall0)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQQuick3DTextureDataPrivateCall1)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQQuick3DTextureDataPrivate : public QQuick3DTextureDataPrivate {
public:
  using QQuick3DTextureDataPrivate::QQuick3DTextureDataPrivate;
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
      CuteQQuick3DTextureDataPrivateCall0 call = reinterpret_cast<CuteQQuick3DTextureDataPrivateCall0>(taken[0]);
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
      CuteQQuick3DTextureDataPrivateCall1 call = reinterpret_cast<CuteQQuick3DTextureDataPrivateCall1>(taken[1]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QQuick3DTextureDataPrivate::QQuick3DTextureDataPrivate()
extern "C" Q_DECL_EXPORT
QQuick3DTextureDataPrivate *ritual_ZN26QQuick3DTextureDataPrivateC1Ev() {
  return new CuteQQuick3DTextureDataPrivate();
}

//  a Python function taken by a CuteQQuick3DTextureDataPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuick3DTextureDataPrivate(
    QQuick3DTextureDataPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuick3DTextureDataPrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>
#include <QtCore/qsize.h>

//  reads the data member QByteArray QQuick3DTextureDataPrivate::textureData
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_26QQuick3DTextureDataPrivate11textureData(
    QQuick3DTextureDataPrivate *self) {
  return &self->textureData;
}

//  writes the data member QByteArray QQuick3DTextureDataPrivate::textureData
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuick3DTextureDataPrivate11textureData(
    QQuick3DTextureDataPrivate *self,
    const QByteArray *value) {
  self->textureData = *value;
}

//  reads the data member QSize QQuick3DTextureDataPrivate::size
extern "C" Q_DECL_EXPORT
QSize *ritual_get_26QQuick3DTextureDataPrivate4size(
    QQuick3DTextureDataPrivate *self) {
  return &self->size;
}

//  writes the data member QSize QQuick3DTextureDataPrivate::size
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuick3DTextureDataPrivate4size(
    QQuick3DTextureDataPrivate *self,
    const QSize *value) {
  self->size = *value;
}

//  reads the data member int QQuick3DTextureDataPrivate::depth
extern "C" Q_DECL_EXPORT
int ritual_get_26QQuick3DTextureDataPrivate5depth(
    QQuick3DTextureDataPrivate *self) {
  return self->depth;
}

//  writes the data member int QQuick3DTextureDataPrivate::depth
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuick3DTextureDataPrivate5depth(
    QQuick3DTextureDataPrivate *self,
    int value) {
  self->depth = value;
}

//  reads the data member QQuick3DTextureData::Format
//      QQuick3DTextureDataPrivate::format
extern "C" Q_DECL_EXPORT
QQuick3DTextureData::Format ritual_get_26QQuick3DTextureDataPrivate6format(
    QQuick3DTextureDataPrivate *self) {
  return self->format;
}

//  writes the data member QQuick3DTextureData::Format
//      QQuick3DTextureDataPrivate::format
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuick3DTextureDataPrivate6format(
    QQuick3DTextureDataPrivate *self,
    QQuick3DTextureData::Format value) {
  self->format = value;
}

//  reads the data member bool QQuick3DTextureDataPrivate::hasTransparency
extern "C" Q_DECL_EXPORT
bool ritual_get_26QQuick3DTextureDataPrivate15hasTransparency(
    QQuick3DTextureDataPrivate *self) {
  return self->hasTransparency;
}

//  writes the data member bool QQuick3DTextureDataPrivate::hasTransparency
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuick3DTextureDataPrivate15hasTransparency(
    QQuick3DTextureDataPrivate *self,
    bool value) {
  self->hasTransparency = value;
}

//  reads the data member bool QQuick3DTextureDataPrivate::textureDataDirty
extern "C" Q_DECL_EXPORT
bool ritual_get_26QQuick3DTextureDataPrivate16textureDataDirty(
    QQuick3DTextureDataPrivate *self) {
  return self->textureDataDirty;
}

//  writes the data member bool QQuick3DTextureDataPrivate::textureDataDirty
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuick3DTextureDataPrivate16textureDataDirty(
    QQuick3DTextureDataPrivate *self,
    bool value) {
  self->textureDataDirty = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuick3DTextureDataPrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuick3DTextureDataPrivate() {
  return new QMetaType(QMetaType::fromType<QQuick3DTextureDataPrivate>());
}
