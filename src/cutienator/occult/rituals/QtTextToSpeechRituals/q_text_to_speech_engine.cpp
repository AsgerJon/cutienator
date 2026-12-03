//  Written by dev_tooling.RitualGenerator from the records of
//  QtTextToSpeech/qtexttospeechengine.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtTextToSpeech/qtexttospeechengine.h>
#include <QtCore/qstring.h>
#include <QtCore/qlocale.h>
#include <QtTextToSpeech/qvoice.h>
#include <QtCore/qvariant.h>
#include <QtMultimedia/qaudioformat.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A QTextToSpeechEngine that Python can take functions over in. Every QTextToSpeechEngine
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef int (*CuteQTextToSpeechEngineCall0)(const void *, int *);
typedef const QList<QLocale> * (*CuteQTextToSpeechEngineCall1)(const void *, int *);
typedef const QList<QVoice> * (*CuteQTextToSpeechEngineCall2)(const void *, int *);
typedef void (*CuteQTextToSpeechEngineCall3)(const void *, const QString *, int *);
typedef void (*CuteQTextToSpeechEngineCall4)(const void *, const QString *, int *);
typedef void (*CuteQTextToSpeechEngineCall5)(const void *, int, int *);
typedef void (*CuteQTextToSpeechEngineCall6)(const void *, int, int *);
typedef void (*CuteQTextToSpeechEngineCall7)(const void *, int *);
typedef double (*CuteQTextToSpeechEngineCall8)(const void *, int *);
typedef bool (*CuteQTextToSpeechEngineCall9)(const void *, double, int *);
typedef double (*CuteQTextToSpeechEngineCall10)(const void *, int *);
typedef bool (*CuteQTextToSpeechEngineCall11)(const void *, double, int *);
typedef const QLocale * (*CuteQTextToSpeechEngineCall12)(const void *, int *);
typedef bool (*CuteQTextToSpeechEngineCall13)(const void *, const QLocale *, int *);
typedef double (*CuteQTextToSpeechEngineCall14)(const void *, int *);
typedef bool (*CuteQTextToSpeechEngineCall15)(const void *, double, int *);
typedef const QVoice * (*CuteQTextToSpeechEngineCall16)(const void *, int *);
typedef bool (*CuteQTextToSpeechEngineCall17)(const void *, const QVoice *, int *);
typedef int (*CuteQTextToSpeechEngineCall18)(const void *, int *);
typedef int (*CuteQTextToSpeechEngineCall19)(const void *, int *);
typedef QString * (*CuteQTextToSpeechEngineCall20)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQTextToSpeechEngineCall21)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQTextToSpeechEngineCall22)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTextToSpeechEngineCall23)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTextToSpeechEngineCall24)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTextToSpeechEngineCall25)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTextToSpeechEngineCall26)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTextToSpeechEngineCall27)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQTextToSpeechEngine : public QTextToSpeechEngine {
public:
  using QTextToSpeechEngine::QTextToSpeechEngine;
  void *taken[28] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK19QTextToSpeechEngine12capabilitiesEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK19QTextToSpeechEngine16availableLocalesEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK19QTextToSpeechEngine15availableVoicesEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN19QTextToSpeechEngine3sayERK7QString")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN19QTextToSpeechEngine10synthesizeERK7QString")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN19QTextToSpeechEngine4stopEN13QTextToSpeech12BoundaryHintE")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN19QTextToSpeechEngine5pauseEN13QTextToSpeech12BoundaryHintE")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN19QTextToSpeechEngine6resumeEv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK19QTextToSpeechEngine4rateEv")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN19QTextToSpeechEngine7setRateEd")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK19QTextToSpeechEngine5pitchEv")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN19QTextToSpeechEngine8setPitchEd")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK19QTextToSpeechEngine6localeEv")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN19QTextToSpeechEngine9setLocaleERK7QLocale")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK19QTextToSpeechEngine6volumeEv")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN19QTextToSpeechEngine9setVolumeEd")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK19QTextToSpeechEngine5voiceEv")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN19QTextToSpeechEngine8setVoiceERK6QVoice")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK19QTextToSpeechEngine5stateEv")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK19QTextToSpeechEngine11errorReasonEv")) {
      taken[19] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK19QTextToSpeechEngine11errorStringEv")) {
      taken[20] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[21] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[22] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[23] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[24] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[25] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[26] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[27] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  QTextToSpeech::Capabilities QTextToSpeechEngine::capabilities() const
  QTextToSpeech::Capabilities capabilities() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQTextToSpeechEngineCall0 cuteCall = reinterpret_cast<CuteQTextToSpeechEngineCall0>(taken[0]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return QFlags<QTextToSpeech::Capability>::fromInt(cuteGiven);
    }
    return QTextToSpeechEngine::capabilities();
  }

  //  QList<QLocale> QTextToSpeechEngine::availableLocales() const
  QList<QLocale> availableLocales() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQTextToSpeechEngineCall1 cuteCall = reinterpret_cast<CuteQTextToSpeechEngineCall1>(taken[1]);
      const QList<QLocale> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QList<QLocale>();
  }

  //  QList<QVoice> QTextToSpeechEngine::availableVoices() const
  QList<QVoice> availableVoices() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQTextToSpeechEngineCall2 cuteCall = reinterpret_cast<CuteQTextToSpeechEngineCall2>(taken[2]);
      const QList<QVoice> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QList<QVoice>();
  }

  //  void QTextToSpeechEngine::say(const QString &text)
  void say(const QString &text) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQTextToSpeechEngineCall3 cuteCall = reinterpret_cast<CuteQTextToSpeechEngineCall3>(taken[3]);
      cuteCall(this, &text, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QTextToSpeechEngine::synthesize(const QString &text)
  void synthesize(const QString &text) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQTextToSpeechEngineCall4 cuteCall = reinterpret_cast<CuteQTextToSpeechEngineCall4>(taken[4]);
      cuteCall(this, &text, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QTextToSpeechEngine::stop(QTextToSpeech::BoundaryHint
  //      boundaryHint)
  void stop(QTextToSpeech::BoundaryHint boundaryHint) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQTextToSpeechEngineCall5 cuteCall = reinterpret_cast<CuteQTextToSpeechEngineCall5>(taken[5]);
      cuteCall(this, static_cast<int>(boundaryHint), &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QTextToSpeechEngine::pause(QTextToSpeech::BoundaryHint
  //      boundaryHint)
  void pause(QTextToSpeech::BoundaryHint boundaryHint) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQTextToSpeechEngineCall6 cuteCall = reinterpret_cast<CuteQTextToSpeechEngineCall6>(taken[6]);
      cuteCall(this, static_cast<int>(boundaryHint), &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QTextToSpeechEngine::resume()
  void resume() override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQTextToSpeechEngineCall7 cuteCall = reinterpret_cast<CuteQTextToSpeechEngineCall7>(taken[7]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  double QTextToSpeechEngine::rate() const
  double rate() const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQTextToSpeechEngineCall8 cuteCall = reinterpret_cast<CuteQTextToSpeechEngineCall8>(taken[8]);
      double cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return double();
  }

  //  bool QTextToSpeechEngine::setRate(double rate)
  bool setRate(double rate) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQTextToSpeechEngineCall9 cuteCall = reinterpret_cast<CuteQTextToSpeechEngineCall9>(taken[9]);
      bool cuteGiven = cuteCall(this, rate, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  double QTextToSpeechEngine::pitch() const
  double pitch() const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQTextToSpeechEngineCall10 cuteCall = reinterpret_cast<CuteQTextToSpeechEngineCall10>(taken[10]);
      double cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return double();
  }

  //  bool QTextToSpeechEngine::setPitch(double pitch)
  bool setPitch(double pitch) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQTextToSpeechEngineCall11 cuteCall = reinterpret_cast<CuteQTextToSpeechEngineCall11>(taken[11]);
      bool cuteGiven = cuteCall(this, pitch, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  QLocale QTextToSpeechEngine::locale() const
  QLocale locale() const override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQTextToSpeechEngineCall12 cuteCall = reinterpret_cast<CuteQTextToSpeechEngineCall12>(taken[12]);
      const QLocale * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QLocale();
  }

  //  bool QTextToSpeechEngine::setLocale(const QLocale &locale)
  bool setLocale(const QLocale &locale) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQTextToSpeechEngineCall13 cuteCall = reinterpret_cast<CuteQTextToSpeechEngineCall13>(taken[13]);
      bool cuteGiven = cuteCall(this, &locale, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  double QTextToSpeechEngine::volume() const
  double volume() const override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQTextToSpeechEngineCall14 cuteCall = reinterpret_cast<CuteQTextToSpeechEngineCall14>(taken[14]);
      double cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return double();
  }

  //  bool QTextToSpeechEngine::setVolume(double volume)
  bool setVolume(double volume) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQTextToSpeechEngineCall15 cuteCall = reinterpret_cast<CuteQTextToSpeechEngineCall15>(taken[15]);
      bool cuteGiven = cuteCall(this, volume, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  QVoice QTextToSpeechEngine::voice() const
  QVoice voice() const override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQTextToSpeechEngineCall16 cuteCall = reinterpret_cast<CuteQTextToSpeechEngineCall16>(taken[16]);
      const QVoice * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QVoice();
  }

  //  bool QTextToSpeechEngine::setVoice(const QVoice &voice)
  bool setVoice(const QVoice &voice) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQTextToSpeechEngineCall17 cuteCall = reinterpret_cast<CuteQTextToSpeechEngineCall17>(taken[17]);
      bool cuteGiven = cuteCall(this, &voice, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  QTextToSpeech::State QTextToSpeechEngine::state() const
  QTextToSpeech::State state() const override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQTextToSpeechEngineCall18 cuteCall = reinterpret_cast<CuteQTextToSpeechEngineCall18>(taken[18]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QTextToSpeech::State>(cuteGiven);
    }
    return QTextToSpeech::State();
  }

  //  QTextToSpeech::ErrorReason QTextToSpeechEngine::errorReason() const
  QTextToSpeech::ErrorReason errorReason() const override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQTextToSpeechEngineCall19 cuteCall = reinterpret_cast<CuteQTextToSpeechEngineCall19>(taken[19]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QTextToSpeech::ErrorReason>(cuteGiven);
    }
    return QTextToSpeech::ErrorReason();
  }

  //  QString QTextToSpeechEngine::errorString() const
  QString errorString() const override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQTextToSpeechEngineCall20 cuteCall = reinterpret_cast<CuteQTextToSpeechEngineCall20>(taken[20]);
      QString * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QString();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQTextToSpeechEngineCall21 cuteCall = reinterpret_cast<CuteQTextToSpeechEngineCall21>(taken[21]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQTextToSpeechEngineCall22 cuteCall = reinterpret_cast<CuteQTextToSpeechEngineCall22>(taken[22]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQTextToSpeechEngineCall23 cuteCall = reinterpret_cast<CuteQTextToSpeechEngineCall23>(taken[23]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQTextToSpeechEngineCall24 cuteCall = reinterpret_cast<CuteQTextToSpeechEngineCall24>(taken[24]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQTextToSpeechEngineCall25 cuteCall = reinterpret_cast<CuteQTextToSpeechEngineCall25>(taken[25]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQTextToSpeechEngineCall26 cuteCall = reinterpret_cast<CuteQTextToSpeechEngineCall26>(taken[26]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQTextToSpeechEngineCall27 cuteCall = reinterpret_cast<CuteQTextToSpeechEngineCall27>(taken[27]);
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
    return cuteClassMeta ? cuteClassMeta : QTextToSpeechEngine::metaObject();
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
    return QTextToSpeechEngine::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QTextToSpeechEngine::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK19QTextToSpeechEngine10metaObjectEv(
    const QTextToSpeechEngine *self) {
  return self->metaObject();
}

//  void *QTextToSpeechEngine::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN19QTextToSpeechEngine11qt_metacastEPKc(
    QTextToSpeechEngine *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QTextToSpeechEngine::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN19QTextToSpeechEngine11qt_metacallEN11QMetaObject4CallEiPPv(
    QTextToSpeechEngine *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QTextToSpeechEngine::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN19QTextToSpeechEngine2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QTextToSpeechEngine::tr(s, c, n));
}

//  QTextToSpeechEngine::~QTextToSpeechEngine()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QTextToSpeechEngineD1Ev(QTextToSpeechEngine *self) {
  delete self;
}

//  QTextToSpeech::Capabilities QTextToSpeechEngine::capabilities() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK19QTextToSpeechEngine12capabilitiesEv(
    const QTextToSpeechEngine *self) {
  return static_cast<int>(self->capabilities().toInt());
}

//  QList<QLocale> QTextToSpeechEngine::availableLocales() const
extern "C" Q_DECL_EXPORT
QList<QLocale> *ritual_ZNK19QTextToSpeechEngine16availableLocalesEv(
    const QTextToSpeechEngine *self) {
  return new QList<QLocale>(self->availableLocales());
}

//  QList<QVoice> QTextToSpeechEngine::availableVoices() const
extern "C" Q_DECL_EXPORT
QList<QVoice> *ritual_ZNK19QTextToSpeechEngine15availableVoicesEv(
    const QTextToSpeechEngine *self) {
  return new QList<QVoice>(self->availableVoices());
}

//  void QTextToSpeechEngine::say(const QString &text)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QTextToSpeechEngine3sayERK7QString(
    QTextToSpeechEngine *self,
    const QString *text) {
  self->say(*text);
}

//  void QTextToSpeechEngine::synthesize(const QString &text)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QTextToSpeechEngine10synthesizeERK7QString(
    QTextToSpeechEngine *self,
    const QString *text) {
  self->synthesize(*text);
}

//  void QTextToSpeechEngine::stop(QTextToSpeech::BoundaryHint boundaryHint)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QTextToSpeechEngine4stopEN13QTextToSpeech12BoundaryHintE(
    QTextToSpeechEngine *self,
    QTextToSpeech::BoundaryHint boundaryHint) {
  self->stop(boundaryHint);
}

//  void QTextToSpeechEngine::pause(QTextToSpeech::BoundaryHint boundaryHint)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QTextToSpeechEngine5pauseEN13QTextToSpeech12BoundaryHintE(
    QTextToSpeechEngine *self,
    QTextToSpeech::BoundaryHint boundaryHint) {
  self->pause(boundaryHint);
}

//  void QTextToSpeechEngine::resume()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QTextToSpeechEngine6resumeEv(QTextToSpeechEngine *self) {
  self->resume();
}

//  double QTextToSpeechEngine::rate() const
extern "C" Q_DECL_EXPORT
double ritual_ZNK19QTextToSpeechEngine4rateEv(
    const QTextToSpeechEngine *self) {
  return self->rate();
}

//  bool QTextToSpeechEngine::setRate(double rate)
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QTextToSpeechEngine7setRateEd(
    QTextToSpeechEngine *self,
    double rate) {
  return self->setRate(rate);
}

//  double QTextToSpeechEngine::pitch() const
extern "C" Q_DECL_EXPORT
double ritual_ZNK19QTextToSpeechEngine5pitchEv(
    const QTextToSpeechEngine *self) {
  return self->pitch();
}

//  bool QTextToSpeechEngine::setPitch(double pitch)
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QTextToSpeechEngine8setPitchEd(
    QTextToSpeechEngine *self,
    double pitch) {
  return self->setPitch(pitch);
}

//  QLocale QTextToSpeechEngine::locale() const
extern "C" Q_DECL_EXPORT
QLocale *ritual_ZNK19QTextToSpeechEngine6localeEv(
    const QTextToSpeechEngine *self) {
  return new QLocale(self->locale());
}

//  bool QTextToSpeechEngine::setLocale(const QLocale &locale)
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QTextToSpeechEngine9setLocaleERK7QLocale(
    QTextToSpeechEngine *self,
    const QLocale *locale) {
  return self->setLocale(*locale);
}

//  double QTextToSpeechEngine::volume() const
extern "C" Q_DECL_EXPORT
double ritual_ZNK19QTextToSpeechEngine6volumeEv(
    const QTextToSpeechEngine *self) {
  return self->volume();
}

//  bool QTextToSpeechEngine::setVolume(double volume)
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QTextToSpeechEngine9setVolumeEd(
    QTextToSpeechEngine *self,
    double volume) {
  return self->setVolume(volume);
}

//  QVoice QTextToSpeechEngine::voice() const
extern "C" Q_DECL_EXPORT
QVoice *ritual_ZNK19QTextToSpeechEngine5voiceEv(
    const QTextToSpeechEngine *self) {
  return new QVoice(self->voice());
}

//  bool QTextToSpeechEngine::setVoice(const QVoice &voice)
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QTextToSpeechEngine8setVoiceERK6QVoice(
    QTextToSpeechEngine *self,
    const QVoice *voice) {
  return self->setVoice(*voice);
}

//  QTextToSpeech::State QTextToSpeechEngine::state() const
extern "C" Q_DECL_EXPORT
QTextToSpeech::State ritual_ZNK19QTextToSpeechEngine5stateEv(
    const QTextToSpeechEngine *self) {
  return self->state();
}

//  QTextToSpeech::ErrorReason QTextToSpeechEngine::errorReason() const
extern "C" Q_DECL_EXPORT
QTextToSpeech::ErrorReason ritual_ZNK19QTextToSpeechEngine11errorReasonEv(
    const QTextToSpeechEngine *self) {
  return self->errorReason();
}

//  QString QTextToSpeechEngine::errorString() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK19QTextToSpeechEngine11errorStringEv(
    const QTextToSpeechEngine *self) {
  return new QString(self->errorString());
}

//  QVoice QTextToSpeechEngine::createVoice(const QString &name, const
//      QLocale &locale, QVoice::Gender gender, QVoice::Age age, const
//      QVariant &data)
extern "C" Q_DECL_EXPORT
QVoice *ritual_ZN19QTextToSpeechEngine11createVoiceERK7QStringRK7QLocaleN6QVoice6GenderENS6_3AgeERK8QVariant(
    const QString *name,
    const QLocale *locale,
    QVoice::Gender gender,
    QVoice::Age age,
    const QVariant *data) {
  return new QVoice(
      QTextToSpeechEngine::createVoice(
          *name,
          *locale,
          gender,
          age,
          *data));
}

//  QVariant QTextToSpeechEngine::voiceData(const QVoice &voice)
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN19QTextToSpeechEngine9voiceDataERK6QVoice(
    const QVoice *voice) {
  return new QVariant(QTextToSpeechEngine::voiceData(*voice));
}

//  void QTextToSpeechEngine::stateChanged(QTextToSpeech::State state)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QTextToSpeechEngine12stateChangedEN13QTextToSpeech5StateE(
    QTextToSpeechEngine *self,
    QTextToSpeech::State state) {
  self->stateChanged(state);
}

//  void QTextToSpeechEngine::errorOccurred(QTextToSpeech::ErrorReason error,
//      const QString &errorString)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QTextToSpeechEngine13errorOccurredEN13QTextToSpeech11ErrorReasonERK7QString(
    QTextToSpeechEngine *self,
    QTextToSpeech::ErrorReason error,
    const QString *errorString) {
  self->errorOccurred(error, *errorString);
}

//  void QTextToSpeechEngine::sayingWord(const QString &word, qsizetype
//      start, qsizetype length)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QTextToSpeechEngine10sayingWordERK7QStringxx(
    QTextToSpeechEngine *self,
    const QString *word,
    qsizetype start,
    qsizetype length) {
  self->sayingWord(*word, start, length);
}

//  void QTextToSpeechEngine::synthesized(const QAudioFormat &format, const
//      QByteArray &data)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QTextToSpeechEngine11synthesizedERK12QAudioFormatRK10QByteArray(
    QTextToSpeechEngine *self,
    const QAudioFormat *format,
    const QByteArray *data) {
  self->synthesized(*format, *data);
}

//  a Python function taken by a CuteQTextToSpeechEngine, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QTextToSpeechEngine(
    QTextToSpeechEngine *self,
    const char *key,
    void *call) {
  return static_cast<CuteQTextToSpeechEngine *>(self)->take(key, call);
}

//  the method list moc wrote for QTextToSpeechEngine, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QTextToSpeechEngine() {
  return &QTextToSpeechEngine::staticMetaObject;
}

//  QTextToSpeech::Capabilities QTextToSpeechEngine::capabilities() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK19QTextToSpeechEngine12capabilitiesEv(
    const QTextToSpeechEngine *self) {
  return static_cast<int>(self->QTextToSpeechEngine::capabilities().toInt());
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QTextToSpeechEngine::QTextToSpeechEngine(QObject *parent)
extern "C" Q_DECL_EXPORT
QTextToSpeechEngine *ritual_ZN19QTextToSpeechEngineC1EP7QObject(
    QObject *parent) {
  return new CuteQTextToSpeechEngine(parent);
}
