//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgcontext_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/qset.h>
#include <iterator>
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgcontext_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtQuick/qquickgraphicsconfiguration.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgrenderer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qrawfont.h>
#include <QtGui/qimage.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QSGRenderContext that Python can take functions over in. Every QSGRenderContext
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQSGRenderContextCall0)(const void *, int *);
typedef void (*CuteQSGRenderContextCall1)(const void *, const QSGRenderContext::InitParams *, int *);
typedef void (*CuteQSGRenderContextCall2)(const void *, int *);
typedef void (*CuteQSGRenderContextCall3)(const void *, qreal, QRhiCommandBuffer *, const QQuickGraphicsConfiguration *, int *);
typedef void (*CuteQSGRenderContextCall4)(const void *, QSGRenderer *, const QSGRenderTarget *, void *, void *, void *, int *);
typedef void (*CuteQSGRenderContextCall5)(const void *, QSGRenderer *, int *);
typedef void (*CuteQSGRenderContextCall6)(const void *, QSGRenderer *, int *);
typedef void (*CuteQSGRenderContextCall7)(const void *, int *);
typedef void (*CuteQSGRenderContextCall8)(const void *, int *);
typedef void (*CuteQSGRenderContextCall9)(const void *, int *);
typedef void (*CuteQSGRenderContextCall10)(const void *, int *);
typedef void * (*CuteQSGRenderContextCall11)(const void *, const QRawFont *, int, int *);
typedef void * (*CuteQSGRenderContextCall12)(const void *, const QRawFont *, int *);
typedef void * (*CuteQSGRenderContextCall13)(const void *, const QImage *, uint, int *);
typedef void * (*CuteQSGRenderContextCall14)(const void *, int, int *);
typedef void * (*CuteQSGRenderContextCall15)(const void *, const QSGCompressedTextureFactory *, int *);
typedef int (*CuteQSGRenderContextCall16)(const void *, int *);
typedef void * (*CuteQSGRenderContextCall17)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQSGRenderContextCall18)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQSGRenderContextCall19)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSGRenderContextCall20)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSGRenderContextCall21)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSGRenderContextCall22)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSGRenderContextCall23)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSGRenderContextCall24)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQSGRenderContext : public QSGRenderContext {
public:
  using QSGRenderContext::QSGRenderContext;
  void *taken[25] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK16QSGRenderContext7isValidEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QSGRenderContext10initializeEPKNS_10InitParamsE")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QSGRenderContext10invalidateEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QSGRenderContext11prepareSyncEdP17QRhiCommandBufferRK27QQuickGraphicsConfiguration")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QSGRenderContext14beginNextFrameEP11QSGRendererRK15QSGRenderTargetPFvPvES7_S5_")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QSGRenderContext15renderNextFrameEP11QSGRenderer")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QSGRenderContext12endNextFrameEP11QSGRenderer")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QSGRenderContext7endSyncEv")) {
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
    if (!std::strcmp(key, "_ZNK16QSGRenderContext14maxTextureSizeEv")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QSGRenderContext3rhiEv")) {
      taken[17] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[18] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[19] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[20] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[21] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[22] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[23] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[24] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  bool QSGRenderContext::isValid() const
  bool isValid() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQSGRenderContextCall0 cuteCall = reinterpret_cast<CuteQSGRenderContextCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSGRenderContext::isValid();
  }

  //  void QSGRenderContext::initialize(const InitParams *params)
  void initialize(const QSGRenderContext::InitParams *params) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQSGRenderContextCall1 cuteCall = reinterpret_cast<CuteQSGRenderContextCall1>(taken[1]);
      cuteCall(this, params, &cuteHandled);
      if (cuteHandled) return;
    }
    QSGRenderContext::initialize(params);
  }

  //  void QSGRenderContext::invalidate()
  void invalidate() override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQSGRenderContextCall2 cuteCall = reinterpret_cast<CuteQSGRenderContextCall2>(taken[2]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QSGRenderContext::invalidate();
  }

  //  void QSGRenderContext::prepareSync(qreal devicePixelRatio,
  //      QRhiCommandBuffer *cb, const QQuickGraphicsConfiguration &config)
  void prepareSync(
      qreal devicePixelRatio,
      QRhiCommandBuffer *cb,
      const QQuickGraphicsConfiguration &config) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQSGRenderContextCall3 cuteCall = reinterpret_cast<CuteQSGRenderContextCall3>(taken[3]);
      cuteCall(this, devicePixelRatio, cb, &config, &cuteHandled);
      if (cuteHandled) return;
    }
    QSGRenderContext::prepareSync(devicePixelRatio, cb, config);
  }

  //  void QSGRenderContext::beginNextFrame(QSGRenderer *renderer, const
  //      QSGRenderTarget &renderTarget, RenderPassCallback
  //      mainPassRecordingStart, RenderPassCallback mainPassRecordingEnd,
  //      void *callbackUserData)
  void beginNextFrame(
      QSGRenderer *renderer,
      const QSGRenderTarget &renderTarget,
      QSGRenderContext::RenderPassCallback mainPassRecordingStart,
      QSGRenderContext::RenderPassCallback mainPassRecordingEnd,
      void *callbackUserData) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQSGRenderContextCall4 cuteCall = reinterpret_cast<CuteQSGRenderContextCall4>(taken[4]);
      cuteCall(this, renderer, &renderTarget, reinterpret_cast<void *>(mainPassRecordingStart), reinterpret_cast<void *>(mainPassRecordingEnd), callbackUserData, &cuteHandled);
      if (cuteHandled) return;
    }
    QSGRenderContext::beginNextFrame(renderer, renderTarget, mainPassRecordingStart, mainPassRecordingEnd, callbackUserData);
  }

  //  void QSGRenderContext::renderNextFrame(QSGRenderer *renderer)
  void renderNextFrame(QSGRenderer *renderer) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQSGRenderContextCall5 cuteCall = reinterpret_cast<CuteQSGRenderContextCall5>(taken[5]);
      cuteCall(this, renderer, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QSGRenderContext::endNextFrame(QSGRenderer *renderer)
  void endNextFrame(QSGRenderer *renderer) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQSGRenderContextCall6 cuteCall = reinterpret_cast<CuteQSGRenderContextCall6>(taken[6]);
      cuteCall(this, renderer, &cuteHandled);
      if (cuteHandled) return;
    }
    QSGRenderContext::endNextFrame(renderer);
  }

  //  void QSGRenderContext::endSync()
  void endSync() override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQSGRenderContextCall7 cuteCall = reinterpret_cast<CuteQSGRenderContextCall7>(taken[7]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QSGRenderContext::endSync();
  }

  //  void QSGRenderContext::preprocess()
  void preprocess() override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQSGRenderContextCall8 cuteCall = reinterpret_cast<CuteQSGRenderContextCall8>(taken[8]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QSGRenderContext::preprocess();
  }

  //  void QSGRenderContext::invalidateGlyphCaches()
  void invalidateGlyphCaches() override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQSGRenderContextCall9 cuteCall = reinterpret_cast<CuteQSGRenderContextCall9>(taken[9]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QSGRenderContext::invalidateGlyphCaches();
  }

  //  void QSGRenderContext::flushGlyphCaches()
  void flushGlyphCaches() override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQSGRenderContextCall10 cuteCall = reinterpret_cast<CuteQSGRenderContextCall10>(taken[10]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QSGRenderContext::flushGlyphCaches();
  }

  //  QSGDistanceFieldGlyphCache
  //      *QSGRenderContext::distanceFieldGlyphCache(const QRawFont &font,
  //      int renderTypeQuality)
  QSGDistanceFieldGlyphCache *distanceFieldGlyphCache(
      const QRawFont &font,
      int renderTypeQuality) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQSGRenderContextCall11 cuteCall = reinterpret_cast<CuteQSGRenderContextCall11>(taken[11]);
      void * cuteGiven = cuteCall(this, &font, renderTypeQuality, &cuteHandled);
      if (cuteHandled) return static_cast<QSGDistanceFieldGlyphCache *>(cuteGiven);
    }
    return QSGRenderContext::distanceFieldGlyphCache(font, renderTypeQuality);
  }

  //  QSGCurveGlyphAtlas *QSGRenderContext::curveGlyphAtlas(const QRawFont
  //      &font)
  QSGCurveGlyphAtlas *curveGlyphAtlas(const QRawFont &font) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQSGRenderContextCall12 cuteCall = reinterpret_cast<CuteQSGRenderContextCall12>(taken[12]);
      void * cuteGiven = cuteCall(this, &font, &cuteHandled);
      if (cuteHandled) return static_cast<QSGCurveGlyphAtlas *>(cuteGiven);
    }
    return QSGRenderContext::curveGlyphAtlas(font);
  }

  //  QSGTexture *QSGRenderContext::createTexture(const QImage &image, uint
  //      flags) const
  QSGTexture *createTexture(const QImage &image, uint flags) const override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQSGRenderContextCall13 cuteCall = reinterpret_cast<CuteQSGRenderContextCall13>(taken[13]);
      void * cuteGiven = cuteCall(this, &image, flags, &cuteHandled);
      if (cuteHandled) return static_cast<QSGTexture *>(cuteGiven);
    }
    return nullptr;
  }

  //  QSGRenderer
  //      *QSGRenderContext::createRenderer(QSGRendererInterface::RenderMod
  //      e renderMode)
  QSGRenderer *createRenderer(
      QSGRendererInterface::RenderMode renderMode) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQSGRenderContextCall14 cuteCall = reinterpret_cast<CuteQSGRenderContextCall14>(taken[14]);
      void * cuteGiven = cuteCall(this, static_cast<int>(renderMode), &cuteHandled);
      if (cuteHandled) return static_cast<QSGRenderer *>(cuteGiven);
    }
    return nullptr;
  }

  //  QSGTexture *QSGRenderContext::compressedTextureForFactory(const
  //      QSGCompressedTextureFactory *a0) const
  QSGTexture *compressedTextureForFactory(
      const QSGCompressedTextureFactory *a0) const override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQSGRenderContextCall15 cuteCall = reinterpret_cast<CuteQSGRenderContextCall15>(taken[15]);
      void * cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return static_cast<QSGTexture *>(cuteGiven);
    }
    return QSGRenderContext::compressedTextureForFactory(a0);
  }

  //  int QSGRenderContext::maxTextureSize() const
  int maxTextureSize() const override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQSGRenderContextCall16 cuteCall = reinterpret_cast<CuteQSGRenderContextCall16>(taken[16]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return int();
  }

  //  QRhi *QSGRenderContext::rhi() const
  QRhi *rhi() const override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQSGRenderContextCall17 cuteCall = reinterpret_cast<CuteQSGRenderContextCall17>(taken[17]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QRhi *>(cuteGiven);
    }
    return QSGRenderContext::rhi();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQSGRenderContextCall18 cuteCall = reinterpret_cast<CuteQSGRenderContextCall18>(taken[18]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQSGRenderContextCall19 cuteCall = reinterpret_cast<CuteQSGRenderContextCall19>(taken[19]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQSGRenderContextCall20 cuteCall = reinterpret_cast<CuteQSGRenderContextCall20>(taken[20]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQSGRenderContextCall21 cuteCall = reinterpret_cast<CuteQSGRenderContextCall21>(taken[21]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQSGRenderContextCall22 cuteCall = reinterpret_cast<CuteQSGRenderContextCall22>(taken[22]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQSGRenderContextCall23 cuteCall = reinterpret_cast<CuteQSGRenderContextCall23>(taken[23]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQSGRenderContextCall24 cuteCall = reinterpret_cast<CuteQSGRenderContextCall24>(taken[24]);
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
    return cuteClassMeta ? cuteClassMeta : QSGRenderContext::metaObject();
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
    return QSGRenderContext::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QSGRenderContext::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK16QSGRenderContext10metaObjectEv(
    const QSGRenderContext *self) {
  return self->metaObject();
}

//  void *QSGRenderContext::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN16QSGRenderContext11qt_metacastEPKc(
    QSGRenderContext *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QSGRenderContext::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN16QSGRenderContext11qt_metacallEN11QMetaObject4CallEiPPv(
    QSGRenderContext *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QSGRenderContext::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN16QSGRenderContext2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QSGRenderContext::tr(s, c, n));
}

//  QSGRenderContext::QSGRenderContext(QSGContext *context)
extern "C" Q_DECL_EXPORT
QSGRenderContext *ritual_ZN16QSGRenderContextC1EP10QSGContext(
    QSGContext *context) {
  return new CuteQSGRenderContext(context);
}

//  QSGRenderContext::~QSGRenderContext()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGRenderContextD1Ev(QSGRenderContext *self) {
  delete self;
}

//  QSGContext *QSGRenderContext::sceneGraphContext() const
extern "C" Q_DECL_EXPORT
QSGContext *ritual_ZNK16QSGRenderContext17sceneGraphContextEv(
    const QSGRenderContext *self) {
  return self->sceneGraphContext();
}

//  bool QSGRenderContext::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QSGRenderContext7isValidEv(const QSGRenderContext *self) {
  return self->isValid();
}

//  void QSGRenderContext::initialize(const InitParams *params)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGRenderContext10initializeEPKNS_10InitParamsE(
    QSGRenderContext *self,
    const QSGRenderContext::InitParams *params) {
  self->initialize(params);
}

//  void QSGRenderContext::invalidate()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGRenderContext10invalidateEv(QSGRenderContext *self) {
  self->invalidate();
}

//  void QSGRenderContext::prepareSync(qreal devicePixelRatio,
//      QRhiCommandBuffer *cb, const QQuickGraphicsConfiguration &config)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGRenderContext11prepareSyncEdP17QRhiCommandBufferRK27QQuickGraphicsConfiguration(
    QSGRenderContext *self,
    qreal devicePixelRatio,
    QRhiCommandBuffer *cb,
    const QQuickGraphicsConfiguration *config) {
  self->prepareSync(devicePixelRatio, cb, *config);
}

//  void QSGRenderContext::beginNextFrame(QSGRenderer *renderer, const
//      QSGRenderTarget &renderTarget, RenderPassCallback
//      mainPassRecordingStart, RenderPassCallback mainPassRecordingEnd, void
//      *callbackUserData)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGRenderContext14beginNextFrameEP11QSGRendererRK15QSGRenderTargetPFvPvES7_S5_(
    QSGRenderContext *self,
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

//  void QSGRenderContext::renderNextFrame(QSGRenderer *renderer)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGRenderContext15renderNextFrameEP11QSGRenderer(
    QSGRenderContext *self,
    QSGRenderer *renderer) {
  self->renderNextFrame(renderer);
}

//  void QSGRenderContext::endNextFrame(QSGRenderer *renderer)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGRenderContext12endNextFrameEP11QSGRenderer(
    QSGRenderContext *self,
    QSGRenderer *renderer) {
  self->endNextFrame(renderer);
}

//  void QSGRenderContext::endSync()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGRenderContext7endSyncEv(QSGRenderContext *self) {
  self->endSync();
}

//  void QSGRenderContext::preprocess()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGRenderContext10preprocessEv(QSGRenderContext *self) {
  self->preprocess();
}

//  void QSGRenderContext::invalidateGlyphCaches()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGRenderContext21invalidateGlyphCachesEv(
    QSGRenderContext *self) {
  self->invalidateGlyphCaches();
}

//  void QSGRenderContext::flushGlyphCaches()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGRenderContext16flushGlyphCachesEv(
    QSGRenderContext *self) {
  self->flushGlyphCaches();
}

//  QSGDistanceFieldGlyphCache
//      *QSGRenderContext::distanceFieldGlyphCache(const QRawFont &font, int
//      renderTypeQuality)
extern "C" Q_DECL_EXPORT
QSGDistanceFieldGlyphCache *ritual_ZN16QSGRenderContext23distanceFieldGlyphCacheERK8QRawFonti(
    QSGRenderContext *self,
    const QRawFont *font,
    int renderTypeQuality) {
  return self->distanceFieldGlyphCache(*font, renderTypeQuality);
}

//  QSGCurveGlyphAtlas *QSGRenderContext::curveGlyphAtlas(const QRawFont
//      &font)
extern "C" Q_DECL_EXPORT
QSGCurveGlyphAtlas *ritual_ZN16QSGRenderContext15curveGlyphAtlasERK8QRawFont(
    QSGRenderContext *self,
    const QRawFont *font) {
  return self->curveGlyphAtlas(*font);
}

//  QSGTexture *QSGRenderContext::textureForFactory(QQuickTextureFactory
//      *factory, QQuickWindow *window)
extern "C" Q_DECL_EXPORT
QSGTexture *ritual_ZN16QSGRenderContext17textureForFactoryEP20QQuickTextureFactoryP12QQuickWindow(
    QSGRenderContext *self,
    QQuickTextureFactory *factory,
    QQuickWindow *window) {
  return self->textureForFactory(factory, window);
}

//  QSGTexture *QSGRenderContext::createTexture(const QImage &image, uint
//      flags) const
extern "C" Q_DECL_EXPORT
QSGTexture *ritual_ZNK16QSGRenderContext13createTextureERK6QImagej(
    const QSGRenderContext *self,
    const QImage *image,
    uint flags) {
  return self->createTexture(*image, flags);
}

//  QSGRenderer
//      *QSGRenderContext::createRenderer(QSGRendererInterface::RenderMode
//      renderMode)
extern "C" Q_DECL_EXPORT
QSGRenderer *ritual_ZN16QSGRenderContext14createRendererEN20QSGRendererInterface10RenderModeE(
    QSGRenderContext *self,
    QSGRendererInterface::RenderMode renderMode) {
  return self->createRenderer(renderMode);
}

//  QSGTexture *QSGRenderContext::compressedTextureForFactory(const
//      QSGCompressedTextureFactory *a0) const
extern "C" Q_DECL_EXPORT
QSGTexture *ritual_ZNK16QSGRenderContext27compressedTextureForFactoryEPK27QSGCompressedTextureFactory(
    const QSGRenderContext *self,
    const QSGCompressedTextureFactory *a0) {
  return self->compressedTextureForFactory(a0);
}

//  int QSGRenderContext::maxTextureSize() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QSGRenderContext14maxTextureSizeEv(
    const QSGRenderContext *self) {
  return self->maxTextureSize();
}

//  void QSGRenderContext::unregisterFontengineForCleanup(QFontEngine
//      *engine)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGRenderContext30unregisterFontengineForCleanupEP11QFontEngine(
    QSGRenderContext *self,
    QFontEngine *engine) {
  self->unregisterFontengineForCleanup(engine);
}

//  void QSGRenderContext::registerFontengineForCleanup(QFontEngine *engine)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGRenderContext28registerFontengineForCleanupEP11QFontEngine(
    QSGRenderContext *self,
    QFontEngine *engine) {
  self->registerFontengineForCleanup(engine);
}

//  QRhi *QSGRenderContext::rhi() const
extern "C" Q_DECL_EXPORT
QRhi *ritual_ZNK16QSGRenderContext3rhiEv(const QSGRenderContext *self) {
  return self->rhi();
}

//  void QSGRenderContext::initialized()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGRenderContext11initializedEv(QSGRenderContext *self) {
  self->initialized();
}

//  void QSGRenderContext::invalidated()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGRenderContext11invalidatedEv(QSGRenderContext *self) {
  self->invalidated();
}

//  void QSGRenderContext::releaseCachedResourcesRequested()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGRenderContext31releaseCachedResourcesRequestedEv(
    QSGRenderContext *self) {
  self->releaseCachedResourcesRequested();
}

//  void QSGRenderContext::textureFactoryDestroyed(QObject *o)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGRenderContext23textureFactoryDestroyedEP7QObject(
    QSGRenderContext *self,
    QObject *o) {
  self->textureFactoryDestroyed(o);
}

//  bool operator==(const QSGRenderContext::FontKey &f1, const
//      QSGRenderContext::FontKey &f2)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRKN16QSGRenderContext7FontKeyES2_(
    const QSGRenderContext::FontKey *f1,
    const QSGRenderContext::FontKey *f2) {
  return operator==(*f1, *f2);
}

//  a Python function taken by a CuteQSGRenderContext, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSGRenderContext(
    QSGRenderContext *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSGRenderContext *>(self)->take(key, call);
}

//  the method list moc wrote for QSGRenderContext, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QSGRenderContext() {
  return &QSGRenderContext::staticMetaObject;
}

//  bool QSGRenderContext::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK16QSGRenderContext7isValidEv(
    const QSGRenderContext *self) {
  return self->QSGRenderContext::isValid();
}

//  void QSGRenderContext::initialize(const InitParams *params)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN16QSGRenderContext10initializeEPKNS_10InitParamsE(
    QSGRenderContext *self,
    const QSGRenderContext::InitParams *params) {
  self->QSGRenderContext::initialize(params);
}

//  void QSGRenderContext::invalidate()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN16QSGRenderContext10invalidateEv(QSGRenderContext *self) {
  self->QSGRenderContext::invalidate();
}

//  void QSGRenderContext::prepareSync(qreal devicePixelRatio,
//      QRhiCommandBuffer *cb, const QQuickGraphicsConfiguration &config)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN16QSGRenderContext11prepareSyncEdP17QRhiCommandBufferRK27QQuickGraphicsConfiguration(
    QSGRenderContext *self,
    qreal devicePixelRatio,
    QRhiCommandBuffer *cb,
    const QQuickGraphicsConfiguration *config) {
  self->QSGRenderContext::prepareSync(devicePixelRatio, cb, *config);
}

//  void QSGRenderContext::endNextFrame(QSGRenderer *renderer)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN16QSGRenderContext12endNextFrameEP11QSGRenderer(
    QSGRenderContext *self,
    QSGRenderer *renderer) {
  self->QSGRenderContext::endNextFrame(renderer);
}

//  void QSGRenderContext::endSync()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN16QSGRenderContext7endSyncEv(QSGRenderContext *self) {
  self->QSGRenderContext::endSync();
}

//  void QSGRenderContext::preprocess()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN16QSGRenderContext10preprocessEv(QSGRenderContext *self) {
  self->QSGRenderContext::preprocess();
}

//  void QSGRenderContext::invalidateGlyphCaches()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN16QSGRenderContext21invalidateGlyphCachesEv(
    QSGRenderContext *self) {
  self->QSGRenderContext::invalidateGlyphCaches();
}

//  void QSGRenderContext::flushGlyphCaches()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN16QSGRenderContext16flushGlyphCachesEv(
    QSGRenderContext *self) {
  self->QSGRenderContext::flushGlyphCaches();
}

//  QSGDistanceFieldGlyphCache
//      *QSGRenderContext::distanceFieldGlyphCache(const QRawFont &font, int
//      renderTypeQuality)
extern "C" Q_DECL_EXPORT
QSGDistanceFieldGlyphCache *ritual_own_ZN16QSGRenderContext23distanceFieldGlyphCacheERK8QRawFonti(
    QSGRenderContext *self,
    const QRawFont *font,
    int renderTypeQuality) {
  return self->QSGRenderContext::distanceFieldGlyphCache(
      *font,
      renderTypeQuality);
}

//  QSGCurveGlyphAtlas *QSGRenderContext::curveGlyphAtlas(const QRawFont
//      &font)
extern "C" Q_DECL_EXPORT
QSGCurveGlyphAtlas *ritual_own_ZN16QSGRenderContext15curveGlyphAtlasERK8QRawFont(
    QSGRenderContext *self,
    const QRawFont *font) {
  return self->QSGRenderContext::curveGlyphAtlas(*font);
}

//  QSGTexture *QSGRenderContext::compressedTextureForFactory(const
//      QSGCompressedTextureFactory *a0) const
extern "C" Q_DECL_EXPORT
QSGTexture *ritual_own_ZNK16QSGRenderContext27compressedTextureForFactoryEPK27QSGCompressedTextureFactory(
    const QSGRenderContext *self,
    const QSGCompressedTextureFactory *a0) {
  return self->QSGRenderContext::compressedTextureForFactory(a0);
}

//  QRhi *QSGRenderContext::rhi() const
extern "C" Q_DECL_EXPORT
QRhi *ritual_own_ZNK16QSGRenderContext3rhiEv(const QSGRenderContext *self) {
  return self->QSGRenderContext::rhi();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQuick/private/qsgadaptationlayer_p.h>
#include <QtCore/qlist.h>

//  reads the data member QList<QSGDistanceFieldGlyphCache *>
//      QSGRenderContext::m_staleGlyphCaches
extern "C" Q_DECL_EXPORT
QList<QSGDistanceFieldGlyphCache *> *ritual_get_16QSGRenderContext18m_staleGlyphCaches(
    QSGRenderContext *self) {
  return &self->m_staleGlyphCaches;
}

//  writes the data member QList<QSGDistanceFieldGlyphCache *>
//      QSGRenderContext::m_staleGlyphCaches
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGRenderContext18m_staleGlyphCaches(
    QSGRenderContext *self,
    const QList<QSGDistanceFieldGlyphCache *> *value) {
  self->m_staleGlyphCaches = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QSet<QSGRenderContext *>::QSet()
extern "C" Q_DECL_EXPORT
QSet<QSGRenderContext *> *ritual_qset_make_QSGRenderContext_ptr() {
  return new QSet<QSGRenderContext *>();
}

//  void QSet<QSGRenderContext *>::insert(const QSGRenderContext * &value)
extern "C" Q_DECL_EXPORT
void ritual_qset_add_QSGRenderContext_ptr(
    QSet<QSGRenderContext *> *self,
    QSGRenderContext *element) {
  self->insert(element);
}

//  qsizetype QSet<QSGRenderContext *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_qset_size_QSGRenderContext_ptr(
    const QSet<QSGRenderContext *> *self) {
  return self->size();
}

//  const QSGRenderContext * &QSet<QSGRenderContext
//      *>::const_iterator::operator*() const
extern "C" Q_DECL_EXPORT
QSGRenderContext *ritual_qset_at_QSGRenderContext_ptr(
    const QSet<QSGRenderContext *> *self,
    long long index) {
  return *std::next(self->cbegin(), index);
}

//  QSet<QSGRenderContext *>::~QSet()
extern "C" Q_DECL_EXPORT
void ritual_qset_drop_QSGRenderContext_ptr(QSet<QSGRenderContext *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qobject.h>
#include <QtQuick/qsgtexture.h>
#include <QtGui/QtGui>
#include <QtGui/private/qfontengine_p.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>

//  reads the data member QHash<QObject *, QSGTexture *>
//      QSGRenderContext::m_textures
extern "C" Q_DECL_EXPORT
QHash<QObject *, QSGTexture *> *ritual_get_16QSGRenderContext10m_textures(
    QSGRenderContext *self) {
  return &self->m_textures;
}

//  writes the data member QHash<QObject *, QSGTexture *>
//      QSGRenderContext::m_textures
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGRenderContext10m_textures(
    QSGRenderContext *self,
    const QHash<QObject *, QSGTexture *> *value) {
  self->m_textures = *value;
}

//  reads the data member QSet<QSGTexture *>
//      QSGRenderContext::m_texturesToDelete
extern "C" Q_DECL_EXPORT
QSet<QSGTexture *> *ritual_get_16QSGRenderContext18m_texturesToDelete(
    QSGRenderContext *self) {
  return &self->m_texturesToDelete;
}

//  writes the data member QSet<QSGTexture *>
//      QSGRenderContext::m_texturesToDelete
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGRenderContext18m_texturesToDelete(
    QSGRenderContext *self,
    const QSet<QSGTexture *> *value) {
  self->m_texturesToDelete = *value;
}

//  reads the data member QHash<FontKey, QSGDistanceFieldGlyphCache *>
//      QSGRenderContext::m_glyphCaches
extern "C" Q_DECL_EXPORT
QHash<QSGRenderContext::FontKey, QSGDistanceFieldGlyphCache *> *ritual_get_16QSGRenderContext13m_glyphCaches(
    QSGRenderContext *self) {
  return &self->m_glyphCaches;
}

//  writes the data member QHash<FontKey, QSGDistanceFieldGlyphCache *>
//      QSGRenderContext::m_glyphCaches
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGRenderContext13m_glyphCaches(
    QSGRenderContext *self,
    const QHash<QSGRenderContext::FontKey, QSGDistanceFieldGlyphCache *> *value) {
  self->m_glyphCaches = *value;
}

//  reads the data member QHash<QFontEngine *, int>
//      QSGRenderContext::m_fontEnginesToClean
extern "C" Q_DECL_EXPORT
QHash<QFontEngine *, int> *ritual_get_16QSGRenderContext20m_fontEnginesToClean(
    QSGRenderContext *self) {
  return &self->m_fontEnginesToClean;
}

//  writes the data member QHash<QFontEngine *, int>
//      QSGRenderContext::m_fontEnginesToClean
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGRenderContext20m_fontEnginesToClean(
    QSGRenderContext *self,
    const QHash<QFontEngine *, int> *value) {
  self->m_fontEnginesToClean = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  reads the data member QPointer<QSGContext> QSGRenderContext::m_sg
extern "C" Q_DECL_EXPORT
QSGContext *ritual_get_16QSGRenderContext4m_sg(QSGRenderContext *self) {
  return (self->m_sg).data();
}

//  writes the data member QPointer<QSGContext> QSGRenderContext::m_sg
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGRenderContext4m_sg(
    QSGRenderContext *self,
    QSGContext *value) {
  self->m_sg = QPointer<QSGContext>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  void QSGRenderContext::beginNextFrame(QSGRenderer *renderer, const
//      QSGRenderTarget &renderTarget, RenderPassCallback
//      mainPassRecordingStart, RenderPassCallback mainPassRecordingEnd, void
//      *callbackUserData)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN16QSGRenderContext14beginNextFrameEP11QSGRendererRK15QSGRenderTargetPFvPvES7_S5_(
    QSGRenderContext *self,
    QSGRenderer *renderer,
    const QSGRenderTarget *renderTarget,
    void *mainPassRecordingStart,
    void *mainPassRecordingEnd,
    void *callbackUserData) {
  self->QSGRenderContext::beginNextFrame(
      renderer,
      *renderTarget,
      reinterpret_cast<QSGRenderContext::RenderPassCallback>(mainPassRecordingStart),
      reinterpret_cast<QSGRenderContext::RenderPassCallback>(mainPassRecordingEnd),
      callbackUserData);
}

//  the QMetaType of QSet<QSGRenderContext *>, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_qset_meta_type_QSGRenderContext_ptr() {
  return new QMetaType(QMetaType::fromType<QSet<QSGRenderContext *>>());
}

//  the QMetaSequence of QSet<QSGRenderContext *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_qset_meta_sequence_QSGRenderContext_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QSet<QSGRenderContext *>>());
}
