//  Written by dev_tooling.RitualGenerator from the records of
//  QtTextToSpeech/qtexttospeech.h, Qt 6.12.0. Changes made here are lost,
//  save 'CuteQTextToSpeech', 'CutePlacedQTextToSpeech',
//  'ritual_cute_placed_size_QTextToSpeech',
//  'ritual_cute_place_QTextToSpeech', written by hand on 2026-12-24, and
//  kept by hand; see bin/dev_tooling/by_hand.txt. Edited by hand on
//  2026-12-06: ritual_cute_text_to_speech_synthesize, for
//  QTextToSpeech.synthesize, with the four lines bringing in QByteArray,
//  QAudioBuffer, QAudioFormat and std::shared_ptr for it.
#include <new>
#include <QtTextToSpeech/qtexttospeech.h>
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>
#include <QtCore/qlocale.h>
#include <QtTextToSpeech/qvoice.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <QtCore/qbytearray.h>
#include <QtMultimedia/qaudiobuffer.h>
#include <QtMultimedia/qaudioformat.h>
#include <iterator>
#include <cstring>
#include <memory>

//  A QTextToSpeech that Python can take functions over in. Every QTextToSpeech
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQTextToSpeechCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQTextToSpeechCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTextToSpeechCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTextToSpeechCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTextToSpeechCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTextToSpeechCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTextToSpeechCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQTextToSpeech : public QTextToSpeech {
public:
  using QTextToSpeech::QTextToSpeech;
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
      CuteQTextToSpeechCall0 call = reinterpret_cast<CuteQTextToSpeechCall0>(taken[0]);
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
      CuteQTextToSpeechCall1 call = reinterpret_cast<CuteQTextToSpeechCall1>(taken[1]);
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
      CuteQTextToSpeechCall2 call = reinterpret_cast<CuteQTextToSpeechCall2>(taken[2]);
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
      CuteQTextToSpeechCall3 call = reinterpret_cast<CuteQTextToSpeechCall3>(taken[3]);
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
      CuteQTextToSpeechCall4 call = reinterpret_cast<CuteQTextToSpeechCall4>(taken[4]);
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
      CuteQTextToSpeechCall5 call = reinterpret_cast<CuteQTextToSpeechCall5>(taken[5]);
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
      CuteQTextToSpeechCall6 call = reinterpret_cast<CuteQTextToSpeechCall6>(taken[6]);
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
    return QTextToSpeech::metaObject();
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
    return QTextToSpeech::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QTextToSpeech::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK13QTextToSpeech10metaObjectEv(
    const QTextToSpeech *self) {
  return self->metaObject();
}

//  void *QTextToSpeech::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN13QTextToSpeech11qt_metacastEPKc(
    QTextToSpeech *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QTextToSpeech::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN13QTextToSpeech11qt_metacallEN11QMetaObject4CallEiPPv(
    QTextToSpeech *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QTextToSpeech::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN13QTextToSpeech2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QTextToSpeech::tr(s, c, n));
}



//  QTextToSpeech::QTextToSpeech(QObject *parent)
extern "C" Q_DECL_EXPORT
QTextToSpeech *ritual_ZN13QTextToSpeechC1EP7QObject(QObject *parent) {
  return new CuteQTextToSpeech(parent);
}

//  QTextToSpeech::QTextToSpeech(const QString &engine, QObject *parent)
extern "C" Q_DECL_EXPORT
QTextToSpeech *ritual_ZN13QTextToSpeechC1ERK7QStringP7QObject(
    const QString *engine,
    QObject *parent) {
  return new CuteQTextToSpeech(*engine, parent);
}

//  QTextToSpeech::QTextToSpeech(const QString &engine, const QVariantMap
//      &params, QObject *parent)
extern "C" Q_DECL_EXPORT
QTextToSpeech *ritual_ZN13QTextToSpeechC1ERK7QStringRK4QMapIS0_8QVariantEP7QObject(
    const QString *engine,
    const QMap<QString, QVariant> *params,
    QObject *parent) {
  return new CuteQTextToSpeech(*engine, *params, parent);
}

//  By hand on 2026-12-24 (the ledger's P288): an object of a class of
//  Python made in memory QML reserved for it, for a class of Python that
//  is a type of QML. It is to QML what Qt's own 'QQmlPrivate::
//  QQmlElement' is: as it goes, QML lets go of it first, by the function
//  'end' a ritual of QtQml hands over, and its memory is given back
//  without its size, as QML keeps more behind it.
class CutePlacedQTextToSpeech final : public CuteQTextToSpeech {
public:
  typedef void (*CuteEnd)(QObject *);
  explicit CutePlacedQTextToSpeech(CuteEnd end)
      : CuteQTextToSpeech(static_cast<QObject *>(nullptr)),
        cuteEnd(end) {}
  ~CutePlacedQTextToSpeech() override { cuteEnd(this); }
  static void operator delete(void *memory) { ::operator delete(memory); }
  static void operator delete(void *, void *) {}

private:
  CuteEnd cuteEnd;
};

//  How many bytes such an object takes. Where its QQmlParserStatus
//  begins is written to 'status': -1, as it has none.
extern "C" Q_DECL_EXPORT
int ritual_cute_placed_size_QTextToSpeech(int *status) {
  *status = -1;
  return static_cast<int>(sizeof(CutePlacedQTextToSpeech));
}

//  Makes one at 'memory' and gives its address.
extern "C" Q_DECL_EXPORT
QTextToSpeech *ritual_cute_place_QTextToSpeech(
    void *memory,
    void *end) {
  return new (memory) CutePlacedQTextToSpeech(
      reinterpret_cast<CutePlacedQTextToSpeech::CuteEnd>(end));
}

//  QTextToSpeech::~QTextToSpeech()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QTextToSpeechD1Ev(QTextToSpeech *self) {
  delete self;
}

//  bool QTextToSpeech::setEngine(const QString &engine, const QVariantMap
//      &params)
extern "C" Q_DECL_EXPORT
bool ritual_ZN13QTextToSpeech9setEngineERK7QStringRK4QMapIS0_8QVariantE(
    QTextToSpeech *self,
    const QString *engine,
    const QMap<QString, QVariant> *params) {
  return self->setEngine(*engine, *params);
}

//  QString QTextToSpeech::engine() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK13QTextToSpeech6engineEv(const QTextToSpeech *self) {
  return new QString(self->engine());
}

//  QTextToSpeech::Capabilities QTextToSpeech::engineCapabilities() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13QTextToSpeech18engineCapabilitiesEv(
    const QTextToSpeech *self) {
  return static_cast<int>(self->engineCapabilities().toInt());
}

//  QTextToSpeech::State QTextToSpeech::state() const
extern "C" Q_DECL_EXPORT
QTextToSpeech::State ritual_ZNK13QTextToSpeech5stateEv(
    const QTextToSpeech *self) {
  return self->state();
}

//  QTextToSpeech::ErrorReason QTextToSpeech::errorReason() const
extern "C" Q_DECL_EXPORT
QTextToSpeech::ErrorReason ritual_ZNK13QTextToSpeech11errorReasonEv(
    const QTextToSpeech *self) {
  return self->errorReason();
}

//  QString QTextToSpeech::errorString() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK13QTextToSpeech11errorStringEv(
    const QTextToSpeech *self) {
  return new QString(self->errorString());
}

//  QList<QLocale> QTextToSpeech::availableLocales() const
extern "C" Q_DECL_EXPORT
QList<QLocale> *ritual_ZNK13QTextToSpeech16availableLocalesEv(
    const QTextToSpeech *self) {
  return new QList<QLocale>(self->availableLocales());
}

//  QLocale QTextToSpeech::locale() const
extern "C" Q_DECL_EXPORT
QLocale *ritual_ZNK13QTextToSpeech6localeEv(const QTextToSpeech *self) {
  return new QLocale(self->locale());
}

//  QVoice QTextToSpeech::voice() const
extern "C" Q_DECL_EXPORT
QVoice *ritual_ZNK13QTextToSpeech5voiceEv(const QTextToSpeech *self) {
  return new QVoice(self->voice());
}

//  QList<QVoice> QTextToSpeech::availableVoices() const
extern "C" Q_DECL_EXPORT
QList<QVoice> *ritual_ZNK13QTextToSpeech15availableVoicesEv(
    const QTextToSpeech *self) {
  return new QList<QVoice>(self->availableVoices());
}

//  double QTextToSpeech::rate() const
extern "C" Q_DECL_EXPORT
double ritual_ZNK13QTextToSpeech4rateEv(const QTextToSpeech *self) {
  return self->rate();
}

//  double QTextToSpeech::pitch() const
extern "C" Q_DECL_EXPORT
double ritual_ZNK13QTextToSpeech5pitchEv(const QTextToSpeech *self) {
  return self->pitch();
}

//  double QTextToSpeech::volume() const
extern "C" Q_DECL_EXPORT
double ritual_ZNK13QTextToSpeech6volumeEv(const QTextToSpeech *self) {
  return self->volume();
}

//  QStringList QTextToSpeech::availableEngines()
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZN13QTextToSpeech16availableEnginesEv() {
  return new QList<QString>(QTextToSpeech::availableEngines());
}

//  void QTextToSpeech::say(const QString &text)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QTextToSpeech3sayERK7QString(
    QTextToSpeech *self,
    const QString *text) {
  self->say(*text);
}

//  qsizetype QTextToSpeech::enqueue(const QString &text)
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZN13QTextToSpeech7enqueueERK7QString(
    QTextToSpeech *self,
    const QString *text) {
  return self->enqueue(*text);
}

//  void QTextToSpeech::stop(QTextToSpeech::BoundaryHint boundaryHint)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QTextToSpeech4stopENS_12BoundaryHintE(
    QTextToSpeech *self,
    QTextToSpeech::BoundaryHint boundaryHint) {
  self->stop(boundaryHint);
}

//  void QTextToSpeech::pause(QTextToSpeech::BoundaryHint boundaryHint)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QTextToSpeech5pauseENS_12BoundaryHintE(
    QTextToSpeech *self,
    QTextToSpeech::BoundaryHint boundaryHint) {
  self->pause(boundaryHint);
}

//  void QTextToSpeech::resume()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QTextToSpeech6resumeEv(QTextToSpeech *self) {
  self->resume();
}

//  void QTextToSpeech::setLocale(const QLocale &locale)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QTextToSpeech9setLocaleERK7QLocale(
    QTextToSpeech *self,
    const QLocale *locale) {
  self->setLocale(*locale);
}

//  void QTextToSpeech::setRate(double rate)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QTextToSpeech7setRateEd(QTextToSpeech *self, double rate) {
  self->setRate(rate);
}

//  void QTextToSpeech::setPitch(double pitch)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QTextToSpeech8setPitchEd(QTextToSpeech *self, double pitch) {
  self->setPitch(pitch);
}

//  void QTextToSpeech::setVolume(double volume)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QTextToSpeech9setVolumeEd(
    QTextToSpeech *self,
    double volume) {
  self->setVolume(volume);
}

//  void QTextToSpeech::setVoice(const QVoice &voice)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QTextToSpeech8setVoiceERK6QVoice(
    QTextToSpeech *self,
    const QVoice *voice) {
  self->setVoice(*voice);
}

//  void QTextToSpeech::engineChanged(const QString &engine)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QTextToSpeech13engineChangedERK7QString(
    QTextToSpeech *self,
    const QString *engine) {
  self->engineChanged(*engine);
}

//  void QTextToSpeech::stateChanged(QTextToSpeech::State state)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QTextToSpeech12stateChangedENS_5StateE(
    QTextToSpeech *self,
    QTextToSpeech::State state) {
  self->stateChanged(state);
}

//  void QTextToSpeech::errorOccurred(QTextToSpeech::ErrorReason error, const
//      QString &errorString)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QTextToSpeech13errorOccurredENS_11ErrorReasonERK7QString(
    QTextToSpeech *self,
    QTextToSpeech::ErrorReason error,
    const QString *errorString) {
  self->errorOccurred(error, *errorString);
}

//  void QTextToSpeech::localeChanged(const QLocale &locale)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QTextToSpeech13localeChangedERK7QLocale(
    QTextToSpeech *self,
    const QLocale *locale) {
  self->localeChanged(*locale);
}

//  void QTextToSpeech::rateChanged(double rate)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QTextToSpeech11rateChangedEd(
    QTextToSpeech *self,
    double rate) {
  self->rateChanged(rate);
}

//  void QTextToSpeech::pitchChanged(double pitch)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QTextToSpeech12pitchChangedEd(
    QTextToSpeech *self,
    double pitch) {
  self->pitchChanged(pitch);
}

//  void QTextToSpeech::volumeChanged(double volume)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QTextToSpeech13volumeChangedEd(
    QTextToSpeech *self,
    double volume) {
  self->volumeChanged(volume);
}

//  void QTextToSpeech::voiceChanged(const QVoice &voice)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QTextToSpeech12voiceChangedERK6QVoice(
    QTextToSpeech *self,
    const QVoice *voice) {
  self->voiceChanged(*voice);
}

//  void QTextToSpeech::sayingWord(const QString &word, qsizetype id,
//      qsizetype start, qsizetype length)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QTextToSpeech10sayingWordERK7QStringxxx(
    QTextToSpeech *self,
    const QString *word,
    qsizetype id,
    qsizetype start,
    qsizetype length) {
  self->sayingWord(*word, id, start, length);
}

//  void QTextToSpeech::aboutToSynthesize(qsizetype id)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QTextToSpeech17aboutToSynthesizeEx(
    QTextToSpeech *self,
    qsizetype id) {
  self->aboutToSynthesize(id);
}

//  QList<QVoice> QTextToSpeech::allVoices(const QLocale *locale) const
extern "C" Q_DECL_EXPORT
QList<QVoice> *ritual_ZNK13QTextToSpeech9allVoicesEPK7QLocale(
    const QTextToSpeech *self,
    const QLocale *locale) {
  return new QList<QVoice>(self->allVoices(locale));
}


//  a Python function taken by a CuteQTextToSpeech, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QTextToSpeech(
    QTextToSpeech *self,
    const char *key,
    void *call) {
  return static_cast<CuteQTextToSpeech *>(self)->take(key, call);
}

//  the method list moc wrote for QTextToSpeech, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QTextToSpeech() {
  return &QTextToSpeech::staticMetaObject;
}

//  QTextToSpeech::synthesize<Functor>(text, receiver, func), written by
//  hand on 2026-12-06, for QTextToSpeech.synthesize: Qt's template with a
//  functor of C++ around two functions of C that Python hands over.
//
//  Qt calls the functor with each piece of sound, in the thread of the
//  receiver or of the object: 'call' gets 'key' and the addresses of
//  copies made here with 'new', which are Python's own from there; what Qt
//  hands over is good for the call alone. For 'form' 1 the copy is one
//  QAudioBuffer and the second address is none; for any other it is the
//  QAudioFormat and the QByteArray.
//
//  Qt's template has two forms, by what the functor takes: the format and
//  the bytes, or a QAudioBuffer, which Qt then makes of the two before it
//  calls ('QAudioBuffer(bytes, format)'). The functor here is always of
//  the first form and makes that QAudioBuffer itself, by the same line.
//  So every functor of Python has one form, and the reason is Qt's own
//  code: Qt 6.12.0 leaves the connection of a 'synthesize' still under way
//  in place when the next one comes, and that connection goes on calling
//  the newest functor with the arguments of its own form. A functor of the
//  other form would read a QAudioBuffer where a QAudioFormat lies.
//
//  Qt keeps the functor in a slot object until the engine is done, and
//  Python its function as long: 'drop' is called with 'key' when the last
//  copy of the functor goes, called or not. The shared pointer counts the
//  copies, as C++ copies and moves a functor on its way in.
extern "C" Q_DECL_EXPORT
void ritual_cute_text_to_speech_synthesize(
    QTextToSpeech *self,
    const QString *text,
    const QObject *receiver,
    void (*call)(void *, void *, void *),
    void (*drop)(void *),
    void *key,
    int form) {
  std::shared_ptr<void> held(key, drop);
  self->synthesize(
      *text, receiver,
      [call, held, form](const QAudioFormat &format,
                         const QByteArray &bytes) {
        if (form == 1)
          call(held.get(), new QAudioBuffer(bytes, format), nullptr);
        else
          call(held.get(), new QAudioFormat(format), new QByteArray(bytes));
      });
}
