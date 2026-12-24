//  Written by hand on 2026-12-24, whole, and kept by hand (the ledger's
//  P294): a picture is painted with the colors it has.
//
//  Each point of a QImage of the formats Mono, MonoLSB and Indexed8 is the
//  number of a color in its table, and nothing says that the table has that
//  many: 'image.fill(200)' of one with two colors is taken. Where Qt turns
//  such a picture into another format, a color that is not there is a clear
//  one; where it paints it, it read what lay behind the table.
#include <QtCore/qlist.h>
#include <QtGui/qimage.h>
#include <algorithm>

//  Gives the picture to paint for one: itself, but where a point of it names
//  a color that is not there. Then a copy with clear ones for these.
QImage cuteWithColors(const QImage &image) {
  const QImage::Format format = image.format();
  const bool isBits =
      format == QImage::Format_Mono || format == QImage::Format_MonoLSB;
  if (!isBits && format != QImage::Format_Indexed8)
    return image;
  const int most = isBits ? 2 : 256, there = image.colorCount();
  if (there >= most)
    return image;
  if (!isBits && there) {
    uchar highest = 0;
    for (int row = 0; row < image.height(); ++row) {
      const uchar *line = image.constScanLine(row);
      highest = std::max(highest, *std::max_element(
          line, line + image.width()));
    }
    if (highest < there)
      return image;
  }
  QList<QRgb> colors = image.colorTable();
  colors.resize(most, qRgba(0, 0, 0, 0));
  QImage copy = image;
  copy.setColorTable(colors);
  return copy;
}

//  Whether there is such a point.
extern "C" Q_DECL_EXPORT
bool ritual_cute_image_lacks_colors(const QImage *image) {
  return cuteWithColors(*image).colorCount() != image->colorCount();
}
