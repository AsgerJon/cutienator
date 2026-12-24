//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/qmediacapturesession.h, Qt 6.12.0. Changes made here are
//  lost, save 'CuteQMediaCaptureSession', 'CutePlacedQMediaCaptureSession',
//  'ritual_cute_placed_size_QMediaCaptureSession',
//  'ritual_cute_place_QMediaCaptureSession', written by hand on 2026-12-24,
//  and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <new>
#include <QtMultimedia/qmediacapturesession.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QMediaCaptureSession that Python can take functions over in. Every QMediaCaptureSession
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQMediaCaptureSessionCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQMediaCaptureSessionCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQMediaCaptureSessionCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQMediaCaptureSessionCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQMediaCaptureSessionCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQMediaCaptureSessionCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQMediaCaptureSessionCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQMediaCaptureSession : public QMediaCaptureSession {
public:
  using QMediaCaptureSession::QMediaCaptureSession;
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
      CuteQMediaCaptureSessionCall0 cuteCall = reinterpret_cast<CuteQMediaCaptureSessionCall0>(taken[0]);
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
      CuteQMediaCaptureSessionCall1 cuteCall = reinterpret_cast<CuteQMediaCaptureSessionCall1>(taken[1]);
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
      CuteQMediaCaptureSessionCall2 cuteCall = reinterpret_cast<CuteQMediaCaptureSessionCall2>(taken[2]);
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
      CuteQMediaCaptureSessionCall3 cuteCall = reinterpret_cast<CuteQMediaCaptureSessionCall3>(taken[3]);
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
      CuteQMediaCaptureSessionCall4 cuteCall = reinterpret_cast<CuteQMediaCaptureSessionCall4>(taken[4]);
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
      CuteQMediaCaptureSessionCall5 cuteCall = reinterpret_cast<CuteQMediaCaptureSessionCall5>(taken[5]);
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
      CuteQMediaCaptureSessionCall6 cuteCall = reinterpret_cast<CuteQMediaCaptureSessionCall6>(taken[6]);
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

  //  By hand on 2026-12-24 (the ledger's P288): the function reading and
  //  writing the properties of the list (cuteMetaProperty of
  //  cute_slot_object), handed over by ritual_cute_set_class_properties.
  bool (*cuteMetaProperty)(QObject *, const QMetaObject *,
                           QMetaObject::Call, int, void **) = nullptr;

  //  The list QML makes for one object that adds something to it, as a
  //  property of 'Page { property int extra }', stands in front of
  //  the list of its class, as for every class moc wrote.
  const QMetaObject *metaObject() const override {
    if (cuteClassMeta && !QObject::d_ptr->metaObject)
      return cuteClassMeta;
    return QMediaCaptureSession::metaObject();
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
    //  By hand on 2026-12-24: the function of the properties, and each
    //  read and write of one handed to it.
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757466) {
      cuteMetaProperty = reinterpret_cast<bool (*)(
          QObject *, const QMetaObject *, QMetaObject::Call, int,
          void **)>(cuteArguments[0]);
      return 1;
    }
    if (cuteClassMeta && cuteMetaProperty
        && cuteMetaProperty(this, cuteClassMeta, cuteKind, cuteIndex,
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
    return QMediaCaptureSession::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QMediaCaptureSession::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK20QMediaCaptureSession10metaObjectEv(
    const QMediaCaptureSession *self) {
  return self->metaObject();
}

//  void *QMediaCaptureSession::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN20QMediaCaptureSession11qt_metacastEPKc(
    QMediaCaptureSession *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QMediaCaptureSession::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN20QMediaCaptureSession11qt_metacallEN11QMetaObject4CallEiPPv(
    QMediaCaptureSession *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QMediaCaptureSession::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN20QMediaCaptureSession2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QMediaCaptureSession::tr(s, c, n));
}

//  QMediaCaptureSession::QMediaCaptureSession(QObject *parent)
extern "C" Q_DECL_EXPORT
QMediaCaptureSession *ritual_ZN20QMediaCaptureSessionC1EP7QObject(
    QObject *parent) {
  return new CuteQMediaCaptureSession(parent);
}

//  By hand on 2026-12-24 (the ledger's P288): an object of a class of
//  Python made in memory QML reserved for it, for a class of Python that
//  is a type of QML. It is to QML what Qt's own 'QQmlPrivate::
//  QQmlElement' is: as it goes, QML lets go of it first, by the function
//  'end' a ritual of QtQml hands over, and its memory is given back
//  without its size, as QML keeps more behind it.
class CutePlacedQMediaCaptureSession final : public CuteQMediaCaptureSession {
public:
  typedef void (*CuteEnd)(QObject *);
  explicit CutePlacedQMediaCaptureSession(CuteEnd end)
      : CuteQMediaCaptureSession(static_cast<QObject *>(nullptr)),
        cuteEnd(end) {}
  ~CutePlacedQMediaCaptureSession() override { cuteEnd(this); }
  static void operator delete(void *memory) { ::operator delete(memory); }
  static void operator delete(void *, void *) {}

private:
  CuteEnd cuteEnd;
};

//  How many bytes such an object takes. Where its QQmlParserStatus
//  begins is written to 'status': -1, as it has none.
extern "C" Q_DECL_EXPORT
int ritual_cute_placed_size_QMediaCaptureSession(int *status) {
  *status = -1;
  return static_cast<int>(sizeof(CutePlacedQMediaCaptureSession));
}

//  Makes one at 'memory' and gives its address.
extern "C" Q_DECL_EXPORT
QMediaCaptureSession *ritual_cute_place_QMediaCaptureSession(
    void *memory,
    void *end) {
  return new (memory) CutePlacedQMediaCaptureSession(
      reinterpret_cast<CutePlacedQMediaCaptureSession::CuteEnd>(end));
}

//  QMediaCaptureSession::~QMediaCaptureSession()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QMediaCaptureSessionD1Ev(QMediaCaptureSession *self) {
  delete self;
}

//  QAudioInput *QMediaCaptureSession::audioInput() const
extern "C" Q_DECL_EXPORT
QAudioInput *ritual_ZNK20QMediaCaptureSession10audioInputEv(
    const QMediaCaptureSession *self) {
  return self->audioInput();
}

//  void QMediaCaptureSession::setAudioInput(QAudioInput *input)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QMediaCaptureSession13setAudioInputEP11QAudioInput(
    QMediaCaptureSession *self,
    QAudioInput *input) {
  self->setAudioInput(input);
}

//  QAudioBufferInput *QMediaCaptureSession::audioBufferInput() const
extern "C" Q_DECL_EXPORT
QAudioBufferInput *ritual_ZNK20QMediaCaptureSession16audioBufferInputEv(
    const QMediaCaptureSession *self) {
  return self->audioBufferInput();
}

//  void QMediaCaptureSession::setAudioBufferInput(QAudioBufferInput *input)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QMediaCaptureSession19setAudioBufferInputEP17QAudioBufferInput(
    QMediaCaptureSession *self,
    QAudioBufferInput *input) {
  self->setAudioBufferInput(input);
}

//  QCamera *QMediaCaptureSession::camera() const
extern "C" Q_DECL_EXPORT
QCamera *ritual_ZNK20QMediaCaptureSession6cameraEv(
    const QMediaCaptureSession *self) {
  return self->camera();
}

//  void QMediaCaptureSession::setCamera(QCamera *camera)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QMediaCaptureSession9setCameraEP7QCamera(
    QMediaCaptureSession *self,
    QCamera *camera) {
  self->setCamera(camera);
}

//  QObject *QMediaCaptureSession::nativeVideoSource() const
extern "C" Q_DECL_EXPORT
QObject *ritual_ZNK20QMediaCaptureSession17nativeVideoSourceEv(
    const QMediaCaptureSession *self) {
  return self->nativeVideoSource();
}

//  void QMediaCaptureSession::setNativeVideoSource(QObject *videoSource)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QMediaCaptureSession20setNativeVideoSourceEP7QObject(
    QMediaCaptureSession *self,
    QObject *videoSource) {
  self->setNativeVideoSource(videoSource);
}

//  QImageCapture *QMediaCaptureSession::imageCapture()
extern "C" Q_DECL_EXPORT
QImageCapture *ritual_ZN20QMediaCaptureSession12imageCaptureEv(
    QMediaCaptureSession *self) {
  return self->imageCapture();
}

//  void QMediaCaptureSession::setImageCapture(QImageCapture *imageCapture)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QMediaCaptureSession15setImageCaptureEP13QImageCapture(
    QMediaCaptureSession *self,
    QImageCapture *imageCapture) {
  self->setImageCapture(imageCapture);
}

//  QScreenCapture *QMediaCaptureSession::screenCapture()
extern "C" Q_DECL_EXPORT
QScreenCapture *ritual_ZN20QMediaCaptureSession13screenCaptureEv(
    QMediaCaptureSession *self) {
  return self->screenCapture();
}

//  void QMediaCaptureSession::setScreenCapture(QScreenCapture
//      *screenCapture)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QMediaCaptureSession16setScreenCaptureEP14QScreenCapture(
    QMediaCaptureSession *self,
    QScreenCapture *screenCapture) {
  self->setScreenCapture(screenCapture);
}

//  QWindowCapture *QMediaCaptureSession::windowCapture()
extern "C" Q_DECL_EXPORT
QWindowCapture *ritual_ZN20QMediaCaptureSession13windowCaptureEv(
    QMediaCaptureSession *self) {
  return self->windowCapture();
}

//  void QMediaCaptureSession::setWindowCapture(QWindowCapture
//      *windowCapture)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QMediaCaptureSession16setWindowCaptureEP14QWindowCapture(
    QMediaCaptureSession *self,
    QWindowCapture *windowCapture) {
  self->setWindowCapture(windowCapture);
}

//  QVideoFrameInput *QMediaCaptureSession::videoFrameInput() const
extern "C" Q_DECL_EXPORT
QVideoFrameInput *ritual_ZNK20QMediaCaptureSession15videoFrameInputEv(
    const QMediaCaptureSession *self) {
  return self->videoFrameInput();
}

//  void QMediaCaptureSession::setVideoFrameInput(QVideoFrameInput *input)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QMediaCaptureSession18setVideoFrameInputEP16QVideoFrameInput(
    QMediaCaptureSession *self,
    QVideoFrameInput *input) {
  self->setVideoFrameInput(input);
}

//  QMediaRecorder *QMediaCaptureSession::recorder()
extern "C" Q_DECL_EXPORT
QMediaRecorder *ritual_ZN20QMediaCaptureSession8recorderEv(
    QMediaCaptureSession *self) {
  return self->recorder();
}

//  void QMediaCaptureSession::setRecorder(QMediaRecorder *recorder)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QMediaCaptureSession11setRecorderEP14QMediaRecorder(
    QMediaCaptureSession *self,
    QMediaRecorder *recorder) {
  self->setRecorder(recorder);
}

//  void QMediaCaptureSession::setVideoOutput(QObject *output)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QMediaCaptureSession14setVideoOutputEP7QObject(
    QMediaCaptureSession *self,
    QObject *output) {
  self->setVideoOutput(output);
}

//  QObject *QMediaCaptureSession::videoOutput() const
extern "C" Q_DECL_EXPORT
QObject *ritual_ZNK20QMediaCaptureSession11videoOutputEv(
    const QMediaCaptureSession *self) {
  return self->videoOutput();
}

//  void QMediaCaptureSession::setVideoSink(QVideoSink *sink)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QMediaCaptureSession12setVideoSinkEP10QVideoSink(
    QMediaCaptureSession *self,
    QVideoSink *sink) {
  self->setVideoSink(sink);
}

//  QVideoSink *QMediaCaptureSession::videoSink() const
extern "C" Q_DECL_EXPORT
QVideoSink *ritual_ZNK20QMediaCaptureSession9videoSinkEv(
    const QMediaCaptureSession *self) {
  return self->videoSink();
}

//  void QMediaCaptureSession::setAudioOutput(QAudioOutput *output)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QMediaCaptureSession14setAudioOutputEP12QAudioOutput(
    QMediaCaptureSession *self,
    QAudioOutput *output) {
  self->setAudioOutput(output);
}

//  QAudioOutput *QMediaCaptureSession::audioOutput() const
extern "C" Q_DECL_EXPORT
QAudioOutput *ritual_ZNK20QMediaCaptureSession11audioOutputEv(
    const QMediaCaptureSession *self) {
  return self->audioOutput();
}

//  void QMediaCaptureSession::audioInputChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QMediaCaptureSession17audioInputChangedEv(
    QMediaCaptureSession *self) {
  self->audioInputChanged();
}

//  void QMediaCaptureSession::audioBufferInputChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QMediaCaptureSession23audioBufferInputChangedEv(
    QMediaCaptureSession *self) {
  self->audioBufferInputChanged();
}

//  void QMediaCaptureSession::cameraChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QMediaCaptureSession13cameraChangedEv(
    QMediaCaptureSession *self) {
  self->cameraChanged();
}

//  void QMediaCaptureSession::nativeVideoSourceChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QMediaCaptureSession24nativeVideoSourceChangedEv(
    QMediaCaptureSession *self) {
  self->nativeVideoSourceChanged();
}

//  void QMediaCaptureSession::screenCaptureChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QMediaCaptureSession20screenCaptureChangedEv(
    QMediaCaptureSession *self) {
  self->screenCaptureChanged();
}

//  void QMediaCaptureSession::windowCaptureChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QMediaCaptureSession20windowCaptureChangedEv(
    QMediaCaptureSession *self) {
  self->windowCaptureChanged();
}

//  void QMediaCaptureSession::videoFrameInputChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QMediaCaptureSession22videoFrameInputChangedEv(
    QMediaCaptureSession *self) {
  self->videoFrameInputChanged();
}

//  void QMediaCaptureSession::imageCaptureChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QMediaCaptureSession19imageCaptureChangedEv(
    QMediaCaptureSession *self) {
  self->imageCaptureChanged();
}

//  void QMediaCaptureSession::recorderChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QMediaCaptureSession15recorderChangedEv(
    QMediaCaptureSession *self) {
  self->recorderChanged();
}

//  void QMediaCaptureSession::videoOutputChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QMediaCaptureSession18videoOutputChangedEv(
    QMediaCaptureSession *self) {
  self->videoOutputChanged();
}

//  void QMediaCaptureSession::audioOutputChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QMediaCaptureSession18audioOutputChangedEv(
    QMediaCaptureSession *self) {
  self->audioOutputChanged();
}

//  a Python function taken by a CuteQMediaCaptureSession, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QMediaCaptureSession(
    QMediaCaptureSession *self,
    const char *key,
    void *call) {
  return static_cast<CuteQMediaCaptureSession *>(self)->take(key, call);
}

//  the method list moc wrote for QMediaCaptureSession, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QMediaCaptureSession() {
  return &QMediaCaptureSession::staticMetaObject;
}

//  Written by hand on 2026-12-17; see bin/dev_tooling/by_hand.txt.
//  QPlatformMediaCaptureSession *QMediaCaptureSession::platformSession()
//      const
extern "C" Q_DECL_EXPORT
QPlatformMediaCaptureSession *ritual_cute_media_capture_session_platform(
    const QMediaCaptureSession *self) {
  return self->platformSession();
}
