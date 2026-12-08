//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qfontengine_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qfontengine_p.h>
#include <QtGui/private/qtextengine_p.h>
#include <QtGui/private/qfixed_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qimage.h>
#include <QtGui/qtransform.h>
#include <QtGui/qcolor.h>
#include <QtCore/qstring.h>
#include <QtCore/qlatin1stringview.h>
#include <cstring>

//  A QTestFontEngine that Python can take functions over in. Every QTestFontEngine
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef glyph_t (*CuteQTestFontEngineCall0)(const void *, uint, int *);
typedef int (*CuteQTestFontEngineCall1)(const void *, const QChar *, int, QGlyphLayout *, int *, int, int *);
typedef void (*CuteQTestFontEngineCall2)(const void *, QGlyphLayout *, int, int *);
typedef void (*CuteQTestFontEngineCall3)(const void *, qreal, qreal, const QGlyphLayout *, QPainterPath *, int, int *);
typedef const glyph_metrics_t * (*CuteQTestFontEngineCall4)(const void *, const QGlyphLayout *, int *);
typedef const glyph_metrics_t * (*CuteQTestFontEngineCall5)(const void *, glyph_t, int *);
typedef void * (*CuteQTestFontEngineCall6)(const void *, qreal, int *);
typedef const QFixed * (*CuteQTestFontEngineCall7)(const void *, int *);
typedef const QFixed * (*CuteQTestFontEngineCall8)(const void *, int *);
typedef const QFixed * (*CuteQTestFontEngineCall9)(const void *, int *);
typedef const QFixed * (*CuteQTestFontEngineCall10)(const void *, int *);
typedef const QFixed * (*CuteQTestFontEngineCall11)(const void *, int *);
typedef qreal (*CuteQTestFontEngineCall12)(const void *, int *);
typedef qreal (*CuteQTestFontEngineCall13)(const void *, int *);
typedef qreal (*CuteQTestFontEngineCall14)(const void *, int *);
typedef const QImage * (*CuteQTestFontEngineCall15)(const void *, glyph_t, int *);
typedef bool (*CuteQTestFontEngineCall16)(const void *, const QChar *, int, int *);
typedef const QFontEngine::Properties * (*CuteQTestFontEngineCall17)(const void *, int *);
typedef void (*CuteQTestFontEngineCall18)(const void *, glyph_t, QPainterPath *, glyph_metrics_t *, int *);
typedef const QFontEngine::FaceId * (*CuteQTestFontEngineCall19)(const void *, int *);
typedef int (*CuteQTestFontEngineCall20)(const void *, int *);
typedef bool (*CuteQTestFontEngineCall21)(const void *, int *);
typedef bool (*CuteQTestFontEngineCall22)(const void *, int *);
typedef const QFixedPoint * (*CuteQTestFontEngineCall23)(const void *, const QFixedPoint *, int *);
typedef void (*CuteQTestFontEngineCall24)(const void *, QGlyphLayout *, int, int *);
typedef void (*CuteQTestFontEngineCall25)(const void *, glyph_t *, QFixedPoint *, int, QPainterPath *, int, int *);
typedef const QImage * (*CuteQTestFontEngineCall26)(const void *, glyph_t, const QFixedPoint *, int *);
typedef const QImage * (*CuteQTestFontEngineCall27)(const void *, glyph_t, const QTransform *, int *);
typedef const QImage * (*CuteQTestFontEngineCall28)(const void *, glyph_t, const QFixedPoint *, const QTransform *, int *);
typedef const QImage * (*CuteQTestFontEngineCall29)(const void *, glyph_t, const QFixedPoint *, const QTransform *, int *);
typedef const QImage * (*CuteQTestFontEngineCall30)(const void *, glyph_t, const QFixedPoint *, const QTransform *, const QColor *, int *);
typedef void * (*CuteQTestFontEngineCall31)(const void *, glyph_t, const QFixedPoint *, int, const QTransform *, int *);
typedef bool (*CuteQTestFontEngineCall32)(const void *, int *);
typedef const glyph_metrics_t * (*CuteQTestFontEngineCall33)(const void *, glyph_t, const QFixedPoint *, const QTransform *, int, int *);
typedef void (*CuteQTestFontEngineCall34)(const void *, glyph_t, int *);
typedef const glyph_metrics_t * (*CuteQTestFontEngineCall35)(const void *, glyph_t, const QTransform *, int *);
typedef const QFixed * (*CuteQTestFontEngineCall36)(const void *, int *);
typedef const QFixed * (*CuteQTestFontEngineCall37)(const void *, int *);
typedef const QFixed * (*CuteQTestFontEngineCall38)(const void *, int *);
typedef const QFixed * (*CuteQTestFontEngineCall39)(const void *, int *);
typedef void (*CuteQTestFontEngineCall40)(const void *, glyph_t, qreal *, qreal *, int *);
typedef bool (*CuteQTestFontEngineCall41)(const void *, const QTransform *, int *);
typedef int (*CuteQTestFontEngineCall42)(const void *, int *);
typedef int (*CuteQTestFontEngineCall43)(const void *, int, int *);
typedef void * (*CuteQTestFontEngineCall44)(const void *, int *);
typedef const QList<QFontVariableAxis> * (*CuteQTestFontEngineCall45)(const void *, int *);
typedef QString * (*CuteQTestFontEngineCall46)(const void *, glyph_t, int *);
typedef glyph_t (*CuteQTestFontEngineCall47)(const void *, const QLatin1String *, int *);
typedef int (*CuteQTestFontEngineCall48)(const void *, glyph_t, int, quint32, QFixed *, QFixed *, quint32 *, int *);
typedef bool (*CuteQTestFontEngineCall49)(const void *, int *);
typedef bool (*CuteQTestFontEngineCall50)(const void *, int, int *);
typedef void (*CuteQTestFontEngineCall51)(const void *, int, int *);
typedef void (*CuteQTestFontEngineCall52)(const void *, int *);
class CuteQTestFontEngine : public QTestFontEngine {
public:
  using QTestFontEngine::QTestFontEngine;
  void *taken[53] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK11QFontEngine10glyphIndexEj")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine12stringToCMapEPK5QChariP12QGlyphLayoutPi6QFlagsINS_10ShaperFlagEE")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine14recalcAdvancesEP12QGlyphLayout6QFlagsINS_10ShaperFlagEE")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QFontEngine16addOutlineToPathEddRK12QGlyphLayoutP12QPainterPath6QFlagsIN9QTextItem10RenderFlagEE")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QFontEngine11boundingBoxERK12QGlyphLayout")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QFontEngine11boundingBoxEj")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine13cloneWithSizeEd")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine12emSquareSizeEv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine6ascentEv")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine9capHeightEv")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine7descentEv")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine7leadingEv")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine12maxCharWidthEv")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine14minLeftBearingEv")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine15minRightBearingEv")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QFontEngine16alphaMapForGlyphEj")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine9canRenderEPK5QChari")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine10propertiesEv")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QFontEngine16getUnscaledGlyphEjP12QPainterPathP15glyph_metrics_t")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine6faceIdEv")) {
      taken[19] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine11synthesizedEv")) {
      taken[20] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine35supportsHorizontalSubPixelPositionsEv")) {
      taken[21] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine33supportsVerticalSubPixelPositionsEv")) {
      taken[22] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine19subPixelPositionForERK11QFixedPoint")) {
      taken[23] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine9doKerningEP12QGlyphLayout6QFlagsINS_10ShaperFlagEE")) {
      taken[24] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QFontEngine15addGlyphsToPathEPjP11QFixedPointiP12QPainterPath6QFlagsIN9QTextItem10RenderFlagEE")) {
      taken[25] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QFontEngine16alphaMapForGlyphEjRK11QFixedPoint")) {
      taken[26] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QFontEngine16alphaMapForGlyphEjRK10QTransform")) {
      taken[27] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QFontEngine16alphaMapForGlyphEjRK11QFixedPointRK10QTransform")) {
      taken[28] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QFontEngine19alphaRGBMapForGlyphEjRK11QFixedPointRK10QTransform")) {
      taken[29] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QFontEngine14bitmapForGlyphEjRK11QFixedPointRK10QTransformRK6QColor")) {
      taken[30] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QFontEngine9glyphDataEjRK11QFixedPointNS_11GlyphFormatERK10QTransform")) {
      taken[31] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine18hasInternalCachingEv")) {
      taken[32] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QFontEngine19alphaMapBoundingBoxEjRK11QFixedPointRK10QTransformNS_11GlyphFormatE")) {
      taken[33] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QFontEngine20removeGlyphFromCacheEj")) {
      taken[34] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QFontEngine11boundingBoxEjRK10QTransform")) {
      taken[35] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine7xHeightEv")) {
      taken[36] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine16averageCharWidthEv")) {
      taken[37] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine13lineThicknessEv")) {
      taken[38] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine17underlinePositionEv")) {
      taken[39] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QFontEngine16getGlyphBearingsEjPdS0_")) {
      taken[40] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine22supportsTransformationERK10QTransform")) {
      taken[41] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine10glyphCountEv")) {
      taken[42] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QFontEngine11glyphMarginENS_11GlyphFormatE")) {
      taken[43] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine6handleEv")) {
      taken[44] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine12variableAxesEv")) {
      taken[45] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine9glyphNameEj")) {
      taken[46] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine9findGlyphE13QLatin1String")) {
      taken[47] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QFontEngine17getPointInOutlineEjijP6QFixedS1_Pj")) {
      taken[48] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine25hasUnreliableGlyphOutlineEv")) {
      taken[49] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine29expectsGammaCorrectedBlendingENS_11GlyphFormatE")) {
      taken[50] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QFontEngine19setDefaultHintStyleENS_9HintStyleE")) {
      taken[51] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine23initializeHeightMetricsEv")) {
      taken[52] = call;
      return true;
    }
    return false;
  }

  //  glyph_t QFontEngineBox::glyphIndex(uint ucs4) const
  glyph_t glyphIndex(uint ucs4) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQTestFontEngineCall0 cuteCall = reinterpret_cast<CuteQTestFontEngineCall0>(taken[0]);
      glyph_t cuteGiven = cuteCall(this, ucs4, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFontEngineBox::glyphIndex(ucs4);
  }

  //  int QFontEngineBox::stringToCMap(const QChar *str, int len,
  //      QGlyphLayout *glyphs, int *nglyphs, ShaperFlags flags) const
  int stringToCMap(
      const QChar *str,
      int len,
      QGlyphLayout *glyphs,
      int *nglyphs,
      QFontEngine::ShaperFlags flags) const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQTestFontEngineCall1 cuteCall = reinterpret_cast<CuteQTestFontEngineCall1>(taken[1]);
      int cuteGiven = cuteCall(this, str, len, glyphs, nglyphs, static_cast<int>(flags.toInt()), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFontEngineBox::stringToCMap(str, len, glyphs, nglyphs, flags);
  }

  //  void QFontEngineBox::recalcAdvances(QGlyphLayout *a0, ShaperFlags a1)
  //      const
  void recalcAdvances(
      QGlyphLayout *a0,
      QFontEngine::ShaperFlags a1) const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQTestFontEngineCall2 cuteCall = reinterpret_cast<CuteQTestFontEngineCall2>(taken[2]);
      cuteCall(this, a0, static_cast<int>(a1.toInt()), &cuteHandled);
      if (cuteHandled) return;
    }
    QFontEngineBox::recalcAdvances(a0, a1);
  }

  //  void QFontEngineBox::addOutlineToPath(qreal x, qreal y, const
  //      QGlyphLayout &glyphs, QPainterPath *path, QTextItem::RenderFlags
  //      flags)
  void addOutlineToPath(
      qreal x,
      qreal y,
      const QGlyphLayout &glyphs,
      QPainterPath *path,
      QTextItem::RenderFlags flags) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQTestFontEngineCall3 cuteCall = reinterpret_cast<CuteQTestFontEngineCall3>(taken[3]);
      cuteCall(this, x, y, &glyphs, path, static_cast<int>(flags.toInt()), &cuteHandled);
      if (cuteHandled) return;
    }
    QFontEngineBox::addOutlineToPath(x, y, glyphs, path, flags);
  }

  //  glyph_metrics_t QFontEngineBox::boundingBox(const QGlyphLayout
  //      &glyphs)
  glyph_metrics_t boundingBox(const QGlyphLayout &glyphs) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQTestFontEngineCall4 cuteCall = reinterpret_cast<CuteQTestFontEngineCall4>(taken[4]);
      const glyph_metrics_t * cuteGiven = cuteCall(this, &glyphs, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QFontEngineBox::boundingBox(glyphs);
  }

  //  glyph_metrics_t QFontEngineBox::boundingBox(glyph_t glyph)
  glyph_metrics_t boundingBox(glyph_t glyph) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQTestFontEngineCall5 cuteCall = reinterpret_cast<CuteQTestFontEngineCall5>(taken[5]);
      const glyph_metrics_t * cuteGiven = cuteCall(this, glyph, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QFontEngineBox::boundingBox(glyph);
  }

  //  QFontEngine *QFontEngineBox::cloneWithSize(qreal pixelSize) const
  QFontEngine *cloneWithSize(qreal pixelSize) const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQTestFontEngineCall6 cuteCall = reinterpret_cast<CuteQTestFontEngineCall6>(taken[6]);
      void * cuteGiven = cuteCall(this, pixelSize, &cuteHandled);
      if (cuteHandled) return static_cast<QFontEngine *>(cuteGiven);
    }
    return QFontEngineBox::cloneWithSize(pixelSize);
  }

  //  QFixed QFontEngineBox::emSquareSize() const
  QFixed emSquareSize() const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQTestFontEngineCall7 cuteCall = reinterpret_cast<CuteQTestFontEngineCall7>(taken[7]);
      const QFixed * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QFontEngineBox::emSquareSize();
  }

  //  QFixed QFontEngineBox::ascent() const
  QFixed ascent() const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQTestFontEngineCall8 cuteCall = reinterpret_cast<CuteQTestFontEngineCall8>(taken[8]);
      const QFixed * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QFontEngineBox::ascent();
  }

  //  QFixed QFontEngineBox::capHeight() const
  QFixed capHeight() const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQTestFontEngineCall9 cuteCall = reinterpret_cast<CuteQTestFontEngineCall9>(taken[9]);
      const QFixed * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QFontEngineBox::capHeight();
  }

  //  QFixed QFontEngineBox::descent() const
  QFixed descent() const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQTestFontEngineCall10 cuteCall = reinterpret_cast<CuteQTestFontEngineCall10>(taken[10]);
      const QFixed * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QFontEngineBox::descent();
  }

  //  QFixed QFontEngineBox::leading() const
  QFixed leading() const override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQTestFontEngineCall11 cuteCall = reinterpret_cast<CuteQTestFontEngineCall11>(taken[11]);
      const QFixed * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QFontEngineBox::leading();
  }

  //  qreal QFontEngineBox::maxCharWidth() const
  qreal maxCharWidth() const override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQTestFontEngineCall12 cuteCall = reinterpret_cast<CuteQTestFontEngineCall12>(taken[12]);
      qreal cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFontEngineBox::maxCharWidth();
  }

  //  qreal QFontEngineBox::minLeftBearing() const
  qreal minLeftBearing() const override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQTestFontEngineCall13 cuteCall = reinterpret_cast<CuteQTestFontEngineCall13>(taken[13]);
      qreal cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFontEngineBox::minLeftBearing();
  }

  //  qreal QFontEngineBox::minRightBearing() const
  qreal minRightBearing() const override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQTestFontEngineCall14 cuteCall = reinterpret_cast<CuteQTestFontEngineCall14>(taken[14]);
      qreal cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFontEngineBox::minRightBearing();
  }

  //  QImage QFontEngineBox::alphaMapForGlyph(glyph_t a0)
  QImage alphaMapForGlyph(glyph_t a0) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQTestFontEngineCall15 cuteCall = reinterpret_cast<CuteQTestFontEngineCall15>(taken[15]);
      const QImage * cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QFontEngineBox::alphaMapForGlyph(a0);
  }

  //  bool QFontEngineBox::canRender(const QChar *string, int len) const
  bool canRender(const QChar *string, int len) const override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQTestFontEngineCall16 cuteCall = reinterpret_cast<CuteQTestFontEngineCall16>(taken[16]);
      bool cuteGiven = cuteCall(this, string, len, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFontEngineBox::canRender(string, len);
  }

  //  Properties QFontEngine::properties() const
  QFontEngine::Properties properties() const override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQTestFontEngineCall17 cuteCall = reinterpret_cast<CuteQTestFontEngineCall17>(taken[17]);
      const QFontEngine::Properties * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QFontEngine::properties();
  }

  //  void QFontEngine::getUnscaledGlyph(glyph_t glyph, QPainterPath *path,
  //      glyph_metrics_t *metrics)
  void getUnscaledGlyph(
      glyph_t glyph,
      QPainterPath *path,
      glyph_metrics_t *metrics) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQTestFontEngineCall18 cuteCall = reinterpret_cast<CuteQTestFontEngineCall18>(taken[18]);
      cuteCall(this, glyph, path, metrics, &cuteHandled);
      if (cuteHandled) return;
    }
    QFontEngine::getUnscaledGlyph(glyph, path, metrics);
  }

  //  FaceId QFontEngine::faceId() const
  QFontEngine::FaceId faceId() const override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQTestFontEngineCall19 cuteCall = reinterpret_cast<CuteQTestFontEngineCall19>(taken[19]);
      const QFontEngine::FaceId * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QFontEngine::faceId();
  }

  //  int QFontEngine::synthesized() const
  int synthesized() const override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQTestFontEngineCall20 cuteCall = reinterpret_cast<CuteQTestFontEngineCall20>(taken[20]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFontEngine::synthesized();
  }

  //  bool QFontEngine::supportsHorizontalSubPixelPositions() const
  bool supportsHorizontalSubPixelPositions() const override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQTestFontEngineCall21 cuteCall = reinterpret_cast<CuteQTestFontEngineCall21>(taken[21]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFontEngine::supportsHorizontalSubPixelPositions();
  }

  //  bool QFontEngine::supportsVerticalSubPixelPositions() const
  bool supportsVerticalSubPixelPositions() const override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQTestFontEngineCall22 cuteCall = reinterpret_cast<CuteQTestFontEngineCall22>(taken[22]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFontEngine::supportsVerticalSubPixelPositions();
  }

  //  QFixedPoint QFontEngine::subPixelPositionFor(const QFixedPoint
  //      &position) const
  QFixedPoint subPixelPositionFor(
      const QFixedPoint &position) const override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQTestFontEngineCall23 cuteCall = reinterpret_cast<CuteQTestFontEngineCall23>(taken[23]);
      const QFixedPoint * cuteGiven = cuteCall(this, &position, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QFontEngine::subPixelPositionFor(position);
  }

  //  void QFontEngine::doKerning(QGlyphLayout *a0, ShaperFlags a1) const
  void doKerning(
      QGlyphLayout *a0,
      QFontEngine::ShaperFlags a1) const override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQTestFontEngineCall24 cuteCall = reinterpret_cast<CuteQTestFontEngineCall24>(taken[24]);
      cuteCall(this, a0, static_cast<int>(a1.toInt()), &cuteHandled);
      if (cuteHandled) return;
    }
    QFontEngine::doKerning(a0, a1);
  }

  //  void QFontEngine::addGlyphsToPath(glyph_t *glyphs, QFixedPoint
  //      *positions, int nglyphs, QPainterPath *path,
  //      QTextItem::RenderFlags flags)
  void addGlyphsToPath(
      glyph_t *glyphs,
      QFixedPoint *positions,
      int nglyphs,
      QPainterPath *path,
      QTextItem::RenderFlags flags) override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQTestFontEngineCall25 cuteCall = reinterpret_cast<CuteQTestFontEngineCall25>(taken[25]);
      cuteCall(this, glyphs, positions, nglyphs, path, static_cast<int>(flags.toInt()), &cuteHandled);
      if (cuteHandled) return;
    }
    QFontEngine::addGlyphsToPath(glyphs, positions, nglyphs, path, flags);
  }

  //  QImage QFontEngine::alphaMapForGlyph(glyph_t glyph, const QFixedPoint
  //      &subPixelPosition)
  QImage alphaMapForGlyph(
      glyph_t glyph,
      const QFixedPoint &subPixelPosition) override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQTestFontEngineCall26 cuteCall = reinterpret_cast<CuteQTestFontEngineCall26>(taken[26]);
      const QImage * cuteGiven = cuteCall(this, glyph, &subPixelPosition, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QFontEngine::alphaMapForGlyph(glyph, subPixelPosition);
  }

  //  QImage QFontEngine::alphaMapForGlyph(glyph_t a0, const QTransform &t)
  QImage alphaMapForGlyph(glyph_t a0, const QTransform &t) override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQTestFontEngineCall27 cuteCall = reinterpret_cast<CuteQTestFontEngineCall27>(taken[27]);
      const QImage * cuteGiven = cuteCall(this, a0, &t, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QFontEngine::alphaMapForGlyph(a0, t);
  }

  //  QImage QFontEngine::alphaMapForGlyph(glyph_t a0, const QFixedPoint
  //      &subPixelPosition, const QTransform &t)
  QImage alphaMapForGlyph(
      glyph_t a0,
      const QFixedPoint &subPixelPosition,
      const QTransform &t) override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQTestFontEngineCall28 cuteCall = reinterpret_cast<CuteQTestFontEngineCall28>(taken[28]);
      const QImage * cuteGiven = cuteCall(this, a0, &subPixelPosition, &t, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QFontEngine::alphaMapForGlyph(a0, subPixelPosition, t);
  }

  //  QImage QFontEngine::alphaRGBMapForGlyph(glyph_t a0, const QFixedPoint
  //      &subPixelPosition, const QTransform &t)
  QImage alphaRGBMapForGlyph(
      glyph_t a0,
      const QFixedPoint &subPixelPosition,
      const QTransform &t) override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQTestFontEngineCall29 cuteCall = reinterpret_cast<CuteQTestFontEngineCall29>(taken[29]);
      const QImage * cuteGiven = cuteCall(this, a0, &subPixelPosition, &t, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QFontEngine::alphaRGBMapForGlyph(a0, subPixelPosition, t);
  }

  //  QImage QFontEngine::bitmapForGlyph(glyph_t a0, const QFixedPoint
  //      &subPixelPosition, const QTransform &t, const QColor &color)
  QImage bitmapForGlyph(
      glyph_t a0,
      const QFixedPoint &subPixelPosition,
      const QTransform &t,
      const QColor &color) override {
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQTestFontEngineCall30 cuteCall = reinterpret_cast<CuteQTestFontEngineCall30>(taken[30]);
      const QImage * cuteGiven = cuteCall(this, a0, &subPixelPosition, &t, &color, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QFontEngine::bitmapForGlyph(a0, subPixelPosition, t, color);
  }

  //  Glyph *QFontEngine::glyphData(glyph_t glyph, const QFixedPoint
  //      &subPixelPosition, GlyphFormat neededFormat, const QTransform &t)
  QFontEngine::Glyph *glyphData(
      glyph_t glyph,
      const QFixedPoint &subPixelPosition,
      QFontEngine::GlyphFormat neededFormat,
      const QTransform &t) override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQTestFontEngineCall31 cuteCall = reinterpret_cast<CuteQTestFontEngineCall31>(taken[31]);
      void * cuteGiven = cuteCall(this, glyph, &subPixelPosition, static_cast<int>(neededFormat), &t, &cuteHandled);
      if (cuteHandled) return static_cast<QFontEngine::Glyph *>(cuteGiven);
    }
    return QFontEngine::glyphData(glyph, subPixelPosition, neededFormat, t);
  }

  //  bool QFontEngine::hasInternalCaching() const
  bool hasInternalCaching() const override {
    if (taken[32]) {
      int cuteHandled = 0;
      CuteQTestFontEngineCall32 cuteCall = reinterpret_cast<CuteQTestFontEngineCall32>(taken[32]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFontEngine::hasInternalCaching();
  }

  //  glyph_metrics_t QFontEngine::alphaMapBoundingBox(glyph_t glyph, const
  //      QFixedPoint &a1, const QTransform &matrix, GlyphFormat a3)
  glyph_metrics_t alphaMapBoundingBox(
      glyph_t glyph,
      const QFixedPoint &a1,
      const QTransform &matrix,
      QFontEngine::GlyphFormat a3) override {
    if (taken[33]) {
      int cuteHandled = 0;
      CuteQTestFontEngineCall33 cuteCall = reinterpret_cast<CuteQTestFontEngineCall33>(taken[33]);
      const glyph_metrics_t * cuteGiven = cuteCall(this, glyph, &a1, &matrix, static_cast<int>(a3), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QFontEngine::alphaMapBoundingBox(glyph, a1, matrix, a3);
  }

  //  void QFontEngine::removeGlyphFromCache(glyph_t a0)
  void removeGlyphFromCache(glyph_t a0) override {
    if (taken[34]) {
      int cuteHandled = 0;
      CuteQTestFontEngineCall34 cuteCall = reinterpret_cast<CuteQTestFontEngineCall34>(taken[34]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QFontEngine::removeGlyphFromCache(a0);
  }

  //  glyph_metrics_t QFontEngine::boundingBox(glyph_t glyph, const
  //      QTransform &matrix)
  glyph_metrics_t boundingBox(
      glyph_t glyph,
      const QTransform &matrix) override {
    if (taken[35]) {
      int cuteHandled = 0;
      CuteQTestFontEngineCall35 cuteCall = reinterpret_cast<CuteQTestFontEngineCall35>(taken[35]);
      const glyph_metrics_t * cuteGiven = cuteCall(this, glyph, &matrix, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QFontEngine::boundingBox(glyph, matrix);
  }

  //  QFixed QFontEngine::xHeight() const
  QFixed xHeight() const override {
    if (taken[36]) {
      int cuteHandled = 0;
      CuteQTestFontEngineCall36 cuteCall = reinterpret_cast<CuteQTestFontEngineCall36>(taken[36]);
      const QFixed * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QFontEngine::xHeight();
  }

  //  QFixed QFontEngine::averageCharWidth() const
  QFixed averageCharWidth() const override {
    if (taken[37]) {
      int cuteHandled = 0;
      CuteQTestFontEngineCall37 cuteCall = reinterpret_cast<CuteQTestFontEngineCall37>(taken[37]);
      const QFixed * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QFontEngine::averageCharWidth();
  }

  //  QFixed QFontEngine::lineThickness() const
  QFixed lineThickness() const override {
    if (taken[38]) {
      int cuteHandled = 0;
      CuteQTestFontEngineCall38 cuteCall = reinterpret_cast<CuteQTestFontEngineCall38>(taken[38]);
      const QFixed * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QFontEngine::lineThickness();
  }

  //  QFixed QFontEngine::underlinePosition() const
  QFixed underlinePosition() const override {
    if (taken[39]) {
      int cuteHandled = 0;
      CuteQTestFontEngineCall39 cuteCall = reinterpret_cast<CuteQTestFontEngineCall39>(taken[39]);
      const QFixed * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QFontEngine::underlinePosition();
  }

  //  void QFontEngine::getGlyphBearings(glyph_t glyph, qreal *leftBearing,
  //      qreal *rightBearing)
  void getGlyphBearings(
      glyph_t glyph,
      qreal *leftBearing,
      qreal *rightBearing) override {
    if (taken[40]) {
      int cuteHandled = 0;
      CuteQTestFontEngineCall40 cuteCall = reinterpret_cast<CuteQTestFontEngineCall40>(taken[40]);
      cuteCall(this, glyph, leftBearing, rightBearing, &cuteHandled);
      if (cuteHandled) return;
    }
    QFontEngine::getGlyphBearings(glyph, leftBearing, rightBearing);
  }

  //  bool QFontEngine::supportsTransformation(const QTransform &transform)
  //      const
  bool supportsTransformation(const QTransform &transform) const override {
    if (taken[41]) {
      int cuteHandled = 0;
      CuteQTestFontEngineCall41 cuteCall = reinterpret_cast<CuteQTestFontEngineCall41>(taken[41]);
      bool cuteGiven = cuteCall(this, &transform, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFontEngine::supportsTransformation(transform);
  }

  //  int QFontEngine::glyphCount() const
  int glyphCount() const override {
    if (taken[42]) {
      int cuteHandled = 0;
      CuteQTestFontEngineCall42 cuteCall = reinterpret_cast<CuteQTestFontEngineCall42>(taken[42]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFontEngine::glyphCount();
  }

  //  int QFontEngine::glyphMargin(GlyphFormat format)
  int glyphMargin(QFontEngine::GlyphFormat format) override {
    if (taken[43]) {
      int cuteHandled = 0;
      CuteQTestFontEngineCall43 cuteCall = reinterpret_cast<CuteQTestFontEngineCall43>(taken[43]);
      int cuteGiven = cuteCall(this, static_cast<int>(format), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFontEngine::glyphMargin(format);
  }

  //  Qt::HANDLE QFontEngine::handle() const
  Qt::HANDLE handle() const override {
    if (taken[44]) {
      int cuteHandled = 0;
      CuteQTestFontEngineCall44 cuteCall = reinterpret_cast<CuteQTestFontEngineCall44>(taken[44]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<Qt::HANDLE>(cuteGiven);
    }
    return QFontEngine::handle();
  }

  //  QList<QFontVariableAxis> QFontEngine::variableAxes() const
  QList<QFontVariableAxis> variableAxes() const override {
    if (taken[45]) {
      int cuteHandled = 0;
      CuteQTestFontEngineCall45 cuteCall = reinterpret_cast<CuteQTestFontEngineCall45>(taken[45]);
      const QList<QFontVariableAxis> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QFontEngine::variableAxes();
  }

  //  QString QFontEngine::glyphName(glyph_t index) const
  QString glyphName(glyph_t index) const override {
    if (taken[46]) {
      int cuteHandled = 0;
      CuteQTestFontEngineCall46 cuteCall = reinterpret_cast<CuteQTestFontEngineCall46>(taken[46]);
      QString * cuteGiven = cuteCall(this, index, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QFontEngine::glyphName(index);
  }

  //  glyph_t QFontEngine::findGlyph(QLatin1StringView name) const
  glyph_t findGlyph(QLatin1StringView name) const override {
    if (taken[47]) {
      int cuteHandled = 0;
      CuteQTestFontEngineCall47 cuteCall = reinterpret_cast<CuteQTestFontEngineCall47>(taken[47]);
      glyph_t cuteGiven = cuteCall(this, &name, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFontEngine::findGlyph(name);
  }

  //  int QFontEngine::getPointInOutline(glyph_t glyph, int flags, quint32
  //      point, QFixed *xpos, QFixed *ypos, quint32 *nPoints)
  int getPointInOutline(
      glyph_t glyph,
      int flags,
      quint32 point,
      QFixed *xpos,
      QFixed *ypos,
      quint32 *nPoints) override {
    if (taken[48]) {
      int cuteHandled = 0;
      CuteQTestFontEngineCall48 cuteCall = reinterpret_cast<CuteQTestFontEngineCall48>(taken[48]);
      int cuteGiven = cuteCall(this, glyph, flags, point, xpos, ypos, nPoints, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFontEngine::getPointInOutline(glyph, flags, point, xpos, ypos, nPoints);
  }

  //  bool QFontEngine::hasUnreliableGlyphOutline() const
  bool hasUnreliableGlyphOutline() const override {
    if (taken[49]) {
      int cuteHandled = 0;
      CuteQTestFontEngineCall49 cuteCall = reinterpret_cast<CuteQTestFontEngineCall49>(taken[49]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFontEngine::hasUnreliableGlyphOutline();
  }

  //  bool
  //      QFontEngine::expectsGammaCorrectedBlending(QFontEngine::GlyphForm
  //      at format) const
  bool expectsGammaCorrectedBlending(
      QFontEngine::GlyphFormat format) const override {
    if (taken[50]) {
      int cuteHandled = 0;
      CuteQTestFontEngineCall50 cuteCall = reinterpret_cast<CuteQTestFontEngineCall50>(taken[50]);
      bool cuteGiven = cuteCall(this, static_cast<int>(format), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFontEngine::expectsGammaCorrectedBlending(format);
  }

  //  void QFontEngine::setDefaultHintStyle(HintStyle a0)
  void setDefaultHintStyle(QFontEngine::HintStyle a0) override {
    if (taken[51]) {
      int cuteHandled = 0;
      CuteQTestFontEngineCall51 cuteCall = reinterpret_cast<CuteQTestFontEngineCall51>(taken[51]);
      cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled) return;
    }
    QFontEngine::setDefaultHintStyle(a0);
  }

  //  void QFontEngine::initializeHeightMetrics() const
  void initializeHeightMetrics() const override {
    if (taken[52]) {
      int cuteHandled = 0;
      CuteQTestFontEngineCall52 cuteCall = reinterpret_cast<CuteQTestFontEngineCall52>(taken[52]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QFontEngine::initializeHeightMetrics();
  }
};

//  a Python function taken by a CuteQTestFontEngine, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QTestFontEngine(
    QTestFontEngine *self,
    const char *key,
    void *call) {
  return static_cast<CuteQTestFontEngine *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QTestFontEngine, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTestFontEngine() {
  return new QMetaType(QMetaType::fromType<QTestFontEngine>());
}
