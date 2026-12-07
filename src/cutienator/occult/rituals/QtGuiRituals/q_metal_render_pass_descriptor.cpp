//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qrhimetal_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(metal)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qrhimetal_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>
#include <QtCore/QVector>

//  A QMetalRenderPassDescriptor that Python can take functions over in. Every QMetalRenderPassDescriptor
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQMetalRenderPassDescriptorCall0)(const void *, int *);
typedef bool (*CuteQMetalRenderPassDescriptorCall1)(const void *, const QRhiRenderPassDescriptor *, int *);
typedef void * (*CuteQMetalRenderPassDescriptorCall2)(const void *, int *);
typedef const QList<quint32> * (*CuteQMetalRenderPassDescriptorCall3)(const void *, int *);
typedef int (*CuteQMetalRenderPassDescriptorCall4)(const void *, int *);
typedef void * (*CuteQMetalRenderPassDescriptorCall5)(const void *, int *);
class CuteQMetalRenderPassDescriptor : public QMetalRenderPassDescriptor {
public:
  using QMetalRenderPassDescriptor::QMetalRenderPassDescriptor;
  void *taken[6] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN12QRhiResource7destroyEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK24QRhiRenderPassDescriptor12isCompatibleEPKS_")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK24QRhiRenderPassDescriptor33newCompatibleRenderPassDescriptorEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK24QRhiRenderPassDescriptor16serializedFormatEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QRhiResource12resourceTypeEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN24QRhiRenderPassDescriptor13nativeHandlesEv")) {
      taken[5] = call;
      return true;
    }
    return false;
  }

  //  void QMetalRenderPassDescriptor::destroy()
  void destroy() override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQMetalRenderPassDescriptorCall0 cuteCall = reinterpret_cast<CuteQMetalRenderPassDescriptorCall0>(taken[0]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QMetalRenderPassDescriptor::destroy();
  }

  //  bool QMetalRenderPassDescriptor::isCompatible(const
  //      QRhiRenderPassDescriptor *other) const
  bool isCompatible(const QRhiRenderPassDescriptor *other) const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQMetalRenderPassDescriptorCall1 cuteCall = reinterpret_cast<CuteQMetalRenderPassDescriptorCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, other, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QMetalRenderPassDescriptor::isCompatible(other);
  }

  //  QRhiRenderPassDescriptor
  //      *QMetalRenderPassDescriptor::newCompatibleRenderPassDescriptor()
  //      const
  QRhiRenderPassDescriptor *newCompatibleRenderPassDescriptor() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQMetalRenderPassDescriptorCall2 cuteCall = reinterpret_cast<CuteQMetalRenderPassDescriptorCall2>(taken[2]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QRhiRenderPassDescriptor *>(cuteGiven);
    }
    return QMetalRenderPassDescriptor::newCompatibleRenderPassDescriptor();
  }

  //  QVector<quint32> QMetalRenderPassDescriptor::serializedFormat() const
  QVector<quint32> serializedFormat() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQMetalRenderPassDescriptorCall3 cuteCall = reinterpret_cast<CuteQMetalRenderPassDescriptorCall3>(taken[3]);
      const QList<quint32> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QMetalRenderPassDescriptor::serializedFormat();
  }

  //  QRhiResource::Type QRhiRenderPassDescriptor::resourceType() const
  QRhiResource::Type resourceType() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQMetalRenderPassDescriptorCall4 cuteCall = reinterpret_cast<CuteQMetalRenderPassDescriptorCall4>(taken[4]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QRhiResource::Type>(cuteGiven);
    }
    return QRhiRenderPassDescriptor::resourceType();
  }

  //  const QRhiNativeHandles *QRhiRenderPassDescriptor::nativeHandles()
  const QRhiNativeHandles *nativeHandles() override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQMetalRenderPassDescriptorCall5 cuteCall = reinterpret_cast<CuteQMetalRenderPassDescriptorCall5>(taken[5]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<const QRhiNativeHandles *>(cuteGiven);
    }
    return QRhiRenderPassDescriptor::nativeHandles();
  }
};

//  void QMetalRenderPassDescriptor::destroy()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QMetalRenderPassDescriptor7destroyEv(
    QMetalRenderPassDescriptor *self) {
  self->destroy();
}

//  bool QMetalRenderPassDescriptor::isCompatible(const
//      QRhiRenderPassDescriptor *other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK26QMetalRenderPassDescriptor12isCompatibleEPK24QRhiRenderPassDescriptor(
    const QMetalRenderPassDescriptor *self,
    const QRhiRenderPassDescriptor *other) {
  return self->isCompatible(other);
}

//  QRhiRenderPassDescriptor
//      *QMetalRenderPassDescriptor::newCompatibleRenderPassDescriptor()
//      const
extern "C" Q_DECL_EXPORT
QRhiRenderPassDescriptor *ritual_ZNK26QMetalRenderPassDescriptor33newCompatibleRenderPassDescriptorEv(
    const QMetalRenderPassDescriptor *self) {
  return self->newCompatibleRenderPassDescriptor();
}

//  QVector<quint32> QMetalRenderPassDescriptor::serializedFormat() const
extern "C" Q_DECL_EXPORT
QVector<quint32> *ritual_ZNK26QMetalRenderPassDescriptor16serializedFormatEv(
    const QMetalRenderPassDescriptor *self) {
  return new QVector<quint32>(self->serializedFormat());
}

//  a Python function taken by a CuteQMetalRenderPassDescriptor, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QMetalRenderPassDescriptor(
    QMetalRenderPassDescriptor *self,
    const char *key,
    void *call) {
  return static_cast<CuteQMetalRenderPassDescriptor *>(self)->take(key, call);
}

//  a QVector<quint32> a ritual of QMetalRenderPassDescriptor gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QMetalRenderPassDescriptor__QVector_quint32(
    QVector<quint32> *self) {
  delete self;
}

#endif  // QT_CONFIG(metal)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(metal)
#include <QtCore/qlist.h>

//  reads the data member int
//      QMetalRenderPassDescriptor::colorAttachmentCount
extern "C" Q_DECL_EXPORT
int ritual_get_26QMetalRenderPassDescriptor20colorAttachmentCount(
    QMetalRenderPassDescriptor *self) {
  return self->colorAttachmentCount;
}

//  writes the data member int
//      QMetalRenderPassDescriptor::colorAttachmentCount
extern "C" Q_DECL_EXPORT
void ritual_set_26QMetalRenderPassDescriptor20colorAttachmentCount(
    QMetalRenderPassDescriptor *self,
    int value) {
  self->colorAttachmentCount = value;
}

//  reads the data member bool QMetalRenderPassDescriptor::hasDepthStencil
extern "C" Q_DECL_EXPORT
bool ritual_get_26QMetalRenderPassDescriptor15hasDepthStencil(
    QMetalRenderPassDescriptor *self) {
  return self->hasDepthStencil;
}

//  writes the data member bool QMetalRenderPassDescriptor::hasDepthStencil
extern "C" Q_DECL_EXPORT
void ritual_set_26QMetalRenderPassDescriptor15hasDepthStencil(
    QMetalRenderPassDescriptor *self,
    bool value) {
  self->hasDepthStencil = value;
}

//  reads the data member int QMetalRenderPassDescriptor::dsFormat
extern "C" Q_DECL_EXPORT
int ritual_get_26QMetalRenderPassDescriptor8dsFormat(
    QMetalRenderPassDescriptor *self) {
  return self->dsFormat;
}

//  writes the data member int QMetalRenderPassDescriptor::dsFormat
extern "C" Q_DECL_EXPORT
void ritual_set_26QMetalRenderPassDescriptor8dsFormat(
    QMetalRenderPassDescriptor *self,
    int value) {
  self->dsFormat = value;
}

//  reads the data member bool QMetalRenderPassDescriptor::hasShadingRateMap
extern "C" Q_DECL_EXPORT
bool ritual_get_26QMetalRenderPassDescriptor17hasShadingRateMap(
    QMetalRenderPassDescriptor *self) {
  return self->hasShadingRateMap;
}

//  writes the data member bool QMetalRenderPassDescriptor::hasShadingRateMap
extern "C" Q_DECL_EXPORT
void ritual_set_26QMetalRenderPassDescriptor17hasShadingRateMap(
    QMetalRenderPassDescriptor *self,
    bool value) {
  self->hasShadingRateMap = value;
}

//  reads the data member QVector<quint32>
//      QMetalRenderPassDescriptor::serializedFormatData
extern "C" Q_DECL_EXPORT
QList<unsigned int> *ritual_get_26QMetalRenderPassDescriptor20serializedFormatData(
    QMetalRenderPassDescriptor *self) {
  return &self->serializedFormatData;
}

//  writes the data member QVector<quint32>
//      QMetalRenderPassDescriptor::serializedFormatData
extern "C" Q_DECL_EXPORT
void ritual_set_26QMetalRenderPassDescriptor20serializedFormatData(
    QMetalRenderPassDescriptor *self,
    const QList<unsigned int> *value) {
  self->serializedFormatData = *value;
}

#endif  // QT_CONFIG(metal)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(metal)

//  the QMetaType of QMetalRenderPassDescriptor, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMetalRenderPassDescriptor() {
  return new QMetaType(QMetaType::fromType<QMetalRenderPassDescriptor>());
}

#endif  // QT_CONFIG(metal)
