//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qmovie.h, Qt 6.12.0. Changes made here are lost, save what
//  'setDevice' and the constructor taking a device do beside Qt's own,
//  written by hand on 2026-12-23, and kept by hand; see
//  bin/dev_tooling/by_hand.txt.
#include <QtGui/qtguiglobal.h>
#if QT_CONFIG(movie)
#if QT_CONFIG(movie)
#include <QtGui/qmovie.h>
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>
#include <QtGui/qcolor.h>
#include <QtCore/qrect.h>
#include <QtGui/qimage.h>
#include <QtGui/qpixmap.h>
#include <QtCore/qsize.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>
#include <QtCore/qiodevice.h>

//  By hand on 2026-12-23 (the ledger's P251): Qt reads its pictures through
//  the address of a device that is gone, also as its timer ends.
static QMovie *cuteFollowDevice(QMovie *self, QIODevice *device) {
  if (device)
    QObject::connect(
        device, &QObject::destroyed, self,
        [self, device] {
          if (self->device() != device)
            return;
          self->stop();
          self->setDevice(nullptr);
        },
        Qt::DirectConnection);
  return self;
}
#include <QtCore/QBindable>
#include <QtGui/QMovie>

//  A QMovie that Python can take functions over in. Every QMovie
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQMovieCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQMovieCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQMovieCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQMovieCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQMovieCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQMovieCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQMovieCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQMovie : public QMovie {
public:
  using QMovie::QMovie;
  void *taken[7] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQMovieCall0 cuteCall = reinterpret_cast<CuteQMovieCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQMovieCall1 cuteCall = reinterpret_cast<CuteQMovieCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQMovieCall2 cuteCall = reinterpret_cast<CuteQMovieCall2>(taken[2]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQMovieCall3 cuteCall = reinterpret_cast<CuteQMovieCall3>(taken[3]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQMovieCall4 cuteCall = reinterpret_cast<CuteQMovieCall4>(taken[4]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQMovieCall5 cuteCall = reinterpret_cast<CuteQMovieCall5>(taken[5]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQMovieCall6 cuteCall = reinterpret_cast<CuteQMovieCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QMovie::metaObject();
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
    return QMovie::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QMovie::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK6QMovie10metaObjectEv(const QMovie *self) {
  return self->metaObject();
}

//  void *QMovie::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN6QMovie11qt_metacastEPKc(QMovie *self, const char *a0) {
  return self->qt_metacast(a0);
}

//  int QMovie::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN6QMovie11qt_metacallEN11QMetaObject4CallEiPPv(
    QMovie *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QMovie::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN6QMovie2trEPKcS1_i(const char *s, const char *c, int n) {
  return new QString(QMovie::tr(s, c, n));
}

//  QMovie::QMovie(QObject *parent)
extern "C" Q_DECL_EXPORT
QMovie *ritual_ZN6QMovieC1EP7QObject(QObject *parent) {
  return new CuteQMovie(parent);
}

//  QMovie::QMovie(QIODevice *device, const QByteArray &format, QObject
//      *parent)
extern "C" Q_DECL_EXPORT
QMovie *ritual_ZN6QMovieC1EP9QIODeviceRK10QByteArrayP7QObject(
    QIODevice *device,
    const QByteArray *format,
    QObject *parent) {
  return cuteFollowDevice(new CuteQMovie(device, *format, parent), device);
}

//  QMovie::QMovie(const QString &fileName, const QByteArray &format, QObject
//      *parent)
extern "C" Q_DECL_EXPORT
QMovie *ritual_ZN6QMovieC1ERK7QStringRK10QByteArrayP7QObject(
    const QString *fileName,
    const QByteArray *format,
    QObject *parent) {
  return new CuteQMovie(*fileName, *format, parent);
}

//  QMovie::~QMovie()
extern "C" Q_DECL_EXPORT
void ritual_ZN6QMovieD1Ev(QMovie *self) {
  delete self;
}

//  QList<QByteArray> QMovie::supportedFormats()
extern "C" Q_DECL_EXPORT
QList<QByteArray> *ritual_ZN6QMovie16supportedFormatsEv() {
  return new QList<QByteArray>(QMovie::supportedFormats());
}

//  void QMovie::setDevice(QIODevice *device)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QMovie9setDeviceEP9QIODevice(
    QMovie *self,
    QIODevice *device) {
  self->setDevice(device);
  cuteFollowDevice(self, device);
}

//  QIODevice *QMovie::device() const
extern "C" Q_DECL_EXPORT
QIODevice *ritual_ZNK6QMovie6deviceEv(const QMovie *self) {
  return self->device();
}

//  void QMovie::setFileName(const QString &fileName)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QMovie11setFileNameERK7QString(
    QMovie *self,
    const QString *fileName) {
  self->setFileName(*fileName);
}

//  QString QMovie::fileName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK6QMovie8fileNameEv(const QMovie *self) {
  return new QString(self->fileName());
}

//  void QMovie::setFormat(const QByteArray &format)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QMovie9setFormatERK10QByteArray(
    QMovie *self,
    const QByteArray *format) {
  self->setFormat(*format);
}

//  QByteArray QMovie::format() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK6QMovie6formatEv(const QMovie *self) {
  return new QByteArray(self->format());
}

//  void QMovie::setBackgroundColor(const QColor &color)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QMovie18setBackgroundColorERK6QColor(
    QMovie *self,
    const QColor *color) {
  self->setBackgroundColor(*color);
}

//  QColor QMovie::backgroundColor() const
extern "C" Q_DECL_EXPORT
QColor *ritual_ZNK6QMovie15backgroundColorEv(const QMovie *self) {
  return new QColor(self->backgroundColor());
}

//  MovieState QMovie::state() const
extern "C" Q_DECL_EXPORT
QMovie::MovieState ritual_ZNK6QMovie5stateEv(const QMovie *self) {
  return self->state();
}

//  QRect QMovie::frameRect() const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK6QMovie9frameRectEv(const QMovie *self) {
  return new QRect(self->frameRect());
}

//  QImage QMovie::currentImage() const
extern "C" Q_DECL_EXPORT
QImage *ritual_ZNK6QMovie12currentImageEv(const QMovie *self) {
  return new QImage(self->currentImage());
}

//  QPixmap QMovie::currentPixmap() const
extern "C" Q_DECL_EXPORT
QPixmap *ritual_ZNK6QMovie13currentPixmapEv(const QMovie *self) {
  return new QPixmap(self->currentPixmap());
}

//  bool QMovie::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK6QMovie7isValidEv(const QMovie *self) {
  return self->isValid();
}

//  QImageReader::ImageReaderError QMovie::lastError() const
extern "C" Q_DECL_EXPORT
QImageReader::ImageReaderError ritual_ZNK6QMovie9lastErrorEv(
    const QMovie *self) {
  return self->lastError();
}

//  QString QMovie::lastErrorString() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK6QMovie15lastErrorStringEv(const QMovie *self) {
  return new QString(self->lastErrorString());
}

//  bool QMovie::jumpToFrame(int frameNumber)
extern "C" Q_DECL_EXPORT
bool ritual_ZN6QMovie11jumpToFrameEi(QMovie *self, int frameNumber) {
  return self->jumpToFrame(frameNumber);
}

//  int QMovie::loopCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK6QMovie9loopCountEv(const QMovie *self) {
  return self->loopCount();
}

//  int QMovie::frameCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK6QMovie10frameCountEv(const QMovie *self) {
  return self->frameCount();
}

//  int QMovie::nextFrameDelay() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK6QMovie14nextFrameDelayEv(const QMovie *self) {
  return self->nextFrameDelay();
}

//  int QMovie::currentFrameNumber() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK6QMovie18currentFrameNumberEv(const QMovie *self) {
  return self->currentFrameNumber();
}

//  int QMovie::speed() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK6QMovie5speedEv(const QMovie *self) {
  return self->speed();
}

//  QBindable<int> QMovie::bindableSpeed()
extern "C" Q_DECL_EXPORT
QBindable<int> *ritual_ZN6QMovie13bindableSpeedEv(QMovie *self) {
  return new QBindable<int>(self->bindableSpeed());
}

//  QSize QMovie::scaledSize()
extern "C" Q_DECL_EXPORT
QSize *ritual_ZN6QMovie10scaledSizeEv(QMovie *self) {
  return new QSize(self->scaledSize());
}

//  void QMovie::setScaledSize(const QSize &size)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QMovie13setScaledSizeERK5QSize(
    QMovie *self,
    const QSize *size) {
  self->setScaledSize(*size);
}

//  CacheMode QMovie::cacheMode() const
extern "C" Q_DECL_EXPORT
QMovie::CacheMode ritual_ZNK6QMovie9cacheModeEv(const QMovie *self) {
  return self->cacheMode();
}

//  void QMovie::setCacheMode(CacheMode mode)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QMovie12setCacheModeENS_9CacheModeE(
    QMovie *self,
    QMovie::CacheMode mode) {
  self->setCacheMode(mode);
}

//  QBindable<CacheMode> QMovie::bindableCacheMode()
extern "C" Q_DECL_EXPORT
QBindable<QMovie::CacheMode> *ritual_ZN6QMovie17bindableCacheModeEv(
    QMovie *self) {
  return new QBindable<QMovie::CacheMode>(self->bindableCacheMode());
}

//  void QMovie::started()
extern "C" Q_DECL_EXPORT
void ritual_ZN6QMovie7startedEv(QMovie *self) {
  self->started();
}

//  void QMovie::resized(const QSize &size)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QMovie7resizedERK5QSize(QMovie *self, const QSize *size) {
  self->resized(*size);
}

//  void QMovie::updated(const QRect &rect)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QMovie7updatedERK5QRect(QMovie *self, const QRect *rect) {
  self->updated(*rect);
}

//  void QMovie::stateChanged(QMovie::MovieState state)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QMovie12stateChangedENS_10MovieStateE(
    QMovie *self,
    QMovie::MovieState state) {
  self->stateChanged(state);
}

//  void QMovie::error(QImageReader::ImageReaderError error)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QMovie5errorEN12QImageReader16ImageReaderErrorE(
    QMovie *self,
    QImageReader::ImageReaderError error) {
  self->error(error);
}

//  void QMovie::finished()
extern "C" Q_DECL_EXPORT
void ritual_ZN6QMovie8finishedEv(QMovie *self) {
  self->finished();
}

//  void QMovie::frameChanged(int frameNumber)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QMovie12frameChangedEi(QMovie *self, int frameNumber) {
  self->frameChanged(frameNumber);
}

//  void QMovie::start()
extern "C" Q_DECL_EXPORT
void ritual_ZN6QMovie5startEv(QMovie *self) {
  self->start();
}

//  bool QMovie::jumpToNextFrame()
extern "C" Q_DECL_EXPORT
bool ritual_ZN6QMovie15jumpToNextFrameEv(QMovie *self) {
  return self->jumpToNextFrame();
}

//  void QMovie::setPaused(bool paused)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QMovie9setPausedEb(QMovie *self, bool paused) {
  self->setPaused(paused);
}

//  void QMovie::stop()
extern "C" Q_DECL_EXPORT
void ritual_ZN6QMovie4stopEv(QMovie *self) {
  self->stop();
}

//  void QMovie::setSpeed(int percentSpeed)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QMovie8setSpeedEi(QMovie *self, int percentSpeed) {
  self->setSpeed(percentSpeed);
}

//  a Python function taken by a CuteQMovie, for the function named by the
//      key
extern "C" Q_DECL_EXPORT
bool ritual_take_QMovie(QMovie *self, const char *key, void *call) {
  return static_cast<CuteQMovie *>(self)->take(key, call);
}

//  the method list moc wrote for QMovie, for the extra method lists of the
//      classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QMovie() {
  return &QMovie::staticMetaObject;
}

//  a QBindable<int> a ritual of QMovie gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QMovie__QBindable_int(QBindable<int> *self) {
  delete self;
}

//  a QBindable<QMovie::CacheMode> a ritual of QMovie gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QMovie__QBindable_QMovie_CacheMode(
    QBindable<QMovie::CacheMode> *self) {
  delete self;
}

#endif  // QT_CONFIG(movie)
#endif  // QT_CONFIG(movie)
