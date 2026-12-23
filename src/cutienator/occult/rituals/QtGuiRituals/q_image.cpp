//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qimage.h, Qt 6.12.0. Edited by hand on 2026-11-25: added by hand,
//  rituals for functions the generator leaves out: 2. Kept as it is when the
//  generator runs again. Edited by hand on 2026-12-15:
//  ritual_cute_image_set_drop and ritual_cute_image_cleanup added at the
//  end, for a QImage over memory of Python. Edited by hand on 2026-12-22
//  (the ledger's P221): CutePixels and its three rituals, at the end.
#include <QtGui/qimage.h>
#include <QtGui/private/qimage_p.h>
#include <QtCore/qmalloc.h>
#include <QtCore/qsize.h>
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>
#include <QtCore/qrect.h>
#include <QtCore/qpoint.h>
#include <QtGui/qcolor.h>
#include <QtGui/qtransform.h>
#include <QtGui/qcolorspace.h>
#include <QtGui/qcolortransform.h>
#include <QtCore/qbytearrayview.h>
#include <QtCore/qbytearray.h>
#include <QtGui/qpixelformat.h>
#include <QtCore/qlist.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>
#include <cstring>
#include <QtCore/QList>
#include <QtGui/QRgb>

//  Only a class built on QImage may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQImage : QImage {
  using QImage::metric;
};

//  A QImage that Python can take functions over in. Every QImage
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef int (*CuteQImageCall0)(const void *, int *);
typedef void * (*CuteQImageCall1)(const void *, int *);
typedef int (*CuteQImageCall2)(const void *, int, int *);
typedef void (*CuteQImageCall3)(const void *, QPainter *, int *);
typedef void * (*CuteQImageCall4)(const void *, QPoint *, int *);
typedef void * (*CuteQImageCall5)(const void *, int *);
class CuteQImage : public QImage {
public:
  using QImage::QImage;
  CuteQImage(const QImage & other) : QImage(other) {}
  CuteQImage(QImage && other) : QImage(std::move(other)) {}
  void *taken[6] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK12QPaintDevice7devTypeEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice11paintEngineEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice6metricENS_17PaintDeviceMetricE")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice11initPainterEP8QPainter")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice10redirectedEP6QPoint")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice13sharedPainterEv")) {
      taken[5] = call;
      return true;
    }
    return false;
  }

  //  int QImage::devType() const
  int devType() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQImageCall0 call = reinterpret_cast<CuteQImageCall0>(taken[0]);
      int given = call(this, &handled);
      if (handled) return given;
    }
    return QImage::devType();
  }

  //  QPaintEngine *QImage::paintEngine() const
  QPaintEngine *paintEngine() const override {
    if (taken[1]) {
      int handled = 0;
      CuteQImageCall1 call = reinterpret_cast<CuteQImageCall1>(taken[1]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QPaintEngine *>(given);
    }
    return QImage::paintEngine();
  }

  //  int QImage::metric(PaintDeviceMetric metric) const
  int metric(QPaintDevice::PaintDeviceMetric metric) const override {
    if (taken[2]) {
      int handled = 0;
      CuteQImageCall2 call = reinterpret_cast<CuteQImageCall2>(taken[2]);
      int given = call(this, static_cast<int>(metric), &handled);
      if (handled) return given;
    }
    return QImage::metric(metric);
  }

  //  void QPaintDevice::initPainter(QPainter *painter) const
  void initPainter(QPainter *painter) const override {
    if (taken[3]) {
      int handled = 0;
      CuteQImageCall3 call = reinterpret_cast<CuteQImageCall3>(taken[3]);
      call(this, painter, &handled);
      if (handled) return;
    }
    QPaintDevice::initPainter(painter);
  }

  //  QPaintDevice *QPaintDevice::redirected(QPoint *offset) const
  QPaintDevice *redirected(QPoint *offset) const override {
    if (taken[4]) {
      int handled = 0;
      CuteQImageCall4 call = reinterpret_cast<CuteQImageCall4>(taken[4]);
      void * given = call(this, offset, &handled);
      if (handled) return static_cast<QPaintDevice *>(given);
    }
    return QPaintDevice::redirected(offset);
  }

  //  QPainter *QPaintDevice::sharedPainter() const
  QPainter *sharedPainter() const override {
    if (taken[5]) {
      int handled = 0;
      CuteQImageCall5 call = reinterpret_cast<CuteQImageCall5>(taken[5]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QPainter *>(given);
    }
    return QPaintDevice::sharedPainter();
  }
};

//  QImage::QImage()
extern "C" Q_DECL_EXPORT
QImage *ritual_ZN6QImageC1Ev() {
  return new CuteQImage();
}

//  QImage::QImage(const QSize &size, Format format)
extern "C" Q_DECL_EXPORT
QImage *ritual_ZN6QImageC1ERK5QSizeNS_6FormatE(
    const QSize *size,
    QImage::Format format) {
  return new CuteQImage(*size, format);
}

//  QImage::QImage(int width, int height, Format format)
extern "C" Q_DECL_EXPORT
QImage *ritual_ZN6QImageC1EiiNS_6FormatE(
    int width,
    int height,
    QImage::Format format) {
  return new CuteQImage(width, height, format);
}

//  QImage::QImage(uchar *data, int width, int height, Format format,
//      QImageCleanupFunction cleanupFunction, void *cleanupInfo)
extern "C" Q_DECL_EXPORT
QImage *ritual_ZN6QImageC1EPhiiNS_6FormatEPFvPvES2_(
    uchar *data,
    int width,
    int height,
    QImage::Format format,
    void *cleanupFunction,
    void *cleanupInfo) {
  return new CuteQImage(
      data,
      width,
      height,
      format,
      reinterpret_cast<QImageCleanupFunction>(cleanupFunction),
      cleanupInfo);
}

//  QImage::QImage(const uchar *data, int width, int height, Format format,
//      QImageCleanupFunction cleanupFunction, void *cleanupInfo)
extern "C" Q_DECL_EXPORT
QImage *ritual_ZN6QImageC1EPKhiiNS_6FormatEPFvPvES3_(
    const uchar *data,
    int width,
    int height,
    QImage::Format format,
    void *cleanupFunction,
    void *cleanupInfo) {
  return new CuteQImage(
      data,
      width,
      height,
      format,
      reinterpret_cast<QImageCleanupFunction>(cleanupFunction),
      cleanupInfo);
}

//  QImage::QImage(uchar *data, int width, int height, qsizetype
//      bytesPerLine, Format format, QImageCleanupFunction cleanupFunction,
//      void *cleanupInfo)
extern "C" Q_DECL_EXPORT
QImage *ritual_ZN6QImageC1EPhiixNS_6FormatEPFvPvES2_(
    uchar *data,
    int width,
    int height,
    qsizetype bytesPerLine,
    QImage::Format format,
    void *cleanupFunction,
    void *cleanupInfo) {
  return new CuteQImage(
      data,
      width,
      height,
      bytesPerLine,
      format,
      reinterpret_cast<QImageCleanupFunction>(cleanupFunction),
      cleanupInfo);
}

//  QImage::QImage(const uchar *data, int width, int height, qsizetype
//      bytesPerLine, Format format, QImageCleanupFunction cleanupFunction,
//      void *cleanupInfo)
extern "C" Q_DECL_EXPORT
QImage *ritual_ZN6QImageC1EPKhiixNS_6FormatEPFvPvES3_(
    const uchar *data,
    int width,
    int height,
    qsizetype bytesPerLine,
    QImage::Format format,
    void *cleanupFunction,
    void *cleanupInfo) {
  return new CuteQImage(
      data,
      width,
      height,
      bytesPerLine,
      format,
      reinterpret_cast<QImageCleanupFunction>(cleanupFunction),
      cleanupInfo);
}

#if !defined(QT_NO_IMAGEFORMAT_XPM)
//  QImage::QImage(const char *const *xpm)
extern "C" Q_DECL_EXPORT
QImage *ritual_ZN6QImageC1EPKPKc(const char *const *xpm) {
  return new CuteQImage(xpm);
}
#endif  // !defined(QT_NO_IMAGEFORMAT_XPM)

//  QImage::QImage(const QString &fileName, const char *format)
extern "C" Q_DECL_EXPORT
QImage *ritual_ZN6QImageC1ERK7QStringPKc(
    const QString *fileName,
    const char *format) {
  return new CuteQImage(*fileName, format);
}

//  QImage::QImage(const QImage &a0)
extern "C" Q_DECL_EXPORT
QImage *ritual_ZN6QImageC1ERKS_(const QImage *a0) {
  return new CuteQImage(*a0);
}

//  QImage::QImage(QImage &&other)
extern "C" Q_DECL_EXPORT
QImage *ritual_ZN6QImageC1EOS_(QImage *other) {
  return new CuteQImage(std::move(*other));
}

//  QImage::~QImage()
extern "C" Q_DECL_EXPORT
void ritual_ZN6QImageD1Ev(QImage *self) {
  delete self;
}

//  QImage &QImage::operator=(const QImage &a0)
extern "C" Q_DECL_EXPORT
QImage *ritual_ZN6QImageaSERKS_(QImage *self, const QImage *a0) {
  return &(self->operator=(*a0));
}

//  QImage &QImage::operator=(QImage &&other)
extern "C" Q_DECL_EXPORT
QImage *ritual_ZN6QImageaSEOS_(QImage *self, QImage *other) {
  return &(self->operator=(std::move(*other)));
}

//  void QImage::swap(QImage &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QImage4swapERS_(QImage *self, QImage *other) {
  self->swap(*other);
}

//  bool QImage::isNull() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK6QImage6isNullEv(const QImage *self) {
  return self->isNull();
}

//  int QImage::devType() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK6QImage7devTypeEv(const QImage *self) {
  return self->devType();
}

//  bool QImage::operator==(const QImage &a0) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK6QImageeqERKS_(const QImage *self, const QImage *a0) {
  return self->operator==(*a0);
}

//  bool QImage::operator!=(const QImage &a0) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK6QImageneERKS_(const QImage *self, const QImage *a0) {
  return self->operator!=(*a0);
}

//  QVariant QImage::operator QVariant() const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK6QImagecv8QVariantEv(const QImage *self) {
  return new QVariant(self->operator QVariant());
}

//  void QImage::detach()
extern "C" Q_DECL_EXPORT
void ritual_ZN6QImage6detachEv(QImage *self) {
  self->detach();
}

//  bool QImage::isDetached() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK6QImage10isDetachedEv(const QImage *self) {
  return self->isDetached();
}

//  QImage QImage::copy(const QRect &rect) const
extern "C" Q_DECL_EXPORT
QImage *ritual_ZNK6QImage4copyERK5QRect(
    const QImage *self,
    const QRect *rect) {
  return new QImage(self->copy(*rect));
}

//  QImage QImage::copy(int x, int y, int w, int h) const
extern "C" Q_DECL_EXPORT
QImage *ritual_ZNK6QImage4copyEiiii(
    const QImage *self,
    int x,
    int y,
    int w,
    int h) {
  return new QImage(self->copy(x, y, w, h));
}

//  Format QImage::format() const
extern "C" Q_DECL_EXPORT
QImage::Format ritual_ZNK6QImage6formatEv(const QImage *self) {
  return self->format();
}

//  QImage QImage::convertToFormat(Format f, Qt::ImageConversionFlags flags)
//      const
extern "C" Q_DECL_EXPORT
QImage *ritual_ZNKR6QImage15convertToFormatENS_6FormatE6QFlagsIN2Qt19ImageConversionFlagEE(
    const QImage *self,
    QImage::Format f,
    int flags) {
  return new QImage(
      self->convertToFormat(
          f,
          QFlags<Qt::ImageConversionFlag>::fromInt(flags)));
}

//  QImage QImage::convertToFormat(Format f, const QList<QRgb> &colorTable,
//      Qt::ImageConversionFlags flags) const
extern "C" Q_DECL_EXPORT
QImage *ritual_ZNK6QImage15convertToFormatENS_6FormatERK5QListIjE6QFlagsIN2Qt19ImageConversionFlagEE(
    const QImage *self,
    QImage::Format f,
    const QList<QRgb> *colorTable,
    int flags) {
  return new QImage(
      self->convertToFormat(
          f,
          *colorTable,
          QFlags<Qt::ImageConversionFlag>::fromInt(flags)));
}

//  bool QImage::reinterpretAsFormat(Format f)
extern "C" Q_DECL_EXPORT
bool ritual_ZN6QImage19reinterpretAsFormatENS_6FormatE(
    QImage *self,
    QImage::Format f) {
  return self->reinterpretAsFormat(f);
}

//  QImage QImage::convertedTo(Format f, Qt::ImageConversionFlags flags)
//      const
extern "C" Q_DECL_EXPORT
QImage *ritual_ZNKR6QImage11convertedToENS_6FormatE6QFlagsIN2Qt19ImageConversionFlagEE(
    const QImage *self,
    QImage::Format f,
    int flags) {
  return new QImage(
      self->convertedTo(
          f,
          QFlags<Qt::ImageConversionFlag>::fromInt(flags)));
}

//  void QImage::convertTo(Format f, Qt::ImageConversionFlags flags)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QImage9convertToENS_6FormatE6QFlagsIN2Qt19ImageConversionFlagEE(
    QImage *self,
    QImage::Format f,
    int flags) {
  self->convertTo(f, QFlags<Qt::ImageConversionFlag>::fromInt(flags));
}

//  int QImage::width() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK6QImage5widthEv(const QImage *self) {
  return self->width();
}

//  int QImage::height() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK6QImage6heightEv(const QImage *self) {
  return self->height();
}

//  QSize QImage::size() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK6QImage4sizeEv(const QImage *self) {
  return new QSize(self->size());
}

//  QRect QImage::rect() const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK6QImage4rectEv(const QImage *self) {
  return new QRect(self->rect());
}

//  int QImage::depth() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK6QImage5depthEv(const QImage *self) {
  return self->depth();
}

//  int QImage::colorCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK6QImage10colorCountEv(const QImage *self) {
  return self->colorCount();
}

//  int QImage::bitPlaneCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK6QImage13bitPlaneCountEv(const QImage *self) {
  return self->bitPlaneCount();
}

//  QRgb QImage::color(int i) const
extern "C" Q_DECL_EXPORT
QRgb ritual_ZNK6QImage5colorEi(const QImage *self, int i) {
  return self->color(i);
}

//  void QImage::setColor(int i, QRgb c)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QImage8setColorEij(QImage *self, int i, QRgb c) {
  self->setColor(i, c);
}

//  void QImage::setColorCount(int a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QImage13setColorCountEi(QImage *self, int a0) {
  self->setColorCount(a0);
}

//  bool QImage::allGray() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK6QImage7allGrayEv(const QImage *self) {
  return self->allGray();
}

//  bool QImage::isGrayscale() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK6QImage11isGrayscaleEv(const QImage *self) {
  return self->isGrayscale();
}

//  const uchar *QImage::bits() const
extern "C" Q_DECL_EXPORT
const uchar *ritual_ZNK6QImage4bitsEv(const QImage *self) {
  return self->bits();
}

//  const uchar *QImage::constBits() const
extern "C" Q_DECL_EXPORT
const uchar *ritual_ZNK6QImage9constBitsEv(const QImage *self) {
  return self->constBits();
}

//  qsizetype QImage::sizeInBytes() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK6QImage11sizeInBytesEv(const QImage *self) {
  return self->sizeInBytes();
}

//  const uchar *QImage::scanLine(int a0) const
extern "C" Q_DECL_EXPORT
const uchar *ritual_ZNK6QImage8scanLineEi(const QImage *self, int a0) {
  return self->scanLine(a0);
}

//  const uchar *QImage::constScanLine(int a0) const
extern "C" Q_DECL_EXPORT
const uchar *ritual_ZNK6QImage13constScanLineEi(const QImage *self, int a0) {
  return self->constScanLine(a0);
}

//  qsizetype QImage::bytesPerLine() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK6QImage12bytesPerLineEv(const QImage *self) {
  return self->bytesPerLine();
}

//  bool QImage::valid(int x, int y) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK6QImage5validEii(const QImage *self, int x, int y) {
  return self->valid(x, y);
}

//  bool QImage::valid(const QPoint &pt) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK6QImage5validERK6QPoint(
    const QImage *self,
    const QPoint *pt) {
  return self->valid(*pt);
}

//  int QImage::pixelIndex(int x, int y) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK6QImage10pixelIndexEii(const QImage *self, int x, int y) {
  return self->pixelIndex(x, y);
}

//  int QImage::pixelIndex(const QPoint &pt) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK6QImage10pixelIndexERK6QPoint(
    const QImage *self,
    const QPoint *pt) {
  return self->pixelIndex(*pt);
}

//  QRgb QImage::pixel(int x, int y) const
extern "C" Q_DECL_EXPORT
QRgb ritual_ZNK6QImage5pixelEii(const QImage *self, int x, int y) {
  return self->pixel(x, y);
}

//  QRgb QImage::pixel(const QPoint &pt) const
extern "C" Q_DECL_EXPORT
QRgb ritual_ZNK6QImage5pixelERK6QPoint(
    const QImage *self,
    const QPoint *pt) {
  return self->pixel(*pt);
}

//  void QImage::setPixel(int x, int y, uint index_or_rgb)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QImage8setPixelEiij(
    QImage *self,
    int x,
    int y,
    uint index_or_rgb) {
  self->setPixel(x, y, index_or_rgb);
}

//  void QImage::setPixel(const QPoint &pt, uint index_or_rgb)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QImage8setPixelERK6QPointj(
    QImage *self,
    const QPoint *pt,
    uint index_or_rgb) {
  self->setPixel(*pt, index_or_rgb);
}

//  QColor QImage::pixelColor(int x, int y) const
extern "C" Q_DECL_EXPORT
QColor *ritual_ZNK6QImage10pixelColorEii(const QImage *self, int x, int y) {
  return new QColor(self->pixelColor(x, y));
}

//  QColor QImage::pixelColor(const QPoint &pt) const
extern "C" Q_DECL_EXPORT
QColor *ritual_ZNK6QImage10pixelColorERK6QPoint(
    const QImage *self,
    const QPoint *pt) {
  return new QColor(self->pixelColor(*pt));
}

//  void QImage::setPixelColor(int x, int y, const QColor &c)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QImage13setPixelColorEiiRK6QColor(
    QImage *self,
    int x,
    int y,
    const QColor *c) {
  self->setPixelColor(x, y, *c);
}

//  void QImage::setPixelColor(const QPoint &pt, const QColor &c)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QImage13setPixelColorERK6QPointRK6QColor(
    QImage *self,
    const QPoint *pt,
    const QColor *c) {
  self->setPixelColor(*pt, *c);
}

//  QList<QRgb> QImage::colorTable() const
extern "C" Q_DECL_EXPORT
QList<QRgb> *ritual_ZNK6QImage10colorTableEv(const QImage *self) {
  return new QList<QRgb>(self->colorTable());
}

//  void QImage::setColorTable(const QList<QRgb> &colors)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QImage13setColorTableERK5QListIjE(
    QImage *self,
    const QList<QRgb> *colors) {
  self->setColorTable(*colors);
}

//  qreal QImage::devicePixelRatio() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK6QImage16devicePixelRatioEv(const QImage *self) {
  return self->devicePixelRatio();
}

//  void QImage::setDevicePixelRatio(qreal scaleFactor)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QImage19setDevicePixelRatioEd(
    QImage *self,
    qreal scaleFactor) {
  self->setDevicePixelRatio(scaleFactor);
}

//  QSizeF QImage::deviceIndependentSize() const
extern "C" Q_DECL_EXPORT
QSizeF *ritual_ZNK6QImage21deviceIndependentSizeEv(const QImage *self) {
  return new QSizeF(self->deviceIndependentSize());
}

//  void QImage::fill(uint pixel)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QImage4fillEj(QImage *self, uint pixel) {
  self->fill(pixel);
}

//  void QImage::fill(const QColor &color)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QImage4fillERK6QColor(QImage *self, const QColor *color) {
  self->fill(*color);
}

//  void QImage::fill(Qt::GlobalColor color)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QImage4fillEN2Qt11GlobalColorE(
    QImage *self,
    Qt::GlobalColor color) {
  self->fill(color);
}

//  bool QImage::hasAlphaChannel() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK6QImage15hasAlphaChannelEv(const QImage *self) {
  return self->hasAlphaChannel();
}

//  void QImage::setAlphaChannel(const QImage &alphaChannel)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QImage15setAlphaChannelERKS_(
    QImage *self,
    const QImage *alphaChannel) {
  self->setAlphaChannel(*alphaChannel);
}

//  QImage QImage::createAlphaMask(Qt::ImageConversionFlags flags) const
extern "C" Q_DECL_EXPORT
QImage *ritual_ZNK6QImage15createAlphaMaskE6QFlagsIN2Qt19ImageConversionFlagEE(
    const QImage *self,
    int flags) {
  return new QImage(
      self->createAlphaMask(
          QFlags<Qt::ImageConversionFlag>::fromInt(flags)));
}

#if !defined(QT_NO_IMAGE_HEURISTIC_MASK)
//  QImage QImage::createHeuristicMask(bool clipTight) const
extern "C" Q_DECL_EXPORT
QImage *ritual_ZNK6QImage19createHeuristicMaskEb(
    const QImage *self,
    bool clipTight) {
  return new QImage(self->createHeuristicMask(clipTight));
}
#endif  // !defined(QT_NO_IMAGE_HEURISTIC_MASK)

//  QImage QImage::createMaskFromColor(QRgb color, Qt::MaskMode mode) const
extern "C" Q_DECL_EXPORT
QImage *ritual_ZNK6QImage19createMaskFromColorEjN2Qt8MaskModeE(
    const QImage *self,
    QRgb color,
    Qt::MaskMode mode) {
  return new QImage(self->createMaskFromColor(color, mode));
}

//  QImage QImage::scaled(int w, int h, Qt::AspectRatioMode aspectMode,
//      Qt::TransformationMode mode) const
extern "C" Q_DECL_EXPORT
QImage *ritual_ZNK6QImage6scaledEiiN2Qt15AspectRatioModeENS0_18TransformationModeE(
    const QImage *self,
    int w,
    int h,
    Qt::AspectRatioMode aspectMode,
    Qt::TransformationMode mode) {
  return new QImage(self->scaled(w, h, aspectMode, mode));
}

//  QImage QImage::scaled(const QSize &s, Qt::AspectRatioMode aspectMode,
//      Qt::TransformationMode mode) const
extern "C" Q_DECL_EXPORT
QImage *ritual_ZNK6QImage6scaledERK5QSizeN2Qt15AspectRatioModeENS3_18TransformationModeE(
    const QImage *self,
    const QSize *s,
    Qt::AspectRatioMode aspectMode,
    Qt::TransformationMode mode) {
  return new QImage(self->scaled(*s, aspectMode, mode));
}

//  QImage QImage::scaledToWidth(int w, Qt::TransformationMode mode) const
extern "C" Q_DECL_EXPORT
QImage *ritual_ZNK6QImage13scaledToWidthEiN2Qt18TransformationModeE(
    const QImage *self,
    int w,
    Qt::TransformationMode mode) {
  return new QImage(self->scaledToWidth(w, mode));
}

//  QImage QImage::scaledToHeight(int h, Qt::TransformationMode mode) const
extern "C" Q_DECL_EXPORT
QImage *ritual_ZNK6QImage14scaledToHeightEiN2Qt18TransformationModeE(
    const QImage *self,
    int h,
    Qt::TransformationMode mode) {
  return new QImage(self->scaledToHeight(h, mode));
}

//  QImage QImage::transformed(const QTransform &matrix,
//      Qt::TransformationMode mode) const
extern "C" Q_DECL_EXPORT
QImage *ritual_ZNK6QImage11transformedERK10QTransformN2Qt18TransformationModeE(
    const QImage *self,
    const QTransform *matrix,
    Qt::TransformationMode mode) {
  return new QImage(self->transformed(*matrix, mode));
}

//  QTransform QImage::trueMatrix(const QTransform &a0, int w, int h)
extern "C" Q_DECL_EXPORT
QTransform *ritual_ZN6QImage10trueMatrixERK10QTransformii(
    const QTransform *a0,
    int w,
    int h) {
  return new QTransform(QImage::trueMatrix(*a0, w, h));
}

#if QT_DEPRECATED_SINCE(6, 13)
//  QImage QImage::mirrored(bool horizontally, bool vertically) const
extern "C" Q_DECL_EXPORT
QImage *ritual_ZNKR6QImage8mirroredEbb(
    const QImage *self,
    bool horizontally,
    bool vertically) {
  return new QImage(self->mirrored(horizontally, vertically));
}
#endif  // QT_DEPRECATED_SINCE(6, 13)

#if QT_DEPRECATED_SINCE(6, 13)
//  void QImage::mirror(bool horizontally, bool vertically)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QImage6mirrorEbb(
    QImage *self,
    bool horizontally,
    bool vertically) {
  self->mirror(horizontally, vertically);
}
#endif  // QT_DEPRECATED_SINCE(6, 13)

//  QImage QImage::rgbSwapped() const
extern "C" Q_DECL_EXPORT
QImage *ritual_ZNKR6QImage10rgbSwappedEv(const QImage *self) {
  return new QImage(self->rgbSwapped());
}

//  QImage QImage::flipped(Qt::Orientations orient) const
extern "C" Q_DECL_EXPORT
QImage *ritual_ZNKR6QImage7flippedE6QFlagsIN2Qt11OrientationEE(
    const QImage *self,
    int orient) {
  return new QImage(self->flipped(QFlags<Qt::Orientation>::fromInt(orient)));
}

//  void QImage::flip(Qt::Orientations orient)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QImage4flipE6QFlagsIN2Qt11OrientationEE(
    QImage *self,
    int orient) {
  self->flip(QFlags<Qt::Orientation>::fromInt(orient));
}

//  void QImage::rgbSwap()
extern "C" Q_DECL_EXPORT
void ritual_ZN6QImage7rgbSwapEv(QImage *self) {
  self->rgbSwap();
}

//  void QImage::invertPixels(InvertMode a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QImage12invertPixelsENS_10InvertModeE(
    QImage *self,
    QImage::InvertMode a0) {
  self->invertPixels(a0);
}

//  QColorSpace QImage::colorSpace() const
extern "C" Q_DECL_EXPORT
QColorSpace *ritual_ZNK6QImage10colorSpaceEv(const QImage *self) {
  return new QColorSpace(self->colorSpace());
}

//  QImage QImage::convertedToColorSpace(const QColorSpace &colorSpace) const
extern "C" Q_DECL_EXPORT
QImage *ritual_ZNK6QImage21convertedToColorSpaceERK11QColorSpace(
    const QImage *self,
    const QColorSpace *colorSpace) {
  return new QImage(self->convertedToColorSpace(*colorSpace));
}

//  QImage QImage::convertedToColorSpace(const QColorSpace &colorSpace,
//      QImage::Format format, Qt::ImageConversionFlags flags) const
extern "C" Q_DECL_EXPORT
QImage *ritual_ZNKR6QImage21convertedToColorSpaceERK11QColorSpaceNS_6FormatE6QFlagsIN2Qt19ImageConversionFlagEE(
    const QImage *self,
    const QColorSpace *colorSpace,
    QImage::Format format,
    int flags) {
  return new QImage(
      self->convertedToColorSpace(
          *colorSpace,
          format,
          QFlags<Qt::ImageConversionFlag>::fromInt(flags)));
}

//  void QImage::convertToColorSpace(const QColorSpace &colorSpace)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QImage19convertToColorSpaceERK11QColorSpace(
    QImage *self,
    const QColorSpace *colorSpace) {
  self->convertToColorSpace(*colorSpace);
}

//  void QImage::convertToColorSpace(const QColorSpace &colorSpace,
//      QImage::Format format, Qt::ImageConversionFlags flags)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QImage19convertToColorSpaceERK11QColorSpaceNS_6FormatE6QFlagsIN2Qt19ImageConversionFlagEE(
    QImage *self,
    const QColorSpace *colorSpace,
    QImage::Format format,
    int flags) {
  self->convertToColorSpace(
      *colorSpace,
      format,
      QFlags<Qt::ImageConversionFlag>::fromInt(flags));
}

//  void QImage::setColorSpace(const QColorSpace &colorSpace)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QImage13setColorSpaceERK11QColorSpace(
    QImage *self,
    const QColorSpace *colorSpace) {
  self->setColorSpace(*colorSpace);
}

//  QImage QImage::colorTransformed(const QColorTransform &transform) const
extern "C" Q_DECL_EXPORT
QImage *ritual_ZNKR6QImage16colorTransformedERK15QColorTransform(
    const QImage *self,
    const QColorTransform *transform) {
  return new QImage(self->colorTransformed(*transform));
}

//  QImage QImage::colorTransformed(const QColorTransform &transform,
//      QImage::Format format, Qt::ImageConversionFlags flags) const
extern "C" Q_DECL_EXPORT
QImage *ritual_ZNKR6QImage16colorTransformedERK15QColorTransformNS_6FormatE6QFlagsIN2Qt19ImageConversionFlagEE(
    const QImage *self,
    const QColorTransform *transform,
    QImage::Format format,
    int flags) {
  return new QImage(
      self->colorTransformed(
          *transform,
          format,
          QFlags<Qt::ImageConversionFlag>::fromInt(flags)));
}

//  void QImage::applyColorTransform(const QColorTransform &transform)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QImage19applyColorTransformERK15QColorTransform(
    QImage *self,
    const QColorTransform *transform) {
  self->applyColorTransform(*transform);
}

//  void QImage::applyColorTransform(const QColorTransform &transform,
//      QImage::Format format, Qt::ImageConversionFlags flags)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QImage19applyColorTransformERK15QColorTransformNS_6FormatE6QFlagsIN2Qt19ImageConversionFlagEE(
    QImage *self,
    const QColorTransform *transform,
    QImage::Format format,
    int flags) {
  self->applyColorTransform(
      *transform,
      format,
      QFlags<Qt::ImageConversionFlag>::fromInt(flags));
}

//  bool QImage::load(QIODevice *device, const char *format)
extern "C" Q_DECL_EXPORT
bool ritual_ZN6QImage4loadEP9QIODevicePKc(
    QImage *self,
    QIODevice *device,
    const char *format) {
  return self->load(device, format);
}

//  bool QImage::load(const QString &fileName, const char *format)
extern "C" Q_DECL_EXPORT
bool ritual_ZN6QImage4loadERK7QStringPKc(
    QImage *self,
    const QString *fileName,
    const char *format) {
  return self->load(*fileName, format);
}

//  bool QImage::loadFromData(QByteArrayView data, const char *format)
extern "C" Q_DECL_EXPORT
bool ritual_ZN6QImage12loadFromDataE14QByteArrayViewPKc(
    QImage *self,
    const QByteArrayView *data,
    const char *format) {
  return self->loadFromData(*data, format);
}

//  bool QImage::loadFromData(const uchar *buf, int len, const char *format)
extern "C" Q_DECL_EXPORT
bool ritual_ZN6QImage12loadFromDataEPKhiPKc(
    QImage *self,
    const uchar *buf,
    int len,
    const char *format) {
  return self->loadFromData(buf, len, format);
}

//  bool QImage::loadFromData(const QByteArray &data, const char *format)
extern "C" Q_DECL_EXPORT
bool ritual_ZN6QImage12loadFromDataERK10QByteArrayPKc(
    QImage *self,
    const QByteArray *data,
    const char *format) {
  return self->loadFromData(*data, format);
}

//  bool QImage::save(const QString &fileName, const char *format, int
//      quality) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK6QImage4saveERK7QStringPKci(
    const QImage *self,
    const QString *fileName,
    const char *format,
    int quality) {
  return self->save(*fileName, format, quality);
}

//  bool QImage::save(QIODevice *device, const char *format, int quality)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK6QImage4saveEP9QIODevicePKci(
    const QImage *self,
    QIODevice *device,
    const char *format,
    int quality) {
  return self->save(device, format, quality);
}

//  QImage QImage::fromData(QByteArrayView data, const char *format)
extern "C" Q_DECL_EXPORT
QImage *ritual_ZN6QImage8fromDataE14QByteArrayViewPKc(
    const QByteArrayView *data,
    const char *format) {
  return new QImage(QImage::fromData(*data, format));
}

//  QImage QImage::fromData(const uchar *data, int size, const char *format)
extern "C" Q_DECL_EXPORT
QImage *ritual_ZN6QImage8fromDataEPKhiPKc(
    const uchar *data,
    int size,
    const char *format) {
  return new QImage(QImage::fromData(data, size, format));
}

//  QImage QImage::fromData(const QByteArray &data, const char *format)
extern "C" Q_DECL_EXPORT
QImage *ritual_ZN6QImage8fromDataERK10QByteArrayPKc(
    const QByteArray *data,
    const char *format) {
  return new QImage(QImage::fromData(*data, format));
}

//  qint64 QImage::cacheKey() const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK6QImage8cacheKeyEv(const QImage *self) {
  return self->cacheKey();
}

//  QPaintEngine *QImage::paintEngine() const
extern "C" Q_DECL_EXPORT
QPaintEngine *ritual_ZNK6QImage11paintEngineEv(const QImage *self) {
  return self->paintEngine();
}

//  int QImage::dotsPerMeterX() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK6QImage13dotsPerMeterXEv(const QImage *self) {
  return self->dotsPerMeterX();
}

//  int QImage::dotsPerMeterY() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK6QImage13dotsPerMeterYEv(const QImage *self) {
  return self->dotsPerMeterY();
}

//  void QImage::setDotsPerMeterX(int a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QImage16setDotsPerMeterXEi(QImage *self, int a0) {
  self->setDotsPerMeterX(a0);
}

//  void QImage::setDotsPerMeterY(int a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QImage16setDotsPerMeterYEi(QImage *self, int a0) {
  self->setDotsPerMeterY(a0);
}

//  QPoint QImage::offset() const
extern "C" Q_DECL_EXPORT
QPoint *ritual_ZNK6QImage6offsetEv(const QImage *self) {
  return new QPoint(self->offset());
}

//  void QImage::setOffset(const QPoint &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QImage9setOffsetERK6QPoint(QImage *self, const QPoint *a0) {
  self->setOffset(*a0);
}

//  QStringList QImage::textKeys() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK6QImage8textKeysEv(const QImage *self) {
  return new QList<QString>(self->textKeys());
}

//  QString QImage::text(const QString &key) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK6QImage4textERK7QString(
    const QImage *self,
    const QString *key) {
  return new QString(self->text(*key));
}

//  void QImage::setText(const QString &key, const QString &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QImage7setTextERK7QStringS2_(
    QImage *self,
    const QString *key,
    const QString *value) {
  self->setText(*key, *value);
}

//  QPixelFormat QImage::pixelFormat() const
extern "C" Q_DECL_EXPORT
QPixelFormat *ritual_ZNK6QImage11pixelFormatEv(const QImage *self) {
  return new QPixelFormat(self->pixelFormat());
}

//  QPixelFormat QImage::toPixelFormat(QImage::Format format)
extern "C" Q_DECL_EXPORT
QPixelFormat *ritual_ZN6QImage13toPixelFormatENS_6FormatE(
    QImage::Format format) {
  return new QPixelFormat(QImage::toPixelFormat(format));
}

//  QImage::Format QImage::toImageFormat(QPixelFormat format)
extern "C" Q_DECL_EXPORT
QImage::Format ritual_ZN6QImage13toImageFormatE12QPixelFormat(
    const QPixelFormat *format) {
  return QImage::toImageFormat(*format);
}

//  int QImage::metric(PaintDeviceMetric metric) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK6QImage6metricEN12QPaintDevice17PaintDeviceMetricE(
    const QImage *self,
    QPaintDevice::PaintDeviceMetric metric) {
  return self->metric(metric);
}

//  QImage QImage::mirrored_helper(bool horizontal, bool vertical) const
extern "C" Q_DECL_EXPORT
QImage *ritual_ZNK6QImage15mirrored_helperEbb(
    const QImage *self,
    bool horizontal,
    bool vertical) {
  return new QImage(self->mirrored_helper(horizontal, vertical));
}

//  QImage QImage::rgbSwapped_helper() const
extern "C" Q_DECL_EXPORT
QImage *ritual_ZNK6QImage17rgbSwapped_helperEv(const QImage *self) {
  return new QImage(self->rgbSwapped_helper());
}

//  void QImage::mirrored_inplace(bool horizontal, bool vertical)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QImage16mirrored_inplaceEbb(
    QImage *self,
    bool horizontal,
    bool vertical) {
  self->mirrored_inplace(horizontal, vertical);
}

//  void QImage::rgbSwapped_inplace()
extern "C" Q_DECL_EXPORT
void ritual_ZN6QImage18rgbSwapped_inplaceEv(QImage *self) {
  self->rgbSwapped_inplace();
}

//  QImage QImage::convertToFormat_helper(Format format,
//      Qt::ImageConversionFlags flags) const
extern "C" Q_DECL_EXPORT
QImage *ritual_ZNK6QImage22convertToFormat_helperENS_6FormatE6QFlagsIN2Qt19ImageConversionFlagEE(
    const QImage *self,
    QImage::Format format,
    int flags) {
  return new QImage(
      self->convertToFormat_helper(
          format,
          QFlags<Qt::ImageConversionFlag>::fromInt(flags)));
}

//  bool QImage::convertToFormat_inplace(Format format,
//      Qt::ImageConversionFlags flags)
extern "C" Q_DECL_EXPORT
bool ritual_ZN6QImage23convertToFormat_inplaceENS_6FormatE6QFlagsIN2Qt19ImageConversionFlagEE(
    QImage *self,
    QImage::Format format,
    int flags) {
  return self->convertToFormat_inplace(
      format,
      QFlags<Qt::ImageConversionFlag>::fromInt(flags));
}

//  QImage QImage::smoothScaled(int w, int h) const
extern "C" Q_DECL_EXPORT
QImage *ritual_ZNK6QImage12smoothScaledEii(
    const QImage *self,
    int w,
    int h) {
  return new QImage(self->smoothScaled(w, h));
}

//  void QImage::detachMetadata(bool invalidateCache)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QImage14detachMetadataEb(QImage *self, bool invalidateCache) {
  self->detachMetadata(invalidateCache);
}

//  DataPtr &QImage::data_ptr()
extern "C" Q_DECL_EXPORT
QImage::DataPtr *ritual_ZN6QImage8data_ptrEv(QImage *self) {
  return &(self->data_ptr());
}

//  a Python function taken by a CuteQImage, for the function named by the
//      key
extern "C" Q_DECL_EXPORT
bool ritual_take_QImage(QImage *self, const char *key, void *call) {
  return static_cast<CuteQImage *>(self)->take(key, call);
}

//  int QImage::devType() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK6QImage7devTypeEv(const QImage *self) {
  return self->QImage::devType();
}

//  QPaintEngine *QImage::paintEngine() const
extern "C" Q_DECL_EXPORT
QPaintEngine *ritual_own_ZNK6QImage11paintEngineEv(const QImage *self) {
  return self->QImage::paintEngine();
}

//  int QImage::metric(PaintDeviceMetric metric) const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK6QImage6metricEN12QPaintDevice17PaintDeviceMetricE(
    const QImage *self,
    QPaintDevice::PaintDeviceMetric metric) {
  return static_cast<const OwnQImage *>(self)->OwnQImage::metric(metric);
}

//  QList<QImage>::QList()
extern "C" Q_DECL_EXPORT
QList<QImage> *ritual_list_make_QImage() {
  return new QList<QImage>();
}

//  void QList<QImage>::append(const QImage &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QImage(QList<QImage> *self, const QImage *element) {
  self->append(*element);
}

//  qsizetype QList<QImage>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QImage(const QList<QImage> *self) {
  return self->size();
}

//  const QImage &QList<QImage>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QImage *ritual_list_at_QImage(const QList<QImage> *self, long long index) {
  return new QImage(self->at(index));
}

//  QList<QImage>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QImage(QList<QImage> *self) {
  delete self;
}

//  QList<QImage *>::QList()
extern "C" Q_DECL_EXPORT
QList<QImage *> *ritual_list_make_QImage_ptr() {
  return new QList<QImage *>();
}

//  void QList<QImage *>::append(const QImage * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QImage_ptr(QList<QImage *> *self, QImage *element) {
  self->append(element);
}

//  qsizetype QList<QImage *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QImage_ptr(const QList<QImage *> *self) {
  return self->size();
}

//  const QImage * &QList<QImage *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QImage *ritual_list_at_QImage_ptr(
    const QList<QImage *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QImage *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QImage_ptr(QList<QImage *> *self) {
  delete self;
}

//  QMap<QString, QImage>: QMap<QString, QImage>()
extern "C" Q_DECL_EXPORT
QMap<QString, QImage> *ritual_map_make_QMap_QString_QImage() {
  return new QMap<QString, QImage>();
}

//  QMap<QString, QImage>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QMap_QString_QImage(
    QMap<QString, QImage> *self,
    const QString *key,
    const QImage *value) {
  self->insert(*key, *value);
}

//  QMap<QString, QImage>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QMap_QString_QImage(
    const QMap<QString, QImage> *self) {
  return self->size();
}

//  QMap<QString, QImage>: the key at a place
extern "C" Q_DECL_EXPORT
QString *ritual_map_key_QMap_QString_QImage(
    const QMap<QString, QImage> *self,
    long long index) {
  return new QString(*std::next(self->keyBegin(), index));
}

//  QMap<QString, QImage>: the value at a place
extern "C" Q_DECL_EXPORT
QImage *ritual_map_value_QMap_QString_QImage(
    const QMap<QString, QImage> *self,
    long long index) {
  return new QImage(*std::next(self->constBegin(), index));
}

//  QMap<QString, QImage>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QMap_QString_QImage(
    const QMap<QString, QImage> *self,
    const QString *key) {
  return self->contains(*key);
}

//  QMap<QString, QImage>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QImage *ritual_map_get_QMap_QString_QImage(
    const QMap<QString, QImage> *self,
    const QString *key) {
  return new QImage(self->value(*key));
}

//  QMap<QString, QImage>: ~QMap()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QMap_QString_QImage(QMap<QString, QImage> *self) {
  delete self;
}

//  a QList<QRgb> a ritual of QImage gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QImage__QList_QRgb(QList<QRgb> *self) {
  delete self;
}

//  uchar *QImage::bits()
extern "C" Q_DECL_EXPORT
uchar *ritual_ZN6QImage4bitsEv(
    QImage *self) {
  return self->bits();
}

//  uchar *QImage::scanLine(int a0)
extern "C" Q_DECL_EXPORT
uchar *ritual_ZN6QImage8scanLineEi(
    QImage *self,
    int a0) {
  return self->scanLine(a0);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.



//  Added by hand on 2026-11-30: the rituals of QHash<int, QImage>, which the
//  cute class calls; written as the generator writes those of other maps.
#include <QtCore/qhash.h>
#include <iterator>

//  QHash<int, QImage>: QHash<int, QImage>()
extern "C" Q_DECL_EXPORT
QHash<int, QImage> *ritual_map_make_QHash_int_QImage() {
  return new QHash<int, QImage>();
}

//  QHash<int, QImage>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_int_QImage(
    QHash<int, QImage> *self,
    int key,
    const QImage *value) {
  self->insert(key, *value);
}

//  QHash<int, QImage>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_int_QImage(
    const QHash<int, QImage> *self) {
  return self->size();
}

//  QHash<int, QImage>: the key at a place
extern "C" Q_DECL_EXPORT
int ritual_map_key_QHash_int_QImage(
    const QHash<int, QImage> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QHash<int, QImage>: the value at a place
extern "C" Q_DECL_EXPORT
QImage *ritual_map_value_QHash_int_QImage(
    const QHash<int, QImage> *self,
    long long index) {
  return new QImage(*std::next(self->constBegin(), index));
}

//  QHash<int, QImage>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_int_QImage(
    const QHash<int, QImage> *self,
    int key) {
  return self->contains(key);
}

//  QHash<int, QImage>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QImage *ritual_map_get_QHash_int_QImage(
    const QHash<int, QImage> *self,
    int key) {
  return new QImage(self->value(key));
}

//  QHash<int, QImage>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_int_QImage(QHash<int, QImage> *self) {
  delete self;
}

//  Added by hand on 2026-11-30: the rituals of QMap<int, QImage>, which the
//  cute class calls; written as the generator writes those of other maps.
#include <QtCore/qmap.h>
#include <iterator>

//  QMap<int, QImage>: QMap<int, QImage>()
extern "C" Q_DECL_EXPORT
QMap<int, QImage> *ritual_map_make_QMap_int_QImage() {
  return new QMap<int, QImage>();
}

//  QMap<int, QImage>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QMap_int_QImage(
    QMap<int, QImage> *self,
    int key,
    const QImage *value) {
  self->insert(key, *value);
}

//  QMap<int, QImage>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QMap_int_QImage(
    const QMap<int, QImage> *self) {
  return self->size();
}

//  QMap<int, QImage>: the key at a place
extern "C" Q_DECL_EXPORT
int ritual_map_key_QMap_int_QImage(
    const QMap<int, QImage> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QMap<int, QImage>: the value at a place
extern "C" Q_DECL_EXPORT
QImage *ritual_map_value_QMap_int_QImage(
    const QMap<int, QImage> *self,
    long long index) {
  return new QImage(*std::next(self->constBegin(), index));
}

//  QMap<int, QImage>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QMap_int_QImage(
    const QMap<int, QImage> *self,
    int key) {
  return self->contains(key);
}

//  QMap<int, QImage>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QImage *ritual_map_get_QMap_int_QImage(
    const QMap<int, QImage> *self,
    int key) {
  return new QImage(self->value(key));
}

//  QMap<int, QImage>: ~QMap()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QMap_int_QImage(QMap<int, QImage> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QImage, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QImage() {
  return new QMetaType(QMetaType::fromType<QImage>());
}

//  the meta-object moc wrote for QImage, which Qt marks Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QImage() {
  return &QImage::staticMetaObject;
}

//  the QMetaType of QList<QImage>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QImage() {
  return new QMetaType(QMetaType::fromType<QList<QImage>>());
}

//  the QMetaSequence of QList<QImage>, as QMetaSequence::fromContainer gives
//      it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QImage() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QImage>>());
}

//  the QMetaType of QList<QImage *>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QImage_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QImage *>>());
}

//  the QMetaSequence of QList<QImage *>, as QMetaSequence::fromContainer
//      gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QImage_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QImage *>>());
}

//  the QMetaType of QHash<int, QImage>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_int_QImage() {
  return new QMetaType(QMetaType::fromType<QHash<int, QImage>>());
}

//  the QMetaAssociation of QHash<int, QImage>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_int_QImage() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<int, QImage>>());
}

//  the QMetaType of QMap<QString, QImage>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QMap_QString_QImage() {
  return new QMetaType(QMetaType::fromType<QMap<QString, QImage>>());
}

//  the QMetaAssociation of QMap<QString, QImage>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QMap_QString_QImage() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QMap<QString, QImage>>());
}

//  the QMetaType of QMap<int, QImage>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QMap_int_QImage() {
  return new QMetaType(QMetaType::fromType<QMap<int, QImage>>());
}

//  the QMetaAssociation of QMap<int, QImage>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QMap_int_QImage() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QMap<int, QImage>>());
}

//  Added by hand on 2026-12-15: the memory of Python a QImage was made
//  over. Every QImage, QPixmap and QVariant C++ copies of it reads that
//  memory, and Qt calls the cleanup function a QImage was made with once
//  the last of them is gone. A picture in Qt's QPixmapCache goes as the
//  program ends, when no Python is left to call. So Qt is handed a
//  function of C++, which calls Python's only while there is one.
#include <atomic>

static std::atomic<QImageCleanupFunction> cuteImageDrop{nullptr};

static void cuteImageCleanup(void *held) {
  if (QImageCleanupFunction drop = cuteImageDrop.load()) {
    drop(held);
  }
}

//  takes the function of Python that lets go of the memory, or nothing as
//      Python ends
extern "C" Q_DECL_EXPORT
void ritual_cute_image_set_drop(void *drop) {
  cuteImageDrop.store(reinterpret_cast<QImageCleanupFunction>(drop));
}

//  gives the address of the function Qt calls once the last QImage over the
//      memory is gone
extern "C" Q_DECL_EXPORT
void *ritual_cute_image_cleanup() {
  return reinterpret_cast<void *>(&cuteImageCleanup);
}

//  The memory of the pixels Qt made for a picture, shared by the QImages
//  over it and by the views Python reads it by: it goes with the last of
//  them. Qt lets a picture say who removes its pixels ('cleanupFunction'),
//  and 'own_data' that it does so itself.
struct CutePixels {
  std::atomic<int> users;
  uchar *data;
  size_t size;
};

static void cutePixelsDrop(void *held) {
  CutePixels *pixels = static_cast<CutePixels *>(held);
  if (pixels->users.fetch_sub(1) == 1) {
    QtPrivate::sizedFree(pixels->data, pixels->size);
    delete pixels;
  }
}

//  Counts one user more of the pixels a picture has now, and gives what
//  ritual_cute_image_drop_pixels takes back; null where they are not Qt's, or
//  there are none. A picture about to be written into gets pixels of its own
//  first, as by 'QImage::bits()'.
extern "C" Q_DECL_EXPORT
void *ritual_cute_image_share_pixels(QImage *self, bool writing) {
  if (writing) self->detach();
  QImageData *d = QImageData::get(*self);
  if (!d || !d->data) return nullptr;
  if (d->cleanupFunction == cutePixelsDrop) {
    CutePixels *pixels = static_cast<CutePixels *>(d->cleanupInfo);
    pixels->users.fetch_add(1);
    return pixels;
  }
  if (!d->own_data || d->cleanupFunction) return nullptr;
  CutePixels *pixels = new CutePixels{{2}, d->data, size_t(d->nbytes)};
  d->cleanupInfo = pixels;
  d->cleanupFunction = cutePixelsDrop;
  d->own_data = false;
  return pixels;
}

extern "C" Q_DECL_EXPORT
void ritual_cute_image_drop_pixels(void *held) { cutePixelsDrop(held); }

//  Under which number Python keeps the memory a picture is read from, or 0
//  where it is not Python's; see 'QImage._cuteOver'.
extern "C" Q_DECL_EXPORT
long long ritual_cute_image_memory_number(QImage *self) {
  const QImageData *d = QImageData::get(*self);
  if (!d || d->cleanupFunction != cuteImageCleanup) return 0;
  return static_cast<long long>(reinterpret_cast<quintptr>(d->cleanupInfo));
}
