//  Written by dev_tooling.RitualGenerator from the records of QtMultimedia/6
//  .12.0/QtMultimedia/private/qvideoframetexturefromsource_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qvideoframetexturefromsource_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/qvideoframe.h>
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

//  from ../qtmultimedia/src/multimedia/video/qvideoframetexturefromsource.cpp, line 37, as _ZN19QVideoTextureHelper29QVideoFrameTexturesFromMemory17onFrameEndInvokedEv
namespace QVideoTextureHelper {
inline void QVideoFrameTexturesFromMemory::onFrameEndInvoked()
{
    // After invoking QRhi::endFrame, the texture is loaded, and we don't need to
    // to store the source mapped frame anymore
    setMappedFrame({});
    setSourceFrame({});
}
}  // namespace QVideoTextureHelper

//  from ../qtmultimedia/src/multimedia/video/qvideoframetexturefromsource.cpp, line 23, as _ZN19QVideoTextureHelper29QVideoFrameTexturesFromMemory14setMappedFrameE11QVideoFrame
namespace QVideoTextureHelper {
inline void QVideoFrameTexturesFromMemory::setMappedFrame(QVideoFrame mappedFrame) {
    Q_ASSERT(!mappedFrame.isValid() || mappedFrame.isReadable());
    m_mappedFrame.unmap();
    m_mappedFrame = std::move(mappedFrame);
}
}  // namespace QVideoTextureHelper
//  -----------------------------------------------------------------------

//  A QVideoTextureHelper::QVideoFrameTexturesFromMemory that Python can take functions over in. Every QVideoTextureHelper::QVideoFrameTexturesFromMemory
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQVideoTextureHelper_QVideoFrameTexturesFromMemoryCall0)(const void *, int *);
typedef void * (*CuteQVideoTextureHelper_QVideoFrameTexturesFromMemoryCall1)(const void *, uint, int *);
class CuteQVideoTextureHelper_QVideoFrameTexturesFromMemory : public QVideoTextureHelper::QVideoFrameTexturesFromMemory {
public:
  using QVideoTextureHelper::QVideoFrameTexturesFromMemory::QVideoFrameTexturesFromMemory;
  void *taken[2] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN19QVideoFrameTextures17onFrameEndInvokedEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK19QVideoFrameTextures7textureEj")) {
      taken[1] = call;
      return true;
    }
    return false;
  }

  //  void QVideoTextureHelper::QVideoFrameTexturesFromMemory::onFrameEndIn
  //      voked()
  void onFrameEndInvoked() override {
    if (taken[0]) {
      int handled = 0;
      CuteQVideoTextureHelper_QVideoFrameTexturesFromMemoryCall0 call = reinterpret_cast<CuteQVideoTextureHelper_QVideoFrameTexturesFromMemoryCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    QVideoTextureHelper::QVideoFrameTexturesFromMemory::onFrameEndInvoked();
  }

  //  QRhiTexture *QVideoTextureHelper::QVideoFrameTexturesFromRhiTextureAr
  //      ray::texture(uint plane) const
  QRhiTexture *texture(uint plane) const override {
    if (taken[1]) {
      int handled = 0;
      CuteQVideoTextureHelper_QVideoFrameTexturesFromMemoryCall1 call = reinterpret_cast<CuteQVideoTextureHelper_QVideoFrameTexturesFromMemoryCall1>(taken[1]);
      void * given = call(this, plane, &handled);
      if (handled) return static_cast<QRhiTexture *>(given);
    }
    return QVideoTextureHelper::QVideoFrameTexturesFromRhiTextureArray::texture(plane);
  }
};

//  void QVideoTextureHelper::QVideoFrameTexturesFromMemory::setMappedFrame(Q
//      VideoFrame mappedFrame)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QVideoTextureHelper29QVideoFrameTexturesFromMemory14setMappedFrameE11QVideoFrame(
    QVideoTextureHelper::QVideoFrameTexturesFromMemory *self,
    const QVideoFrame *mappedFrame) {
  self->setMappedFrame(*mappedFrame);
}

//  QVideoTextureHelper::QVideoFrameTexturesFromMemory::~QVideoFrameTexturesF
//      romMemory()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QVideoTextureHelper29QVideoFrameTexturesFromMemoryD1Ev(
    QVideoTextureHelper::QVideoFrameTexturesFromMemory *self) {
  delete self;
}

//  void
//      QVideoTextureHelper::QVideoFrameTexturesFromMemory::onFrameEndInvoked
//      ()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QVideoTextureHelper29QVideoFrameTexturesFromMemory17onFrameEndInvokedEv(
    QVideoTextureHelper::QVideoFrameTexturesFromMemory *self) {
  self->onFrameEndInvoked();
}

//  a Python function taken by a
//      CuteQVideoTextureHelper_QVideoFrameTexturesFromMemory, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QVideoTextureHelper_QVideoFrameTexturesFromMemory(
    QVideoTextureHelper::QVideoFrameTexturesFromMemory *self,
    const char *key,
    void *call) {
  return static_cast<CuteQVideoTextureHelper_QVideoFrameTexturesFromMemory *>(self)->take(key, call);
}

//  void
//      QVideoTextureHelper::QVideoFrameTexturesFromMemory::onFrameEndInvoked
//      ()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QVideoTextureHelper29QVideoFrameTexturesFromMemory17onFrameEndInvokedEv(
    QVideoTextureHelper::QVideoFrameTexturesFromMemory *self) {
  self->QVideoTextureHelper::QVideoFrameTexturesFromMemory::onFrameEndInvoked();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtmultimedia/src/multimedia/video/qvideoframetexturefromsource.cpp, line 32, as _ZN19QVideoTextureHelper29QVideoFrameTexturesFromMemoryD2Ev
namespace QVideoTextureHelper {
inline QVideoFrameTexturesFromMemory::~QVideoFrameTexturesFromMemory()
{
    m_mappedFrame.unmap();
}
}  // namespace QVideoTextureHelper

//  from ../qtmultimedia/src/multimedia/video/qvideoframetexturefromsource.cpp, line 10, as _ZN19QVideoTextureHelper38QVideoFrameTexturesFromRhiTextureArrayC2EOSt5arrayISt10unique_ptrI11QRhiTextureSt14default_deleteIS3_EELm3EE
namespace QVideoTextureHelper {
inline QVideoFrameTexturesFromRhiTextureArray::QVideoFrameTexturesFromRhiTextureArray(RhiTextureArray &&rhiTextures)
    : m_rhiTextures(std::move(rhiTextures))
{
}
}  // namespace QVideoTextureHelper

//  from ../qtmultimedia/src/multimedia/video/qvideoframetexturefromsource.cpp, line 16, as _ZN19QVideoTextureHelper38QVideoFrameTexturesFromRhiTextureArrayD2Ev
namespace QVideoTextureHelper {
inline QVideoFrameTexturesFromRhiTextureArray::~QVideoFrameTexturesFromRhiTextureArray() = default;
}  // namespace QVideoTextureHelper

//  from ../qtmultimedia/src/multimedia/video/qvideoframetexturefromsource.cpp, line 18, as _ZNK19QVideoTextureHelper38QVideoFrameTexturesFromRhiTextureArray7textureEj
namespace QVideoTextureHelper {
inline QRhiTexture *QVideoFrameTexturesFromRhiTextureArray::texture(uint plane) const
{
    return plane < m_rhiTextures.size() ? m_rhiTextures[plane].get() : nullptr;
}
}  // namespace QVideoTextureHelper

//  -----------------------------------------------------------------------

//  QVideoTextureHelper::QVideoFrameTexturesFromMemory::QVideoFrameTexturesFr
//      omMemory()
extern "C" Q_DECL_EXPORT
QVideoTextureHelper::QVideoFrameTexturesFromMemory *ritual_ZN19QVideoTextureHelper29QVideoFrameTexturesFromMemoryC1Ev() {
  return new CuteQVideoTextureHelper_QVideoFrameTexturesFromMemory();
}

//  reads the data member QVideoFrame
//      QVideoTextureHelper::QVideoFrameTexturesFromMemory::m_mappedFrame
extern "C" Q_DECL_EXPORT
QVideoFrame *ritual_get_19QVideoTextureHelper29QVideoFrameTexturesFromMemory13m_mappedFrame(
    QVideoTextureHelper::QVideoFrameTexturesFromMemory *self) {
  return &self->m_mappedFrame;
}

//  writes the data member QVideoFrame
//      QVideoTextureHelper::QVideoFrameTexturesFromMemory::m_mappedFrame
extern "C" Q_DECL_EXPORT
void ritual_set_19QVideoTextureHelper29QVideoFrameTexturesFromMemory13m_mappedFrame(
    QVideoTextureHelper::QVideoFrameTexturesFromMemory *self,
    const QVideoFrame *value) {
  self->m_mappedFrame = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QVideoTextureHelper::QVideoFrameTexturesFromMemory, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QVideoTextureHelper_QVideoFrameTexturesFromMemory() {
  return new QMetaType(QMetaType::fromType<QVideoTextureHelper::QVideoFrameTexturesFromMemory>());
}
