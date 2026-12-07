//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qpaintengine_raster_p.h, Qt 6.12.0. Edited by
//  hand on 2026-11-25: added by hand, instances of templates of the class:
//  3. Kept as it is when the generator runs again. Also added by hand on
//  2026-11-25, rituals for functions the generator leaves out: 2.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qpaintengine_raster_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qimage.h>
#include <QtGui/qcolor.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qglobal.h>
#include <QtCore/qmutex.h>
#include <QtGui/private/qrasterdefs_p.h>
#include <QtGui/private/qgrayraster_p.h>
#include <QtGui/qpainterpath.h>
#include <QtCore/qdebug.h>
#include <QtGui/qbitmap.h>
#include <QtGui/private/qmath_p.h>
#include <QtCore/qrandom.h>
#include <QtGui/private/qtextengine_p.h>
#include <QtGui/private/qfontengine_p.h>
#include <QtGui/private/qpixmap_raster_p.h>
#include <QtGui/private/qimage_p.h>
#include <QtGui/private/qstatictext_p.h>
#include <QtGui/private/qcosmeticstroker_p.h>
#include <QtGui/private/qdrawhelper_p.h>
#include <QtGui/private/qmemrotate_p.h>
#include <QtGui/private/qpixellayout_p.h>
#include <QtGui/private/qrgba64_p.h>
#include <QtGui/private/qpaintengine_raster_p.h>
#include <QtGui/private/qoutlinemapper_p.h>
#include <limits.h>
#include <algorithm>
#ifdef Q_OS_WIN
#  include <QtCore/qvarlengtharray.h>
#  include <QtGui/private/qfontengine_p.h>
#  include <QtCore/qt_windows.h>
#ifdef Q_OS_WIN64
#    include <malloc.h>
#  endif
#endif
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/gui/painting/qpaintengine_raster.cpp, line 3750, as _ZN13QRasterBufferD1Ev
inline QRasterBuffer::~QRasterBuffer()
{
}

//  from src/gui/painting/qpaintengine_raster.cpp, line 3754, as _ZN13QRasterBuffer4initEv
inline void QRasterBuffer::init()
{
    compositionMode = QPainter::CompositionMode_SourceOver;
    monoDestinationWithClut = false;
    destColor0 = 0;
    destColor1 = 0;
}

//  from src/gui/painting/qpaintengine_raster.cpp, line 3762, as _ZN13QRasterBuffer7prepareEP6QImage
inline QImage::Format QRasterBuffer::prepare(QImage *image)
{
    m_buffer = (uchar *)image->bits();
    m_width = qMin(QT_RASTER_COORD_LIMIT, image->width());
    m_height = qMin(QT_RASTER_COORD_LIMIT, image->height());
    bytes_per_pixel = image->depth()/8;
    bytes_per_line = image->bytesPerLine();

    format = image->format();
    colorSpace = image->colorSpace();
    if (image->depth() == 1 && image->colorTable().size() == 2) {
        monoDestinationWithClut = true;
        const QList<QRgb> colorTable = image->colorTable();
        destColor0 = qPremultiply(colorTable[0]);
        destColor1 = qPremultiply(colorTable[1]);
    }

    return format;
}

//  from src/gui/painting/qpaintengine_raster.cpp, line 3727, as _ZN13QRasterBuffer14colorizeBitmapERK6QImageRK6QColor
inline QImage QRasterBuffer::colorizeBitmap(const QImage &image, const QColor &color)
{
    Q_ASSERT(image.depth() == 1);

    const QImage sourceImage = image.convertToFormat(QImage::Format_MonoLSB);
    QImage dest = QImage(sourceImage.size(), QImage::Format_ARGB32_Premultiplied);
    if (sourceImage.isNull() || dest.isNull())
        return image; // we must have run out of memory

    QRgb fg = qPremultiply(color.rgba());
    QRgb bg = 0;

    int height = sourceImage.height();
    int width = sourceImage.width();
    for (int y=0; y<height; ++y) {
        const uchar *source = sourceImage.constScanLine(y);
        QRgb *target = reinterpret_cast<QRgb *>(dest.scanLine(y));
        for (int x=0; x < width; ++x)
            target[x] = (source[x>>3] >> (x&7)) & 1 ? fg : bg;
    }
    return dest;
}
//  -----------------------------------------------------------------------

//  QRasterBuffer::QRasterBuffer()
extern "C" Q_DECL_EXPORT
QRasterBuffer *ritual_ZN13QRasterBufferC1Ev() {
  return new QRasterBuffer();
}

//  QRasterBuffer::~QRasterBuffer()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QRasterBufferD1Ev(QRasterBuffer *self) {
  delete self;
}

//  void QRasterBuffer::init()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QRasterBuffer4initEv(QRasterBuffer *self) {
  self->init();
}

//  QImage::Format QRasterBuffer::prepare(QImage *image)
extern "C" Q_DECL_EXPORT
QImage::Format ritual_ZN13QRasterBuffer7prepareEP6QImage(
    QRasterBuffer *self,
    QImage *image) {
  return self->prepare(image);
}

//  int QRasterBuffer::width() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13QRasterBuffer5widthEv(const QRasterBuffer *self) {
  return self->width();
}

//  int QRasterBuffer::height() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13QRasterBuffer6heightEv(const QRasterBuffer *self) {
  return self->height();
}

//  qsizetype QRasterBuffer::bytesPerLine() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK13QRasterBuffer12bytesPerLineEv(
    const QRasterBuffer *self) {
  return self->bytesPerLine();
}

//  int QRasterBuffer::bytesPerPixel() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13QRasterBuffer13bytesPerPixelEv(const QRasterBuffer *self) {
  return self->bytesPerPixel();
}

//  QImage QRasterBuffer::colorizeBitmap(const QImage &image, const QColor
//      &color)
extern "C" Q_DECL_EXPORT
QImage *ritual_ZN13QRasterBuffer14colorizeBitmapERK6QImageRK6QColor(
    QRasterBuffer *self,
    const QImage *image,
    const QColor *color) {
  return new QImage(self->colorizeBitmap(*image, *color));
}

//  int QRasterBuffer::stride<unsigned char>()
extern "C" Q_DECL_EXPORT
int ritual_ZN13QRasterBuffer6strideIhEEiv(QRasterBuffer *self) {
  return self->stride<unsigned char>();
}

//  int QRasterBuffer::stride<unsigned short>()
extern "C" Q_DECL_EXPORT
int ritual_ZN13QRasterBuffer6strideItEEiv(QRasterBuffer *self) {
  return self->stride<unsigned short>();
}

//  int QRasterBuffer::stride<unsigned int>()
extern "C" Q_DECL_EXPORT
int ritual_ZN13QRasterBuffer6strideIjEEiv(QRasterBuffer *self) {
  return self->stride<unsigned int>();
}

//  uchar *QRasterBuffer::scanLine(int y)
extern "C" Q_DECL_EXPORT
uchar *ritual_ZN13QRasterBuffer8scanLineEi(
    QRasterBuffer *self,
    int y) {
  return self->scanLine(y);
}

//  uchar *QRasterBuffer::buffer() const
extern "C" Q_DECL_EXPORT
uchar *ritual_ZNK13QRasterBuffer6bufferEv(
    const QRasterBuffer *self) {
  return self->buffer();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qcolorspace.h>

//  QRasterBuffer::QRasterBuffer(const QRasterBuffer &other)
extern "C" Q_DECL_EXPORT
QRasterBuffer *ritual_ZN13QRasterBufferC1ERKS_(const QRasterBuffer *other) {
  return new QRasterBuffer(*other);
}

//  reads the data member bool QRasterBuffer::monoDestinationWithClut
extern "C" Q_DECL_EXPORT
bool ritual_get_13QRasterBuffer23monoDestinationWithClut(
    QRasterBuffer *self) {
  return self->monoDestinationWithClut;
}

//  writes the data member bool QRasterBuffer::monoDestinationWithClut
extern "C" Q_DECL_EXPORT
void ritual_set_13QRasterBuffer23monoDestinationWithClut(
    QRasterBuffer *self,
    bool value) {
  self->monoDestinationWithClut = value;
}

//  reads the data member QRgb QRasterBuffer::destColor0
extern "C" Q_DECL_EXPORT
QRgb ritual_get_13QRasterBuffer10destColor0(QRasterBuffer *self) {
  return self->destColor0;
}

//  writes the data member QRgb QRasterBuffer::destColor0
extern "C" Q_DECL_EXPORT
void ritual_set_13QRasterBuffer10destColor0(
    QRasterBuffer *self,
    QRgb value) {
  self->destColor0 = value;
}

//  reads the data member QRgb QRasterBuffer::destColor1
extern "C" Q_DECL_EXPORT
QRgb ritual_get_13QRasterBuffer10destColor1(QRasterBuffer *self) {
  return self->destColor1;
}

//  writes the data member QRgb QRasterBuffer::destColor1
extern "C" Q_DECL_EXPORT
void ritual_set_13QRasterBuffer10destColor1(
    QRasterBuffer *self,
    QRgb value) {
  self->destColor1 = value;
}

//  reads the data member QPainter::CompositionMode
//      QRasterBuffer::compositionMode
extern "C" Q_DECL_EXPORT
QPainter::CompositionMode ritual_get_13QRasterBuffer15compositionMode(
    QRasterBuffer *self) {
  return self->compositionMode;
}

//  writes the data member QPainter::CompositionMode
//      QRasterBuffer::compositionMode
extern "C" Q_DECL_EXPORT
void ritual_set_13QRasterBuffer15compositionMode(
    QRasterBuffer *self,
    QPainter::CompositionMode value) {
  self->compositionMode = value;
}

//  reads the data member QImage::Format QRasterBuffer::format
extern "C" Q_DECL_EXPORT
QImage::Format ritual_get_13QRasterBuffer6format(QRasterBuffer *self) {
  return self->format;
}

//  writes the data member QImage::Format QRasterBuffer::format
extern "C" Q_DECL_EXPORT
void ritual_set_13QRasterBuffer6format(
    QRasterBuffer *self,
    QImage::Format value) {
  self->format = value;
}

//  reads the data member QColorSpace QRasterBuffer::colorSpace
extern "C" Q_DECL_EXPORT
QColorSpace *ritual_get_13QRasterBuffer10colorSpace(QRasterBuffer *self) {
  return &self->colorSpace;
}

//  writes the data member QColorSpace QRasterBuffer::colorSpace
extern "C" Q_DECL_EXPORT
void ritual_set_13QRasterBuffer10colorSpace(
    QRasterBuffer *self,
    const QColorSpace *value) {
  self->colorSpace = *value;
}

//  reads the data member int QRasterBuffer::m_width
extern "C" Q_DECL_EXPORT
int ritual_get_13QRasterBuffer7m_width(QRasterBuffer *self) {
  return self->m_width;
}

//  writes the data member int QRasterBuffer::m_width
extern "C" Q_DECL_EXPORT
void ritual_set_13QRasterBuffer7m_width(QRasterBuffer *self, int value) {
  self->m_width = value;
}

//  reads the data member int QRasterBuffer::m_height
extern "C" Q_DECL_EXPORT
int ritual_get_13QRasterBuffer8m_height(QRasterBuffer *self) {
  return self->m_height;
}

//  writes the data member int QRasterBuffer::m_height
extern "C" Q_DECL_EXPORT
void ritual_set_13QRasterBuffer8m_height(QRasterBuffer *self, int value) {
  self->m_height = value;
}

//  reads the data member qsizetype QRasterBuffer::bytes_per_line
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_13QRasterBuffer14bytes_per_line(QRasterBuffer *self) {
  return self->bytes_per_line;
}

//  writes the data member qsizetype QRasterBuffer::bytes_per_line
extern "C" Q_DECL_EXPORT
void ritual_set_13QRasterBuffer14bytes_per_line(
    QRasterBuffer *self,
    qsizetype value) {
  self->bytes_per_line = value;
}

//  reads the data member int QRasterBuffer::bytes_per_pixel
extern "C" Q_DECL_EXPORT
int ritual_get_13QRasterBuffer15bytes_per_pixel(QRasterBuffer *self) {
  return self->bytes_per_pixel;
}

//  writes the data member int QRasterBuffer::bytes_per_pixel
extern "C" Q_DECL_EXPORT
void ritual_set_13QRasterBuffer15bytes_per_pixel(
    QRasterBuffer *self,
    int value) {
  self->bytes_per_pixel = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRasterBuffer, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRasterBuffer() {
  return new QMetaType(QMetaType::fromType<QRasterBuffer>());
}
