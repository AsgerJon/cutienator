//  Written by hand on 2026-12-15, on his order of 2026-12-14: the rituals of
//  QRhiTexture::ViewFormat, a struct Qt writes inside QRhiTexture: the
//  format a texture is read in, or written in, where that is to differ from
//  the format the texture has, and whether it is taken as sRGB. Qt declares
//  it in 'rhi/qrhi.h' and gives and takes its objects in
//  'QRhiTexture::readViewFormat', 'setReadViewFormat', 'writeViewFormat' and
//  'setWriteViewFormat'. It has data members alone, each read and written by
//  rituals of its own. The dev tooling writes no ritual file for a class of
//  that folder.
#include <QtGui/rhi/qrhi.h>

//  QRhiTexture::ViewFormat::ViewFormat(), which the compiler writes; made
//      with '()', so every data member is zero
extern "C" Q_DECL_EXPORT
QRhiTexture::ViewFormat *ritual_cute_rhi_view_format_new() {
  return new QRhiTexture::ViewFormat();
}

//  QRhiTexture::ViewFormat::ViewFormat(const QRhiTexture::ViewFormat
//      &other), which the compiler writes
extern "C" Q_DECL_EXPORT
QRhiTexture::ViewFormat *ritual_cute_rhi_view_format_copy(
    const QRhiTexture::ViewFormat *other) {
  return new QRhiTexture::ViewFormat(*other);
}

//  QRhiTexture::ViewFormat::~ViewFormat(), which the compiler writes
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_view_format_drop(QRhiTexture::ViewFormat *self) {
  delete self;
}

//  reads the data member QRhiTexture::Format QRhiTexture::ViewFormat::format
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_view_format_format(const QRhiTexture::ViewFormat *self) {
  return static_cast<int>(self->format);
}

//  writes the data member QRhiTexture::Format
//      QRhiTexture::ViewFormat::format
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_view_format_set_format(
    QRhiTexture::ViewFormat *self,
    int value) {
  self->format = static_cast<QRhiTexture::Format>(value);
}

//  reads the data member bool QRhiTexture::ViewFormat::srgb
extern "C" Q_DECL_EXPORT
bool ritual_cute_rhi_view_format_srgb(const QRhiTexture::ViewFormat *self) {
  return self->srgb;
}

//  writes the data member bool QRhiTexture::ViewFormat::srgb
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_view_format_set_srgb(
    QRhiTexture::ViewFormat *self,
    bool value) {
  self->srgb = value;
}
