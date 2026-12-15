//  Written by hand on 2026-12-15, on his order of 2026-12-14: the rituals of
//  QPlatformPixmap, an eldritch class: what Qt's platform has behind a
//  QPixmap. Qt declares it in 'qpa/qplatformpixmap.h' and hands out its
//  objects through its public 'QPixmap::handle()'. The dev tooling writes no
//  ritual file for a class of that folder.
#include <QtGui/qpa/qplatformpixmap.h>
#include <QtCore/qcoreapplication.h>
#include <QtCore/qrect.h>
#include <QtCore/qshareddata.h>
#include <QtCore/qstring.h>
#include <QtGui/qbitmap.h>
#include <QtGui/qcolor.h>
#include <QtGui/qguiapplication.h>
#include <QtGui/qimage.h>
#include <QtGui/qimagereader.h>
#include <QtGui/qpaintengine.h>
#include <QtGui/qtransform.h>

//  A pointer that counts: the QPlatformPixmap behind it stays as long as one
//  of them does, those inside a QPixmap among them. Python holds one for
//  each cute object.
typedef QExplicitlySharedDataPointer<QPlatformPixmap> DataPtr;

//  the QPlatformPixmap a counted pointer points at
extern "C" Q_DECL_EXPORT
QPlatformPixmap *ritual_get_QPlatformPixmap__esdp_QPlatformPixmap(
    const DataPtr *held) {
  return held->data();
}

//  a counted pointer made for Python, removed: the QPlatformPixmap goes with
//      the last one
extern "C" Q_DECL_EXPORT
void ritual_drop_QPlatformPixmap__esdp_QPlatformPixmap(DataPtr *held) {
  delete held;
}

//  QPlatformPixmap *QPlatformPixmap::create(int w, int h, PixelType type)
//  Nothing is made before there is a QGuiApplication, as Qt ends the program
//  then. What Qt gives is counted by nobody yet.
extern "C" Q_DECL_EXPORT
DataPtr *ritual_cute_platform_pixmap_create(int w, int h, int type) {
  if (!qobject_cast<QGuiApplication *>(QCoreApplication::instance()))
    return nullptr;
  return new DataPtr(QPlatformPixmap::create(
      w, h, static_cast<QPlatformPixmap::PixelType>(type)));
}

//  QPlatformPixmap *QPlatformPixmap::createCompatiblePlatformPixmap() const
extern "C" Q_DECL_EXPORT
DataPtr *ritual_cute_platform_pixmap_create_compatible(
    const QPlatformPixmap *self) {
  if (!qobject_cast<QGuiApplication *>(QCoreApplication::instance()))
    return nullptr;
  return new DataPtr(self->createCompatiblePlatformPixmap());
}

//  bool QPaintDevice::paintingActive() const, of the QImage inside
extern "C" Q_DECL_EXPORT
bool ritual_cute_platform_pixmap_is_painted(QPlatformPixmap *self) {
  const QImage *image = self->buffer();
  return image && image->paintingActive();
}

//  void QPlatformPixmap::resize(int width, int height)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_pixmap_resize(
    QPlatformPixmap *self,
    int width,
    int height) {
  self->resize(width, height);
}

//  void QPlatformPixmap::fromImage(const QImage &image,
//      Qt::ImageConversionFlags flags)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_pixmap_from_image(
    QPlatformPixmap *self,
    const QImage *image,
    int flags) {
  self->fromImage(*image, Qt::ImageConversionFlags::fromInt(flags));
}

//  void QPlatformPixmap::fromImageInPlace(QImage &image,
//      Qt::ImageConversionFlags flags)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_pixmap_from_image_in_place(
    QPlatformPixmap *self,
    QImage *image,
    int flags) {
  self->fromImageInPlace(*image, Qt::ImageConversionFlags::fromInt(flags));
}

//  void QPlatformPixmap::fromImageReader(QImageReader *imageReader,
//      Qt::ImageConversionFlags flags)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_pixmap_from_image_reader(
    QPlatformPixmap *self,
    QImageReader *imageReader,
    int flags) {
  self->fromImageReader(
      imageReader, Qt::ImageConversionFlags::fromInt(flags));
}

//  bool QPlatformPixmap::fromFile(const QString &filename, const char
//      *format, Qt::ImageConversionFlags flags)
extern "C" Q_DECL_EXPORT
bool ritual_cute_platform_pixmap_from_file(
    QPlatformPixmap *self,
    const QString *filename,
    const char *format,
    int flags) {
  return self->fromFile(
      *filename, format, Qt::ImageConversionFlags::fromInt(flags));
}

//  bool QPlatformPixmap::fromData(const uchar *buffer, uint len, const char
//      *format, Qt::ImageConversionFlags flags)
extern "C" Q_DECL_EXPORT
bool ritual_cute_platform_pixmap_from_data(
    QPlatformPixmap *self,
    const uchar *buffer,
    unsigned int len,
    const char *format,
    int flags) {
  return self->fromData(
      buffer, len, format, Qt::ImageConversionFlags::fromInt(flags));
}

//  void QPlatformPixmap::copy(const QPlatformPixmap *data, const QRect
//      &rect)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_pixmap_copy(
    QPlatformPixmap *self,
    const QPlatformPixmap *data,
    const QRect *rect) {
  self->copy(data, *rect);
}

//  bool QPlatformPixmap::scroll(int dx, int dy, const QRect &rect)
//  Qt moves the pixels where they lie, those of every QImage sharing them
//  too, as one 'toImage()' gave: the QImage inside gets pixels of its own
//  first, as 'QPixmap::scroll' sees to.
extern "C" Q_DECL_EXPORT
bool ritual_cute_platform_pixmap_scroll(
    QPlatformPixmap *self,
    int dx,
    int dy,
    const QRect *rect) {
  if (QImage *image = self->buffer())
    image->detach();
  return self->scroll(dx, dy, *rect);
}

//  int QPlatformPixmap::metric(QPaintDevice::PaintDeviceMetric metric) const
extern "C" Q_DECL_EXPORT
int ritual_cute_platform_pixmap_metric(
    const QPlatformPixmap *self,
    int metric) {
  return self->metric(
      static_cast<QPaintDevice::PaintDeviceMetric>(metric));
}

//  void QPlatformPixmap::fill(const QColor &color)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_pixmap_fill(
    QPlatformPixmap *self,
    const QColor *color) {
  self->fill(*color);
}

//  QBitmap QPlatformPixmap::mask() const
extern "C" Q_DECL_EXPORT
QBitmap *ritual_cute_platform_pixmap_mask(const QPlatformPixmap *self) {
  return new QBitmap(self->mask());
}

//  void QPlatformPixmap::setMask(const QBitmap &mask)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_pixmap_set_mask(
    QPlatformPixmap *self,
    const QBitmap *mask) {
  self->setMask(*mask);
}

//  bool QPlatformPixmap::hasAlphaChannel() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_platform_pixmap_has_alpha_channel(
    const QPlatformPixmap *self) {
  return self->hasAlphaChannel();
}

//  QPixmap QPlatformPixmap::transformed(const QTransform &matrix,
//      Qt::TransformationMode mode) const
extern "C" Q_DECL_EXPORT
QPixmap *ritual_cute_platform_pixmap_transformed(
    const QPlatformPixmap *self,
    const QTransform *matrix,
    int mode) {
  return new QPixmap(self->transformed(
      *matrix, static_cast<Qt::TransformationMode>(mode)));
}

//  QImage QPlatformPixmap::toImage() const
extern "C" Q_DECL_EXPORT
QImage *ritual_cute_platform_pixmap_to_image(const QPlatformPixmap *self) {
  return new QImage(self->toImage());
}

//  QImage QPlatformPixmap::toImage(const QRect &rect) const
//  What Qt gives may read the memory of the pixmap, which goes with it and
//  with the next 'resize': the copy has pixels of its own.
extern "C" Q_DECL_EXPORT
QImage *ritual_cute_platform_pixmap_to_image_of_rect(
    const QPlatformPixmap *self,
    const QRect *rect) {
  return new QImage(self->toImage(*rect).copy());
}

//  QPaintEngine *QPlatformPixmap::paintEngine() const
extern "C" Q_DECL_EXPORT
QPaintEngine *ritual_cute_platform_pixmap_paint_engine(
    const QPlatformPixmap *self) {
  return self->paintEngine();
}

//  int QPlatformPixmap::serialNumber() const
extern "C" Q_DECL_EXPORT
int ritual_cute_platform_pixmap_serial_number(const QPlatformPixmap *self) {
  return self->serialNumber();
}

//  PixelType QPlatformPixmap::pixelType() const
extern "C" Q_DECL_EXPORT
int ritual_cute_platform_pixmap_pixel_type(const QPlatformPixmap *self) {
  return static_cast<int>(self->pixelType());
}

//  ClassId QPlatformPixmap::classId() const
extern "C" Q_DECL_EXPORT
int ritual_cute_platform_pixmap_class_id(const QPlatformPixmap *self) {
  return static_cast<int>(self->classId());
}

//  qreal QPlatformPixmap::devicePixelRatio() const
extern "C" Q_DECL_EXPORT
double ritual_cute_platform_pixmap_device_pixel_ratio(
    const QPlatformPixmap *self) {
  return self->devicePixelRatio();
}

//  void QPlatformPixmap::setDevicePixelRatio(qreal scaleFactor)
extern "C" Q_DECL_EXPORT
void ritual_cute_platform_pixmap_set_device_pixel_ratio(
    QPlatformPixmap *self,
    double scaleFactor) {
  self->setDevicePixelRatio(scaleFactor);
}

//  QImage *QPlatformPixmap::buffer()
extern "C" Q_DECL_EXPORT
QImage *ritual_cute_platform_pixmap_buffer(QPlatformPixmap *self) {
  return self->buffer();
}

//  int QPlatformPixmap::width() const
extern "C" Q_DECL_EXPORT
int ritual_cute_platform_pixmap_width(const QPlatformPixmap *self) {
  return self->width();
}

//  int QPlatformPixmap::height() const
extern "C" Q_DECL_EXPORT
int ritual_cute_platform_pixmap_height(const QPlatformPixmap *self) {
  return self->height();
}

//  int QPlatformPixmap::colorCount() const
extern "C" Q_DECL_EXPORT
int ritual_cute_platform_pixmap_color_count(const QPlatformPixmap *self) {
  return self->colorCount();
}

//  int QPlatformPixmap::depth() const
extern "C" Q_DECL_EXPORT
int ritual_cute_platform_pixmap_depth(const QPlatformPixmap *self) {
  return self->depth();
}

//  bool QPlatformPixmap::isNull() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_platform_pixmap_is_null(const QPlatformPixmap *self) {
  return self->isNull();
}

//  qint64 QPlatformPixmap::cacheKey() const
extern "C" Q_DECL_EXPORT
long long ritual_cute_platform_pixmap_cache_key(
    const QPlatformPixmap *self) {
  return self->cacheKey();
}
