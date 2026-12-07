//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgrhidistancefieldglyphcache_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgrhidistancefieldglyphcache_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qrawfont.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qdistancefield_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qlist.h>
#include <cstring>

//  A QSGRhiDistanceFieldGlyphCache that Python can take functions over in. Every QSGRhiDistanceFieldGlyphCache
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQSGRhiDistanceFieldGlyphCacheCall0)(const void *, const QSet<glyph_t> *, int *);
typedef void (*CuteQSGRhiDistanceFieldGlyphCacheCall1)(const void *, const QList<QDistanceField> *, int *);
typedef void (*CuteQSGRhiDistanceFieldGlyphCacheCall2)(const void *, const QSet<glyph_t> *, int *);
typedef void (*CuteQSGRhiDistanceFieldGlyphCacheCall3)(const void *, const QSet<glyph_t> *, int *);
typedef bool (*CuteQSGRhiDistanceFieldGlyphCacheCall4)(const void *, int *);
typedef bool (*CuteQSGRhiDistanceFieldGlyphCacheCall5)(const void *, int *);
typedef bool (*CuteQSGRhiDistanceFieldGlyphCacheCall6)(const void *, int *);
typedef void (*CuteQSGRhiDistanceFieldGlyphCacheCall7)(const void *, int *);
class CuteQSGRhiDistanceFieldGlyphCache : public QSGRhiDistanceFieldGlyphCache {
public:
  using QSGRhiDistanceFieldGlyphCache::QSGRhiDistanceFieldGlyphCache;
  void *taken[8] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN26QSGDistanceFieldGlyphCache13requestGlyphsERK4QSetIjE")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN26QSGDistanceFieldGlyphCache11storeGlyphsERK5QListI14QDistanceFieldE")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN26QSGDistanceFieldGlyphCache15referenceGlyphsERK4QSetIjE")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN26QSGDistanceFieldGlyphCache13releaseGlyphsERK4QSetIjE")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK26QSGDistanceFieldGlyphCache8isActiveEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK26QSGDistanceFieldGlyphCache29eightBitFormatIsAlphaSwizzledEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK26QSGDistanceFieldGlyphCache31screenSpaceDerivativesSupportedEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN26QSGDistanceFieldGlyphCache20processPendingGlyphsEv")) {
      taken[7] = call;
      return true;
    }
    return false;
  }

  //  void QSGRhiDistanceFieldGlyphCache::requestGlyphs(const QSet<glyph_t>
  //      &glyphs)
  void requestGlyphs(const QSet<glyph_t> &glyphs) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQSGRhiDistanceFieldGlyphCacheCall0 cuteCall = reinterpret_cast<CuteQSGRhiDistanceFieldGlyphCacheCall0>(taken[0]);
      cuteCall(this, &glyphs, &cuteHandled);
      if (cuteHandled) return;
    }
    QSGRhiDistanceFieldGlyphCache::requestGlyphs(glyphs);
  }

  //  void QSGRhiDistanceFieldGlyphCache::storeGlyphs(const
  //      QList<QDistanceField> &glyphs)
  void storeGlyphs(const QList<QDistanceField> &glyphs) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQSGRhiDistanceFieldGlyphCacheCall1 cuteCall = reinterpret_cast<CuteQSGRhiDistanceFieldGlyphCacheCall1>(taken[1]);
      cuteCall(this, &glyphs, &cuteHandled);
      if (cuteHandled) return;
    }
    QSGRhiDistanceFieldGlyphCache::storeGlyphs(glyphs);
  }

  //  void QSGRhiDistanceFieldGlyphCache::referenceGlyphs(const
  //      QSet<glyph_t> &glyphs)
  void referenceGlyphs(const QSet<glyph_t> &glyphs) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQSGRhiDistanceFieldGlyphCacheCall2 cuteCall = reinterpret_cast<CuteQSGRhiDistanceFieldGlyphCacheCall2>(taken[2]);
      cuteCall(this, &glyphs, &cuteHandled);
      if (cuteHandled) return;
    }
    QSGRhiDistanceFieldGlyphCache::referenceGlyphs(glyphs);
  }

  //  void QSGRhiDistanceFieldGlyphCache::releaseGlyphs(const QSet<glyph_t>
  //      &glyphs)
  void releaseGlyphs(const QSet<glyph_t> &glyphs) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQSGRhiDistanceFieldGlyphCacheCall3 cuteCall = reinterpret_cast<CuteQSGRhiDistanceFieldGlyphCacheCall3>(taken[3]);
      cuteCall(this, &glyphs, &cuteHandled);
      if (cuteHandled) return;
    }
    QSGRhiDistanceFieldGlyphCache::releaseGlyphs(glyphs);
  }

  //  bool QSGRhiDistanceFieldGlyphCache::isActive() const
  bool isActive() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQSGRhiDistanceFieldGlyphCacheCall4 cuteCall = reinterpret_cast<CuteQSGRhiDistanceFieldGlyphCacheCall4>(taken[4]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSGRhiDistanceFieldGlyphCache::isActive();
  }

  //  bool QSGRhiDistanceFieldGlyphCache::eightBitFormatIsAlphaSwizzled()
  //      const
  bool eightBitFormatIsAlphaSwizzled() const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQSGRhiDistanceFieldGlyphCacheCall5 cuteCall = reinterpret_cast<CuteQSGRhiDistanceFieldGlyphCacheCall5>(taken[5]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSGRhiDistanceFieldGlyphCache::eightBitFormatIsAlphaSwizzled();
  }

  //  bool QSGRhiDistanceFieldGlyphCache::screenSpaceDerivativesSupported()
  //      const
  bool screenSpaceDerivativesSupported() const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQSGRhiDistanceFieldGlyphCacheCall6 cuteCall = reinterpret_cast<CuteQSGRhiDistanceFieldGlyphCacheCall6>(taken[6]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSGRhiDistanceFieldGlyphCache::screenSpaceDerivativesSupported();
  }

  //  void QSGDistanceFieldGlyphCache::processPendingGlyphs()
  void processPendingGlyphs() override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQSGRhiDistanceFieldGlyphCacheCall7 cuteCall = reinterpret_cast<CuteQSGRhiDistanceFieldGlyphCacheCall7>(taken[7]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QSGDistanceFieldGlyphCache::processPendingGlyphs();
  }
};

//  QSGRhiDistanceFieldGlyphCache::QSGRhiDistanceFieldGlyphCache(QSGDefaultRe
//      nderContext *rc, const QRawFont &font, int renderTypeQuality)
extern "C" Q_DECL_EXPORT
QSGRhiDistanceFieldGlyphCache *ritual_ZN29QSGRhiDistanceFieldGlyphCacheC1EP23QSGDefaultRenderContextRK8QRawFonti(
    QSGDefaultRenderContext *rc,
    const QRawFont *font,
    int renderTypeQuality) {
  return new CuteQSGRhiDistanceFieldGlyphCache(rc, *font, renderTypeQuality);
}

//  QSGRhiDistanceFieldGlyphCache::~QSGRhiDistanceFieldGlyphCache()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QSGRhiDistanceFieldGlyphCacheD1Ev(
    QSGRhiDistanceFieldGlyphCache *self) {
  delete self;
}

//  void QSGRhiDistanceFieldGlyphCache::requestGlyphs(const QSet<glyph_t>
//      &glyphs)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QSGRhiDistanceFieldGlyphCache13requestGlyphsERK4QSetIjE(
    QSGRhiDistanceFieldGlyphCache *self,
    const QSet<glyph_t> *glyphs) {
  self->requestGlyphs(*glyphs);
}

//  void QSGRhiDistanceFieldGlyphCache::storeGlyphs(const
//      QList<QDistanceField> &glyphs)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QSGRhiDistanceFieldGlyphCache11storeGlyphsERK5QListI14QDistanceFieldE(
    QSGRhiDistanceFieldGlyphCache *self,
    const QList<QDistanceField> *glyphs) {
  self->storeGlyphs(*glyphs);
}

//  void QSGRhiDistanceFieldGlyphCache::referenceGlyphs(const QSet<glyph_t>
//      &glyphs)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QSGRhiDistanceFieldGlyphCache15referenceGlyphsERK4QSetIjE(
    QSGRhiDistanceFieldGlyphCache *self,
    const QSet<glyph_t> *glyphs) {
  self->referenceGlyphs(*glyphs);
}

//  void QSGRhiDistanceFieldGlyphCache::releaseGlyphs(const QSet<glyph_t>
//      &glyphs)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QSGRhiDistanceFieldGlyphCache13releaseGlyphsERK4QSetIjE(
    QSGRhiDistanceFieldGlyphCache *self,
    const QSet<glyph_t> *glyphs) {
  self->releaseGlyphs(*glyphs);
}

//  bool QSGRhiDistanceFieldGlyphCache::useTextureResizeWorkaround() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK29QSGRhiDistanceFieldGlyphCache26useTextureResizeWorkaroundEv(
    const QSGRhiDistanceFieldGlyphCache *self) {
  return self->useTextureResizeWorkaround();
}

//  bool QSGRhiDistanceFieldGlyphCache::createFullSizeTextures() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK29QSGRhiDistanceFieldGlyphCache22createFullSizeTexturesEv(
    const QSGRhiDistanceFieldGlyphCache *self) {
  return self->createFullSizeTextures();
}

//  bool QSGRhiDistanceFieldGlyphCache::isActive() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK29QSGRhiDistanceFieldGlyphCache8isActiveEv(
    const QSGRhiDistanceFieldGlyphCache *self) {
  return self->isActive();
}

//  int QSGRhiDistanceFieldGlyphCache::maxTextureSize() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK29QSGRhiDistanceFieldGlyphCache14maxTextureSizeEv(
    const QSGRhiDistanceFieldGlyphCache *self) {
  return self->maxTextureSize();
}

//  void QSGRhiDistanceFieldGlyphCache::setMaxTextureCount(int max)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QSGRhiDistanceFieldGlyphCache18setMaxTextureCountEi(
    QSGRhiDistanceFieldGlyphCache *self,
    int max) {
  self->setMaxTextureCount(max);
}

//  int QSGRhiDistanceFieldGlyphCache::maxTextureCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK29QSGRhiDistanceFieldGlyphCache15maxTextureCountEv(
    const QSGRhiDistanceFieldGlyphCache *self) {
  return self->maxTextureCount();
}

//  void QSGRhiDistanceFieldGlyphCache::commitResourceUpdates(QRhiResourceUpd
//      ateBatch *mergeInto)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QSGRhiDistanceFieldGlyphCache21commitResourceUpdatesEP23QRhiResourceUpdateBatch(
    QSGRhiDistanceFieldGlyphCache *self,
    QRhiResourceUpdateBatch *mergeInto) {
  self->commitResourceUpdates(mergeInto);
}

//  bool QSGRhiDistanceFieldGlyphCache::eightBitFormatIsAlphaSwizzled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK29QSGRhiDistanceFieldGlyphCache29eightBitFormatIsAlphaSwizzledEv(
    const QSGRhiDistanceFieldGlyphCache *self) {
  return self->eightBitFormatIsAlphaSwizzled();
}

//  bool QSGRhiDistanceFieldGlyphCache::screenSpaceDerivativesSupported()
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK29QSGRhiDistanceFieldGlyphCache31screenSpaceDerivativesSupportedEv(
    const QSGRhiDistanceFieldGlyphCache *self) {
  return self->screenSpaceDerivativesSupported();
}

//  bool QSGRhiDistanceFieldGlyphCache::loadPregeneratedCache(const QRawFont
//      &font)
extern "C" Q_DECL_EXPORT
bool ritual_ZN29QSGRhiDistanceFieldGlyphCache21loadPregeneratedCacheERK8QRawFont(
    QSGRhiDistanceFieldGlyphCache *self,
    const QRawFont *font) {
  return self->loadPregeneratedCache(*font);
}

//  void QSGRhiDistanceFieldGlyphCache::createTexture(TextureInfo *texInfo,
//      int width, int height, const void *pixels)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QSGRhiDistanceFieldGlyphCache13createTextureEPNS_11TextureInfoEiiPKv(
    QSGRhiDistanceFieldGlyphCache *self,
    QSGRhiDistanceFieldGlyphCache::TextureInfo *texInfo,
    int width,
    int height,
    const void *pixels) {
  self->createTexture(texInfo, width, height, pixels);
}

//  void QSGRhiDistanceFieldGlyphCache::createTexture(TextureInfo *texInfo,
//      int width, int height)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QSGRhiDistanceFieldGlyphCache13createTextureEPNS_11TextureInfoEii(
    QSGRhiDistanceFieldGlyphCache *self,
    QSGRhiDistanceFieldGlyphCache::TextureInfo *texInfo,
    int width,
    int height) {
  self->createTexture(texInfo, width, height);
}

//  void QSGRhiDistanceFieldGlyphCache::resizeTexture(TextureInfo *texInfo,
//      int width, int height)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QSGRhiDistanceFieldGlyphCache13resizeTextureEPNS_11TextureInfoEii(
    QSGRhiDistanceFieldGlyphCache *self,
    QSGRhiDistanceFieldGlyphCache::TextureInfo *texInfo,
    int width,
    int height) {
  self->resizeTexture(texInfo, width, height);
}

//  TextureInfo *QSGRhiDistanceFieldGlyphCache::textureInfo(int index)
extern "C" Q_DECL_EXPORT
QSGRhiDistanceFieldGlyphCache::TextureInfo *ritual_ZN29QSGRhiDistanceFieldGlyphCache11textureInfoEi(
    QSGRhiDistanceFieldGlyphCache *self,
    int index) {
  return self->textureInfo(index);
}

//  a Python function taken by a CuteQSGRhiDistanceFieldGlyphCache, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSGRhiDistanceFieldGlyphCache(
    QSGRhiDistanceFieldGlyphCache *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSGRhiDistanceFieldGlyphCache *>(self)->take(key, call);
}

//  bool QSGRhiDistanceFieldGlyphCache::isActive() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK29QSGRhiDistanceFieldGlyphCache8isActiveEv(
    const QSGRhiDistanceFieldGlyphCache *self) {
  return self->QSGRhiDistanceFieldGlyphCache::isActive();
}

//  bool QSGRhiDistanceFieldGlyphCache::eightBitFormatIsAlphaSwizzled() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK29QSGRhiDistanceFieldGlyphCache29eightBitFormatIsAlphaSwizzledEv(
    const QSGRhiDistanceFieldGlyphCache *self) {
  return self->QSGRhiDistanceFieldGlyphCache::eightBitFormatIsAlphaSwizzled();
}

//  bool QSGRhiDistanceFieldGlyphCache::screenSpaceDerivativesSupported()
//      const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK29QSGRhiDistanceFieldGlyphCache31screenSpaceDerivativesSupportedEv(
    const QSGRhiDistanceFieldGlyphCache *self) {
  return self->QSGRhiDistanceFieldGlyphCache::screenSpaceDerivativesSupported();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QSGDefaultRenderContext *
//      QSGRhiDistanceFieldGlyphCache::m_rc
extern "C" Q_DECL_EXPORT
QSGDefaultRenderContext *ritual_get_29QSGRhiDistanceFieldGlyphCache4m_rc(
    QSGRhiDistanceFieldGlyphCache *self) {
  return self->m_rc;
}

//  writes the data member QSGDefaultRenderContext *
//      QSGRhiDistanceFieldGlyphCache::m_rc
extern "C" Q_DECL_EXPORT
void ritual_set_29QSGRhiDistanceFieldGlyphCache4m_rc(
    QSGRhiDistanceFieldGlyphCache *self,
    QSGDefaultRenderContext *value) {
  self->m_rc = value;
}

//  reads the data member QRhi * QSGRhiDistanceFieldGlyphCache::m_rhi
extern "C" Q_DECL_EXPORT
QRhi *ritual_get_29QSGRhiDistanceFieldGlyphCache5m_rhi(
    QSGRhiDistanceFieldGlyphCache *self) {
  return self->m_rhi;
}

//  writes the data member QRhi * QSGRhiDistanceFieldGlyphCache::m_rhi
extern "C" Q_DECL_EXPORT
void ritual_set_29QSGRhiDistanceFieldGlyphCache5m_rhi(
    QSGRhiDistanceFieldGlyphCache *self,
    QRhi *value) {
  self->m_rhi = value;
}

//  reads the data member int QSGRhiDistanceFieldGlyphCache::m_maxTextureSize
extern "C" Q_DECL_EXPORT
int ritual_get_29QSGRhiDistanceFieldGlyphCache16m_maxTextureSize(
    QSGRhiDistanceFieldGlyphCache *self) {
  return self->m_maxTextureSize;
}

//  writes the data member int
//      QSGRhiDistanceFieldGlyphCache::m_maxTextureSize
extern "C" Q_DECL_EXPORT
void ritual_set_29QSGRhiDistanceFieldGlyphCache16m_maxTextureSize(
    QSGRhiDistanceFieldGlyphCache *self,
    int value) {
  self->m_maxTextureSize = value;
}

//  reads the data member int
//      QSGRhiDistanceFieldGlyphCache::m_maxTextureCount
extern "C" Q_DECL_EXPORT
int ritual_get_29QSGRhiDistanceFieldGlyphCache17m_maxTextureCount(
    QSGRhiDistanceFieldGlyphCache *self) {
  return self->m_maxTextureCount;
}

//  writes the data member int
//      QSGRhiDistanceFieldGlyphCache::m_maxTextureCount
extern "C" Q_DECL_EXPORT
void ritual_set_29QSGRhiDistanceFieldGlyphCache17m_maxTextureCount(
    QSGRhiDistanceFieldGlyphCache *self,
    int value) {
  self->m_maxTextureCount = value;
}

//  reads the data member QSGAreaAllocator *
//      QSGRhiDistanceFieldGlyphCache::m_areaAllocator
extern "C" Q_DECL_EXPORT
QSGAreaAllocator *ritual_get_29QSGRhiDistanceFieldGlyphCache15m_areaAllocator(
    QSGRhiDistanceFieldGlyphCache *self) {
  return self->m_areaAllocator;
}

//  writes the data member QSGAreaAllocator *
//      QSGRhiDistanceFieldGlyphCache::m_areaAllocator
extern "C" Q_DECL_EXPORT
void ritual_set_29QSGRhiDistanceFieldGlyphCache15m_areaAllocator(
    QSGRhiDistanceFieldGlyphCache *self,
    QSGAreaAllocator *value) {
  self->m_areaAllocator = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void QSGRhiDistanceFieldGlyphCache::requestGlyphs(const QSet<glyph_t>
//      &glyphs)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN29QSGRhiDistanceFieldGlyphCache13requestGlyphsERK4QSetIjE(
    QSGRhiDistanceFieldGlyphCache *self,
    const QSet<glyph_t> *glyphs) {
  self->QSGRhiDistanceFieldGlyphCache::requestGlyphs(*glyphs);
}

//  void QSGRhiDistanceFieldGlyphCache::referenceGlyphs(const QSet<glyph_t>
//      &glyphs)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN29QSGRhiDistanceFieldGlyphCache15referenceGlyphsERK4QSetIjE(
    QSGRhiDistanceFieldGlyphCache *self,
    const QSet<glyph_t> *glyphs) {
  self->QSGRhiDistanceFieldGlyphCache::referenceGlyphs(*glyphs);
}

//  void QSGRhiDistanceFieldGlyphCache::releaseGlyphs(const QSet<glyph_t>
//      &glyphs)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN29QSGRhiDistanceFieldGlyphCache13releaseGlyphsERK4QSetIjE(
    QSGRhiDistanceFieldGlyphCache *self,
    const QSet<glyph_t> *glyphs) {
  self->QSGRhiDistanceFieldGlyphCache::releaseGlyphs(*glyphs);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void QSGRhiDistanceFieldGlyphCache::storeGlyphs(const
//      QList<QDistanceField> &glyphs)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN29QSGRhiDistanceFieldGlyphCache11storeGlyphsERK5QListI14QDistanceFieldE(
    QSGRhiDistanceFieldGlyphCache *self,
    const QList<QDistanceField> *glyphs) {
  self->QSGRhiDistanceFieldGlyphCache::storeGlyphs(*glyphs);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtGui/rhi/qrhi.h>

//  reads the data member QList<TextureInfo>
//      QSGRhiDistanceFieldGlyphCache::m_textures
extern "C" Q_DECL_EXPORT
QList<QSGRhiDistanceFieldGlyphCache::TextureInfo> *ritual_get_29QSGRhiDistanceFieldGlyphCache10m_textures(
    QSGRhiDistanceFieldGlyphCache *self) {
  return &self->m_textures;
}

//  writes the data member QList<TextureInfo>
//      QSGRhiDistanceFieldGlyphCache::m_textures
extern "C" Q_DECL_EXPORT
void ritual_set_29QSGRhiDistanceFieldGlyphCache10m_textures(
    QSGRhiDistanceFieldGlyphCache *self,
    const QList<QSGRhiDistanceFieldGlyphCache::TextureInfo> *value) {
  self->m_textures = *value;
}

//  reads the data member QSet<glyph_t>
//      QSGRhiDistanceFieldGlyphCache::m_unusedGlyphs
extern "C" Q_DECL_EXPORT
QSet<unsigned int> *ritual_get_29QSGRhiDistanceFieldGlyphCache14m_unusedGlyphs(
    QSGRhiDistanceFieldGlyphCache *self) {
  return &self->m_unusedGlyphs;
}

//  writes the data member QSet<glyph_t>
//      QSGRhiDistanceFieldGlyphCache::m_unusedGlyphs
extern "C" Q_DECL_EXPORT
void ritual_set_29QSGRhiDistanceFieldGlyphCache14m_unusedGlyphs(
    QSGRhiDistanceFieldGlyphCache *self,
    const QSet<unsigned int> *value) {
  self->m_unusedGlyphs = *value;
}

//  reads the data member QSet<glyph_t>
//      QSGRhiDistanceFieldGlyphCache::m_referencedGlyphs
extern "C" Q_DECL_EXPORT
QSet<unsigned int> *ritual_get_29QSGRhiDistanceFieldGlyphCache18m_referencedGlyphs(
    QSGRhiDistanceFieldGlyphCache *self) {
  return &self->m_referencedGlyphs;
}

//  writes the data member QSet<glyph_t>
//      QSGRhiDistanceFieldGlyphCache::m_referencedGlyphs
extern "C" Q_DECL_EXPORT
void ritual_set_29QSGRhiDistanceFieldGlyphCache18m_referencedGlyphs(
    QSGRhiDistanceFieldGlyphCache *self,
    const QSet<unsigned int> *value) {
  self->m_referencedGlyphs = *value;
}

//  reads the data member QSet<QRhiTexture *>
//      QSGRhiDistanceFieldGlyphCache::m_pendingDispose
extern "C" Q_DECL_EXPORT
QSet<QRhiTexture *> *ritual_get_29QSGRhiDistanceFieldGlyphCache16m_pendingDispose(
    QSGRhiDistanceFieldGlyphCache *self) {
  return &self->m_pendingDispose;
}

//  writes the data member QSet<QRhiTexture *>
//      QSGRhiDistanceFieldGlyphCache::m_pendingDispose
extern "C" Q_DECL_EXPORT
void ritual_set_29QSGRhiDistanceFieldGlyphCache16m_pendingDispose(
    QSGRhiDistanceFieldGlyphCache *self,
    const QSet<QRhiTexture *> *value) {
  self->m_pendingDispose = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGRhiDistanceFieldGlyphCache, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGRhiDistanceFieldGlyphCache() {
  return new QMetaType(QMetaType::fromType<QSGRhiDistanceFieldGlyphCache>());
}
