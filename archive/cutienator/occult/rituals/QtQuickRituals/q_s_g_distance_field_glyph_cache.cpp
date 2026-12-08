//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgadaptationlayer_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgadaptationlayer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qrawfont.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qdistancefield_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qsize.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A QSGDistanceFieldGlyphCache that Python can take functions over in. Every QSGDistanceFieldGlyphCache
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQSGDistanceFieldGlyphCacheCall0)(const void *, int *);
typedef bool (*CuteQSGDistanceFieldGlyphCacheCall1)(const void *, int *);
typedef bool (*CuteQSGDistanceFieldGlyphCacheCall2)(const void *, int *);
typedef bool (*CuteQSGDistanceFieldGlyphCacheCall3)(const void *, int *);
typedef void (*CuteQSGDistanceFieldGlyphCacheCall4)(const void *, const QSet<glyph_t> *, int *);
typedef void (*CuteQSGDistanceFieldGlyphCacheCall5)(const void *, const QList<QDistanceField> *, int *);
typedef void (*CuteQSGDistanceFieldGlyphCacheCall6)(const void *, const QSet<glyph_t> *, int *);
typedef void (*CuteQSGDistanceFieldGlyphCacheCall7)(const void *, const QSet<glyph_t> *, int *);
class CuteQSGDistanceFieldGlyphCache : public QSGDistanceFieldGlyphCache {
public:
  using QSGDistanceFieldGlyphCache::QSGDistanceFieldGlyphCache;
  void *taken[8] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN26QSGDistanceFieldGlyphCache20processPendingGlyphsEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK26QSGDistanceFieldGlyphCache29eightBitFormatIsAlphaSwizzledEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK26QSGDistanceFieldGlyphCache31screenSpaceDerivativesSupportedEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK26QSGDistanceFieldGlyphCache8isActiveEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN26QSGDistanceFieldGlyphCache13requestGlyphsERK4QSetIjE")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN26QSGDistanceFieldGlyphCache11storeGlyphsERK5QListI14QDistanceFieldE")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN26QSGDistanceFieldGlyphCache15referenceGlyphsERK4QSetIjE")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN26QSGDistanceFieldGlyphCache13releaseGlyphsERK4QSetIjE")) {
      taken[7] = call;
      return true;
    }
    return false;
  }

  //  void QSGDistanceFieldGlyphCache::processPendingGlyphs()
  void processPendingGlyphs() override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQSGDistanceFieldGlyphCacheCall0 cuteCall = reinterpret_cast<CuteQSGDistanceFieldGlyphCacheCall0>(taken[0]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QSGDistanceFieldGlyphCache::processPendingGlyphs();
  }

  //  bool QSGDistanceFieldGlyphCache::eightBitFormatIsAlphaSwizzled()
  //      const
  bool eightBitFormatIsAlphaSwizzled() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQSGDistanceFieldGlyphCacheCall1 cuteCall = reinterpret_cast<CuteQSGDistanceFieldGlyphCacheCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  bool QSGDistanceFieldGlyphCache::screenSpaceDerivativesSupported()
  //      const
  bool screenSpaceDerivativesSupported() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQSGDistanceFieldGlyphCacheCall2 cuteCall = reinterpret_cast<CuteQSGDistanceFieldGlyphCacheCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  bool QSGDistanceFieldGlyphCache::isActive() const
  bool isActive() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQSGDistanceFieldGlyphCacheCall3 cuteCall = reinterpret_cast<CuteQSGDistanceFieldGlyphCacheCall3>(taken[3]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSGDistanceFieldGlyphCache::isActive();
  }

  //  void QSGDistanceFieldGlyphCache::requestGlyphs(const QSet<glyph_t>
  //      &glyphs)
  void requestGlyphs(const QSet<glyph_t> &glyphs) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQSGDistanceFieldGlyphCacheCall4 cuteCall = reinterpret_cast<CuteQSGDistanceFieldGlyphCacheCall4>(taken[4]);
      cuteCall(this, &glyphs, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QSGDistanceFieldGlyphCache::storeGlyphs(const
  //      QList<QDistanceField> &glyphs)
  void storeGlyphs(const QList<QDistanceField> &glyphs) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQSGDistanceFieldGlyphCacheCall5 cuteCall = reinterpret_cast<CuteQSGDistanceFieldGlyphCacheCall5>(taken[5]);
      cuteCall(this, &glyphs, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QSGDistanceFieldGlyphCache::referenceGlyphs(const QSet<glyph_t>
  //      &glyphs)
  void referenceGlyphs(const QSet<glyph_t> &glyphs) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQSGDistanceFieldGlyphCacheCall6 cuteCall = reinterpret_cast<CuteQSGDistanceFieldGlyphCacheCall6>(taken[6]);
      cuteCall(this, &glyphs, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QSGDistanceFieldGlyphCache::releaseGlyphs(const QSet<glyph_t>
  //      &glyphs)
  void releaseGlyphs(const QSet<glyph_t> &glyphs) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQSGDistanceFieldGlyphCacheCall7 cuteCall = reinterpret_cast<CuteQSGDistanceFieldGlyphCacheCall7>(taken[7]);
      cuteCall(this, &glyphs, &cuteHandled);
      if (cuteHandled) return;
    }
  }
};

//  QSGDistanceFieldGlyphCache::~QSGDistanceFieldGlyphCache()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QSGDistanceFieldGlyphCacheD1Ev(
    QSGDistanceFieldGlyphCache *self) {
  delete self;
}

//  const QRawFont &QSGDistanceFieldGlyphCache::referenceFont() const
extern "C" Q_DECL_EXPORT
QRawFont *ritual_ZNK26QSGDistanceFieldGlyphCache13referenceFontEv(
    const QSGDistanceFieldGlyphCache *self) {
  return new QRawFont(self->referenceFont());
}

//  qreal QSGDistanceFieldGlyphCache::fontScale(qreal pixelSize) const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK26QSGDistanceFieldGlyphCache9fontScaleEd(
    const QSGDistanceFieldGlyphCache *self,
    qreal pixelSize) {
  return self->fontScale(pixelSize);
}

//  qreal QSGDistanceFieldGlyphCache::distanceFieldRadius() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK26QSGDistanceFieldGlyphCache19distanceFieldRadiusEv(
    const QSGDistanceFieldGlyphCache *self) {
  return self->distanceFieldRadius();
}

//  int QSGDistanceFieldGlyphCache::glyphCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK26QSGDistanceFieldGlyphCache10glyphCountEv(
    const QSGDistanceFieldGlyphCache *self) {
  return self->glyphCount();
}

//  bool QSGDistanceFieldGlyphCache::doubleGlyphResolution() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK26QSGDistanceFieldGlyphCache21doubleGlyphResolutionEv(
    const QSGDistanceFieldGlyphCache *self) {
  return self->doubleGlyphResolution();
}

//  int QSGDistanceFieldGlyphCache::renderTypeQuality() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK26QSGDistanceFieldGlyphCache17renderTypeQualityEv(
    const QSGDistanceFieldGlyphCache *self) {
  return self->renderTypeQuality();
}

//  Metrics QSGDistanceFieldGlyphCache::glyphMetrics(glyph_t glyph, qreal
//      pixelSize)
extern "C" Q_DECL_EXPORT
QSGDistanceFieldGlyphCache::Metrics *ritual_ZN26QSGDistanceFieldGlyphCache12glyphMetricsEjd(
    QSGDistanceFieldGlyphCache *self,
    glyph_t glyph,
    qreal pixelSize) {
  return new QSGDistanceFieldGlyphCache::Metrics(
      self->glyphMetrics(
          glyph,
          pixelSize));
}

//  TexCoord QSGDistanceFieldGlyphCache::glyphTexCoord(glyph_t glyph)
extern "C" Q_DECL_EXPORT
QSGDistanceFieldGlyphCache::TexCoord *ritual_ZN26QSGDistanceFieldGlyphCache13glyphTexCoordEj(
    QSGDistanceFieldGlyphCache *self,
    glyph_t glyph) {
  return new QSGDistanceFieldGlyphCache::TexCoord(
      self->glyphTexCoord(
          glyph));
}

//  const Texture *QSGDistanceFieldGlyphCache::glyphTexture(glyph_t glyph)
extern "C" Q_DECL_EXPORT
const QSGDistanceFieldGlyphCache::Texture *ritual_ZN26QSGDistanceFieldGlyphCache12glyphTextureEj(
    QSGDistanceFieldGlyphCache *self,
    glyph_t glyph) {
  return self->glyphTexture(glyph);
}

//  void QSGDistanceFieldGlyphCache::populate(const QList<glyph_t> &glyphs)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QSGDistanceFieldGlyphCache8populateERK5QListIjE(
    QSGDistanceFieldGlyphCache *self,
    const QList<glyph_t> *glyphs) {
  self->populate(*glyphs);
}

//  void QSGDistanceFieldGlyphCache::release(const QList<glyph_t> &glyphs)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QSGDistanceFieldGlyphCache7releaseERK5QListIjE(
    QSGDistanceFieldGlyphCache *self,
    const QList<glyph_t> *glyphs) {
  self->release(*glyphs);
}

//  void QSGDistanceFieldGlyphCache::update()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QSGDistanceFieldGlyphCache6updateEv(
    QSGDistanceFieldGlyphCache *self) {
  self->update();
}

//  void QSGDistanceFieldGlyphCache::registerGlyphNode(QSGDistanceFieldGlyphC
//      onsumer *node)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QSGDistanceFieldGlyphCache17registerGlyphNodeEP29QSGDistanceFieldGlyphConsumer(
    QSGDistanceFieldGlyphCache *self,
    QSGDistanceFieldGlyphConsumer *node) {
  self->registerGlyphNode(node);
}

//  void QSGDistanceFieldGlyphCache::unregisterGlyphNode(QSGDistanceFieldGlyp
//      hConsumer *node)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QSGDistanceFieldGlyphCache19unregisterGlyphNodeEP29QSGDistanceFieldGlyphConsumer(
    QSGDistanceFieldGlyphCache *self,
    QSGDistanceFieldGlyphConsumer *node) {
  self->unregisterGlyphNode(node);
}

//  void QSGDistanceFieldGlyphCache::processPendingGlyphs()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QSGDistanceFieldGlyphCache20processPendingGlyphsEv(
    QSGDistanceFieldGlyphCache *self) {
  self->processPendingGlyphs();
}

//  bool QSGDistanceFieldGlyphCache::eightBitFormatIsAlphaSwizzled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK26QSGDistanceFieldGlyphCache29eightBitFormatIsAlphaSwizzledEv(
    const QSGDistanceFieldGlyphCache *self) {
  return self->eightBitFormatIsAlphaSwizzled();
}

//  bool QSGDistanceFieldGlyphCache::screenSpaceDerivativesSupported() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK26QSGDistanceFieldGlyphCache31screenSpaceDerivativesSupportedEv(
    const QSGDistanceFieldGlyphCache *self) {
  return self->screenSpaceDerivativesSupported();
}

//  bool QSGDistanceFieldGlyphCache::isActive() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK26QSGDistanceFieldGlyphCache8isActiveEv(
    const QSGDistanceFieldGlyphCache *self) {
  return self->isActive();
}

//  void QSGDistanceFieldGlyphCache::requestGlyphs(const QSet<glyph_t>
//      &glyphs)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QSGDistanceFieldGlyphCache13requestGlyphsERK4QSetIjE(
    QSGDistanceFieldGlyphCache *self,
    const QSet<glyph_t> *glyphs) {
  self->requestGlyphs(*glyphs);
}

//  void QSGDistanceFieldGlyphCache::storeGlyphs(const QList<QDistanceField>
//      &glyphs)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QSGDistanceFieldGlyphCache11storeGlyphsERK5QListI14QDistanceFieldE(
    QSGDistanceFieldGlyphCache *self,
    const QList<QDistanceField> *glyphs) {
  self->storeGlyphs(*glyphs);
}

//  void QSGDistanceFieldGlyphCache::referenceGlyphs(const QSet<glyph_t>
//      &glyphs)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QSGDistanceFieldGlyphCache15referenceGlyphsERK4QSetIjE(
    QSGDistanceFieldGlyphCache *self,
    const QSet<glyph_t> *glyphs) {
  self->referenceGlyphs(*glyphs);
}

//  void QSGDistanceFieldGlyphCache::releaseGlyphs(const QSet<glyph_t>
//      &glyphs)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QSGDistanceFieldGlyphCache13releaseGlyphsERK4QSetIjE(
    QSGDistanceFieldGlyphCache *self,
    const QSet<glyph_t> *glyphs) {
  self->releaseGlyphs(*glyphs);
}

//  void QSGDistanceFieldGlyphCache::setGlyphsPosition(const
//      QList<GlyphPosition> &glyphs)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QSGDistanceFieldGlyphCache17setGlyphsPositionERK5QListINS_13GlyphPositionEE(
    QSGDistanceFieldGlyphCache *self,
    const QList<QSGDistanceFieldGlyphCache::GlyphPosition> *glyphs) {
  self->setGlyphsPosition(*glyphs);
}

//  void QSGDistanceFieldGlyphCache::setGlyphsTexture(const QList<glyph_t>
//      &glyphs, const Texture &tex)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QSGDistanceFieldGlyphCache16setGlyphsTextureERK5QListIjERKNS_7TextureE(
    QSGDistanceFieldGlyphCache *self,
    const QList<glyph_t> *glyphs,
    const QSGDistanceFieldGlyphCache::Texture *tex) {
  self->setGlyphsTexture(*glyphs, *tex);
}

//  void QSGDistanceFieldGlyphCache::markGlyphsToRender(const QList<glyph_t>
//      &glyphs)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QSGDistanceFieldGlyphCache18markGlyphsToRenderERK5QListIjE(
    QSGDistanceFieldGlyphCache *self,
    const QList<glyph_t> *glyphs) {
  self->markGlyphsToRender(*glyphs);
}

//  void QSGDistanceFieldGlyphCache::removeGlyph(glyph_t glyph)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QSGDistanceFieldGlyphCache11removeGlyphEj(
    QSGDistanceFieldGlyphCache *self,
    glyph_t glyph) {
  self->removeGlyph(glyph);
}

//  void QSGDistanceFieldGlyphCache::updateRhiTexture(QRhiTexture *oldTex,
//      QRhiTexture *newTex, const QSize &newTexSize)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QSGDistanceFieldGlyphCache16updateRhiTextureEP11QRhiTextureS1_RK5QSize(
    QSGDistanceFieldGlyphCache *self,
    QRhiTexture *oldTex,
    QRhiTexture *newTex,
    const QSize *newTexSize) {
  self->updateRhiTexture(oldTex, newTex, *newTexSize);
}

//  bool QSGDistanceFieldGlyphCache::containsGlyph(glyph_t glyph)
extern "C" Q_DECL_EXPORT
bool ritual_ZN26QSGDistanceFieldGlyphCache13containsGlyphEj(
    QSGDistanceFieldGlyphCache *self,
    glyph_t glyph) {
  return self->containsGlyph(glyph);
}

//  GlyphData &QSGDistanceFieldGlyphCache::glyphData(glyph_t glyph)
extern "C" Q_DECL_EXPORT
QSGDistanceFieldGlyphCache::GlyphData *ritual_ZN26QSGDistanceFieldGlyphCache9glyphDataEj(
    QSGDistanceFieldGlyphCache *self,
    glyph_t glyph) {
  return &(self->glyphData(glyph));
}

//  GlyphData &QSGDistanceFieldGlyphCache::emptyData(glyph_t glyph)
extern "C" Q_DECL_EXPORT
QSGDistanceFieldGlyphCache::GlyphData *ritual_ZN26QSGDistanceFieldGlyphCache9emptyDataEj(
    QSGDistanceFieldGlyphCache *self,
    glyph_t glyph) {
  return &(self->emptyData(glyph));
}

//  int QSGDistanceFieldGlyphCache::baseFontSize() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK26QSGDistanceFieldGlyphCache12baseFontSizeEv(
    const QSGDistanceFieldGlyphCache *self) {
  return self->baseFontSize();
}

//  a Python function taken by a CuteQSGDistanceFieldGlyphCache, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSGDistanceFieldGlyphCache(
    QSGDistanceFieldGlyphCache *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSGDistanceFieldGlyphCache *>(self)->take(key, call);
}

//  void QSGDistanceFieldGlyphCache::processPendingGlyphs()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN26QSGDistanceFieldGlyphCache20processPendingGlyphsEv(
    QSGDistanceFieldGlyphCache *self) {
  self->QSGDistanceFieldGlyphCache::processPendingGlyphs();
}

//  bool QSGDistanceFieldGlyphCache::isActive() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK26QSGDistanceFieldGlyphCache8isActiveEv(
    const QSGDistanceFieldGlyphCache *self) {
  return self->QSGDistanceFieldGlyphCache::isActive();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member bool
//      QSGDistanceFieldGlyphCache::m_doubleGlyphResolution
extern "C" Q_DECL_EXPORT
bool ritual_get_26QSGDistanceFieldGlyphCache23m_doubleGlyphResolution(
    QSGDistanceFieldGlyphCache *self) {
  return self->m_doubleGlyphResolution;
}

//  writes the data member bool
//      QSGDistanceFieldGlyphCache::m_doubleGlyphResolution
extern "C" Q_DECL_EXPORT
void ritual_set_26QSGDistanceFieldGlyphCache23m_doubleGlyphResolution(
    QSGDistanceFieldGlyphCache *self,
    bool value) {
  self->m_doubleGlyphResolution = value;
}

//  reads the data member int QSGDistanceFieldGlyphCache::m_renderTypeQuality
extern "C" Q_DECL_EXPORT
int ritual_get_26QSGDistanceFieldGlyphCache19m_renderTypeQuality(
    QSGDistanceFieldGlyphCache *self) {
  return self->m_renderTypeQuality;
}

//  writes the data member int
//      QSGDistanceFieldGlyphCache::m_renderTypeQuality
extern "C" Q_DECL_EXPORT
void ritual_set_26QSGDistanceFieldGlyphCache19m_renderTypeQuality(
    QSGDistanceFieldGlyphCache *self,
    int value) {
  self->m_renderTypeQuality = value;
}

//  reads the data member QRawFont
//      QSGDistanceFieldGlyphCache::m_referenceFont
extern "C" Q_DECL_EXPORT
QRawFont *ritual_get_26QSGDistanceFieldGlyphCache15m_referenceFont(
    QSGDistanceFieldGlyphCache *self) {
  return &self->m_referenceFont;
}

//  writes the data member QRawFont
//      QSGDistanceFieldGlyphCache::m_referenceFont
extern "C" Q_DECL_EXPORT
void ritual_set_26QSGDistanceFieldGlyphCache15m_referenceFont(
    QSGDistanceFieldGlyphCache *self,
    const QRawFont *value) {
  self->m_referenceFont = *value;
}

//  reads the data member int QSGDistanceFieldGlyphCache::m_glyphCount
extern "C" Q_DECL_EXPORT
int ritual_get_26QSGDistanceFieldGlyphCache12m_glyphCount(
    QSGDistanceFieldGlyphCache *self) {
  return self->m_glyphCount;
}

//  writes the data member int QSGDistanceFieldGlyphCache::m_glyphCount
extern "C" Q_DECL_EXPORT
void ritual_set_26QSGDistanceFieldGlyphCache12m_glyphCount(
    QSGDistanceFieldGlyphCache *self,
    int value) {
  self->m_glyphCount = value;
}

//  reads the data member QList<Texture>
//      QSGDistanceFieldGlyphCache::m_textures
extern "C" Q_DECL_EXPORT
QList<QSGDistanceFieldGlyphCache::Texture> *ritual_get_26QSGDistanceFieldGlyphCache10m_textures(
    QSGDistanceFieldGlyphCache *self) {
  return &self->m_textures;
}

//  writes the data member QList<Texture>
//      QSGDistanceFieldGlyphCache::m_textures
extern "C" Q_DECL_EXPORT
void ritual_set_26QSGDistanceFieldGlyphCache10m_textures(
    QSGDistanceFieldGlyphCache *self,
    const QList<QSGDistanceFieldGlyphCache::Texture> *value) {
  self->m_textures = *value;
}

//  QList<QSGDistanceFieldGlyphCache *>::QList()
extern "C" Q_DECL_EXPORT
QList<QSGDistanceFieldGlyphCache *> *ritual_list_make_QSGDistanceFieldGlyphCache_ptr() {
  return new QList<QSGDistanceFieldGlyphCache *>();
}

//  void QList<QSGDistanceFieldGlyphCache *>::append(const
//      QSGDistanceFieldGlyphCache * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QSGDistanceFieldGlyphCache_ptr(
    QList<QSGDistanceFieldGlyphCache *> *self,
    QSGDistanceFieldGlyphCache *element) {
  self->append(element);
}

//  qsizetype QList<QSGDistanceFieldGlyphCache *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QSGDistanceFieldGlyphCache_ptr(
    const QList<QSGDistanceFieldGlyphCache *> *self) {
  return self->size();
}

//  const QSGDistanceFieldGlyphCache * &QList<QSGDistanceFieldGlyphCache
//      *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QSGDistanceFieldGlyphCache *ritual_list_at_QSGDistanceFieldGlyphCache_ptr(
    const QList<QSGDistanceFieldGlyphCache *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QSGDistanceFieldGlyphCache *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QSGDistanceFieldGlyphCache_ptr(
    QList<QSGDistanceFieldGlyphCache *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QSGDistanceFieldGlyphCache::QSGDistanceFieldGlyphCache(const QRawFont
//      &font, int renderTypeQuality)
extern "C" Q_DECL_EXPORT
QSGDistanceFieldGlyphCache *ritual_ZN26QSGDistanceFieldGlyphCacheC1ERK8QRawFonti(
    const QRawFont *font,
    int renderTypeQuality) {
  return new CuteQSGDistanceFieldGlyphCache(*font, renderTypeQuality);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  reads the data member QSet<glyph_t>
//      QSGDistanceFieldGlyphCache::m_populatingGlyphs
extern "C" Q_DECL_EXPORT
QSet<unsigned int> *ritual_get_26QSGDistanceFieldGlyphCache18m_populatingGlyphs(
    QSGDistanceFieldGlyphCache *self) {
  return &self->m_populatingGlyphs;
}

//  writes the data member QSet<glyph_t>
//      QSGDistanceFieldGlyphCache::m_populatingGlyphs
extern "C" Q_DECL_EXPORT
void ritual_set_26QSGDistanceFieldGlyphCache18m_populatingGlyphs(
    QSGDistanceFieldGlyphCache *self,
    const QSet<unsigned int> *value) {
  self->m_populatingGlyphs = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGDistanceFieldGlyphCache, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGDistanceFieldGlyphCache() {
  return new QMetaType(QMetaType::fromType<QSGDistanceFieldGlyphCache>());
}

//  the QMetaType of QList<QSGDistanceFieldGlyphCache *>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QSGDistanceFieldGlyphCache_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QSGDistanceFieldGlyphCache *>>());
}

//  the QMetaSequence of QList<QSGDistanceFieldGlyphCache *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QSGDistanceFieldGlyphCache_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QSGDistanceFieldGlyphCache *>>());
}
