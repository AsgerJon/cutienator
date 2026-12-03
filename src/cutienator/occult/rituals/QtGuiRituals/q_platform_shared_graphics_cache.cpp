//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/qpa/qplatformsharedgraphicscache.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/qpa/qplatformsharedgraphicscache.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>
#include <QtGui/qimage.h>
#include <QtCore/qsize.h>
#include <QtCore/qpoint.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A QPlatformSharedGraphicsCache that Python can take functions over in. Every QPlatformSharedGraphicsCache
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQPlatformSharedGraphicsCacheCall0)(const void *, int *);
typedef void (*CuteQPlatformSharedGraphicsCacheCall1)(const void *, const QByteArray *, int, int, int *);
typedef void (*CuteQPlatformSharedGraphicsCacheCall2)(const void *, const QByteArray *, const QList<quint32> *, int *);
typedef void (*CuteQPlatformSharedGraphicsCacheCall3)(const void *, const QByteArray *, const QList<quint32> *, const QList<QImage> *, int *);
typedef void (*CuteQPlatformSharedGraphicsCacheCall4)(const void *, const QByteArray *, const QList<quint32> *, int *);
typedef void (*CuteQPlatformSharedGraphicsCacheCall5)(const void *, int *);
typedef bool (*CuteQPlatformSharedGraphicsCacheCall6)(const void *, int *);
typedef uint (*CuteQPlatformSharedGraphicsCacheCall7)(const void *, void *, int *);
typedef void (*CuteQPlatformSharedGraphicsCacheCall8)(const void *, void *, int *);
typedef bool (*CuteQPlatformSharedGraphicsCacheCall9)(const void *, void *, int *);
typedef const QSize * (*CuteQPlatformSharedGraphicsCacheCall10)(const void *, void *, int *);
typedef void * (*CuteQPlatformSharedGraphicsCacheCall11)(const void *, void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQPlatformSharedGraphicsCacheCall12)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQPlatformSharedGraphicsCacheCall13)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPlatformSharedGraphicsCacheCall14)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPlatformSharedGraphicsCacheCall15)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPlatformSharedGraphicsCacheCall16)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPlatformSharedGraphicsCacheCall17)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPlatformSharedGraphicsCacheCall18)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQPlatformSharedGraphicsCache : public QPlatformSharedGraphicsCache {
public:
  using QPlatformSharedGraphicsCache::QPlatformSharedGraphicsCache;
  void *taken[19] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN28QPlatformSharedGraphicsCache17beginRequestBatchEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN28QPlatformSharedGraphicsCache22ensureCacheInitializedERK10QByteArrayNS_10BufferTypeENS_11PixelFormatE")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN28QPlatformSharedGraphicsCache12requestItemsERK10QByteArrayRK5QListIjE")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN28QPlatformSharedGraphicsCache11insertItemsERK10QByteArrayRK5QListIjERKS3_I6QImageE")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN28QPlatformSharedGraphicsCache12releaseItemsERK10QByteArrayRK5QListIjE")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN28QPlatformSharedGraphicsCache15endRequestBatchEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK28QPlatformSharedGraphicsCache19requestBatchStartedEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN28QPlatformSharedGraphicsCache18textureIdForBufferEPv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN28QPlatformSharedGraphicsCache15referenceBufferEPv")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN28QPlatformSharedGraphicsCache17dereferenceBufferEPv")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN28QPlatformSharedGraphicsCache12sizeOfBufferEPv")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN28QPlatformSharedGraphicsCache17eglImageForBufferEPv")) {
      taken[11] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[12] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[13] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[14] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[15] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[16] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[17] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[18] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  void QPlatformSharedGraphicsCache::beginRequestBatch()
  void beginRequestBatch() override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQPlatformSharedGraphicsCacheCall0 cuteCall = reinterpret_cast<CuteQPlatformSharedGraphicsCacheCall0>(taken[0]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QPlatformSharedGraphicsCache::ensureCacheInitialized(const
  //      QByteArray &cacheId, BufferType bufferType, PixelFormat
  //      pixelFormat)
  void ensureCacheInitialized(
      const QByteArray &cacheId,
      QPlatformSharedGraphicsCache::BufferType bufferType,
      QPlatformSharedGraphicsCache::PixelFormat pixelFormat) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQPlatformSharedGraphicsCacheCall1 cuteCall = reinterpret_cast<CuteQPlatformSharedGraphicsCacheCall1>(taken[1]);
      cuteCall(this, &cacheId, static_cast<int>(bufferType), static_cast<int>(pixelFormat), &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QPlatformSharedGraphicsCache::requestItems(const QByteArray
  //      &cacheId, const QList<quint32> &itemIds)
  void requestItems(
      const QByteArray &cacheId,
      const QList<quint32> &itemIds) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQPlatformSharedGraphicsCacheCall2 cuteCall = reinterpret_cast<CuteQPlatformSharedGraphicsCacheCall2>(taken[2]);
      cuteCall(this, &cacheId, &itemIds, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QPlatformSharedGraphicsCache::insertItems(const QByteArray
  //      &cacheId, const QList<quint32> &itemIds, const QList<QImage>
  //      &items)
  void insertItems(
      const QByteArray &cacheId,
      const QList<quint32> &itemIds,
      const QList<QImage> &items) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQPlatformSharedGraphicsCacheCall3 cuteCall = reinterpret_cast<CuteQPlatformSharedGraphicsCacheCall3>(taken[3]);
      cuteCall(this, &cacheId, &itemIds, &items, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QPlatformSharedGraphicsCache::releaseItems(const QByteArray
  //      &cacheId, const QList<quint32> &itemIds)
  void releaseItems(
      const QByteArray &cacheId,
      const QList<quint32> &itemIds) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQPlatformSharedGraphicsCacheCall4 cuteCall = reinterpret_cast<CuteQPlatformSharedGraphicsCacheCall4>(taken[4]);
      cuteCall(this, &cacheId, &itemIds, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QPlatformSharedGraphicsCache::endRequestBatch()
  void endRequestBatch() override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQPlatformSharedGraphicsCacheCall5 cuteCall = reinterpret_cast<CuteQPlatformSharedGraphicsCacheCall5>(taken[5]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  bool QPlatformSharedGraphicsCache::requestBatchStarted() const
  bool requestBatchStarted() const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQPlatformSharedGraphicsCacheCall6 cuteCall = reinterpret_cast<CuteQPlatformSharedGraphicsCacheCall6>(taken[6]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  uint QPlatformSharedGraphicsCache::textureIdForBuffer(void *bufferId)
  uint textureIdForBuffer(void *bufferId) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQPlatformSharedGraphicsCacheCall7 cuteCall = reinterpret_cast<CuteQPlatformSharedGraphicsCacheCall7>(taken[7]);
      uint cuteGiven = cuteCall(this, bufferId, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return uint();
  }

  //  void QPlatformSharedGraphicsCache::referenceBuffer(void *bufferId)
  void referenceBuffer(void *bufferId) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQPlatformSharedGraphicsCacheCall8 cuteCall = reinterpret_cast<CuteQPlatformSharedGraphicsCacheCall8>(taken[8]);
      cuteCall(this, bufferId, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  bool QPlatformSharedGraphicsCache::dereferenceBuffer(void *bufferId)
  bool dereferenceBuffer(void *bufferId) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQPlatformSharedGraphicsCacheCall9 cuteCall = reinterpret_cast<CuteQPlatformSharedGraphicsCacheCall9>(taken[9]);
      bool cuteGiven = cuteCall(this, bufferId, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  QSize QPlatformSharedGraphicsCache::sizeOfBuffer(void *bufferId)
  QSize sizeOfBuffer(void *bufferId) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQPlatformSharedGraphicsCacheCall10 cuteCall = reinterpret_cast<CuteQPlatformSharedGraphicsCacheCall10>(taken[10]);
      const QSize * cuteGiven = cuteCall(this, bufferId, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QSize();
  }

  //  void *QPlatformSharedGraphicsCache::eglImageForBuffer(void *bufferId)
  void *eglImageForBuffer(void *bufferId) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQPlatformSharedGraphicsCacheCall11 cuteCall = reinterpret_cast<CuteQPlatformSharedGraphicsCacheCall11>(taken[11]);
      void * cuteGiven = cuteCall(this, bufferId, &cuteHandled);
      if (cuteHandled) return static_cast<void *>(cuteGiven);
    }
    return nullptr;
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQPlatformSharedGraphicsCacheCall12 cuteCall = reinterpret_cast<CuteQPlatformSharedGraphicsCacheCall12>(taken[12]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQPlatformSharedGraphicsCacheCall13 cuteCall = reinterpret_cast<CuteQPlatformSharedGraphicsCacheCall13>(taken[13]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQPlatformSharedGraphicsCacheCall14 cuteCall = reinterpret_cast<CuteQPlatformSharedGraphicsCacheCall14>(taken[14]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQPlatformSharedGraphicsCacheCall15 cuteCall = reinterpret_cast<CuteQPlatformSharedGraphicsCacheCall15>(taken[15]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQPlatformSharedGraphicsCacheCall16 cuteCall = reinterpret_cast<CuteQPlatformSharedGraphicsCacheCall16>(taken[16]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQPlatformSharedGraphicsCacheCall17 cuteCall = reinterpret_cast<CuteQPlatformSharedGraphicsCacheCall17>(taken[17]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQPlatformSharedGraphicsCacheCall18 cuteCall = reinterpret_cast<CuteQPlatformSharedGraphicsCacheCall18>(taken[18]);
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
    return cuteClassMeta ? cuteClassMeta : QPlatformSharedGraphicsCache::metaObject();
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
    return QPlatformSharedGraphicsCache::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QPlatformSharedGraphicsCache::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK28QPlatformSharedGraphicsCache10metaObjectEv(
    const QPlatformSharedGraphicsCache *self) {
  return self->metaObject();
}

//  void *QPlatformSharedGraphicsCache::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN28QPlatformSharedGraphicsCache11qt_metacastEPKc(
    QPlatformSharedGraphicsCache *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QPlatformSharedGraphicsCache::qt_metacall(QMetaObject::Call a0, int
//      a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN28QPlatformSharedGraphicsCache11qt_metacallEN11QMetaObject4CallEiPPv(
    QPlatformSharedGraphicsCache *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QPlatformSharedGraphicsCache::tr(const char *s, const char *c,
//      int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN28QPlatformSharedGraphicsCache2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QPlatformSharedGraphicsCache::tr(s, c, n));
}

//  void QPlatformSharedGraphicsCache::beginRequestBatch()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QPlatformSharedGraphicsCache17beginRequestBatchEv(
    QPlatformSharedGraphicsCache *self) {
  self->beginRequestBatch();
}

//  void QPlatformSharedGraphicsCache::ensureCacheInitialized(const
//      QByteArray &cacheId, BufferType bufferType, PixelFormat pixelFormat)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QPlatformSharedGraphicsCache22ensureCacheInitializedERK10QByteArrayNS_10BufferTypeENS_11PixelFormatE(
    QPlatformSharedGraphicsCache *self,
    const QByteArray *cacheId,
    QPlatformSharedGraphicsCache::BufferType bufferType,
    QPlatformSharedGraphicsCache::PixelFormat pixelFormat) {
  self->ensureCacheInitialized(*cacheId, bufferType, pixelFormat);
}

//  void QPlatformSharedGraphicsCache::requestItems(const QByteArray
//      &cacheId, const QList<quint32> &itemIds)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QPlatformSharedGraphicsCache12requestItemsERK10QByteArrayRK5QListIjE(
    QPlatformSharedGraphicsCache *self,
    const QByteArray *cacheId,
    const QList<quint32> *itemIds) {
  self->requestItems(*cacheId, *itemIds);
}

//  void QPlatformSharedGraphicsCache::insertItems(const QByteArray &cacheId,
//      const QList<quint32> &itemIds, const QList<QImage> &items)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QPlatformSharedGraphicsCache11insertItemsERK10QByteArrayRK5QListIjERKS3_I6QImageE(
    QPlatformSharedGraphicsCache *self,
    const QByteArray *cacheId,
    const QList<quint32> *itemIds,
    const QList<QImage> *items) {
  self->insertItems(*cacheId, *itemIds, *items);
}

//  void QPlatformSharedGraphicsCache::releaseItems(const QByteArray
//      &cacheId, const QList<quint32> &itemIds)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QPlatformSharedGraphicsCache12releaseItemsERK10QByteArrayRK5QListIjE(
    QPlatformSharedGraphicsCache *self,
    const QByteArray *cacheId,
    const QList<quint32> *itemIds) {
  self->releaseItems(*cacheId, *itemIds);
}

//  void QPlatformSharedGraphicsCache::endRequestBatch()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QPlatformSharedGraphicsCache15endRequestBatchEv(
    QPlatformSharedGraphicsCache *self) {
  self->endRequestBatch();
}

//  bool QPlatformSharedGraphicsCache::requestBatchStarted() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK28QPlatformSharedGraphicsCache19requestBatchStartedEv(
    const QPlatformSharedGraphicsCache *self) {
  return self->requestBatchStarted();
}

//  uint QPlatformSharedGraphicsCache::textureIdForBuffer(void *bufferId)
extern "C" Q_DECL_EXPORT
uint ritual_ZN28QPlatformSharedGraphicsCache18textureIdForBufferEPv(
    QPlatformSharedGraphicsCache *self,
    void *bufferId) {
  return self->textureIdForBuffer(bufferId);
}

//  void QPlatformSharedGraphicsCache::referenceBuffer(void *bufferId)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QPlatformSharedGraphicsCache15referenceBufferEPv(
    QPlatformSharedGraphicsCache *self,
    void *bufferId) {
  self->referenceBuffer(bufferId);
}

//  bool QPlatformSharedGraphicsCache::dereferenceBuffer(void *bufferId)
extern "C" Q_DECL_EXPORT
bool ritual_ZN28QPlatformSharedGraphicsCache17dereferenceBufferEPv(
    QPlatformSharedGraphicsCache *self,
    void *bufferId) {
  return self->dereferenceBuffer(bufferId);
}

//  QSize QPlatformSharedGraphicsCache::sizeOfBuffer(void *bufferId)
extern "C" Q_DECL_EXPORT
QSize *ritual_ZN28QPlatformSharedGraphicsCache12sizeOfBufferEPv(
    QPlatformSharedGraphicsCache *self,
    void *bufferId) {
  return new QSize(self->sizeOfBuffer(bufferId));
}

//  void *QPlatformSharedGraphicsCache::eglImageForBuffer(void *bufferId)
extern "C" Q_DECL_EXPORT
void *ritual_ZN28QPlatformSharedGraphicsCache17eglImageForBufferEPv(
    QPlatformSharedGraphicsCache *self,
    void *bufferId) {
  return self->eglImageForBuffer(bufferId);
}

//  void QPlatformSharedGraphicsCache::itemsMissing(const QByteArray
//      &cacheId, const QList<quint32> &itemIds)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QPlatformSharedGraphicsCache12itemsMissingERK10QByteArrayRK5QListIjE(
    QPlatformSharedGraphicsCache *self,
    const QByteArray *cacheId,
    const QList<quint32> *itemIds) {
  self->itemsMissing(*cacheId, *itemIds);
}

//  void QPlatformSharedGraphicsCache::itemsAvailable(const QByteArray
//      &cacheId, void *bufferId, const QList<quint32> &itemIds, const
//      QList<QPoint> &positionsInBuffer)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QPlatformSharedGraphicsCache14itemsAvailableERK10QByteArrayPvRK5QListIjERKS4_I6QPointE(
    QPlatformSharedGraphicsCache *self,
    const QByteArray *cacheId,
    void *bufferId,
    const QList<quint32> *itemIds,
    const QList<QPoint> *positionsInBuffer) {
  self->itemsAvailable(*cacheId, bufferId, *itemIds, *positionsInBuffer);
}

//  void QPlatformSharedGraphicsCache::itemsInvalidated(const QByteArray
//      &cacheId, const QList<quint32> &itemIds)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QPlatformSharedGraphicsCache16itemsInvalidatedERK10QByteArrayRK5QListIjE(
    QPlatformSharedGraphicsCache *self,
    const QByteArray *cacheId,
    const QList<quint32> *itemIds) {
  self->itemsInvalidated(*cacheId, *itemIds);
}

//  void QPlatformSharedGraphicsCache::itemsUpdated(const QByteArray
//      &cacheId, void *bufferId, const QList<quint32> &itemIds, const
//      QList<QPoint> &positionsInBuffer)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QPlatformSharedGraphicsCache12itemsUpdatedERK10QByteArrayPvRK5QListIjERKS4_I6QPointE(
    QPlatformSharedGraphicsCache *self,
    const QByteArray *cacheId,
    void *bufferId,
    const QList<quint32> *itemIds,
    const QList<QPoint> *positionsInBuffer) {
  self->itemsUpdated(*cacheId, bufferId, *itemIds, *positionsInBuffer);
}

//  a Python function taken by a CuteQPlatformSharedGraphicsCache, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QPlatformSharedGraphicsCache(
    QPlatformSharedGraphicsCache *self,
    const char *key,
    void *call) {
  return static_cast<CuteQPlatformSharedGraphicsCache *>(self)->take(key, call);
}

//  the method list moc wrote for QPlatformSharedGraphicsCache, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QPlatformSharedGraphicsCache() {
  return &QPlatformSharedGraphicsCache::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QPlatformSharedGraphicsCache::QPlatformSharedGraphicsCache(QObject
//      *parent)
extern "C" Q_DECL_EXPORT
QPlatformSharedGraphicsCache *ritual_ZN28QPlatformSharedGraphicsCacheC1EP7QObject(
    QObject *parent) {
  return new CuteQPlatformSharedGraphicsCache(parent);
}
