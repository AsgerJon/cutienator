//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qrhimetal_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/qset.h>
#include <iterator>
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(metal)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qrhimetal_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qsize.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/rhi/qrhi.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A QMetalSwapChain that Python can take functions over in. Every QMetalSwapChain
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQMetalSwapChainCall0)(const void *, int *);
typedef void * (*CuteQMetalSwapChainCall1)(const void *, int *);
typedef void * (*CuteQMetalSwapChainCall2)(const void *, int *);
typedef const QSize * (*CuteQMetalSwapChainCall3)(const void *, int *);
typedef bool (*CuteQMetalSwapChainCall4)(const void *, int, int *);
typedef void * (*CuteQMetalSwapChainCall5)(const void *, int *);
typedef bool (*CuteQMetalSwapChainCall6)(const void *, int *);
typedef const QRhiSwapChainHdrInfo * (*CuteQMetalSwapChainCall7)(const void *, int *);
typedef int (*CuteQMetalSwapChainCall8)(const void *, int *);
typedef void * (*CuteQMetalSwapChainCall9)(const void *, int, int *);
class CuteQMetalSwapChain : public QMetalSwapChain {
public:
  using QMetalSwapChain::QMetalSwapChain;
  void *taken[10] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN12QRhiResource7destroyEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN13QRhiSwapChain25currentFrameCommandBufferEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN13QRhiSwapChain24currentFrameRenderTargetEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN13QRhiSwapChain16surfacePixelSizeEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN13QRhiSwapChain17isFormatSupportedENS_6FormatE")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN13QRhiSwapChain33newCompatibleRenderPassDescriptorEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN13QRhiSwapChain14createOrResizeEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN13QRhiSwapChain7hdrInfoEv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QRhiResource12resourceTypeEv")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN13QRhiSwapChain24currentFrameRenderTargetENS_18StereoTargetBufferE")) {
      taken[9] = call;
      return true;
    }
    return false;
  }

  //  void QMetalSwapChain::destroy()
  void destroy() override {
    if (taken[0]) {
      int handled = 0;
      CuteQMetalSwapChainCall0 call = reinterpret_cast<CuteQMetalSwapChainCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    QMetalSwapChain::destroy();
  }

  //  QRhiCommandBuffer *QMetalSwapChain::currentFrameCommandBuffer()
  QRhiCommandBuffer *currentFrameCommandBuffer() override {
    if (taken[1]) {
      int handled = 0;
      CuteQMetalSwapChainCall1 call = reinterpret_cast<CuteQMetalSwapChainCall1>(taken[1]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QRhiCommandBuffer *>(given);
    }
    return QMetalSwapChain::currentFrameCommandBuffer();
  }

  //  QRhiRenderTarget *QMetalSwapChain::currentFrameRenderTarget()
  QRhiRenderTarget *currentFrameRenderTarget() override {
    if (taken[2]) {
      int handled = 0;
      CuteQMetalSwapChainCall2 call = reinterpret_cast<CuteQMetalSwapChainCall2>(taken[2]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QRhiRenderTarget *>(given);
    }
    return QMetalSwapChain::currentFrameRenderTarget();
  }

  //  QSize QMetalSwapChain::surfacePixelSize()
  QSize surfacePixelSize() override {
    if (taken[3]) {
      int handled = 0;
      CuteQMetalSwapChainCall3 call = reinterpret_cast<CuteQMetalSwapChainCall3>(taken[3]);
      const QSize * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QMetalSwapChain::surfacePixelSize();
  }

  //  bool QMetalSwapChain::isFormatSupported(Format f)
  bool isFormatSupported(QRhiSwapChain::Format f) override {
    if (taken[4]) {
      int handled = 0;
      CuteQMetalSwapChainCall4 call = reinterpret_cast<CuteQMetalSwapChainCall4>(taken[4]);
      bool given = call(this, static_cast<int>(f), &handled);
      if (handled) return given;
    }
    return QMetalSwapChain::isFormatSupported(f);
  }

  //  QRhiRenderPassDescriptor
  //      *QMetalSwapChain::newCompatibleRenderPassDescriptor()
  QRhiRenderPassDescriptor *newCompatibleRenderPassDescriptor() override {
    if (taken[5]) {
      int handled = 0;
      CuteQMetalSwapChainCall5 call = reinterpret_cast<CuteQMetalSwapChainCall5>(taken[5]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QRhiRenderPassDescriptor *>(given);
    }
    return QMetalSwapChain::newCompatibleRenderPassDescriptor();
  }

  //  bool QMetalSwapChain::createOrResize()
  bool createOrResize() override {
    if (taken[6]) {
      int handled = 0;
      CuteQMetalSwapChainCall6 call = reinterpret_cast<CuteQMetalSwapChainCall6>(taken[6]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QMetalSwapChain::createOrResize();
  }

  //  QRhiSwapChainHdrInfo QMetalSwapChain::hdrInfo()
  QRhiSwapChainHdrInfo hdrInfo() override {
    if (taken[7]) {
      int handled = 0;
      CuteQMetalSwapChainCall7 call = reinterpret_cast<CuteQMetalSwapChainCall7>(taken[7]);
      const QRhiSwapChainHdrInfo * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QMetalSwapChain::hdrInfo();
  }

  //  QRhiResource::Type QRhiSwapChain::resourceType() const
  QRhiResource::Type resourceType() const override {
    if (taken[8]) {
      int handled = 0;
      CuteQMetalSwapChainCall8 call = reinterpret_cast<CuteQMetalSwapChainCall8>(taken[8]);
      int given = call(this, &handled);
      if (handled) return static_cast<QRhiResource::Type>(given);
    }
    return QRhiSwapChain::resourceType();
  }

  //  QRhiRenderTarget
  //      *QRhiSwapChain::currentFrameRenderTarget(StereoTargetBuffer
  //      targetBuffer)
  QRhiRenderTarget *currentFrameRenderTarget(
      QRhiSwapChain::StereoTargetBuffer targetBuffer) override {
    if (taken[9]) {
      int handled = 0;
      CuteQMetalSwapChainCall9 call = reinterpret_cast<CuteQMetalSwapChainCall9>(taken[9]);
      void * given = call(this, static_cast<int>(targetBuffer), &handled);
      if (handled) return static_cast<QRhiRenderTarget *>(given);
    }
    return QRhiSwapChain::currentFrameRenderTarget(targetBuffer);
  }
};

//  void QMetalSwapChain::destroy()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QMetalSwapChain7destroyEv(QMetalSwapChain *self) {
  self->destroy();
}

//  QRhiCommandBuffer *QMetalSwapChain::currentFrameCommandBuffer()
extern "C" Q_DECL_EXPORT
QRhiCommandBuffer *ritual_ZN15QMetalSwapChain25currentFrameCommandBufferEv(
    QMetalSwapChain *self) {
  return self->currentFrameCommandBuffer();
}

//  QRhiRenderTarget *QMetalSwapChain::currentFrameRenderTarget()
extern "C" Q_DECL_EXPORT
QRhiRenderTarget *ritual_ZN15QMetalSwapChain24currentFrameRenderTargetEv(
    QMetalSwapChain *self) {
  return self->currentFrameRenderTarget();
}

//  QSize QMetalSwapChain::surfacePixelSize()
extern "C" Q_DECL_EXPORT
QSize *ritual_ZN15QMetalSwapChain16surfacePixelSizeEv(
    QMetalSwapChain *self) {
  return new QSize(self->surfacePixelSize());
}

//  bool QMetalSwapChain::isFormatSupported(Format f)
extern "C" Q_DECL_EXPORT
bool ritual_ZN15QMetalSwapChain17isFormatSupportedEN13QRhiSwapChain6FormatE(
    QMetalSwapChain *self,
    QRhiSwapChain::Format f) {
  return self->isFormatSupported(f);
}

//  QRhiRenderPassDescriptor
//      *QMetalSwapChain::newCompatibleRenderPassDescriptor()
extern "C" Q_DECL_EXPORT
QRhiRenderPassDescriptor *ritual_ZN15QMetalSwapChain33newCompatibleRenderPassDescriptorEv(
    QMetalSwapChain *self) {
  return self->newCompatibleRenderPassDescriptor();
}

//  bool QMetalSwapChain::createOrResize()
extern "C" Q_DECL_EXPORT
bool ritual_ZN15QMetalSwapChain14createOrResizeEv(QMetalSwapChain *self) {
  return self->createOrResize();
}

//  QRhiSwapChainHdrInfo QMetalSwapChain::hdrInfo()
extern "C" Q_DECL_EXPORT
QRhiSwapChainHdrInfo *ritual_ZN15QMetalSwapChain7hdrInfoEv(
    QMetalSwapChain *self) {
  return new QRhiSwapChainHdrInfo(self->hdrInfo());
}

//  a Python function taken by a CuteQMetalSwapChain, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QMetalSwapChain(
    QMetalSwapChain *self,
    const char *key,
    void *call) {
  return static_cast<CuteQMetalSwapChain *>(self)->take(key, call);
}

#endif  // QT_CONFIG(metal)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(metal)

//  reads the data member QWindow * QMetalSwapChain::window
extern "C" Q_DECL_EXPORT
QWindow *ritual_get_15QMetalSwapChain6window(QMetalSwapChain *self) {
  return self->window;
}

//  writes the data member QWindow * QMetalSwapChain::window
extern "C" Q_DECL_EXPORT
void ritual_set_15QMetalSwapChain6window(
    QMetalSwapChain *self,
    QWindow *value) {
  self->window = value;
}

//  reads the data member QSize QMetalSwapChain::pixelSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_15QMetalSwapChain9pixelSize(QMetalSwapChain *self) {
  return &self->pixelSize;
}

//  writes the data member QSize QMetalSwapChain::pixelSize
extern "C" Q_DECL_EXPORT
void ritual_set_15QMetalSwapChain9pixelSize(
    QMetalSwapChain *self,
    const QSize *value) {
  self->pixelSize = *value;
}

//  reads the data member int QMetalSwapChain::currentFrameSlot
extern "C" Q_DECL_EXPORT
int ritual_get_15QMetalSwapChain16currentFrameSlot(QMetalSwapChain *self) {
  return self->currentFrameSlot;
}

//  writes the data member int QMetalSwapChain::currentFrameSlot
extern "C" Q_DECL_EXPORT
void ritual_set_15QMetalSwapChain16currentFrameSlot(
    QMetalSwapChain *self,
    int value) {
  self->currentFrameSlot = value;
}

//  reads the data member int QMetalSwapChain::frameCount
extern "C" Q_DECL_EXPORT
int ritual_get_15QMetalSwapChain10frameCount(QMetalSwapChain *self) {
  return self->frameCount;
}

//  writes the data member int QMetalSwapChain::frameCount
extern "C" Q_DECL_EXPORT
void ritual_set_15QMetalSwapChain10frameCount(
    QMetalSwapChain *self,
    int value) {
  self->frameCount = value;
}

//  reads the data member int QMetalSwapChain::samples
extern "C" Q_DECL_EXPORT
int ritual_get_15QMetalSwapChain7samples(QMetalSwapChain *self) {
  return self->samples;
}

//  writes the data member int QMetalSwapChain::samples
extern "C" Q_DECL_EXPORT
void ritual_set_15QMetalSwapChain7samples(QMetalSwapChain *self, int value) {
  self->samples = value;
}

//  reads the data member QMetalRenderBuffer * QMetalSwapChain::ds
extern "C" Q_DECL_EXPORT
QMetalRenderBuffer *ritual_get_15QMetalSwapChain2ds(QMetalSwapChain *self) {
  return self->ds;
}

//  writes the data member QMetalRenderBuffer * QMetalSwapChain::ds
extern "C" Q_DECL_EXPORT
void ritual_set_15QMetalSwapChain2ds(
    QMetalSwapChain *self,
    QMetalRenderBuffer *value) {
  self->ds = value;
}

//  reads the data member QMetalSwapChainData * QMetalSwapChain::d
extern "C" Q_DECL_EXPORT
QMetalSwapChainData *ritual_get_15QMetalSwapChain1d(QMetalSwapChain *self) {
  return self->d;
}

//  writes the data member QMetalSwapChainData * QMetalSwapChain::d
extern "C" Q_DECL_EXPORT
void ritual_set_15QMetalSwapChain1d(
    QMetalSwapChain *self,
    QMetalSwapChainData *value) {
  self->d = value;
}

#endif  // QT_CONFIG(metal)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(metal)

//  QSet<QMetalSwapChain *>::QSet()
extern "C" Q_DECL_EXPORT
QSet<QMetalSwapChain *> *ritual_qset_make_QMetalSwapChain_ptr() {
  return new QSet<QMetalSwapChain *>();
}

//  void QSet<QMetalSwapChain *>::insert(const QMetalSwapChain * &value)
extern "C" Q_DECL_EXPORT
void ritual_qset_add_QMetalSwapChain_ptr(
    QSet<QMetalSwapChain *> *self,
    QMetalSwapChain *element) {
  self->insert(element);
}

//  qsizetype QSet<QMetalSwapChain *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_qset_size_QMetalSwapChain_ptr(
    const QSet<QMetalSwapChain *> *self) {
  return self->size();
}

//  const QMetalSwapChain * &QSet<QMetalSwapChain
//      *>::const_iterator::operator*() const
extern "C" Q_DECL_EXPORT
QMetalSwapChain *ritual_qset_at_QMetalSwapChain_ptr(
    const QSet<QMetalSwapChain *> *self,
    long long index) {
  return *std::next(self->cbegin(), index);
}

//  QSet<QMetalSwapChain *>::~QSet()
extern "C" Q_DECL_EXPORT
void ritual_qset_drop_QMetalSwapChain_ptr(QSet<QMetalSwapChain *> *self) {
  delete self;
}

#endif  // QT_CONFIG(metal)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(metal)

//  the QMetaType of QMetalSwapChain, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMetalSwapChain() {
  return new QMetaType(QMetaType::fromType<QMetalSwapChain>());
}

//  the QMetaType of QSet<QMetalSwapChain *>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_qset_meta_type_QMetalSwapChain_ptr() {
  return new QMetaType(QMetaType::fromType<QSet<QMetalSwapChain *>>());
}

//  the QMetaSequence of QSet<QMetalSwapChain *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_qset_meta_sequence_QMetalSwapChain_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QSet<QMetalSwapChain *>>());
}

#endif  // QT_CONFIG(metal)
