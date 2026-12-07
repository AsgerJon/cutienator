//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DUtils/6.12.0/QtQuick3DUtils/private/qssgrenderbasetypes_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick3DUtils/private/qtquick3dutilsglobal_p.h>
#include <QtQuick3DUtils/QtQuick3DUtils>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DUtils/private/qssgrenderbasetypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGRenderTextureFormat::QSSGRenderTextureFormat(Format f)
extern "C" Q_DECL_EXPORT
QSSGRenderTextureFormat *ritual_ZN23QSSGRenderTextureFormatC1ENS_6FormatE(
    QSSGRenderTextureFormat::Format f) {
  return new QSSGRenderTextureFormat(f);
}

//  bool QSSGRenderTextureFormat::isCompressedTextureFormat() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK23QSSGRenderTextureFormat25isCompressedTextureFormatEv(
    const QSSGRenderTextureFormat *self) {
  return self->isCompressedTextureFormat();
}

//  bool QSSGRenderTextureFormat::isUncompressedTextureFormat() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK23QSSGRenderTextureFormat27isUncompressedTextureFormatEv(
    const QSSGRenderTextureFormat *self) {
  return self->isUncompressedTextureFormat();
}

//  bool QSSGRenderTextureFormat::isDepthTextureFormat() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK23QSSGRenderTextureFormat20isDepthTextureFormatEv(
    const QSSGRenderTextureFormat *self) {
  return self->isDepthTextureFormat();
}

//  const char *QSSGRenderTextureFormat::toString() const
extern "C" Q_DECL_EXPORT
const char *ritual_ZNK23QSSGRenderTextureFormat8toStringEv(
    const QSSGRenderTextureFormat *self) {
  return self->toString();
}

//  qint32 QSSGRenderTextureFormat::getSizeofFormat() const
extern "C" Q_DECL_EXPORT
qint32 ritual_ZNK23QSSGRenderTextureFormat15getSizeofFormatEv(
    const QSSGRenderTextureFormat *self) {
  return self->getSizeofFormat();
}

//  qint32 QSSGRenderTextureFormat::getNumberOfComponent() const
extern "C" Q_DECL_EXPORT
qint32 ritual_ZNK23QSSGRenderTextureFormat20getNumberOfComponentEv(
    const QSSGRenderTextureFormat *self) {
  return self->getNumberOfComponent();
}

//  void QSSGRenderTextureFormat::decodeToFloat(void *inPtr, qint32 byteOfs,
//      float *outPtr) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK23QSSGRenderTextureFormat13decodeToFloatEPviPf(
    const QSSGRenderTextureFormat *self,
    void *inPtr,
    qint32 byteOfs,
    float *outPtr) {
  self->decodeToFloat(inPtr, byteOfs, outPtr);
}

//  void QSSGRenderTextureFormat::encodeToPixel(float *inPtr, void *outPtr,
//      qint32 byteOfs) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK23QSSGRenderTextureFormat13encodeToPixelEPfPvi(
    const QSSGRenderTextureFormat *self,
    float *inPtr,
    void *outPtr,
    qint32 byteOfs) {
  self->encodeToPixel(inPtr, outPtr, byteOfs);
}

//  bool QSSGRenderTextureFormat::operator==(const QSSGRenderTextureFormat
//      &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK23QSSGRenderTextureFormateqERKS_(
    const QSSGRenderTextureFormat *self,
    const QSSGRenderTextureFormat *other) {
  return self->operator==(*other);
}

//  bool QSSGRenderTextureFormat::operator!=(const QSSGRenderTextureFormat
//      &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK23QSSGRenderTextureFormatneERKS_(
    const QSSGRenderTextureFormat *self,
    const QSSGRenderTextureFormat *other) {
  return self->operator!=(*other);
}

//  QSSGRenderTextureFormat::~QSSGRenderTextureFormat()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QSSGRenderTextureFormatD1Ev(QSSGRenderTextureFormat *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGRenderTextureFormat::QSSGRenderTextureFormat(const
//      QSSGRenderTextureFormat &other)
extern "C" Q_DECL_EXPORT
QSSGRenderTextureFormat *ritual_ZN23QSSGRenderTextureFormatC1ERKS_(
    const QSSGRenderTextureFormat *other) {
  return new QSSGRenderTextureFormat(*other);
}

//  reads the data member Format QSSGRenderTextureFormat::format
extern "C" Q_DECL_EXPORT
QSSGRenderTextureFormat::Format ritual_get_23QSSGRenderTextureFormat6format(
    QSSGRenderTextureFormat *self) {
  return self->format;
}

//  writes the data member Format QSSGRenderTextureFormat::format
extern "C" Q_DECL_EXPORT
void ritual_set_23QSSGRenderTextureFormat6format(
    QSSGRenderTextureFormat *self,
    QSSGRenderTextureFormat::Format value) {
  self->format = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRenderTextureFormat, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRenderTextureFormat() {
  return new QMetaType(QMetaType::fromType<QSSGRenderTextureFormat>());
}
