//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/qmediarecorder.h, Qt 6.12.0. Edited by hand on 2026-12-15:
//  ritual_cute_media_recorder_platform added, for
//  QMediaRecorder.platformRecoder, which gives a QPlatformMediaRecorder, an
//  eldritch class. Kept as it is when RitualGenerator writes the file again.
//  Edited by hand on 2026-12-24 (the ledger's P288): 'CuteQMediaRecorder',
//  'CutePlacedQMediaRecorder', 'ritual_cute_placed_size_QMediaRecorder',
//  'ritual_cute_place_QMediaRecorder'.
#include <new>
#include <QtMultimedia/qmediarecorder.h>
#include <QtCore/qstring.h>
#include <QtCore/qurl.h>
#include <QtMultimedia/qmediaformat.h>
#include <QtCore/qsize.h>
#include <QtMultimedia/qmediametadata.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QMediaRecorder that Python can take functions over in. Every QMediaRecorder
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQMediaRecorderCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQMediaRecorderCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQMediaRecorderCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQMediaRecorderCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQMediaRecorderCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQMediaRecorderCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQMediaRecorderCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQMediaRecorder : public QMediaRecorder {
public:
  using QMediaRecorder::QMediaRecorder;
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
      CuteQMediaRecorderCall0 cuteCall = reinterpret_cast<CuteQMediaRecorderCall0>(taken[0]);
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
      CuteQMediaRecorderCall1 cuteCall = reinterpret_cast<CuteQMediaRecorderCall1>(taken[1]);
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
      CuteQMediaRecorderCall2 cuteCall = reinterpret_cast<CuteQMediaRecorderCall2>(taken[2]);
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
      CuteQMediaRecorderCall3 cuteCall = reinterpret_cast<CuteQMediaRecorderCall3>(taken[3]);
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
      CuteQMediaRecorderCall4 cuteCall = reinterpret_cast<CuteQMediaRecorderCall4>(taken[4]);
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
      CuteQMediaRecorderCall5 cuteCall = reinterpret_cast<CuteQMediaRecorderCall5>(taken[5]);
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
      CuteQMediaRecorderCall6 cuteCall = reinterpret_cast<CuteQMediaRecorderCall6>(taken[6]);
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
    return QMediaRecorder::metaObject();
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
    return QMediaRecorder::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QMediaRecorder::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK14QMediaRecorder10metaObjectEv(
    const QMediaRecorder *self) {
  return self->metaObject();
}

//  void *QMediaRecorder::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN14QMediaRecorder11qt_metacastEPKc(
    QMediaRecorder *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QMediaRecorder::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN14QMediaRecorder11qt_metacallEN11QMetaObject4CallEiPPv(
    QMediaRecorder *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QMediaRecorder::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN14QMediaRecorder2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QMediaRecorder::tr(s, c, n));
}

//  QMediaRecorder::QMediaRecorder(QObject *parent)
extern "C" Q_DECL_EXPORT
QMediaRecorder *ritual_ZN14QMediaRecorderC1EP7QObject(QObject *parent) {
  return new CuteQMediaRecorder(parent);
}

//  By hand on 2026-12-24 (the ledger's P288): an object of a class of
//  Python made in memory QML reserved for it, for a class of Python that
//  is a type of QML. It is to QML what Qt's own 'QQmlPrivate::
//  QQmlElement' is: as it goes, QML lets go of it first, by the function
//  'end' a ritual of QtQml hands over, and its memory is given back
//  without its size, as QML keeps more behind it.
class CutePlacedQMediaRecorder final : public CuteQMediaRecorder {
public:
  typedef void (*CuteEnd)(QObject *);
  explicit CutePlacedQMediaRecorder(CuteEnd end)
      : CuteQMediaRecorder(static_cast<QObject *>(nullptr)),
        cuteEnd(end) {}
  ~CutePlacedQMediaRecorder() override { cuteEnd(this); }
  static void operator delete(void *memory) { ::operator delete(memory); }
  static void operator delete(void *, void *) {}

private:
  CuteEnd cuteEnd;
};

//  How many bytes such an object takes. Where its QQmlParserStatus
//  begins is written to 'status': -1, as it has none.
extern "C" Q_DECL_EXPORT
int ritual_cute_placed_size_QMediaRecorder(int *status) {
  *status = -1;
  return static_cast<int>(sizeof(CutePlacedQMediaRecorder));
}

//  Makes one at 'memory' and gives its address.
extern "C" Q_DECL_EXPORT
QMediaRecorder *ritual_cute_place_QMediaRecorder(
    void *memory,
    void *end) {
  return new (memory) CutePlacedQMediaRecorder(
      reinterpret_cast<CutePlacedQMediaRecorder::CuteEnd>(end));
}

//  QMediaRecorder::~QMediaRecorder()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QMediaRecorderD1Ev(QMediaRecorder *self) {
  delete self;
}

//  bool QMediaRecorder::isAvailable() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14QMediaRecorder11isAvailableEv(const QMediaRecorder *self) {
  return self->isAvailable();
}

//  QUrl QMediaRecorder::outputLocation() const
extern "C" Q_DECL_EXPORT
QUrl *ritual_ZNK14QMediaRecorder14outputLocationEv(
    const QMediaRecorder *self) {
  return new QUrl(self->outputLocation());
}

//  void QMediaRecorder::setOutputLocation(const QUrl &location)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QMediaRecorder17setOutputLocationERK4QUrl(
    QMediaRecorder *self,
    const QUrl *location) {
  self->setOutputLocation(*location);
}

//  void QMediaRecorder::setOutputDevice(QIODevice *device)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QMediaRecorder15setOutputDeviceEP9QIODevice(
    QMediaRecorder *self,
    QIODevice *device) {
  self->setOutputDevice(device);
}

//  QIODevice *QMediaRecorder::outputDevice() const
extern "C" Q_DECL_EXPORT
QIODevice *ritual_ZNK14QMediaRecorder12outputDeviceEv(
    const QMediaRecorder *self) {
  return self->outputDevice();
}

//  QUrl QMediaRecorder::actualLocation() const
extern "C" Q_DECL_EXPORT
QUrl *ritual_ZNK14QMediaRecorder14actualLocationEv(
    const QMediaRecorder *self) {
  return new QUrl(self->actualLocation());
}

//  RecorderState QMediaRecorder::recorderState() const
extern "C" Q_DECL_EXPORT
QMediaRecorder::RecorderState ritual_ZNK14QMediaRecorder13recorderStateEv(
    const QMediaRecorder *self) {
  return self->recorderState();
}

//  Error QMediaRecorder::error() const
extern "C" Q_DECL_EXPORT
QMediaRecorder::Error ritual_ZNK14QMediaRecorder5errorEv(
    const QMediaRecorder *self) {
  return self->error();
}

//  QString QMediaRecorder::errorString() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK14QMediaRecorder11errorStringEv(
    const QMediaRecorder *self) {
  return new QString(self->errorString());
}

//  qint64 QMediaRecorder::duration() const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK14QMediaRecorder8durationEv(const QMediaRecorder *self) {
  return self->duration();
}

//  QMediaFormat QMediaRecorder::mediaFormat() const
extern "C" Q_DECL_EXPORT
QMediaFormat *ritual_ZNK14QMediaRecorder11mediaFormatEv(
    const QMediaRecorder *self) {
  return new QMediaFormat(self->mediaFormat());
}

//  void QMediaRecorder::setMediaFormat(const QMediaFormat &format)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QMediaRecorder14setMediaFormatERK12QMediaFormat(
    QMediaRecorder *self,
    const QMediaFormat *format) {
  self->setMediaFormat(*format);
}

//  EncodingMode QMediaRecorder::encodingMode() const
extern "C" Q_DECL_EXPORT
QMediaRecorder::EncodingMode ritual_ZNK14QMediaRecorder12encodingModeEv(
    const QMediaRecorder *self) {
  return self->encodingMode();
}

//  void QMediaRecorder::setEncodingMode(EncodingMode a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QMediaRecorder15setEncodingModeENS_12EncodingModeE(
    QMediaRecorder *self,
    QMediaRecorder::EncodingMode a0) {
  self->setEncodingMode(a0);
}

//  Quality QMediaRecorder::quality() const
extern "C" Q_DECL_EXPORT
QMediaRecorder::Quality ritual_ZNK14QMediaRecorder7qualityEv(
    const QMediaRecorder *self) {
  return self->quality();
}

//  void QMediaRecorder::setQuality(Quality quality)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QMediaRecorder10setQualityENS_7QualityE(
    QMediaRecorder *self,
    QMediaRecorder::Quality quality) {
  self->setQuality(quality);
}

//  QSize QMediaRecorder::videoResolution() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK14QMediaRecorder15videoResolutionEv(
    const QMediaRecorder *self) {
  return new QSize(self->videoResolution());
}

//  void QMediaRecorder::setVideoResolution(const QSize &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QMediaRecorder18setVideoResolutionERK5QSize(
    QMediaRecorder *self,
    const QSize *a0) {
  self->setVideoResolution(*a0);
}

//  void QMediaRecorder::setVideoResolution(int width, int height)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QMediaRecorder18setVideoResolutionEii(
    QMediaRecorder *self,
    int width,
    int height) {
  self->setVideoResolution(width, height);
}

//  qreal QMediaRecorder::videoFrameRate() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK14QMediaRecorder14videoFrameRateEv(
    const QMediaRecorder *self) {
  return self->videoFrameRate();
}

//  void QMediaRecorder::setVideoFrameRate(qreal frameRate)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QMediaRecorder17setVideoFrameRateEd(
    QMediaRecorder *self,
    qreal frameRate) {
  self->setVideoFrameRate(frameRate);
}

//  int QMediaRecorder::videoBitRate() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK14QMediaRecorder12videoBitRateEv(const QMediaRecorder *self) {
  return self->videoBitRate();
}

//  void QMediaRecorder::setVideoBitRate(int bitRate)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QMediaRecorder15setVideoBitRateEi(
    QMediaRecorder *self,
    int bitRate) {
  self->setVideoBitRate(bitRate);
}

//  int QMediaRecorder::audioBitRate() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK14QMediaRecorder12audioBitRateEv(const QMediaRecorder *self) {
  return self->audioBitRate();
}

//  void QMediaRecorder::setAudioBitRate(int bitRate)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QMediaRecorder15setAudioBitRateEi(
    QMediaRecorder *self,
    int bitRate) {
  self->setAudioBitRate(bitRate);
}

//  int QMediaRecorder::audioChannelCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK14QMediaRecorder17audioChannelCountEv(
    const QMediaRecorder *self) {
  return self->audioChannelCount();
}

//  void QMediaRecorder::setAudioChannelCount(int channels)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QMediaRecorder20setAudioChannelCountEi(
    QMediaRecorder *self,
    int channels) {
  self->setAudioChannelCount(channels);
}

//  int QMediaRecorder::audioSampleRate() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK14QMediaRecorder15audioSampleRateEv(
    const QMediaRecorder *self) {
  return self->audioSampleRate();
}

//  void QMediaRecorder::setAudioSampleRate(int sampleRate)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QMediaRecorder18setAudioSampleRateEi(
    QMediaRecorder *self,
    int sampleRate) {
  self->setAudioSampleRate(sampleRate);
}

//  QMediaMetaData QMediaRecorder::metaData() const
extern "C" Q_DECL_EXPORT
QMediaMetaData *ritual_ZNK14QMediaRecorder8metaDataEv(
    const QMediaRecorder *self) {
  return new QMediaMetaData(self->metaData());
}

//  void QMediaRecorder::setMetaData(const QMediaMetaData &metaData)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QMediaRecorder11setMetaDataERK14QMediaMetaData(
    QMediaRecorder *self,
    const QMediaMetaData *metaData) {
  self->setMetaData(*metaData);
}

//  void QMediaRecorder::addMetaData(const QMediaMetaData &metaData)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QMediaRecorder11addMetaDataERK14QMediaMetaData(
    QMediaRecorder *self,
    const QMediaMetaData *metaData) {
  self->addMetaData(*metaData);
}

//  bool QMediaRecorder::autoStop() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14QMediaRecorder8autoStopEv(const QMediaRecorder *self) {
  return self->autoStop();
}

//  void QMediaRecorder::setAutoStop(bool autoStop)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QMediaRecorder11setAutoStopEb(
    QMediaRecorder *self,
    bool autoStop) {
  self->setAutoStop(autoStop);
}

//  QMediaCaptureSession *QMediaRecorder::captureSession() const
extern "C" Q_DECL_EXPORT
QMediaCaptureSession *ritual_ZNK14QMediaRecorder14captureSessionEv(
    const QMediaRecorder *self) {
  return self->captureSession();
}

//  void QMediaRecorder::record()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QMediaRecorder6recordEv(QMediaRecorder *self) {
  self->record();
}

//  void QMediaRecorder::pause()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QMediaRecorder5pauseEv(QMediaRecorder *self) {
  self->pause();
}

//  void QMediaRecorder::stop()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QMediaRecorder4stopEv(QMediaRecorder *self) {
  self->stop();
}

//  void QMediaRecorder::recorderStateChanged(QMediaRecorder::RecorderState
//      state)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QMediaRecorder20recorderStateChangedENS_13RecorderStateE(
    QMediaRecorder *self,
    QMediaRecorder::RecorderState state) {
  self->recorderStateChanged(state);
}

//  void QMediaRecorder::durationChanged(qint64 duration)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QMediaRecorder15durationChangedEx(
    QMediaRecorder *self,
    qint64 duration) {
  self->durationChanged(duration);
}

//  void QMediaRecorder::actualLocationChanged(const QUrl &location)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QMediaRecorder21actualLocationChangedERK4QUrl(
    QMediaRecorder *self,
    const QUrl *location) {
  self->actualLocationChanged(*location);
}

#if QT_DEPRECATED_SINCE(6, 9)
//  void QMediaRecorder::encoderSettingsChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QMediaRecorder22encoderSettingsChangedEv(
    QMediaRecorder *self) {
  self->encoderSettingsChanged();
}
#endif  // QT_DEPRECATED_SINCE(6, 9)

//  void QMediaRecorder::errorOccurred(QMediaRecorder::Error error, const
//      QString &errorString)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QMediaRecorder13errorOccurredENS_5ErrorERK7QString(
    QMediaRecorder *self,
    QMediaRecorder::Error error,
    const QString *errorString) {
  self->errorOccurred(error, *errorString);
}

//  void QMediaRecorder::errorChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QMediaRecorder12errorChangedEv(QMediaRecorder *self) {
  self->errorChanged();
}

//  void QMediaRecorder::metaDataChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QMediaRecorder15metaDataChangedEv(QMediaRecorder *self) {
  self->metaDataChanged();
}

//  void QMediaRecorder::mediaFormatChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QMediaRecorder18mediaFormatChangedEv(QMediaRecorder *self) {
  self->mediaFormatChanged();
}

//  void QMediaRecorder::encodingModeChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QMediaRecorder19encodingModeChangedEv(QMediaRecorder *self) {
  self->encodingModeChanged();
}

//  void QMediaRecorder::qualityChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QMediaRecorder14qualityChangedEv(QMediaRecorder *self) {
  self->qualityChanged();
}

//  void QMediaRecorder::videoResolutionChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QMediaRecorder22videoResolutionChangedEv(
    QMediaRecorder *self) {
  self->videoResolutionChanged();
}

//  void QMediaRecorder::videoFrameRateChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QMediaRecorder21videoFrameRateChangedEv(
    QMediaRecorder *self) {
  self->videoFrameRateChanged();
}

//  void QMediaRecorder::videoBitRateChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QMediaRecorder19videoBitRateChangedEv(QMediaRecorder *self) {
  self->videoBitRateChanged();
}

//  void QMediaRecorder::audioBitRateChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QMediaRecorder19audioBitRateChangedEv(QMediaRecorder *self) {
  self->audioBitRateChanged();
}

//  void QMediaRecorder::audioChannelCountChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QMediaRecorder24audioChannelCountChangedEv(
    QMediaRecorder *self) {
  self->audioChannelCountChanged();
}

//  void QMediaRecorder::audioSampleRateChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QMediaRecorder22audioSampleRateChangedEv(
    QMediaRecorder *self) {
  self->audioSampleRateChanged();
}

//  void QMediaRecorder::autoStopChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QMediaRecorder15autoStopChangedEv(QMediaRecorder *self) {
  self->autoStopChanged();
}

//  a Python function taken by a CuteQMediaRecorder, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QMediaRecorder(
    QMediaRecorder *self,
    const char *key,
    void *call) {
  return static_cast<CuteQMediaRecorder *>(self)->take(key, call);
}

//  the method list moc wrote for QMediaRecorder, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QMediaRecorder() {
  return &QMediaRecorder::staticMetaObject;
}

//  QPlatformMediaRecorder *QMediaRecorder::platformRecoder() const
//  Added by hand on 2026-12-15: QPlatformMediaRecorder is an eldritch
//  class, which Qt hands out here. Its header is not needed for its
//  address.
extern "C" Q_DECL_EXPORT
QPlatformMediaRecorder *ritual_cute_media_recorder_platform(
    const QMediaRecorder *self) {
  return self->platformRecoder();
}
