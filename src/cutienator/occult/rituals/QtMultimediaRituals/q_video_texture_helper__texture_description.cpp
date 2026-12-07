//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/private/qvideotexturehelper_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qvideotexturehelper_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qsize.h>

//  QRhiTexture::Format
//      QVideoTextureHelper::TextureDescription::rhiTextureFormat(int plane,
//      QRhi *rhi, FallbackPolicy policy) const
extern "C" Q_DECL_EXPORT
QRhiTexture::Format ritual_ZNK19QVideoTextureHelper18TextureDescription16rhiTextureFormatEiP4QRhiNS0_14FallbackPolicyE(
    const QVideoTextureHelper::TextureDescription *self,
    int plane,
    QRhi *rhi,
    QVideoTextureHelper::TextureDescription::FallbackPolicy policy) {
  return self->rhiTextureFormat(plane, rhi, policy);
}

//  int QVideoTextureHelper::TextureDescription::strideForWidth(int width)
//      const
extern "C" Q_DECL_EXPORT
int ritual_ZNK19QVideoTextureHelper18TextureDescription14strideForWidthEi(
    const QVideoTextureHelper::TextureDescription *self,
    int width) {
  return self->strideForWidth(width);
}

//  int QVideoTextureHelper::TextureDescription::bytesForSize(QSize s) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK19QVideoTextureHelper18TextureDescription12bytesForSizeE5QSize(
    const QVideoTextureHelper::TextureDescription *self,
    const QSize *s) {
  return self->bytesForSize(*s);
}

//  int QVideoTextureHelper::TextureDescription::widthForPlane(int width, int
//      plane) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK19QVideoTextureHelper18TextureDescription13widthForPlaneEii(
    const QVideoTextureHelper::TextureDescription *self,
    int width,
    int plane) {
  return self->widthForPlane(width, plane);
}

//  int QVideoTextureHelper::TextureDescription::heightForPlane(int height,
//      int plane) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK19QVideoTextureHelper18TextureDescription14heightForPlaneEii(
    const QVideoTextureHelper::TextureDescription *self,
    int height,
    int plane) {
  return self->heightForPlane(height, plane);
}

//  SizeScale QVideoTextureHelper::TextureDescription::rhiSizeScale(int
//      plane, QRhi *rhi) const
extern "C" Q_DECL_EXPORT
QVideoTextureHelper::TextureDescription::SizeScale *ritual_ZNK19QVideoTextureHelper18TextureDescription12rhiSizeScaleEiP4QRhi(
    const QVideoTextureHelper::TextureDescription *self,
    int plane,
    QRhi *rhi) {
  return new QVideoTextureHelper::TextureDescription::SizeScale(
      self->rhiSizeScale(
          plane,
          rhi));
}

//  QSize QVideoTextureHelper::TextureDescription::rhiPlaneSize(QSize
//      frameSize, int plane, QRhi *rhi) const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK19QVideoTextureHelper18TextureDescription12rhiPlaneSizeE5QSizeiP4QRhi(
    const QVideoTextureHelper::TextureDescription *self,
    const QSize *frameSize,
    int plane,
    QRhi *rhi) {
  return new QSize(self->rhiPlaneSize(*frameSize, plane, rhi));
}

//  bool
//      QVideoTextureHelper::TextureDescription::hasTextureFormat(TextureForm
//      at format) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QVideoTextureHelper18TextureDescription16hasTextureFormatENS0_13TextureFormatE(
    const QVideoTextureHelper::TextureDescription *self,
    QVideoTextureHelper::TextureDescription::TextureFormat format) {
  return self->hasTextureFormat(format);
}

//  QVideoTextureHelper::TextureDescription::~TextureDescription()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QVideoTextureHelper18TextureDescriptionD1Ev(
    QVideoTextureHelper::TextureDescription *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QVideoTextureHelper::TextureDescription::TextureDescription()
extern "C" Q_DECL_EXPORT
QVideoTextureHelper::TextureDescription *ritual_ZN19QVideoTextureHelper18TextureDescriptionC1Ev() {
  return new QVideoTextureHelper::TextureDescription();
}

//  QVideoTextureHelper::TextureDescription::TextureDescription(const
//      QVideoTextureHelper::TextureDescription &other)
extern "C" Q_DECL_EXPORT
QVideoTextureHelper::TextureDescription *ritual_ZN19QVideoTextureHelper18TextureDescriptionC1ERKS0_(
    const QVideoTextureHelper::TextureDescription *other) {
  return new QVideoTextureHelper::TextureDescription(*other);
}

//  reads the data member int
//      QVideoTextureHelper::TextureDescription::nplanes
extern "C" Q_DECL_EXPORT
int ritual_get_19QVideoTextureHelper18TextureDescription7nplanes(
    QVideoTextureHelper::TextureDescription *self) {
  return self->nplanes;
}

//  writes the data member int
//      QVideoTextureHelper::TextureDescription::nplanes
extern "C" Q_DECL_EXPORT
void ritual_set_19QVideoTextureHelper18TextureDescription7nplanes(
    QVideoTextureHelper::TextureDescription *self,
    int value) {
  self->nplanes = value;
}

//  reads the data member int
//      QVideoTextureHelper::TextureDescription::strideFactor
extern "C" Q_DECL_EXPORT
int ritual_get_19QVideoTextureHelper18TextureDescription12strideFactor(
    QVideoTextureHelper::TextureDescription *self) {
  return self->strideFactor;
}

//  writes the data member int
//      QVideoTextureHelper::TextureDescription::strideFactor
extern "C" Q_DECL_EXPORT
void ritual_set_19QVideoTextureHelper18TextureDescription12strideFactor(
    QVideoTextureHelper::TextureDescription *self,
    int value) {
  self->strideFactor = value;
}

//  reads the data member BytesRequired
//      QVideoTextureHelper::TextureDescription::bytesRequired
extern "C" Q_DECL_EXPORT
void *ritual_get_19QVideoTextureHelper18TextureDescription13bytesRequired(
    QVideoTextureHelper::TextureDescription *self) {
  return reinterpret_cast<void *>(self->bytesRequired);
}

//  writes the data member BytesRequired
//      QVideoTextureHelper::TextureDescription::bytesRequired
extern "C" Q_DECL_EXPORT
void ritual_set_19QVideoTextureHelper18TextureDescription13bytesRequired(
    QVideoTextureHelper::TextureDescription *self,
    void *value) {
  self->bytesRequired = reinterpret_cast<QVideoTextureHelper::TextureDescription::BytesRequired>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QVideoTextureHelper::TextureDescription, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QVideoTextureHelper_TextureDescription() {
  return new QMetaType(QMetaType::fromType<QVideoTextureHelper::TextureDescription>());
}
