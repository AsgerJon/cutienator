//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgcompressedtexture_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgcompressedtexture_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSGCompressedTexture::FormatInfo::~FormatInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QSGCompressedTexture10FormatInfoD1Ev(
    QSGCompressedTexture::FormatInfo *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSGCompressedTexture::FormatInfo::FormatInfo()
extern "C" Q_DECL_EXPORT
QSGCompressedTexture::FormatInfo *ritual_ZN20QSGCompressedTexture10FormatInfoC1Ev() {
  return new QSGCompressedTexture::FormatInfo();
}

//  QSGCompressedTexture::FormatInfo::FormatInfo(const
//      QSGCompressedTexture::FormatInfo &other)
extern "C" Q_DECL_EXPORT
QSGCompressedTexture::FormatInfo *ritual_ZN20QSGCompressedTexture10FormatInfoC1ERKS0_(
    const QSGCompressedTexture::FormatInfo *other) {
  return new QSGCompressedTexture::FormatInfo(*other);
}

//  reads the data member QRhiTexture::Format
//      QSGCompressedTexture::FormatInfo::rhiFormat
extern "C" Q_DECL_EXPORT
QRhiTexture::Format ritual_get_20QSGCompressedTexture10FormatInfo9rhiFormat(
    QSGCompressedTexture::FormatInfo *self) {
  return self->rhiFormat;
}

//  writes the data member QRhiTexture::Format
//      QSGCompressedTexture::FormatInfo::rhiFormat
extern "C" Q_DECL_EXPORT
void ritual_set_20QSGCompressedTexture10FormatInfo9rhiFormat(
    QSGCompressedTexture::FormatInfo *self,
    QRhiTexture::Format value) {
  self->rhiFormat = value;
}

//  reads the data member bool QSGCompressedTexture::FormatInfo::isSRGB
extern "C" Q_DECL_EXPORT
bool ritual_get_20QSGCompressedTexture10FormatInfo6isSRGB(
    QSGCompressedTexture::FormatInfo *self) {
  return self->isSRGB;
}

//  writes the data member bool QSGCompressedTexture::FormatInfo::isSRGB
extern "C" Q_DECL_EXPORT
void ritual_set_20QSGCompressedTexture10FormatInfo6isSRGB(
    QSGCompressedTexture::FormatInfo *self,
    bool value) {
  self->isSRGB = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGCompressedTexture::FormatInfo, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGCompressedTexture_FormatInfo() {
  return new QMetaType(QMetaType::fromType<QSGCompressedTexture::FormatInfo>());
}
