//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qbmphandler_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#if !defined(QT_NO_IMAGEFORMAT_BMP)
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qbmphandler_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qimage.h>
#include <QtCore/qvariant.h>
#include <QtCore/qbytearray.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qbmphandler_p.h>
#ifndef QT_NO_IMAGEFORMAT_BMP
#include <QtGui/qimage.h>
#include <QtCore/qlist.h>
#include <QtCore/qvariant.h>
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

//  from src/gui/image/qbmphandler.cpp, line 45, as local:qbmphandler.cpp:BMP_FILEHDR_SIZE
#if !defined(QT_NO_IMAGEFORMAT_BMP)
const int BMP_FILEHDR_SIZE = 14;
#endif  // !defined(QT_NO_IMAGEFORMAT_BMP)

//  from src/gui/image/qbmphandler.cpp, line 62, as local:qbmphandler.cpp:BMP_OLD
#if !defined(QT_NO_IMAGEFORMAT_BMP)
const int BMP_OLD  = 12;
#endif  // !defined(QT_NO_IMAGEFORMAT_BMP)

//  from src/gui/image/qbmphandler.cpp, line 63, as local:qbmphandler.cpp:BMP_WIN
#if !defined(QT_NO_IMAGEFORMAT_BMP)
const int BMP_WIN  = 40;
#endif  // !defined(QT_NO_IMAGEFORMAT_BMP)

//  from src/gui/image/qbmphandler.cpp, line 65, as local:qbmphandler.cpp:BMP_WIN4
#if !defined(QT_NO_IMAGEFORMAT_BMP)
const int BMP_WIN4 = 108;
#endif  // !defined(QT_NO_IMAGEFORMAT_BMP)

//  from src/gui/image/qbmphandler.cpp, line 68, as local:qbmphandler.cpp:BMP_RGB
#if !defined(QT_NO_IMAGEFORMAT_BMP)
const int BMP_RGB  = 0;
#endif  // !defined(QT_NO_IMAGEFORMAT_BMP)

//  from src/gui/image/qbmphandler.cpp, line 71, as local:qbmphandler.cpp:BMP_BITFIELDS
#if !defined(QT_NO_IMAGEFORMAT_BMP)
const int BMP_BITFIELDS = 3;
#endif  // !defined(QT_NO_IMAGEFORMAT_BMP)

//  from src/gui/image/qbmphandler.cpp, line 72, as local:qbmphandler.cpp:BMP_ALPHABITFIELDS
#if !defined(QT_NO_IMAGEFORMAT_BMP)
const int BMP_ALPHABITFIELDS = 4;
#endif  // !defined(QT_NO_IMAGEFORMAT_BMP)

//  from src/gui/image/qbmphandler.cpp, line 139, as local:qbmphandler.cpp:calc_shift
#if !defined(QT_NO_IMAGEFORMAT_BMP)
static uint calc_shift(uint mask)
{
    uint result = 0;
    while ((mask >= 0x100) || (!(mask & 1) && mask)) {
        result++;
        mask >>= 1;
    }
    return result;
}
#endif  // !defined(QT_NO_IMAGEFORMAT_BMP)

//  from src/gui/image/qbmphandler.cpp, line 149, as local:qbmphandler.cpp:calc_scale
#if !defined(QT_NO_IMAGEFORMAT_BMP)
static uint calc_scale(uint low_mask)
{
    uint result = 8;
    while (low_mask && result) {
        result--;
        low_mask >>= 1;
    }
    return result;
}
#endif  // !defined(QT_NO_IMAGEFORMAT_BMP)

//  from src/gui/image/qbmphandler.cpp, line 702, as _ZNK11QBmpHandler7canReadEv
#if !defined(QT_NO_IMAGEFORMAT_BMP)
inline bool QBmpHandler::canRead() const
{
    if (m_format == BmpFormat && state == Ready && !canRead(device()))
        return false;

    if (state != Error) {
        setFormat(formatName());
        return true;
    }

    return false;
}
#endif  // !defined(QT_NO_IMAGEFORMAT_BMP)

//  from src/gui/image/qbmphandler.cpp, line 897, as _ZN11QBmpHandler9setOptionEN15QImageIOHandler11ImageOptionERK8QVariant
#if !defined(QT_NO_IMAGEFORMAT_BMP)
inline void QBmpHandler::setOption(ImageOption option, const QVariant &value)
{
    Q_UNUSED(option);
    Q_UNUSED(value);
}
#endif  // !defined(QT_NO_IMAGEFORMAT_BMP)

//  from src/gui/image/qbmphandler.cpp, line 856, as _ZNK11QBmpHandler14supportsOptionEN15QImageIOHandler11ImageOptionE
#if !defined(QT_NO_IMAGEFORMAT_BMP)
inline bool QBmpHandler::supportsOption(ImageOption option) const
{
    return option == Size
            || option == ImageFormat;
}
#endif  // !defined(QT_NO_IMAGEFORMAT_BMP)

//  from src/gui/image/qbmphandler.cpp, line 715, as _ZN11QBmpHandler7canReadEP9QIODevice
#if !defined(QT_NO_IMAGEFORMAT_BMP)
inline bool QBmpHandler::canRead(QIODevice *device)
{
    if (!device) {
        qWarning("QBmpHandler::canRead() called with 0 pointer");
        return false;
    }

    char head[2];
    if (device->peek(head, sizeof(head)) != sizeof(head))
        return false;

    return (qstrncmp(head, "BM", 2) == 0);
}
#endif  // !defined(QT_NO_IMAGEFORMAT_BMP)

//  from src/gui/image/qbmphandler.cpp, line 674, as _ZNK11QBmpHandler10formatNameEv
#if !defined(QT_NO_IMAGEFORMAT_BMP)
inline QByteArray QBmpHandler::formatName() const
{
    return m_format == BmpFormat ? "bmp" : "dib";
}
#endif  // !defined(QT_NO_IMAGEFORMAT_BMP)

//  from src/gui/image/qbmphandler.cpp, line 15, as local:qbmphandler.cpp:swapPixel01
#if !defined(QT_NO_IMAGEFORMAT_BMP)
static void swapPixel01(QImage *image)        // 1-bpp: swap 0 and 1 pixels
{
    qsizetype i;
    if (image->depth() == 1 && image->colorCount() == 2) {
        uint *p = (uint *)image->bits();
        qsizetype nbytes = static_cast<qsizetype>(image->sizeInBytes());
        for (i=0; i<nbytes/4; i++) {
            *p = ~*p;
            p++;
        }
        uchar *p2 = (uchar *)p;
        for (i=0; i<(nbytes&3); i++) {
            *p2 = ~*p2;
            p2++;
        }
        QRgb t = image->color(0);                // swap color 0 and 1
        image->setColor(0, image->color(1));
        image->setColor(1, t);
    }
}
#endif  // !defined(QT_NO_IMAGEFORMAT_BMP)

//  from src/gui/image/qbmphandler.cpp, line 69, as local:qbmphandler.cpp:BMP_RLE8
#if !defined(QT_NO_IMAGEFORMAT_BMP)
const int BMP_RLE8 = 1;
#endif  // !defined(QT_NO_IMAGEFORMAT_BMP)

//  from src/gui/image/qbmphandler.cpp, line 70, as local:qbmphandler.cpp:BMP_RLE4
#if !defined(QT_NO_IMAGEFORMAT_BMP)
const int BMP_RLE4 = 2;
#endif  // !defined(QT_NO_IMAGEFORMAT_BMP)

//  from src/gui/image/qbmphandler.cpp, line 159, as local:qbmphandler.cpp:apply_scale
#if !defined(QT_NO_IMAGEFORMAT_BMP)
static inline uint apply_scale(uint value, uint scale)
{
    if (!(scale & 0x07)) // return immediately if scale == 8 or 0
        return value;

    uint filled = 8 - scale;
    uint result = value << scale;

    do {
        result |= result >> filled;
        filled <<= 1;
    } while (filled < 8);

    return result;
}
#endif  // !defined(QT_NO_IMAGEFORMAT_BMP)

//  from src/gui/image/qbmphandler.cpp, line 209, as local:qbmphandler.cpp:read_dib_body
#if !defined(QT_NO_IMAGEFORMAT_BMP)
static bool read_dib_body(QDataStream &s, const BMP_INFOHDR &bi, qint64 datapos, qint64 startpos, QImage &image)
{
    QIODevice* d = s.device();
    if (d->atEnd())                                // end of stream/file
        return false;
#if 0
    qDebug("offset...........%lld", datapos);
    qDebug("startpos.........%lld", startpos);
    qDebug("biSize...........%d", bi.biSize);
    qDebug("biWidth..........%d", bi.biWidth);
    qDebug("biHeight.........%d", bi.biHeight);
    qDebug("biPlanes.........%d", bi.biPlanes);
    qDebug("biBitCount.......%d", bi.biBitCount);
    qDebug("biCompression....%d", bi.biCompression);
    qDebug("biSizeImage......%d", bi.biSizeImage);
    qDebug("biXPelsPerMeter..%d", bi.biXPelsPerMeter);
    qDebug("biYPelsPerMeter..%d", bi.biYPelsPerMeter);
    qDebug("biClrUsed........%d", bi.biClrUsed);
    qDebug("biClrImportant...%d", bi.biClrImportant);
#endif
    int w = bi.biWidth,         h = bi.biHeight,  nbits = bi.biBitCount;
    int t = bi.biSize,         comp = bi.biCompression;
    uint red_mask = 0;
    uint green_mask = 0;
    uint blue_mask = 0;
    uint alpha_mask = 0;
    uint red_shift = 0;
    uint green_shift = 0;
    uint blue_shift = 0;
    uint alpha_shift = 0;
    uint red_scale = 0;
    uint green_scale = 0;
    uint blue_scale = 0;
    uint alpha_scale = 0;
    bool bitfields = comp == BMP_BITFIELDS || comp == BMP_ALPHABITFIELDS;

    if (!d->isSequential())
        d->seek(startpos + bi.biSize); // goto start of colormap or masks

    if (bi.biSize >= BMP_WIN4) {
        red_mask = bi.biRedMask;
        green_mask = bi.biGreenMask;
        blue_mask = bi.biBlueMask;
        alpha_mask = bi.biAlphaMask;
    } else if (bitfields && (nbits == 16 || nbits == 32)) {
        if (d->read((char *)&red_mask, sizeof(red_mask)) != sizeof(red_mask))
            return false;
        if (d->read((char *)&green_mask, sizeof(green_mask)) != sizeof(green_mask))
            return false;
        if (d->read((char *)&blue_mask, sizeof(blue_mask)) != sizeof(blue_mask))
            return false;
        if (comp == BMP_ALPHABITFIELDS && d->read((char *)&alpha_mask, sizeof(alpha_mask)) != sizeof(alpha_mask))
            return false;
    }

    bool transp = bitfields || (comp == BMP_RGB && nbits == 32 && alpha_mask == 0xff000000);
    transp = transp && alpha_mask;

    int ncols = 0;
    int depth = 0;
    QImage::Format format;
    switch (nbits) {
        case 32:
        case 24:
        case 16:
            depth = 32;
            format = transp ? QImage::Format_ARGB32 : QImage::Format_RGB32;
            break;
        case 8:
        case 4:
            depth = 8;
            format = QImage::Format_Indexed8;
            break;
        case 1:
            depth = 1;
            format = QImage::Format_Mono;
            break;
        default:
            return false;
            break;
    }

    if (depth != 32) {
        ncols = bi.biClrUsed ? bi.biClrUsed : 1 << nbits;
        if (ncols < 1 || ncols > 256) // sanity check - don't run out of mem if color table is broken
            return false;
    }

    if (bi.biHeight < 0)
        h = -h;                  // support images with negative height

    if (!QImageIOHandler::allocateImage(QSize(w, h), format, &image))
        return false;
    image.fill(0);
    if (ncols > 0) {                                // read color table
        image.setColorCount(ncols);
        uchar rgb[4];
        int   rgb_len = t == BMP_OLD ? 3 : 4;
        for (int i=0; i<ncols; i++) {
            if (d->read((char *)rgb, rgb_len) != rgb_len)
                return false;
            image.setColor(i, qRgb(rgb[2],rgb[1],rgb[0]));
            if (d->atEnd())                        // truncated file
                return false;
        }
    } else if (bitfields && (nbits == 16 || nbits == 32)) {
        red_shift = calc_shift(red_mask);
        if (((red_mask >> red_shift) + 1) == 0)
            return false;
        red_scale = calc_scale(red_mask >> red_shift);
        green_shift = calc_shift(green_mask);
        if (((green_mask >> green_shift) + 1) == 0)
            return false;
        green_scale = calc_scale(green_mask >> green_shift);
        blue_shift = calc_shift(blue_mask);
        if (((blue_mask >> blue_shift) + 1) == 0)
            return false;
        blue_scale = calc_scale(blue_mask >> blue_shift);
        alpha_shift = calc_shift(alpha_mask);
        if (((alpha_mask >> alpha_shift) + 1) == 0)
            return false;
        alpha_scale = calc_scale(alpha_mask >> alpha_shift);
    } else if (comp == BMP_RGB && (nbits == 24 || nbits == 32)) {
        blue_mask = 0x000000ff;
        green_mask = 0x0000ff00;
        red_mask = 0x00ff0000;
        blue_shift = 0;
        green_shift = 8;
        red_shift = 16;
        blue_scale = green_scale = red_scale = 0;
        if (transp) {
            alpha_shift = calc_shift(alpha_mask);
            if (((alpha_mask >> alpha_shift) + 1) == 0)
                return false;
            alpha_scale = calc_scale(alpha_mask >> alpha_shift);
        }
    } else if (comp == BMP_RGB && nbits == 16) {
        blue_mask = 0x001f;
        green_mask = 0x03e0;
        red_mask = 0x7c00;
        blue_shift = 0;
        green_shift = 5;
        red_shift = 10;
        blue_scale = green_scale = red_scale = 3;
    }

    image.setDotsPerMeterX(bi.biXPelsPerMeter);
    image.setDotsPerMeterY(bi.biYPelsPerMeter);

#if 0
    qDebug("Rmask: %08x Rshift: %08x Rscale:%08x", red_mask, red_shift, red_scale);
    qDebug("Gmask: %08x Gshift: %08x Gscale:%08x", green_mask, green_shift, green_scale);
    qDebug("Bmask: %08x Bshift: %08x Bscale:%08x", blue_mask, blue_shift, blue_scale);
    qDebug("Amask: %08x Ashift: %08x Ascale:%08x", alpha_mask, alpha_shift, alpha_scale);
#endif

    if (datapos >= 0 && datapos > d->pos()) {
        if (!d->isSequential())
            d->seek(datapos); // start of image data
    }

    int             bpl = image.bytesPerLine();
    uchar *data = image.bits();

    if (nbits == 1) {                                // 1 bit BMP image
        while (--h >= 0) {
            if (d->read((char*)(data + h*bpl), bpl) != bpl)
                break;
        }
        if (ncols == 2 && qGray(image.color(0)) < qGray(image.color(1)))
            swapPixel01(&image);                // pixel 0 is white!
    }

    else if (nbits == 4) {                        // 4 bit BMP image
        int    buflen = ((w+7)/8)*4;
        uchar *buf    = new uchar[buflen];
        if (comp == BMP_RLE4) {                // run length compression
            int x=0, y=0, c, i;
            quint8 b;
            uchar *p = data + (h-1)*bpl;
            const uchar *endp = p + w;
            while (y < h) {
                if (!d->getChar((char *)&b))
                    break;
                if (b == 0) {                        // escape code
                    if (!d->getChar((char *)&b) || b == 1) {
                        y = h;                // exit loop
                    } else switch (b) {
                        case 0:                        // end of line
                            x = 0;
                            y++;
                            p = data + (h-y-1)*bpl;
                            break;
                        case 2:                        // delta (jump)
                        {
                            quint8 tmp = 0;
                            d->getChar((char *)&tmp);
                            x += tmp;
                            d->getChar((char *)&tmp);
                            y += tmp;
                        }

                            // Protection
                            if ((uint)x >= (uint)w)
                                x = w-1;
                            if ((uint)y >= (uint)h)
                                y = h-1;

                            p = data + (h-y-1)*bpl + x;
                            break;
                        default:                // absolute mode
                            // Protection
                            if (p + b > endp)
                                b = endp-p;

                            i = (c = b)/2;
                            while (i--) {
                                d->getChar((char *)&b);
                                *p++ = b >> 4;
                                *p++ = b & 0x0f;
                            }
                            if (c & 1) {
                                unsigned char tmp = 0;
                                d->getChar((char *)&tmp);
                                *p++ = tmp >> 4;
                            }
                            if ((((c & 3) + 1) & 2) == 2)
                                d->getChar(nullptr);        // align on word boundary
                            x += c;
                    }
                } else {                        // encoded mode
                    // Protection
                    if (p + b > endp)
                        b = endp-p;

                    i = (c = b)/2;
                    d->getChar((char *)&b);                // 2 pixels to be repeated
                    while (i--) {
                        *p++ = b >> 4;
                        *p++ = b & 0x0f;
                    }
                    if (c & 1)
                        *p++ = b >> 4;
                    x += c;
                }
            }
        } else if (comp == BMP_RGB) {                // no compression
            while (--h >= 0) {
                if (d->read((char*)buf,buflen) != buflen)
                    break;
                uchar *p = data + h*bpl;
                uchar *b = buf;
                for (int i=0; i<w/2; i++) {        // convert nibbles to bytes
                    *p++ = *b >> 4;
                    *p++ = *b++ & 0x0f;
                }
                if (w & 1)                        // the last nibble
                    *p = *b >> 4;
            }
        }
        delete [] buf;
    }

    else if (nbits == 8) {                        // 8 bit BMP image
        if (comp == BMP_RLE8) {                // run length compression
            int x=0, y=0;
            quint8 b;
            uchar *p = data + (h-1)*bpl;
            const uchar *endp = p + w;
            while (y < h) {
                if (!d->getChar((char *)&b))
                    break;
                if (b == 0) {                        // escape code
                    if (!d->getChar((char *)&b) || b == 1) {
                            y = h;                // exit loop
                    } else switch (b) {
                        case 0:                        // end of line
                            x = 0;
                            y++;
                            p = data + (h-y-1)*bpl;
                            break;
                        case 2:                        // delta (jump)
                            {
                                quint8 tmp = 0;
                                d->getChar((char *)&tmp);
                                x += tmp;
                                d->getChar((char *)&tmp);
                                y += tmp;
                            }

                            // Protection
                            if ((uint)x >= (uint)w)
                                x = w-1;
                            if ((uint)y >= (uint)h)
                                y = h-1;

                            p = data + (h-y-1)*bpl + x;
                            break;
                        default:                // absolute mode
                            // Protection
                            if (p + b > endp)
                                b = endp-p;

                            if (d->read((char *)p, b) != b)
                                return false;
                            if ((b & 1) == 1)
                                d->getChar(nullptr);        // align on word boundary
                            x += b;
                            p += b;
                    }
                } else {                        // encoded mode
                    // Protection
                    if (p + b > endp)
                        b = endp-p;

                    char tmp = 0;
                    d->getChar(&tmp);
                    memset(p, tmp, b); // repeat pixel
                    x += b;
                    p += b;
                }
            }
        } else if (comp == BMP_RGB) {                // uncompressed
            while (--h >= 0) {
                if (d->read((char *)data + h*bpl, bpl) != bpl)
                    break;
            }
        }
    }

    else if (nbits == 16 || nbits == 24 || nbits == 32) { // 16,24,32 bit BMP image
        QRgb *p;
        QRgb  *end;
        uchar *buf24 = new uchar[bpl];
        qint64 bpl24 = ((qint64(w)*nbits+31)/32)*4;
        uchar *b;
        int c;

        while (--h >= 0) {
            p = (QRgb *)(data + h*bpl);
            end = p + w;
            if (d->read((char *)buf24,bpl24) != bpl24)
                break;
            b = buf24;
            while (p < end) {
                c = *(uchar*)b | (*(uchar*)(b+1)<<8);
                if (nbits > 16)
                    c |= *(uchar*)(b+2)<<16;
                if (nbits > 24)
                    c |= *(uchar*)(b+3)<<24;
                *p++ = qRgba(apply_scale((c & red_mask) >> red_shift, red_scale),
                             apply_scale((c & green_mask) >> green_shift, green_scale),
                             apply_scale((c & blue_mask) >> blue_shift, blue_scale),
                             transp ? apply_scale((c & alpha_mask) >> alpha_shift, alpha_scale) : 0xff);
                b += nbits/8;
            }
        }
        delete[] buf24;
    }

    if (bi.biHeight < 0) {
        // Flip the image
        uchar *buf = new uchar[bpl];
        h = -bi.biHeight;
        for (int y = 0; y < h/2; ++y) {
            memcpy(buf, data + y*bpl, bpl);
            memcpy(data + y*bpl, data + (h-y-1)*bpl, bpl);
            memcpy(data + (h-y-1)*bpl, buf, bpl);
        }
        delete [] buf;
    }

    return true;
}
#endif  // !defined(QT_NO_IMAGEFORMAT_BMP)
//  -----------------------------------------------------------------------

//  bool QBmpHandler::canRead() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QBmpHandler7canReadEv(const QBmpHandler *self) {
  return self->canRead();
}

//  bool QBmpHandler::read(QImage *image)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QBmpHandler4readEP6QImage(QBmpHandler *self, QImage *image) {
  return self->read(image);
}

//  bool QBmpHandler::write(const QImage &image)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QBmpHandler5writeERK6QImage(
    QBmpHandler *self,
    const QImage *image) {
  return self->write(*image);
}

#if !defined(QT_NO_IMAGEFORMAT_BMP)
//  bool QBmpHandler::canRead(QIODevice *device)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QBmpHandler7canReadEP9QIODevice(QIODevice *device) {
  return QBmpHandler::canRead(device);
}
#endif  // !defined(QT_NO_IMAGEFORMAT_BMP)

//  QVariant QBmpHandler::option(ImageOption option) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK11QBmpHandler6optionEN15QImageIOHandler11ImageOptionE(
    const QBmpHandler *self,
    QImageIOHandler::ImageOption option) {
  return new QVariant(self->option(option));
}

//  void QBmpHandler::setOption(ImageOption option, const QVariant &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QBmpHandler9setOptionEN15QImageIOHandler11ImageOptionERK8QVariant(
    QBmpHandler *self,
    QImageIOHandler::ImageOption option,
    const QVariant *value) {
  self->setOption(option, *value);
}

//  bool QBmpHandler::supportsOption(ImageOption option) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QBmpHandler14supportsOptionEN15QImageIOHandler11ImageOptionE(
    const QBmpHandler *self,
    QImageIOHandler::ImageOption option) {
  return self->supportsOption(option);
}

#if !defined(QT_NO_IMAGEFORMAT_BMP)
//  QByteArray QBmpHandler::formatName() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK11QBmpHandler10formatNameEv(const QBmpHandler *self) {
  return new QByteArray(self->formatName());
}
#endif  // !defined(QT_NO_IMAGEFORMAT_BMP)

#if !defined(QT_NO_IMAGEFORMAT_BMP)
//  bool QBmpHandler::canRead() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK11QBmpHandler7canReadEv(const QBmpHandler *self) {
  return self->QBmpHandler::canRead();
}
#endif  // !defined(QT_NO_IMAGEFORMAT_BMP)

#if !defined(QT_NO_IMAGEFORMAT_BMP)
//  void QBmpHandler::setOption(ImageOption option, const QVariant &value)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN11QBmpHandler9setOptionEN15QImageIOHandler11ImageOptionERK8QVariant(
    QBmpHandler *self,
    QImageIOHandler::ImageOption option,
    const QVariant *value) {
  self->QBmpHandler::setOption(option, *value);
}
#endif  // !defined(QT_NO_IMAGEFORMAT_BMP)

#if !defined(QT_NO_IMAGEFORMAT_BMP)
//  bool QBmpHandler::supportsOption(ImageOption option) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK11QBmpHandler14supportsOptionEN15QImageIOHandler11ImageOptionE(
    const QBmpHandler *self,
    QImageIOHandler::ImageOption option) {
  return self->QBmpHandler::supportsOption(option);
}
#endif  // !defined(QT_NO_IMAGEFORMAT_BMP)

#endif  // !defined(QT_NO_IMAGEFORMAT_BMP)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_IMAGEFORMAT_BMP)

//  reads the data member const InternalFormat QBmpHandler::m_format
extern "C" Q_DECL_EXPORT
QBmpHandler::InternalFormat ritual_get_11QBmpHandler8m_format(
    QBmpHandler *self) {
  return self->m_format;
}

//  reads the data member State QBmpHandler::state
extern "C" Q_DECL_EXPORT
QBmpHandler::State ritual_get_11QBmpHandler5state(QBmpHandler *self) {
  return self->state;
}

//  writes the data member State QBmpHandler::state
extern "C" Q_DECL_EXPORT
void ritual_set_11QBmpHandler5state(
    QBmpHandler *self,
    QBmpHandler::State value) {
  self->state = value;
}

//  reads the data member BMP_FILEHDR QBmpHandler::fileHeader
extern "C" Q_DECL_EXPORT
BMP_FILEHDR *ritual_get_11QBmpHandler10fileHeader(QBmpHandler *self) {
  return &self->fileHeader;
}

//  writes the data member BMP_FILEHDR QBmpHandler::fileHeader
extern "C" Q_DECL_EXPORT
void ritual_set_11QBmpHandler10fileHeader(
    QBmpHandler *self,
    const BMP_FILEHDR *value) {
  self->fileHeader = *value;
}

//  reads the data member BMP_INFOHDR QBmpHandler::infoHeader
extern "C" Q_DECL_EXPORT
BMP_INFOHDR *ritual_get_11QBmpHandler10infoHeader(QBmpHandler *self) {
  return &self->infoHeader;
}

//  writes the data member BMP_INFOHDR QBmpHandler::infoHeader
extern "C" Q_DECL_EXPORT
void ritual_set_11QBmpHandler10infoHeader(
    QBmpHandler *self,
    const BMP_INFOHDR *value) {
  self->infoHeader = *value;
}

//  reads the data member qint64 QBmpHandler::startpos
extern "C" Q_DECL_EXPORT
qint64 ritual_get_11QBmpHandler8startpos(QBmpHandler *self) {
  return self->startpos;
}

//  writes the data member qint64 QBmpHandler::startpos
extern "C" Q_DECL_EXPORT
void ritual_set_11QBmpHandler8startpos(QBmpHandler *self, qint64 value) {
  self->startpos = value;
}

#endif  // !defined(QT_NO_IMAGEFORMAT_BMP)
