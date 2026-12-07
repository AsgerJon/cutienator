//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DExtras/6.12.0/Qt3DExtras/private/qabstractspritesheet_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <Qt3DExtras/Qt3DExtras>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DExtras/private/qabstractspritesheet_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DExtras/qabstractspritesheet.h>
#include <Qt3DExtras/private/qabstractspritesheet_p.h>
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

//  from ../qt3d/src/extras/defaults/qabstractspritesheet.cpp, line 23, as _ZN10Qt3DExtras27QAbstractSpriteSheetPrivate4initEv
namespace Qt3DExtras {
using namespace Qt3DCore;
inline void QAbstractSpriteSheetPrivate::init()
{
    m_textureTransform.setToIdentity();
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/defaults/qabstractspritesheet.cpp, line 16, as _ZN10Qt3DExtras27QAbstractSpriteSheetPrivateC1Ev
namespace Qt3DExtras {
using namespace Qt3DCore;
inline QAbstractSpriteSheetPrivate::QAbstractSpriteSheetPrivate()
    : QNodePrivate()
    , m_texture(nullptr)
    , m_currentIndex(-1)
{
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/defaults/qabstractspritesheet.cpp, line 28, as _ZN10Qt3DExtras27QAbstractSpriteSheetPrivate13updateTextureEPN10Qt3DRender16QAbstractTextureE
namespace Qt3DExtras {
using namespace Qt3DCore;
inline void QAbstractSpriteSheetPrivate::updateTexture(Qt3DRender::QAbstractTexture *texture)
{
    if (m_texture) {
        disconnect(m_texture, &Qt3DRender::QAbstractTexture::widthChanged,
                   this, &QAbstractSpriteSheetPrivate::updateSizes);
        disconnect(m_texture, &Qt3DRender::QAbstractTexture::heightChanged,
                   this, &QAbstractSpriteSheetPrivate::updateSizes);
    }
    m_texture = texture;
    if (m_texture) {
        connect(m_texture, &Qt3DRender::QAbstractTexture::widthChanged,
                this, &QAbstractSpriteSheetPrivate::updateSizes);
        connect(m_texture, &Qt3DRender::QAbstractTexture::heightChanged,
                this, &QAbstractSpriteSheetPrivate::updateSizes);
    }
}
}  // namespace Qt3DExtras

//  from ../qt3d/src/extras/defaults/qabstractspritesheet.cpp, line 45, as _ZN10Qt3DExtras27QAbstractSpriteSheetPrivate11updateIndexEi
namespace Qt3DExtras {
using namespace Qt3DCore;
inline void QAbstractSpriteSheetPrivate::updateIndex(int newIndex)
{
    Q_Q(QAbstractSpriteSheet);
    if (newIndex > maxIndex())
        newIndex = 0;

    m_currentIndex = newIndex;
    emit q->currentIndexChanged(newIndex);
    updateTransform();
}
}  // namespace Qt3DExtras
//  -----------------------------------------------------------------------

//  A Qt3DExtras::QAbstractSpriteSheetPrivate that Python can take functions over in. Every Qt3DExtras::QAbstractSpriteSheetPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DExtras_QAbstractSpriteSheetPrivateCall0)(const void *, int *);
typedef int (*CuteQt3DExtras_QAbstractSpriteSheetPrivateCall1)(const void *, int *);
typedef void (*CuteQt3DExtras_QAbstractSpriteSheetPrivateCall2)(const void *, int *);
typedef void (*CuteQt3DExtras_QAbstractSpriteSheetPrivateCall3)(const void *, int *);
typedef void (*CuteQt3DExtras_QAbstractSpriteSheetPrivateCall4)(const void *, Qt3DCore::QScene *, int *);
typedef void (*CuteQt3DExtras_QAbstractSpriteSheetPrivateCall5)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DExtras_QAbstractSpriteSheetPrivateCall6)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DExtras_QAbstractSpriteSheetPrivate : public Qt3DExtras::QAbstractSpriteSheetPrivate {
public:
  using Qt3DExtras::QAbstractSpriteSheetPrivate::QAbstractSpriteSheetPrivate;
  void *taken[7] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN10Qt3DExtras27QAbstractSpriteSheetPrivate4initEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK10Qt3DExtras27QAbstractSpriteSheetPrivate8maxIndexEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10Qt3DExtras27QAbstractSpriteSheetPrivate11updateSizesEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10Qt3DExtras27QAbstractSpriteSheetPrivate15updateTransformEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8Qt3DCore12QNodePrivate8setSceneEPNS_6QSceneE")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8Qt3DCore12QNodePrivate6updateEv")) {
      taken[5] = call;
      return true;
    }
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

  //  void Qt3DExtras::QAbstractSpriteSheetPrivate::init()
  void init() override {
    if (taken[0]) {
      int handled = 0;
      CuteQt3DExtras_QAbstractSpriteSheetPrivateCall0 call = reinterpret_cast<CuteQt3DExtras_QAbstractSpriteSheetPrivateCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    Qt3DExtras::QAbstractSpriteSheetPrivate::init();
  }

  //  int Qt3DExtras::QAbstractSpriteSheetPrivate::maxIndex() const
  int maxIndex() const override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DExtras_QAbstractSpriteSheetPrivateCall1 call = reinterpret_cast<CuteQt3DExtras_QAbstractSpriteSheetPrivateCall1>(taken[1]);
      int given = call(this, &handled);
      if (handled) return given;
    }
    return int();
  }

  //  void Qt3DExtras::QAbstractSpriteSheetPrivate::updateSizes()
  void updateSizes() override {
    if (taken[2]) {
      int handled = 0;
      CuteQt3DExtras_QAbstractSpriteSheetPrivateCall2 call = reinterpret_cast<CuteQt3DExtras_QAbstractSpriteSheetPrivateCall2>(taken[2]);
      call(this, &handled);
      if (handled) return;
    }
  }

  //  void Qt3DExtras::QAbstractSpriteSheetPrivate::updateTransform()
  void updateTransform() override {
    if (taken[3]) {
      int handled = 0;
      CuteQt3DExtras_QAbstractSpriteSheetPrivateCall3 call = reinterpret_cast<CuteQt3DExtras_QAbstractSpriteSheetPrivateCall3>(taken[3]);
      call(this, &handled);
      if (handled) return;
    }
  }

  //  void Qt3DCore::QNodePrivate::setScene(QScene *scene)
  void setScene(Qt3DCore::QScene *scene) override {
    if (taken[4]) {
      int handled = 0;
      CuteQt3DExtras_QAbstractSpriteSheetPrivateCall4 call = reinterpret_cast<CuteQt3DExtras_QAbstractSpriteSheetPrivateCall4>(taken[4]);
      call(this, scene, &handled);
      if (handled) return;
    }
    Qt3DCore::QNodePrivate::setScene(scene);
  }

  //  void Qt3DCore::QNodePrivate::update()
  void update() override {
    if (taken[5]) {
      int handled = 0;
      CuteQt3DExtras_QAbstractSpriteSheetPrivateCall5 call = reinterpret_cast<CuteQt3DExtras_QAbstractSpriteSheetPrivateCall5>(taken[5]);
      call(this, &handled);
      if (handled) return;
    }
    Qt3DCore::QNodePrivate::update();
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[6]) {
      int handled = 0;
      CuteQt3DExtras_QAbstractSpriteSheetPrivateCall6 call = reinterpret_cast<CuteQt3DExtras_QAbstractSpriteSheetPrivateCall6>(taken[6]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DExtras::QAbstractSpriteSheetPrivate::QAbstractSpriteSheetPrivate()
extern "C" Q_DECL_EXPORT
Qt3DExtras::QAbstractSpriteSheetPrivate *ritual_ZN10Qt3DExtras27QAbstractSpriteSheetPrivateC1Ev() {
  return new CuteQt3DExtras_QAbstractSpriteSheetPrivate();
}

//  void Qt3DExtras::QAbstractSpriteSheetPrivate::init()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras27QAbstractSpriteSheetPrivate4initEv(
    Qt3DExtras::QAbstractSpriteSheetPrivate *self) {
  self->init();
}

//  void Qt3DExtras::QAbstractSpriteSheetPrivate::updateTexture(Qt3DRender::Q
//      AbstractTexture *texture)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras27QAbstractSpriteSheetPrivate13updateTextureEPN10Qt3DRender16QAbstractTextureE(
    Qt3DExtras::QAbstractSpriteSheetPrivate *self,
    Qt3DRender::QAbstractTexture *texture) {
  self->updateTexture(texture);
}

//  void Qt3DExtras::QAbstractSpriteSheetPrivate::updateIndex(int newIndex)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras27QAbstractSpriteSheetPrivate11updateIndexEi(
    Qt3DExtras::QAbstractSpriteSheetPrivate *self,
    int newIndex) {
  self->updateIndex(newIndex);
}

//  int Qt3DExtras::QAbstractSpriteSheetPrivate::maxIndex() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10Qt3DExtras27QAbstractSpriteSheetPrivate8maxIndexEv(
    const Qt3DExtras::QAbstractSpriteSheetPrivate *self) {
  return self->maxIndex();
}

//  void Qt3DExtras::QAbstractSpriteSheetPrivate::updateSizes()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras27QAbstractSpriteSheetPrivate11updateSizesEv(
    Qt3DExtras::QAbstractSpriteSheetPrivate *self) {
  self->updateSizes();
}

//  void Qt3DExtras::QAbstractSpriteSheetPrivate::updateTransform()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DExtras27QAbstractSpriteSheetPrivate15updateTransformEv(
    Qt3DExtras::QAbstractSpriteSheetPrivate *self) {
  self->updateTransform();
}

//  QAbstractSpriteSheet *Qt3DExtras::QAbstractSpriteSheetPrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DExtras::QAbstractSpriteSheet *ritual_ZN10Qt3DExtras27QAbstractSpriteSheetPrivate6q_funcEv(
    Qt3DExtras::QAbstractSpriteSheetPrivate *self) {
  return self->q_func();
}

//  const QAbstractSpriteSheet
//      *Qt3DExtras::QAbstractSpriteSheetPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Qt3DExtras::QAbstractSpriteSheet *ritual_ZNK10Qt3DExtras27QAbstractSpriteSheetPrivate6q_funcEv(
    const Qt3DExtras::QAbstractSpriteSheetPrivate *self) {
  return self->q_func();
}

//  a Python function taken by a CuteQt3DExtras_QAbstractSpriteSheetPrivate,
//      for the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DExtras_QAbstractSpriteSheetPrivate(
    Qt3DExtras::QAbstractSpriteSheetPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DExtras_QAbstractSpriteSheetPrivate *>(self)->take(key, call);
}

//  void Qt3DExtras::QAbstractSpriteSheetPrivate::init()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10Qt3DExtras27QAbstractSpriteSheetPrivate4initEv(
    Qt3DExtras::QAbstractSpriteSheetPrivate *self) {
  self->Qt3DExtras::QAbstractSpriteSheetPrivate::init();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qsize.h>

//  reads the data member Qt3DRender::QAbstractTexture *
//      Qt3DExtras::QAbstractSpriteSheetPrivate::m_texture
extern "C" Q_DECL_EXPORT
Qt3DRender::QAbstractTexture *ritual_get_10Qt3DExtras27QAbstractSpriteSheetPrivate9m_texture(
    Qt3DExtras::QAbstractSpriteSheetPrivate *self) {
  return self->m_texture;
}

//  writes the data member Qt3DRender::QAbstractTexture *
//      Qt3DExtras::QAbstractSpriteSheetPrivate::m_texture
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras27QAbstractSpriteSheetPrivate9m_texture(
    Qt3DExtras::QAbstractSpriteSheetPrivate *self,
    Qt3DRender::QAbstractTexture *value) {
  self->m_texture = value;
}

//  reads the data member QSize
//      Qt3DExtras::QAbstractSpriteSheetPrivate::m_textureSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_10Qt3DExtras27QAbstractSpriteSheetPrivate13m_textureSize(
    Qt3DExtras::QAbstractSpriteSheetPrivate *self) {
  return &self->m_textureSize;
}

//  writes the data member QSize
//      Qt3DExtras::QAbstractSpriteSheetPrivate::m_textureSize
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras27QAbstractSpriteSheetPrivate13m_textureSize(
    Qt3DExtras::QAbstractSpriteSheetPrivate *self,
    const QSize *value) {
  self->m_textureSize = *value;
}

//  reads the data member int
//      Qt3DExtras::QAbstractSpriteSheetPrivate::m_currentIndex
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DExtras27QAbstractSpriteSheetPrivate14m_currentIndex(
    Qt3DExtras::QAbstractSpriteSheetPrivate *self) {
  return self->m_currentIndex;
}

//  writes the data member int
//      Qt3DExtras::QAbstractSpriteSheetPrivate::m_currentIndex
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DExtras27QAbstractSpriteSheetPrivate14m_currentIndex(
    Qt3DExtras::QAbstractSpriteSheetPrivate *self,
    int value) {
  self->m_currentIndex = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DExtras::QAbstractSpriteSheetPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DExtras_QAbstractSpriteSheetPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DExtras::QAbstractSpriteSheetPrivate>());
}
