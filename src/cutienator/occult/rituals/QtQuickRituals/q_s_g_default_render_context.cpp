//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgdefaultrendercontext_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgdefaultrendercontext_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtQuick/qquickgraphicsconfiguration.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgrenderer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qrawfont.h>
#include <QtGui/qimage.h>
#include <QtCore/qsize.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <QtCore/QSharedPointer>
#include <QtCore/QSize>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgdefaultrendercontext_p.h>
#include <QtQuick/private/qsgcurveglyphatlas_p.h>
#include <QtGui/QGuiApplication>
#include <QtQuick/private/qsgbatchrenderer_p.h>
#include <QtQuick/private/qsgrenderer_p.h>
#include <QtQuick/private/qsgrhiatlastexture_p.h>
#include <QtQuick/private/qsgrhidistancefieldglyphcache_p.h>
#include <QtQuick/private/qsgmaterialshader_p.h>
#include <QtQuick/private/qsgcompressedtexture_p.h>
#include <QtQuick/qsgrendererinterface.h>
#include <QtQuick/qquickgraphicsconfiguration.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quick/scenegraph/qsgdefaultrendercontext.cpp, line 404, as _ZN21QSGDepthStencilBufferD1Ev
inline QSGDepthStencilBuffer::~QSGDepthStencilBuffer()
{
    if (rc && ds) {
        const auto key = std::pair(ds->pixelSize(), ds->sampleCount());
        rc->m_depthStencilBuffers.remove(key);
    }
    delete ds;
}
//  -----------------------------------------------------------------------

//  A QSGDefaultRenderContext that Python can take functions over in. Every QSGDefaultRenderContext
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQSGDefaultRenderContextCall0)(const void *, int *);
typedef bool (*CuteQSGDefaultRenderContextCall1)(const void *, int *);
typedef void (*CuteQSGDefaultRenderContextCall2)(const void *, const QSGRenderContext::InitParams *, int *);
typedef void (*CuteQSGDefaultRenderContextCall3)(const void *, int *);
typedef void (*CuteQSGDefaultRenderContextCall4)(const void *, qreal, QRhiCommandBuffer *, const QQuickGraphicsConfiguration *, int *);
typedef void (*CuteQSGDefaultRenderContextCall5)(const void *, QSGRenderer *, const QSGRenderTarget *, void *, void *, void *, int *);
typedef void (*CuteQSGDefaultRenderContextCall6)(const void *, QSGRenderer *, int *);
typedef void (*CuteQSGDefaultRenderContextCall7)(const void *, QSGRenderer *, int *);
typedef void (*CuteQSGDefaultRenderContextCall8)(const void *, int *);
typedef void (*CuteQSGDefaultRenderContextCall9)(const void *, int *);
typedef void (*CuteQSGDefaultRenderContextCall10)(const void *, int *);
typedef void * (*CuteQSGDefaultRenderContextCall11)(const void *, const QRawFont *, int, int *);
typedef void * (*CuteQSGDefaultRenderContextCall12)(const void *, const QRawFont *, int *);
typedef void * (*CuteQSGDefaultRenderContextCall13)(const void *, const QImage *, uint, int *);
typedef void * (*CuteQSGDefaultRenderContextCall14)(const void *, int, int *);
typedef void * (*CuteQSGDefaultRenderContextCall15)(const void *, const QSGCompressedTextureFactory *, int *);
typedef void (*CuteQSGDefaultRenderContextCall16)(const void *, QSGMaterialShader *, int, int *);
typedef int (*CuteQSGDefaultRenderContextCall17)(const void *, int *);
typedef void (*CuteQSGDefaultRenderContextCall18)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQSGDefaultRenderContextCall19)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQSGDefaultRenderContextCall20)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSGDefaultRenderContextCall21)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSGDefaultRenderContextCall22)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSGDefaultRenderContextCall23)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSGDefaultRenderContextCall24)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSGDefaultRenderContextCall25)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQSGDefaultRenderContext : public QSGDefaultRenderContext {
public:
  using QSGDefaultRenderContext::QSGDefaultRenderContext;
  void *taken[26] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK16QSGRenderContext3rhiEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QSGRenderContext7isValidEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QSGRenderContext10initializeEPKNS_10InitParamsE")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QSGRenderContext10invalidateEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QSGRenderContext11prepareSyncEdP17QRhiCommandBufferRK27QQuickGraphicsConfiguration")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QSGRenderContext14beginNextFrameEP11QSGRendererRK15QSGRenderTargetPFvPvES7_S5_")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QSGRenderContext15renderNextFrameEP11QSGRenderer")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QSGRenderContext12endNextFrameEP11QSGRenderer")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QSGRenderContext10preprocessEv")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QSGRenderContext21invalidateGlyphCachesEv")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QSGRenderContext16flushGlyphCachesEv")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QSGRenderContext23distanceFieldGlyphCacheERK8QRawFonti")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QSGRenderContext15curveGlyphAtlasERK8QRawFont")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QSGRenderContext13createTextureERK6QImagej")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QSGRenderContext14createRendererEN20QSGRendererInterface10RenderModeE")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QSGRenderContext27compressedTextureForFactoryEPK27QSGCompressedTextureFactory")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN23QSGDefaultRenderContext19initializeRhiShaderEP17QSGMaterialShaderN7QShader7VariantE")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QSGRenderContext14maxTextureSizeEv")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QSGRenderContext7endSyncEv")) {
      taken[18] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[19] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[20] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[21] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[22] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[23] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[24] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[25] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  QRhi *QSGDefaultRenderContext::rhi() const
  QRhi *rhi() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQSGDefaultRenderContextCall0 cuteCall = reinterpret_cast<CuteQSGDefaultRenderContextCall0>(taken[0]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QRhi *>(cuteGiven);
    }
    return QSGDefaultRenderContext::rhi();
  }

  //  bool QSGDefaultRenderContext::isValid() const
  bool isValid() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQSGDefaultRenderContextCall1 cuteCall = reinterpret_cast<CuteQSGDefaultRenderContextCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSGDefaultRenderContext::isValid();
  }

  //  void QSGDefaultRenderContext::initialize(const
  //      QSGRenderContext::InitParams *params)
  void initialize(const QSGRenderContext::InitParams *params) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQSGDefaultRenderContextCall2 cuteCall = reinterpret_cast<CuteQSGDefaultRenderContextCall2>(taken[2]);
      cuteCall(this, params, &cuteHandled);
      if (cuteHandled) return;
    }
    QSGDefaultRenderContext::initialize(params);
  }

  //  void QSGDefaultRenderContext::invalidate()
  void invalidate() override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQSGDefaultRenderContextCall3 cuteCall = reinterpret_cast<CuteQSGDefaultRenderContextCall3>(taken[3]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QSGDefaultRenderContext::invalidate();
  }

  //  void QSGDefaultRenderContext::prepareSync(qreal devicePixelRatio,
  //      QRhiCommandBuffer *cb, const QQuickGraphicsConfiguration &config)
  void prepareSync(
      qreal devicePixelRatio,
      QRhiCommandBuffer *cb,
      const QQuickGraphicsConfiguration &config) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQSGDefaultRenderContextCall4 cuteCall = reinterpret_cast<CuteQSGDefaultRenderContextCall4>(taken[4]);
      cuteCall(this, devicePixelRatio, cb, &config, &cuteHandled);
      if (cuteHandled) return;
    }
    QSGDefaultRenderContext::prepareSync(devicePixelRatio, cb, config);
  }

  //  void QSGDefaultRenderContext::beginNextFrame(QSGRenderer *renderer,
  //      const QSGRenderTarget &renderTarget, RenderPassCallback
  //      mainPassRecordingStart, RenderPassCallback mainPassRecordingEnd,
  //      void *callbackUserData)
  void beginNextFrame(
      QSGRenderer *renderer,
      const QSGRenderTarget &renderTarget,
      QSGRenderContext::RenderPassCallback mainPassRecordingStart,
      QSGRenderContext::RenderPassCallback mainPassRecordingEnd,
      void *callbackUserData) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQSGDefaultRenderContextCall5 cuteCall = reinterpret_cast<CuteQSGDefaultRenderContextCall5>(taken[5]);
      cuteCall(this, renderer, &renderTarget, reinterpret_cast<void *>(mainPassRecordingStart), reinterpret_cast<void *>(mainPassRecordingEnd), callbackUserData, &cuteHandled);
      if (cuteHandled) return;
    }
    QSGDefaultRenderContext::beginNextFrame(renderer, renderTarget, mainPassRecordingStart, mainPassRecordingEnd, callbackUserData);
  }

  //  void QSGDefaultRenderContext::renderNextFrame(QSGRenderer *renderer)
  void renderNextFrame(QSGRenderer *renderer) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQSGDefaultRenderContextCall6 cuteCall = reinterpret_cast<CuteQSGDefaultRenderContextCall6>(taken[6]);
      cuteCall(this, renderer, &cuteHandled);
      if (cuteHandled) return;
    }
    QSGDefaultRenderContext::renderNextFrame(renderer);
  }

  //  void QSGDefaultRenderContext::endNextFrame(QSGRenderer *renderer)
  void endNextFrame(QSGRenderer *renderer) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQSGDefaultRenderContextCall7 cuteCall = reinterpret_cast<CuteQSGDefaultRenderContextCall7>(taken[7]);
      cuteCall(this, renderer, &cuteHandled);
      if (cuteHandled) return;
    }
    QSGDefaultRenderContext::endNextFrame(renderer);
  }

  //  void QSGDefaultRenderContext::preprocess()
  void preprocess() override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQSGDefaultRenderContextCall8 cuteCall = reinterpret_cast<CuteQSGDefaultRenderContextCall8>(taken[8]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QSGDefaultRenderContext::preprocess();
  }

  //  void QSGDefaultRenderContext::invalidateGlyphCaches()
  void invalidateGlyphCaches() override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQSGDefaultRenderContextCall9 cuteCall = reinterpret_cast<CuteQSGDefaultRenderContextCall9>(taken[9]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QSGDefaultRenderContext::invalidateGlyphCaches();
  }

  //  void QSGDefaultRenderContext::flushGlyphCaches()
  void flushGlyphCaches() override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQSGDefaultRenderContextCall10 cuteCall = reinterpret_cast<CuteQSGDefaultRenderContextCall10>(taken[10]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QSGDefaultRenderContext::flushGlyphCaches();
  }

  //  QSGDistanceFieldGlyphCache
  //      *QSGDefaultRenderContext::distanceFieldGlyphCache(const QRawFont
  //      &font, int renderTypeQuality)
  QSGDistanceFieldGlyphCache *distanceFieldGlyphCache(
      const QRawFont &font,
      int renderTypeQuality) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQSGDefaultRenderContextCall11 cuteCall = reinterpret_cast<CuteQSGDefaultRenderContextCall11>(taken[11]);
      void * cuteGiven = cuteCall(this, &font, renderTypeQuality, &cuteHandled);
      if (cuteHandled) return static_cast<QSGDistanceFieldGlyphCache *>(cuteGiven);
    }
    return QSGDefaultRenderContext::distanceFieldGlyphCache(font, renderTypeQuality);
  }

  //  QSGCurveGlyphAtlas *QSGDefaultRenderContext::curveGlyphAtlas(const
  //      QRawFont &font)
  QSGCurveGlyphAtlas *curveGlyphAtlas(const QRawFont &font) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQSGDefaultRenderContextCall12 cuteCall = reinterpret_cast<CuteQSGDefaultRenderContextCall12>(taken[12]);
      void * cuteGiven = cuteCall(this, &font, &cuteHandled);
      if (cuteHandled) return static_cast<QSGCurveGlyphAtlas *>(cuteGiven);
    }
    return QSGDefaultRenderContext::curveGlyphAtlas(font);
  }

  //  QSGTexture *QSGDefaultRenderContext::createTexture(const QImage
  //      &image, uint flags) const
  QSGTexture *createTexture(const QImage &image, uint flags) const override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQSGDefaultRenderContextCall13 cuteCall = reinterpret_cast<CuteQSGDefaultRenderContextCall13>(taken[13]);
      void * cuteGiven = cuteCall(this, &image, flags, &cuteHandled);
      if (cuteHandled) return static_cast<QSGTexture *>(cuteGiven);
    }
    return QSGDefaultRenderContext::createTexture(image, flags);
  }

  //  QSGRenderer *QSGDefaultRenderContext::createRenderer(QSGRendererInter
  //      face::RenderMode renderMode)
  QSGRenderer *createRenderer(
      QSGRendererInterface::RenderMode renderMode) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQSGDefaultRenderContextCall14 cuteCall = reinterpret_cast<CuteQSGDefaultRenderContextCall14>(taken[14]);
      void * cuteGiven = cuteCall(this, static_cast<int>(renderMode), &cuteHandled);
      if (cuteHandled) return static_cast<QSGRenderer *>(cuteGiven);
    }
    return QSGDefaultRenderContext::createRenderer(renderMode);
  }

  //  QSGTexture
  //      *QSGDefaultRenderContext::compressedTextureForFactory(const
  //      QSGCompressedTextureFactory *factory) const
  QSGTexture *compressedTextureForFactory(
      const QSGCompressedTextureFactory *factory) const override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQSGDefaultRenderContextCall15 cuteCall = reinterpret_cast<CuteQSGDefaultRenderContextCall15>(taken[15]);
      void * cuteGiven = cuteCall(this, factory, &cuteHandled);
      if (cuteHandled) return static_cast<QSGTexture *>(cuteGiven);
    }
    return QSGDefaultRenderContext::compressedTextureForFactory(factory);
  }

  //  void QSGDefaultRenderContext::initializeRhiShader(QSGMaterialShader
  //      *shader, QShader::Variant shaderVariant)
  void initializeRhiShader(
      QSGMaterialShader *shader,
      QShader::Variant shaderVariant) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQSGDefaultRenderContextCall16 cuteCall = reinterpret_cast<CuteQSGDefaultRenderContextCall16>(taken[16]);
      cuteCall(this, shader, static_cast<int>(shaderVariant), &cuteHandled);
      if (cuteHandled) return;
    }
    QSGDefaultRenderContext::initializeRhiShader(shader, shaderVariant);
  }

  //  int QSGDefaultRenderContext::maxTextureSize() const
  int maxTextureSize() const override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQSGDefaultRenderContextCall17 cuteCall = reinterpret_cast<CuteQSGDefaultRenderContextCall17>(taken[17]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSGDefaultRenderContext::maxTextureSize();
  }

  //  void QSGRenderContext::endSync()
  void endSync() override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQSGDefaultRenderContextCall18 cuteCall = reinterpret_cast<CuteQSGDefaultRenderContextCall18>(taken[18]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QSGRenderContext::endSync();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQSGDefaultRenderContextCall19 cuteCall = reinterpret_cast<CuteQSGDefaultRenderContextCall19>(taken[19]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQSGDefaultRenderContextCall20 cuteCall = reinterpret_cast<CuteQSGDefaultRenderContextCall20>(taken[20]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQSGDefaultRenderContextCall21 cuteCall = reinterpret_cast<CuteQSGDefaultRenderContextCall21>(taken[21]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQSGDefaultRenderContextCall22 cuteCall = reinterpret_cast<CuteQSGDefaultRenderContextCall22>(taken[22]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQSGDefaultRenderContextCall23 cuteCall = reinterpret_cast<CuteQSGDefaultRenderContextCall23>(taken[23]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQSGDefaultRenderContextCall24 cuteCall = reinterpret_cast<CuteQSGDefaultRenderContextCall24>(taken[24]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQSGDefaultRenderContextCall25 cuteCall = reinterpret_cast<CuteQSGDefaultRenderContextCall25>(taken[25]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::disconnectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  The extra method list of the class of Python this object is
  //  of: one for each class, made by ritual_cute_class_meta and
  //  handed over by ritual_cute_set_class_meta, with the function
  //  running its methods (cuteMetaInvoke of cute_slot_object). Qt
  //  asks 'metaObject()' for the list, as of every class moc
  //  wrote.
  const QMetaObject *cuteClassMeta = nullptr;
  int (*cuteMetaInvoke)(QObject *, const QMetaObject *, int,
                        void **) = nullptr;

  const QMetaObject *metaObject() const override {
    return cuteClassMeta ? cuteClassMeta : QSGDefaultRenderContext::metaObject();
  }

  //  Takes the extra method list (the index -0x43757465 is 'Cute'
  //  in ASCII) and its function, and hands that function each
  //  call of a method of the list by its number, with the list
  //  the method is in and its place there; every other call goes
  //  to Qt. The lists of the classes of Python a class is built
  //  on come before its own, as moc chains them. A list Python
  //  made has no 'static_metacall', where every one moc wrote has
  //  one: so no 'staticMetaObject' is named, which Qt does not
  //  offer for every class.
  int qt_metacall(QMetaObject::Call cuteKind, int cuteIndex,
                  void **cuteArguments) override {
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757465) {
      cuteClassMeta =
          static_cast<const QMetaObject *>(cuteArguments[0]);
      cuteMetaInvoke = reinterpret_cast<int (*)(
          QObject *, const QMetaObject *, int, void **)>(
          cuteArguments[1]);
      return 1;
    }
    if (cuteKind == QMetaObject::InvokeMetaMethod
        && cuteClassMeta && cuteMetaInvoke) {
      const QMetaObject *cuteOwner = cuteClassMeta;
      while (cuteOwner && cuteIndex < cuteOwner->methodOffset())
        cuteOwner = cuteOwner->superClass();
      if (cuteOwner && !cuteOwner->d.static_metacall)
        return cuteMetaInvoke(this, cuteOwner,
                              cuteIndex
                              - cuteOwner->methodOffset(),
                              cuteArguments);
    }
    return QSGDefaultRenderContext::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QSGDefaultRenderContext::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK23QSGDefaultRenderContext10metaObjectEv(
    const QSGDefaultRenderContext *self) {
  return self->metaObject();
}

//  void *QSGDefaultRenderContext::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN23QSGDefaultRenderContext11qt_metacastEPKc(
    QSGDefaultRenderContext *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QSGDefaultRenderContext::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN23QSGDefaultRenderContext11qt_metacallEN11QMetaObject4CallEiPPv(
    QSGDefaultRenderContext *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QSGDefaultRenderContext::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN23QSGDefaultRenderContext2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QSGDefaultRenderContext::tr(s, c, n));
}

//  QSGDefaultRenderContext::QSGDefaultRenderContext(QSGContext *context)
extern "C" Q_DECL_EXPORT
QSGDefaultRenderContext *ritual_ZN23QSGDefaultRenderContextC1EP10QSGContext(
    QSGContext *context) {
  return new CuteQSGDefaultRenderContext(context);
}

//  QRhi *QSGDefaultRenderContext::rhi() const
extern "C" Q_DECL_EXPORT
QRhi *ritual_ZNK23QSGDefaultRenderContext3rhiEv(
    const QSGDefaultRenderContext *self) {
  return self->rhi();
}

//  bool QSGDefaultRenderContext::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK23QSGDefaultRenderContext7isValidEv(
    const QSGDefaultRenderContext *self) {
  return self->isValid();
}

//  void QSGDefaultRenderContext::initialize(const
//      QSGRenderContext::InitParams *params)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QSGDefaultRenderContext10initializeEPKN16QSGRenderContext10InitParamsE(
    QSGDefaultRenderContext *self,
    const QSGRenderContext::InitParams *params) {
  self->initialize(params);
}

//  void QSGDefaultRenderContext::invalidate()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QSGDefaultRenderContext10invalidateEv(
    QSGDefaultRenderContext *self) {
  self->invalidate();
}

//  void QSGDefaultRenderContext::prepareSync(qreal devicePixelRatio,
//      QRhiCommandBuffer *cb, const QQuickGraphicsConfiguration &config)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QSGDefaultRenderContext11prepareSyncEdP17QRhiCommandBufferRK27QQuickGraphicsConfiguration(
    QSGDefaultRenderContext *self,
    qreal devicePixelRatio,
    QRhiCommandBuffer *cb,
    const QQuickGraphicsConfiguration *config) {
  self->prepareSync(devicePixelRatio, cb, *config);
}

//  void QSGDefaultRenderContext::beginNextFrame(QSGRenderer *renderer, const
//      QSGRenderTarget &renderTarget, RenderPassCallback
//      mainPassRecordingStart, RenderPassCallback mainPassRecordingEnd, void
//      *callbackUserData)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QSGDefaultRenderContext14beginNextFrameEP11QSGRendererRK15QSGRenderTargetPFvPvES7_S5_(
    QSGDefaultRenderContext *self,
    QSGRenderer *renderer,
    const QSGRenderTarget *renderTarget,
    void *mainPassRecordingStart,
    void *mainPassRecordingEnd,
    void *callbackUserData) {
  self->beginNextFrame(
      renderer,
      *renderTarget,
      reinterpret_cast<QSGRenderContext::RenderPassCallback>(mainPassRecordingStart),
      reinterpret_cast<QSGRenderContext::RenderPassCallback>(mainPassRecordingEnd),
      callbackUserData);
}

//  void QSGDefaultRenderContext::renderNextFrame(QSGRenderer *renderer)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QSGDefaultRenderContext15renderNextFrameEP11QSGRenderer(
    QSGDefaultRenderContext *self,
    QSGRenderer *renderer) {
  self->renderNextFrame(renderer);
}

//  void QSGDefaultRenderContext::endNextFrame(QSGRenderer *renderer)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QSGDefaultRenderContext12endNextFrameEP11QSGRenderer(
    QSGDefaultRenderContext *self,
    QSGRenderer *renderer) {
  self->endNextFrame(renderer);
}

//  void QSGDefaultRenderContext::preprocess()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QSGDefaultRenderContext10preprocessEv(
    QSGDefaultRenderContext *self) {
  self->preprocess();
}

//  void QSGDefaultRenderContext::invalidateGlyphCaches()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QSGDefaultRenderContext21invalidateGlyphCachesEv(
    QSGDefaultRenderContext *self) {
  self->invalidateGlyphCaches();
}

//  void QSGDefaultRenderContext::flushGlyphCaches()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QSGDefaultRenderContext16flushGlyphCachesEv(
    QSGDefaultRenderContext *self) {
  self->flushGlyphCaches();
}

//  QSGDistanceFieldGlyphCache
//      *QSGDefaultRenderContext::distanceFieldGlyphCache(const QRawFont
//      &font, int renderTypeQuality)
extern "C" Q_DECL_EXPORT
QSGDistanceFieldGlyphCache *ritual_ZN23QSGDefaultRenderContext23distanceFieldGlyphCacheERK8QRawFonti(
    QSGDefaultRenderContext *self,
    const QRawFont *font,
    int renderTypeQuality) {
  return self->distanceFieldGlyphCache(*font, renderTypeQuality);
}

//  QSGCurveGlyphAtlas *QSGDefaultRenderContext::curveGlyphAtlas(const
//      QRawFont &font)
extern "C" Q_DECL_EXPORT
QSGCurveGlyphAtlas *ritual_ZN23QSGDefaultRenderContext15curveGlyphAtlasERK8QRawFont(
    QSGDefaultRenderContext *self,
    const QRawFont *font) {
  return self->curveGlyphAtlas(*font);
}

//  QSGTexture *QSGDefaultRenderContext::createTexture(const QImage &image,
//      uint flags) const
extern "C" Q_DECL_EXPORT
QSGTexture *ritual_ZNK23QSGDefaultRenderContext13createTextureERK6QImagej(
    const QSGDefaultRenderContext *self,
    const QImage *image,
    uint flags) {
  return self->createTexture(*image, flags);
}

//  QSGRenderer
//      *QSGDefaultRenderContext::createRenderer(QSGRendererInterface::Render
//      Mode renderMode)
extern "C" Q_DECL_EXPORT
QSGRenderer *ritual_ZN23QSGDefaultRenderContext14createRendererEN20QSGRendererInterface10RenderModeE(
    QSGDefaultRenderContext *self,
    QSGRendererInterface::RenderMode renderMode) {
  return self->createRenderer(renderMode);
}

//  QSGTexture *QSGDefaultRenderContext::compressedTextureForFactory(const
//      QSGCompressedTextureFactory *factory) const
extern "C" Q_DECL_EXPORT
QSGTexture *ritual_ZNK23QSGDefaultRenderContext27compressedTextureForFactoryEPK27QSGCompressedTextureFactory(
    const QSGDefaultRenderContext *self,
    const QSGCompressedTextureFactory *factory) {
  return self->compressedTextureForFactory(factory);
}

//  void QSGDefaultRenderContext::initializeRhiShader(QSGMaterialShader
//      *shader, QShader::Variant shaderVariant)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QSGDefaultRenderContext19initializeRhiShaderEP17QSGMaterialShaderN7QShader7VariantE(
    QSGDefaultRenderContext *self,
    QSGMaterialShader *shader,
    QShader::Variant shaderVariant) {
  self->initializeRhiShader(shader, shaderVariant);
}

//  int QSGDefaultRenderContext::maxTextureSize() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK23QSGDefaultRenderContext14maxTextureSizeEv(
    const QSGDefaultRenderContext *self) {
  return self->maxTextureSize();
}

//  bool QSGDefaultRenderContext::useDepthBufferFor2D() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK23QSGDefaultRenderContext19useDepthBufferFor2DEv(
    const QSGDefaultRenderContext *self) {
  return self->useDepthBufferFor2D();
}

//  int QSGDefaultRenderContext::msaaSampleCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK23QSGDefaultRenderContext15msaaSampleCountEv(
    const QSGDefaultRenderContext *self) {
  return self->msaaSampleCount();
}

//  QRhiCommandBuffer *QSGDefaultRenderContext::currentFrameCommandBuffer()
//      const
extern "C" Q_DECL_EXPORT
QRhiCommandBuffer *ritual_ZNK23QSGDefaultRenderContext25currentFrameCommandBufferEv(
    const QSGDefaultRenderContext *self) {
  return self->currentFrameCommandBuffer();
}

//  QRhiRenderPassDescriptor
//      *QSGDefaultRenderContext::currentFrameRenderPass() const
extern "C" Q_DECL_EXPORT
QRhiRenderPassDescriptor *ritual_ZNK23QSGDefaultRenderContext22currentFrameRenderPassEv(
    const QSGDefaultRenderContext *self) {
  return self->currentFrameRenderPass();
}

//  qreal QSGDefaultRenderContext::currentDevicePixelRatio() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK23QSGDefaultRenderContext23currentDevicePixelRatioEv(
    const QSGDefaultRenderContext *self) {
  return self->currentDevicePixelRatio();
}

//  QRhiResourceUpdateBatch
//      *QSGDefaultRenderContext::maybeGlyphCacheResourceUpdates()
extern "C" Q_DECL_EXPORT
QRhiResourceUpdateBatch *ritual_ZN23QSGDefaultRenderContext30maybeGlyphCacheResourceUpdatesEv(
    QSGDefaultRenderContext *self) {
  return self->maybeGlyphCacheResourceUpdates();
}

//  QRhiResourceUpdateBatch
//      *QSGDefaultRenderContext::glyphCacheResourceUpdates()
extern "C" Q_DECL_EXPORT
QRhiResourceUpdateBatch *ritual_ZN23QSGDefaultRenderContext25glyphCacheResourceUpdatesEv(
    QSGDefaultRenderContext *self) {
  return self->glyphCacheResourceUpdates();
}

//  void
//      QSGDefaultRenderContext::deferredReleaseGlyphCacheTexture(QRhiTexture
//      *texture)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QSGDefaultRenderContext32deferredReleaseGlyphCacheTextureEP11QRhiTexture(
    QSGDefaultRenderContext *self,
    QRhiTexture *texture) {
  self->deferredReleaseGlyphCacheTexture(texture);
}

//  void QSGDefaultRenderContext::resetGlyphCacheResources()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QSGDefaultRenderContext24resetGlyphCacheResourcesEv(
    QSGDefaultRenderContext *self) {
  self->resetGlyphCacheResources();
}

//  QSharedPointer<QSGDepthStencilBuffer>
//      QSGDefaultRenderContext::getDepthStencilBuffer(const QSize &size, int
//      sampleCount)
extern "C" Q_DECL_EXPORT
QSharedPointer<QSGDepthStencilBuffer> *ritual_ZN23QSGDefaultRenderContext21getDepthStencilBufferERK5QSizei(
    QSGDefaultRenderContext *self,
    const QSize *size,
    int sampleCount) {
  return new QSharedPointer<QSGDepthStencilBuffer>(
      self->getDepthStencilBuffer(
          *size,
          sampleCount));
}

//  void QSGDefaultRenderContext::addDepthStencilBuffer(const
//      QSharedPointer<QSGDepthStencilBuffer> &ds)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QSGDefaultRenderContext21addDepthStencilBufferERK14QSharedPointerI21QSGDepthStencilBufferE(
    QSGDefaultRenderContext *self,
    const QSharedPointer<QSGDepthStencilBuffer> *ds) {
  self->addDepthStencilBuffer(*ds);
}

//  a Python function taken by a CuteQSGDefaultRenderContext, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSGDefaultRenderContext(
    QSGDefaultRenderContext *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSGDefaultRenderContext *>(self)->take(key, call);
}

//  the method list moc wrote for QSGDefaultRenderContext, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QSGDefaultRenderContext() {
  return &QSGDefaultRenderContext::staticMetaObject;
}

//  QRhi *QSGDefaultRenderContext::rhi() const
extern "C" Q_DECL_EXPORT
QRhi *ritual_own_ZNK23QSGDefaultRenderContext3rhiEv(
    const QSGDefaultRenderContext *self) {
  return self->QSGDefaultRenderContext::rhi();
}

//  bool QSGDefaultRenderContext::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK23QSGDefaultRenderContext7isValidEv(
    const QSGDefaultRenderContext *self) {
  return self->QSGDefaultRenderContext::isValid();
}

//  void QSGDefaultRenderContext::initialize(const
//      QSGRenderContext::InitParams *params)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN23QSGDefaultRenderContext10initializeEPKN16QSGRenderContext10InitParamsE(
    QSGDefaultRenderContext *self,
    const QSGRenderContext::InitParams *params) {
  self->QSGDefaultRenderContext::initialize(params);
}

//  void QSGDefaultRenderContext::invalidate()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN23QSGDefaultRenderContext10invalidateEv(
    QSGDefaultRenderContext *self) {
  self->QSGDefaultRenderContext::invalidate();
}

//  void QSGDefaultRenderContext::prepareSync(qreal devicePixelRatio,
//      QRhiCommandBuffer *cb, const QQuickGraphicsConfiguration &config)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN23QSGDefaultRenderContext11prepareSyncEdP17QRhiCommandBufferRK27QQuickGraphicsConfiguration(
    QSGDefaultRenderContext *self,
    qreal devicePixelRatio,
    QRhiCommandBuffer *cb,
    const QQuickGraphicsConfiguration *config) {
  self->QSGDefaultRenderContext::prepareSync(devicePixelRatio, cb, *config);
}

//  void QSGDefaultRenderContext::renderNextFrame(QSGRenderer *renderer)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN23QSGDefaultRenderContext15renderNextFrameEP11QSGRenderer(
    QSGDefaultRenderContext *self,
    QSGRenderer *renderer) {
  self->QSGDefaultRenderContext::renderNextFrame(renderer);
}

//  void QSGDefaultRenderContext::endNextFrame(QSGRenderer *renderer)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN23QSGDefaultRenderContext12endNextFrameEP11QSGRenderer(
    QSGDefaultRenderContext *self,
    QSGRenderer *renderer) {
  self->QSGDefaultRenderContext::endNextFrame(renderer);
}

//  void QSGDefaultRenderContext::preprocess()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN23QSGDefaultRenderContext10preprocessEv(
    QSGDefaultRenderContext *self) {
  self->QSGDefaultRenderContext::preprocess();
}

//  void QSGDefaultRenderContext::invalidateGlyphCaches()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN23QSGDefaultRenderContext21invalidateGlyphCachesEv(
    QSGDefaultRenderContext *self) {
  self->QSGDefaultRenderContext::invalidateGlyphCaches();
}

//  void QSGDefaultRenderContext::flushGlyphCaches()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN23QSGDefaultRenderContext16flushGlyphCachesEv(
    QSGDefaultRenderContext *self) {
  self->QSGDefaultRenderContext::flushGlyphCaches();
}

//  QSGDistanceFieldGlyphCache
//      *QSGDefaultRenderContext::distanceFieldGlyphCache(const QRawFont
//      &font, int renderTypeQuality)
extern "C" Q_DECL_EXPORT
QSGDistanceFieldGlyphCache *ritual_own_ZN23QSGDefaultRenderContext23distanceFieldGlyphCacheERK8QRawFonti(
    QSGDefaultRenderContext *self,
    const QRawFont *font,
    int renderTypeQuality) {
  return self->QSGDefaultRenderContext::distanceFieldGlyphCache(
      *font,
      renderTypeQuality);
}

//  QSGCurveGlyphAtlas *QSGDefaultRenderContext::curveGlyphAtlas(const
//      QRawFont &font)
extern "C" Q_DECL_EXPORT
QSGCurveGlyphAtlas *ritual_own_ZN23QSGDefaultRenderContext15curveGlyphAtlasERK8QRawFont(
    QSGDefaultRenderContext *self,
    const QRawFont *font) {
  return self->QSGDefaultRenderContext::curveGlyphAtlas(*font);
}

//  QSGTexture *QSGDefaultRenderContext::createTexture(const QImage &image,
//      uint flags) const
extern "C" Q_DECL_EXPORT
QSGTexture *ritual_own_ZNK23QSGDefaultRenderContext13createTextureERK6QImagej(
    const QSGDefaultRenderContext *self,
    const QImage *image,
    uint flags) {
  return self->QSGDefaultRenderContext::createTexture(*image, flags);
}

//  QSGRenderer
//      *QSGDefaultRenderContext::createRenderer(QSGRendererInterface::Render
//      Mode renderMode)
extern "C" Q_DECL_EXPORT
QSGRenderer *ritual_own_ZN23QSGDefaultRenderContext14createRendererEN20QSGRendererInterface10RenderModeE(
    QSGDefaultRenderContext *self,
    QSGRendererInterface::RenderMode renderMode) {
  return self->QSGDefaultRenderContext::createRenderer(renderMode);
}

//  QSGTexture *QSGDefaultRenderContext::compressedTextureForFactory(const
//      QSGCompressedTextureFactory *factory) const
extern "C" Q_DECL_EXPORT
QSGTexture *ritual_own_ZNK23QSGDefaultRenderContext27compressedTextureForFactoryEPK27QSGCompressedTextureFactory(
    const QSGDefaultRenderContext *self,
    const QSGCompressedTextureFactory *factory) {
  return self->QSGDefaultRenderContext::compressedTextureForFactory(factory);
}

//  void QSGDefaultRenderContext::initializeRhiShader(QSGMaterialShader
//      *shader, QShader::Variant shaderVariant)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN23QSGDefaultRenderContext19initializeRhiShaderEP17QSGMaterialShaderN7QShader7VariantE(
    QSGDefaultRenderContext *self,
    QSGMaterialShader *shader,
    QShader::Variant shaderVariant) {
  self->QSGDefaultRenderContext::initializeRhiShader(shader, shaderVariant);
}

//  int QSGDefaultRenderContext::maxTextureSize() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK23QSGDefaultRenderContext14maxTextureSizeEv(
    const QSGDefaultRenderContext *self) {
  return self->QSGDefaultRenderContext::maxTextureSize();
}

//  a QSharedPointer<QSGDepthStencilBuffer> a ritual of
//      QSGDefaultRenderContext gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QSGDefaultRenderContext__QSharedPointer_QSGDepthStencilBuffer(
    QSharedPointer<QSGDepthStencilBuffer> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member InitParams QSGDefaultRenderContext::m_initParams
extern "C" Q_DECL_EXPORT
QSGDefaultRenderContext::InitParams *ritual_get_23QSGDefaultRenderContext12m_initParams(
    QSGDefaultRenderContext *self) {
  return &self->m_initParams;
}

//  writes the data member InitParams QSGDefaultRenderContext::m_initParams
extern "C" Q_DECL_EXPORT
void ritual_set_23QSGDefaultRenderContext12m_initParams(
    QSGDefaultRenderContext *self,
    const QSGDefaultRenderContext::InitParams *value) {
  self->m_initParams = *value;
}

//  reads the data member QRhi * QSGDefaultRenderContext::m_rhi
extern "C" Q_DECL_EXPORT
QRhi *ritual_get_23QSGDefaultRenderContext5m_rhi(
    QSGDefaultRenderContext *self) {
  return self->m_rhi;
}

//  writes the data member QRhi * QSGDefaultRenderContext::m_rhi
extern "C" Q_DECL_EXPORT
void ritual_set_23QSGDefaultRenderContext5m_rhi(
    QSGDefaultRenderContext *self,
    QRhi *value) {
  self->m_rhi = value;
}

//  reads the data member int QSGDefaultRenderContext::m_maxTextureSize
extern "C" Q_DECL_EXPORT
int ritual_get_23QSGDefaultRenderContext16m_maxTextureSize(
    QSGDefaultRenderContext *self) {
  return self->m_maxTextureSize;
}

//  writes the data member int QSGDefaultRenderContext::m_maxTextureSize
extern "C" Q_DECL_EXPORT
void ritual_set_23QSGDefaultRenderContext16m_maxTextureSize(
    QSGDefaultRenderContext *self,
    int value) {
  self->m_maxTextureSize = value;
}

//  reads the data member QSGRhiAtlasTexture::Manager *
//      QSGDefaultRenderContext::m_rhiAtlasManager
extern "C" Q_DECL_EXPORT
QSGRhiAtlasTexture::Manager *ritual_get_23QSGDefaultRenderContext17m_rhiAtlasManager(
    QSGDefaultRenderContext *self) {
  return self->m_rhiAtlasManager;
}

//  writes the data member QSGRhiAtlasTexture::Manager *
//      QSGDefaultRenderContext::m_rhiAtlasManager
extern "C" Q_DECL_EXPORT
void ritual_set_23QSGDefaultRenderContext17m_rhiAtlasManager(
    QSGDefaultRenderContext *self,
    QSGRhiAtlasTexture::Manager *value) {
  self->m_rhiAtlasManager = value;
}

//  reads the data member QRhiCommandBuffer *
//      QSGDefaultRenderContext::m_currentFrameCommandBuffer
extern "C" Q_DECL_EXPORT
QRhiCommandBuffer *ritual_get_23QSGDefaultRenderContext27m_currentFrameCommandBuffer(
    QSGDefaultRenderContext *self) {
  return self->m_currentFrameCommandBuffer;
}

//  writes the data member QRhiCommandBuffer *
//      QSGDefaultRenderContext::m_currentFrameCommandBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_23QSGDefaultRenderContext27m_currentFrameCommandBuffer(
    QSGDefaultRenderContext *self,
    QRhiCommandBuffer *value) {
  self->m_currentFrameCommandBuffer = value;
}

//  reads the data member QRhiRenderPassDescriptor *
//      QSGDefaultRenderContext::m_currentFrameRenderPass
extern "C" Q_DECL_EXPORT
QRhiRenderPassDescriptor *ritual_get_23QSGDefaultRenderContext24m_currentFrameRenderPass(
    QSGDefaultRenderContext *self) {
  return self->m_currentFrameRenderPass;
}

//  writes the data member QRhiRenderPassDescriptor *
//      QSGDefaultRenderContext::m_currentFrameRenderPass
extern "C" Q_DECL_EXPORT
void ritual_set_23QSGDefaultRenderContext24m_currentFrameRenderPass(
    QSGDefaultRenderContext *self,
    QRhiRenderPassDescriptor *value) {
  self->m_currentFrameRenderPass = value;
}

//  reads the data member qreal
//      QSGDefaultRenderContext::m_currentDevicePixelRatio
extern "C" Q_DECL_EXPORT
qreal ritual_get_23QSGDefaultRenderContext25m_currentDevicePixelRatio(
    QSGDefaultRenderContext *self) {
  return self->m_currentDevicePixelRatio;
}

//  writes the data member qreal
//      QSGDefaultRenderContext::m_currentDevicePixelRatio
extern "C" Q_DECL_EXPORT
void ritual_set_23QSGDefaultRenderContext25m_currentDevicePixelRatio(
    QSGDefaultRenderContext *self,
    qreal value) {
  self->m_currentDevicePixelRatio = value;
}

//  reads the data member bool QSGDefaultRenderContext::m_useDepthBufferFor2D
extern "C" Q_DECL_EXPORT
bool ritual_get_23QSGDefaultRenderContext21m_useDepthBufferFor2D(
    QSGDefaultRenderContext *self) {
  return self->m_useDepthBufferFor2D;
}

//  writes the data member bool
//      QSGDefaultRenderContext::m_useDepthBufferFor2D
extern "C" Q_DECL_EXPORT
void ritual_set_23QSGDefaultRenderContext21m_useDepthBufferFor2D(
    QSGDefaultRenderContext *self,
    bool value) {
  self->m_useDepthBufferFor2D = value;
}

//  reads the data member QRhiResourceUpdateBatch *
//      QSGDefaultRenderContext::m_glyphCacheResourceUpdates
extern "C" Q_DECL_EXPORT
QRhiResourceUpdateBatch *ritual_get_23QSGDefaultRenderContext27m_glyphCacheResourceUpdates(
    QSGDefaultRenderContext *self) {
  return self->m_glyphCacheResourceUpdates;
}

//  writes the data member QRhiResourceUpdateBatch *
//      QSGDefaultRenderContext::m_glyphCacheResourceUpdates
extern "C" Q_DECL_EXPORT
void ritual_set_23QSGDefaultRenderContext27m_glyphCacheResourceUpdates(
    QSGDefaultRenderContext *self,
    QRhiResourceUpdateBatch *value) {
  self->m_glyphCacheResourceUpdates = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtGui/QtGui>
#include <QtGui/rhi/qrhi.h>
#include <QtQuick/private/qsgcontext_p.h>
#include <QtQuick/private/qsgcurveglyphatlas_p.h>
#include <QtCore/qlist.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  reads the data member QSet<QRhiTexture *>
//      QSGDefaultRenderContext::m_pendingGlyphCacheTextures
extern "C" Q_DECL_EXPORT
QSet<QRhiTexture *> *ritual_get_23QSGDefaultRenderContext27m_pendingGlyphCacheTextures(
    QSGDefaultRenderContext *self) {
  return &self->m_pendingGlyphCacheTextures;
}

//  writes the data member QSet<QRhiTexture *>
//      QSGDefaultRenderContext::m_pendingGlyphCacheTextures
extern "C" Q_DECL_EXPORT
void ritual_set_23QSGDefaultRenderContext27m_pendingGlyphCacheTextures(
    QSGDefaultRenderContext *self,
    const QSet<QRhiTexture *> *value) {
  self->m_pendingGlyphCacheTextures = *value;
}

//  reads the data member QHash<FontKey, QSGCurveGlyphAtlas *>
//      QSGDefaultRenderContext::m_curveGlyphAtlases
extern "C" Q_DECL_EXPORT
QHash<QSGRenderContext::FontKey, QSGCurveGlyphAtlas *> *ritual_get_23QSGDefaultRenderContext19m_curveGlyphAtlases(
    QSGDefaultRenderContext *self) {
  return &self->m_curveGlyphAtlases;
}

//  writes the data member QHash<FontKey, QSGCurveGlyphAtlas *>
//      QSGDefaultRenderContext::m_curveGlyphAtlases
extern "C" Q_DECL_EXPORT
void ritual_set_23QSGDefaultRenderContext19m_curveGlyphAtlases(
    QSGDefaultRenderContext *self,
    const QHash<QSGRenderContext::FontKey, QSGCurveGlyphAtlas *> *value) {
  self->m_curveGlyphAtlases = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  a QSharedPointer<QSGDepthStencilBuffer> Python holds (get)
extern "C" Q_DECL_EXPORT
QSGDepthStencilBuffer *ritual_get_QSGDefaultRenderContext__qsp_QSGDepthStencilBuffer(
    QSharedPointer<QSGDepthStencilBuffer> *self) {
  return self->get();
}

//  a QSharedPointer<QSGDepthStencilBuffer> Python holds (share)
extern "C" Q_DECL_EXPORT
QSharedPointer<QSGDepthStencilBuffer> *ritual_share_QSGDefaultRenderContext__qsp_QSGDepthStencilBuffer(
    QSGDepthStencilBuffer *self) {
  return new QSharedPointer<QSGDepthStencilBuffer>(self);
}

//  a QSharedPointer<QSGDepthStencilBuffer> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_QSGDefaultRenderContext__qsp_QSGDepthStencilBuffer(
    QSharedPointer<QSGDepthStencilBuffer> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void QSGDefaultRenderContext::beginNextFrame(QSGRenderer *renderer, const
//      QSGRenderTarget &renderTarget, RenderPassCallback
//      mainPassRecordingStart, RenderPassCallback mainPassRecordingEnd, void
//      *callbackUserData)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN23QSGDefaultRenderContext14beginNextFrameEP11QSGRendererRK15QSGRenderTargetPFvPvES7_S5_(
    QSGDefaultRenderContext *self,
    QSGRenderer *renderer,
    const QSGRenderTarget *renderTarget,
    void *mainPassRecordingStart,
    void *mainPassRecordingEnd,
    void *callbackUserData) {
  self->QSGDefaultRenderContext::beginNextFrame(
      renderer,
      *renderTarget,
      reinterpret_cast<QSGRenderContext::RenderPassCallback>(mainPassRecordingStart),
      reinterpret_cast<QSGRenderContext::RenderPassCallback>(mainPassRecordingEnd),
      callbackUserData);
}
