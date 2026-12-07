//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qimage_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qimage_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qsize.h>
#include <QtGui/qimage.h>

//  QImageData::QImageData()
extern "C" Q_DECL_EXPORT
QImageData *ritual_ZN10QImageDataC1Ev() {
  return new QImageData();
}

//  QImageData::~QImageData()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QImageDataD1Ev(QImageData *self) {
  delete self;
}

//  QImageData *QImageData::create(const QSize &size, QImage::Format format)
extern "C" Q_DECL_EXPORT
QImageData *ritual_ZN10QImageData6createERK5QSizeN6QImage6FormatE(
    const QSize *size,
    QImage::Format format) {
  return QImageData::create(*size, format);
}

//  QImageData *QImageData::create(uchar *data, int w, int h, qsizetype bpl,
//      QImage::Format format, bool readOnly, QImageCleanupFunction
//      cleanupFunction, void *cleanupInfo)
extern "C" Q_DECL_EXPORT
QImageData *ritual_ZN10QImageData6createEPhiixN6QImage6FormatEbPFvPvES3_(
    uchar *data,
    int w,
    int h,
    qsizetype bpl,
    QImage::Format format,
    bool readOnly,
    void *cleanupFunction,
    void *cleanupInfo) {
  return QImageData::create(
      data,
      w,
      h,
      bpl,
      format,
      readOnly,
      reinterpret_cast<QImageCleanupFunction>(cleanupFunction),
      cleanupInfo);
}

//  QImageData *QImageData::get(QImage &img)
extern "C" Q_DECL_EXPORT
QImageData *ritual_ZN10QImageData3getER6QImage(QImage *img) {
  return QImageData::get(*img);
}

//  const QImageData *QImageData::get(const QImage &img)
extern "C" Q_DECL_EXPORT
const QImageData *ritual_ZN10QImageData3getERK6QImage(const QImage *img) {
  return QImageData::get(*img);
}

//  bool QImageData::checkForAlphaPixels() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QImageData19checkForAlphaPixelsEv(const QImageData *self) {
  return self->checkForAlphaPixels();
}

//  bool QImageData::convertInPlace(QImage::Format newFormat,
//      Qt::ImageConversionFlags a1)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10QImageData14convertInPlaceEN6QImage6FormatE6QFlagsIN2Qt19ImageConversionFlagEE(
    QImageData *self,
    QImage::Format newFormat,
    int a1) {
  return self->convertInPlace(
      newFormat,
      QFlags<Qt::ImageConversionFlag>::fromInt(a1));
}

//  bool QImageData::doImageIO(const QImage *image, QImageWriter *io, int
//      quality) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QImageData9doImageIOEPK6QImageP12QImageWriteri(
    const QImageData *self,
    const QImage *image,
    QImageWriter *io,
    int quality) {
  return self->doImageIO(image, io, quality);
}

//  ImageSizeParameters QImageData::calculateImageParameters(qsizetype width,
//      qsizetype height, qsizetype depth)
extern "C" Q_DECL_EXPORT
QImageData::ImageSizeParameters *ritual_ZN10QImageData24calculateImageParametersExxx(
    qsizetype width,
    qsizetype height,
    qsizetype depth) {
  return new QImageData::ImageSizeParameters(
      QImageData::calculateImageParameters(
          width,
          height,
          depth));
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qatomic.h>
#include <QtCore/qpoint.h>
#include <QtGui/qcolorspace.h>
#include <QtCore/qlist.h>

//  QImageData::QImageData(const QImageData &other)
extern "C" Q_DECL_EXPORT
QImageData *ritual_ZN10QImageDataC1ERKS_(const QImageData *other) {
  return new QImageData(*other);
}

//  reads the data member QAtomicInt QImageData::ref
extern "C" Q_DECL_EXPORT
QAtomicInt *ritual_get_10QImageData3ref(QImageData *self) {
  return &self->ref;
}

//  writes the data member QAtomicInt QImageData::ref
extern "C" Q_DECL_EXPORT
void ritual_set_10QImageData3ref(QImageData *self, const QAtomicInt *value) {
  self->ref = *value;
}

//  reads the data member int QImageData::width
extern "C" Q_DECL_EXPORT
int ritual_get_10QImageData5width(QImageData *self) {
  return self->width;
}

//  writes the data member int QImageData::width
extern "C" Q_DECL_EXPORT
void ritual_set_10QImageData5width(QImageData *self, int value) {
  self->width = value;
}

//  reads the data member int QImageData::height
extern "C" Q_DECL_EXPORT
int ritual_get_10QImageData6height(QImageData *self) {
  return self->height;
}

//  writes the data member int QImageData::height
extern "C" Q_DECL_EXPORT
void ritual_set_10QImageData6height(QImageData *self, int value) {
  self->height = value;
}

//  reads the data member int QImageData::depth
extern "C" Q_DECL_EXPORT
int ritual_get_10QImageData5depth(QImageData *self) {
  return self->depth;
}

//  writes the data member int QImageData::depth
extern "C" Q_DECL_EXPORT
void ritual_set_10QImageData5depth(QImageData *self, int value) {
  self->depth = value;
}

//  reads the data member qsizetype QImageData::nbytes
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_10QImageData6nbytes(QImageData *self) {
  return self->nbytes;
}

//  writes the data member qsizetype QImageData::nbytes
extern "C" Q_DECL_EXPORT
void ritual_set_10QImageData6nbytes(QImageData *self, qsizetype value) {
  self->nbytes = value;
}

//  reads the data member qreal QImageData::devicePixelRatio
extern "C" Q_DECL_EXPORT
qreal ritual_get_10QImageData16devicePixelRatio(QImageData *self) {
  return self->devicePixelRatio;
}

//  writes the data member qreal QImageData::devicePixelRatio
extern "C" Q_DECL_EXPORT
void ritual_set_10QImageData16devicePixelRatio(
    QImageData *self,
    qreal value) {
  self->devicePixelRatio = value;
}

//  reads the data member QList<QRgb> QImageData::colortable
extern "C" Q_DECL_EXPORT
QList<unsigned int> *ritual_get_10QImageData10colortable(QImageData *self) {
  return &self->colortable;
}

//  writes the data member QList<QRgb> QImageData::colortable
extern "C" Q_DECL_EXPORT
void ritual_set_10QImageData10colortable(
    QImageData *self,
    const QList<unsigned int> *value) {
  self->colortable = *value;
}

//  reads the data member QImage::Format QImageData::format
extern "C" Q_DECL_EXPORT
QImage::Format ritual_get_10QImageData6format(QImageData *self) {
  return self->format;
}

//  writes the data member QImage::Format QImageData::format
extern "C" Q_DECL_EXPORT
void ritual_set_10QImageData6format(QImageData *self, QImage::Format value) {
  self->format = value;
}

//  reads the data member qsizetype QImageData::bytes_per_line
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_10QImageData14bytes_per_line(QImageData *self) {
  return self->bytes_per_line;
}

//  writes the data member qsizetype QImageData::bytes_per_line
extern "C" Q_DECL_EXPORT
void ritual_set_10QImageData14bytes_per_line(
    QImageData *self,
    qsizetype value) {
  self->bytes_per_line = value;
}

//  reads the data member int QImageData::ser_no
extern "C" Q_DECL_EXPORT
int ritual_get_10QImageData6ser_no(QImageData *self) {
  return self->ser_no;
}

//  writes the data member int QImageData::ser_no
extern "C" Q_DECL_EXPORT
void ritual_set_10QImageData6ser_no(QImageData *self, int value) {
  self->ser_no = value;
}

//  reads the data member int QImageData::detach_no
extern "C" Q_DECL_EXPORT
int ritual_get_10QImageData9detach_no(QImageData *self) {
  return self->detach_no;
}

//  writes the data member int QImageData::detach_no
extern "C" Q_DECL_EXPORT
void ritual_set_10QImageData9detach_no(QImageData *self, int value) {
  self->detach_no = value;
}

//  reads the data member qreal QImageData::dpmx
extern "C" Q_DECL_EXPORT
qreal ritual_get_10QImageData4dpmx(QImageData *self) {
  return self->dpmx;
}

//  writes the data member qreal QImageData::dpmx
extern "C" Q_DECL_EXPORT
void ritual_set_10QImageData4dpmx(QImageData *self, qreal value) {
  self->dpmx = value;
}

//  reads the data member qreal QImageData::dpmy
extern "C" Q_DECL_EXPORT
qreal ritual_get_10QImageData4dpmy(QImageData *self) {
  return self->dpmy;
}

//  writes the data member qreal QImageData::dpmy
extern "C" Q_DECL_EXPORT
void ritual_set_10QImageData4dpmy(QImageData *self, qreal value) {
  self->dpmy = value;
}

//  reads the data member QPoint QImageData::offset
extern "C" Q_DECL_EXPORT
QPoint *ritual_get_10QImageData6offset(QImageData *self) {
  return &self->offset;
}

//  writes the data member QPoint QImageData::offset
extern "C" Q_DECL_EXPORT
void ritual_set_10QImageData6offset(QImageData *self, const QPoint *value) {
  self->offset = *value;
}

//  reads the data member uint QImageData::own_data
extern "C" Q_DECL_EXPORT
uint ritual_get_10QImageData8own_data(QImageData *self) {
  return self->own_data;
}

//  writes the data member uint QImageData::own_data
extern "C" Q_DECL_EXPORT
void ritual_set_10QImageData8own_data(QImageData *self, uint value) {
  self->own_data = value;
}

//  reads the data member uint QImageData::ro_data
extern "C" Q_DECL_EXPORT
uint ritual_get_10QImageData7ro_data(QImageData *self) {
  return self->ro_data;
}

//  writes the data member uint QImageData::ro_data
extern "C" Q_DECL_EXPORT
void ritual_set_10QImageData7ro_data(QImageData *self, uint value) {
  self->ro_data = value;
}

//  reads the data member uint QImageData::has_alpha_clut
extern "C" Q_DECL_EXPORT
uint ritual_get_10QImageData14has_alpha_clut(QImageData *self) {
  return self->has_alpha_clut;
}

//  writes the data member uint QImageData::has_alpha_clut
extern "C" Q_DECL_EXPORT
void ritual_set_10QImageData14has_alpha_clut(QImageData *self, uint value) {
  self->has_alpha_clut = value;
}

//  reads the data member uint QImageData::is_cached
extern "C" Q_DECL_EXPORT
uint ritual_get_10QImageData9is_cached(QImageData *self) {
  return self->is_cached;
}

//  writes the data member uint QImageData::is_cached
extern "C" Q_DECL_EXPORT
void ritual_set_10QImageData9is_cached(QImageData *self, uint value) {
  self->is_cached = value;
}

//  reads the data member QImageCleanupFunction QImageData::cleanupFunction
extern "C" Q_DECL_EXPORT
void *ritual_get_10QImageData15cleanupFunction(QImageData *self) {
  return reinterpret_cast<void *>(self->cleanupFunction);
}

//  writes the data member QImageCleanupFunction QImageData::cleanupFunction
extern "C" Q_DECL_EXPORT
void ritual_set_10QImageData15cleanupFunction(
    QImageData *self,
    void *value) {
  self->cleanupFunction = reinterpret_cast<QImageCleanupFunction>(value);
}

//  reads the data member void * QImageData::cleanupInfo
extern "C" Q_DECL_EXPORT
void *ritual_get_10QImageData11cleanupInfo(QImageData *self) {
  return self->cleanupInfo;
}

//  writes the data member void * QImageData::cleanupInfo
extern "C" Q_DECL_EXPORT
void ritual_set_10QImageData11cleanupInfo(QImageData *self, void *value) {
  self->cleanupInfo = value;
}

//  reads the data member QPaintEngine * QImageData::paintEngine
extern "C" Q_DECL_EXPORT
QPaintEngine *ritual_get_10QImageData11paintEngine(QImageData *self) {
  return self->paintEngine;
}

//  writes the data member QPaintEngine * QImageData::paintEngine
extern "C" Q_DECL_EXPORT
void ritual_set_10QImageData11paintEngine(
    QImageData *self,
    QPaintEngine *value) {
  self->paintEngine = value;
}

//  reads the data member QColorSpace QImageData::colorSpace
extern "C" Q_DECL_EXPORT
QColorSpace *ritual_get_10QImageData10colorSpace(QImageData *self) {
  return &self->colorSpace;
}

//  writes the data member QColorSpace QImageData::colorSpace
extern "C" Q_DECL_EXPORT
void ritual_set_10QImageData10colorSpace(
    QImageData *self,
    const QColorSpace *value) {
  self->colorSpace = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  reads the data member QMap<QString, QString> QImageData::text
extern "C" Q_DECL_EXPORT
QMap<QString, QString> *ritual_get_10QImageData4text(QImageData *self) {
  return &self->text;
}

//  writes the data member QMap<QString, QString> QImageData::text
extern "C" Q_DECL_EXPORT
void ritual_set_10QImageData4text(
    QImageData *self,
    const QMap<QString, QString> *value) {
  self->text = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QImageData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QImageData() {
  return new QMetaType(QMetaType::fromType<QImageData>());
}
