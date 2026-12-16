//  Written by hand on 2026-12-16, whole, and kept by hand; see
//  bin/dev_tooling/by_hand.txt. Qt's functions that belong to no class, of
//  QtGui: one ritual for each form.
#include <QtGui/qtextdocument.h>
#include <QtGui/qrgb.h>
#include <QtGui/qrgba64.h>
#include <QtGui/qpixelformat.h>
#include <QtGui/qmatrix4x4.h>
#include <QtGui/qquaternion.h>
#include <QtGui/qtransform.h>
#include <QtGui/qvector2d.h>
#include <QtGui/qvector3d.h>
#include <QtGui/qvector4d.h>
#include <QtGui/qaccessible.h>
#include <QtGui/qkeysequence.h>
//  Qt documents this one and leaves its declaration to the program.
QT_BEGIN_NAMESPACE
Q_DECL_IMPORT void qt_set_sequence_auto_mnemonic(bool b);
QT_END_NAMESPACE

//  bool Qt::mightBeRichText(const QString &text)
extern "C" Q_DECL_EXPORT
bool ritual_cute_might_be_rich_text(const QString *text) {
  return Qt::mightBeRichText(*text);
}

//  QString Qt::convertFromPlainText(const QString &plain, Qt::WhiteSpaceMode
//      mode)
extern "C" Q_DECL_EXPORT
QString *ritual_cute_convert_from_plain_text(
    const QString *plain,
    int mode) {
  return new QString(
      Qt::convertFromPlainText(*plain, Qt::WhiteSpaceMode(mode)));
}

//  QRgb qRgb(int r, int g, int b)
extern "C" Q_DECL_EXPORT
unsigned int ritual_cute_q_rgb(int r, int g, int b) {
  return qRgb(r, g, b);
}

//  QRgb qRgba(int r, int g, int b, int a)
extern "C" Q_DECL_EXPORT
unsigned int ritual_cute_q_rgba(int r, int g, int b, int a) {
  return qRgba(r, g, b, a);
}

//  int qRed(QRgb rgb)
extern "C" Q_DECL_EXPORT
int ritual_cute_q_red(unsigned int rgb) {
  return qRed(rgb);
}

//  int qGreen(QRgb rgb)
extern "C" Q_DECL_EXPORT
int ritual_cute_q_green(unsigned int rgb) {
  return qGreen(rgb);
}

//  int qBlue(QRgb rgb)
extern "C" Q_DECL_EXPORT
int ritual_cute_q_blue(unsigned int rgb) {
  return qBlue(rgb);
}

//  int qAlpha(QRgb rgb)
extern "C" Q_DECL_EXPORT
int ritual_cute_q_alpha(unsigned int rgb) {
  return qAlpha(rgb);
}

//  int qGray(int r, int g, int b)
extern "C" Q_DECL_EXPORT
int ritual_cute_q_gray_1(int r, int g, int b) {
  return qGray(r, g, b);
}

//  int qGray(QRgb rgb)
extern "C" Q_DECL_EXPORT
int ritual_cute_q_gray_2(unsigned int rgb) {
  return qGray(rgb);
}

//  bool qIsGray(QRgb rgb)
extern "C" Q_DECL_EXPORT
bool ritual_cute_q_is_gray(unsigned int rgb) {
  return qIsGray(rgb);
}

//  QRgb qPremultiply(QRgb rgb)
extern "C" Q_DECL_EXPORT
unsigned int ritual_cute_q_premultiply(unsigned int rgb) {
  return qPremultiply(rgb);
}

//  QRgb qUnpremultiply(QRgb rgb)
extern "C" Q_DECL_EXPORT
unsigned int ritual_cute_q_unpremultiply(unsigned int rgb) {
  return qUnpremultiply(rgb);
}

//  QRgba64 qRgba64(quint16 r, quint16 g, quint16 b, quint16 a)
extern "C" Q_DECL_EXPORT
QRgba64 *ritual_cute_q_rgba64_1(int r, int g, int b, int a) {
  return new QRgba64(
      qRgba64(quint16(r), quint16(g), quint16(b), quint16(a)));
}

//  QRgba64 qRgba64(quint64 c)
extern "C" Q_DECL_EXPORT
QRgba64 *ritual_cute_q_rgba64_2(unsigned long long c) {
  return new QRgba64(qRgba64(static_cast<quint64>(c)));
}

//  QPixelFormat qPixelFormatRgba(uchar red, uchar green, uchar blue, uchar
//      alfa, QPixelFormat::AlphaUsage usage, QPixelFormat::AlphaPosition
//      position, QPixelFormat::AlphaPremultiplied pmul,
//      QPixelFormat::TypeInterpretation typeInt)
extern "C" Q_DECL_EXPORT
QPixelFormat *ritual_cute_q_pixel_format_rgba(
    int red,
    int green,
    int blue,
    int alfa,
    int usage,
    int position,
    int pmul,
    int typeInt) {
  return new QPixelFormat(
      qPixelFormatRgba(red, green, blue, alfa,
          QPixelFormat::AlphaUsage(usage),
          QPixelFormat::AlphaPosition(position),
          QPixelFormat::AlphaPremultiplied(pmul),
          QPixelFormat::TypeInterpretation(typeInt)));
}

//  QPixelFormat qPixelFormatGrayscale(uchar bits,
//      QPixelFormat::TypeInterpretation typeInt)
extern "C" Q_DECL_EXPORT
QPixelFormat *ritual_cute_q_pixel_format_grayscale(int bits, int typeInt) {
  return new QPixelFormat(
      qPixelFormatGrayscale(bits,
          QPixelFormat::TypeInterpretation(typeInt)));
}

//  QPixelFormat qPixelFormatAlpha(uchar bits,
//      QPixelFormat::TypeInterpretation typeInt)
extern "C" Q_DECL_EXPORT
QPixelFormat *ritual_cute_q_pixel_format_alpha(int bits, int typeInt) {
  return new QPixelFormat(
      qPixelFormatAlpha(bits, QPixelFormat::TypeInterpretation(typeInt)));
}

//  QPixelFormat qPixelFormatCmyk(uchar bits, uchar alfa,
//      QPixelFormat::AlphaUsage usage, QPixelFormat::AlphaPosition position,
//      QPixelFormat::TypeInterpretation typeInt)
extern "C" Q_DECL_EXPORT
QPixelFormat *ritual_cute_q_pixel_format_cmyk(
    int bits,
    int alfa,
    int usage,
    int position,
    int typeInt) {
  return new QPixelFormat(
      qPixelFormatCmyk(bits, alfa, QPixelFormat::AlphaUsage(usage),
          QPixelFormat::AlphaPosition(position),
          QPixelFormat::TypeInterpretation(typeInt)));
}

//  QPixelFormat qPixelFormatHsl(uchar bits, uchar alfa,
//      QPixelFormat::AlphaUsage usage, QPixelFormat::AlphaPosition position,
//      QPixelFormat::TypeInterpretation typeInt)
extern "C" Q_DECL_EXPORT
QPixelFormat *ritual_cute_q_pixel_format_hsl(
    int bits,
    int alfa,
    int usage,
    int position,
    int typeInt) {
  return new QPixelFormat(
      qPixelFormatHsl(bits, alfa, QPixelFormat::AlphaUsage(usage),
          QPixelFormat::AlphaPosition(position),
          QPixelFormat::TypeInterpretation(typeInt)));
}

//  QPixelFormat qPixelFormatHsv(uchar bits, uchar alfa,
//      QPixelFormat::AlphaUsage usage, QPixelFormat::AlphaPosition position,
//      QPixelFormat::TypeInterpretation typeInt)
extern "C" Q_DECL_EXPORT
QPixelFormat *ritual_cute_q_pixel_format_hsv(
    int bits,
    int alfa,
    int usage,
    int position,
    int typeInt) {
  return new QPixelFormat(
      qPixelFormatHsv(bits, alfa, QPixelFormat::AlphaUsage(usage),
          QPixelFormat::AlphaPosition(position),
          QPixelFormat::TypeInterpretation(typeInt)));
}

//  QPixelFormat qPixelFormatYuv(QPixelFormat:: YUVLayout layout, uchar alfa,
//      QPixelFormat::AlphaUsage usage, QPixelFormat::AlphaPosition position,
//      QPixelFormat::AlphaPremultiplied p_mul,
//      QPixelFormat::TypeInterpretation typeInt, QPixelFormat::ByteOrder
//      b_order)
extern "C" Q_DECL_EXPORT
QPixelFormat *ritual_cute_q_pixel_format_yuv(
    int layout,
    int alfa,
    int usage,
    int position,
    int p_mul,
    int typeInt,
    int b_order) {
  return new QPixelFormat(
      qPixelFormatYuv(QPixelFormat::YUVLayout(layout), alfa,
          QPixelFormat::AlphaUsage(usage),
          QPixelFormat::AlphaPosition(position),
          QPixelFormat::AlphaPremultiplied(p_mul),
          QPixelFormat::TypeInterpretation(typeInt),
          QPixelFormat::ByteOrder(b_order)));
}

//  bool qFuzzyCompare(const QMatrix4x4 &a, const QMatrix4x4 &b)
extern "C" Q_DECL_EXPORT
bool ritual_cute_q_fuzzy_compare_1(
    const QMatrix4x4 *a,
    const QMatrix4x4 *b) {
  return qFuzzyCompare(*a, *b);
}

//  bool qFuzzyCompare(const QQuaternion &a, const QQuaternion &b)
extern "C" Q_DECL_EXPORT
bool ritual_cute_q_fuzzy_compare_2(
    const QQuaternion *a,
    const QQuaternion *b) {
  return qFuzzyCompare(*a, *b);
}

//  bool qFuzzyCompare(const QTransform &a, const QTransform &b)
extern "C" Q_DECL_EXPORT
bool ritual_cute_q_fuzzy_compare_3(
    const QTransform *a,
    const QTransform *b) {
  return qFuzzyCompare(*a, *b);
}

//  bool qFuzzyCompare(const QVector2D &a, const QVector2D &b)
extern "C" Q_DECL_EXPORT
bool ritual_cute_q_fuzzy_compare_4(const QVector2D *a, const QVector2D *b) {
  return qFuzzyCompare(*a, *b);
}

//  bool qFuzzyCompare(const QVector3D &a, const QVector3D &b)
extern "C" Q_DECL_EXPORT
bool ritual_cute_q_fuzzy_compare_5(const QVector3D *a, const QVector3D *b) {
  return qFuzzyCompare(*a, *b);
}

//  bool qFuzzyCompare(const QVector4D &a, const QVector4D &b)
extern "C" Q_DECL_EXPORT
bool ritual_cute_q_fuzzy_compare_6(const QVector4D *a, const QVector4D *b) {
  return qFuzzyCompare(*a, *b);
}

//  const char *qAccessibleRoleString(QAccessible::Role role)
extern "C" Q_DECL_EXPORT
QString *ritual_cute_q_accessible_role_string(int role) {
  return new QString(
      QString::fromUtf8(qAccessibleRoleString(QAccessible::Role(role))));
}

//  const char *qAccessibleEventString(QAccessible::Event event)
extern "C" Q_DECL_EXPORT
QString *ritual_cute_q_accessible_event_string(int event) {
  return new QString(
      QString::fromUtf8(qAccessibleEventString(QAccessible::Event(event))));
}

//  QString qAccessibleLocalizedActionDescription(const QString &actionName)
extern "C" Q_DECL_EXPORT
QString *ritual_cute_q_accessible_localized_action_description(
    const QString *actionName) {
  return new QString(qAccessibleLocalizedActionDescription(*actionName));
}

//  void qt_set_sequence_auto_mnemonic(bool b)
extern "C" Q_DECL_EXPORT
void ritual_cute_qt_set_sequence_auto_mnemonic(bool b) {
  qt_set_sequence_auto_mnemonic(b);
}
