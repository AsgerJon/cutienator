//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/qpa/qplatformpixmap.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpa/qplatformpixmap.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qimage.h>
#include <QtCore/qstring.h>
#include <QtCore/qrect.h>
#include <QtGui/qcolor.h>
#include <QtGui/qbitmap.h>
#include <QtGui/qtransform.h>
#include <QtGui/qpixmap.h>
#include <cstring>

//  A QPlatformPixmap that Python can take functions over in. Every QPlatformPixmap
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQPlatformPixmapCall0)(const void *, int *);
typedef void (*CuteQPlatformPixmapCall1)(const void *, int, int, int *);
typedef void (*CuteQPlatformPixmapCall2)(const void *, const QImage *, int, int *);
typedef void (*CuteQPlatformPixmapCall3)(const void *, QImage *, int, int *);
typedef void (*CuteQPlatformPixmapCall4)(const void *, QImageReader *, int, int *);
typedef bool (*CuteQPlatformPixmapCall5)(const void *, const QString *, const char *, int, int *);
typedef bool (*CuteQPlatformPixmapCall6)(const void *, const uchar *, uint, const char *, int, int *);
typedef void (*CuteQPlatformPixmapCall7)(const void *, const QPlatformPixmap *, const QRect *, int *);
typedef bool (*CuteQPlatformPixmapCall8)(const void *, int, int, const QRect *, int *);
typedef int (*CuteQPlatformPixmapCall9)(const void *, int, int *);
typedef void (*CuteQPlatformPixmapCall10)(const void *, const QColor *, int *);
typedef const QBitmap * (*CuteQPlatformPixmapCall11)(const void *, int *);
typedef void (*CuteQPlatformPixmapCall12)(const void *, const QBitmap *, int *);
typedef bool (*CuteQPlatformPixmapCall13)(const void *, int *);
typedef const QPixmap * (*CuteQPlatformPixmapCall14)(const void *, const QTransform *, int, int *);
typedef const QImage * (*CuteQPlatformPixmapCall15)(const void *, int *);
typedef const QImage * (*CuteQPlatformPixmapCall16)(const void *, const QRect *, int *);
typedef void * (*CuteQPlatformPixmapCall17)(const void *, int *);
typedef qreal (*CuteQPlatformPixmapCall18)(const void *, int *);
typedef void (*CuteQPlatformPixmapCall19)(const void *, qreal, int *);
typedef void * (*CuteQPlatformPixmapCall20)(const void *, int *);
class CuteQPlatformPixmap : public QPlatformPixmap {
public:
  using QPlatformPixmap::QPlatformPixmap;
  void *taken[21] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK15QPlatformPixmap30createCompatiblePlatformPixmapEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QPlatformPixmap6resizeEii")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QPlatformPixmap9fromImageERK6QImage6QFlagsIN2Qt19ImageConversionFlagEE")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QPlatformPixmap16fromImageInPlaceER6QImage6QFlagsIN2Qt19ImageConversionFlagEE")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QPlatformPixmap15fromImageReaderEP12QImageReader6QFlagsIN2Qt19ImageConversionFlagEE")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QPlatformPixmap8fromFileERK7QStringPKc6QFlagsIN2Qt19ImageConversionFlagEE")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QPlatformPixmap8fromDataEPKhjPKc6QFlagsIN2Qt19ImageConversionFlagEE")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QPlatformPixmap4copyEPKS_RK5QRect")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QPlatformPixmap6scrollEiiRK5QRect")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK15QPlatformPixmap6metricEN12QPaintDevice17PaintDeviceMetricE")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QPlatformPixmap4fillERK6QColor")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK15QPlatformPixmap4maskEv")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QPlatformPixmap7setMaskERK7QBitmap")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK15QPlatformPixmap15hasAlphaChannelEv")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK15QPlatformPixmap11transformedERK10QTransformN2Qt18TransformationModeE")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK15QPlatformPixmap7toImageEv")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK15QPlatformPixmap7toImageERK5QRect")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK15QPlatformPixmap11paintEngineEv")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK15QPlatformPixmap16devicePixelRatioEv")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QPlatformPixmap19setDevicePixelRatioEd")) {
      taken[19] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QPlatformPixmap6bufferEv")) {
      taken[20] = call;
      return true;
    }
    return false;
  }

  //  QPlatformPixmap *QPlatformPixmap::createCompatiblePlatformPixmap()
  //      const
  QPlatformPixmap *createCompatiblePlatformPixmap() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQPlatformPixmapCall0 cuteCall = reinterpret_cast<CuteQPlatformPixmapCall0>(taken[0]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPlatformPixmap *>(cuteGiven);
    }
    return QPlatformPixmap::createCompatiblePlatformPixmap();
  }

  //  void QPlatformPixmap::resize(int width, int height)
  void resize(int width, int height) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQPlatformPixmapCall1 cuteCall = reinterpret_cast<CuteQPlatformPixmapCall1>(taken[1]);
      cuteCall(this, width, height, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QPlatformPixmap::fromImage(const QImage &image,
  //      Qt::ImageConversionFlags flags)
  void fromImage(
      const QImage &image,
      Qt::ImageConversionFlags flags) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQPlatformPixmapCall2 cuteCall = reinterpret_cast<CuteQPlatformPixmapCall2>(taken[2]);
      cuteCall(this, &image, static_cast<int>(flags.toInt()), &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QPlatformPixmap::fromImageInPlace(QImage &image,
  //      Qt::ImageConversionFlags flags)
  void fromImageInPlace(
      QImage &image,
      Qt::ImageConversionFlags flags) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQPlatformPixmapCall3 cuteCall = reinterpret_cast<CuteQPlatformPixmapCall3>(taken[3]);
      cuteCall(this, &image, static_cast<int>(flags.toInt()), &cuteHandled);
      if (cuteHandled) return;
    }
    QPlatformPixmap::fromImageInPlace(image, flags);
  }

  //  void QPlatformPixmap::fromImageReader(QImageReader *imageReader,
  //      Qt::ImageConversionFlags flags)
  void fromImageReader(
      QImageReader *imageReader,
      Qt::ImageConversionFlags flags) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQPlatformPixmapCall4 cuteCall = reinterpret_cast<CuteQPlatformPixmapCall4>(taken[4]);
      cuteCall(this, imageReader, static_cast<int>(flags.toInt()), &cuteHandled);
      if (cuteHandled) return;
    }
    QPlatformPixmap::fromImageReader(imageReader, flags);
  }

  //  bool QPlatformPixmap::fromFile(const QString &filename, const char
  //      *format, Qt::ImageConversionFlags flags)
  bool fromFile(
      const QString &filename,
      const char *format,
      Qt::ImageConversionFlags flags) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQPlatformPixmapCall5 cuteCall = reinterpret_cast<CuteQPlatformPixmapCall5>(taken[5]);
      bool cuteGiven = cuteCall(this, &filename, format, static_cast<int>(flags.toInt()), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QPlatformPixmap::fromFile(filename, format, flags);
  }

  //  bool QPlatformPixmap::fromData(const uchar *buffer, uint len, const
  //      char *format, Qt::ImageConversionFlags flags)
  bool fromData(
      const uchar *buffer,
      uint len,
      const char *format,
      Qt::ImageConversionFlags flags) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQPlatformPixmapCall6 cuteCall = reinterpret_cast<CuteQPlatformPixmapCall6>(taken[6]);
      bool cuteGiven = cuteCall(this, buffer, len, format, static_cast<int>(flags.toInt()), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QPlatformPixmap::fromData(buffer, len, format, flags);
  }

  //  void QPlatformPixmap::copy(const QPlatformPixmap *data, const QRect
  //      &rect)
  void copy(const QPlatformPixmap *data, const QRect &rect) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQPlatformPixmapCall7 cuteCall = reinterpret_cast<CuteQPlatformPixmapCall7>(taken[7]);
      cuteCall(this, data, &rect, &cuteHandled);
      if (cuteHandled) return;
    }
    QPlatformPixmap::copy(data, rect);
  }

  //  bool QPlatformPixmap::scroll(int dx, int dy, const QRect &rect)
  bool scroll(int dx, int dy, const QRect &rect) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQPlatformPixmapCall8 cuteCall = reinterpret_cast<CuteQPlatformPixmapCall8>(taken[8]);
      bool cuteGiven = cuteCall(this, dx, dy, &rect, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QPlatformPixmap::scroll(dx, dy, rect);
  }

  //  int QPlatformPixmap::metric(QPaintDevice::PaintDeviceMetric metric)
  //      const
  int metric(QPaintDevice::PaintDeviceMetric metric) const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQPlatformPixmapCall9 cuteCall = reinterpret_cast<CuteQPlatformPixmapCall9>(taken[9]);
      int cuteGiven = cuteCall(this, static_cast<int>(metric), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return int();
  }

  //  void QPlatformPixmap::fill(const QColor &color)
  void fill(const QColor &color) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQPlatformPixmapCall10 cuteCall = reinterpret_cast<CuteQPlatformPixmapCall10>(taken[10]);
      cuteCall(this, &color, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  QBitmap QPlatformPixmap::mask() const
  QBitmap mask() const override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQPlatformPixmapCall11 cuteCall = reinterpret_cast<CuteQPlatformPixmapCall11>(taken[11]);
      const QBitmap * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QPlatformPixmap::mask();
  }

  //  void QPlatformPixmap::setMask(const QBitmap &mask)
  void setMask(const QBitmap &mask) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQPlatformPixmapCall12 cuteCall = reinterpret_cast<CuteQPlatformPixmapCall12>(taken[12]);
      cuteCall(this, &mask, &cuteHandled);
      if (cuteHandled) return;
    }
    QPlatformPixmap::setMask(mask);
  }

  //  bool QPlatformPixmap::hasAlphaChannel() const
  bool hasAlphaChannel() const override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQPlatformPixmapCall13 cuteCall = reinterpret_cast<CuteQPlatformPixmapCall13>(taken[13]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  QPixmap QPlatformPixmap::transformed(const QTransform &matrix,
  //      Qt::TransformationMode mode) const
  QPixmap transformed(
      const QTransform &matrix,
      Qt::TransformationMode mode) const override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQPlatformPixmapCall14 cuteCall = reinterpret_cast<CuteQPlatformPixmapCall14>(taken[14]);
      const QPixmap * cuteGiven = cuteCall(this, &matrix, static_cast<int>(mode), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QPlatformPixmap::transformed(matrix, mode);
  }

  //  QImage QPlatformPixmap::toImage() const
  QImage toImage() const override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQPlatformPixmapCall15 cuteCall = reinterpret_cast<CuteQPlatformPixmapCall15>(taken[15]);
      const QImage * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QImage();
  }

  //  QImage QPlatformPixmap::toImage(const QRect &rect) const
  QImage toImage(const QRect &rect) const override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQPlatformPixmapCall16 cuteCall = reinterpret_cast<CuteQPlatformPixmapCall16>(taken[16]);
      const QImage * cuteGiven = cuteCall(this, &rect, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QPlatformPixmap::toImage(rect);
  }

  //  QPaintEngine *QPlatformPixmap::paintEngine() const
  QPaintEngine *paintEngine() const override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQPlatformPixmapCall17 cuteCall = reinterpret_cast<CuteQPlatformPixmapCall17>(taken[17]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintEngine *>(cuteGiven);
    }
    return nullptr;
  }

  //  qreal QPlatformPixmap::devicePixelRatio() const
  qreal devicePixelRatio() const override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQPlatformPixmapCall18 cuteCall = reinterpret_cast<CuteQPlatformPixmapCall18>(taken[18]);
      qreal cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return qreal();
  }

  //  void QPlatformPixmap::setDevicePixelRatio(qreal scaleFactor)
  void setDevicePixelRatio(qreal scaleFactor) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQPlatformPixmapCall19 cuteCall = reinterpret_cast<CuteQPlatformPixmapCall19>(taken[19]);
      cuteCall(this, scaleFactor, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  QImage *QPlatformPixmap::buffer()
  QImage *buffer() override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQPlatformPixmapCall20 cuteCall = reinterpret_cast<CuteQPlatformPixmapCall20>(taken[20]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QImage *>(cuteGiven);
    }
    return QPlatformPixmap::buffer();
  }
};

//  QPlatformPixmap::QPlatformPixmap(PixelType pixelType, int classId)
extern "C" Q_DECL_EXPORT
QPlatformPixmap *ritual_ZN15QPlatformPixmapC1ENS_9PixelTypeEi(
    QPlatformPixmap::PixelType pixelType,
    int classId) {
  return new CuteQPlatformPixmap(pixelType, classId);
}

//  QPlatformPixmap::~QPlatformPixmap()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QPlatformPixmapD1Ev(QPlatformPixmap *self) {
  delete self;
}

//  QPlatformPixmap *QPlatformPixmap::createCompatiblePlatformPixmap() const
extern "C" Q_DECL_EXPORT
QPlatformPixmap *ritual_ZNK15QPlatformPixmap30createCompatiblePlatformPixmapEv(
    const QPlatformPixmap *self) {
  return self->createCompatiblePlatformPixmap();
}

//  void QPlatformPixmap::resize(int width, int height)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QPlatformPixmap6resizeEii(
    QPlatformPixmap *self,
    int width,
    int height) {
  self->resize(width, height);
}

//  void QPlatformPixmap::fromImage(const QImage &image,
//      Qt::ImageConversionFlags flags)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QPlatformPixmap9fromImageERK6QImage6QFlagsIN2Qt19ImageConversionFlagEE(
    QPlatformPixmap *self,
    const QImage *image,
    int flags) {
  self->fromImage(*image, QFlags<Qt::ImageConversionFlag>::fromInt(flags));
}

//  void QPlatformPixmap::fromImageInPlace(QImage &image,
//      Qt::ImageConversionFlags flags)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QPlatformPixmap16fromImageInPlaceER6QImage6QFlagsIN2Qt19ImageConversionFlagEE(
    QPlatformPixmap *self,
    QImage *image,
    int flags) {
  self->fromImageInPlace(
      *image,
      QFlags<Qt::ImageConversionFlag>::fromInt(flags));
}

//  void QPlatformPixmap::fromImageReader(QImageReader *imageReader,
//      Qt::ImageConversionFlags flags)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QPlatformPixmap15fromImageReaderEP12QImageReader6QFlagsIN2Qt19ImageConversionFlagEE(
    QPlatformPixmap *self,
    QImageReader *imageReader,
    int flags) {
  self->fromImageReader(
      imageReader,
      QFlags<Qt::ImageConversionFlag>::fromInt(flags));
}

//  bool QPlatformPixmap::fromFile(const QString &filename, const char
//      *format, Qt::ImageConversionFlags flags)
extern "C" Q_DECL_EXPORT
bool ritual_ZN15QPlatformPixmap8fromFileERK7QStringPKc6QFlagsIN2Qt19ImageConversionFlagEE(
    QPlatformPixmap *self,
    const QString *filename,
    const char *format,
    int flags) {
  return self->fromFile(
      *filename,
      format,
      QFlags<Qt::ImageConversionFlag>::fromInt(flags));
}

//  bool QPlatformPixmap::fromData(const uchar *buffer, uint len, const char
//      *format, Qt::ImageConversionFlags flags)
extern "C" Q_DECL_EXPORT
bool ritual_ZN15QPlatformPixmap8fromDataEPKhjPKc6QFlagsIN2Qt19ImageConversionFlagEE(
    QPlatformPixmap *self,
    const uchar *buffer,
    uint len,
    const char *format,
    int flags) {
  return self->fromData(
      buffer,
      len,
      format,
      QFlags<Qt::ImageConversionFlag>::fromInt(flags));
}

//  void QPlatformPixmap::copy(const QPlatformPixmap *data, const QRect
//      &rect)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QPlatformPixmap4copyEPKS_RK5QRect(
    QPlatformPixmap *self,
    const QPlatformPixmap *data,
    const QRect *rect) {
  self->copy(data, *rect);
}

//  bool QPlatformPixmap::scroll(int dx, int dy, const QRect &rect)
extern "C" Q_DECL_EXPORT
bool ritual_ZN15QPlatformPixmap6scrollEiiRK5QRect(
    QPlatformPixmap *self,
    int dx,
    int dy,
    const QRect *rect) {
  return self->scroll(dx, dy, *rect);
}

//  int QPlatformPixmap::metric(QPaintDevice::PaintDeviceMetric metric) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK15QPlatformPixmap6metricEN12QPaintDevice17PaintDeviceMetricE(
    const QPlatformPixmap *self,
    QPaintDevice::PaintDeviceMetric metric) {
  return self->metric(metric);
}

//  void QPlatformPixmap::fill(const QColor &color)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QPlatformPixmap4fillERK6QColor(
    QPlatformPixmap *self,
    const QColor *color) {
  self->fill(*color);
}

//  QBitmap QPlatformPixmap::mask() const
extern "C" Q_DECL_EXPORT
QBitmap *ritual_ZNK15QPlatformPixmap4maskEv(const QPlatformPixmap *self) {
  return new QBitmap(self->mask());
}

//  void QPlatformPixmap::setMask(const QBitmap &mask)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QPlatformPixmap7setMaskERK7QBitmap(
    QPlatformPixmap *self,
    const QBitmap *mask) {
  self->setMask(*mask);
}

//  bool QPlatformPixmap::hasAlphaChannel() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QPlatformPixmap15hasAlphaChannelEv(
    const QPlatformPixmap *self) {
  return self->hasAlphaChannel();
}

//  QPixmap QPlatformPixmap::transformed(const QTransform &matrix,
//      Qt::TransformationMode mode) const
extern "C" Q_DECL_EXPORT
QPixmap *ritual_ZNK15QPlatformPixmap11transformedERK10QTransformN2Qt18TransformationModeE(
    const QPlatformPixmap *self,
    const QTransform *matrix,
    Qt::TransformationMode mode) {
  return new QPixmap(self->transformed(*matrix, mode));
}

//  QImage QPlatformPixmap::toImage() const
extern "C" Q_DECL_EXPORT
QImage *ritual_ZNK15QPlatformPixmap7toImageEv(const QPlatformPixmap *self) {
  return new QImage(self->toImage());
}

//  QImage QPlatformPixmap::toImage(const QRect &rect) const
extern "C" Q_DECL_EXPORT
QImage *ritual_ZNK15QPlatformPixmap7toImageERK5QRect(
    const QPlatformPixmap *self,
    const QRect *rect) {
  return new QImage(self->toImage(*rect));
}

//  QPaintEngine *QPlatformPixmap::paintEngine() const
extern "C" Q_DECL_EXPORT
QPaintEngine *ritual_ZNK15QPlatformPixmap11paintEngineEv(
    const QPlatformPixmap *self) {
  return self->paintEngine();
}

//  int QPlatformPixmap::serialNumber() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK15QPlatformPixmap12serialNumberEv(
    const QPlatformPixmap *self) {
  return self->serialNumber();
}

//  PixelType QPlatformPixmap::pixelType() const
extern "C" Q_DECL_EXPORT
QPlatformPixmap::PixelType ritual_ZNK15QPlatformPixmap9pixelTypeEv(
    const QPlatformPixmap *self) {
  return self->pixelType();
}

//  ClassId QPlatformPixmap::classId() const
extern "C" Q_DECL_EXPORT
QPlatformPixmap::ClassId ritual_ZNK15QPlatformPixmap7classIdEv(
    const QPlatformPixmap *self) {
  return self->classId();
}

//  qreal QPlatformPixmap::devicePixelRatio() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK15QPlatformPixmap16devicePixelRatioEv(
    const QPlatformPixmap *self) {
  return self->devicePixelRatio();
}

//  void QPlatformPixmap::setDevicePixelRatio(qreal scaleFactor)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QPlatformPixmap19setDevicePixelRatioEd(
    QPlatformPixmap *self,
    qreal scaleFactor) {
  self->setDevicePixelRatio(scaleFactor);
}

//  QImage *QPlatformPixmap::buffer()
extern "C" Q_DECL_EXPORT
QImage *ritual_ZN15QPlatformPixmap6bufferEv(QPlatformPixmap *self) {
  return self->buffer();
}

//  int QPlatformPixmap::width() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK15QPlatformPixmap5widthEv(const QPlatformPixmap *self) {
  return self->width();
}

//  int QPlatformPixmap::height() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK15QPlatformPixmap6heightEv(const QPlatformPixmap *self) {
  return self->height();
}

//  int QPlatformPixmap::colorCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK15QPlatformPixmap10colorCountEv(const QPlatformPixmap *self) {
  return self->colorCount();
}

//  int QPlatformPixmap::depth() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK15QPlatformPixmap5depthEv(const QPlatformPixmap *self) {
  return self->depth();
}

//  bool QPlatformPixmap::isNull() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QPlatformPixmap6isNullEv(const QPlatformPixmap *self) {
  return self->isNull();
}

//  qint64 QPlatformPixmap::cacheKey() const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK15QPlatformPixmap8cacheKeyEv(const QPlatformPixmap *self) {
  return self->cacheKey();
}

//  QPlatformPixmap *QPlatformPixmap::create(int w, int h, PixelType type)
extern "C" Q_DECL_EXPORT
QPlatformPixmap *ritual_ZN15QPlatformPixmap6createEiiNS_9PixelTypeE(
    int w,
    int h,
    QPlatformPixmap::PixelType type) {
  return QPlatformPixmap::create(w, h, type);
}

//  void QPlatformPixmap::setSerialNumber(int serNo)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QPlatformPixmap15setSerialNumberEi(
    QPlatformPixmap *self,
    int serNo) {
  self->setSerialNumber(serNo);
}

//  void QPlatformPixmap::setDetachNumber(int detNo)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QPlatformPixmap15setDetachNumberEi(
    QPlatformPixmap *self,
    int detNo) {
  self->setDetachNumber(detNo);
}

//  void QPlatformPixmap::callDestructionHooks()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QPlatformPixmap20callDestructionHooksEv(
    QPlatformPixmap *self) {
  self->callDestructionHooks();
}

//  a Python function taken by a CuteQPlatformPixmap, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QPlatformPixmap(
    QPlatformPixmap *self,
    const char *key,
    void *call) {
  return static_cast<CuteQPlatformPixmap *>(self)->take(key, call);
}

//  QPlatformPixmap *QPlatformPixmap::createCompatiblePlatformPixmap() const
extern "C" Q_DECL_EXPORT
QPlatformPixmap *ritual_own_ZNK15QPlatformPixmap30createCompatiblePlatformPixmapEv(
    const QPlatformPixmap *self) {
  return self->QPlatformPixmap::createCompatiblePlatformPixmap();
}

//  void QPlatformPixmap::fromImageReader(QImageReader *imageReader,
//      Qt::ImageConversionFlags flags)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QPlatformPixmap15fromImageReaderEP12QImageReader6QFlagsIN2Qt19ImageConversionFlagEE(
    QPlatformPixmap *self,
    QImageReader *imageReader,
    int flags) {
  self->QPlatformPixmap::fromImageReader(
      imageReader,
      QFlags<Qt::ImageConversionFlag>::fromInt(flags));
}

//  void QPlatformPixmap::copy(const QPlatformPixmap *data, const QRect
//      &rect)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QPlatformPixmap4copyEPKS_RK5QRect(
    QPlatformPixmap *self,
    const QPlatformPixmap *data,
    const QRect *rect) {
  self->QPlatformPixmap::copy(data, *rect);
}

//  bool QPlatformPixmap::scroll(int dx, int dy, const QRect &rect)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN15QPlatformPixmap6scrollEiiRK5QRect(
    QPlatformPixmap *self,
    int dx,
    int dy,
    const QRect *rect) {
  return self->QPlatformPixmap::scroll(dx, dy, *rect);
}

//  QBitmap QPlatformPixmap::mask() const
extern "C" Q_DECL_EXPORT
QBitmap *ritual_own_ZNK15QPlatformPixmap4maskEv(
    const QPlatformPixmap *self) {
  return new QBitmap(self->QPlatformPixmap::mask());
}

//  void QPlatformPixmap::setMask(const QBitmap &mask)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QPlatformPixmap7setMaskERK7QBitmap(
    QPlatformPixmap *self,
    const QBitmap *mask) {
  self->QPlatformPixmap::setMask(*mask);
}

//  QPixmap QPlatformPixmap::transformed(const QTransform &matrix,
//      Qt::TransformationMode mode) const
extern "C" Q_DECL_EXPORT
QPixmap *ritual_own_ZNK15QPlatformPixmap11transformedERK10QTransformN2Qt18TransformationModeE(
    const QPlatformPixmap *self,
    const QTransform *matrix,
    Qt::TransformationMode mode) {
  return new QPixmap(self->QPlatformPixmap::transformed(*matrix, mode));
}

//  QImage QPlatformPixmap::toImage(const QRect &rect) const
extern "C" Q_DECL_EXPORT
QImage *ritual_own_ZNK15QPlatformPixmap7toImageERK5QRect(
    const QPlatformPixmap *self,
    const QRect *rect) {
  return new QImage(self->QPlatformPixmap::toImage(*rect));
}

//  QImage *QPlatformPixmap::buffer()
extern "C" Q_DECL_EXPORT
QImage *ritual_own_ZN15QPlatformPixmap6bufferEv(QPlatformPixmap *self) {
  return self->QPlatformPixmap::buffer();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member int QPlatformPixmap::w
extern "C" Q_DECL_EXPORT
int ritual_get_15QPlatformPixmap1w(QPlatformPixmap *self) {
  return self->w;
}

//  writes the data member int QPlatformPixmap::w
extern "C" Q_DECL_EXPORT
void ritual_set_15QPlatformPixmap1w(QPlatformPixmap *self, int value) {
  self->w = value;
}

//  reads the data member int QPlatformPixmap::h
extern "C" Q_DECL_EXPORT
int ritual_get_15QPlatformPixmap1h(QPlatformPixmap *self) {
  return self->h;
}

//  writes the data member int QPlatformPixmap::h
extern "C" Q_DECL_EXPORT
void ritual_set_15QPlatformPixmap1h(QPlatformPixmap *self, int value) {
  self->h = value;
}

//  reads the data member int QPlatformPixmap::d
extern "C" Q_DECL_EXPORT
int ritual_get_15QPlatformPixmap1d(QPlatformPixmap *self) {
  return self->d;
}

//  writes the data member int QPlatformPixmap::d
extern "C" Q_DECL_EXPORT
void ritual_set_15QPlatformPixmap1d(QPlatformPixmap *self, int value) {
  self->d = value;
}

//  reads the data member bool QPlatformPixmap::is_null
extern "C" Q_DECL_EXPORT
bool ritual_get_15QPlatformPixmap7is_null(QPlatformPixmap *self) {
  return self->is_null;
}

//  writes the data member bool QPlatformPixmap::is_null
extern "C" Q_DECL_EXPORT
void ritual_set_15QPlatformPixmap7is_null(
    QPlatformPixmap *self,
    bool value) {
  self->is_null = value;
}

//  reads the data member int QPlatformPixmap::detach_no
extern "C" Q_DECL_EXPORT
int ritual_get_15QPlatformPixmap9detach_no(QPlatformPixmap *self) {
  return self->detach_no;
}

//  writes the data member int QPlatformPixmap::detach_no
extern "C" Q_DECL_EXPORT
void ritual_set_15QPlatformPixmap9detach_no(
    QPlatformPixmap *self,
    int value) {
  self->detach_no = value;
}

//  reads the data member PixelType QPlatformPixmap::type
extern "C" Q_DECL_EXPORT
QPlatformPixmap::PixelType ritual_get_15QPlatformPixmap4type(
    QPlatformPixmap *self) {
  return self->type;
}

//  writes the data member PixelType QPlatformPixmap::type
extern "C" Q_DECL_EXPORT
void ritual_set_15QPlatformPixmap4type(
    QPlatformPixmap *self,
    QPlatformPixmap::PixelType value) {
  self->type = value;
}

//  reads the data member int QPlatformPixmap::id
extern "C" Q_DECL_EXPORT
int ritual_get_15QPlatformPixmap2id(QPlatformPixmap *self) {
  return self->id;
}

//  writes the data member int QPlatformPixmap::id
extern "C" Q_DECL_EXPORT
void ritual_set_15QPlatformPixmap2id(QPlatformPixmap *self, int value) {
  self->id = value;
}

//  reads the data member int QPlatformPixmap::ser_no
extern "C" Q_DECL_EXPORT
int ritual_get_15QPlatformPixmap6ser_no(QPlatformPixmap *self) {
  return self->ser_no;
}

//  writes the data member int QPlatformPixmap::ser_no
extern "C" Q_DECL_EXPORT
void ritual_set_15QPlatformPixmap6ser_no(QPlatformPixmap *self, int value) {
  self->ser_no = value;
}

//  reads the data member uint QPlatformPixmap::is_cached
extern "C" Q_DECL_EXPORT
uint ritual_get_15QPlatformPixmap9is_cached(QPlatformPixmap *self) {
  return self->is_cached;
}

//  writes the data member uint QPlatformPixmap::is_cached
extern "C" Q_DECL_EXPORT
void ritual_set_15QPlatformPixmap9is_cached(
    QPlatformPixmap *self,
    uint value) {
  self->is_cached = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void QPlatformPixmap::fromImageInPlace(QImage &image,
//      Qt::ImageConversionFlags flags)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QPlatformPixmap16fromImageInPlaceER6QImage6QFlagsIN2Qt19ImageConversionFlagEE(
    QPlatformPixmap *self,
    QImage *image,
    int flags) {
  self->QPlatformPixmap::fromImageInPlace(
      *image,
      QFlags<Qt::ImageConversionFlag>::fromInt(flags));
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  bool QPlatformPixmap::fromFile(const QString &filename, const char
//      *format, Qt::ImageConversionFlags flags)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN15QPlatformPixmap8fromFileERK7QStringPKc6QFlagsIN2Qt19ImageConversionFlagEE(
    QPlatformPixmap *self,
    const QString *filename,
    const char *format,
    int flags) {
  return self->QPlatformPixmap::fromFile(
      *filename,
      format,
      QFlags<Qt::ImageConversionFlag>::fromInt(flags));
}

//  bool QPlatformPixmap::fromData(const uchar *buffer, uint len, const char
//      *format, Qt::ImageConversionFlags flags)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN15QPlatformPixmap8fromDataEPKhjPKc6QFlagsIN2Qt19ImageConversionFlagEE(
    QPlatformPixmap *self,
    const uchar *buffer,
    uint len,
    const char *format,
    int flags) {
  return self->QPlatformPixmap::fromData(
      buffer,
      len,
      format,
      QFlags<Qt::ImageConversionFlag>::fromInt(flags));
}

//  the QMetaType of QPlatformPixmap, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPlatformPixmap() {
  return new QMetaType(QMetaType::fromType<QPlatformPixmap>());
}
