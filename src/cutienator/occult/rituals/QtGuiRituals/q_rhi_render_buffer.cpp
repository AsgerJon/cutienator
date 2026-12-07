//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/rhi/qrhi.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/rhi/qrhi.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qsize.h>
#include <cstring>

//  A QRhiRenderBuffer that Python can take functions over in. Every QRhiRenderBuffer
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef int (*CuteQRhiRenderBufferCall0)(const void *, int *);
typedef bool (*CuteQRhiRenderBufferCall1)(const void *, int *);
typedef bool (*CuteQRhiRenderBufferCall2)(const void *, const QRhiRenderBuffer::NativeRenderBuffer *, int *);
typedef int (*CuteQRhiRenderBufferCall3)(const void *, int *);
typedef void (*CuteQRhiRenderBufferCall4)(const void *, int *);
class CuteQRhiRenderBuffer : public QRhiRenderBuffer {
public:
  using QRhiRenderBuffer::QRhiRenderBuffer;
  void *taken[5] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK12QRhiResource12resourceTypeEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QRhiRenderBuffer6createEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QRhiRenderBuffer10createFromENS_18NativeRenderBufferE")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QRhiRenderBuffer13backingFormatEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN12QRhiResource7destroyEv")) {
      taken[4] = call;
      return true;
    }
    return false;
  }

  //  QRhiResource::Type QRhiRenderBuffer::resourceType() const
  QRhiResource::Type resourceType() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQRhiRenderBufferCall0 call = reinterpret_cast<CuteQRhiRenderBufferCall0>(taken[0]);
      int given = call(this, &handled);
      if (handled) return static_cast<QRhiResource::Type>(given);
    }
    return QRhiRenderBuffer::resourceType();
  }

  //  bool QRhiRenderBuffer::create()
  bool create() override {
    if (taken[1]) {
      int handled = 0;
      CuteQRhiRenderBufferCall1 call = reinterpret_cast<CuteQRhiRenderBufferCall1>(taken[1]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return {};
  }

  //  bool QRhiRenderBuffer::createFrom(NativeRenderBuffer src)
  bool createFrom(QRhiRenderBuffer::NativeRenderBuffer src) override {
    if (taken[2]) {
      int handled = 0;
      CuteQRhiRenderBufferCall2 call = reinterpret_cast<CuteQRhiRenderBufferCall2>(taken[2]);
      bool given = call(this, &src, &handled);
      if (handled) return given;
    }
    return QRhiRenderBuffer::createFrom(src);
  }

  //  QRhiTexture::Format QRhiRenderBuffer::backingFormat() const
  QRhiTexture::Format backingFormat() const override {
    if (taken[3]) {
      int handled = 0;
      CuteQRhiRenderBufferCall3 call = reinterpret_cast<CuteQRhiRenderBufferCall3>(taken[3]);
      int given = call(this, &handled);
      if (handled) return static_cast<QRhiTexture::Format>(given);
    }
    return {};
  }

  //  void QRhiResource::destroy()
  void destroy() override {
    if (taken[4]) {
      int handled = 0;
      CuteQRhiRenderBufferCall4 call = reinterpret_cast<CuteQRhiRenderBufferCall4>(taken[4]);
      call(this, &handled);
      if (handled) return;
    }
  }
};

//  QRhiResource::Type QRhiRenderBuffer::resourceType() const
extern "C" Q_DECL_EXPORT
QRhiResource::Type ritual_ZNK16QRhiRenderBuffer12resourceTypeEv(
    const QRhiRenderBuffer *self) {
  return self->resourceType();
}

//  Type QRhiRenderBuffer::type() const
extern "C" Q_DECL_EXPORT
QRhiRenderBuffer::Type ritual_ZNK16QRhiRenderBuffer4typeEv(
    const QRhiRenderBuffer *self) {
  return self->type();
}

//  void QRhiRenderBuffer::setType(Type t)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QRhiRenderBuffer7setTypeENS_4TypeE(
    QRhiRenderBuffer *self,
    QRhiRenderBuffer::Type t) {
  self->setType(t);
}

//  QSize QRhiRenderBuffer::pixelSize() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK16QRhiRenderBuffer9pixelSizeEv(
    const QRhiRenderBuffer *self) {
  return new QSize(self->pixelSize());
}

//  void QRhiRenderBuffer::setPixelSize(const QSize &sz)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QRhiRenderBuffer12setPixelSizeERK5QSize(
    QRhiRenderBuffer *self,
    const QSize *sz) {
  self->setPixelSize(*sz);
}

//  int QRhiRenderBuffer::sampleCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QRhiRenderBuffer11sampleCountEv(
    const QRhiRenderBuffer *self) {
  return self->sampleCount();
}

//  void QRhiRenderBuffer::setSampleCount(int s)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QRhiRenderBuffer14setSampleCountEi(
    QRhiRenderBuffer *self,
    int s) {
  self->setSampleCount(s);
}

//  Flags QRhiRenderBuffer::flags() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QRhiRenderBuffer5flagsEv(const QRhiRenderBuffer *self) {
  return static_cast<int>(self->flags().toInt());
}

//  void QRhiRenderBuffer::setFlags(Flags f)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QRhiRenderBuffer8setFlagsE6QFlagsINS_4FlagEE(
    QRhiRenderBuffer *self,
    int f) {
  self->setFlags(QFlags<QRhiRenderBuffer::Flag>::fromInt(f));
}

//  bool QRhiRenderBuffer::create()
extern "C" Q_DECL_EXPORT
bool ritual_ZN16QRhiRenderBuffer6createEv(QRhiRenderBuffer *self) {
  return self->create();
}

//  bool QRhiRenderBuffer::createFrom(NativeRenderBuffer src)
extern "C" Q_DECL_EXPORT
bool ritual_ZN16QRhiRenderBuffer10createFromENS_18NativeRenderBufferE(
    QRhiRenderBuffer *self,
    const QRhiRenderBuffer::NativeRenderBuffer *src) {
  return self->createFrom(*src);
}

//  QRhiTexture::Format QRhiRenderBuffer::backingFormat() const
extern "C" Q_DECL_EXPORT
QRhiTexture::Format ritual_ZNK16QRhiRenderBuffer13backingFormatEv(
    const QRhiRenderBuffer *self) {
  return self->backingFormat();
}

//  QRhiRenderBuffer::QRhiRenderBuffer(QRhiImplementation *rhi, Type type_,
//      const QSize &pixelSize_, int sampleCount_, Flags flags_,
//      QRhiTexture::Format backingFormatHint_)
extern "C" Q_DECL_EXPORT
QRhiRenderBuffer *ritual_ZN16QRhiRenderBufferC1EP18QRhiImplementationNS_4TypeERK5QSizei6QFlagsINS_4FlagEEN11QRhiTexture6FormatE(
    QRhiImplementation *rhi,
    QRhiRenderBuffer::Type type_,
    const QSize *pixelSize_,
    int sampleCount_,
    int flags_,
    QRhiTexture::Format backingFormatHint_) {
  return new CuteQRhiRenderBuffer(
      rhi,
      type_,
      *pixelSize_,
      sampleCount_,
      QFlags<QRhiRenderBuffer::Flag>::fromInt(flags_),
      backingFormatHint_);
}

//  a Python function taken by a CuteQRhiRenderBuffer, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QRhiRenderBuffer(
    QRhiRenderBuffer *self,
    const char *key,
    void *call) {
  return static_cast<CuteQRhiRenderBuffer *>(self)->take(key, call);
}

//  QRhiResource::Type QRhiRenderBuffer::resourceType() const
extern "C" Q_DECL_EXPORT
QRhiResource::Type ritual_own_ZNK16QRhiRenderBuffer12resourceTypeEv(
    const QRhiRenderBuffer *self) {
  return self->QRhiRenderBuffer::resourceType();
}

//  bool QRhiRenderBuffer::createFrom(NativeRenderBuffer src)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN16QRhiRenderBuffer10createFromENS_18NativeRenderBufferE(
    QRhiRenderBuffer *self,
    const QRhiRenderBuffer::NativeRenderBuffer *src) {
  return self->QRhiRenderBuffer::createFrom(*src);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member Type QRhiRenderBuffer::m_type
extern "C" Q_DECL_EXPORT
QRhiRenderBuffer::Type ritual_get_16QRhiRenderBuffer6m_type(
    QRhiRenderBuffer *self) {
  return self->m_type;
}

//  writes the data member Type QRhiRenderBuffer::m_type
extern "C" Q_DECL_EXPORT
void ritual_set_16QRhiRenderBuffer6m_type(
    QRhiRenderBuffer *self,
    QRhiRenderBuffer::Type value) {
  self->m_type = value;
}

//  reads the data member QSize QRhiRenderBuffer::m_pixelSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_16QRhiRenderBuffer11m_pixelSize(QRhiRenderBuffer *self) {
  return &self->m_pixelSize;
}

//  writes the data member QSize QRhiRenderBuffer::m_pixelSize
extern "C" Q_DECL_EXPORT
void ritual_set_16QRhiRenderBuffer11m_pixelSize(
    QRhiRenderBuffer *self,
    const QSize *value) {
  self->m_pixelSize = *value;
}

//  reads the data member int QRhiRenderBuffer::m_sampleCount
extern "C" Q_DECL_EXPORT
int ritual_get_16QRhiRenderBuffer13m_sampleCount(QRhiRenderBuffer *self) {
  return self->m_sampleCount;
}

//  writes the data member int QRhiRenderBuffer::m_sampleCount
extern "C" Q_DECL_EXPORT
void ritual_set_16QRhiRenderBuffer13m_sampleCount(
    QRhiRenderBuffer *self,
    int value) {
  self->m_sampleCount = value;
}

//  reads the data member Flags QRhiRenderBuffer::m_flags
extern "C" Q_DECL_EXPORT
int ritual_get_16QRhiRenderBuffer7m_flags(QRhiRenderBuffer *self) {
  return static_cast<int>(self->m_flags.toInt());
}

//  writes the data member Flags QRhiRenderBuffer::m_flags
extern "C" Q_DECL_EXPORT
void ritual_set_16QRhiRenderBuffer7m_flags(
    QRhiRenderBuffer *self,
    int value) {
  self->m_flags = QFlags<QRhiRenderBuffer::Flag>::fromInt(value);
}

//  reads the data member QRhiTexture::Format
//      QRhiRenderBuffer::m_backingFormatHint
extern "C" Q_DECL_EXPORT
QRhiTexture::Format ritual_get_16QRhiRenderBuffer19m_backingFormatHint(
    QRhiRenderBuffer *self) {
  return self->m_backingFormatHint;
}

//  writes the data member QRhiTexture::Format
//      QRhiRenderBuffer::m_backingFormatHint
extern "C" Q_DECL_EXPORT
void ritual_set_16QRhiRenderBuffer19m_backingFormatHint(
    QRhiRenderBuffer *self,
    QRhiTexture::Format value) {
  self->m_backingFormatHint = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qlist.h>

//  QList<QRhiRenderBuffer *>::QList()
extern "C" Q_DECL_EXPORT
QList<QRhiRenderBuffer *> *ritual_list_make_QRhiRenderBuffer_ptr() {
  return new QList<QRhiRenderBuffer *>();
}

//  void QList<QRhiRenderBuffer *>::append(const QRhiRenderBuffer * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QRhiRenderBuffer_ptr(
    QList<QRhiRenderBuffer *> *self,
    QRhiRenderBuffer *element) {
  self->append(element);
}

//  qsizetype QList<QRhiRenderBuffer *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QRhiRenderBuffer_ptr(
    const QList<QRhiRenderBuffer *> *self) {
  return self->size();
}

//  const QRhiRenderBuffer * &QList<QRhiRenderBuffer *>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QRhiRenderBuffer *ritual_list_at_QRhiRenderBuffer_ptr(
    const QList<QRhiRenderBuffer *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QRhiRenderBuffer *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QRhiRenderBuffer_ptr(QList<QRhiRenderBuffer *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRhiRenderBuffer, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiRenderBuffer() {
  return new QMetaType(QMetaType::fromType<QRhiRenderBuffer>());
}

//  the QMetaType of QList<QRhiRenderBuffer *>, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QRhiRenderBuffer_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QRhiRenderBuffer *>>());
}

//  the QMetaSequence of QList<QRhiRenderBuffer *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QRhiRenderBuffer_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QRhiRenderBuffer *>>());
}
