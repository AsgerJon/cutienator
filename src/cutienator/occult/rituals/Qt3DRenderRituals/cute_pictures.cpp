//  Written by hand on 2026-12-24, whole, and kept by hand (the ledger's
//  P290): a picture a program makes for a texture of Qt 3D has the bytes its
//  numbers make.
//
//  A QTextureImageData says how wide, high and deep its picture is, and of
//  which format, and holds bytes, as many as the program gave. The older part
//  that draws, by OpenGL, hands the address of these to the graphics card,
//  which reads as many as the numbers make: with fewer the program ended. The
//  newer one, by QRhi, looks for itself.
#include <QtCore/qbytearray.h>
#include <Qt3DRender/qtextureimagedata.h>
#include <Qt3DRender/private/qtextureimagedata_p.h>
#include <algorithm>

namespace {

//  How many bytes a point of a picture takes, or 0 where OpenGL reads none.
quint64 bytesOf(QOpenGLTexture::PixelFormat format,
                QOpenGLTexture::PixelType type) {
  switch (type) {
  case QOpenGLTexture::UInt8_RG3B2:
  case QOpenGLTexture::UInt8_RG3B2_Rev:
    return 1;
  case QOpenGLTexture::UInt16_RGB5A1:
  case QOpenGLTexture::UInt16_RGB5A1_Rev:
  case QOpenGLTexture::UInt16_R5G6B5:
  case QOpenGLTexture::UInt16_R5G6B5_Rev:
  case QOpenGLTexture::UInt16_RGBA4:
  case QOpenGLTexture::UInt16_RGBA4_Rev:
    return 2;
  case QOpenGLTexture::UInt32_RGB9_E5:
  case QOpenGLTexture::UInt32_RG11B10F:
  case QOpenGLTexture::UInt32_RGBA8:
  case QOpenGLTexture::UInt32_RGBA8_Rev:
  case QOpenGLTexture::UInt32_RGB10A2:
  case QOpenGLTexture::UInt32_RGB10A2_Rev:
  case QOpenGLTexture::UInt32_D24S8:
    return 4;
  case QOpenGLTexture::Float32_D32_UInt32_S8_X24:
    return 8;
  default:
    break;
  }
  quint64 size = 0;
  switch (type) {
  case QOpenGLTexture::Int8:
  case QOpenGLTexture::UInt8:
    size = 1;
    break;
  case QOpenGLTexture::Int16:
  case QOpenGLTexture::UInt16:
  case QOpenGLTexture::Float16:
  case QOpenGLTexture::Float16OES:
    size = 2;
    break;
  case QOpenGLTexture::Int32:
  case QOpenGLTexture::UInt32:
  case QOpenGLTexture::Float32:
    size = 4;
    break;
  default:
    return 0;
  }
  switch (format) {
  case QOpenGLTexture::NoSourceFormat:
    return 0;
  case QOpenGLTexture::RG:
  case QOpenGLTexture::RG_Integer:
  case QOpenGLTexture::LuminanceAlpha:
  case QOpenGLTexture::DepthStencil:
    return 2 * size;
  case QOpenGLTexture::RGB:
  case QOpenGLTexture::BGR:
  case QOpenGLTexture::RGB_Integer:
  case QOpenGLTexture::BGR_Integer:
    return 3 * size;
  case QOpenGLTexture::RGBA:
  case QOpenGLTexture::BGRA:
  case QOpenGLTexture::RGBA_Integer:
  case QOpenGLTexture::BGRA_Integer:
    return 4 * size;
  default:
    return size;
  }
}

}  // namespace

//  How many bytes a picture lacks, 'layers' of it in a row; 0 for none.
quint64 cutePictureLacks(const Qt3DRender::QTextureImageData *given,
                         int layers) {
  //  Of a compressed one OpenGL is told how many bytes there are.
  if (given->isCompressed())
    return 0;
  const auto *own = Qt3DRender::QTextureImageDataPrivate::get(
      const_cast<Qt3DRender::QTextureImageData *>(given));
  const auto there = quint64(own->m_data.size());
  const quint64 point = bytesOf(given->pixelFormat(), given->pixelType());
  const quint64 step = std::max(given->alignment(), 1);
  const quint64 row =
      (quint64(std::max(given->width(), 0)) * point + step - 1) / step * step;
  //  One number after the other: all at once may be too many to count. One
  //  that says no depth is flat, and one that says no width or no height is
  //  read by those of its texture, which are not known here.
  quint64 most = there;
  for (const int side : {given->height(), given->depth(), layers})
    most /= std::max(side, 1);
  return row > most ? row - most : 0;
}

extern "C" Q_DECL_EXPORT
bool ritual_cute_picture_lacks(
    const Qt3DRender::QTextureImageData *given, int layers) {
  return cutePictureLacks(given, layers) > 0;
}
