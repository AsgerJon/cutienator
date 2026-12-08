//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/rhi/qrhi.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/rhi/qrhi.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QRhiTexture::ViewFormat::~ViewFormat()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QRhiTexture10ViewFormatD1Ev(QRhiTexture::ViewFormat *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QRhiTexture::ViewFormat::ViewFormat()
extern "C" Q_DECL_EXPORT
QRhiTexture::ViewFormat *ritual_ZN11QRhiTexture10ViewFormatC1Ev() {
  return new QRhiTexture::ViewFormat();
}

//  QRhiTexture::ViewFormat::ViewFormat(const QRhiTexture::ViewFormat &other)
extern "C" Q_DECL_EXPORT
QRhiTexture::ViewFormat *ritual_ZN11QRhiTexture10ViewFormatC1ERKS0_(
    const QRhiTexture::ViewFormat *other) {
  return new QRhiTexture::ViewFormat(*other);
}

//  reads the data member QRhiTexture::Format QRhiTexture::ViewFormat::format
extern "C" Q_DECL_EXPORT
QRhiTexture::Format ritual_get_11QRhiTexture10ViewFormat6format(
    QRhiTexture::ViewFormat *self) {
  return self->format;
}

//  writes the data member QRhiTexture::Format
//      QRhiTexture::ViewFormat::format
extern "C" Q_DECL_EXPORT
void ritual_set_11QRhiTexture10ViewFormat6format(
    QRhiTexture::ViewFormat *self,
    QRhiTexture::Format value) {
  self->format = value;
}

//  reads the data member bool QRhiTexture::ViewFormat::srgb
extern "C" Q_DECL_EXPORT
bool ritual_get_11QRhiTexture10ViewFormat4srgb(
    QRhiTexture::ViewFormat *self) {
  return self->srgb;
}

//  writes the data member bool QRhiTexture::ViewFormat::srgb
extern "C" Q_DECL_EXPORT
void ritual_set_11QRhiTexture10ViewFormat4srgb(
    QRhiTexture::ViewFormat *self,
    bool value) {
  self->srgb = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRhiTexture::ViewFormat, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiTexture_ViewFormat() {
  return new QMetaType(QMetaType::fromType<QRhiTexture::ViewFormat>());
}
