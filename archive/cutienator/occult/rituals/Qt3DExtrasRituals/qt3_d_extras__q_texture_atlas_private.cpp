//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DExtras/6.12.0/Qt3DExtras/private/qtextureatlas_p_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <Qt3DExtras/Qt3DExtras>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DExtras/private/qtextureatlas_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DExtras/private/areaallocator_p.h>
#include <QtCore/qglobal.h>
#include <QtCore/qrect.h>
#include <QtCore/qpoint.h>
#include <Qt3DExtras/private/qtextureatlas_p.h>
#include <Qt3DExtras/private/qtextureatlas_p_p.h>
#include <Qt3DRender/qtexturedata.h>
#include <Qt3DRender/qabstracttextureimage.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/extras/text/areaallocator.cpp, line 66, as _ZN10Qt3DExtras13AreaAllocatorD1Ev
namespace Qt3DExtras {
inline AreaAllocator::~AreaAllocator()
{
    delete m_root;
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/text/qtextureatlas.cpp, line 85, as _ZN10Qt3DExtras20QTextureAtlasPrivateC1Ev
namespace Qt3DExtras {
using namespace Qt3DCore;
inline QTextureAtlasPrivate::QTextureAtlasPrivate()
    : Qt3DRender::QAbstractTexturePrivate()
{
    m_target = Qt3DRender::QAbstractTexture::TargetAutomatic;
    m_format = Qt3DRender::QAbstractTexture::RGBA8_UNorm;
    m_width = 256;
    m_height = 256;
    m_depth = 1;
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/text/qtextureatlas.cpp, line 95, as _ZN10Qt3DExtras20QTextureAtlasPrivateD1Ev
namespace Qt3DExtras {
using namespace Qt3DCore;
inline QTextureAtlasPrivate::~QTextureAtlasPrivate()
{
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/text/qtextureatlas.cpp, line 22, as _ZN10Qt3DExtras17QTextureAtlasDataD1Ev
namespace Qt3DExtras {
using namespace Qt3DCore;
inline QTextureAtlasData::~QTextureAtlasData()
{
}
}  // namespace Qt3DExtras
//  -----------------------------------------------------------------------

//  A Qt3DExtras::QTextureAtlasPrivate that Python can take functions over in. Every Qt3DExtras::QTextureAtlasPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DExtras_QTextureAtlasPrivateCall0)(const void *, Qt3DCore::QScene *, int *);
typedef void (*CuteQt3DExtras_QTextureAtlasPrivateCall1)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DExtras_QTextureAtlasPrivateCall2)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DExtras_QTextureAtlasPrivate : public Qt3DExtras::QTextureAtlasPrivate {
public:
  using Qt3DExtras::QTextureAtlasPrivate::QTextureAtlasPrivate;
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
      CuteQt3DExtras_QTextureAtlasPrivateCall0 call = reinterpret_cast<CuteQt3DExtras_QTextureAtlasPrivateCall0>(taken[0]);
      call(this, scene, &handled);
      if (handled) return;
    }
    Qt3DCore::QNodePrivate::setScene(scene);
  }

  //  void Qt3DCore::QNodePrivate::update()
  void update() override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DExtras_QTextureAtlasPrivateCall1 call = reinterpret_cast<CuteQt3DExtras_QTextureAtlasPrivateCall1>(taken[1]);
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
      CuteQt3DExtras_QTextureAtlasPrivateCall2 call = reinterpret_cast<CuteQt3DExtras_QTextureAtlasPrivateCall2>(taken[2]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DExtras::QTextureAtlasPrivate::QTextureAtlasPrivate()
extern "C" Q_DECL_EXPORT
Qt3DExtras::QTextureAtlasPrivate *ritual_ZN10Qt3DExtras20QTextureAtlasPrivateC1Ev() {
  return new CuteQt3DExtras_QTextureAtlasPrivate();
}

//  Qt3DExtras::QTextureAtlasPrivate::~QTextureAtlasPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras20QTextureAtlasPrivateD1Ev(
    Qt3DExtras::QTextureAtlasPrivate *self) {
  delete self;
}

//  QTextureAtlas *Qt3DExtras::QTextureAtlasPrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DExtras::QTextureAtlas *ritual_ZN10Qt3DExtras20QTextureAtlasPrivate6q_funcEv(
    Qt3DExtras::QTextureAtlasPrivate *self) {
  return self->q_func();
}

//  const QTextureAtlas *Qt3DExtras::QTextureAtlasPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Qt3DExtras::QTextureAtlas *ritual_ZNK10Qt3DExtras20QTextureAtlasPrivate6q_funcEv(
    const Qt3DExtras::QTextureAtlasPrivate *self) {
  return self->q_func();
}

//  a Python function taken by a CuteQt3DExtras_QTextureAtlasPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DExtras_QTextureAtlasPrivate(
    Qt3DExtras::QTextureAtlasPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DExtras_QTextureAtlasPrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QTextureAtlas::TextureId
//      Qt3DExtras::QTextureAtlasPrivate::m_currId
extern "C" Q_DECL_EXPORT
Qt3DExtras::QTextureAtlas::TextureId ritual_get_10Qt3DExtras20QTextureAtlasPrivate8m_currId(
    Qt3DExtras::QTextureAtlasPrivate *self) {
  return self->m_currId;
}

//  writes the data member QTextureAtlas::TextureId
//      Qt3DExtras::QTextureAtlasPrivate::m_currId
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras20QTextureAtlasPrivate8m_currId(
    Qt3DExtras::QTextureAtlasPrivate *self,
    Qt3DExtras::QTextureAtlas::TextureId value) {
  self->m_currId = value;
}

//  reads the data member int Qt3DExtras::QTextureAtlasPrivate::m_currGen
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DExtras20QTextureAtlasPrivate9m_currGen(
    Qt3DExtras::QTextureAtlasPrivate *self) {
  return self->m_currGen;
}

//  writes the data member int Qt3DExtras::QTextureAtlasPrivate::m_currGen
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras20QTextureAtlasPrivate9m_currGen(
    Qt3DExtras::QTextureAtlasPrivate *self,
    int value) {
  self->m_currGen = value;
}

//  reads the data member QOpenGLTexture::PixelFormat
//      Qt3DExtras::QTextureAtlasPrivate::m_pixelFormat
extern "C" Q_DECL_EXPORT
QOpenGLTexture::PixelFormat ritual_get_10Qt3DExtras20QTextureAtlasPrivate13m_pixelFormat(
    Qt3DExtras::QTextureAtlasPrivate *self) {
  return self->m_pixelFormat;
}

//  writes the data member QOpenGLTexture::PixelFormat
//      Qt3DExtras::QTextureAtlasPrivate::m_pixelFormat
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras20QTextureAtlasPrivate13m_pixelFormat(
    Qt3DExtras::QTextureAtlasPrivate *self,
    QOpenGLTexture::PixelFormat value) {
  self->m_pixelFormat = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  reads the data member QTextureAtlasDataPtr
//      Qt3DExtras::QTextureAtlasPrivate::m_data
extern "C" Q_DECL_EXPORT
QSharedPointer<Qt3DExtras::QTextureAtlasData> *ritual_get_10Qt3DExtras20QTextureAtlasPrivate6m_data(
    Qt3DExtras::QTextureAtlasPrivate *self) {
  return new QSharedPointer<Qt3DExtras::QTextureAtlasData>(self->m_data);
}

//  writes the data member QTextureAtlasDataPtr
//      Qt3DExtras::QTextureAtlasPrivate::m_data
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras20QTextureAtlasPrivate6m_data(
    Qt3DExtras::QTextureAtlasPrivate *self,
    const QSharedPointer<Qt3DExtras::QTextureAtlasData> *value) {
  self->m_data = value ? *value : QSharedPointer<Qt3DExtras::QTextureAtlasData>();
}

//  a QSharedPointer<Qt3DExtras::QTextureAtlasData> Python holds (get)
extern "C" Q_DECL_EXPORT
Qt3DExtras::QTextureAtlasData *ritual_get_Qt3DExtras_QTextureAtlasPrivate__qsp_Qt3DExtras_QTextureAtlasData(
    QSharedPointer<Qt3DExtras::QTextureAtlasData> *self) {
  return self->get();
}

//  a QSharedPointer<Qt3DExtras::QTextureAtlasData> Python holds (share)
extern "C" Q_DECL_EXPORT
QSharedPointer<Qt3DExtras::QTextureAtlasData> *ritual_share_Qt3DExtras_QTextureAtlasPrivate__qsp_Qt3DExtras_QTextureAtlasData(
    Qt3DExtras::QTextureAtlasData *self) {
  return new QSharedPointer<Qt3DExtras::QTextureAtlasData>(self);
}

//  a QSharedPointer<Qt3DExtras::QTextureAtlasData> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DExtras_QTextureAtlasPrivate__qsp_Qt3DExtras_QTextureAtlasData(
    QSharedPointer<Qt3DExtras::QTextureAtlasData> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DExtras::QTextureAtlasPrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DExtras_QTextureAtlasPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DExtras::QTextureAtlasPrivate>());
}
