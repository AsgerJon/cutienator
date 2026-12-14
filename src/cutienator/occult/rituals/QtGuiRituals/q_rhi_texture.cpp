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
