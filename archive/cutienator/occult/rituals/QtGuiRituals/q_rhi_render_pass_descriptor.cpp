//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/rhi/qrhi.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/rhi/qrhi.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>
#include <QtCore/QVector>

//  A QRhiRenderPassDescriptor that Python can take functions over in. Every QRhiRenderPassDescriptor
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef int (*CuteQRhiRenderPassDescriptorCall0)(const void *, int *);
typedef bool (*CuteQRhiRenderPassDescriptorCall1)(const void *, const QRhiRenderPassDescriptor *, int *);
typedef void * (*CuteQRhiRenderPassDescriptorCall2)(const void *, int *);
typedef void * (*CuteQRhiRenderPassDescriptorCall3)(const void *, int *);
typedef const QList<quint32> * (*CuteQRhiRenderPassDescriptorCall4)(const void *, int *);
typedef void (*CuteQRhiRenderPassDescriptorCall5)(const void *, int *);
class CuteQRhiRenderPassDescriptor : public QRhiRenderPassDescriptor {
public:
  using QRhiRenderPassDescriptor::QRhiRenderPassDescriptor;
  void *taken[6] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK12QRhiResource12resourceTypeEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK24QRhiRenderPassDescriptor12isCompatibleEPKS_")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN24QRhiRenderPassDescriptor13nativeHandlesEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK24QRhiRenderPassDescriptor33newCompatibleRenderPassDescriptorEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK24QRhiRenderPassDescriptor16serializedFormatEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN12QRhiResource7destroyEv")) {
      taken[5] = call;
      return true;
    }
    return false;
  }

  //  QRhiResource::Type QRhiRenderPassDescriptor::resourceType() const
  QRhiResource::Type resourceType() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQRhiRenderPassDescriptorCall0 cuteCall = reinterpret_cast<CuteQRhiRenderPassDescriptorCall0>(taken[0]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QRhiResource::Type>(cuteGiven);
    }
    return QRhiRenderPassDescriptor::resourceType();
  }

  //  bool QRhiRenderPassDescriptor::isCompatible(const
  //      QRhiRenderPassDescriptor *other) const
  bool isCompatible(const QRhiRenderPassDescriptor *other) const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQRhiRenderPassDescriptorCall1 cuteCall = reinterpret_cast<CuteQRhiRenderPassDescriptorCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, other, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  const QRhiNativeHandles *QRhiRenderPassDescriptor::nativeHandles()
  const QRhiNativeHandles *nativeHandles() override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQRhiRenderPassDescriptorCall2 cuteCall = reinterpret_cast<CuteQRhiRenderPassDescriptorCall2>(taken[2]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<const QRhiNativeHandles *>(cuteGiven);
    }
    return QRhiRenderPassDescriptor::nativeHandles();
  }

  //  QRhiRenderPassDescriptor
  //      *QRhiRenderPassDescriptor::newCompatibleRenderPassDescriptor()
  //      const
  QRhiRenderPassDescriptor *newCompatibleRenderPassDescriptor() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQRhiRenderPassDescriptorCall3 cuteCall = reinterpret_cast<CuteQRhiRenderPassDescriptorCall3>(taken[3]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QRhiRenderPassDescriptor *>(cuteGiven);
    }
    return nullptr;
  }

  //  QVector<quint32> QRhiRenderPassDescriptor::serializedFormat() const
  QVector<quint32> serializedFormat() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQRhiRenderPassDescriptorCall4 cuteCall = reinterpret_cast<CuteQRhiRenderPassDescriptorCall4>(taken[4]);
      const QList<quint32> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QVector<quint32>();
  }

  //  void QRhiResource::destroy()
  void destroy() override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQRhiRenderPassDescriptorCall5 cuteCall = reinterpret_cast<CuteQRhiRenderPassDescriptorCall5>(taken[5]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
  }
};

//  QRhiResource::Type QRhiRenderPassDescriptor::resourceType() const
extern "C" Q_DECL_EXPORT
QRhiResource::Type ritual_ZNK24QRhiRenderPassDescriptor12resourceTypeEv(
    const QRhiRenderPassDescriptor *self) {
  return self->resourceType();
}

//  bool QRhiRenderPassDescriptor::isCompatible(const
//      QRhiRenderPassDescriptor *other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK24QRhiRenderPassDescriptor12isCompatibleEPKS_(
    const QRhiRenderPassDescriptor *self,
    const QRhiRenderPassDescriptor *other) {
  return self->isCompatible(other);
}

//  const QRhiNativeHandles *QRhiRenderPassDescriptor::nativeHandles()
extern "C" Q_DECL_EXPORT
const QRhiNativeHandles *ritual_ZN24QRhiRenderPassDescriptor13nativeHandlesEv(
    QRhiRenderPassDescriptor *self) {
  return self->nativeHandles();
}

//  QRhiRenderPassDescriptor
//      *QRhiRenderPassDescriptor::newCompatibleRenderPassDescriptor() const
extern "C" Q_DECL_EXPORT
QRhiRenderPassDescriptor *ritual_ZNK24QRhiRenderPassDescriptor33newCompatibleRenderPassDescriptorEv(
    const QRhiRenderPassDescriptor *self) {
  return self->newCompatibleRenderPassDescriptor();
}

//  QVector<quint32> QRhiRenderPassDescriptor::serializedFormat() const
extern "C" Q_DECL_EXPORT
QVector<quint32> *ritual_ZNK24QRhiRenderPassDescriptor16serializedFormatEv(
    const QRhiRenderPassDescriptor *self) {
  return new QVector<quint32>(self->serializedFormat());
}

//  a Python function taken by a CuteQRhiRenderPassDescriptor, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QRhiRenderPassDescriptor(
    QRhiRenderPassDescriptor *self,
    const char *key,
    void *call) {
  return static_cast<CuteQRhiRenderPassDescriptor *>(self)->take(key, call);
}

//  QRhiResource::Type QRhiRenderPassDescriptor::resourceType() const
extern "C" Q_DECL_EXPORT
QRhiResource::Type ritual_own_ZNK24QRhiRenderPassDescriptor12resourceTypeEv(
    const QRhiRenderPassDescriptor *self) {
  return self->QRhiRenderPassDescriptor::resourceType();
}

//  const QRhiNativeHandles *QRhiRenderPassDescriptor::nativeHandles()
extern "C" Q_DECL_EXPORT
const QRhiNativeHandles *ritual_own_ZN24QRhiRenderPassDescriptor13nativeHandlesEv(
    QRhiRenderPassDescriptor *self) {
  return self->QRhiRenderPassDescriptor::nativeHandles();
}

//  a QVector<quint32> a ritual of QRhiRenderPassDescriptor gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QRhiRenderPassDescriptor__QVector_quint32(
    QVector<quint32> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qlist.h>

//  QRhiRenderPassDescriptor::QRhiRenderPassDescriptor(QRhiImplementation
//      *rhi)
extern "C" Q_DECL_EXPORT
QRhiRenderPassDescriptor *ritual_ZN24QRhiRenderPassDescriptorC1EP18QRhiImplementation(
    QRhiImplementation *rhi) {
  return new CuteQRhiRenderPassDescriptor(rhi);
}

//  QList<QRhiRenderPassDescriptor *>::QList()
extern "C" Q_DECL_EXPORT
QList<QRhiRenderPassDescriptor *> *ritual_list_make_QRhiRenderPassDescriptor_ptr() {
  return new QList<QRhiRenderPassDescriptor *>();
}

//  void QList<QRhiRenderPassDescriptor *>::append(const
//      QRhiRenderPassDescriptor * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QRhiRenderPassDescriptor_ptr(
    QList<QRhiRenderPassDescriptor *> *self,
    QRhiRenderPassDescriptor *element) {
  self->append(element);
}

//  qsizetype QList<QRhiRenderPassDescriptor *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QRhiRenderPassDescriptor_ptr(
    const QList<QRhiRenderPassDescriptor *> *self) {
  return self->size();
}

//  const QRhiRenderPassDescriptor * &QList<QRhiRenderPassDescriptor
//      *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QRhiRenderPassDescriptor *ritual_list_at_QRhiRenderPassDescriptor_ptr(
    const QList<QRhiRenderPassDescriptor *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QRhiRenderPassDescriptor *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QRhiRenderPassDescriptor_ptr(
    QList<QRhiRenderPassDescriptor *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRhiRenderPassDescriptor, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiRenderPassDescriptor() {
  return new QMetaType(QMetaType::fromType<QRhiRenderPassDescriptor>());
}

//  the QMetaType of QList<QRhiRenderPassDescriptor *>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QRhiRenderPassDescriptor_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QRhiRenderPassDescriptor *>>());
}

//  the QMetaSequence of QList<QRhiRenderPassDescriptor *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QRhiRenderPassDescriptor_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QRhiRenderPassDescriptor *>>());
}
