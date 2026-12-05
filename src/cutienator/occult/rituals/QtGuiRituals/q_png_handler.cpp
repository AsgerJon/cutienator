//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qpnghandler_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25: the includes of 'png.h' and
//  'pngconf.h', taken with Qt's code from qpnghandler.cpp, stand under
//  '__has_include(<png.h>)', because a Qt that builds its own libpng
//  into QtGui may leave no 'png.h' on the include path (the
//  Apple-silicon Mac had none), and no code here uses libpng. Kept as
//  it is when the generator runs again.
#include <QtGui/qtguiglobal.h>
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(png)
#if !defined(QT_NO_IMAGEFORMAT_PNG)
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qpnghandler_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qimage.h>
#include <QtCore/qvariant.h>
#include <QtCore/qrect.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qpnghandler_p.h>
#ifndef QT_NO_IMAGEFORMAT_PNG
#include <QtCore/qcoreapplication.h>
#include <QtCore/qdebug.h>
#include <QtCore/qiodevice.h>
#include <QtGui/qimage.h>
#include <QtCore/qloggingcategory.h>
#include <QtCore/qvariant.h>
#include <QtGui/private/qimage_p.h> // for qt_getImageText
#include <QtGui/qcolorspace.h>
#include <QtGui/private/qcolorspace_p.h>
#if __has_include(<png.h>)
#include <png.h>
#include <pngconf.h>
#endif  // __has_include(<png.h>)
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

//  from src/gui/image/qpnghandler.cpp, line 1076, as _ZNK11QPngHandler14supportsOptionEN15QImageIOHandler11ImageOptionE
#if !defined(QT_NO_IMAGEFORMAT_PNG)
inline bool QPngHandler::supportsOption(ImageOption option) const
{
    return option == Gamma
        || option == Description
        || option == ImageFormat
        || option == Quality
        || option == CompressionRatio
        || option == Size;
}
#endif  // !defined(QT_NO_IMAGEFORMAT_PNG)
//  -----------------------------------------------------------------------

//  A QPngHandler that Python can take functions over in. Every QPngHandler
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_IMAGEFORMAT_PNG)
typedef bool (*CuteQPngHandlerCall0)(const void *, int *);
#endif  // !defined(QT_NO_IMAGEFORMAT_PNG)
#if !defined(QT_NO_IMAGEFORMAT_PNG)
typedef bool (*CuteQPngHandlerCall1)(const void *, QImage *, int *);
#endif  // !defined(QT_NO_IMAGEFORMAT_PNG)
#if !defined(QT_NO_IMAGEFORMAT_PNG)
typedef bool (*CuteQPngHandlerCall2)(const void *, const QImage *, int *);
#endif  // !defined(QT_NO_IMAGEFORMAT_PNG)
#if !defined(QT_NO_IMAGEFORMAT_PNG)
typedef const QVariant * (*CuteQPngHandlerCall3)(const void *, int, int *);
#endif  // !defined(QT_NO_IMAGEFORMAT_PNG)
#if !defined(QT_NO_IMAGEFORMAT_PNG)
typedef void (*CuteQPngHandlerCall4)(const void *, int, const QVariant *, int *);
#endif  // !defined(QT_NO_IMAGEFORMAT_PNG)
#if !defined(QT_NO_IMAGEFORMAT_PNG)
typedef bool (*CuteQPngHandlerCall5)(const void *, int, int *);
#endif  // !defined(QT_NO_IMAGEFORMAT_PNG)
typedef bool (*CuteQPngHandlerCall6)(const void *, int *);
typedef bool (*CuteQPngHandlerCall7)(const void *, int, int *);
typedef int (*CuteQPngHandlerCall8)(const void *, int *);
typedef int (*CuteQPngHandlerCall9)(const void *, int *);
typedef int (*CuteQPngHandlerCall10)(const void *, int *);
typedef int (*CuteQPngHandlerCall11)(const void *, int *);
typedef const QRect * (*CuteQPngHandlerCall12)(const void *, int *);
class CuteQPngHandler : public QPngHandler {
public:
  using QPngHandler::QPngHandler;
  void *taken[13] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_IMAGEFORMAT_PNG)
    if (!std::strcmp(key, "_ZNK15QImageIOHandler7canReadEv")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_IMAGEFORMAT_PNG)
#if !defined(QT_NO_IMAGEFORMAT_PNG)
    if (!std::strcmp(key, "_ZN15QImageIOHandler4readEP6QImage")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_IMAGEFORMAT_PNG)
#if !defined(QT_NO_IMAGEFORMAT_PNG)
    if (!std::strcmp(key, "_ZN15QImageIOHandler5writeERK6QImage")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_IMAGEFORMAT_PNG)
#if !defined(QT_NO_IMAGEFORMAT_PNG)
    if (!std::strcmp(key, "_ZNK15QImageIOHandler6optionENS_11ImageOptionE")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_IMAGEFORMAT_PNG)
#if !defined(QT_NO_IMAGEFORMAT_PNG)
    if (!std::strcmp(key, "_ZN15QImageIOHandler9setOptionENS_11ImageOptionERK8QVariant")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_IMAGEFORMAT_PNG)
#if !defined(QT_NO_IMAGEFORMAT_PNG)
    if (!std::strcmp(key, "_ZNK15QImageIOHandler14supportsOptionENS_11ImageOptionE")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_IMAGEFORMAT_PNG)
    if (!std::strcmp(key, "_ZN15QImageIOHandler15jumpToNextImageEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QImageIOHandler11jumpToImageEi")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK15QImageIOHandler9loopCountEv")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK15QImageIOHandler10imageCountEv")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK15QImageIOHandler14nextImageDelayEv")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK15QImageIOHandler18currentImageNumberEv")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK15QImageIOHandler16currentImageRectEv")) {
      taken[12] = call;
      return true;
    }
    return false;
  }

#if !defined(QT_NO_IMAGEFORMAT_PNG)
  //  bool QPngHandler::canRead() const
  bool canRead() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQPngHandlerCall0 call = reinterpret_cast<CuteQPngHandlerCall0>(taken[0]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QPngHandler::canRead();
  }
#endif  // !defined(QT_NO_IMAGEFORMAT_PNG)

#if !defined(QT_NO_IMAGEFORMAT_PNG)
  //  bool QPngHandler::read(QImage *image)
  bool read(QImage *image) override {
    if (taken[1]) {
      int handled = 0;
      CuteQPngHandlerCall1 call = reinterpret_cast<CuteQPngHandlerCall1>(taken[1]);
      bool given = call(this, image, &handled);
      if (handled) return given;
    }
    return QPngHandler::read(image);
  }
#endif  // !defined(QT_NO_IMAGEFORMAT_PNG)

#if !defined(QT_NO_IMAGEFORMAT_PNG)
  //  bool QPngHandler::write(const QImage &image)
  bool write(const QImage &image) override {
    if (taken[2]) {
      int handled = 0;
      CuteQPngHandlerCall2 call = reinterpret_cast<CuteQPngHandlerCall2>(taken[2]);
      bool given = call(this, &image, &handled);
      if (handled) return given;
    }
    return QPngHandler::write(image);
  }
#endif  // !defined(QT_NO_IMAGEFORMAT_PNG)

#if !defined(QT_NO_IMAGEFORMAT_PNG)
  //  QVariant QPngHandler::option(ImageOption option) const
  QVariant option(QImageIOHandler::ImageOption option) const override {
    if (taken[3]) {
      int handled = 0;
      CuteQPngHandlerCall3 call = reinterpret_cast<CuteQPngHandlerCall3>(taken[3]);
      const QVariant * given = call(this, static_cast<int>(option), &handled);
      if (handled && given) return *given;
    }
    return QPngHandler::option(option);
  }
#endif  // !defined(QT_NO_IMAGEFORMAT_PNG)

#if !defined(QT_NO_IMAGEFORMAT_PNG)
  //  void QPngHandler::setOption(ImageOption option, const QVariant
  //      &value)
  void setOption(
      QImageIOHandler::ImageOption option,
      const QVariant &value) override {
    if (taken[4]) {
      int handled = 0;
      CuteQPngHandlerCall4 call = reinterpret_cast<CuteQPngHandlerCall4>(taken[4]);
      call(this, static_cast<int>(option), &value, &handled);
      if (handled) return;
    }
    QPngHandler::setOption(option, value);
  }
#endif  // !defined(QT_NO_IMAGEFORMAT_PNG)

#if !defined(QT_NO_IMAGEFORMAT_PNG)
  //  bool QPngHandler::supportsOption(ImageOption option) const
  bool supportsOption(QImageIOHandler::ImageOption option) const override {
    if (taken[5]) {
      int handled = 0;
      CuteQPngHandlerCall5 call = reinterpret_cast<CuteQPngHandlerCall5>(taken[5]);
      bool given = call(this, static_cast<int>(option), &handled);
      if (handled) return given;
    }
    return QPngHandler::supportsOption(option);
  }
#endif  // !defined(QT_NO_IMAGEFORMAT_PNG)

  //  bool QImageIOHandler::jumpToNextImage()
  bool jumpToNextImage() override {
    if (taken[6]) {
      int handled = 0;
      CuteQPngHandlerCall6 call = reinterpret_cast<CuteQPngHandlerCall6>(taken[6]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QImageIOHandler::jumpToNextImage();
  }

  //  bool QImageIOHandler::jumpToImage(int imageNumber)
  bool jumpToImage(int imageNumber) override {
    if (taken[7]) {
      int handled = 0;
      CuteQPngHandlerCall7 call = reinterpret_cast<CuteQPngHandlerCall7>(taken[7]);
      bool given = call(this, imageNumber, &handled);
      if (handled) return given;
    }
    return QImageIOHandler::jumpToImage(imageNumber);
  }

  //  int QImageIOHandler::loopCount() const
  int loopCount() const override {
    if (taken[8]) {
      int handled = 0;
      CuteQPngHandlerCall8 call = reinterpret_cast<CuteQPngHandlerCall8>(taken[8]);
      int given = call(this, &handled);
      if (handled) return given;
    }
    return QImageIOHandler::loopCount();
  }

  //  int QImageIOHandler::imageCount() const
  int imageCount() const override {
    if (taken[9]) {
      int handled = 0;
      CuteQPngHandlerCall9 call = reinterpret_cast<CuteQPngHandlerCall9>(taken[9]);
      int given = call(this, &handled);
      if (handled) return given;
    }
    return QImageIOHandler::imageCount();
  }

  //  int QImageIOHandler::nextImageDelay() const
  int nextImageDelay() const override {
    if (taken[10]) {
      int handled = 0;
      CuteQPngHandlerCall10 call = reinterpret_cast<CuteQPngHandlerCall10>(taken[10]);
      int given = call(this, &handled);
      if (handled) return given;
    }
    return QImageIOHandler::nextImageDelay();
  }

  //  int QImageIOHandler::currentImageNumber() const
  int currentImageNumber() const override {
    if (taken[11]) {
      int handled = 0;
      CuteQPngHandlerCall11 call = reinterpret_cast<CuteQPngHandlerCall11>(taken[11]);
      int given = call(this, &handled);
      if (handled) return given;
    }
    return QImageIOHandler::currentImageNumber();
  }

  //  QRect QImageIOHandler::currentImageRect() const
  QRect currentImageRect() const override {
    if (taken[12]) {
      int handled = 0;
      CuteQPngHandlerCall12 call = reinterpret_cast<CuteQPngHandlerCall12>(taken[12]);
      const QRect * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QImageIOHandler::currentImageRect();
  }
};

//  bool QPngHandler::supportsOption(ImageOption option) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QPngHandler14supportsOptionEN15QImageIOHandler11ImageOptionE(
    const QPngHandler *self,
    QImageIOHandler::ImageOption option) {
  return self->supportsOption(option);
}

//  a Python function taken by a CuteQPngHandler, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QPngHandler(
    QPngHandler *self,
    const char *key,
    void *call) {
  return static_cast<CuteQPngHandler *>(self)->take(key, call);
}

#if !defined(QT_NO_IMAGEFORMAT_PNG)
//  bool QPngHandler::supportsOption(ImageOption option) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK11QPngHandler14supportsOptionEN15QImageIOHandler11ImageOptionE(
    const QPngHandler *self,
    QImageIOHandler::ImageOption option) {
  return self->QPngHandler::supportsOption(option);
}
#endif  // !defined(QT_NO_IMAGEFORMAT_PNG)

#endif  // !defined(QT_NO_IMAGEFORMAT_PNG)
#endif  // QT_CONFIG(png)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(png)
#if !defined(QT_NO_IMAGEFORMAT_PNG)

//  reads the data member QPngHandlerPrivate * QPngHandler::d
extern "C" Q_DECL_EXPORT
QPngHandlerPrivate *ritual_get_11QPngHandler1d(QPngHandler *self) {
  return self->d;
}

//  writes the data member QPngHandlerPrivate * QPngHandler::d
extern "C" Q_DECL_EXPORT
void ritual_set_11QPngHandler1d(
    QPngHandler *self,
    QPngHandlerPrivate *value) {
  self->d = value;
}

#endif  // !defined(QT_NO_IMAGEFORMAT_PNG)
#endif  // QT_CONFIG(png)

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#if QT_CONFIG(png)
#if !defined(QT_NO_IMAGEFORMAT_PNG)

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

using namespace Qt::StringLiterals;

//  from src/gui/image/qpnghandler.cpp, line 52, as local:qpnghandler.cpp:FAST_SCAN_LINE
#if !defined(QT_NO_IMAGEFORMAT_PNG)
#define FAST_SCAN_LINE(data, bpl, y) (data + (y) * bpl)
#endif  // !defined(QT_NO_IMAGEFORMAT_PNG)

//  from src/gui/image/qpnghandler.cpp, line 60, as local:qpnghandler.cpp:QPngHandlerPrivate
#if !defined(QT_NO_IMAGEFORMAT_PNG)
class QPngHandlerPrivate
{
public:
    enum State {
        Ready,
        ReadHeader,
        ReadingEnd,
        Error
    };
    // Defines the order of how the various ways of setting colorspace overrides each other:
    enum ColorSpaceState {
        Undefined = 0,
        GammaChrm = 1, // gAMA+cHRM chunks
        Srgb = 2,      // sRGB chunk
        Icc = 3        // iCCP chunk
    };

    QPngHandlerPrivate(QPngHandler *qq)
        : gamma(0.0), fileGamma(0.0), quality(50), compression(50), colorSpaceState(Undefined),
          png_ptr(nullptr), info_ptr(nullptr), end_info(nullptr), row_pointers(nullptr), state(Ready), q(qq)
    { }

    float gamma;
    float fileGamma;
    int quality; // quality is used for backward compatibility, maps to compression
    int compression;
    QString description;
    QStringList readTexts;
    QColorSpace colorSpace;
    ColorSpaceState colorSpaceState;

    png_struct *png_ptr;
    png_info *info_ptr;
    png_info *end_info;
    png_byte **row_pointers;

    bool readPngHeader();
    bool readPngImage(QImage *image);
    void readPngTexts(png_info *info);

    QImage::Format readImageFormat();

    State state;

    QPngHandler *q;
};
#endif  // !defined(QT_NO_IMAGEFORMAT_PNG)

//  from src/gui/image/qpnghandler.cpp, line 108, as local:qpnghandler.cpp:QPNGImageWriter
#if !defined(QT_NO_IMAGEFORMAT_PNG)
class QPNGImageWriter {
public:
    explicit QPNGImageWriter(QIODevice*);
    ~QPNGImageWriter();

    enum DisposalMethod { Unspecified, NoDisposal, RestoreBackground, RestoreImage };
    void setDisposalMethod(DisposalMethod);
    void setLooping(int loops=0); // 0 == infinity
    void setFrameDelay(int msecs);
    void setGamma(float);

    bool writeImage(const QImage& img, int x, int y);
    bool writeImage(const QImage& img, int compression_in, const QString &description, int x, int y);
    bool writeImage(const QImage& img)
        { return writeImage(img, 0, 0); }
    bool writeImage(const QImage& img, int compression, const QString &description)
        { return writeImage(img, compression, description, 0, 0); }

    QIODevice* device() { return dev; }

private:
    QIODevice* dev;
    int frames_written;
    DisposalMethod disposal;
    int looping;
    int ms_delay;
    float gamma;
};
#endif  // !defined(QT_NO_IMAGEFORMAT_PNG)

//  from src/gui/image/qpnghandler.cpp, line 184, as local:qpnghandler.cpp:setup_qt
#if !defined(QT_NO_IMAGEFORMAT_PNG)
static
bool setup_qt(QImage& image, png_structp png_ptr, png_infop info_ptr)
{
    png_uint_32 width = 0;
    png_uint_32 height = 0;
    int bit_depth = 0;
    int color_type = 0;
    png_bytep trans_alpha = nullptr;
    png_color_16p trans_color_p = nullptr;
    int num_trans;
    png_colorp palette = nullptr;
    int num_palette;
    png_get_IHDR(png_ptr, info_ptr, &width, &height, &bit_depth, &color_type, nullptr, nullptr, nullptr);
    QSize size(width, height);
    png_set_interlace_handling(png_ptr);

    if (color_type == PNG_COLOR_TYPE_GRAY) {
        // Black & White or grayscale
        if (bit_depth == 1 && png_get_channels(png_ptr, info_ptr) == 1) {
            png_set_invert_mono(png_ptr);
            png_read_update_info(png_ptr, info_ptr);
            if (!QImageIOHandler::allocateImage(size, QImage::Format_Mono, &image))
                return false;
            image.setColorCount(2);
            image.setColor(1, qRgb(0,0,0));
            image.setColor(0, qRgb(255,255,255));
            if (png_get_tRNS(png_ptr, info_ptr, &trans_alpha, &num_trans, &trans_color_p) && trans_color_p) {
                const int g = trans_color_p->gray;
                // the image has white in the first position of the color table,
                // black in the second. g is 0 for black, 1 for white.
                if (g == 0)
                    image.setColor(1, qRgba(0, 0, 0, 0));
                else if (g == 1)
                    image.setColor(0, qRgba(255, 255, 255, 0));
            }
        } else if (bit_depth == 16
                   && png_get_channels(png_ptr, info_ptr) == 1
                   && !png_get_valid(png_ptr, info_ptr, PNG_INFO_tRNS)) {
            if (!QImageIOHandler::allocateImage(size, QImage::Format_Grayscale16, &image))
                return false;
            png_read_update_info(png_ptr, info_ptr);
            if (QSysInfo::ByteOrder == QSysInfo::LittleEndian)
                png_set_swap(png_ptr);
        } else if (bit_depth == 16) {
            bool hasMask = png_get_valid(png_ptr, info_ptr, PNG_INFO_tRNS);
            if (!hasMask)
                png_set_filler(png_ptr, 0xffff, PNG_FILLER_AFTER);
            else
                png_set_expand(png_ptr);
            png_set_gray_to_rgb(png_ptr);
            QImage::Format format = hasMask ? QImage::Format_RGBA64 : QImage::Format_RGBX64;
            if (!QImageIOHandler::allocateImage(size, format, &image))
                return false;
            png_read_update_info(png_ptr, info_ptr);
            if (QSysInfo::ByteOrder == QSysInfo::LittleEndian)
                png_set_swap(png_ptr);
        } else if (bit_depth == 8 && !png_get_valid(png_ptr, info_ptr, PNG_INFO_tRNS)) {
            png_set_expand(png_ptr);
            if (!QImageIOHandler::allocateImage(size, QImage::Format_Grayscale8, &image))
                return false;
            png_read_update_info(png_ptr, info_ptr);
        } else {
            if (bit_depth < 8)
                png_set_packing(png_ptr);
            int ncols = bit_depth < 8 ? 1 << bit_depth : 256;
            png_read_update_info(png_ptr, info_ptr);
            if (!QImageIOHandler::allocateImage(size, QImage::Format_Indexed8, &image))
                return false;
            image.setColorCount(ncols);
            for (int i=0; i<ncols; i++) {
                int c = i*255/(ncols-1);
                image.setColor(i, qRgba(c,c,c,0xff));
            }
            if (png_get_tRNS(png_ptr, info_ptr, &trans_alpha, &num_trans, &trans_color_p) && trans_color_p) {
                const int g = trans_color_p->gray;
                if (g < ncols) {
                    image.setColor(g, 0);
                }
            }
        }
    } else if (color_type == PNG_COLOR_TYPE_PALETTE
               && png_get_PLTE(png_ptr, info_ptr, &palette, &num_palette)
               && num_palette <= 256)
    {
        // 1-bit and 8-bit color
        if (bit_depth != 1)
            png_set_packing(png_ptr);
        png_read_update_info(png_ptr, info_ptr);
        png_get_IHDR(png_ptr, info_ptr, &width, &height, &bit_depth, &color_type, nullptr, nullptr, nullptr);
        size = QSize(width, height);
        QImage::Format format = bit_depth == 1 ? QImage::Format_Mono : QImage::Format_Indexed8;
        if (!QImageIOHandler::allocateImage(size, format, &image))
            return false;
        png_get_PLTE(png_ptr, info_ptr, &palette, &num_palette);
        image.setColorCount((format == QImage::Format_Mono) ? 2 : num_palette);
        int i = 0;
        if (png_get_tRNS(png_ptr, info_ptr, &trans_alpha, &num_trans, &trans_color_p) && trans_alpha) {
            while (i < num_trans) {
                image.setColor(i, qRgba(
                    palette[i].red,
                    palette[i].green,
                    palette[i].blue,
                    trans_alpha[i]
                   )
               );
                i++;
            }
        }
        while (i < num_palette) {
            image.setColor(i, qRgba(
                palette[i].red,
                palette[i].green,
                palette[i].blue,
                0xff
               )
           );
            i++;
        }
        // Qt==ARGB==Big(ARGB)==Little(BGRA)
        if (QSysInfo::ByteOrder == QSysInfo::LittleEndian) {
            png_set_bgr(png_ptr);
        }
    } else if (bit_depth == 16 && !(color_type & PNG_COLOR_MASK_PALETTE)) {
        QImage::Format format = QImage::Format_RGBA64;
        if (!(color_type & PNG_COLOR_MASK_ALPHA) && !png_get_valid(png_ptr, info_ptr, PNG_INFO_tRNS)) {
            png_set_filler(png_ptr, 0xffff, PNG_FILLER_AFTER);
            format = QImage::Format_RGBX64;
        }
        if (!(color_type & PNG_COLOR_MASK_COLOR))
            png_set_gray_to_rgb(png_ptr);
        if (!QImageIOHandler::allocateImage(size, format, &image))
            return false;
        png_read_update_info(png_ptr, info_ptr);
        if (QSysInfo::ByteOrder == QSysInfo::LittleEndian)
            png_set_swap(png_ptr);
    } else {
        // 32-bit
        if (bit_depth == 16)
            png_set_strip_16(png_ptr);

        png_set_expand(png_ptr);

        if (color_type == PNG_COLOR_TYPE_GRAY_ALPHA)
            png_set_gray_to_rgb(png_ptr);

        QImage::Format format = QImage::Format_ARGB32;
        // Only add filler if no alpha, or we can get 5 channel data.
        if (!(color_type & PNG_COLOR_MASK_ALPHA)
            && !png_get_valid(png_ptr, info_ptr, PNG_INFO_tRNS)) {
            png_set_filler(png_ptr, 0xff, QSysInfo::ByteOrder == QSysInfo::BigEndian ?
                           PNG_FILLER_BEFORE : PNG_FILLER_AFTER);
            // We want 4 bytes, but it isn't an alpha channel
            format = QImage::Format_RGB32;
        }
        if (!QImageIOHandler::allocateImage(size, format, &image))
            return false;

        if (QSysInfo::ByteOrder == QSysInfo::BigEndian)
            png_set_swap_alpha(png_ptr);

        // Qt==ARGB==Big(ARGB)==Little(BGRA)
        if (QSysInfo::ByteOrder == QSysInfo::LittleEndian) {
            png_set_bgr(png_ptr);
        }

        png_read_update_info(png_ptr, info_ptr);
    }
    return true;
}
#endif  // !defined(QT_NO_IMAGEFORMAT_PNG)

//  from src/gui/image/qpnghandler.cpp, line 363, as local:qpnghandler.cpp:QPngHandlerPrivate::readPngTexts
#if !defined(QT_NO_IMAGEFORMAT_PNG)
inline void QPngHandlerPrivate::readPngTexts(png_info *info)
{
#ifndef QT_NO_IMAGEIO_TEXT_LOADING
    png_textp text_ptr;
    int num_text=0;
    png_get_text(png_ptr, info, &text_ptr, &num_text);

    while (num_text--) {
        QString key, value;
        key = QString::fromLatin1(text_ptr->key);
#if defined(PNG_iTXt_SUPPORTED)
        if (text_ptr->itxt_length) {
            value = QString::fromUtf8(text_ptr->text, int(text_ptr->itxt_length));
        } else
#endif
        {
            value = QString::fromLatin1(text_ptr->text, int(text_ptr->text_length));
        }
        if (!description.isEmpty())
            description += "\n\n"_L1;
        description += key + ": "_L1 + value.simplified();
        readTexts.append(key);
        readTexts.append(value);
        text_ptr++;
    }
#else
    Q_UNUSED(info);
#endif
}
#endif  // !defined(QT_NO_IMAGEFORMAT_PNG)

//  from src/gui/image/qpnghandler.cpp, line 497, as local:qpnghandler.cpp:QPngHandlerPrivate::readPngImage
#if !defined(QT_NO_IMAGEFORMAT_PNG)
inline bool QPngHandlerPrivate::readPngImage(QImage *outImage)
{
    if (state == Error)
        return false;

    if (state == Ready && !readPngHeader()) {
        state = Error;
        return false;
    }

    row_pointers = nullptr;
    if (setjmp(png_jmpbuf(png_ptr))) {
        png_destroy_read_struct(&png_ptr, &info_ptr, &end_info);
        png_ptr = nullptr;
        delete[] row_pointers;
        state = Error;
        return false;
    }

    if (gamma != 0.0 && fileGamma != 0.0) {
        // This configuration forces gamma correction and
        // thus changes the output colorspace
        png_set_gamma(png_ptr, 1.0f / gamma, fileGamma);
        colorSpace.setTransferFunction(QColorSpace::TransferFunction::Gamma, 1.0f / gamma);
        colorSpaceState = GammaChrm;
    }

    if (!setup_qt(*outImage, png_ptr, info_ptr)) {
        png_destroy_read_struct(&png_ptr, &info_ptr, &end_info);
        png_ptr = nullptr;
        delete[] row_pointers;
        state = Error;
        return false;
    }

    png_uint_32 width = 0;
    png_uint_32 height = 0;
    png_int_32 offset_x = 0;
    png_int_32 offset_y = 0;

    int bit_depth = 0;
    int color_type = 0;
    int unit_type = PNG_OFFSET_PIXEL;
    png_get_IHDR(png_ptr, info_ptr, &width, &height, &bit_depth, &color_type, nullptr, nullptr, nullptr);
    png_get_oFFs(png_ptr, info_ptr, &offset_x, &offset_y, &unit_type);
    uchar *data = outImage->bits();
    qsizetype bpl = outImage->bytesPerLine();
    row_pointers = new png_bytep[height];

    for (uint y = 0; y < height; y++)
        row_pointers[y] = data + y * bpl;

    png_read_image(png_ptr, row_pointers);

    outImage->setDotsPerMeterX(png_get_x_pixels_per_meter(png_ptr,info_ptr));
    outImage->setDotsPerMeterY(png_get_y_pixels_per_meter(png_ptr,info_ptr));

    if (unit_type == PNG_OFFSET_PIXEL)
        outImage->setOffset(QPoint(offset_x, offset_y));

           // sanity check palette entries
    if (color_type == PNG_COLOR_TYPE_PALETTE && outImage->format() == QImage::Format_Indexed8) {
        int color_table_size = outImage->colorCount();
        for (int y=0; y<(int)height; ++y) {
            uchar *p = FAST_SCAN_LINE(data, bpl, y);
            uchar *end = p + width;
            while (p < end) {
                if (*p >= color_table_size)
                    *p = 0;
                ++p;
            }
        }
    }

    state = ReadingEnd;
    png_read_end(png_ptr, end_info);

    readPngTexts(end_info);
    for (int i = 0; i < readTexts.size()-1; i+=2)
        outImage->setText(readTexts.at(i), readTexts.at(i+1));

    png_destroy_read_struct(&png_ptr, &info_ptr, &end_info);
    png_ptr = nullptr;
    delete[] row_pointers;
    row_pointers = nullptr;
    state = Ready;

    if (colorSpaceState > Undefined)
        outImage->setColorSpace(colorSpace);

    return true;
}
#endif  // !defined(QT_NO_IMAGEFORMAT_PNG)

//  from src/gui/image/qpnghandler.cpp, line 590, as local:qpnghandler.cpp:QPngHandlerPrivate::readImageFormat
#if !defined(QT_NO_IMAGEFORMAT_PNG)
inline QImage::Format QPngHandlerPrivate::readImageFormat()
{
        QImage::Format format = QImage::Format_Invalid;
        png_uint_32 width = 0, height = 0;
        int bit_depth = 0, color_type = 0;
        png_colorp palette;
        int num_palette;
        png_get_IHDR(png_ptr, info_ptr, &width, &height, &bit_depth, &color_type, nullptr, nullptr, nullptr);
        if (color_type == PNG_COLOR_TYPE_GRAY) {
            // Black & White or grayscale
            if (bit_depth == 1 && png_get_channels(png_ptr, info_ptr) == 1) {
                format = QImage::Format_Mono;
            } else if (bit_depth == 16) {
                format = png_get_valid(png_ptr, info_ptr, PNG_INFO_tRNS) ? QImage::Format_RGBA64 : QImage::Format_Grayscale16;
            } else if (bit_depth == 8 && !png_get_valid(png_ptr, info_ptr, PNG_INFO_tRNS)) {
                format = QImage::Format_Grayscale8;
            } else {
                format = QImage::Format_Indexed8;
            }
        } else if (color_type == PNG_COLOR_TYPE_PALETTE
                   && png_get_PLTE(png_ptr, info_ptr, &palette, &num_palette)
                   && num_palette <= 256)
        {
            // 1-bit and 8-bit color
            format = bit_depth == 1 ? QImage::Format_Mono : QImage::Format_Indexed8;
        } else if (bit_depth == 16 && !(color_type & PNG_COLOR_MASK_PALETTE)) {
            format = QImage::Format_RGBA64;
            if (!(color_type & PNG_COLOR_MASK_ALPHA) && !png_get_valid(png_ptr, info_ptr, PNG_INFO_tRNS))
                format = QImage::Format_RGBX64;
        } else {
            // 32-bit
            format = QImage::Format_ARGB32;
            // Only add filler if no alpha, or we can get 5 channel data.
            if (!(color_type & PNG_COLOR_MASK_ALPHA)
                && !png_get_valid(png_ptr, info_ptr, PNG_INFO_tRNS)) {
                // We want 4 bytes, but it isn't an alpha channel
                format = QImage::Format_RGB32;
            }
        }

        return format;
}
#endif  // !defined(QT_NO_IMAGEFORMAT_PNG)

//  from src/gui/image/qpnghandler.cpp, line 633, as local:qpnghandler.cpp:QPNGImageWriter::QPNGImageWriter
#if !defined(QT_NO_IMAGEFORMAT_PNG)
inline QPNGImageWriter::QPNGImageWriter(QIODevice* iod) :
    dev(iod),
    frames_written(0),
    disposal(Unspecified),
    looping(-1),
    ms_delay(-1),
    gamma(0.0)
{
}
#endif  // !defined(QT_NO_IMAGEFORMAT_PNG)

//  from src/gui/image/qpnghandler.cpp, line 643, as local:qpnghandler.cpp:QPNGImageWriter::~QPNGImageWriter
#if !defined(QT_NO_IMAGEFORMAT_PNG)
inline QPNGImageWriter::~QPNGImageWriter()
{
}
#endif  // !defined(QT_NO_IMAGEFORMAT_PNG)

//  from src/gui/image/qpnghandler.cpp, line 647, as local:qpnghandler.cpp:QPNGImageWriter::setDisposalMethod
#if !defined(QT_NO_IMAGEFORMAT_PNG)
inline void QPNGImageWriter::setDisposalMethod(DisposalMethod dm)
{
    disposal = dm;
}
#endif  // !defined(QT_NO_IMAGEFORMAT_PNG)

//  from src/gui/image/qpnghandler.cpp, line 652, as local:qpnghandler.cpp:QPNGImageWriter::setLooping
#if !defined(QT_NO_IMAGEFORMAT_PNG)
inline void QPNGImageWriter::setLooping(int loops)
{
    looping = loops;
}
#endif  // !defined(QT_NO_IMAGEFORMAT_PNG)

//  from src/gui/image/qpnghandler.cpp, line 657, as local:qpnghandler.cpp:QPNGImageWriter::setFrameDelay
#if !defined(QT_NO_IMAGEFORMAT_PNG)
inline void QPNGImageWriter::setFrameDelay(int msecs)
{
    ms_delay = msecs;
}
#endif  // !defined(QT_NO_IMAGEFORMAT_PNG)

//  from src/gui/image/qpnghandler.cpp, line 662, as local:qpnghandler.cpp:QPNGImageWriter::setGamma
#if !defined(QT_NO_IMAGEFORMAT_PNG)
inline void QPNGImageWriter::setGamma(float g)
{
    gamma = g;
}
#endif  // !defined(QT_NO_IMAGEFORMAT_PNG)

//  from src/gui/image/qpnghandler.cpp, line 725, as local:qpnghandler.cpp:QPNGImageWriter::writeImage
#if !defined(QT_NO_IMAGEFORMAT_PNG)
inline bool QPNGImageWriter::writeImage(const QImage& image, int off_x, int off_y)
{
    return writeImage(image, -1, QString(), off_x, off_y);
}
#endif  // !defined(QT_NO_IMAGEFORMAT_PNG)

//  from src/gui/image/qpnghandler.cpp, line 1011, as local:qpnghandler.cpp:write_png_image
#if !defined(QT_NO_IMAGEFORMAT_PNG)
static bool write_png_image(const QImage &image, QIODevice *device,
                            int compression, int quality, float gamma, const QString &description)
{
    // quality is used for backward compatibility, maps to compression

    QPNGImageWriter writer(device);
    if (compression >= 0)
        compression = qMin(compression, 100);
    else if (quality >= 0)
        compression = 100 - qMin(quality, 100);

    if (compression >= 0)
        compression = (compression * 9) / 91; // map [0,100] -> [0,9]

    writer.setGamma(gamma);
    return writer.writeImage(image, compression, description);
}
#endif  // !defined(QT_NO_IMAGEFORMAT_PNG)

//  from src/gui/image/qpnghandler.cpp, line 1109, as _ZN11QPngHandler9setOptionEN15QImageIOHandler11ImageOptionERK8QVariant
#if !defined(QT_NO_IMAGEFORMAT_PNG)
inline void QPngHandler::setOption(ImageOption option, const QVariant &value)
{
    if (option == Gamma)
        d->gamma = value.toFloat();
    else if (option == Quality)
        d->quality = value.toInt();
    else if (option == CompressionRatio)
        d->compression = value.toInt();
    else if (option == Description)
        d->description = value.toString();
}
#endif  // !defined(QT_NO_IMAGEFORMAT_PNG)

//  from src/gui/image/qpnghandler.cpp, line 1041, as _ZNK11QPngHandler7canReadEv
#if !defined(QT_NO_IMAGEFORMAT_PNG)
inline bool QPngHandler::canRead() const
{
    if (d->state == QPngHandlerPrivate::Ready && !canRead(device()))
        return false;

    if (d->state != QPngHandlerPrivate::Error) {
        setFormat("png");
        return true;
    }

    return false;
}
#endif  // !defined(QT_NO_IMAGEFORMAT_PNG)

//  from src/gui/image/qimageiohandler.cpp, line 238, as _Z9lcImageIov
inline const QLoggingCategory &lcImageIo()
{
    static const QLoggingCategory category("qt.gui.imageio");
    return category;
}

//  from src/gui/image/qpnghandler.cpp, line 1034, as _ZN11QPngHandlerD1Ev
#if !defined(QT_NO_IMAGEFORMAT_PNG)
inline QPngHandler::~QPngHandler()
{
    if (d->png_ptr)
        png_destroy_read_struct(&d->png_ptr, &d->info_ptr, &d->end_info);
    delete d;
}
#endif  // !defined(QT_NO_IMAGEFORMAT_PNG)

//  from src/gui/image/qpnghandler.cpp, line 1054, as _ZN11QPngHandler7canReadEP9QIODevice
#if !defined(QT_NO_IMAGEFORMAT_PNG)
inline bool QPngHandler::canRead(QIODevice *device)
{
    if (!device) {
        qCWarning(lcImageIo, "QPngHandler::canRead() called with no device");
        return false;
    }

    return device->peek(8) == "\x89\x50\x4E\x47\x0D\x0A\x1A\x0A";
}
#endif  // !defined(QT_NO_IMAGEFORMAT_PNG)

//  -----------------------------------------------------------------------

//  bool QPngHandler::canRead() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QPngHandler7canReadEv(const QPngHandler *self) {
  return self->canRead();
}

//  bool QPngHandler::read(QImage *image)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QPngHandler4readEP6QImage(QPngHandler *self, QImage *image) {
  return self->read(image);
}

//  bool QPngHandler::write(const QImage &image)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QPngHandler5writeERK6QImage(
    QPngHandler *self,
    const QImage *image) {
  return self->write(*image);
}

//  QVariant QPngHandler::option(ImageOption option) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK11QPngHandler6optionEN15QImageIOHandler11ImageOptionE(
    const QPngHandler *self,
    QImageIOHandler::ImageOption option) {
  return new QVariant(self->option(option));
}

//  void QPngHandler::setOption(ImageOption option, const QVariant &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QPngHandler9setOptionEN15QImageIOHandler11ImageOptionERK8QVariant(
    QPngHandler *self,
    QImageIOHandler::ImageOption option,
    const QVariant *value) {
  self->setOption(option, *value);
}

#if !defined(QT_NO_IMAGEFORMAT_PNG)
//  bool QPngHandler::canRead(QIODevice *device)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QPngHandler7canReadEP9QIODevice(QIODevice *device) {
  return QPngHandler::canRead(device);
}
#endif  // !defined(QT_NO_IMAGEFORMAT_PNG)

#if !defined(QT_NO_IMAGEFORMAT_PNG)
//  bool QPngHandler::canRead() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK11QPngHandler7canReadEv(const QPngHandler *self) {
  return self->QPngHandler::canRead();
}
#endif  // !defined(QT_NO_IMAGEFORMAT_PNG)

#if !defined(QT_NO_IMAGEFORMAT_PNG)
//  void QPngHandler::setOption(ImageOption option, const QVariant &value)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN11QPngHandler9setOptionEN15QImageIOHandler11ImageOptionERK8QVariant(
    QPngHandler *self,
    QImageIOHandler::ImageOption option,
    const QVariant *value) {
  self->QPngHandler::setOption(option, *value);
}
#endif  // !defined(QT_NO_IMAGEFORMAT_PNG)

#endif  // !defined(QT_NO_IMAGEFORMAT_PNG)
#endif  // QT_CONFIG(png)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(png)
#if !defined(QT_NO_IMAGEFORMAT_PNG)

//  QPngHandler::~QPngHandler()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QPngHandlerD1Ev(QPngHandler *self) {
  delete self;
}

#endif  // !defined(QT_NO_IMAGEFORMAT_PNG)
#endif  // QT_CONFIG(png)
