//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qshaderimage_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qshaderimage_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/qshaderimage.h>
#include <Qt3DRender/private/qshaderimage_p.h>
#include <Qt3DRender/qabstracttexture.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/render/materialsystem/qshaderimage.cpp, line 12, as _ZN10Qt3DRender19QShaderImagePrivateC1Ev
namespace Qt3DRender {
inline QShaderImagePrivate::QShaderImagePrivate()
    : Qt3DCore::QNodePrivate()
    , m_texture(nullptr)
    , m_mipLevel(0)
    , m_layer(0)
    , m_access(QShaderImage::ReadWrite)
    , m_format(QShaderImage::Automatic)
    , m_layered(false)
{
}
}  // namespace Qt3DRender

//  from ../qt3d/src/render/materialsystem/qshaderimage.cpp, line 23, as _ZN10Qt3DRender19QShaderImagePrivateD1Ev
namespace Qt3DRender {
inline QShaderImagePrivate::~QShaderImagePrivate()
{
}
}  // namespace Qt3DRender
//  -----------------------------------------------------------------------

//  A Qt3DRender::QShaderImagePrivate that Python can take functions over in. Every Qt3DRender::QShaderImagePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DRender_QShaderImagePrivateCall0)(const void *, Qt3DCore::QScene *, int *);
typedef void (*CuteQt3DRender_QShaderImagePrivateCall1)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DRender_QShaderImagePrivateCall2)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DRender_QShaderImagePrivate : public Qt3DRender::QShaderImagePrivate {
public:
  using Qt3DRender::QShaderImagePrivate::QShaderImagePrivate;
  void *taken[3] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN8Qt3DCore12QNodePrivate8setSceneEPNS_6QSceneE")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8Qt3DCore12QNodePrivate6updateEv")) {
      taken[1] = call;
      return true;
    }
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

  //  void Qt3DCore::QNodePrivate::setScene(QScene *scene)
  void setScene(Qt3DCore::QScene *scene) override {
    if (taken[0]) {
      int handled = 0;
      CuteQt3DRender_QShaderImagePrivateCall0 call = reinterpret_cast<CuteQt3DRender_QShaderImagePrivateCall0>(taken[0]);
      call(this, scene, &handled);
      if (handled) return;
    }
    Qt3DCore::QNodePrivate::setScene(scene);
  }

  //  void Qt3DCore::QNodePrivate::update()
  void update() override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DRender_QShaderImagePrivateCall1 call = reinterpret_cast<CuteQt3DRender_QShaderImagePrivateCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
    Qt3DCore::QNodePrivate::update();
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[2]) {
      int handled = 0;
      CuteQt3DRender_QShaderImagePrivateCall2 call = reinterpret_cast<CuteQt3DRender_QShaderImagePrivateCall2>(taken[2]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DRender::QShaderImagePrivate::QShaderImagePrivate()
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderImagePrivate *ritual_ZN10Qt3DRender19QShaderImagePrivateC1Ev() {
  return new CuteQt3DRender_QShaderImagePrivate();
}

//  Qt3DRender::QShaderImagePrivate::~QShaderImagePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender19QShaderImagePrivateD1Ev(
    Qt3DRender::QShaderImagePrivate *self) {
  delete self;
}

//  QShaderImage *Qt3DRender::QShaderImagePrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderImage *ritual_ZN10Qt3DRender19QShaderImagePrivate6q_funcEv(
    Qt3DRender::QShaderImagePrivate *self) {
  return self->q_func();
}

//  const QShaderImage *Qt3DRender::QShaderImagePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Qt3DRender::QShaderImage *ritual_ZNK10Qt3DRender19QShaderImagePrivate6q_funcEv(
    const Qt3DRender::QShaderImagePrivate *self) {
  return self->q_func();
}

//  a Python function taken by a CuteQt3DRender_QShaderImagePrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_QShaderImagePrivate(
    Qt3DRender::QShaderImagePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_QShaderImagePrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member Qt3DRender::QAbstractTexture *
//      Qt3DRender::QShaderImagePrivate::m_texture
extern "C" Q_DECL_EXPORT
Qt3DRender::QAbstractTexture *ritual_get_10Qt3DRender19QShaderImagePrivate9m_texture(
    Qt3DRender::QShaderImagePrivate *self) {
  return self->m_texture;
}

//  writes the data member Qt3DRender::QAbstractTexture *
//      Qt3DRender::QShaderImagePrivate::m_texture
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender19QShaderImagePrivate9m_texture(
    Qt3DRender::QShaderImagePrivate *self,
    Qt3DRender::QAbstractTexture *value) {
  self->m_texture = value;
}

//  reads the data member int Qt3DRender::QShaderImagePrivate::m_mipLevel
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender19QShaderImagePrivate10m_mipLevel(
    Qt3DRender::QShaderImagePrivate *self) {
  return self->m_mipLevel;
}

//  writes the data member int Qt3DRender::QShaderImagePrivate::m_mipLevel
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender19QShaderImagePrivate10m_mipLevel(
    Qt3DRender::QShaderImagePrivate *self,
    int value) {
  self->m_mipLevel = value;
}

//  reads the data member int Qt3DRender::QShaderImagePrivate::m_layer
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender19QShaderImagePrivate7m_layer(
    Qt3DRender::QShaderImagePrivate *self) {
  return self->m_layer;
}

//  writes the data member int Qt3DRender::QShaderImagePrivate::m_layer
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender19QShaderImagePrivate7m_layer(
    Qt3DRender::QShaderImagePrivate *self,
    int value) {
  self->m_layer = value;
}

//  reads the data member QShaderImage::Access
//      Qt3DRender::QShaderImagePrivate::m_access
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderImage::Access ritual_get_10Qt3DRender19QShaderImagePrivate8m_access(
    Qt3DRender::QShaderImagePrivate *self) {
  return self->m_access;
}

//  writes the data member QShaderImage::Access
//      Qt3DRender::QShaderImagePrivate::m_access
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender19QShaderImagePrivate8m_access(
    Qt3DRender::QShaderImagePrivate *self,
    Qt3DRender::QShaderImage::Access value) {
  self->m_access = value;
}

//  reads the data member QShaderImage::ImageFormat
//      Qt3DRender::QShaderImagePrivate::m_format
extern "C" Q_DECL_EXPORT
Qt3DRender::QShaderImage::ImageFormat ritual_get_10Qt3DRender19QShaderImagePrivate8m_format(
    Qt3DRender::QShaderImagePrivate *self) {
  return self->m_format;
}

//  writes the data member QShaderImage::ImageFormat
//      Qt3DRender::QShaderImagePrivate::m_format
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender19QShaderImagePrivate8m_format(
    Qt3DRender::QShaderImagePrivate *self,
    Qt3DRender::QShaderImage::ImageFormat value) {
  self->m_format = value;
}

//  reads the data member bool Qt3DRender::QShaderImagePrivate::m_layered
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DRender19QShaderImagePrivate9m_layered(
    Qt3DRender::QShaderImagePrivate *self) {
  return self->m_layered;
}

//  writes the data member bool Qt3DRender::QShaderImagePrivate::m_layered
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender19QShaderImagePrivate9m_layered(
    Qt3DRender::QShaderImagePrivate *self,
    bool value) {
  self->m_layered = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::QShaderImagePrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_QShaderImagePrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::QShaderImagePrivate>());
}
