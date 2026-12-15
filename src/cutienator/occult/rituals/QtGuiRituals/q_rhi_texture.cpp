//  Written by hand on 2026-12-14, on his order of that day: the rituals
//  of QRhiTexture, an eldritch class. Qt declares it in 'rhi/qrhi.h' and
//  hands out its objects through public functions, as
//  'QSGTexture::rhiTexture()'. The dev tooling writes no ritual file for
//  a class of that folder.
#include <QtGui/rhi/qrhi.h>
#include <QtCore/qsize.h>

//  Format QRhiTexture::format() const
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_texture_format(const QRhiTexture *self) {
  return static_cast<int>(self->format());
}

//  void QRhiTexture::setFormat(Format fmt)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_texture_set_format(QRhiTexture *self, int fmt) {
  self->setFormat(static_cast<QRhiTexture::Format>(fmt));
}

//  QSize QRhiTexture::pixelSize() const
extern "C" Q_DECL_EXPORT
QSize *ritual_cute_rhi_texture_pixel_size(const QRhiTexture *self) {
  return new QSize(self->pixelSize());
}

//  void QRhiTexture::setPixelSize(const QSize &sz)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_texture_set_pixel_size(
    QRhiTexture *self,
    const QSize *sz) {
  self->setPixelSize(*sz);
}

//  int QRhiTexture::depth() const
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_texture_depth(const QRhiTexture *self) {
  return self->depth();
}

//  void QRhiTexture::setDepth(int depth)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_texture_set_depth(QRhiTexture *self, int depth) {
  self->setDepth(depth);
}

//  int QRhiTexture::arraySize() const
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_texture_array_size(const QRhiTexture *self) {
  return self->arraySize();
}

//  void QRhiTexture::setArraySize(int arraySize)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_texture_set_array_size(
    QRhiTexture *self,
    int arraySize) {
  self->setArraySize(arraySize);
}

//  int QRhiTexture::arrayRangeStart() const
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_texture_array_range_start(const QRhiTexture *self) {
  return self->arrayRangeStart();
}

//  int QRhiTexture::arrayRangeLength() const
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_texture_array_range_length(const QRhiTexture *self) {
  return self->arrayRangeLength();
}

//  void QRhiTexture::setArrayRange(int startIndex, int count)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_texture_set_array_range(
    QRhiTexture *self,
    int startIndex,
    int count) {
  self->setArrayRange(startIndex, count);
}

//  Flags QRhiTexture::flags() const
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_texture_flags(const QRhiTexture *self) {
  return static_cast<int>(self->flags().toInt());
}

//  void QRhiTexture::setFlags(Flags f)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_texture_set_flags(QRhiTexture *self, int f) {
  self->setFlags(QRhiTexture::Flags::fromInt(f));
}

//  int QRhiTexture::sampleCount() const
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_texture_sample_count(const QRhiTexture *self) {
  return self->sampleCount();
}

//  void QRhiTexture::setSampleCount(int s)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_texture_set_sample_count(QRhiTexture *self, int s) {
  self->setSampleCount(s);
}

//  bool QRhiTexture::create()
extern "C" Q_DECL_EXPORT
bool ritual_cute_rhi_texture_create(QRhiTexture *self) {
  return self->create();
}

//  void QRhiTexture::setNativeLayout(int layout)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_texture_set_native_layout(
    QRhiTexture *self,
    int layout) {
  self->setNativeLayout(layout);
}

//  NativeTexture QRhiTexture::nativeTexture()
//  Qt gives a struct by value; Python gets a copy of its own.
extern "C" Q_DECL_EXPORT
QRhiTexture::NativeTexture *ritual_cute_rhi_texture_native_texture(
    QRhiTexture *self) {
  return new QRhiTexture::NativeTexture(self->nativeTexture());
}

//  bool QRhiTexture::createFrom(NativeTexture src)
extern "C" Q_DECL_EXPORT
bool ritual_cute_rhi_texture_create_from(
    QRhiTexture *self,
    const QRhiTexture::NativeTexture *src) {
  return self->createFrom(*src);
}

//  ViewFormat QRhiTexture::readViewFormat() const
extern "C" Q_DECL_EXPORT
QRhiTexture::ViewFormat *ritual_cute_rhi_texture_read_view_format(
    const QRhiTexture *self) {
  return new QRhiTexture::ViewFormat(self->readViewFormat());
}

//  void QRhiTexture::setReadViewFormat(const ViewFormat &fmt)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_texture_set_read_view_format(
    QRhiTexture *self,
    const QRhiTexture::ViewFormat *fmt) {
  self->setReadViewFormat(*fmt);
}

//  ViewFormat QRhiTexture::writeViewFormat() const
extern "C" Q_DECL_EXPORT
QRhiTexture::ViewFormat *ritual_cute_rhi_texture_write_view_format(
    const QRhiTexture *self) {
  return new QRhiTexture::ViewFormat(self->writeViewFormat());
}

//  void QRhiTexture::setWriteViewFormat(const ViewFormat &fmt)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_texture_set_write_view_format(
    QRhiTexture *self,
    const QRhiTexture::ViewFormat *fmt) {
  self->setWriteViewFormat(*fmt);
}
