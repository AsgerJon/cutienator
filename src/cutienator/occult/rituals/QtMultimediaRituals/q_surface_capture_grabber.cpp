//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/private/qsurfacecapturegrabber_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtMultimedia/6.12.0/QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/6.12.0/QtMultimedia/private/qsurfacecapturegrabber_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtMultimedia/qvideoframe.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <optional>

//  Only a class built on QSurfaceCaptureGrabber may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQSurfaceCaptureGrabber : QSurfaceCaptureGrabber {
  using QSurfaceCaptureGrabber::initializeGrabbingContext;
  using QSurfaceCaptureGrabber::finalizeGrabbingContext;
};

//  A QSurfaceCaptureGrabber that Python can take functions over in. Every QSurfaceCaptureGrabber
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef const QVideoFrame * (*CuteQSurfaceCaptureGrabberCall0)(const void *, int *);
typedef void (*CuteQSurfaceCaptureGrabberCall1)(const void *, int *);
typedef void (*CuteQSurfaceCaptureGrabberCall2)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQSurfaceCaptureGrabberCall3)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQSurfaceCaptureGrabberCall4)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSurfaceCaptureGrabberCall5)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSurfaceCaptureGrabberCall6)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSurfaceCaptureGrabberCall7)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSurfaceCaptureGrabberCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSurfaceCaptureGrabberCall9)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQSurfaceCaptureGrabber : public QSurfaceCaptureGrabber {
public:
  using QSurfaceCaptureGrabber::QSurfaceCaptureGrabber;
  void *taken[10] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN22QSurfaceCaptureGrabber9grabFrameEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QSurfaceCaptureGrabber25initializeGrabbingContextEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QSurfaceCaptureGrabber23finalizeGrabbingContextEv")) {
      taken[2] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  QVideoFrame QSurfaceCaptureGrabber::grabFrame()
  QVideoFrame grabFrame() override {
    if (taken[0]) {
      int handled = 0;
      CuteQSurfaceCaptureGrabberCall0 call = reinterpret_cast<CuteQSurfaceCaptureGrabberCall0>(taken[0]);
      const QVideoFrame * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return {};
  }

  //  void QSurfaceCaptureGrabber::initializeGrabbingContext()
  void initializeGrabbingContext() override {
    if (taken[1]) {
      int handled = 0;
      CuteQSurfaceCaptureGrabberCall1 call = reinterpret_cast<CuteQSurfaceCaptureGrabberCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
    QSurfaceCaptureGrabber::initializeGrabbingContext();
  }

  //  void QSurfaceCaptureGrabber::finalizeGrabbingContext()
  void finalizeGrabbingContext() override {
    if (taken[2]) {
      int handled = 0;
      CuteQSurfaceCaptureGrabberCall2 call = reinterpret_cast<CuteQSurfaceCaptureGrabberCall2>(taken[2]);
      call(this, &handled);
      if (handled) return;
    }
    QSurfaceCaptureGrabber::finalizeGrabbingContext();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQSurfaceCaptureGrabberCall3 call = reinterpret_cast<CuteQSurfaceCaptureGrabberCall3>(taken[3]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQSurfaceCaptureGrabberCall4 call = reinterpret_cast<CuteQSurfaceCaptureGrabberCall4>(taken[4]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[5]) {
      int handled = 0;
      CuteQSurfaceCaptureGrabberCall5 call = reinterpret_cast<CuteQSurfaceCaptureGrabberCall5>(taken[5]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[6]) {
      int handled = 0;
      CuteQSurfaceCaptureGrabberCall6 call = reinterpret_cast<CuteQSurfaceCaptureGrabberCall6>(taken[6]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[7]) {
      int handled = 0;
      CuteQSurfaceCaptureGrabberCall7 call = reinterpret_cast<CuteQSurfaceCaptureGrabberCall7>(taken[7]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[8]) {
      int handled = 0;
      CuteQSurfaceCaptureGrabberCall8 call = reinterpret_cast<CuteQSurfaceCaptureGrabberCall8>(taken[8]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[9]) {
      int handled = 0;
      CuteQSurfaceCaptureGrabberCall9 call = reinterpret_cast<CuteQSurfaceCaptureGrabberCall9>(taken[9]);
      call(this, &signal, &handled);
      if (handled) return;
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
    return cuteClassMeta ? cuteClassMeta : QSurfaceCaptureGrabber::metaObject();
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
    return QSurfaceCaptureGrabber::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QSurfaceCaptureGrabber::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK22QSurfaceCaptureGrabber10metaObjectEv(
    const QSurfaceCaptureGrabber *self) {
  return self->metaObject();
}

//  void *QSurfaceCaptureGrabber::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN22QSurfaceCaptureGrabber11qt_metacastEPKc(
    QSurfaceCaptureGrabber *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QSurfaceCaptureGrabber::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN22QSurfaceCaptureGrabber11qt_metacallEN11QMetaObject4CallEiPPv(
    QSurfaceCaptureGrabber *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QSurfaceCaptureGrabber::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN22QSurfaceCaptureGrabber2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QSurfaceCaptureGrabber::tr(s, c, n));
}

//  QSurfaceCaptureGrabber::~QSurfaceCaptureGrabber()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QSurfaceCaptureGrabberD1Ev(QSurfaceCaptureGrabber *self) {
  delete self;
}

//  void QSurfaceCaptureGrabber::start()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QSurfaceCaptureGrabber5startEv(
    QSurfaceCaptureGrabber *self) {
  self->start();
}

//  void QSurfaceCaptureGrabber::stop()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QSurfaceCaptureGrabber4stopEv(QSurfaceCaptureGrabber *self) {
  self->stop();
}

//  void QSurfaceCaptureGrabber::setFrameRate(std::optional<qreal> a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QSurfaceCaptureGrabber12setFrameRateESt8optionalIdE(
    QSurfaceCaptureGrabber *self,
    const double *a0) {
  self->setFrameRate(
      a0 ? std::optional<qreal>(static_cast<qreal>(*a0)) : std::optional<qreal>());
}

//  qreal QSurfaceCaptureGrabber::frameRate() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK22QSurfaceCaptureGrabber9frameRateEv(
    const QSurfaceCaptureGrabber *self) {
  return self->frameRate();
}

//  void QSurfaceCaptureGrabber::frameGrabbed(const QVideoFrame &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QSurfaceCaptureGrabber12frameGrabbedERK11QVideoFrame(
    QSurfaceCaptureGrabber *self,
    const QVideoFrame *a0) {
  self->frameGrabbed(*a0);
}

//  void QSurfaceCaptureGrabber::errorUpdated(QPlatformSurfaceCapture::Error
//      error, const QString &description)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QSurfaceCaptureGrabber12errorUpdatedEN23QPlatformSurfaceCapture5ErrorERK7QString(
    QSurfaceCaptureGrabber *self,
    QPlatformSurfaceCapture::Error error,
    const QString *description) {
  self->errorUpdated(error, *description);
}

//  QSurfaceCaptureGrabber::QSurfaceCaptureGrabber(ThreadPolicy threadPolicy)
extern "C" Q_DECL_EXPORT
QSurfaceCaptureGrabber *ritual_ZN22QSurfaceCaptureGrabberC1ENS_12ThreadPolicyE(
    QSurfaceCaptureGrabber::ThreadPolicy threadPolicy) {
  return new CuteQSurfaceCaptureGrabber(threadPolicy);
}

//  void QSurfaceCaptureGrabber::updateError(QPlatformSurfaceCapture::Error
//      error, const QString &description)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QSurfaceCaptureGrabber11updateErrorEN23QPlatformSurfaceCapture5ErrorERK7QString(
    QSurfaceCaptureGrabber *self,
    QPlatformSurfaceCapture::Error error,
    const QString *description) {
  self->updateError(error, *description);
}

//  QVideoFrame QSurfaceCaptureGrabber::grabFrame()
extern "C" Q_DECL_EXPORT
QVideoFrame *ritual_ZN22QSurfaceCaptureGrabber9grabFrameEv(
    QSurfaceCaptureGrabber *self) {
  return new QVideoFrame(self->grabFrame());
}

//  void QSurfaceCaptureGrabber::updateTimerInterval()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QSurfaceCaptureGrabber19updateTimerIntervalEv(
    QSurfaceCaptureGrabber *self) {
  self->updateTimerInterval();
}

//  void QSurfaceCaptureGrabber::initializeGrabbingContext()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QSurfaceCaptureGrabber25initializeGrabbingContextEv(
    QSurfaceCaptureGrabber *self) {
  self->initializeGrabbingContext();
}

//  void QSurfaceCaptureGrabber::finalizeGrabbingContext()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QSurfaceCaptureGrabber23finalizeGrabbingContextEv(
    QSurfaceCaptureGrabber *self) {
  self->finalizeGrabbingContext();
}

//  bool QSurfaceCaptureGrabber::isGrabbingContextInitialized() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK22QSurfaceCaptureGrabber28isGrabbingContextInitializedEv(
    const QSurfaceCaptureGrabber *self) {
  return self->isGrabbingContextInitialized();
}

//  void QSurfaceCaptureGrabber::injectContextToGrabbingThread(QObject
//      *context)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QSurfaceCaptureGrabber29injectContextToGrabbingThreadEP7QObject(
    QSurfaceCaptureGrabber *self,
    QObject *context) {
  self->injectContextToGrabbingThread(context);
}

//  a Python function taken by a CuteQSurfaceCaptureGrabber, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSurfaceCaptureGrabber(
    QSurfaceCaptureGrabber *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSurfaceCaptureGrabber *>(self)->take(key, call);
}

//  the method list moc wrote for QSurfaceCaptureGrabber, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QSurfaceCaptureGrabber() {
  return &QSurfaceCaptureGrabber::staticMetaObject;
}

//  void QSurfaceCaptureGrabber::initializeGrabbingContext()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN22QSurfaceCaptureGrabber25initializeGrabbingContextEv(
    QSurfaceCaptureGrabber *self) {
  static_cast<OwnQSurfaceCaptureGrabber *>(self)->OwnQSurfaceCaptureGrabber::initializeGrabbingContext();
}

//  void QSurfaceCaptureGrabber::finalizeGrabbingContext()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN22QSurfaceCaptureGrabber23finalizeGrabbingContextEv(
    QSurfaceCaptureGrabber *self) {
  static_cast<OwnQSurfaceCaptureGrabber *>(self)->OwnQSurfaceCaptureGrabber::finalizeGrabbingContext();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member qreal QSurfaceCaptureGrabber::m_rate
extern "C" Q_DECL_EXPORT
qreal ritual_get_22QSurfaceCaptureGrabber6m_rate(
    QSurfaceCaptureGrabber *self) {
  return self->m_rate;
}

//  writes the data member qreal QSurfaceCaptureGrabber::m_rate
extern "C" Q_DECL_EXPORT
void ritual_set_22QSurfaceCaptureGrabber6m_rate(
    QSurfaceCaptureGrabber *self,
    qreal value) {
  self->m_rate = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  reads the data member std::optional<QPlatformSurfaceCapture::Error>
//      QSurfaceCaptureGrabber::m_prevError
extern "C" Q_DECL_EXPORT
long long *ritual_get_22QSurfaceCaptureGrabber11m_prevError(
    QSurfaceCaptureGrabber *self) {
  static thread_local long long held;
  return [](const std::optional<QPlatformSurfaceCapture::Error> &given) -> long long * {
    if (!given) return nullptr;
    held = static_cast<long long>(*given);
    return &held;
  }(self->m_prevError);
}

//  writes the data member std::optional<QPlatformSurfaceCapture::Error>
//      QSurfaceCaptureGrabber::m_prevError
extern "C" Q_DECL_EXPORT
void ritual_set_22QSurfaceCaptureGrabber11m_prevError(
    QSurfaceCaptureGrabber *self,
    const long long *value) {
  self->m_prevError = value ? std::optional<QPlatformSurfaceCapture::Error>(static_cast<QPlatformSurfaceCapture::Error>(*value)) : std::optional<QPlatformSurfaceCapture::Error>();
}
