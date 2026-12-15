//  Written by hand on 2026-12-15, on his order of 2026-12-14: the rituals of
//  QRhiTexture::NativeTexture, a struct Qt writes inside QRhiTexture: what a
//  texture is to the graphics API under Qt's rendering layer, as a number
//  that API knows it by, and the layout (or state) the texture is in there.
//  Qt declares it in 'rhi/qrhi.h', gives its objects in
//  'QRhiTexture::nativeTexture' and takes them in 'QRhiTexture::createFrom'.
//  It has data members alone, each read and written by rituals of its own.
//  The dev tooling writes no ritual file for a class of that folder.
#include <QtGui/rhi/qrhi.h>

//  QRhiTexture::NativeTexture::NativeTexture(), which the compiler writes;
//      made with '()', so every data member is zero
extern "C" Q_DECL_EXPORT
QRhiTexture::NativeTexture *ritual_cute_rhi_native_texture_new() {
  return new QRhiTexture::NativeTexture();
}

//  QRhiTexture::NativeTexture::NativeTexture(const
//      QRhiTexture::NativeTexture &other), which the compiler writes
extern "C" Q_DECL_EXPORT
QRhiTexture::NativeTexture *ritual_cute_rhi_native_texture_copy(
    const QRhiTexture::NativeTexture *other) {
  return new QRhiTexture::NativeTexture(*other);
}

//  QRhiTexture::NativeTexture::~NativeTexture(), which the compiler writes
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_native_texture_drop(QRhiTexture::NativeTexture *self) {
  delete self;
}

//  reads the data member quint64 QRhiTexture::NativeTexture::object
extern "C" Q_DECL_EXPORT
quint64 ritual_cute_rhi_native_texture_object(
    const QRhiTexture::NativeTexture *self) {
  return self->object;
}

//  writes the data member quint64 QRhiTexture::NativeTexture::object
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_native_texture_set_object(
    QRhiTexture::NativeTexture *self,
    quint64 value) {
  self->object = value;
}

//  reads the data member int QRhiTexture::NativeTexture::layout
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_native_texture_layout(
    const QRhiTexture::NativeTexture *self) {
  return self->layout;
}

//  writes the data member int QRhiTexture::NativeTexture::layout
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_native_texture_set_layout(
    QRhiTexture::NativeTexture *self,
    int value) {
  self->layout = value;
}
