//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qfontengine_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qfontengine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qfixed_p.h>
#include <QtGui/private/qtextengine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qtransform.h>
#include <QtGui/qimage.h>
#include <QtGui/qcolor.h>
#include <QtGui/qfontvariableaxis.h>
#include <QtCore/qstring.h>
#include <QtCore/qlatin1stringview.h>
#include <QtCore/qlist.h>
#include <cstring>

//  Only a class built on QFontEngine may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQFontEngine : QFontEngine {
  using QFontEngine::initializeHeightMetrics;
};

//  A QFontEngine that Python can take functions over in. Every QFontEngine
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef const QFontEngine::Properties * (*CuteQFontEngineCall0)(const void *, int *);
typedef void (*CuteQFontEngineCall1)(const void *, glyph_t, QPainterPath *, glyph_metrics_t *, int *);
typedef const QFontEngine::FaceId * (*CuteQFontEngineCall2)(const void *, int *);
typedef int (*CuteQFontEngineCall3)(const void *, int *);
typedef bool (*CuteQFontEngineCall4)(const void *, int *);
typedef bool (*CuteQFontEngineCall5)(const void *, int *);
typedef const QFixedPoint * (*CuteQFontEngineCall6)(const void *, const QFixedPoint *, int *);
typedef const QFixed * (*CuteQFontEngineCall7)(const void *, int *);
typedef glyph_t (*CuteQFontEngineCall8)(const void *, uint, int *);
typedef int (*CuteQFontEngineCall9)(const void *, const QChar *, int, QGlyphLayout *, int *, int, int *);
typedef void (*CuteQFontEngineCall10)(const void *, QGlyphLayout *, int, int *);
typedef void (*CuteQFontEngineCall11)(const void *, QGlyphLayout *, int, int *);
typedef void (*CuteQFontEngineCall12)(const void *, glyph_t *, QFixedPoint *, int, QPainterPath *, int, int *);
typedef void (*CuteQFontEngineCall13)(const void *, qreal, qreal, const QGlyphLayout *, QPainterPath *, int, int *);
typedef const QImage * (*CuteQFontEngineCall14)(const void *, glyph_t, int *);
typedef const QImage * (*CuteQFontEngineCall15)(const void *, glyph_t, const QFixedPoint *, int *);
typedef const QImage * (*CuteQFontEngineCall16)(const void *, glyph_t, const QTransform *, int *);
typedef const QImage * (*CuteQFontEngineCall17)(const void *, glyph_t, const QFixedPoint *, const QTransform *, int *);
typedef const QImage * (*CuteQFontEngineCall18)(const void *, glyph_t, const QFixedPoint *, const QTransform *, int *);
typedef const QImage * (*CuteQFontEngineCall19)(const void *, glyph_t, const QFixedPoint *, const QTransform *, const QColor *, int *);
typedef void * (*CuteQFontEngineCall20)(const void *, glyph_t, const QFixedPoint *, int, const QTransform *, int *);
typedef bool (*CuteQFontEngineCall21)(const void *, int *);
typedef const glyph_metrics_t * (*CuteQFontEngineCall22)(const void *, glyph_t, const QFixedPoint *, const QTransform *, int, int *);
typedef void (*CuteQFontEngineCall23)(const void *, glyph_t, int *);
typedef const glyph_metrics_t * (*CuteQFontEngineCall24)(const void *, const QGlyphLayout *, int *);
typedef const glyph_metrics_t * (*CuteQFontEngineCall25)(const void *, glyph_t, int *);
typedef const glyph_metrics_t * (*CuteQFontEngineCall26)(const void *, glyph_t, const QTransform *, int *);
typedef const QFixed * (*CuteQFontEngineCall27)(const void *, int *);
typedef const QFixed * (*CuteQFontEngineCall28)(const void *, int *);
typedef const QFixed * (*CuteQFontEngineCall29)(const void *, int *);
typedef const QFixed * (*CuteQFontEngineCall30)(const void *, int *);
typedef const QFixed * (*CuteQFontEngineCall31)(const void *, int *);
typedef const QFixed * (*CuteQFontEngineCall32)(const void *, int *);
typedef const QFixed * (*CuteQFontEngineCall33)(const void *, int *);
typedef const QFixed * (*CuteQFontEngineCall34)(const void *, int *);
typedef qreal (*CuteQFontEngineCall35)(const void *, int *);
typedef qreal (*CuteQFontEngineCall36)(const void *, int *);
typedef qreal (*CuteQFontEngineCall37)(const void *, int *);
typedef void (*CuteQFontEngineCall38)(const void *, glyph_t, qreal *, qreal *, int *);
typedef bool (*CuteQFontEngineCall39)(const void *, const QChar *, int, int *);
typedef bool (*CuteQFontEngineCall40)(const void *, const QTransform *, int *);
typedef int (*CuteQFontEngineCall41)(const void *, int *);
typedef int (*CuteQFontEngineCall42)(const void *, int, int *);
typedef void * (*CuteQFontEngineCall43)(const void *, qreal, int *);
typedef void * (*CuteQFontEngineCall44)(const void *, int *);
typedef const QList<QFontVariableAxis> * (*CuteQFontEngineCall45)(const void *, int *);
typedef QString * (*CuteQFontEngineCall46)(const void *, glyph_t, int *);
typedef glyph_t (*CuteQFontEngineCall47)(const void *, const QLatin1String *, int *);
typedef int (*CuteQFontEngineCall48)(const void *, glyph_t, int, quint32, QFixed *, QFixed *, quint32 *, int *);
typedef bool (*CuteQFontEngineCall49)(const void *, int *);
typedef bool (*CuteQFontEngineCall50)(const void *, int, int *);
typedef void (*CuteQFontEngineCall51)(const void *, int, int *);
typedef void (*CuteQFontEngineCall52)(const void *, int *);
class CuteQFontEngine : public QFontEngine {
public:
  using QFontEngine::QFontEngine;
  void *taken[53] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK11QFontEngine10propertiesEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QFontEngine16getUnscaledGlyphEjP12QPainterPathP15glyph_metrics_t")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine6faceIdEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine11synthesizedEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine35supportsHorizontalSubPixelPositionsEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine33supportsVerticalSubPixelPositionsEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine19subPixelPositionForERK11QFixedPoint")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine12emSquareSizeEv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine10glyphIndexEj")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine12stringToCMapEPK5QChariP12QGlyphLayoutPi6QFlagsINS_10ShaperFlagEE")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine14recalcAdvancesEP12QGlyphLayout6QFlagsINS_10ShaperFlagEE")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine9doKerningEP12QGlyphLayout6QFlagsINS_10ShaperFlagEE")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QFontEngine15addGlyphsToPathEPjP11QFixedPointiP12QPainterPath6QFlagsIN9QTextItem10RenderFlagEE")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QFontEngine16addOutlineToPathEddRK12QGlyphLayoutP12QPainterPath6QFlagsIN9QTextItem10RenderFlagEE")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QFontEngine16alphaMapForGlyphEj")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QFontEngine16alphaMapForGlyphEjRK11QFixedPoint")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QFontEngine16alphaMapForGlyphEjRK10QTransform")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QFontEngine16alphaMapForGlyphEjRK11QFixedPointRK10QTransform")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QFontEngine19alphaRGBMapForGlyphEjRK11QFixedPointRK10QTransform")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QFontEngine14bitmapForGlyphEjRK11QFixedPointRK10QTransformRK6QColor")) {
      taken[19] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QFontEngine9glyphDataEjRK11QFixedPointNS_11GlyphFormatERK10QTransform")) {
      taken[20] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine18hasInternalCachingEv")) {
      taken[21] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QFontEngine19alphaMapBoundingBoxEjRK11QFixedPointRK10QTransformNS_11GlyphFormatE")) {
      taken[22] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QFontEngine20removeGlyphFromCacheEj")) {
      taken[23] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QFontEngine11boundingBoxERK12QGlyphLayout")) {
      taken[24] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QFontEngine11boundingBoxEj")) {
      taken[25] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QFontEngine11boundingBoxEjRK10QTransform")) {
      taken[26] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine6ascentEv")) {
      taken[27] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine9capHeightEv")) {
      taken[28] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine7descentEv")) {
      taken[29] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine7leadingEv")) {
      taken[30] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine7xHeightEv")) {
      taken[31] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine16averageCharWidthEv")) {
      taken[32] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine13lineThicknessEv")) {
      taken[33] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine17underlinePositionEv")) {
      taken[34] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine12maxCharWidthEv")) {
      taken[35] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine14minLeftBearingEv")) {
      taken[36] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine15minRightBearingEv")) {
      taken[37] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QFontEngine16getGlyphBearingsEjPdS0_")) {
      taken[38] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine9canRenderEPK5QChari")) {
      taken[39] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine22supportsTransformationERK10QTransform")) {
      taken[40] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine10glyphCountEv")) {
      taken[41] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QFontEngine11glyphMarginENS_11GlyphFormatE")) {
      taken[42] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QFontEngine13cloneWithSizeEd")) {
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

  //  Properties QFontEngine::properties() const
  QFontEngine::Properties properties() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQFontEngineCall0 cuteCall = reinterpret_cast<CuteQFontEngineCall0>(taken[0]);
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
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQFontEngineCall1 cuteCall = reinterpret_cast<CuteQFontEngineCall1>(taken[1]);
      cuteCall(this, glyph, path, metrics, &cuteHandled);
      if (cuteHandled) return;
    }
    QFontEngine::getUnscaledGlyph(glyph, path, metrics);
  }

  //  FaceId QFontEngine::faceId() const
  QFontEngine::FaceId faceId() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQFontEngineCall2 cuteCall = reinterpret_cast<CuteQFontEngineCall2>(taken[2]);
      const QFontEngine::FaceId * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QFontEngine::faceId();
  }

  //  int QFontEngine::synthesized() const
  int synthesized() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQFontEngineCall3 cuteCall = reinterpret_cast<CuteQFontEngineCall3>(taken[3]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFontEngine::synthesized();
  }

  //  bool QFontEngine::supportsHorizontalSubPixelPositions() const
  bool supportsHorizontalSubPixelPositions() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQFontEngineCall4 cuteCall = reinterpret_cast<CuteQFontEngineCall4>(taken[4]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFontEngine::supportsHorizontalSubPixelPositions();
  }

  //  bool QFontEngine::supportsVerticalSubPixelPositions() const
  bool supportsVerticalSubPixelPositions() const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQFontEngineCall5 cuteCall = reinterpret_cast<CuteQFontEngineCall5>(taken[5]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFontEngine::supportsVerticalSubPixelPositions();
  }

  //  QFixedPoint QFontEngine::subPixelPositionFor(const QFixedPoint
  //      &position) const
  QFixedPoint subPixelPositionFor(
      const QFixedPoint &position) const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQFontEngineCall6 cuteCall = reinterpret_cast<CuteQFontEngineCall6>(taken[6]);
      const QFixedPoint * cuteGiven = cuteCall(this, &position, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QFontEngine::subPixelPositionFor(position);
  }

  //  QFixed QFontEngine::emSquareSize() const
  QFixed emSquareSize() const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQFontEngineCall7 cuteCall = reinterpret_cast<CuteQFontEngineCall7>(taken[7]);
      const QFixed * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QFontEngine::emSquareSize();
  }

  //  glyph_t QFontEngine::glyphIndex(uint ucs4) const
  glyph_t glyphIndex(uint ucs4) const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQFontEngineCall8 cuteCall = reinterpret_cast<CuteQFontEngineCall8>(taken[8]);
      glyph_t cuteGiven = cuteCall(this, ucs4, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return glyph_t();
  }

  //  int QFontEngine::stringToCMap(const QChar *str, int len, QGlyphLayout
  //      *glyphs, int *nglyphs, ShaperFlags flags) const
  int stringToCMap(
      const QChar *str,
      int len,
      QGlyphLayout *glyphs,
      int *nglyphs,
      QFontEngine::ShaperFlags flags) const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQFontEngineCall9 cuteCall = reinterpret_cast<CuteQFontEngineCall9>(taken[9]);
      int cuteGiven = cuteCall(this, str, len, glyphs, nglyphs, static_cast<int>(flags.toInt()), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return int();
  }

  //  void QFontEngine::recalcAdvances(QGlyphLayout *a0, ShaperFlags a1)
  //      const
  void recalcAdvances(
      QGlyphLayout *a0,
      QFontEngine::ShaperFlags a1) const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQFontEngineCall10 cuteCall = reinterpret_cast<CuteQFontEngineCall10>(taken[10]);
      cuteCall(this, a0, static_cast<int>(a1.toInt()), &cuteHandled);
      if (cuteHandled) return;
    }
    QFontEngine::recalcAdvances(a0, a1);
  }

  //  void QFontEngine::doKerning(QGlyphLayout *a0, ShaperFlags a1) const
  void doKerning(
      QGlyphLayout *a0,
      QFontEngine::ShaperFlags a1) const override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQFontEngineCall11 cuteCall = reinterpret_cast<CuteQFontEngineCall11>(taken[11]);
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
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQFontEngineCall12 cuteCall = reinterpret_cast<CuteQFontEngineCall12>(taken[12]);
      cuteCall(this, glyphs, positions, nglyphs, path, static_cast<int>(flags.toInt()), &cuteHandled);
      if (cuteHandled) return;
    }
    QFontEngine::addGlyphsToPath(glyphs, positions, nglyphs, path, flags);
  }

  //  void QFontEngine::addOutlineToPath(qreal a0, qreal a1, const
  //      QGlyphLayout &a2, QPainterPath *a3, QTextItem::RenderFlags flags)
  void addOutlineToPath(
      qreal a0,
      qreal a1,
      const QGlyphLayout &a2,
      QPainterPath *a3,
      QTextItem::RenderFlags flags) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQFontEngineCall13 cuteCall = reinterpret_cast<CuteQFontEngineCall13>(taken[13]);
      cuteCall(this, a0, a1, &a2, a3, static_cast<int>(flags.toInt()), &cuteHandled);
      if (cuteHandled) return;
    }
    QFontEngine::addOutlineToPath(a0, a1, a2, a3, flags);
  }

  //  QImage QFontEngine::alphaMapForGlyph(glyph_t a0)
  QImage alphaMapForGlyph(glyph_t a0) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQFontEngineCall14 cuteCall = reinterpret_cast<CuteQFontEngineCall14>(taken[14]);
      const QImage * cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QFontEngine::alphaMapForGlyph(a0);
  }

  //  QImage QFontEngine::alphaMapForGlyph(glyph_t glyph, const QFixedPoint
  //      &subPixelPosition)
  QImage alphaMapForGlyph(
      glyph_t glyph,
      const QFixedPoint &subPixelPosition) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQFontEngineCall15 cuteCall = reinterpret_cast<CuteQFontEngineCall15>(taken[15]);
      const QImage * cuteGiven = cuteCall(this, glyph, &subPixelPosition, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QFontEngine::alphaMapForGlyph(glyph, subPixelPosition);
  }

  //  QImage QFontEngine::alphaMapForGlyph(glyph_t a0, const QTransform &t)
  QImage alphaMapForGlyph(glyph_t a0, const QTransform &t) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQFontEngineCall16 cuteCall = reinterpret_cast<CuteQFontEngineCall16>(taken[16]);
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
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQFontEngineCall17 cuteCall = reinterpret_cast<CuteQFontEngineCall17>(taken[17]);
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
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQFontEngineCall18 cuteCall = reinterpret_cast<CuteQFontEngineCall18>(taken[18]);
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
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQFontEngineCall19 cuteCall = reinterpret_cast<CuteQFontEngineCall19>(taken[19]);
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
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQFontEngineCall20 cuteCall = reinterpret_cast<CuteQFontEngineCall20>(taken[20]);
      void * cuteGiven = cuteCall(this, glyph, &subPixelPosition, static_cast<int>(neededFormat), &t, &cuteHandled);
      if (cuteHandled) return static_cast<QFontEngine::Glyph *>(cuteGiven);
    }
    return QFontEngine::glyphData(glyph, subPixelPosition, neededFormat, t);
  }

  //  bool QFontEngine::hasInternalCaching() const
  bool hasInternalCaching() const override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQFontEngineCall21 cuteCall = reinterpret_cast<CuteQFontEngineCall21>(taken[21]);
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
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQFontEngineCall22 cuteCall = reinterpret_cast<CuteQFontEngineCall22>(taken[22]);
      const glyph_metrics_t * cuteGiven = cuteCall(this, glyph, &a1, &matrix, static_cast<int>(a3), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QFontEngine::alphaMapBoundingBox(glyph, a1, matrix, a3);
  }

  //  void QFontEngine::removeGlyphFromCache(glyph_t a0)
  void removeGlyphFromCache(glyph_t a0) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQFontEngineCall23 cuteCall = reinterpret_cast<CuteQFontEngineCall23>(taken[23]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QFontEngine::removeGlyphFromCache(a0);
  }

  //  glyph_metrics_t QFontEngine::boundingBox(const QGlyphLayout &glyphs)
  glyph_metrics_t boundingBox(const QGlyphLayout &glyphs) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQFontEngineCall24 cuteCall = reinterpret_cast<CuteQFontEngineCall24>(taken[24]);
      const glyph_metrics_t * cuteGiven = cuteCall(this, &glyphs, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QFontEngine::boundingBox(glyphs);
  }

  //  glyph_metrics_t QFontEngine::boundingBox(glyph_t glyph)
  glyph_metrics_t boundingBox(glyph_t glyph) override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQFontEngineCall25 cuteCall = reinterpret_cast<CuteQFontEngineCall25>(taken[25]);
      const glyph_metrics_t * cuteGiven = cuteCall(this, glyph, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return glyph_metrics_t();
  }

  //  glyph_metrics_t QFontEngine::boundingBox(glyph_t glyph, const
  //      QTransform &matrix)
  glyph_metrics_t boundingBox(
      glyph_t glyph,
      const QTransform &matrix) override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQFontEngineCall26 cuteCall = reinterpret_cast<CuteQFontEngineCall26>(taken[26]);
      const glyph_metrics_t * cuteGiven = cuteCall(this, glyph, &matrix, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QFontEngine::boundingBox(glyph, matrix);
  }

  //  QFixed QFontEngine::ascent() const
  QFixed ascent() const override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQFontEngineCall27 cuteCall = reinterpret_cast<CuteQFontEngineCall27>(taken[27]);
      const QFixed * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QFontEngine::ascent();
  }

  //  QFixed QFontEngine::capHeight() const
  QFixed capHeight() const override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQFontEngineCall28 cuteCall = reinterpret_cast<CuteQFontEngineCall28>(taken[28]);
      const QFixed * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QFixed();
  }

  //  QFixed QFontEngine::descent() const
  QFixed descent() const override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQFontEngineCall29 cuteCall = reinterpret_cast<CuteQFontEngineCall29>(taken[29]);
      const QFixed * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QFontEngine::descent();
  }

  //  QFixed QFontEngine::leading() const
  QFixed leading() const override {
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQFontEngineCall30 cuteCall = reinterpret_cast<CuteQFontEngineCall30>(taken[30]);
      const QFixed * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QFontEngine::leading();
  }

  //  QFixed QFontEngine::xHeight() const
  QFixed xHeight() const override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQFontEngineCall31 cuteCall = reinterpret_cast<CuteQFontEngineCall31>(taken[31]);
      const QFixed * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QFontEngine::xHeight();
  }

  //  QFixed QFontEngine::averageCharWidth() const
  QFixed averageCharWidth() const override {
    if (taken[32]) {
      int cuteHandled = 0;
      CuteQFontEngineCall32 cuteCall = reinterpret_cast<CuteQFontEngineCall32>(taken[32]);
      const QFixed * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QFontEngine::averageCharWidth();
  }

  //  QFixed QFontEngine::lineThickness() const
  QFixed lineThickness() const override {
    if (taken[33]) {
      int cuteHandled = 0;
      CuteQFontEngineCall33 cuteCall = reinterpret_cast<CuteQFontEngineCall33>(taken[33]);
      const QFixed * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QFontEngine::lineThickness();
  }

  //  QFixed QFontEngine::underlinePosition() const
  QFixed underlinePosition() const override {
    if (taken[34]) {
      int cuteHandled = 0;
      CuteQFontEngineCall34 cuteCall = reinterpret_cast<CuteQFontEngineCall34>(taken[34]);
      const QFixed * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QFontEngine::underlinePosition();
  }

  //  qreal QFontEngine::maxCharWidth() const
  qreal maxCharWidth() const override {
    if (taken[35]) {
      int cuteHandled = 0;
      CuteQFontEngineCall35 cuteCall = reinterpret_cast<CuteQFontEngineCall35>(taken[35]);
      qreal cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return qreal();
  }

  //  qreal QFontEngine::minLeftBearing() const
  qreal minLeftBearing() const override {
    if (taken[36]) {
      int cuteHandled = 0;
      CuteQFontEngineCall36 cuteCall = reinterpret_cast<CuteQFontEngineCall36>(taken[36]);
      qreal cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFontEngine::minLeftBearing();
  }

  //  qreal QFontEngine::minRightBearing() const
  qreal minRightBearing() const override {
    if (taken[37]) {
      int cuteHandled = 0;
      CuteQFontEngineCall37 cuteCall = reinterpret_cast<CuteQFontEngineCall37>(taken[37]);
      qreal cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFontEngine::minRightBearing();
  }

  //  void QFontEngine::getGlyphBearings(glyph_t glyph, qreal *leftBearing,
  //      qreal *rightBearing)
  void getGlyphBearings(
      glyph_t glyph,
      qreal *leftBearing,
      qreal *rightBearing) override {
    if (taken[38]) {
      int cuteHandled = 0;
      CuteQFontEngineCall38 cuteCall = reinterpret_cast<CuteQFontEngineCall38>(taken[38]);
      cuteCall(this, glyph, leftBearing, rightBearing, &cuteHandled);
      if (cuteHandled) return;
    }
    QFontEngine::getGlyphBearings(glyph, leftBearing, rightBearing);
  }

  //  bool QFontEngine::canRender(const QChar *str, int len) const
  bool canRender(const QChar *str, int len) const override {
    if (taken[39]) {
      int cuteHandled = 0;
      CuteQFontEngineCall39 cuteCall = reinterpret_cast<CuteQFontEngineCall39>(taken[39]);
      bool cuteGiven = cuteCall(this, str, len, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFontEngine::canRender(str, len);
  }

  //  bool QFontEngine::supportsTransformation(const QTransform &transform)
  //      const
  bool supportsTransformation(const QTransform &transform) const override {
    if (taken[40]) {
      int cuteHandled = 0;
      CuteQFontEngineCall40 cuteCall = reinterpret_cast<CuteQFontEngineCall40>(taken[40]);
      bool cuteGiven = cuteCall(this, &transform, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFontEngine::supportsTransformation(transform);
  }

  //  int QFontEngine::glyphCount() const
  int glyphCount() const override {
    if (taken[41]) {
      int cuteHandled = 0;
      CuteQFontEngineCall41 cuteCall = reinterpret_cast<CuteQFontEngineCall41>(taken[41]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFontEngine::glyphCount();
  }

  //  int QFontEngine::glyphMargin(GlyphFormat format)
  int glyphMargin(QFontEngine::GlyphFormat format) override {
    if (taken[42]) {
      int cuteHandled = 0;
      CuteQFontEngineCall42 cuteCall = reinterpret_cast<CuteQFontEngineCall42>(taken[42]);
      int cuteGiven = cuteCall(this, static_cast<int>(format), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFontEngine::glyphMargin(format);
  }

  //  QFontEngine *QFontEngine::cloneWithSize(qreal a0) const
  QFontEngine *cloneWithSize(qreal a0) const override {
    if (taken[43]) {
      int cuteHandled = 0;
      CuteQFontEngineCall43 cuteCall = reinterpret_cast<CuteQFontEngineCall43>(taken[43]);
      void * cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return static_cast<QFontEngine *>(cuteGiven);
    }
    return QFontEngine::cloneWithSize(a0);
  }

  //  Qt::HANDLE QFontEngine::handle() const
  Qt::HANDLE handle() const override {
    if (taken[44]) {
      int cuteHandled = 0;
      CuteQFontEngineCall44 cuteCall = reinterpret_cast<CuteQFontEngineCall44>(taken[44]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<Qt::HANDLE>(cuteGiven);
    }
    return QFontEngine::handle();
  }

  //  QList<QFontVariableAxis> QFontEngine::variableAxes() const
  QList<QFontVariableAxis> variableAxes() const override {
    if (taken[45]) {
      int cuteHandled = 0;
      CuteQFontEngineCall45 cuteCall = reinterpret_cast<CuteQFontEngineCall45>(taken[45]);
      const QList<QFontVariableAxis> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QFontEngine::variableAxes();
  }

  //  QString QFontEngine::glyphName(glyph_t index) const
  QString glyphName(glyph_t index) const override {
    if (taken[46]) {
      int cuteHandled = 0;
      CuteQFontEngineCall46 cuteCall = reinterpret_cast<CuteQFontEngineCall46>(taken[46]);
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
      CuteQFontEngineCall47 cuteCall = reinterpret_cast<CuteQFontEngineCall47>(taken[47]);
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
      CuteQFontEngineCall48 cuteCall = reinterpret_cast<CuteQFontEngineCall48>(taken[48]);
      int cuteGiven = cuteCall(this, glyph, flags, point, xpos, ypos, nPoints, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFontEngine::getPointInOutline(glyph, flags, point, xpos, ypos, nPoints);
  }

  //  bool QFontEngine::hasUnreliableGlyphOutline() const
  bool hasUnreliableGlyphOutline() const override {
    if (taken[49]) {
      int cuteHandled = 0;
      CuteQFontEngineCall49 cuteCall = reinterpret_cast<CuteQFontEngineCall49>(taken[49]);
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
      CuteQFontEngineCall50 cuteCall = reinterpret_cast<CuteQFontEngineCall50>(taken[50]);
      bool cuteGiven = cuteCall(this, static_cast<int>(format), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFontEngine::expectsGammaCorrectedBlending(format);
  }

  //  void QFontEngine::setDefaultHintStyle(HintStyle a0)
  void setDefaultHintStyle(QFontEngine::HintStyle a0) override {
    if (taken[51]) {
      int cuteHandled = 0;
      CuteQFontEngineCall51 cuteCall = reinterpret_cast<CuteQFontEngineCall51>(taken[51]);
      cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled) return;
    }
    QFontEngine::setDefaultHintStyle(a0);
  }

  //  void QFontEngine::initializeHeightMetrics() const
  void initializeHeightMetrics() const override {
    if (taken[52]) {
      int cuteHandled = 0;
      CuteQFontEngineCall52 cuteCall = reinterpret_cast<CuteQFontEngineCall52>(taken[52]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QFontEngine::initializeHeightMetrics();
  }
};

//  QFontEngine::~QFontEngine()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QFontEngineD1Ev(QFontEngine *self) {
  delete self;
}

//  Type QFontEngine::type() const
extern "C" Q_DECL_EXPORT
QFontEngine::Type ritual_ZNK11QFontEngine4typeEv(const QFontEngine *self) {
  return self->type();
}

//  Properties QFontEngine::properties() const
extern "C" Q_DECL_EXPORT
QFontEngine::Properties *ritual_ZNK11QFontEngine10propertiesEv(
    const QFontEngine *self) {
  return new QFontEngine::Properties(self->properties());
}

//  void QFontEngine::getUnscaledGlyph(glyph_t glyph, QPainterPath *path,
//      glyph_metrics_t *metrics)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QFontEngine16getUnscaledGlyphEjP12QPainterPathP15glyph_metrics_t(
    QFontEngine *self,
    glyph_t glyph,
    QPainterPath *path,
    glyph_metrics_t *metrics) {
  self->getUnscaledGlyph(glyph, path, metrics);
}

//  QByteArray QFontEngine::getSfntTable(uint tag) const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK11QFontEngine12getSfntTableEj(
    const QFontEngine *self,
    uint tag) {
  return new QByteArray(self->getSfntTable(tag));
}

//  bool QFontEngine::getSfntTableData(uint tag, uchar *buffer, uint *length)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QFontEngine16getSfntTableDataEjPhPj(
    const QFontEngine *self,
    uint tag,
    uchar *buffer,
    uint *length) {
  return self->getSfntTableData(tag, buffer, length);
}

//  FaceId QFontEngine::faceId() const
extern "C" Q_DECL_EXPORT
QFontEngine::FaceId *ritual_ZNK11QFontEngine6faceIdEv(
    const QFontEngine *self) {
  return new QFontEngine::FaceId(self->faceId());
}

//  int QFontEngine::synthesized() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QFontEngine11synthesizedEv(const QFontEngine *self) {
  return self->synthesized();
}

//  bool QFontEngine::supportsSubPixelPositions() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QFontEngine25supportsSubPixelPositionsEv(
    const QFontEngine *self) {
  return self->supportsSubPixelPositions();
}

//  bool QFontEngine::supportsHorizontalSubPixelPositions() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QFontEngine35supportsHorizontalSubPixelPositionsEv(
    const QFontEngine *self) {
  return self->supportsHorizontalSubPixelPositions();
}

//  bool QFontEngine::supportsVerticalSubPixelPositions() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QFontEngine33supportsVerticalSubPixelPositionsEv(
    const QFontEngine *self) {
  return self->supportsVerticalSubPixelPositions();
}

//  QFixedPoint QFontEngine::subPixelPositionFor(const QFixedPoint &position)
//      const
extern "C" Q_DECL_EXPORT
QFixedPoint *ritual_ZNK11QFontEngine19subPixelPositionForERK11QFixedPoint(
    const QFontEngine *self,
    const QFixedPoint *position) {
  return new QFixedPoint(self->subPixelPositionFor(*position));
}

//  QFixed QFontEngine::subPixelPositionForX(QFixed x) const
extern "C" Q_DECL_EXPORT
QFixed *ritual_ZNK11QFontEngine20subPixelPositionForXE6QFixed(
    const QFontEngine *self,
    const QFixed *x) {
  return new QFixed(self->subPixelPositionForX(*x));
}

//  bool QFontEngine::preferTypoLineMetrics() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QFontEngine21preferTypoLineMetricsEv(
    const QFontEngine *self) {
  return self->preferTypoLineMetrics();
}

//  bool QFontEngine::isColorFont() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QFontEngine11isColorFontEv(const QFontEngine *self) {
  return self->isColorFont();
}

//  bool QFontEngine::isIgnorableChar(char32_t ucs4)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QFontEngine15isIgnorableCharEDi(char32_t ucs4) {
  return QFontEngine::isIgnorableChar(ucs4);
}

//  int QFontEngine::maxCachedGlyphSize()
extern "C" Q_DECL_EXPORT
int ritual_ZN11QFontEngine18maxCachedGlyphSizeEv() {
  return QFontEngine::maxCachedGlyphSize();
}

//  QFixed QFontEngine::emSquareSize() const
extern "C" Q_DECL_EXPORT
QFixed *ritual_ZNK11QFontEngine12emSquareSizeEv(const QFontEngine *self) {
  return new QFixed(self->emSquareSize());
}

//  glyph_t QFontEngine::glyphIndex(uint ucs4) const
extern "C" Q_DECL_EXPORT
glyph_t ritual_ZNK11QFontEngine10glyphIndexEj(
    const QFontEngine *self,
    uint ucs4) {
  return self->glyphIndex(ucs4);
}

//  int QFontEngine::stringToCMap(const QChar *str, int len, QGlyphLayout
//      *glyphs, int *nglyphs, ShaperFlags flags) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QFontEngine12stringToCMapEPK5QChariP12QGlyphLayoutPi6QFlagsINS_10ShaperFlagEE(
    const QFontEngine *self,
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

//  void QFontEngine::recalcAdvances(QGlyphLayout *a0, ShaperFlags a1) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK11QFontEngine14recalcAdvancesEP12QGlyphLayout6QFlagsINS_10ShaperFlagEE(
    const QFontEngine *self,
    QGlyphLayout *a0,
    int a1) {
  self->recalcAdvances(a0, QFlags<QFontEngine::ShaperFlag>::fromInt(a1));
}

//  void QFontEngine::doKerning(QGlyphLayout *a0, ShaperFlags a1) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK11QFontEngine9doKerningEP12QGlyphLayout6QFlagsINS_10ShaperFlagEE(
    const QFontEngine *self,
    QGlyphLayout *a0,
    int a1) {
  self->doKerning(a0, QFlags<QFontEngine::ShaperFlag>::fromInt(a1));
}

//  void QFontEngine::addGlyphsToPath(glyph_t *glyphs, QFixedPoint
//      *positions, int nglyphs, QPainterPath *path, QTextItem::RenderFlags
//      flags)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QFontEngine15addGlyphsToPathEPjP11QFixedPointiP12QPainterPath6QFlagsIN9QTextItem10RenderFlagEE(
    QFontEngine *self,
    glyph_t *glyphs,
    QFixedPoint *positions,
    int nglyphs,
    QPainterPath *path,
    int flags) {
  self->addGlyphsToPath(
      glyphs,
      positions,
      nglyphs,
      path,
      QFlags<QTextItem::RenderFlag>::fromInt(flags));
}

//  void QFontEngine::getGlyphPositions(const QGlyphLayout &glyphs, const
//      QTransform &matrix, QTextItem::RenderFlags flags,
//      QVarLengthArray<glyph_t> &glyphs_out, QVarLengthArray<QFixedPoint>
//      &positions)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QFontEngine17getGlyphPositionsERK12QGlyphLayoutRK10QTransform6QFlagsIN9QTextItem10RenderFlagEER15QVarLengthArrayIjLx256EERSA_I11QFixedPointLx256EE(
    QFontEngine *self,
    const QGlyphLayout *glyphs,
    const QTransform *matrix,
    int flags,
    QVarLengthArray<glyph_t> *glyphs_out,
    QVarLengthArray<QFixedPoint> *positions) {
  self->getGlyphPositions(
      *glyphs,
      *matrix,
      QFlags<QTextItem::RenderFlag>::fromInt(flags),
      *glyphs_out,
      *positions);
}

//  void QFontEngine::addOutlineToPath(qreal a0, qreal a1, const QGlyphLayout
//      &a2, QPainterPath *a3, QTextItem::RenderFlags flags)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QFontEngine16addOutlineToPathEddRK12QGlyphLayoutP12QPainterPath6QFlagsIN9QTextItem10RenderFlagEE(
    QFontEngine *self,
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

//  void QFontEngine::addBitmapFontToPath(qreal x, qreal y, const
//      QGlyphLayout &a2, QPainterPath *a3, QTextItem::RenderFlags a4)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QFontEngine19addBitmapFontToPathEddRK12QGlyphLayoutP12QPainterPath6QFlagsIN9QTextItem10RenderFlagEE(
    QFontEngine *self,
    qreal x,
    qreal y,
    const QGlyphLayout *a2,
    QPainterPath *a3,
    int a4) {
  self->addBitmapFontToPath(
      x,
      y,
      *a2,
      a3,
      QFlags<QTextItem::RenderFlag>::fromInt(a4));
}

//  QImage QFontEngine::alphaMapForGlyph(glyph_t a0)
extern "C" Q_DECL_EXPORT
QImage *ritual_ZN11QFontEngine16alphaMapForGlyphEj(
    QFontEngine *self,
    glyph_t a0) {
  return new QImage(self->alphaMapForGlyph(a0));
}

//  QImage QFontEngine::alphaMapForGlyph(glyph_t glyph, const QFixedPoint
//      &subPixelPosition)
extern "C" Q_DECL_EXPORT
QImage *ritual_ZN11QFontEngine16alphaMapForGlyphEjRK11QFixedPoint(
    QFontEngine *self,
    glyph_t glyph,
    const QFixedPoint *subPixelPosition) {
  return new QImage(self->alphaMapForGlyph(glyph, *subPixelPosition));
}

//  QImage QFontEngine::alphaMapForGlyph(glyph_t a0, const QTransform &t)
extern "C" Q_DECL_EXPORT
QImage *ritual_ZN11QFontEngine16alphaMapForGlyphEjRK10QTransform(
    QFontEngine *self,
    glyph_t a0,
    const QTransform *t) {
  return new QImage(self->alphaMapForGlyph(a0, *t));
}

//  QImage QFontEngine::alphaMapForGlyph(glyph_t a0, const QFixedPoint
//      &subPixelPosition, const QTransform &t)
extern "C" Q_DECL_EXPORT
QImage *ritual_ZN11QFontEngine16alphaMapForGlyphEjRK11QFixedPointRK10QTransform(
    QFontEngine *self,
    glyph_t a0,
    const QFixedPoint *subPixelPosition,
    const QTransform *t) {
  return new QImage(self->alphaMapForGlyph(a0, *subPixelPosition, *t));
}

//  QImage QFontEngine::alphaRGBMapForGlyph(glyph_t a0, const QFixedPoint
//      &subPixelPosition, const QTransform &t)
extern "C" Q_DECL_EXPORT
QImage *ritual_ZN11QFontEngine19alphaRGBMapForGlyphEjRK11QFixedPointRK10QTransform(
    QFontEngine *self,
    glyph_t a0,
    const QFixedPoint *subPixelPosition,
    const QTransform *t) {
  return new QImage(self->alphaRGBMapForGlyph(a0, *subPixelPosition, *t));
}

//  QImage QFontEngine::bitmapForGlyph(glyph_t a0, const QFixedPoint
//      &subPixelPosition, const QTransform &t, const QColor &color)
extern "C" Q_DECL_EXPORT
QImage *ritual_ZN11QFontEngine14bitmapForGlyphEjRK11QFixedPointRK10QTransformRK6QColor(
    QFontEngine *self,
    glyph_t a0,
    const QFixedPoint *subPixelPosition,
    const QTransform *t,
    const QColor *color) {
  return new QImage(self->bitmapForGlyph(a0, *subPixelPosition, *t, *color));
}

//  QImage QFontEngine::renderedPathForGlyph(glyph_t glyph, const QColor
//      &color)
extern "C" Q_DECL_EXPORT
QImage *ritual_ZN11QFontEngine20renderedPathForGlyphEjRK6QColor(
    QFontEngine *self,
    glyph_t glyph,
    const QColor *color) {
  return new QImage(self->renderedPathForGlyph(glyph, *color));
}

//  qreal QFontEngine::effectivePixelSizeSquared(const QTransform &transform)
//      const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK11QFontEngine25effectivePixelSizeSquaredERK10QTransform(
    const QFontEngine *self,
    const QTransform *transform) {
  return self->effectivePixelSizeSquared(*transform);
}

//  bool QFontEngine::glyphBoundingBoxExceedsLimit(qreal glyphWidth, qreal
//      glyphHeight, qreal effectivePixelSizeSquared)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QFontEngine28glyphBoundingBoxExceedsLimitEddd(
    qreal glyphWidth,
    qreal glyphHeight,
    qreal effectivePixelSizeSquared) {
  return QFontEngine::glyphBoundingBoxExceedsLimit(
      glyphWidth,
      glyphHeight,
      effectivePixelSizeSquared);
}

//  bool QFontEngine::glyphTransformExceedsLimit(glyph_t glyph, const
//      QTransform &transform)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QFontEngine26glyphTransformExceedsLimitEjRK10QTransform(
    QFontEngine *self,
    glyph_t glyph,
    const QTransform *transform) {
  return self->glyphTransformExceedsLimit(glyph, *transform);
}

//  Glyph *QFontEngine::glyphData(glyph_t glyph, const QFixedPoint
//      &subPixelPosition, GlyphFormat neededFormat, const QTransform &t)
extern "C" Q_DECL_EXPORT
QFontEngine::Glyph *ritual_ZN11QFontEngine9glyphDataEjRK11QFixedPointNS_11GlyphFormatERK10QTransform(
    QFontEngine *self,
    glyph_t glyph,
    const QFixedPoint *subPixelPosition,
    QFontEngine::GlyphFormat neededFormat,
    const QTransform *t) {
  return self->glyphData(glyph, *subPixelPosition, neededFormat, *t);
}

//  bool QFontEngine::hasInternalCaching() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QFontEngine18hasInternalCachingEv(const QFontEngine *self) {
  return self->hasInternalCaching();
}

//  glyph_metrics_t QFontEngine::alphaMapBoundingBox(glyph_t glyph, const
//      QFixedPoint &a1, const QTransform &matrix, GlyphFormat a3)
extern "C" Q_DECL_EXPORT
glyph_metrics_t *ritual_ZN11QFontEngine19alphaMapBoundingBoxEjRK11QFixedPointRK10QTransformNS_11GlyphFormatE(
    QFontEngine *self,
    glyph_t glyph,
    const QFixedPoint *a1,
    const QTransform *matrix,
    QFontEngine::GlyphFormat a3) {
  return new glyph_metrics_t(
      self->alphaMapBoundingBox(
          glyph,
          *a1,
          *matrix,
          a3));
}

//  void QFontEngine::removeGlyphFromCache(glyph_t a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QFontEngine20removeGlyphFromCacheEj(
    QFontEngine *self,
    glyph_t a0) {
  self->removeGlyphFromCache(a0);
}

//  glyph_metrics_t QFontEngine::boundingBox(const QGlyphLayout &glyphs)
extern "C" Q_DECL_EXPORT
glyph_metrics_t *ritual_ZN11QFontEngine11boundingBoxERK12QGlyphLayout(
    QFontEngine *self,
    const QGlyphLayout *glyphs) {
  return new glyph_metrics_t(self->boundingBox(*glyphs));
}

//  glyph_metrics_t QFontEngine::boundingBox(glyph_t glyph)
extern "C" Q_DECL_EXPORT
glyph_metrics_t *ritual_ZN11QFontEngine11boundingBoxEj(
    QFontEngine *self,
    glyph_t glyph) {
  return new glyph_metrics_t(self->boundingBox(glyph));
}

//  glyph_metrics_t QFontEngine::boundingBox(glyph_t glyph, const QTransform
//      &matrix)
extern "C" Q_DECL_EXPORT
glyph_metrics_t *ritual_ZN11QFontEngine11boundingBoxEjRK10QTransform(
    QFontEngine *self,
    glyph_t glyph,
    const QTransform *matrix) {
  return new glyph_metrics_t(self->boundingBox(glyph, *matrix));
}

//  glyph_metrics_t QFontEngine::tightBoundingBox(const QGlyphLayout &glyphs,
//      QTextItem::RenderFlags flags)
extern "C" Q_DECL_EXPORT
glyph_metrics_t *ritual_ZN11QFontEngine16tightBoundingBoxERK12QGlyphLayout6QFlagsIN9QTextItem10RenderFlagEE(
    QFontEngine *self,
    const QGlyphLayout *glyphs,
    int flags) {
  return new glyph_metrics_t(
      self->tightBoundingBox(
          *glyphs,
          QFlags<QTextItem::RenderFlag>::fromInt(flags)));
}

//  QFixed QFontEngine::ascent() const
extern "C" Q_DECL_EXPORT
QFixed *ritual_ZNK11QFontEngine6ascentEv(const QFontEngine *self) {
  return new QFixed(self->ascent());
}

//  QFixed QFontEngine::capHeight() const
extern "C" Q_DECL_EXPORT
QFixed *ritual_ZNK11QFontEngine9capHeightEv(const QFontEngine *self) {
  return new QFixed(self->capHeight());
}

//  QFixed QFontEngine::descent() const
extern "C" Q_DECL_EXPORT
QFixed *ritual_ZNK11QFontEngine7descentEv(const QFontEngine *self) {
  return new QFixed(self->descent());
}

//  QFixed QFontEngine::leading() const
extern "C" Q_DECL_EXPORT
QFixed *ritual_ZNK11QFontEngine7leadingEv(const QFontEngine *self) {
  return new QFixed(self->leading());
}

//  QFixed QFontEngine::xHeight() const
extern "C" Q_DECL_EXPORT
QFixed *ritual_ZNK11QFontEngine7xHeightEv(const QFontEngine *self) {
  return new QFixed(self->xHeight());
}

//  QFixed QFontEngine::averageCharWidth() const
extern "C" Q_DECL_EXPORT
QFixed *ritual_ZNK11QFontEngine16averageCharWidthEv(
    const QFontEngine *self) {
  return new QFixed(self->averageCharWidth());
}

//  QFixed QFontEngine::lineThickness() const
extern "C" Q_DECL_EXPORT
QFixed *ritual_ZNK11QFontEngine13lineThicknessEv(const QFontEngine *self) {
  return new QFixed(self->lineThickness());
}

//  QFixed QFontEngine::underlinePosition() const
extern "C" Q_DECL_EXPORT
QFixed *ritual_ZNK11QFontEngine17underlinePositionEv(
    const QFontEngine *self) {
  return new QFixed(self->underlinePosition());
}

//  qreal QFontEngine::maxCharWidth() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK11QFontEngine12maxCharWidthEv(const QFontEngine *self) {
  return self->maxCharWidth();
}

//  qreal QFontEngine::minLeftBearing() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK11QFontEngine14minLeftBearingEv(const QFontEngine *self) {
  return self->minLeftBearing();
}

//  qreal QFontEngine::minRightBearing() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK11QFontEngine15minRightBearingEv(const QFontEngine *self) {
  return self->minRightBearing();
}

//  void QFontEngine::getGlyphBearings(glyph_t glyph, qreal *leftBearing,
//      qreal *rightBearing)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QFontEngine16getGlyphBearingsEjPdS0_(
    QFontEngine *self,
    glyph_t glyph,
    qreal *leftBearing,
    qreal *rightBearing) {
  self->getGlyphBearings(glyph, leftBearing, rightBearing);
}

//  bool QFontEngine::canRender(uint ucs4) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QFontEngine9canRenderEj(
    const QFontEngine *self,
    uint ucs4) {
  return self->canRender(ucs4);
}

//  bool QFontEngine::canRender(const QChar *str, int len) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QFontEngine9canRenderEPK5QChari(
    const QFontEngine *self,
    const QChar *str,
    int len) {
  return self->canRender(str, len);
}

//  bool QFontEngine::supportsTransformation(const QTransform &transform)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QFontEngine22supportsTransformationERK10QTransform(
    const QFontEngine *self,
    const QTransform *transform) {
  return self->supportsTransformation(*transform);
}

//  int QFontEngine::glyphCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QFontEngine10glyphCountEv(const QFontEngine *self) {
  return self->glyphCount();
}

//  int QFontEngine::glyphMargin(GlyphFormat format)
extern "C" Q_DECL_EXPORT
int ritual_ZN11QFontEngine11glyphMarginENS_11GlyphFormatE(
    QFontEngine *self,
    QFontEngine::GlyphFormat format) {
  return self->glyphMargin(format);
}

//  bool QFontEngine::hasHinting() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QFontEngine10hasHintingEv(const QFontEngine *self) {
  return self->hasHinting();
}

//  QFontEngine *QFontEngine::cloneWithSize(qreal a0) const
extern "C" Q_DECL_EXPORT
QFontEngine *ritual_ZNK11QFontEngine13cloneWithSizeEd(
    const QFontEngine *self,
    qreal a0) {
  return self->cloneWithSize(a0);
}

//  Qt::HANDLE QFontEngine::handle() const
extern "C" Q_DECL_EXPORT
Qt::HANDLE ritual_ZNK11QFontEngine6handleEv(const QFontEngine *self) {
  return self->handle();
}

//  QList<QFontVariableAxis> QFontEngine::variableAxes() const
extern "C" Q_DECL_EXPORT
QList<QFontVariableAxis> *ritual_ZNK11QFontEngine12variableAxesEv(
    const QFontEngine *self) {
  return new QList<QFontVariableAxis>(self->variableAxes());
}

//  QString QFontEngine::glyphName(glyph_t index) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK11QFontEngine9glyphNameEj(
    const QFontEngine *self,
    glyph_t index) {
  return new QString(self->glyphName(index));
}

//  glyph_t QFontEngine::findGlyph(QLatin1StringView name) const
extern "C" Q_DECL_EXPORT
glyph_t ritual_ZNK11QFontEngine9findGlyphE13QLatin1String(
    const QFontEngine *self,
    const QLatin1String *name) {
  return self->findGlyph(*name);
}

//  void *QFontEngine::harfbuzzFont() const
extern "C" Q_DECL_EXPORT
void *ritual_ZNK11QFontEngine12harfbuzzFontEv(const QFontEngine *self) {
  return self->harfbuzzFont();
}

//  void *QFontEngine::harfbuzzFace() const
extern "C" Q_DECL_EXPORT
void *ritual_ZNK11QFontEngine12harfbuzzFaceEv(const QFontEngine *self) {
  return self->harfbuzzFace();
}

//  bool QFontEngine::supportsScript(QChar::Script script) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QFontEngine14supportsScriptEN5QChar6ScriptE(
    const QFontEngine *self,
    QChar::Script script) {
  return self->supportsScript(script);
}

//  bool QFontEngine::scriptRequiresOpenType(QChar::Script script)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QFontEngine22scriptRequiresOpenTypeEN5QChar6ScriptE(
    QChar::Script script) {
  return QFontEngine::scriptRequiresOpenType(script);
}

//  int QFontEngine::getPointInOutline(glyph_t glyph, int flags, quint32
//      point, QFixed *xpos, QFixed *ypos, quint32 *nPoints)
extern "C" Q_DECL_EXPORT
int ritual_ZN11QFontEngine17getPointInOutlineEjijP6QFixedS1_Pj(
    QFontEngine *self,
    glyph_t glyph,
    int flags,
    quint32 point,
    QFixed *xpos,
    QFixed *ypos,
    quint32 *nPoints) {
  return self->getPointInOutline(glyph, flags, point, xpos, ypos, nPoints);
}

//  void QFontEngine::clearGlyphCache(const void *key)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QFontEngine15clearGlyphCacheEPKv(
    QFontEngine *self,
    const void *key) {
  self->clearGlyphCache(key);
}

//  void QFontEngine::setGlyphCache(const void *key, QFontEngineGlyphCache
//      *data)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QFontEngine13setGlyphCacheEPKvP21QFontEngineGlyphCache(
    QFontEngine *self,
    const void *key,
    QFontEngineGlyphCache *data) {
  self->setGlyphCache(key, data);
}

//  QFontEngineGlyphCache *QFontEngine::glyphCache(const void *key,
//      GlyphFormat format, const QTransform &transform, const QColor &color)
//      const
extern "C" Q_DECL_EXPORT
QFontEngineGlyphCache *ritual_ZNK11QFontEngine10glyphCacheEPKvNS_11GlyphFormatERK10QTransformRK6QColor(
    const QFontEngine *self,
    const void *key,
    QFontEngine::GlyphFormat format,
    const QTransform *transform,
    const QColor *color) {
  return self->glyphCache(key, format, *transform, *color);
}

//  const uchar *QFontEngine::getCMap(const uchar *table, uint tableSize,
//      bool *isSymbolFont, int *cmapSize)
extern "C" Q_DECL_EXPORT
const uchar *ritual_ZN11QFontEngine7getCMapEPKhjPbPi(
    const uchar *table,
    uint tableSize,
    bool *isSymbolFont,
    int *cmapSize) {
  return QFontEngine::getCMap(table, tableSize, isSymbolFont, cmapSize);
}

//  quint32 QFontEngine::getTrueTypeGlyphIndex(const uchar *cmap, int
//      cmapSize, uint unicode)
extern "C" Q_DECL_EXPORT
quint32 ritual_ZN11QFontEngine21getTrueTypeGlyphIndexEPKhij(
    const uchar *cmap,
    int cmapSize,
    uint unicode) {
  return QFontEngine::getTrueTypeGlyphIndex(cmap, cmapSize, unicode);
}

//  QByteArray QFontEngine::convertToPostscriptFontFamilyName(const
//      QByteArray &fontFamily)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN11QFontEngine33convertToPostscriptFontFamilyNameERK10QByteArray(
    const QByteArray *fontFamily) {
  return new QByteArray(
      QFontEngine::convertToPostscriptFontFamilyName(
          *fontFamily));
}

//  bool QFontEngine::hasUnreliableGlyphOutline() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QFontEngine25hasUnreliableGlyphOutlineEv(
    const QFontEngine *self) {
  return self->hasUnreliableGlyphOutline();
}

//  bool QFontEngine::expectsGammaCorrectedBlending(QFontEngine::GlyphFormat
//      format) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QFontEngine29expectsGammaCorrectedBlendingENS_11GlyphFormatE(
    const QFontEngine *self,
    QFontEngine::GlyphFormat format) {
  return self->expectsGammaCorrectedBlending(format);
}

//  bool QFontEngine::disableEmojiSegmenter()
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QFontEngine21disableEmojiSegmenterEv() {
  return QFontEngine::disableEmojiSegmenter();
}

//  void QFontEngine::setDefaultHintStyle(HintStyle a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QFontEngine19setDefaultHintStyleENS_9HintStyleE(
    QFontEngine *self,
    QFontEngine::HintStyle a0) {
  self->setDefaultHintStyle(a0);
}

//  void QFontEngine::loadKerningPairs(QFixed scalingFactor)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QFontEngine16loadKerningPairsE6QFixed(
    QFontEngine *self,
    const QFixed *scalingFactor) {
  self->loadKerningPairs(*scalingFactor);
}

//  QFixed QFontEngine::firstLeftBearing(const QGlyphLayout &glyphs)
extern "C" Q_DECL_EXPORT
QFixed *ritual_ZN11QFontEngine16firstLeftBearingERK12QGlyphLayout(
    QFontEngine *self,
    const QGlyphLayout *glyphs) {
  return new QFixed(self->firstLeftBearing(*glyphs));
}

//  QFixed QFontEngine::lastRightBearing(const QGlyphLayout &glyphs)
extern "C" Q_DECL_EXPORT
QFixed *ritual_ZN11QFontEngine16lastRightBearingERK12QGlyphLayout(
    QFontEngine *self,
    const QGlyphLayout *glyphs) {
  return new QFixed(self->lastRightBearing(*glyphs));
}

//  QFixed QFontEngine::calculatedCapHeight() const
extern "C" Q_DECL_EXPORT
QFixed *ritual_ZNK11QFontEngine19calculatedCapHeightEv(
    const QFontEngine *self) {
  return new QFixed(self->calculatedCapHeight());
}

//  void QFontEngine::initializeHeightMetrics() const
extern "C" Q_DECL_EXPORT
void ritual_ZNK11QFontEngine23initializeHeightMetricsEv(
    const QFontEngine *self) {
  self->initializeHeightMetrics();
}

//  bool QFontEngine::processHheaTable() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QFontEngine16processHheaTableEv(const QFontEngine *self) {
  return self->processHheaTable();
}

//  bool QFontEngine::processOS2Table() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QFontEngine15processOS2TableEv(const QFontEngine *self) {
  return self->processOS2Table();
}

//  a Python function taken by a CuteQFontEngine, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QFontEngine(
    QFontEngine *self,
    const char *key,
    void *call) {
  return static_cast<CuteQFontEngine *>(self)->take(key, call);
}

//  Properties QFontEngine::properties() const
extern "C" Q_DECL_EXPORT
QFontEngine::Properties *ritual_own_ZNK11QFontEngine10propertiesEv(
    const QFontEngine *self) {
  return new QFontEngine::Properties(self->QFontEngine::properties());
}

//  void QFontEngine::getUnscaledGlyph(glyph_t glyph, QPainterPath *path,
//      glyph_metrics_t *metrics)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN11QFontEngine16getUnscaledGlyphEjP12QPainterPathP15glyph_metrics_t(
    QFontEngine *self,
    glyph_t glyph,
    QPainterPath *path,
    glyph_metrics_t *metrics) {
  self->QFontEngine::getUnscaledGlyph(glyph, path, metrics);
}

//  FaceId QFontEngine::faceId() const
extern "C" Q_DECL_EXPORT
QFontEngine::FaceId *ritual_own_ZNK11QFontEngine6faceIdEv(
    const QFontEngine *self) {
  return new QFontEngine::FaceId(self->QFontEngine::faceId());
}

//  int QFontEngine::synthesized() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK11QFontEngine11synthesizedEv(const QFontEngine *self) {
  return self->QFontEngine::synthesized();
}

//  bool QFontEngine::supportsHorizontalSubPixelPositions() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK11QFontEngine35supportsHorizontalSubPixelPositionsEv(
    const QFontEngine *self) {
  return self->QFontEngine::supportsHorizontalSubPixelPositions();
}

//  bool QFontEngine::supportsVerticalSubPixelPositions() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK11QFontEngine33supportsVerticalSubPixelPositionsEv(
    const QFontEngine *self) {
  return self->QFontEngine::supportsVerticalSubPixelPositions();
}

//  QFixedPoint QFontEngine::subPixelPositionFor(const QFixedPoint &position)
//      const
extern "C" Q_DECL_EXPORT
QFixedPoint *ritual_own_ZNK11QFontEngine19subPixelPositionForERK11QFixedPoint(
    const QFontEngine *self,
    const QFixedPoint *position) {
  return new QFixedPoint(self->QFontEngine::subPixelPositionFor(*position));
}

//  QFixed QFontEngine::emSquareSize() const
extern "C" Q_DECL_EXPORT
QFixed *ritual_own_ZNK11QFontEngine12emSquareSizeEv(
    const QFontEngine *self) {
  return new QFixed(self->QFontEngine::emSquareSize());
}

//  void QFontEngine::recalcAdvances(QGlyphLayout *a0, ShaperFlags a1) const
extern "C" Q_DECL_EXPORT
void ritual_own_ZNK11QFontEngine14recalcAdvancesEP12QGlyphLayout6QFlagsINS_10ShaperFlagEE(
    const QFontEngine *self,
    QGlyphLayout *a0,
    int a1) {
  self->QFontEngine::recalcAdvances(
      a0,
      QFlags<QFontEngine::ShaperFlag>::fromInt(a1));
}

//  void QFontEngine::doKerning(QGlyphLayout *a0, ShaperFlags a1) const
extern "C" Q_DECL_EXPORT
void ritual_own_ZNK11QFontEngine9doKerningEP12QGlyphLayout6QFlagsINS_10ShaperFlagEE(
    const QFontEngine *self,
    QGlyphLayout *a0,
    int a1) {
  self->QFontEngine::doKerning(
      a0,
      QFlags<QFontEngine::ShaperFlag>::fromInt(a1));
}

//  void QFontEngine::addOutlineToPath(qreal a0, qreal a1, const QGlyphLayout
//      &a2, QPainterPath *a3, QTextItem::RenderFlags flags)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN11QFontEngine16addOutlineToPathEddRK12QGlyphLayoutP12QPainterPath6QFlagsIN9QTextItem10RenderFlagEE(
    QFontEngine *self,
    qreal a0,
    qreal a1,
    const QGlyphLayout *a2,
    QPainterPath *a3,
    int flags) {
  self->QFontEngine::addOutlineToPath(
      a0,
      a1,
      *a2,
      a3,
      QFlags<QTextItem::RenderFlag>::fromInt(flags));
}

//  QImage QFontEngine::alphaMapForGlyph(glyph_t a0)
extern "C" Q_DECL_EXPORT
QImage *ritual_own_ZN11QFontEngine16alphaMapForGlyphEj(
    QFontEngine *self,
    glyph_t a0) {
  return new QImage(self->QFontEngine::alphaMapForGlyph(a0));
}

//  QImage QFontEngine::alphaMapForGlyph(glyph_t glyph, const QFixedPoint
//      &subPixelPosition)
extern "C" Q_DECL_EXPORT
QImage *ritual_own_ZN11QFontEngine16alphaMapForGlyphEjRK11QFixedPoint(
    QFontEngine *self,
    glyph_t glyph,
    const QFixedPoint *subPixelPosition) {
  return new QImage(
      self->QFontEngine::alphaMapForGlyph(
          glyph,
          *subPixelPosition));
}

//  QImage QFontEngine::alphaMapForGlyph(glyph_t a0, const QTransform &t)
extern "C" Q_DECL_EXPORT
QImage *ritual_own_ZN11QFontEngine16alphaMapForGlyphEjRK10QTransform(
    QFontEngine *self,
    glyph_t a0,
    const QTransform *t) {
  return new QImage(self->QFontEngine::alphaMapForGlyph(a0, *t));
}

//  QImage QFontEngine::alphaMapForGlyph(glyph_t a0, const QFixedPoint
//      &subPixelPosition, const QTransform &t)
extern "C" Q_DECL_EXPORT
QImage *ritual_own_ZN11QFontEngine16alphaMapForGlyphEjRK11QFixedPointRK10QTransform(
    QFontEngine *self,
    glyph_t a0,
    const QFixedPoint *subPixelPosition,
    const QTransform *t) {
  return new QImage(
      self->QFontEngine::alphaMapForGlyph(
          a0,
          *subPixelPosition,
          *t));
}

//  QImage QFontEngine::alphaRGBMapForGlyph(glyph_t a0, const QFixedPoint
//      &subPixelPosition, const QTransform &t)
extern "C" Q_DECL_EXPORT
QImage *ritual_own_ZN11QFontEngine19alphaRGBMapForGlyphEjRK11QFixedPointRK10QTransform(
    QFontEngine *self,
    glyph_t a0,
    const QFixedPoint *subPixelPosition,
    const QTransform *t) {
  return new QImage(
      self->QFontEngine::alphaRGBMapForGlyph(
          a0,
          *subPixelPosition,
          *t));
}

//  QImage QFontEngine::bitmapForGlyph(glyph_t a0, const QFixedPoint
//      &subPixelPosition, const QTransform &t, const QColor &color)
extern "C" Q_DECL_EXPORT
QImage *ritual_own_ZN11QFontEngine14bitmapForGlyphEjRK11QFixedPointRK10QTransformRK6QColor(
    QFontEngine *self,
    glyph_t a0,
    const QFixedPoint *subPixelPosition,
    const QTransform *t,
    const QColor *color) {
  return new QImage(
      self->QFontEngine::bitmapForGlyph(
          a0,
          *subPixelPosition,
          *t,
          *color));
}

//  Glyph *QFontEngine::glyphData(glyph_t glyph, const QFixedPoint
//      &subPixelPosition, GlyphFormat neededFormat, const QTransform &t)
extern "C" Q_DECL_EXPORT
QFontEngine::Glyph *ritual_own_ZN11QFontEngine9glyphDataEjRK11QFixedPointNS_11GlyphFormatERK10QTransform(
    QFontEngine *self,
    glyph_t glyph,
    const QFixedPoint *subPixelPosition,
    QFontEngine::GlyphFormat neededFormat,
    const QTransform *t) {
  return self->QFontEngine::glyphData(
      glyph,
      *subPixelPosition,
      neededFormat,
      *t);
}

//  bool QFontEngine::hasInternalCaching() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK11QFontEngine18hasInternalCachingEv(
    const QFontEngine *self) {
  return self->QFontEngine::hasInternalCaching();
}

//  glyph_metrics_t QFontEngine::alphaMapBoundingBox(glyph_t glyph, const
//      QFixedPoint &a1, const QTransform &matrix, GlyphFormat a3)
extern "C" Q_DECL_EXPORT
glyph_metrics_t *ritual_own_ZN11QFontEngine19alphaMapBoundingBoxEjRK11QFixedPointRK10QTransformNS_11GlyphFormatE(
    QFontEngine *self,
    glyph_t glyph,
    const QFixedPoint *a1,
    const QTransform *matrix,
    QFontEngine::GlyphFormat a3) {
  return new glyph_metrics_t(
      self->QFontEngine::alphaMapBoundingBox(
          glyph,
          *a1,
          *matrix,
          a3));
}

//  void QFontEngine::removeGlyphFromCache(glyph_t a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN11QFontEngine20removeGlyphFromCacheEj(
    QFontEngine *self,
    glyph_t a0) {
  self->QFontEngine::removeGlyphFromCache(a0);
}

//  glyph_metrics_t QFontEngine::boundingBox(const QGlyphLayout &glyphs)
extern "C" Q_DECL_EXPORT
glyph_metrics_t *ritual_own_ZN11QFontEngine11boundingBoxERK12QGlyphLayout(
    QFontEngine *self,
    const QGlyphLayout *glyphs) {
  return new glyph_metrics_t(self->QFontEngine::boundingBox(*glyphs));
}

//  glyph_metrics_t QFontEngine::boundingBox(glyph_t glyph, const QTransform
//      &matrix)
extern "C" Q_DECL_EXPORT
glyph_metrics_t *ritual_own_ZN11QFontEngine11boundingBoxEjRK10QTransform(
    QFontEngine *self,
    glyph_t glyph,
    const QTransform *matrix) {
  return new glyph_metrics_t(self->QFontEngine::boundingBox(glyph, *matrix));
}

//  QFixed QFontEngine::ascent() const
extern "C" Q_DECL_EXPORT
QFixed *ritual_own_ZNK11QFontEngine6ascentEv(const QFontEngine *self) {
  return new QFixed(self->QFontEngine::ascent());
}

//  QFixed QFontEngine::descent() const
extern "C" Q_DECL_EXPORT
QFixed *ritual_own_ZNK11QFontEngine7descentEv(const QFontEngine *self) {
  return new QFixed(self->QFontEngine::descent());
}

//  QFixed QFontEngine::leading() const
extern "C" Q_DECL_EXPORT
QFixed *ritual_own_ZNK11QFontEngine7leadingEv(const QFontEngine *self) {
  return new QFixed(self->QFontEngine::leading());
}

//  QFixed QFontEngine::xHeight() const
extern "C" Q_DECL_EXPORT
QFixed *ritual_own_ZNK11QFontEngine7xHeightEv(const QFontEngine *self) {
  return new QFixed(self->QFontEngine::xHeight());
}

//  QFixed QFontEngine::averageCharWidth() const
extern "C" Q_DECL_EXPORT
QFixed *ritual_own_ZNK11QFontEngine16averageCharWidthEv(
    const QFontEngine *self) {
  return new QFixed(self->QFontEngine::averageCharWidth());
}

//  QFixed QFontEngine::lineThickness() const
extern "C" Q_DECL_EXPORT
QFixed *ritual_own_ZNK11QFontEngine13lineThicknessEv(
    const QFontEngine *self) {
  return new QFixed(self->QFontEngine::lineThickness());
}

//  QFixed QFontEngine::underlinePosition() const
extern "C" Q_DECL_EXPORT
QFixed *ritual_own_ZNK11QFontEngine17underlinePositionEv(
    const QFontEngine *self) {
  return new QFixed(self->QFontEngine::underlinePosition());
}

//  qreal QFontEngine::minLeftBearing() const
extern "C" Q_DECL_EXPORT
qreal ritual_own_ZNK11QFontEngine14minLeftBearingEv(
    const QFontEngine *self) {
  return self->QFontEngine::minLeftBearing();
}

//  qreal QFontEngine::minRightBearing() const
extern "C" Q_DECL_EXPORT
qreal ritual_own_ZNK11QFontEngine15minRightBearingEv(
    const QFontEngine *self) {
  return self->QFontEngine::minRightBearing();
}

//  bool QFontEngine::canRender(const QChar *str, int len) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK11QFontEngine9canRenderEPK5QChari(
    const QFontEngine *self,
    const QChar *str,
    int len) {
  return self->QFontEngine::canRender(str, len);
}

//  bool QFontEngine::supportsTransformation(const QTransform &transform)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK11QFontEngine22supportsTransformationERK10QTransform(
    const QFontEngine *self,
    const QTransform *transform) {
  return self->QFontEngine::supportsTransformation(*transform);
}

//  int QFontEngine::glyphCount() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK11QFontEngine10glyphCountEv(const QFontEngine *self) {
  return self->QFontEngine::glyphCount();
}

//  int QFontEngine::glyphMargin(GlyphFormat format)
extern "C" Q_DECL_EXPORT
int ritual_own_ZN11QFontEngine11glyphMarginENS_11GlyphFormatE(
    QFontEngine *self,
    QFontEngine::GlyphFormat format) {
  return self->QFontEngine::glyphMargin(format);
}

//  QFontEngine *QFontEngine::cloneWithSize(qreal a0) const
extern "C" Q_DECL_EXPORT
QFontEngine *ritual_own_ZNK11QFontEngine13cloneWithSizeEd(
    const QFontEngine *self,
    qreal a0) {
  return self->QFontEngine::cloneWithSize(a0);
}

//  Qt::HANDLE QFontEngine::handle() const
extern "C" Q_DECL_EXPORT
Qt::HANDLE ritual_own_ZNK11QFontEngine6handleEv(const QFontEngine *self) {
  return self->QFontEngine::handle();
}

//  QString QFontEngine::glyphName(glyph_t index) const
extern "C" Q_DECL_EXPORT
QString *ritual_own_ZNK11QFontEngine9glyphNameEj(
    const QFontEngine *self,
    glyph_t index) {
  return new QString(self->QFontEngine::glyphName(index));
}

//  glyph_t QFontEngine::findGlyph(QLatin1StringView name) const
extern "C" Q_DECL_EXPORT
glyph_t ritual_own_ZNK11QFontEngine9findGlyphE13QLatin1String(
    const QFontEngine *self,
    const QLatin1String *name) {
  return self->QFontEngine::findGlyph(*name);
}

//  bool QFontEngine::hasUnreliableGlyphOutline() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK11QFontEngine25hasUnreliableGlyphOutlineEv(
    const QFontEngine *self) {
  return self->QFontEngine::hasUnreliableGlyphOutline();
}

//  bool QFontEngine::expectsGammaCorrectedBlending(QFontEngine::GlyphFormat
//      format) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK11QFontEngine29expectsGammaCorrectedBlendingENS_11GlyphFormatE(
    const QFontEngine *self,
    QFontEngine::GlyphFormat format) {
  return self->QFontEngine::expectsGammaCorrectedBlending(format);
}

//  void QFontEngine::setDefaultHintStyle(HintStyle a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN11QFontEngine19setDefaultHintStyleENS_9HintStyleE(
    QFontEngine *self,
    QFontEngine::HintStyle a0) {
  self->QFontEngine::setDefaultHintStyle(a0);
}

//  void QFontEngine::initializeHeightMetrics() const
extern "C" Q_DECL_EXPORT
void ritual_own_ZNK11QFontEngine23initializeHeightMetricsEv(
    const QFontEngine *self) {
  static_cast<const OwnQFontEngine *>(self)->OwnQFontEngine::initializeHeightMetrics();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qatomic.h>
#include <QtGui/private/qfont_p.h>

//  reads the data member const Type QFontEngine::m_type
extern "C" Q_DECL_EXPORT
QFontEngine::Type ritual_get_11QFontEngine6m_type(QFontEngine *self) {
  return self->m_type;
}

//  reads the data member QAtomicInt QFontEngine::ref
extern "C" Q_DECL_EXPORT
QAtomicInt *ritual_get_11QFontEngine3ref(QFontEngine *self) {
  return &self->ref;
}

//  writes the data member QAtomicInt QFontEngine::ref
extern "C" Q_DECL_EXPORT
void ritual_set_11QFontEngine3ref(
    QFontEngine *self,
    const QAtomicInt *value) {
  self->ref = *value;
}

//  reads the data member QFontDef QFontEngine::fontDef
extern "C" Q_DECL_EXPORT
QFontDef *ritual_get_11QFontEngine7fontDef(QFontEngine *self) {
  return &self->fontDef;
}

//  writes the data member QFontDef QFontEngine::fontDef
extern "C" Q_DECL_EXPORT
void ritual_set_11QFontEngine7fontDef(
    QFontEngine *self,
    const QFontDef *value) {
  self->fontDef = *value;
}

//  reads the data member uint QFontEngine::cache_cost
extern "C" Q_DECL_EXPORT
uint ritual_get_11QFontEngine10cache_cost(QFontEngine *self) {
  return self->cache_cost;
}

//  writes the data member uint QFontEngine::cache_cost
extern "C" Q_DECL_EXPORT
void ritual_set_11QFontEngine10cache_cost(QFontEngine *self, uint value) {
  self->cache_cost = value;
}

//  reads the data member uint QFontEngine::fsType
extern "C" Q_DECL_EXPORT
uint ritual_get_11QFontEngine6fsType(QFontEngine *self) {
  return self->fsType;
}

//  writes the data member uint QFontEngine::fsType
extern "C" Q_DECL_EXPORT
void ritual_set_11QFontEngine6fsType(QFontEngine *self, uint value) {
  self->fsType = value;
}

//  reads the data member bool QFontEngine::symbol
extern "C" Q_DECL_EXPORT
bool ritual_get_11QFontEngine6symbol(QFontEngine *self) {
  return self->symbol;
}

//  writes the data member bool QFontEngine::symbol
extern "C" Q_DECL_EXPORT
void ritual_set_11QFontEngine6symbol(QFontEngine *self, bool value) {
  self->symbol = value;
}

//  reads the data member bool QFontEngine::isSmoothlyScalable
extern "C" Q_DECL_EXPORT
bool ritual_get_11QFontEngine18isSmoothlyScalable(QFontEngine *self) {
  return self->isSmoothlyScalable;
}

//  writes the data member bool QFontEngine::isSmoothlyScalable
extern "C" Q_DECL_EXPORT
void ritual_set_11QFontEngine18isSmoothlyScalable(
    QFontEngine *self,
    bool value) {
  self->isSmoothlyScalable = value;
}

//  reads the data member QList<KernPair> QFontEngine::kerning_pairs
extern "C" Q_DECL_EXPORT
QList<QFontEngine::KernPair> *ritual_get_11QFontEngine13kerning_pairs(
    QFontEngine *self) {
  return &self->kerning_pairs;
}

//  writes the data member QList<KernPair> QFontEngine::kerning_pairs
extern "C" Q_DECL_EXPORT
void ritual_set_11QFontEngine13kerning_pairs(
    QFontEngine *self,
    const QList<QFontEngine::KernPair> *value) {
  self->kerning_pairs = *value;
}

//  reads the data member GlyphFormat QFontEngine::glyphFormat
extern "C" Q_DECL_EXPORT
QFontEngine::GlyphFormat ritual_get_11QFontEngine11glyphFormat(
    QFontEngine *self) {
  return self->glyphFormat;
}

//  writes the data member GlyphFormat QFontEngine::glyphFormat
extern "C" Q_DECL_EXPORT
void ritual_set_11QFontEngine11glyphFormat(
    QFontEngine *self,
    QFontEngine::GlyphFormat value) {
  self->glyphFormat = value;
}

//  reads the data member int QFontEngine::m_subPixelPositionCount
extern "C" Q_DECL_EXPORT
int ritual_get_11QFontEngine23m_subPixelPositionCount(QFontEngine *self) {
  return self->m_subPixelPositionCount;
}

//  writes the data member int QFontEngine::m_subPixelPositionCount
extern "C" Q_DECL_EXPORT
void ritual_set_11QFontEngine23m_subPixelPositionCount(
    QFontEngine *self,
    int value) {
  self->m_subPixelPositionCount = value;
}

//  reads the data member QFixed QFontEngine::m_ascent
extern "C" Q_DECL_EXPORT
QFixed *ritual_get_11QFontEngine8m_ascent(QFontEngine *self) {
  return &self->m_ascent;
}

//  writes the data member QFixed QFontEngine::m_ascent
extern "C" Q_DECL_EXPORT
void ritual_set_11QFontEngine8m_ascent(
    QFontEngine *self,
    const QFixed *value) {
  self->m_ascent = *value;
}

//  reads the data member QFixed QFontEngine::m_descent
extern "C" Q_DECL_EXPORT
QFixed *ritual_get_11QFontEngine9m_descent(QFontEngine *self) {
  return &self->m_descent;
}

//  writes the data member QFixed QFontEngine::m_descent
extern "C" Q_DECL_EXPORT
void ritual_set_11QFontEngine9m_descent(
    QFontEngine *self,
    const QFixed *value) {
  self->m_descent = *value;
}

//  reads the data member QFixed QFontEngine::m_leading
extern "C" Q_DECL_EXPORT
QFixed *ritual_get_11QFontEngine9m_leading(QFontEngine *self) {
  return &self->m_leading;
}

//  writes the data member QFixed QFontEngine::m_leading
extern "C" Q_DECL_EXPORT
void ritual_set_11QFontEngine9m_leading(
    QFontEngine *self,
    const QFixed *value) {
  self->m_leading = *value;
}

//  reads the data member bool QFontEngine::m_heightMetricsQueried
extern "C" Q_DECL_EXPORT
bool ritual_get_11QFontEngine22m_heightMetricsQueried(QFontEngine *self) {
  return self->m_heightMetricsQueried;
}

//  writes the data member bool QFontEngine::m_heightMetricsQueried
extern "C" Q_DECL_EXPORT
void ritual_set_11QFontEngine22m_heightMetricsQueried(
    QFontEngine *self,
    bool value) {
  self->m_heightMetricsQueried = value;
}

//  reads the data member qreal QFontEngine::m_minLeftBearing
extern "C" Q_DECL_EXPORT
qreal ritual_get_11QFontEngine16m_minLeftBearing(QFontEngine *self) {
  return self->m_minLeftBearing;
}

//  writes the data member qreal QFontEngine::m_minLeftBearing
extern "C" Q_DECL_EXPORT
void ritual_set_11QFontEngine16m_minLeftBearing(
    QFontEngine *self,
    qreal value) {
  self->m_minLeftBearing = value;
}

//  reads the data member qreal QFontEngine::m_minRightBearing
extern "C" Q_DECL_EXPORT
qreal ritual_get_11QFontEngine17m_minRightBearing(QFontEngine *self) {
  return self->m_minRightBearing;
}

//  writes the data member qreal QFontEngine::m_minRightBearing
extern "C" Q_DECL_EXPORT
void ritual_set_11QFontEngine17m_minRightBearing(
    QFontEngine *self,
    qreal value) {
  self->m_minRightBearing = value;
}

//  reads the data member int QFontEngine::m_hasHinting
extern "C" Q_DECL_EXPORT
int ritual_get_11QFontEngine12m_hasHinting(QFontEngine *self) {
  return self->m_hasHinting;
}

//  writes the data member int QFontEngine::m_hasHinting
extern "C" Q_DECL_EXPORT
void ritual_set_11QFontEngine12m_hasHinting(QFontEngine *self, int value) {
  self->m_hasHinting = value;
}

//  QList<QFontEngine *>::QList()
extern "C" Q_DECL_EXPORT
QList<QFontEngine *> *ritual_list_make_QFontEngine_ptr() {
  return new QList<QFontEngine *>();
}

//  void QList<QFontEngine *>::append(const QFontEngine * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QFontEngine_ptr(
    QList<QFontEngine *> *self,
    QFontEngine *element) {
  self->append(element);
}

//  qsizetype QList<QFontEngine *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QFontEngine_ptr(
    const QList<QFontEngine *> *self) {
  return self->size();
}

//  const QFontEngine * &QList<QFontEngine *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QFontEngine *ritual_list_at_QFontEngine_ptr(
    const QList<QFontEngine *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QFontEngine *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QFontEngine_ptr(QList<QFontEngine *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QList<QFontVariableAxis> QFontEngine::variableAxes() const
extern "C" Q_DECL_EXPORT
QList<QFontVariableAxis> *ritual_own_ZNK11QFontEngine12variableAxesEv(
    const QFontEngine *self) {
  return new QList<QFontVariableAxis>(self->QFontEngine::variableAxes());
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  QHash<QFontEngine *, int>: QHash<QFontEngine *, int>()
extern "C" Q_DECL_EXPORT
QHash<QFontEngine *, int> *ritual_map_make_QHash_QFontEngine_ptr_int() {
  return new QHash<QFontEngine *, int>();
}

//  QHash<QFontEngine *, int>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_QFontEngine_ptr_int(
    QHash<QFontEngine *, int> *self,
    QFontEngine *key,
    int value) {
  self->insert(key, value);
}

//  QHash<QFontEngine *, int>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_QFontEngine_ptr_int(
    const QHash<QFontEngine *, int> *self) {
  return self->size();
}

//  QHash<QFontEngine *, int>: the key at a place
extern "C" Q_DECL_EXPORT
QFontEngine *ritual_map_key_QHash_QFontEngine_ptr_int(
    const QHash<QFontEngine *, int> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QHash<QFontEngine *, int>: the value at a place
extern "C" Q_DECL_EXPORT
int ritual_map_value_QHash_QFontEngine_ptr_int(
    const QHash<QFontEngine *, int> *self,
    long long index) {
  return *std::next(self->constBegin(), index);
}

//  QHash<QFontEngine *, int>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_QFontEngine_ptr_int(
    const QHash<QFontEngine *, int> *self,
    QFontEngine *key) {
  return self->contains(key);
}

//  QHash<QFontEngine *, int>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
int ritual_map_get_QHash_QFontEngine_ptr_int(
    const QHash<QFontEngine *, int> *self,
    QFontEngine *key) {
  return self->value(key);
}

//  QHash<QFontEngine *, int>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_QFontEngine_ptr_int(
    QHash<QFontEngine *, int> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  QFontEngine::QFontEngine(Type type)
extern "C" Q_DECL_EXPORT
QFontEngine *ritual_ZN11QFontEngineC1ENS_4TypeE(QFontEngine::Type type) {
  return new CuteQFontEngine(type);
}

//  void QFontEngine::addGlyphsToPath(glyph_t *glyphs, QFixedPoint
//      *positions, int nglyphs, QPainterPath *path, QTextItem::RenderFlags
//      flags)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN11QFontEngine15addGlyphsToPathEPjP11QFixedPointiP12QPainterPath6QFlagsIN9QTextItem10RenderFlagEE(
    QFontEngine *self,
    glyph_t *glyphs,
    QFixedPoint *positions,
    int nglyphs,
    QPainterPath *path,
    int flags) {
  self->QFontEngine::addGlyphsToPath(
      glyphs,
      positions,
      nglyphs,
      path,
      QFlags<QTextItem::RenderFlag>::fromInt(flags));
}

//  void QFontEngine::getGlyphBearings(glyph_t glyph, qreal *leftBearing,
//      qreal *rightBearing)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN11QFontEngine16getGlyphBearingsEjPdS0_(
    QFontEngine *self,
    glyph_t glyph,
    qreal *leftBearing,
    qreal *rightBearing) {
  self->QFontEngine::getGlyphBearings(glyph, leftBearing, rightBearing);
}

//  int QFontEngine::getPointInOutline(glyph_t glyph, int flags, quint32
//      point, QFixed *xpos, QFixed *ypos, quint32 *nPoints)
extern "C" Q_DECL_EXPORT
int ritual_own_ZN11QFontEngine17getPointInOutlineEjijP6QFixedS1_Pj(
    QFontEngine *self,
    glyph_t glyph,
    int flags,
    quint32 point,
    QFixed *xpos,
    QFixed *ypos,
    quint32 *nPoints) {
  return self->QFontEngine::getPointInOutline(
      glyph,
      flags,
      point,
      xpos,
      ypos,
      nPoints);
}

//  the QMetaType of QFontEngine, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QFontEngine() {
  return new QMetaType(QMetaType::fromType<QFontEngine>());
}

//  the QMetaType of QList<QFontEngine *>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QFontEngine_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QFontEngine *>>());
}

//  the QMetaSequence of QList<QFontEngine *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QFontEngine_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QFontEngine *>>());
}

//  the QMetaType of QHash<QFontEngine *, int>, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_QFontEngine_ptr_int() {
  return new QMetaType(QMetaType::fromType<QHash<QFontEngine *, int>>());
}

//  the QMetaAssociation of QHash<QFontEngine *, int>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_QFontEngine_ptr_int() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<QFontEngine *, int>>());
}
