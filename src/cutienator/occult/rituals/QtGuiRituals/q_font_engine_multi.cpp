//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qfontengine_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qfontengine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qtextengine_p.h>
#include <QtGui/private/qfixed_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qimage.h>
#include <QtGui/qtransform.h>
#include <QtGui/qfontvariableaxis.h>
#include <QtCore/qlatin1stringview.h>
#include <QtGui/qcolor.h>
#include <QtCore/qlist.h>
#include <cstring>

//  Only a class built on QFontEngineMulti may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQFontEngineMulti : QFontEngineMulti {
  using QFontEngineMulti::ensureFallbackFamiliesQueried;
  using QFontEngineMulti::shouldLoadFontEngineForCharacter;
  using QFontEngineMulti::loadEngine;
};

//  A QFontEngineMulti that Python can take functions over in. Every QFontEngineMulti
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef int (*CuteQFontEngineMultiCall0)(const void *, int *);
typedef glyph_t (*CuteQFontEngineMultiCall1)(const void *, uint, int *);
typedef int (*CuteQFontEngineMultiCall2)(const void *, const QChar *, int, QGlyphLayout *, int *, int, int *);
typedef const glyph_metrics_t * (*CuteQFontEngineMultiCall3)(const void *, const QGlyphLayout *, int *);
typedef const glyph_metrics_t * (*CuteQFontEngineMultiCall4)(const void *, glyph_t, int *);
typedef void (*CuteQFontEngineMultiCall5)(const void *, QGlyphLayout *, int, int *);
typedef void (*CuteQFontEngineMultiCall6)(const void *, QGlyphLayout *, int, int *);
typedef void (*CuteQFontEngineMultiCall7)(const void *, qreal, qreal, const QGlyphLayout *, QPainterPath *, int, int *);
typedef void (*CuteQFontEngineMultiCall8)(const void *, glyph_t, qreal *, qreal *, int *);
typedef const QFixed * (*CuteQFontEngineMultiCall9)(const void *, int *);
typedef const QFixed * (*CuteQFontEngineMultiCall10)(const void *, int *);
typedef const QFixed * (*CuteQFontEngineMultiCall11)(const void *, int *);
typedef const QFixed * (*CuteQFontEngineMultiCall12)(const void *, int *);
typedef const QFixed * (*CuteQFontEngineMultiCall13)(const void *, int *);
typedef const QFixed * (*CuteQFontEngineMultiCall14)(const void *, int *);
typedef const QFixed * (*CuteQFontEngineMultiCall15)(const void *, int *);
typedef const QImage * (*CuteQFontEngineMultiCall16)(const void *, glyph_t, int *);
typedef const QImage * (*CuteQFontEngineMultiCall17)(const void *, glyph_t, const QFixedPoint *, int *);
typedef const QImage * (*CuteQFontEngineMultiCall18)(const void *, glyph_t, const QTransform *, int *);
typedef const QImage * (*CuteQFontEngineMultiCall19)(const void *, glyph_t, const QFixedPoint *, const QTransform *, int *);
typedef const QImage * (*CuteQFontEngineMultiCall20)(const void *, glyph_t, const QFixedPoint *, const QTransform *, int *);
typedef const QFixed * (*CuteQFontEngineMultiCall21)(const void *, int *);
typedef const QFixed * (*CuteQFontEngineMultiCall22)(const void *, int *);
typedef qreal (*CuteQFontEngineMultiCall23)(const void *, int *);
typedef qreal (*CuteQFontEngineMultiCall24)(const void *, int *);
typedef qreal (*CuteQFontEngineMultiCall25)(const void *, int *);
typedef const QList<QFontVariableAxis> * (*CuteQFontEngineMultiCall26)(const void *, int *);
typedef bool (*CuteQFontEngineMultiCall27)(const void *, const QChar *, int, int *);
typedef QString * (*CuteQFontEngineMultiCall28)(const void *, glyph_t, int *);
typedef glyph_t (*CuteQFontEngineMultiCall29)(const void *, const QLatin1String *, int *);
typedef void (*CuteQFontEngineMultiCall30)(const void *, int *);
typedef bool (*CuteQFontEngineMultiCall31)(const void *, int, uint, int *);
typedef void * (*CuteQFontEngineMultiCall32)(const void *, int, int *);
typedef const QFontEngine::Properties * (*CuteQFontEngineMultiCall33)(const void *, int *);
typedef void (*CuteQFontEngineMultiCall34)(const void *, glyph_t, QPainterPath *, glyph_metrics_t *, int *);
typedef const QFontEngine::FaceId * (*CuteQFontEngineMultiCall35)(const void *, int *);
typedef int (*CuteQFontEngineMultiCall36)(const void *, int *);
typedef bool (*CuteQFontEngineMultiCall37)(const void *, int *);
typedef bool (*CuteQFontEngineMultiCall38)(const void *, int *);
typedef const QFixedPoint * (*CuteQFontEngineMultiCall39)(const void *, const QFixedPoint *, int *);
typedef void (*CuteQFontEngineMultiCall40)(const void *, glyph_t *, QFixedPoint *, int, QPainterPath *, int, int *);
typedef const QImage * (*CuteQFontEngineMultiCall41)(const void *, glyph_t, const QFixedPoint *, const QTransform *, const QColor *, int *);
typedef void * (*CuteQFontEngineMultiCall42)(const void *, glyph_t, const QFixedPoint *, int, const QTransform *, int *);
typedef bool (*CuteQFontEngineMultiCall43)(const void *, int *);
typedef const glyph_metrics_t * (*CuteQFontEngineMultiCall44)(const void *, glyph_t, const QFixedPoint *, const QTransform *, int, int *);
typedef void (*CuteQFontEngineMultiCall45)(const void *, glyph_t, int *);
typedef const glyph_metrics_t * (*CuteQFontEngineMultiCall46)(const void *, glyph_t, const QTransform *, int *);
typedef bool (*CuteQFontEngineMultiCall47)(const void *, const QTransform *, int *);
typedef int (*CuteQFontEngineMultiCall48)(const void *, int, int *);
typedef void * (*CuteQFontEngineMultiCall49)(const void *, qreal, int *);
typedef void * (*CuteQFontEngineMultiCall50)(const void *, int *);
typedef int (*CuteQFontEngineMultiCall51)(const void *, glyph_t, int, quint32, QFixed *, QFixed *, quint32 *, int *);
typedef bool (*CuteQFontEngineMultiCall52)(const void *, int *);
typedef bool (*CuteQFontEngineMultiCall53)(const void *, int, int *);
typedef void (*CuteQFontEngineMultiCall54)(const void *, int, int *);
typedef void (*CuteQFontEngineMultiCall55)(const void *, int *);
class CuteQFontEngineMulti : public QFontEngineMulti {
public:
  using QFontEngineMulti::QFontEngineMulti;
  void *taken[56] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK11QFontEngine10glyphCountEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine10glyphIndexEj")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine12stringToCMapEPK5QChariP12QGlyphLayoutPi6QFlagsINS_10ShaperFlagEE")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QFontEngine11boundingBoxERK12QGlyphLayout")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QFontEngine11boundingBoxEj")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine14recalcAdvancesEP12QGlyphLayout6QFlagsINS_10ShaperFlagEE")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine9doKerningEP12QGlyphLayout6QFlagsINS_10ShaperFlagEE")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QFontEngine16addOutlineToPathEddRK12QGlyphLayoutP12QPainterPath6QFlagsIN9QTextItem10RenderFlagEE")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QFontEngine16getGlyphBearingsEjPdS0_")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine12emSquareSizeEv")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine6ascentEv")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine9capHeightEv")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine7descentEv")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine7leadingEv")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine7xHeightEv")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine16averageCharWidthEv")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QFontEngine16alphaMapForGlyphEj")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QFontEngine16alphaMapForGlyphEjRK11QFixedPoint")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QFontEngine16alphaMapForGlyphEjRK10QTransform")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QFontEngine16alphaMapForGlyphEjRK11QFixedPointRK10QTransform")) {
      taken[19] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QFontEngine19alphaRGBMapForGlyphEjRK11QFixedPointRK10QTransform")) {
      taken[20] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine13lineThicknessEv")) {
      taken[21] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine17underlinePositionEv")) {
      taken[22] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine12maxCharWidthEv")) {
      taken[23] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine14minLeftBearingEv")) {
      taken[24] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine15minRightBearingEv")) {
      taken[25] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine12variableAxesEv")) {
      taken[26] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine9canRenderEPK5QChari")) {
      taken[27] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine9glyphNameEj")) {
      taken[28] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine9findGlyphE13QLatin1String")) {
      taken[29] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QFontEngineMulti29ensureFallbackFamiliesQueriedEv")) {
      taken[30] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QFontEngineMulti32shouldLoadFontEngineForCharacterEij")) {
      taken[31] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QFontEngineMulti10loadEngineEi")) {
      taken[32] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine10propertiesEv")) {
      taken[33] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QFontEngine16getUnscaledGlyphEjP12QPainterPathP15glyph_metrics_t")) {
      taken[34] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine6faceIdEv")) {
      taken[35] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine11synthesizedEv")) {
      taken[36] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine35supportsHorizontalSubPixelPositionsEv")) {
      taken[37] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine33supportsVerticalSubPixelPositionsEv")) {
      taken[38] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine19subPixelPositionForERK11QFixedPoint")) {
      taken[39] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QFontEngine15addGlyphsToPathEPjP11QFixedPointiP12QPainterPath6QFlagsIN9QTextItem10RenderFlagEE")) {
      taken[40] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QFontEngine14bitmapForGlyphEjRK11QFixedPointRK10QTransformRK6QColor")) {
      taken[41] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QFontEngine9glyphDataEjRK11QFixedPointNS_11GlyphFormatERK10QTransform")) {
      taken[42] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine18hasInternalCachingEv")) {
      taken[43] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QFontEngine19alphaMapBoundingBoxEjRK11QFixedPointRK10QTransformNS_11GlyphFormatE")) {
      taken[44] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QFontEngine20removeGlyphFromCacheEj")) {
      taken[45] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QFontEngine11boundingBoxEjRK10QTransform")) {
      taken[46] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine22supportsTransformationERK10QTransform")) {
      taken[47] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QFontEngine11glyphMarginENS_11GlyphFormatE")) {
      taken[48] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine13cloneWithSizeEd")) {
      taken[49] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine6handleEv")) {
      taken[50] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QFontEngine17getPointInOutlineEjijP6QFixedS1_Pj")) {
      taken[51] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine25hasUnreliableGlyphOutlineEv")) {
      taken[52] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine29expectsGammaCorrectedBlendingENS_11GlyphFormatE")) {
      taken[53] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QFontEngine19setDefaultHintStyleENS_9HintStyleE")) {
      taken[54] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine23initializeHeightMetricsEv")) {
      taken[55] = call;
      return true;
    }
    return false;
  }

  //  int QFontEngineMulti::glyphCount() const
  int glyphCount() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQFontEngineMultiCall0 cuteCall = reinterpret_cast<CuteQFontEngineMultiCall0>(taken[0]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFontEngineMulti::glyphCount();
  }

  //  glyph_t QFontEngineMulti::glyphIndex(uint ucs4) const
  glyph_t glyphIndex(uint ucs4) const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQFontEngineMultiCall1 cuteCall = reinterpret_cast<CuteQFontEngineMultiCall1>(taken[1]);
      glyph_t cuteGiven = cuteCall(this, ucs4, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFontEngineMulti::glyphIndex(ucs4);
  }

  //  int QFontEngineMulti::stringToCMap(const QChar *str, int len,
  //      QGlyphLayout *glyphs, int *nglyphs, ShaperFlags flags) const
  int stringToCMap(
      const QChar *str,
      int len,
      QGlyphLayout *glyphs,
      int *nglyphs,
      QFontEngine::ShaperFlags flags) const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQFontEngineMultiCall2 cuteCall = reinterpret_cast<CuteQFontEngineMultiCall2>(taken[2]);
      int cuteGiven = cuteCall(this, str, len, glyphs, nglyphs, static_cast<int>(flags.toInt()), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFontEngineMulti::stringToCMap(str, len, glyphs, nglyphs, flags);
  }

  //  glyph_metrics_t QFontEngineMulti::boundingBox(const QGlyphLayout
  //      &glyphs)
  glyph_metrics_t boundingBox(const QGlyphLayout &glyphs) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQFontEngineMultiCall3 cuteCall = reinterpret_cast<CuteQFontEngineMultiCall3>(taken[3]);
      const glyph_metrics_t * cuteGiven = cuteCall(this, &glyphs, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QFontEngineMulti::boundingBox(glyphs);
  }

  //  glyph_metrics_t QFontEngineMulti::boundingBox(glyph_t glyph)
  glyph_metrics_t boundingBox(glyph_t glyph) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQFontEngineMultiCall4 cuteCall = reinterpret_cast<CuteQFontEngineMultiCall4>(taken[4]);
      const glyph_metrics_t * cuteGiven = cuteCall(this, glyph, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QFontEngineMulti::boundingBox(glyph);
  }

  //  void QFontEngineMulti::recalcAdvances(QGlyphLayout *a0, ShaperFlags
  //      a1) const
  void recalcAdvances(
      QGlyphLayout *a0,
      QFontEngine::ShaperFlags a1) const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQFontEngineMultiCall5 cuteCall = reinterpret_cast<CuteQFontEngineMultiCall5>(taken[5]);
      cuteCall(this, a0, static_cast<int>(a1.toInt()), &cuteHandled);
      if (cuteHandled) return;
    }
    QFontEngineMulti::recalcAdvances(a0, a1);
  }

  //  void QFontEngineMulti::doKerning(QGlyphLayout *a0, ShaperFlags a1)
  //      const
  void doKerning(
      QGlyphLayout *a0,
      QFontEngine::ShaperFlags a1) const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQFontEngineMultiCall6 cuteCall = reinterpret_cast<CuteQFontEngineMultiCall6>(taken[6]);
      cuteCall(this, a0, static_cast<int>(a1.toInt()), &cuteHandled);
      if (cuteHandled) return;
    }
    QFontEngineMulti::doKerning(a0, a1);
  }

  //  void QFontEngineMulti::addOutlineToPath(qreal a0, qreal a1, const
  //      QGlyphLayout &a2, QPainterPath *a3, QTextItem::RenderFlags flags)
  void addOutlineToPath(
      qreal a0,
      qreal a1,
      const QGlyphLayout &a2,
      QPainterPath *a3,
      QTextItem::RenderFlags flags) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQFontEngineMultiCall7 cuteCall = reinterpret_cast<CuteQFontEngineMultiCall7>(taken[7]);
      cuteCall(this, a0, a1, &a2, a3, static_cast<int>(flags.toInt()), &cuteHandled);
      if (cuteHandled) return;
    }
    QFontEngineMulti::addOutlineToPath(a0, a1, a2, a3, flags);
  }

  //  void QFontEngineMulti::getGlyphBearings(glyph_t glyph, qreal
  //      *leftBearing, qreal *rightBearing)
  void getGlyphBearings(
      glyph_t glyph,
      qreal *leftBearing,
      qreal *rightBearing) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQFontEngineMultiCall8 cuteCall = reinterpret_cast<CuteQFontEngineMultiCall8>(taken[8]);
      cuteCall(this, glyph, leftBearing, rightBearing, &cuteHandled);
      if (cuteHandled) return;
    }
    QFontEngineMulti::getGlyphBearings(glyph, leftBearing, rightBearing);
  }

  //  QFixed QFontEngineMulti::emSquareSize() const
  QFixed emSquareSize() const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQFontEngineMultiCall9 cuteCall = reinterpret_cast<CuteQFontEngineMultiCall9>(taken[9]);
      const QFixed * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QFontEngineMulti::emSquareSize();
  }

  //  QFixed QFontEngineMulti::ascent() const
  QFixed ascent() const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQFontEngineMultiCall10 cuteCall = reinterpret_cast<CuteQFontEngineMultiCall10>(taken[10]);
      const QFixed * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QFontEngineMulti::ascent();
  }

  //  QFixed QFontEngineMulti::capHeight() const
  QFixed capHeight() const override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQFontEngineMultiCall11 cuteCall = reinterpret_cast<CuteQFontEngineMultiCall11>(taken[11]);
      const QFixed * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QFontEngineMulti::capHeight();
  }

  //  QFixed QFontEngineMulti::descent() const
  QFixed descent() const override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQFontEngineMultiCall12 cuteCall = reinterpret_cast<CuteQFontEngineMultiCall12>(taken[12]);
      const QFixed * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QFontEngineMulti::descent();
  }

  //  QFixed QFontEngineMulti::leading() const
  QFixed leading() const override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQFontEngineMultiCall13 cuteCall = reinterpret_cast<CuteQFontEngineMultiCall13>(taken[13]);
      const QFixed * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QFontEngineMulti::leading();
  }

  //  QFixed QFontEngineMulti::xHeight() const
  QFixed xHeight() const override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQFontEngineMultiCall14 cuteCall = reinterpret_cast<CuteQFontEngineMultiCall14>(taken[14]);
      const QFixed * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QFontEngineMulti::xHeight();
  }

  //  QFixed QFontEngineMulti::averageCharWidth() const
  QFixed averageCharWidth() const override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQFontEngineMultiCall15 cuteCall = reinterpret_cast<CuteQFontEngineMultiCall15>(taken[15]);
      const QFixed * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QFontEngineMulti::averageCharWidth();
  }

  //  QImage QFontEngineMulti::alphaMapForGlyph(glyph_t a0)
  QImage alphaMapForGlyph(glyph_t a0) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQFontEngineMultiCall16 cuteCall = reinterpret_cast<CuteQFontEngineMultiCall16>(taken[16]);
      const QImage * cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QFontEngineMulti::alphaMapForGlyph(a0);
  }

  //  QImage QFontEngineMulti::alphaMapForGlyph(glyph_t glyph, const
  //      QFixedPoint &subPixelPosition)
  QImage alphaMapForGlyph(
      glyph_t glyph,
      const QFixedPoint &subPixelPosition) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQFontEngineMultiCall17 cuteCall = reinterpret_cast<CuteQFontEngineMultiCall17>(taken[17]);
      const QImage * cuteGiven = cuteCall(this, glyph, &subPixelPosition, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QFontEngineMulti::alphaMapForGlyph(glyph, subPixelPosition);
  }

  //  QImage QFontEngineMulti::alphaMapForGlyph(glyph_t a0, const
  //      QTransform &t)
  QImage alphaMapForGlyph(glyph_t a0, const QTransform &t) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQFontEngineMultiCall18 cuteCall = reinterpret_cast<CuteQFontEngineMultiCall18>(taken[18]);
      const QImage * cuteGiven = cuteCall(this, a0, &t, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QFontEngineMulti::alphaMapForGlyph(a0, t);
  }

  //  QImage QFontEngineMulti::alphaMapForGlyph(glyph_t a0, const
  //      QFixedPoint &subPixelPosition, const QTransform &t)
  QImage alphaMapForGlyph(
      glyph_t a0,
      const QFixedPoint &subPixelPosition,
      const QTransform &t) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQFontEngineMultiCall19 cuteCall = reinterpret_cast<CuteQFontEngineMultiCall19>(taken[19]);
      const QImage * cuteGiven = cuteCall(this, a0, &subPixelPosition, &t, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QFontEngineMulti::alphaMapForGlyph(a0, subPixelPosition, t);
  }

  //  QImage QFontEngineMulti::alphaRGBMapForGlyph(glyph_t a0, const
  //      QFixedPoint &subPixelPosition, const QTransform &t)
  QImage alphaRGBMapForGlyph(
      glyph_t a0,
      const QFixedPoint &subPixelPosition,
      const QTransform &t) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQFontEngineMultiCall20 cuteCall = reinterpret_cast<CuteQFontEngineMultiCall20>(taken[20]);
      const QImage * cuteGiven = cuteCall(this, a0, &subPixelPosition, &t, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QFontEngineMulti::alphaRGBMapForGlyph(a0, subPixelPosition, t);
  }

  //  QFixed QFontEngineMulti::lineThickness() const
  QFixed lineThickness() const override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQFontEngineMultiCall21 cuteCall = reinterpret_cast<CuteQFontEngineMultiCall21>(taken[21]);
      const QFixed * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QFontEngineMulti::lineThickness();
  }

  //  QFixed QFontEngineMulti::underlinePosition() const
  QFixed underlinePosition() const override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQFontEngineMultiCall22 cuteCall = reinterpret_cast<CuteQFontEngineMultiCall22>(taken[22]);
      const QFixed * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QFontEngineMulti::underlinePosition();
  }

  //  qreal QFontEngineMulti::maxCharWidth() const
  qreal maxCharWidth() const override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQFontEngineMultiCall23 cuteCall = reinterpret_cast<CuteQFontEngineMultiCall23>(taken[23]);
      qreal cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFontEngineMulti::maxCharWidth();
  }

  //  qreal QFontEngineMulti::minLeftBearing() const
  qreal minLeftBearing() const override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQFontEngineMultiCall24 cuteCall = reinterpret_cast<CuteQFontEngineMultiCall24>(taken[24]);
      qreal cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFontEngineMulti::minLeftBearing();
  }

  //  qreal QFontEngineMulti::minRightBearing() const
  qreal minRightBearing() const override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQFontEngineMultiCall25 cuteCall = reinterpret_cast<CuteQFontEngineMultiCall25>(taken[25]);
      qreal cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFontEngineMulti::minRightBearing();
  }

  //  QList<QFontVariableAxis> QFontEngineMulti::variableAxes() const
  QList<QFontVariableAxis> variableAxes() const override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQFontEngineMultiCall26 cuteCall = reinterpret_cast<CuteQFontEngineMultiCall26>(taken[26]);
      const QList<QFontVariableAxis> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QFontEngineMulti::variableAxes();
  }

  //  bool QFontEngineMulti::canRender(const QChar *string, int len) const
  bool canRender(const QChar *string, int len) const override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQFontEngineMultiCall27 cuteCall = reinterpret_cast<CuteQFontEngineMultiCall27>(taken[27]);
      bool cuteGiven = cuteCall(this, string, len, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFontEngineMulti::canRender(string, len);
  }

  //  QString QFontEngineMulti::glyphName(glyph_t glyph) const
  QString glyphName(glyph_t glyph) const override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQFontEngineMultiCall28 cuteCall = reinterpret_cast<CuteQFontEngineMultiCall28>(taken[28]);
      QString * cuteGiven = cuteCall(this, glyph, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QFontEngineMulti::glyphName(glyph);
  }

  //  glyph_t QFontEngineMulti::findGlyph(QLatin1StringView name) const
  glyph_t findGlyph(QLatin1StringView name) const override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQFontEngineMultiCall29 cuteCall = reinterpret_cast<CuteQFontEngineMultiCall29>(taken[29]);
      glyph_t cuteGiven = cuteCall(this, &name, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFontEngineMulti::findGlyph(name);
  }

  //  void QFontEngineMulti::ensureFallbackFamiliesQueried()
  void ensureFallbackFamiliesQueried() override {
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQFontEngineMultiCall30 cuteCall = reinterpret_cast<CuteQFontEngineMultiCall30>(taken[30]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QFontEngineMulti::ensureFallbackFamiliesQueried();
  }

  //  bool QFontEngineMulti::shouldLoadFontEngineForCharacter(int at, uint
  //      ucs4) const
  bool shouldLoadFontEngineForCharacter(int at, uint ucs4) const override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQFontEngineMultiCall31 cuteCall = reinterpret_cast<CuteQFontEngineMultiCall31>(taken[31]);
      bool cuteGiven = cuteCall(this, at, ucs4, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFontEngineMulti::shouldLoadFontEngineForCharacter(at, ucs4);
  }

  //  QFontEngine *QFontEngineMulti::loadEngine(int at)
  QFontEngine *loadEngine(int at) override {
    if (taken[32]) {
      int cuteHandled = 0;
      CuteQFontEngineMultiCall32 cuteCall = reinterpret_cast<CuteQFontEngineMultiCall32>(taken[32]);
      void * cuteGiven = cuteCall(this, at, &cuteHandled);
      if (cuteHandled) return static_cast<QFontEngine *>(cuteGiven);
    }
    return QFontEngineMulti::loadEngine(at);
  }

  //  Properties QFontEngine::properties() const
  QFontEngine::Properties properties() const override {
    if (taken[33]) {
      int cuteHandled = 0;
      CuteQFontEngineMultiCall33 cuteCall = reinterpret_cast<CuteQFontEngineMultiCall33>(taken[33]);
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
    if (taken[34]) {
      int cuteHandled = 0;
      CuteQFontEngineMultiCall34 cuteCall = reinterpret_cast<CuteQFontEngineMultiCall34>(taken[34]);
      cuteCall(this, glyph, path, metrics, &cuteHandled);
      if (cuteHandled) return;
    }
    QFontEngine::getUnscaledGlyph(glyph, path, metrics);
  }

  //  FaceId QFontEngine::faceId() const
  QFontEngine::FaceId faceId() const override {
    if (taken[35]) {
      int cuteHandled = 0;
      CuteQFontEngineMultiCall35 cuteCall = reinterpret_cast<CuteQFontEngineMultiCall35>(taken[35]);
      const QFontEngine::FaceId * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QFontEngine::faceId();
  }

  //  int QFontEngine::synthesized() const
  int synthesized() const override {
    if (taken[36]) {
      int cuteHandled = 0;
      CuteQFontEngineMultiCall36 cuteCall = reinterpret_cast<CuteQFontEngineMultiCall36>(taken[36]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFontEngine::synthesized();
  }

  //  bool QFontEngine::supportsHorizontalSubPixelPositions() const
  bool supportsHorizontalSubPixelPositions() const override {
    if (taken[37]) {
      int cuteHandled = 0;
      CuteQFontEngineMultiCall37 cuteCall = reinterpret_cast<CuteQFontEngineMultiCall37>(taken[37]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFontEngine::supportsHorizontalSubPixelPositions();
  }

  //  bool QFontEngine::supportsVerticalSubPixelPositions() const
  bool supportsVerticalSubPixelPositions() const override {
    if (taken[38]) {
      int cuteHandled = 0;
      CuteQFontEngineMultiCall38 cuteCall = reinterpret_cast<CuteQFontEngineMultiCall38>(taken[38]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFontEngine::supportsVerticalSubPixelPositions();
  }

  //  QFixedPoint QFontEngine::subPixelPositionFor(const QFixedPoint
  //      &position) const
  QFixedPoint subPixelPositionFor(
      const QFixedPoint &position) const override {
    if (taken[39]) {
      int cuteHandled = 0;
      CuteQFontEngineMultiCall39 cuteCall = reinterpret_cast<CuteQFontEngineMultiCall39>(taken[39]);
      const QFixedPoint * cuteGiven = cuteCall(this, &position, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QFontEngine::subPixelPositionFor(position);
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
    if (taken[40]) {
      int cuteHandled = 0;
      CuteQFontEngineMultiCall40 cuteCall = reinterpret_cast<CuteQFontEngineMultiCall40>(taken[40]);
      cuteCall(this, glyphs, positions, nglyphs, path, static_cast<int>(flags.toInt()), &cuteHandled);
      if (cuteHandled) return;
    }
    QFontEngine::addGlyphsToPath(glyphs, positions, nglyphs, path, flags);
  }

  //  QImage QFontEngine::bitmapForGlyph(glyph_t a0, const QFixedPoint
  //      &subPixelPosition, const QTransform &t, const QColor &color)
  QImage bitmapForGlyph(
      glyph_t a0,
      const QFixedPoint &subPixelPosition,
      const QTransform &t,
      const QColor &color) override {
    if (taken[41]) {
      int cuteHandled = 0;
      CuteQFontEngineMultiCall41 cuteCall = reinterpret_cast<CuteQFontEngineMultiCall41>(taken[41]);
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
    if (taken[42]) {
      int cuteHandled = 0;
      CuteQFontEngineMultiCall42 cuteCall = reinterpret_cast<CuteQFontEngineMultiCall42>(taken[42]);
      void * cuteGiven = cuteCall(this, glyph, &subPixelPosition, static_cast<int>(neededFormat), &t, &cuteHandled);
      if (cuteHandled) return static_cast<QFontEngine::Glyph *>(cuteGiven);
    }
    return QFontEngine::glyphData(glyph, subPixelPosition, neededFormat, t);
  }

  //  bool QFontEngine::hasInternalCaching() const
  bool hasInternalCaching() const override {
    if (taken[43]) {
      int cuteHandled = 0;
      CuteQFontEngineMultiCall43 cuteCall = reinterpret_cast<CuteQFontEngineMultiCall43>(taken[43]);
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
    if (taken[44]) {
      int cuteHandled = 0;
      CuteQFontEngineMultiCall44 cuteCall = reinterpret_cast<CuteQFontEngineMultiCall44>(taken[44]);
      const glyph_metrics_t * cuteGiven = cuteCall(this, glyph, &a1, &matrix, static_cast<int>(a3), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QFontEngine::alphaMapBoundingBox(glyph, a1, matrix, a3);
  }

  //  void QFontEngine::removeGlyphFromCache(glyph_t a0)
  void removeGlyphFromCache(glyph_t a0) override {
    if (taken[45]) {
      int cuteHandled = 0;
      CuteQFontEngineMultiCall45 cuteCall = reinterpret_cast<CuteQFontEngineMultiCall45>(taken[45]);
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
    if (taken[46]) {
      int cuteHandled = 0;
      CuteQFontEngineMultiCall46 cuteCall = reinterpret_cast<CuteQFontEngineMultiCall46>(taken[46]);
      const glyph_metrics_t * cuteGiven = cuteCall(this, glyph, &matrix, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QFontEngine::boundingBox(glyph, matrix);
  }

  //  bool QFontEngine::supportsTransformation(const QTransform &transform)
  //      const
  bool supportsTransformation(const QTransform &transform) const override {
    if (taken[47]) {
      int cuteHandled = 0;
      CuteQFontEngineMultiCall47 cuteCall = reinterpret_cast<CuteQFontEngineMultiCall47>(taken[47]);
      bool cuteGiven = cuteCall(this, &transform, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFontEngine::supportsTransformation(transform);
  }

  //  int QFontEngine::glyphMargin(GlyphFormat format)
  int glyphMargin(QFontEngine::GlyphFormat format) override {
    if (taken[48]) {
      int cuteHandled = 0;
      CuteQFontEngineMultiCall48 cuteCall = reinterpret_cast<CuteQFontEngineMultiCall48>(taken[48]);
      int cuteGiven = cuteCall(this, static_cast<int>(format), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFontEngine::glyphMargin(format);
  }

  //  QFontEngine *QFontEngine::cloneWithSize(qreal a0) const
  QFontEngine *cloneWithSize(qreal a0) const override {
    if (taken[49]) {
      int cuteHandled = 0;
      CuteQFontEngineMultiCall49 cuteCall = reinterpret_cast<CuteQFontEngineMultiCall49>(taken[49]);
      void * cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return static_cast<QFontEngine *>(cuteGiven);
    }
    return QFontEngine::cloneWithSize(a0);
  }

  //  Qt::HANDLE QFontEngine::handle() const
  Qt::HANDLE handle() const override {
    if (taken[50]) {
      int cuteHandled = 0;
      CuteQFontEngineMultiCall50 cuteCall = reinterpret_cast<CuteQFontEngineMultiCall50>(taken[50]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<Qt::HANDLE>(cuteGiven);
    }
    return QFontEngine::handle();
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
    if (taken[51]) {
      int cuteHandled = 0;
      CuteQFontEngineMultiCall51 cuteCall = reinterpret_cast<CuteQFontEngineMultiCall51>(taken[51]);
      int cuteGiven = cuteCall(this, glyph, flags, point, xpos, ypos, nPoints, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFontEngine::getPointInOutline(glyph, flags, point, xpos, ypos, nPoints);
  }

  //  bool QFontEngine::hasUnreliableGlyphOutline() const
  bool hasUnreliableGlyphOutline() const override {
    if (taken[52]) {
      int cuteHandled = 0;
      CuteQFontEngineMultiCall52 cuteCall = reinterpret_cast<CuteQFontEngineMultiCall52>(taken[52]);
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
    if (taken[53]) {
      int cuteHandled = 0;
      CuteQFontEngineMultiCall53 cuteCall = reinterpret_cast<CuteQFontEngineMultiCall53>(taken[53]);
      bool cuteGiven = cuteCall(this, static_cast<int>(format), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFontEngine::expectsGammaCorrectedBlending(format);
  }

  //  void QFontEngine::setDefaultHintStyle(HintStyle a0)
  void setDefaultHintStyle(QFontEngine::HintStyle a0) override {
    if (taken[54]) {
      int cuteHandled = 0;
      CuteQFontEngineMultiCall54 cuteCall = reinterpret_cast<CuteQFontEngineMultiCall54>(taken[54]);
      cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled) return;
    }
    QFontEngine::setDefaultHintStyle(a0);
  }

  //  void QFontEngine::initializeHeightMetrics() const
  void initializeHeightMetrics() const override {
    if (taken[55]) {
      int cuteHandled = 0;
      CuteQFontEngineMultiCall55 cuteCall = reinterpret_cast<CuteQFontEngineMultiCall55>(taken[55]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QFontEngine::initializeHeightMetrics();
  }
};

//  QFontEngineMulti::QFontEngineMulti(QFontEngine *engine, int script, const
//      QStringList &fallbackFamilies)
extern "C" Q_DECL_EXPORT
QFontEngineMulti *ritual_ZN16QFontEngineMultiC1EP11QFontEngineiRK5QListI7QStringE(
    QFontEngine *engine,
    int script,
    const QList<QString> *fallbackFamilies) {
  return new CuteQFontEngineMulti(engine, script, *fallbackFamilies);
}

//  QFontEngineMulti::~QFontEngineMulti()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QFontEngineMultiD1Ev(QFontEngineMulti *self) {
  delete self;
}

//  int QFontEngineMulti::glyphCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QFontEngineMulti10glyphCountEv(
    const QFontEngineMulti *self) {
  return self->glyphCount();
}

//  glyph_t QFontEngineMulti::glyphIndex(uint ucs4) const
extern "C" Q_DECL_EXPORT
glyph_t ritual_ZNK16QFontEngineMulti10glyphIndexEj(
    const QFontEngineMulti *self,
    uint ucs4) {
  return self->glyphIndex(ucs4);
}

//  int QFontEngineMulti::stringToCMap(const QChar *str, int len,
//      QGlyphLayout *glyphs, int *nglyphs, ShaperFlags flags) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QFontEngineMulti12stringToCMapEPK5QChariP12QGlyphLayoutPi6QFlagsIN11QFontEngine10ShaperFlagEE(
    const QFontEngineMulti *self,
    const QChar *str,
    int len,
    QGlyphLayout *glyphs,
    int *nglyphs,
    int flags) {
  return self->stringToCMap(
      str,
      len,
      glyphs,
      nglyphs,
      QFlags<QFontEngine::ShaperFlag>::fromInt(flags));
}

//  glyph_metrics_t QFontEngineMulti::boundingBox(const QGlyphLayout &glyphs)
extern "C" Q_DECL_EXPORT
glyph_metrics_t *ritual_ZN16QFontEngineMulti11boundingBoxERK12QGlyphLayout(
    QFontEngineMulti *self,
    const QGlyphLayout *glyphs) {
  return new glyph_metrics_t(self->boundingBox(*glyphs));
}

//  glyph_metrics_t QFontEngineMulti::boundingBox(glyph_t glyph)
extern "C" Q_DECL_EXPORT
glyph_metrics_t *ritual_ZN16QFontEngineMulti11boundingBoxEj(
    QFontEngineMulti *self,
    glyph_t glyph) {
  return new glyph_metrics_t(self->boundingBox(glyph));
}

//  void QFontEngineMulti::recalcAdvances(QGlyphLayout *a0, ShaperFlags a1)
//      const
extern "C" Q_DECL_EXPORT
void ritual_ZNK16QFontEngineMulti14recalcAdvancesEP12QGlyphLayout6QFlagsIN11QFontEngine10ShaperFlagEE(
    const QFontEngineMulti *self,
    QGlyphLayout *a0,
    int a1) {
  self->recalcAdvances(a0, QFlags<QFontEngine::ShaperFlag>::fromInt(a1));
}

//  void QFontEngineMulti::doKerning(QGlyphLayout *a0, ShaperFlags a1) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK16QFontEngineMulti9doKerningEP12QGlyphLayout6QFlagsIN11QFontEngine10ShaperFlagEE(
    const QFontEngineMulti *self,
    QGlyphLayout *a0,
    int a1) {
  self->doKerning(a0, QFlags<QFontEngine::ShaperFlag>::fromInt(a1));
}

//  void QFontEngineMulti::addOutlineToPath(qreal a0, qreal a1, const
//      QGlyphLayout &a2, QPainterPath *a3, QTextItem::RenderFlags flags)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QFontEngineMulti16addOutlineToPathEddRK12QGlyphLayoutP12QPainterPath6QFlagsIN9QTextItem10RenderFlagEE(
    QFontEngineMulti *self,
    qreal a0,
    qreal a1,
    const QGlyphLayout *a2,
    QPainterPath *a3,
    int flags) {
  self->addOutlineToPath(
      a0,
      a1,
      *a2,
      a3,
      QFlags<QTextItem::RenderFlag>::fromInt(flags));
}

//  void QFontEngineMulti::getGlyphBearings(glyph_t glyph, qreal
//      *leftBearing, qreal *rightBearing)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QFontEngineMulti16getGlyphBearingsEjPdS0_(
    QFontEngineMulti *self,
    glyph_t glyph,
    qreal *leftBearing,
    qreal *rightBearing) {
  self->getGlyphBearings(glyph, leftBearing, rightBearing);
}

//  QFixed QFontEngineMulti::emSquareSize() const
extern "C" Q_DECL_EXPORT
QFixed *ritual_ZNK16QFontEngineMulti12emSquareSizeEv(
    const QFontEngineMulti *self) {
  return new QFixed(self->emSquareSize());
}

//  QFixed QFontEngineMulti::ascent() const
extern "C" Q_DECL_EXPORT
QFixed *ritual_ZNK16QFontEngineMulti6ascentEv(const QFontEngineMulti *self) {
  return new QFixed(self->ascent());
}

//  QFixed QFontEngineMulti::capHeight() const
extern "C" Q_DECL_EXPORT
QFixed *ritual_ZNK16QFontEngineMulti9capHeightEv(
    const QFontEngineMulti *self) {
  return new QFixed(self->capHeight());
}

//  QFixed QFontEngineMulti::descent() const
extern "C" Q_DECL_EXPORT
QFixed *ritual_ZNK16QFontEngineMulti7descentEv(
    const QFontEngineMulti *self) {
  return new QFixed(self->descent());
}

//  QFixed QFontEngineMulti::leading() const
extern "C" Q_DECL_EXPORT
QFixed *ritual_ZNK16QFontEngineMulti7leadingEv(
    const QFontEngineMulti *self) {
  return new QFixed(self->leading());
}

//  QFixed QFontEngineMulti::xHeight() const
extern "C" Q_DECL_EXPORT
QFixed *ritual_ZNK16QFontEngineMulti7xHeightEv(
    const QFontEngineMulti *self) {
  return new QFixed(self->xHeight());
}

//  QFixed QFontEngineMulti::averageCharWidth() const
extern "C" Q_DECL_EXPORT
QFixed *ritual_ZNK16QFontEngineMulti16averageCharWidthEv(
    const QFontEngineMulti *self) {
  return new QFixed(self->averageCharWidth());
}

//  QImage QFontEngineMulti::alphaMapForGlyph(glyph_t a0)
extern "C" Q_DECL_EXPORT
QImage *ritual_ZN16QFontEngineMulti16alphaMapForGlyphEj(
    QFontEngineMulti *self,
    glyph_t a0) {
  return new QImage(self->alphaMapForGlyph(a0));
}

//  QImage QFontEngineMulti::alphaMapForGlyph(glyph_t glyph, const
//      QFixedPoint &subPixelPosition)
extern "C" Q_DECL_EXPORT
QImage *ritual_ZN16QFontEngineMulti16alphaMapForGlyphEjRK11QFixedPoint(
    QFontEngineMulti *self,
    glyph_t glyph,
    const QFixedPoint *subPixelPosition) {
  return new QImage(self->alphaMapForGlyph(glyph, *subPixelPosition));
}

//  QImage QFontEngineMulti::alphaMapForGlyph(glyph_t a0, const QTransform
//      &t)
extern "C" Q_DECL_EXPORT
QImage *ritual_ZN16QFontEngineMulti16alphaMapForGlyphEjRK10QTransform(
    QFontEngineMulti *self,
    glyph_t a0,
    const QTransform *t) {
  return new QImage(self->alphaMapForGlyph(a0, *t));
}

//  QImage QFontEngineMulti::alphaMapForGlyph(glyph_t a0, const QFixedPoint
//      &subPixelPosition, const QTransform &t)
extern "C" Q_DECL_EXPORT
QImage *ritual_ZN16QFontEngineMulti16alphaMapForGlyphEjRK11QFixedPointRK10QTransform(
    QFontEngineMulti *self,
    glyph_t a0,
    const QFixedPoint *subPixelPosition,
    const QTransform *t) {
  return new QImage(self->alphaMapForGlyph(a0, *subPixelPosition, *t));
}

//  QImage QFontEngineMulti::alphaRGBMapForGlyph(glyph_t a0, const
//      QFixedPoint &subPixelPosition, const QTransform &t)
extern "C" Q_DECL_EXPORT
QImage *ritual_ZN16QFontEngineMulti19alphaRGBMapForGlyphEjRK11QFixedPointRK10QTransform(
    QFontEngineMulti *self,
    glyph_t a0,
    const QFixedPoint *subPixelPosition,
    const QTransform *t) {
  return new QImage(self->alphaRGBMapForGlyph(a0, *subPixelPosition, *t));
}

//  QFixed QFontEngineMulti::lineThickness() const
extern "C" Q_DECL_EXPORT
QFixed *ritual_ZNK16QFontEngineMulti13lineThicknessEv(
    const QFontEngineMulti *self) {
  return new QFixed(self->lineThickness());
}

//  QFixed QFontEngineMulti::underlinePosition() const
extern "C" Q_DECL_EXPORT
QFixed *ritual_ZNK16QFontEngineMulti17underlinePositionEv(
    const QFontEngineMulti *self) {
  return new QFixed(self->underlinePosition());
}

//  qreal QFontEngineMulti::maxCharWidth() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK16QFontEngineMulti12maxCharWidthEv(
    const QFontEngineMulti *self) {
  return self->maxCharWidth();
}

//  qreal QFontEngineMulti::minLeftBearing() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK16QFontEngineMulti14minLeftBearingEv(
    const QFontEngineMulti *self) {
  return self->minLeftBearing();
}

//  qreal QFontEngineMulti::minRightBearing() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK16QFontEngineMulti15minRightBearingEv(
    const QFontEngineMulti *self) {
  return self->minRightBearing();
}

//  QList<QFontVariableAxis> QFontEngineMulti::variableAxes() const
extern "C" Q_DECL_EXPORT
QList<QFontVariableAxis> *ritual_ZNK16QFontEngineMulti12variableAxesEv(
    const QFontEngineMulti *self) {
  return new QList<QFontVariableAxis>(self->variableAxes());
}

//  bool QFontEngineMulti::canRender(const QChar *string, int len) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QFontEngineMulti9canRenderEPK5QChari(
    const QFontEngineMulti *self,
    const QChar *string,
    int len) {
  return self->canRender(string, len);
}

//  QString QFontEngineMulti::glyphName(glyph_t glyph) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK16QFontEngineMulti9glyphNameEj(
    const QFontEngineMulti *self,
    glyph_t glyph) {
  return new QString(self->glyphName(glyph));
}

//  glyph_t QFontEngineMulti::findGlyph(QLatin1StringView name) const
extern "C" Q_DECL_EXPORT
glyph_t ritual_ZNK16QFontEngineMulti9findGlyphE13QLatin1String(
    const QFontEngineMulti *self,
    const QLatin1String *name) {
  return self->findGlyph(*name);
}

//  int QFontEngineMulti::fallbackFamilyCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QFontEngineMulti19fallbackFamilyCountEv(
    const QFontEngineMulti *self) {
  return self->fallbackFamilyCount();
}

//  QString QFontEngineMulti::fallbackFamilyAt(int at) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK16QFontEngineMulti16fallbackFamilyAtEi(
    const QFontEngineMulti *self,
    int at) {
  return new QString(self->fallbackFamilyAt(at));
}

//  void QFontEngineMulti::setFallbackFamiliesList(const QStringList
//      &fallbackFamilies)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QFontEngineMulti23setFallbackFamiliesListERK5QListI7QStringE(
    QFontEngineMulti *self,
    const QList<QString> *fallbackFamilies) {
  self->setFallbackFamiliesList(*fallbackFamilies);
}

//  uchar QFontEngineMulti::highByte(glyph_t glyph)
extern "C" Q_DECL_EXPORT
uchar ritual_ZN16QFontEngineMulti8highByteEj(glyph_t glyph) {
  return QFontEngineMulti::highByte(glyph);
}

//  QFontEngine *QFontEngineMulti::engine(int at) const
extern "C" Q_DECL_EXPORT
QFontEngine *ritual_ZNK16QFontEngineMulti6engineEi(
    const QFontEngineMulti *self,
    int at) {
  return self->engine(at);
}

//  void QFontEngineMulti::ensureEngineAt(int at)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QFontEngineMulti14ensureEngineAtEi(
    QFontEngineMulti *self,
    int at) {
  self->ensureEngineAt(at);
}

//  QFontEngine *QFontEngineMulti::createMultiFontEngine(QFontEngine *fe, int
//      script)
extern "C" Q_DECL_EXPORT
QFontEngine *ritual_ZN16QFontEngineMulti21createMultiFontEngineEP11QFontEnginei(
    QFontEngine *fe,
    int script) {
  return QFontEngineMulti::createMultiFontEngine(fe, script);
}

//  void QFontEngineMulti::ensureFallbackFamiliesQueried()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QFontEngineMulti29ensureFallbackFamiliesQueriedEv(
    QFontEngineMulti *self) {
  self->ensureFallbackFamiliesQueried();
}

//  bool QFontEngineMulti::shouldLoadFontEngineForCharacter(int at, uint
//      ucs4) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QFontEngineMulti32shouldLoadFontEngineForCharacterEij(
    const QFontEngineMulti *self,
    int at,
    uint ucs4) {
  return self->shouldLoadFontEngineForCharacter(at, ucs4);
}

//  QFontEngine *QFontEngineMulti::loadEngine(int at)
extern "C" Q_DECL_EXPORT
QFontEngine *ritual_ZN16QFontEngineMulti10loadEngineEi(
    QFontEngineMulti *self,
    int at) {
  return self->loadEngine(at);
}

//  a Python function taken by a CuteQFontEngineMulti, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QFontEngineMulti(
    QFontEngineMulti *self,
    const char *key,
    void *call) {
  return static_cast<CuteQFontEngineMulti *>(self)->take(key, call);
}

//  int QFontEngineMulti::glyphCount() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK16QFontEngineMulti10glyphCountEv(
    const QFontEngineMulti *self) {
  return self->QFontEngineMulti::glyphCount();
}

//  glyph_t QFontEngineMulti::glyphIndex(uint ucs4) const
extern "C" Q_DECL_EXPORT
glyph_t ritual_own_ZNK16QFontEngineMulti10glyphIndexEj(
    const QFontEngineMulti *self,
    uint ucs4) {
  return self->QFontEngineMulti::glyphIndex(ucs4);
}

//  glyph_metrics_t QFontEngineMulti::boundingBox(const QGlyphLayout &glyphs)
extern "C" Q_DECL_EXPORT
glyph_metrics_t *ritual_own_ZN16QFontEngineMulti11boundingBoxERK12QGlyphLayout(
    QFontEngineMulti *self,
    const QGlyphLayout *glyphs) {
  return new glyph_metrics_t(self->QFontEngineMulti::boundingBox(*glyphs));
}

//  glyph_metrics_t QFontEngineMulti::boundingBox(glyph_t glyph)
extern "C" Q_DECL_EXPORT
glyph_metrics_t *ritual_own_ZN16QFontEngineMulti11boundingBoxEj(
    QFontEngineMulti *self,
    glyph_t glyph) {
  return new glyph_metrics_t(self->QFontEngineMulti::boundingBox(glyph));
}

//  void QFontEngineMulti::recalcAdvances(QGlyphLayout *a0, ShaperFlags a1)
//      const
extern "C" Q_DECL_EXPORT
void ritual_own_ZNK16QFontEngineMulti14recalcAdvancesEP12QGlyphLayout6QFlagsIN11QFontEngine10ShaperFlagEE(
    const QFontEngineMulti *self,
    QGlyphLayout *a0,
    int a1) {
  self->QFontEngineMulti::recalcAdvances(
      a0,
      QFlags<QFontEngine::ShaperFlag>::fromInt(a1));
}

//  void QFontEngineMulti::doKerning(QGlyphLayout *a0, ShaperFlags a1) const
extern "C" Q_DECL_EXPORT
void ritual_own_ZNK16QFontEngineMulti9doKerningEP12QGlyphLayout6QFlagsIN11QFontEngine10ShaperFlagEE(
    const QFontEngineMulti *self,
    QGlyphLayout *a0,
    int a1) {
  self->QFontEngineMulti::doKerning(
      a0,
      QFlags<QFontEngine::ShaperFlag>::fromInt(a1));
}

//  void QFontEngineMulti::addOutlineToPath(qreal a0, qreal a1, const
//      QGlyphLayout &a2, QPainterPath *a3, QTextItem::RenderFlags flags)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN16QFontEngineMulti16addOutlineToPathEddRK12QGlyphLayoutP12QPainterPath6QFlagsIN9QTextItem10RenderFlagEE(
    QFontEngineMulti *self,
    qreal a0,
    qreal a1,
    const QGlyphLayout *a2,
    QPainterPath *a3,
    int flags) {
  self->QFontEngineMulti::addOutlineToPath(
      a0,
      a1,
      *a2,
      a3,
      QFlags<QTextItem::RenderFlag>::fromInt(flags));
}

//  QFixed QFontEngineMulti::emSquareSize() const
extern "C" Q_DECL_EXPORT
QFixed *ritual_own_ZNK16QFontEngineMulti12emSquareSizeEv(
    const QFontEngineMulti *self) {
  return new QFixed(self->QFontEngineMulti::emSquareSize());
}

//  QFixed QFontEngineMulti::ascent() const
extern "C" Q_DECL_EXPORT
QFixed *ritual_own_ZNK16QFontEngineMulti6ascentEv(
    const QFontEngineMulti *self) {
  return new QFixed(self->QFontEngineMulti::ascent());
}

//  QFixed QFontEngineMulti::capHeight() const
extern "C" Q_DECL_EXPORT
QFixed *ritual_own_ZNK16QFontEngineMulti9capHeightEv(
    const QFontEngineMulti *self) {
  return new QFixed(self->QFontEngineMulti::capHeight());
}

//  QFixed QFontEngineMulti::descent() const
extern "C" Q_DECL_EXPORT
QFixed *ritual_own_ZNK16QFontEngineMulti7descentEv(
    const QFontEngineMulti *self) {
  return new QFixed(self->QFontEngineMulti::descent());
}

//  QFixed QFontEngineMulti::leading() const
extern "C" Q_DECL_EXPORT
QFixed *ritual_own_ZNK16QFontEngineMulti7leadingEv(
    const QFontEngineMulti *self) {
  return new QFixed(self->QFontEngineMulti::leading());
}

//  QFixed QFontEngineMulti::xHeight() const
extern "C" Q_DECL_EXPORT
QFixed *ritual_own_ZNK16QFontEngineMulti7xHeightEv(
    const QFontEngineMulti *self) {
  return new QFixed(self->QFontEngineMulti::xHeight());
}

//  QFixed QFontEngineMulti::averageCharWidth() const
extern "C" Q_DECL_EXPORT
QFixed *ritual_own_ZNK16QFontEngineMulti16averageCharWidthEv(
    const QFontEngineMulti *self) {
  return new QFixed(self->QFontEngineMulti::averageCharWidth());
}

//  QImage QFontEngineMulti::alphaMapForGlyph(glyph_t a0)
extern "C" Q_DECL_EXPORT
QImage *ritual_own_ZN16QFontEngineMulti16alphaMapForGlyphEj(
    QFontEngineMulti *self,
    glyph_t a0) {
  return new QImage(self->QFontEngineMulti::alphaMapForGlyph(a0));
}

//  QImage QFontEngineMulti::alphaMapForGlyph(glyph_t glyph, const
//      QFixedPoint &subPixelPosition)
extern "C" Q_DECL_EXPORT
QImage *ritual_own_ZN16QFontEngineMulti16alphaMapForGlyphEjRK11QFixedPoint(
    QFontEngineMulti *self,
    glyph_t glyph,
    const QFixedPoint *subPixelPosition) {
  return new QImage(
      self->QFontEngineMulti::alphaMapForGlyph(
          glyph,
          *subPixelPosition));
}

//  QImage QFontEngineMulti::alphaMapForGlyph(glyph_t a0, const QTransform
//      &t)
extern "C" Q_DECL_EXPORT
QImage *ritual_own_ZN16QFontEngineMulti16alphaMapForGlyphEjRK10QTransform(
    QFontEngineMulti *self,
    glyph_t a0,
    const QTransform *t) {
  return new QImage(self->QFontEngineMulti::alphaMapForGlyph(a0, *t));
}

//  QImage QFontEngineMulti::alphaMapForGlyph(glyph_t a0, const QFixedPoint
//      &subPixelPosition, const QTransform &t)
extern "C" Q_DECL_EXPORT
QImage *ritual_own_ZN16QFontEngineMulti16alphaMapForGlyphEjRK11QFixedPointRK10QTransform(
    QFontEngineMulti *self,
    glyph_t a0,
    const QFixedPoint *subPixelPosition,
    const QTransform *t) {
  return new QImage(
      self->QFontEngineMulti::alphaMapForGlyph(
          a0,
          *subPixelPosition,
          *t));
}

//  QImage QFontEngineMulti::alphaRGBMapForGlyph(glyph_t a0, const
//      QFixedPoint &subPixelPosition, const QTransform &t)
extern "C" Q_DECL_EXPORT
QImage *ritual_own_ZN16QFontEngineMulti19alphaRGBMapForGlyphEjRK11QFixedPointRK10QTransform(
    QFontEngineMulti *self,
    glyph_t a0,
    const QFixedPoint *subPixelPosition,
    const QTransform *t) {
  return new QImage(
      self->QFontEngineMulti::alphaRGBMapForGlyph(
          a0,
          *subPixelPosition,
          *t));
}

//  QFixed QFontEngineMulti::lineThickness() const
extern "C" Q_DECL_EXPORT
QFixed *ritual_own_ZNK16QFontEngineMulti13lineThicknessEv(
    const QFontEngineMulti *self) {
  return new QFixed(self->QFontEngineMulti::lineThickness());
}

//  QFixed QFontEngineMulti::underlinePosition() const
extern "C" Q_DECL_EXPORT
QFixed *ritual_own_ZNK16QFontEngineMulti17underlinePositionEv(
    const QFontEngineMulti *self) {
  return new QFixed(self->QFontEngineMulti::underlinePosition());
}

//  qreal QFontEngineMulti::maxCharWidth() const
extern "C" Q_DECL_EXPORT
qreal ritual_own_ZNK16QFontEngineMulti12maxCharWidthEv(
    const QFontEngineMulti *self) {
  return self->QFontEngineMulti::maxCharWidth();
}

//  qreal QFontEngineMulti::minLeftBearing() const
extern "C" Q_DECL_EXPORT
qreal ritual_own_ZNK16QFontEngineMulti14minLeftBearingEv(
    const QFontEngineMulti *self) {
  return self->QFontEngineMulti::minLeftBearing();
}

//  qreal QFontEngineMulti::minRightBearing() const
extern "C" Q_DECL_EXPORT
qreal ritual_own_ZNK16QFontEngineMulti15minRightBearingEv(
    const QFontEngineMulti *self) {
  return self->QFontEngineMulti::minRightBearing();
}

//  bool QFontEngineMulti::canRender(const QChar *string, int len) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK16QFontEngineMulti9canRenderEPK5QChari(
    const QFontEngineMulti *self,
    const QChar *string,
    int len) {
  return self->QFontEngineMulti::canRender(string, len);
}

//  QString QFontEngineMulti::glyphName(glyph_t glyph) const
extern "C" Q_DECL_EXPORT
QString *ritual_own_ZNK16QFontEngineMulti9glyphNameEj(
    const QFontEngineMulti *self,
    glyph_t glyph) {
  return new QString(self->QFontEngineMulti::glyphName(glyph));
}

//  glyph_t QFontEngineMulti::findGlyph(QLatin1StringView name) const
extern "C" Q_DECL_EXPORT
glyph_t ritual_own_ZNK16QFontEngineMulti9findGlyphE13QLatin1String(
    const QFontEngineMulti *self,
    const QLatin1String *name) {
  return self->QFontEngineMulti::findGlyph(*name);
}

//  void QFontEngineMulti::ensureFallbackFamiliesQueried()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN16QFontEngineMulti29ensureFallbackFamiliesQueriedEv(
    QFontEngineMulti *self) {
  static_cast<OwnQFontEngineMulti *>(self)->OwnQFontEngineMulti::ensureFallbackFamiliesQueried();
}

//  bool QFontEngineMulti::shouldLoadFontEngineForCharacter(int at, uint
//      ucs4) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK16QFontEngineMulti32shouldLoadFontEngineForCharacterEij(
    const QFontEngineMulti *self,
    int at,
    uint ucs4) {
  return static_cast<const OwnQFontEngineMulti *>(self)->OwnQFontEngineMulti::shouldLoadFontEngineForCharacter(
      at,
      ucs4);
}

//  QFontEngine *QFontEngineMulti::loadEngine(int at)
extern "C" Q_DECL_EXPORT
QFontEngine *ritual_own_ZN16QFontEngineMulti10loadEngineEi(
    QFontEngineMulti *self,
    int at) {
  return static_cast<OwnQFontEngineMulti *>(self)->OwnQFontEngineMulti::loadEngine(
      at);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QList<QFontEngine *> QFontEngineMulti::m_engines
extern "C" Q_DECL_EXPORT
QList<QFontEngine *> *ritual_get_16QFontEngineMulti9m_engines(
    QFontEngineMulti *self) {
  return &self->m_engines;
}

//  writes the data member QList<QFontEngine *> QFontEngineMulti::m_engines
extern "C" Q_DECL_EXPORT
void ritual_set_16QFontEngineMulti9m_engines(
    QFontEngineMulti *self,
    const QList<QFontEngine *> *value) {
  self->m_engines = *value;
}

//  reads the data member QStringList QFontEngineMulti::m_fallbackFamilies
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_16QFontEngineMulti18m_fallbackFamilies(
    QFontEngineMulti *self) {
  return &self->m_fallbackFamilies;
}

//  writes the data member QStringList QFontEngineMulti::m_fallbackFamilies
extern "C" Q_DECL_EXPORT
void ritual_set_16QFontEngineMulti18m_fallbackFamilies(
    QFontEngineMulti *self,
    const QList<QString> *value) {
  self->m_fallbackFamilies = *value;
}

//  reads the data member const int QFontEngineMulti::m_script
extern "C" Q_DECL_EXPORT
int ritual_get_16QFontEngineMulti8m_script(QFontEngineMulti *self) {
  return self->m_script;
}

//  reads the data member bool QFontEngineMulti::m_fallbackFamiliesQueried
extern "C" Q_DECL_EXPORT
bool ritual_get_16QFontEngineMulti25m_fallbackFamiliesQueried(
    QFontEngineMulti *self) {
  return self->m_fallbackFamiliesQueried;
}

//  writes the data member bool QFontEngineMulti::m_fallbackFamiliesQueried
extern "C" Q_DECL_EXPORT
void ritual_set_16QFontEngineMulti25m_fallbackFamiliesQueried(
    QFontEngineMulti *self,
    bool value) {
  self->m_fallbackFamiliesQueried = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QList<QFontVariableAxis> QFontEngineMulti::variableAxes() const
extern "C" Q_DECL_EXPORT
QList<QFontVariableAxis> *ritual_own_ZNK16QFontEngineMulti12variableAxesEv(
    const QFontEngineMulti *self) {
  return new QList<QFontVariableAxis>(
      self->QFontEngineMulti::variableAxes());
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  int QFontEngineMulti::stringToCMap(const QChar *str, int len,
//      QGlyphLayout *glyphs, int *nglyphs, ShaperFlags flags) const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK16QFontEngineMulti12stringToCMapEPK5QChariP12QGlyphLayoutPi6QFlagsIN11QFontEngine10ShaperFlagEE(
    const QFontEngineMulti *self,
    const QChar *str,
    int len,
    QGlyphLayout *glyphs,
    int *nglyphs,
    int flags) {
  return self->QFontEngineMulti::stringToCMap(
      str,
      len,
      glyphs,
      nglyphs,
      QFlags<QFontEngine::ShaperFlag>::fromInt(flags));
}

//  void QFontEngineMulti::getGlyphBearings(glyph_t glyph, qreal
//      *leftBearing, qreal *rightBearing)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN16QFontEngineMulti16getGlyphBearingsEjPdS0_(
    QFontEngineMulti *self,
    glyph_t glyph,
    qreal *leftBearing,
    qreal *rightBearing) {
  self->QFontEngineMulti::getGlyphBearings(glyph, leftBearing, rightBearing);
}

//  the QMetaType of QFontEngineMulti, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QFontEngineMulti() {
  return new QMetaType(QMetaType::fromType<QFontEngineMulti>());
}
