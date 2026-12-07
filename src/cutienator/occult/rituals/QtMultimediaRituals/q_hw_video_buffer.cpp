//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/private/qhwvideobuffer_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qhwvideobuffer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/qvideoframeformat.h>
#include <QtGui/qmatrix4x4.h>
#include <QtMultimedia/qabstractvideobuffer.h>
#include <cstring>

//  A QHwVideoBuffer that Python can take functions over in. Every QHwVideoBuffer
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQHwVideoBufferCall0)(const void *, int *);
typedef const QVideoFrameFormat * (*CuteQHwVideoBufferCall1)(const void *, int *);
typedef const QMatrix4x4 * (*CuteQHwVideoBufferCall2)(const void *, int *);
typedef void (*CuteQHwVideoBufferCall3)(const void *, QRhi *, int *);
typedef bool (*CuteQHwVideoBufferCall4)(const void *, int *);
typedef quint64 (*CuteQHwVideoBufferCall5)(const void *, QRhi *, int, int *);
typedef const QAbstractVideoBuffer::MapData * (*CuteQHwVideoBufferCall6)(const void *, int, int *);
typedef void (*CuteQHwVideoBufferCall7)(const void *, int *);
class CuteQHwVideoBuffer : public QHwVideoBuffer {
public:
  using QHwVideoBuffer::QHwVideoBuffer;
  void *taken[8] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK14QHwVideoBuffer26associatedCurrentThreadRhiEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK20QAbstractVideoBuffer6formatEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK14QHwVideoBuffer21externalTextureMatrixEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QHwVideoBuffer20initTextureConverterER4QRhi")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK14QHwVideoBuffer8isDmaBufEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN26QVideoFrameTexturesHandles13textureHandleER4QRhii")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractVideoBuffer3mapEN11QVideoFrame7MapModeE")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractVideoBuffer5unmapEv")) {
      taken[7] = call;
      return true;
    }
    return false;
  }

  //  QRhi *QHwVideoBuffer::associatedCurrentThreadRhi() const
  QRhi *associatedCurrentThreadRhi() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQHwVideoBufferCall0 call = reinterpret_cast<CuteQHwVideoBufferCall0>(taken[0]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QRhi *>(given);
    }
    return QHwVideoBuffer::associatedCurrentThreadRhi();
  }

  //  QVideoFrameFormat QHwVideoBuffer::format() const
  QVideoFrameFormat format() const override {
    if (taken[1]) {
      int handled = 0;
      CuteQHwVideoBufferCall1 call = reinterpret_cast<CuteQHwVideoBufferCall1>(taken[1]);
      const QVideoFrameFormat * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QHwVideoBuffer::format();
  }

  //  QMatrix4x4 QHwVideoBuffer::externalTextureMatrix() const
  QMatrix4x4 externalTextureMatrix() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQHwVideoBufferCall2 call = reinterpret_cast<CuteQHwVideoBufferCall2>(taken[2]);
      const QMatrix4x4 * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QHwVideoBuffer::externalTextureMatrix();
  }

  //  void QHwVideoBuffer::initTextureConverter(QRhi &a0)
  void initTextureConverter(QRhi &a0) override {
    if (taken[3]) {
      int handled = 0;
      CuteQHwVideoBufferCall3 call = reinterpret_cast<CuteQHwVideoBufferCall3>(taken[3]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QHwVideoBuffer::initTextureConverter(a0);
  }

  //  bool QHwVideoBuffer::isDmaBuf() const
  bool isDmaBuf() const override {
    if (taken[4]) {
      int handled = 0;
      CuteQHwVideoBufferCall4 call = reinterpret_cast<CuteQHwVideoBufferCall4>(taken[4]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QHwVideoBuffer::isDmaBuf();
  }

  //  quint64 QVideoFrameTexturesHandles::textureHandle(QRhi &a0, int a1)
  quint64 textureHandle(QRhi &a0, int a1) override {
    if (taken[5]) {
      int handled = 0;
      CuteQHwVideoBufferCall5 call = reinterpret_cast<CuteQHwVideoBufferCall5>(taken[5]);
      quint64 given = call(this, &a0, a1, &handled);
      if (handled) return given;
    }
    return QVideoFrameTexturesHandles::textureHandle(a0, a1);
  }

  //  MapData QAbstractVideoBuffer::map(QVideoFrame::MapMode mode)
  QAbstractVideoBuffer::MapData map(QVideoFrame::MapMode mode) override {
    if (taken[6]) {
      int handled = 0;
      CuteQHwVideoBufferCall6 call = reinterpret_cast<CuteQHwVideoBufferCall6>(taken[6]);
      const QAbstractVideoBuffer::MapData * given = call(this, static_cast<int>(mode), &handled);
      if (handled && given) return *given;
    }
    return QAbstractVideoBuffer::MapData();
  }

  //  void QAbstractVideoBuffer::unmap()
  void unmap() override {
    if (taken[7]) {
      int handled = 0;
      CuteQHwVideoBufferCall7 call = reinterpret_cast<CuteQHwVideoBufferCall7>(taken[7]);
      call(this, &handled);
      if (handled) return;
    }
    QAbstractVideoBuffer::unmap();
  }
};

//  QHwVideoBuffer::QHwVideoBuffer(QVideoFrame::HandleType type)
extern "C" Q_DECL_EXPORT
QHwVideoBuffer *ritual_ZN14QHwVideoBufferC1EN11QVideoFrame10HandleTypeE(
    QVideoFrame::HandleType type) {
  return new CuteQHwVideoBuffer(type);
}

//  QHwVideoBuffer::~QHwVideoBuffer()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QHwVideoBufferD1Ev(QHwVideoBuffer *self) {
  delete self;
}

//  QVideoFrame::HandleType QHwVideoBuffer::handleType() const
extern "C" Q_DECL_EXPORT
QVideoFrame::HandleType ritual_ZNK14QHwVideoBuffer10handleTypeEv(
    const QHwVideoBuffer *self) {
  return self->handleType();
}

//  QRhi *QHwVideoBuffer::associatedCurrentThreadRhi() const
extern "C" Q_DECL_EXPORT
QRhi *ritual_ZNK14QHwVideoBuffer26associatedCurrentThreadRhiEv(
    const QHwVideoBuffer *self) {
  return self->associatedCurrentThreadRhi();
}

//  QVideoFrameFormat QHwVideoBuffer::format() const
extern "C" Q_DECL_EXPORT
QVideoFrameFormat *ritual_ZNK14QHwVideoBuffer6formatEv(
    const QHwVideoBuffer *self) {
  return new QVideoFrameFormat(self->format());
}

//  QMatrix4x4 QHwVideoBuffer::externalTextureMatrix() const
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_ZNK14QHwVideoBuffer21externalTextureMatrixEv(
    const QHwVideoBuffer *self) {
  return new QMatrix4x4(self->externalTextureMatrix());
}

//  QVideoFrameTexturesUPtr QHwVideoBuffer::mapTextures(QRhi &a0,
//      QVideoFrameTexturesUPtr &a1)
extern "C" Q_DECL_EXPORT
QVideoFrameTexturesUPtr *ritual_ZN14QHwVideoBuffer11mapTexturesER4QRhiRSt10unique_ptrI19QVideoFrameTexturesSt14default_deleteIS3_EE(
    QHwVideoBuffer *self,
    QRhi *a0,
    QVideoFrameTexturesUPtr *a1) {
  return new QVideoFrameTexturesUPtr(self->mapTextures(*a0, *a1));
}

//  void QHwVideoBuffer::initTextureConverter(QRhi &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QHwVideoBuffer20initTextureConverterER4QRhi(
    QHwVideoBuffer *self,
    QRhi *a0) {
  self->initTextureConverter(*a0);
}

//  bool QHwVideoBuffer::isDmaBuf() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14QHwVideoBuffer8isDmaBufEv(const QHwVideoBuffer *self) {
  return self->isDmaBuf();
}

//  QHwVideoBuffer as the QVideoFrameTexturesHandles it is built on
extern "C" Q_DECL_EXPORT
QVideoFrameTexturesHandles *ritual_cast_QHwVideoBuffer_QVideoFrameTexturesHandles(
    QHwVideoBuffer *self) {
  return static_cast<QVideoFrameTexturesHandles *>(self);
}

//  a Python function taken by a CuteQHwVideoBuffer, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QHwVideoBuffer(
    QHwVideoBuffer *self,
    const char *key,
    void *call) {
  return static_cast<CuteQHwVideoBuffer *>(self)->take(key, call);
}

//  QRhi *QHwVideoBuffer::associatedCurrentThreadRhi() const
extern "C" Q_DECL_EXPORT
QRhi *ritual_own_ZNK14QHwVideoBuffer26associatedCurrentThreadRhiEv(
    const QHwVideoBuffer *self) {
  return self->QHwVideoBuffer::associatedCurrentThreadRhi();
}

//  QVideoFrameFormat QHwVideoBuffer::format() const
extern "C" Q_DECL_EXPORT
QVideoFrameFormat *ritual_own_ZNK14QHwVideoBuffer6formatEv(
    const QHwVideoBuffer *self) {
  return new QVideoFrameFormat(self->QHwVideoBuffer::format());
}

//  QMatrix4x4 QHwVideoBuffer::externalTextureMatrix() const
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_own_ZNK14QHwVideoBuffer21externalTextureMatrixEv(
    const QHwVideoBuffer *self) {
  return new QMatrix4x4(self->QHwVideoBuffer::externalTextureMatrix());
}

//  bool QHwVideoBuffer::isDmaBuf() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK14QHwVideoBuffer8isDmaBufEv(const QHwVideoBuffer *self) {
  return self->QHwVideoBuffer::isDmaBuf();
}

//  a QVideoFrameTexturesUPtr a ritual of QHwVideoBuffer gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QHwVideoBuffer__QVideoFrameTexturesUPtr(
    QVideoFrameTexturesUPtr *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QVideoFrame::HandleType QHwVideoBuffer::m_type
extern "C" Q_DECL_EXPORT
QVideoFrame::HandleType ritual_get_14QHwVideoBuffer6m_type(
    QHwVideoBuffer *self) {
  return self->m_type;
}

//  writes the data member QVideoFrame::HandleType QHwVideoBuffer::m_type
extern "C" Q_DECL_EXPORT
void ritual_set_14QHwVideoBuffer6m_type(
    QHwVideoBuffer *self,
    QVideoFrame::HandleType value) {
  self->m_type = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void QHwVideoBuffer::initTextureConverter(QRhi &a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN14QHwVideoBuffer20initTextureConverterER4QRhi(
    QHwVideoBuffer *self,
    QRhi *a0) {
  self->QHwVideoBuffer::initTextureConverter(*a0);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QHwVideoBuffer, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QHwVideoBuffer() {
  return new QMetaType(QMetaType::fromType<QHwVideoBuffer>());
}
