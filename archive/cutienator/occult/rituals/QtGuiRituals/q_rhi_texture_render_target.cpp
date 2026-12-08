//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/rhi/qrhi.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qset.h>
#include <iterator>
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/rhi/qrhi.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qsize.h>
#include <cstring>

//  A QRhiTextureRenderTarget that Python can take functions over in. Every QRhiTextureRenderTarget
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef int (*CuteQRhiTextureRenderTargetCall0)(const void *, int *);
typedef void * (*CuteQRhiTextureRenderTargetCall1)(const void *, int *);
typedef bool (*CuteQRhiTextureRenderTargetCall2)(const void *, int *);
typedef const QSize * (*CuteQRhiTextureRenderTargetCall3)(const void *, int *);
typedef float (*CuteQRhiTextureRenderTargetCall4)(const void *, int *);
typedef int (*CuteQRhiTextureRenderTargetCall5)(const void *, int *);
typedef void (*CuteQRhiTextureRenderTargetCall6)(const void *, int *);
class CuteQRhiTextureRenderTarget : public QRhiTextureRenderTarget {
public:
  using QRhiTextureRenderTarget::QRhiTextureRenderTarget;
  void *taken[7] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK12QRhiResource12resourceTypeEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN23QRhiTextureRenderTarget33newCompatibleRenderPassDescriptorEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN23QRhiTextureRenderTarget6createEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QRhiRenderTarget9pixelSizeEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QRhiRenderTarget16devicePixelRatioEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QRhiRenderTarget11sampleCountEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN12QRhiResource7destroyEv")) {
      taken[6] = call;
      return true;
    }
    return false;
  }

  //  QRhiResource::Type QRhiTextureRenderTarget::resourceType() const
  QRhiResource::Type resourceType() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQRhiTextureRenderTargetCall0 call = reinterpret_cast<CuteQRhiTextureRenderTargetCall0>(taken[0]);
      int given = call(this, &handled);
      if (handled) return static_cast<QRhiResource::Type>(given);
    }
    return QRhiTextureRenderTarget::resourceType();
  }

  //  QRhiRenderPassDescriptor
  //      *QRhiTextureRenderTarget::newCompatibleRenderPassDescriptor()
  QRhiRenderPassDescriptor *newCompatibleRenderPassDescriptor() override {
    if (taken[1]) {
      int handled = 0;
      CuteQRhiTextureRenderTargetCall1 call = reinterpret_cast<CuteQRhiTextureRenderTargetCall1>(taken[1]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QRhiRenderPassDescriptor *>(given);
    }
    return {};
  }

  //  bool QRhiTextureRenderTarget::create()
  bool create() override {
    if (taken[2]) {
      int handled = 0;
      CuteQRhiTextureRenderTargetCall2 call = reinterpret_cast<CuteQRhiTextureRenderTargetCall2>(taken[2]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return {};
  }

  //  QSize QRhiRenderTarget::pixelSize() const
  QSize pixelSize() const override {
    if (taken[3]) {
      int handled = 0;
      CuteQRhiTextureRenderTargetCall3 call = reinterpret_cast<CuteQRhiTextureRenderTargetCall3>(taken[3]);
      const QSize * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return {};
  }

  //  float QRhiRenderTarget::devicePixelRatio() const
  float devicePixelRatio() const override {
    if (taken[4]) {
      int handled = 0;
      CuteQRhiTextureRenderTargetCall4 call = reinterpret_cast<CuteQRhiTextureRenderTargetCall4>(taken[4]);
      float given = call(this, &handled);
      if (handled) return given;
    }
    return {};
  }

  //  int QRhiRenderTarget::sampleCount() const
  int sampleCount() const override {
    if (taken[5]) {
      int handled = 0;
      CuteQRhiTextureRenderTargetCall5 call = reinterpret_cast<CuteQRhiTextureRenderTargetCall5>(taken[5]);
      int given = call(this, &handled);
      if (handled) return given;
    }
    return {};
  }

  //  void QRhiResource::destroy()
  void destroy() override {
    if (taken[6]) {
      int handled = 0;
      CuteQRhiTextureRenderTargetCall6 call = reinterpret_cast<CuteQRhiTextureRenderTargetCall6>(taken[6]);
      call(this, &handled);
      if (handled) return;
    }
  }
};

//  QRhiResource::Type QRhiTextureRenderTarget::resourceType() const
extern "C" Q_DECL_EXPORT
QRhiResource::Type ritual_ZNK23QRhiTextureRenderTarget12resourceTypeEv(
    const QRhiTextureRenderTarget *self) {
  return self->resourceType();
}

//  QRhiTextureRenderTargetDescription QRhiTextureRenderTarget::description()
//      const
extern "C" Q_DECL_EXPORT
QRhiTextureRenderTargetDescription *ritual_ZNK23QRhiTextureRenderTarget11descriptionEv(
    const QRhiTextureRenderTarget *self) {
  return new QRhiTextureRenderTargetDescription(self->description());
}

//  void QRhiTextureRenderTarget::setDescription(const
//      QRhiTextureRenderTargetDescription &desc)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QRhiTextureRenderTarget14setDescriptionERK34QRhiTextureRenderTargetDescription(
    QRhiTextureRenderTarget *self,
    const QRhiTextureRenderTargetDescription *desc) {
  self->setDescription(*desc);
}

//  Flags QRhiTextureRenderTarget::flags() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK23QRhiTextureRenderTarget5flagsEv(
    const QRhiTextureRenderTarget *self) {
  return static_cast<int>(self->flags().toInt());
}

//  void QRhiTextureRenderTarget::setFlags(Flags f)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QRhiTextureRenderTarget8setFlagsE6QFlagsINS_4FlagEE(
    QRhiTextureRenderTarget *self,
    int f) {
  self->setFlags(QFlags<QRhiTextureRenderTarget::Flag>::fromInt(f));
}

//  QRhiRenderPassDescriptor
//      *QRhiTextureRenderTarget::newCompatibleRenderPassDescriptor()
extern "C" Q_DECL_EXPORT
QRhiRenderPassDescriptor *ritual_ZN23QRhiTextureRenderTarget33newCompatibleRenderPassDescriptorEv(
    QRhiTextureRenderTarget *self) {
  return self->newCompatibleRenderPassDescriptor();
}

//  bool QRhiTextureRenderTarget::create()
extern "C" Q_DECL_EXPORT
bool ritual_ZN23QRhiTextureRenderTarget6createEv(
    QRhiTextureRenderTarget *self) {
  return self->create();
}

//  QRhiTextureRenderTarget::QRhiTextureRenderTarget(QRhiImplementation *rhi,
//      const QRhiTextureRenderTargetDescription &desc_, Flags flags_)
extern "C" Q_DECL_EXPORT
QRhiTextureRenderTarget *ritual_ZN23QRhiTextureRenderTargetC1EP18QRhiImplementationRK34QRhiTextureRenderTargetDescription6QFlagsINS_4FlagEE(
    QRhiImplementation *rhi,
    const QRhiTextureRenderTargetDescription *desc_,
    int flags_) {
  return new CuteQRhiTextureRenderTarget(
      rhi,
      *desc_,
      QFlags<QRhiTextureRenderTarget::Flag>::fromInt(flags_));
}

//  a Python function taken by a CuteQRhiTextureRenderTarget, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QRhiTextureRenderTarget(
    QRhiTextureRenderTarget *self,
    const char *key,
    void *call) {
  return static_cast<CuteQRhiTextureRenderTarget *>(self)->take(key, call);
}

//  QRhiResource::Type QRhiTextureRenderTarget::resourceType() const
extern "C" Q_DECL_EXPORT
QRhiResource::Type ritual_own_ZNK23QRhiTextureRenderTarget12resourceTypeEv(
    const QRhiTextureRenderTarget *self) {
  return self->QRhiTextureRenderTarget::resourceType();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QRhiTextureRenderTargetDescription
//      QRhiTextureRenderTarget::m_desc
extern "C" Q_DECL_EXPORT
QRhiTextureRenderTargetDescription *ritual_get_23QRhiTextureRenderTarget6m_desc(
    QRhiTextureRenderTarget *self) {
  return &self->m_desc;
}

//  writes the data member QRhiTextureRenderTargetDescription
//      QRhiTextureRenderTarget::m_desc
extern "C" Q_DECL_EXPORT
void ritual_set_23QRhiTextureRenderTarget6m_desc(
    QRhiTextureRenderTarget *self,
    const QRhiTextureRenderTargetDescription *value) {
  self->m_desc = *value;
}

//  reads the data member Flags QRhiTextureRenderTarget::m_flags
extern "C" Q_DECL_EXPORT
int ritual_get_23QRhiTextureRenderTarget7m_flags(
    QRhiTextureRenderTarget *self) {
  return static_cast<int>(self->m_flags.toInt());
}

//  writes the data member Flags QRhiTextureRenderTarget::m_flags
extern "C" Q_DECL_EXPORT
void ritual_set_23QRhiTextureRenderTarget7m_flags(
    QRhiTextureRenderTarget *self,
    int value) {
  self->m_flags = QFlags<QRhiTextureRenderTarget::Flag>::fromInt(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QSet<QRhiTextureRenderTarget *>::QSet()
extern "C" Q_DECL_EXPORT
QSet<QRhiTextureRenderTarget *> *ritual_qset_make_QRhiTextureRenderTarget_ptr() {
  return new QSet<QRhiTextureRenderTarget *>();
}

//  void QSet<QRhiTextureRenderTarget *>::insert(const
//      QRhiTextureRenderTarget * &value)
extern "C" Q_DECL_EXPORT
void ritual_qset_add_QRhiTextureRenderTarget_ptr(
    QSet<QRhiTextureRenderTarget *> *self,
    QRhiTextureRenderTarget *element) {
  self->insert(element);
}

//  qsizetype QSet<QRhiTextureRenderTarget *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_qset_size_QRhiTextureRenderTarget_ptr(
    const QSet<QRhiTextureRenderTarget *> *self) {
  return self->size();
}

//  const QRhiTextureRenderTarget * &QSet<QRhiTextureRenderTarget
//      *>::const_iterator::operator*() const
extern "C" Q_DECL_EXPORT
QRhiTextureRenderTarget *ritual_qset_at_QRhiTextureRenderTarget_ptr(
    const QSet<QRhiTextureRenderTarget *> *self,
    long long index) {
  return *std::next(self->cbegin(), index);
}

//  QSet<QRhiTextureRenderTarget *>::~QSet()
extern "C" Q_DECL_EXPORT
void ritual_qset_drop_QRhiTextureRenderTarget_ptr(
    QSet<QRhiTextureRenderTarget *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qlist.h>

//  QList<QRhiTextureRenderTarget *>::QList()
extern "C" Q_DECL_EXPORT
QList<QRhiTextureRenderTarget *> *ritual_list_make_QRhiTextureRenderTarget_ptr() {
  return new QList<QRhiTextureRenderTarget *>();
}

//  void QList<QRhiTextureRenderTarget *>::append(const
//      QRhiTextureRenderTarget * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QRhiTextureRenderTarget_ptr(
    QList<QRhiTextureRenderTarget *> *self,
    QRhiTextureRenderTarget *element) {
  self->append(element);
}

//  qsizetype QList<QRhiTextureRenderTarget *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QRhiTextureRenderTarget_ptr(
    const QList<QRhiTextureRenderTarget *> *self) {
  return self->size();
}

//  const QRhiTextureRenderTarget * &QList<QRhiTextureRenderTarget
//      *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QRhiTextureRenderTarget *ritual_list_at_QRhiTextureRenderTarget_ptr(
    const QList<QRhiTextureRenderTarget *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QRhiTextureRenderTarget *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QRhiTextureRenderTarget_ptr(
    QList<QRhiTextureRenderTarget *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRhiTextureRenderTarget, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiTextureRenderTarget() {
  return new QMetaType(QMetaType::fromType<QRhiTextureRenderTarget>());
}

//  the QMetaType of QList<QRhiTextureRenderTarget *>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QRhiTextureRenderTarget_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QRhiTextureRenderTarget *>>());
}

//  the QMetaSequence of QList<QRhiTextureRenderTarget *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QRhiTextureRenderTarget_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QRhiTextureRenderTarget *>>());
}

//  the QMetaType of QSet<QRhiTextureRenderTarget *>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_qset_meta_type_QRhiTextureRenderTarget_ptr() {
  return new QMetaType(QMetaType::fromType<QSet<QRhiTextureRenderTarget *>>());
}

//  the QMetaSequence of QSet<QRhiTextureRenderTarget *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_qset_meta_sequence_QRhiTextureRenderTarget_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QSet<QRhiTextureRenderTarget *>>());
}
