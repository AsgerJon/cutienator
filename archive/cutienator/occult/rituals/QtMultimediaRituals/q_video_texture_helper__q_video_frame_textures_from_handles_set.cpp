//  Written by dev_tooling.RitualGenerator from the records of QtMultimedia/6
//  .12.0/QtMultimedia/private/qvideoframetexturefromsource_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qvideoframetexturefromsource_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qvideoframetexturefromsource_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtmultimedia/src/multimedia/video/qvideoframetexturefromsource.cpp, line 53, as _ZN19QVideoTextureHelper33QVideoFrameTexturesFromHandlesSetD2Ev
namespace QVideoTextureHelper {
inline QVideoFrameTexturesFromHandlesSet::~QVideoFrameTexturesFromHandlesSet() = default;
}  // namespace QVideoTextureHelper

//  from ../qtmultimedia/src/multimedia/video/qvideoframetexturefromsource.cpp, line 10, as _ZN19QVideoTextureHelper38QVideoFrameTexturesFromRhiTextureArrayC2EOSt5arrayISt10unique_ptrI11QRhiTextureSt14default_deleteIS3_EELm3EE
namespace QVideoTextureHelper {
inline QVideoFrameTexturesFromRhiTextureArray::QVideoFrameTexturesFromRhiTextureArray(RhiTextureArray &&rhiTextures)
    : m_rhiTextures(std::move(rhiTextures))
{
}
}  // namespace QVideoTextureHelper

//  from ../qtmultimedia/src/multimedia/video/qvideoframetexturefromsource.cpp, line 18, as _ZNK19QVideoTextureHelper38QVideoFrameTexturesFromRhiTextureArray7textureEj
namespace QVideoTextureHelper {
inline QRhiTexture *QVideoFrameTexturesFromRhiTextureArray::texture(uint plane) const
{
    return plane < m_rhiTextures.size() ? m_rhiTextures[plane].get() : nullptr;
}
}  // namespace QVideoTextureHelper

//  from ../qtmultimedia/src/multimedia/video/qvideoframetexturefromsource.cpp, line 16, as _ZN19QVideoTextureHelper38QVideoFrameTexturesFromRhiTextureArrayD2Ev
namespace QVideoTextureHelper {
inline QVideoFrameTexturesFromRhiTextureArray::~QVideoFrameTexturesFromRhiTextureArray() = default;
}  // namespace QVideoTextureHelper

//  from ../qtmultimedia/src/multimedia/video/qvideoframetexturefromsource.cpp, line 45, as _ZN19QVideoTextureHelper33QVideoFrameTexturesFromHandlesSetC1EOSt5arrayISt10unique_ptrI11QRhiTextureSt14default_deleteIS3_EELm3EES2_I26QVideoFrameTexturesHandlesS4_IS9_EE
namespace QVideoTextureHelper {
inline QVideoFrameTexturesFromHandlesSet::QVideoFrameTexturesFromHandlesSet(
        RhiTextureArray &&rhiTextures, QVideoFrameTexturesHandlesUPtr handles)
    : QVideoFrameTexturesFromRhiTextureArray(std::move(rhiTextures)),
      m_textureHandles(std::move(handles))
{
}
}  // namespace QVideoTextureHelper
//  -----------------------------------------------------------------------

//  A QVideoTextureHelper::QVideoFrameTexturesFromHandlesSet that Python can take functions over in. Every QVideoTextureHelper::QVideoFrameTexturesFromHandlesSet
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQVideoTextureHelper_QVideoFrameTexturesFromHandlesSetCall0)(const void *, uint, int *);
typedef void (*CuteQVideoTextureHelper_QVideoFrameTexturesFromHandlesSetCall1)(const void *, int *);
class CuteQVideoTextureHelper_QVideoFrameTexturesFromHandlesSet : public QVideoTextureHelper::QVideoFrameTexturesFromHandlesSet {
public:
  using QVideoTextureHelper::QVideoFrameTexturesFromHandlesSet::QVideoFrameTexturesFromHandlesSet;
  void *taken[2] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK19QVideoFrameTextures7textureEj")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN19QVideoFrameTextures17onFrameEndInvokedEv")) {
      taken[1] = call;
      return true;
    }
    return false;
  }

  //  QRhiTexture *QVideoTextureHelper::QVideoFrameTexturesFromRhiTextureAr
  //      ray::texture(uint plane) const
  QRhiTexture *texture(uint plane) const override {
    if (taken[0]) {
      int handled = 0;
      CuteQVideoTextureHelper_QVideoFrameTexturesFromHandlesSetCall0 call = reinterpret_cast<CuteQVideoTextureHelper_QVideoFrameTexturesFromHandlesSetCall0>(taken[0]);
      void * given = call(this, plane, &handled);
      if (handled) return static_cast<QRhiTexture *>(given);
    }
    return QVideoTextureHelper::QVideoFrameTexturesFromRhiTextureArray::texture(plane);
  }

  //  void QVideoFrameTextures::onFrameEndInvoked()
  void onFrameEndInvoked() override {
    if (taken[1]) {
      int handled = 0;
      CuteQVideoTextureHelper_QVideoFrameTexturesFromHandlesSetCall1 call = reinterpret_cast<CuteQVideoTextureHelper_QVideoFrameTexturesFromHandlesSetCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
    QVideoFrameTextures::onFrameEndInvoked();
  }
};

//  QVideoTextureHelper::QVideoFrameTexturesFromHandlesSet::~QVideoFrameTextu
//      resFromHandlesSet()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QVideoTextureHelper33QVideoFrameTexturesFromHandlesSetD1Ev(
    QVideoTextureHelper::QVideoFrameTexturesFromHandlesSet *self) {
  delete self;
}

//  QVideoFrameTexturesHandlesUPtr
//      QVideoTextureHelper::QVideoFrameTexturesFromHandlesSet::takeHandles()
extern "C" Q_DECL_EXPORT
QVideoFrameTexturesHandlesUPtr *ritual_ZN19QVideoTextureHelper33QVideoFrameTexturesFromHandlesSet11takeHandlesEv(
    QVideoTextureHelper::QVideoFrameTexturesFromHandlesSet *self) {
  return new QVideoFrameTexturesHandlesUPtr(self->takeHandles());
}

//  a Python function taken by a
//      CuteQVideoTextureHelper_QVideoFrameTexturesFromHandlesSet, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QVideoTextureHelper_QVideoFrameTexturesFromHandlesSet(
    QVideoTextureHelper::QVideoFrameTexturesFromHandlesSet *self,
    const char *key,
    void *call) {
  return static_cast<CuteQVideoTextureHelper_QVideoFrameTexturesFromHandlesSet *>(self)->take(key, call);
}

//  a QVideoFrameTexturesHandlesUPtr a ritual of
//      QVideoTextureHelper::QVideoFrameTexturesFromHandlesSet gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QVideoTextureHelper_QVideoFrameTexturesFromHandlesSet__QVideoFrameTexturesHandlesUPtr(
    QVideoFrameTexturesHandlesUPtr *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtMultimedia/private/qhwvideobuffer_p.h>

//  QVideoTextureHelper::QVideoFrameTexturesFromHandlesSet::QVideoFrameTextur
//      esFromHandlesSet(RhiTextureArray &&rhiTextures,
//      QVideoFrameTexturesHandlesUPtr handles)
extern "C" Q_DECL_EXPORT
QVideoTextureHelper::QVideoFrameTexturesFromHandlesSet *ritual_ZN19QVideoTextureHelper33QVideoFrameTexturesFromHandlesSetC1EOSt5arrayISt10unique_ptrI11QRhiTextureSt14default_deleteIS3_EELm3EES2_I26QVideoFrameTexturesHandlesS4_IS9_EE(
    QVideoTextureHelper::RhiTextureArray *rhiTextures,
    QVideoFrameTexturesHandles *handles) {
  return new CuteQVideoTextureHelper_QVideoFrameTexturesFromHandlesSet(
      std::move(*rhiTextures),
      std::unique_ptr<QVideoFrameTexturesHandles>(handles));
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QVideoTextureHelper::QVideoFrameTexturesFromHandlesSet,
//      as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QVideoTextureHelper_QVideoFrameTexturesFromHandlesSet() {
  return new QMetaType(QMetaType::fromType<QVideoTextureHelper::QVideoFrameTexturesFromHandlesSet>());
}
