//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/qscreencapture.h, Qt 6.12.0. Changes made here are lost,
//  save the look at some properties ('cuteChecked'), written by hand on
//  2026-12-23, and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <QtMultimedia/qscreencapture.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <optional>

//  A QScreenCapture that Python can take functions over in. Every QScreenCapture
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQScreenCaptureCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQScreenCaptureCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQScreenCaptureCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQScreenCaptureCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQScreenCaptureCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQScreenCaptureCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQScreenCaptureCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQScreenCapture : public QScreenCapture {
public:
  using QScreenCapture::QScreenCapture;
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
      int handled = 0;
      CuteQScreenCaptureCall0 call = reinterpret_cast<CuteQScreenCaptureCall0>(taken[0]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteQScreenCaptureCall1 call = reinterpret_cast<CuteQScreenCaptureCall1>(taken[1]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQScreenCaptureCall2 call = reinterpret_cast<CuteQScreenCaptureCall2>(taken[2]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQScreenCaptureCall3 call = reinterpret_cast<CuteQScreenCaptureCall3>(taken[3]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQScreenCaptureCall4 call = reinterpret_cast<CuteQScreenCaptureCall4>(taken[4]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[5]) {
      int handled = 0;
      CuteQScreenCaptureCall5 call = reinterpret_cast<CuteQScreenCaptureCall5>(taken[5]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int handled = 0;
      CuteQScreenCaptureCall6 call = reinterpret_cast<CuteQScreenCaptureCall6>(taken[6]);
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
  //  By hand on 2026-12-23 (the ledger's P250): what asks the cute class
  //  before Qt reads or writes some properties, and the list of these; see
  //  'cuteCheckedProperty' of cute_slot_object.
  bool (*cuteChecked)(QObject *, const void *, QMetaObject::Call, int,
                      void **) = nullptr;
  const void *cuteCheckedList = nullptr;

  const QMetaObject *metaObject() const override {
    return cuteClassMeta ? cuteClassMeta : QScreenCapture::metaObject();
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
    //  By hand on 2026-12-23: that function and its list, and each read
    //  and write of a property handed to it.
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757467) {
      cuteChecked = reinterpret_cast<bool (*)(
          QObject *, const void *, QMetaObject::Call, int, void **)>(
          cuteArguments[0]);
      cuteCheckedList = cuteArguments[1];
      return 1;
    }
    if (cuteChecked
        && cuteChecked(this, cuteCheckedList, cuteKind, cuteIndex,
                       cuteArguments))
      return -1;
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
    return QScreenCapture::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QScreenCapture::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK14QScreenCapture10metaObjectEv(
    const QScreenCapture *self) {
  return self->metaObject();
}

//  void *QScreenCapture::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN14QScreenCapture11qt_metacastEPKc(
    QScreenCapture *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QScreenCapture::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN14QScreenCapture11qt_metacallEN11QMetaObject4CallEiPPv(
    QScreenCapture *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QScreenCapture::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN14QScreenCapture2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QScreenCapture::tr(s, c, n));
}

//  QScreenCapture::QScreenCapture(QObject *parent)
extern "C" Q_DECL_EXPORT
QScreenCapture *ritual_ZN14QScreenCaptureC1EP7QObject(QObject *parent) {
  return new CuteQScreenCapture(parent);
}

//  QScreenCapture::~QScreenCapture()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QScreenCaptureD1Ev(QScreenCapture *self) {
  delete self;
}

//  QMediaCaptureSession *QScreenCapture::captureSession() const
extern "C" Q_DECL_EXPORT
QMediaCaptureSession *ritual_ZNK14QScreenCapture14captureSessionEv(
    const QScreenCapture *self) {
  return self->captureSession();
}

//  void QScreenCapture::setScreen(QScreen *screen)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QScreenCapture9setScreenEP7QScreen(
    QScreenCapture *self,
    QScreen *screen) {
  self->setScreen(screen);
}

//  QScreen *QScreenCapture::screen() const
extern "C" Q_DECL_EXPORT
QScreen *ritual_ZNK14QScreenCapture6screenEv(const QScreenCapture *self) {
  return self->screen();
}

//  bool QScreenCapture::isActive() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14QScreenCapture8isActiveEv(const QScreenCapture *self) {
  return self->isActive();
}

//  Error QScreenCapture::error() const
extern "C" Q_DECL_EXPORT
QScreenCapture::Error ritual_ZNK14QScreenCapture5errorEv(
    const QScreenCapture *self) {
  return self->error();
}

//  QString QScreenCapture::errorString() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK14QScreenCapture11errorStringEv(
    const QScreenCapture *self) {
  return new QString(self->errorString());
}

//  void QScreenCapture::setMaximumFrameRate(std::optional<qreal> frameRate)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QScreenCapture19setMaximumFrameRateESt8optionalIdE(
    QScreenCapture *self,
    const double *frameRate) {
  self->setMaximumFrameRate(
      frameRate ? std::optional<qreal>(static_cast<qreal>(*frameRate)) : std::optional<qreal>());
}

//  std::optional<qreal> QScreenCapture::maximumFrameRate() const
extern "C" Q_DECL_EXPORT
double *ritual_ZNK14QScreenCapture16maximumFrameRateEv(
    const QScreenCapture *self) {
  static thread_local double held;
  return [](const std::optional<qreal> &given) -> double * {
    if (!given) return nullptr;
    held = static_cast<double>(*given);
    return &held;
  }(
      self->maximumFrameRate());
}

//  void QScreenCapture::setActive(bool active)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QScreenCapture9setActiveEb(
    QScreenCapture *self,
    bool active) {
  self->setActive(active);
}

//  void QScreenCapture::start()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QScreenCapture5startEv(QScreenCapture *self) {
  self->start();
}

//  void QScreenCapture::stop()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QScreenCapture4stopEv(QScreenCapture *self) {
  self->stop();
}

//  void QScreenCapture::activeChanged(bool a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QScreenCapture13activeChangedEb(
    QScreenCapture *self,
    bool a0) {
  self->activeChanged(a0);
}

//  void QScreenCapture::errorChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QScreenCapture12errorChangedEv(QScreenCapture *self) {
  self->errorChanged();
}

//  void QScreenCapture::screenChanged(QScreen *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QScreenCapture13screenChangedEP7QScreen(
    QScreenCapture *self,
    QScreen *a0) {
  self->screenChanged(a0);
}

//  void QScreenCapture::errorOccurred(QScreenCapture::Error error, const
//      QString &errorString)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QScreenCapture13errorOccurredENS_5ErrorERK7QString(
    QScreenCapture *self,
    QScreenCapture::Error error,
    const QString *errorString) {
  self->errorOccurred(error, *errorString);
}

//  void QScreenCapture::maximumFrameRateChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QScreenCapture23maximumFrameRateChangedEv(
    QScreenCapture *self) {
  self->maximumFrameRateChanged();
}





//  a Python function taken by a CuteQScreenCapture, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QScreenCapture(
    QScreenCapture *self,
    const char *key,
    void *call) {
  return static_cast<CuteQScreenCapture *>(self)->take(key, call);
}

//  the method list moc wrote for QScreenCapture, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QScreenCapture() {
  return &QScreenCapture::staticMetaObject;
}

//  a std::optional<qreal> a ritual of QScreenCapture gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QScreenCapture__std_optional_qreal(
    std::optional<qreal> *self) {
  delete self;
}
