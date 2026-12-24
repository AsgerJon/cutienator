//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/qaudioinput.h, Qt 6.12.0. Changes made here are lost, save
//  'CuteQAudioInput', 'CutePlacedQAudioInput',
//  'ritual_cute_placed_size_QAudioInput', 'ritual_cute_place_QAudioInput',
//  written by hand on 2026-12-24, and kept by hand; see
//  bin/dev_tooling/by_hand.txt.
#include <new>
#include <QtMultimedia/qaudioinput.h>
#include <QtCore/qstring.h>
#include <QtMultimedia/qaudiodevice.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QAudioInput that Python can take functions over in. Every QAudioInput
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQAudioInputCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQAudioInputCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAudioInputCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAudioInputCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAudioInputCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAudioInputCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAudioInputCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQAudioInput : public QAudioInput {
public:
  using QAudioInput::QAudioInput;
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
      CuteQAudioInputCall0 cuteCall = reinterpret_cast<CuteQAudioInputCall0>(taken[0]);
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
      CuteQAudioInputCall1 cuteCall = reinterpret_cast<CuteQAudioInputCall1>(taken[1]);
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
      CuteQAudioInputCall2 cuteCall = reinterpret_cast<CuteQAudioInputCall2>(taken[2]);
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
      CuteQAudioInputCall3 cuteCall = reinterpret_cast<CuteQAudioInputCall3>(taken[3]);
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
      CuteQAudioInputCall4 cuteCall = reinterpret_cast<CuteQAudioInputCall4>(taken[4]);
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
      CuteQAudioInputCall5 cuteCall = reinterpret_cast<CuteQAudioInputCall5>(taken[5]);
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
      CuteQAudioInputCall6 cuteCall = reinterpret_cast<CuteQAudioInputCall6>(taken[6]);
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
    return QAudioInput::metaObject();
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
    return QAudioInput::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QAudioInput::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK11QAudioInput10metaObjectEv(
    const QAudioInput *self) {
  return self->metaObject();
}

//  void *QAudioInput::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN11QAudioInput11qt_metacastEPKc(
    QAudioInput *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QAudioInput::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN11QAudioInput11qt_metacallEN11QMetaObject4CallEiPPv(
    QAudioInput *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QAudioInput::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN11QAudioInput2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QAudioInput::tr(s, c, n));
}

//  QAudioInput::QAudioInput(QObject *parent)
extern "C" Q_DECL_EXPORT
QAudioInput *ritual_ZN11QAudioInputC1EP7QObject(QObject *parent) {
  return new CuteQAudioInput(parent);
}

//  QAudioInput::QAudioInput(const QAudioDevice &deviceInfo, QObject *parent)
extern "C" Q_DECL_EXPORT
QAudioInput *ritual_ZN11QAudioInputC1ERK12QAudioDeviceP7QObject(
    const QAudioDevice *deviceInfo,
    QObject *parent) {
  return new CuteQAudioInput(*deviceInfo, parent);
}

//  By hand on 2026-12-24 (the ledger's P288): an object of a class of
//  Python made in memory QML reserved for it, for a class of Python that
//  is a type of QML. It is to QML what Qt's own 'QQmlPrivate::
//  QQmlElement' is: as it goes, QML lets go of it first, by the function
//  'end' a ritual of QtQml hands over, and its memory is given back
//  without its size, as QML keeps more behind it.
class CutePlacedQAudioInput final : public CuteQAudioInput {
public:
  typedef void (*CuteEnd)(QObject *);
  explicit CutePlacedQAudioInput(CuteEnd end)
      : CuteQAudioInput(static_cast<QObject *>(nullptr)),
        cuteEnd(end) {}
  ~CutePlacedQAudioInput() override { cuteEnd(this); }
  static void operator delete(void *memory) { ::operator delete(memory); }
  static void operator delete(void *, void *) {}

private:
  CuteEnd cuteEnd;
};

//  How many bytes such an object takes. Where its QQmlParserStatus
//  begins is written to 'status': -1, as it has none.
extern "C" Q_DECL_EXPORT
int ritual_cute_placed_size_QAudioInput(int *status) {
  *status = -1;
  return static_cast<int>(sizeof(CutePlacedQAudioInput));
}

//  Makes one at 'memory' and gives its address.
extern "C" Q_DECL_EXPORT
QAudioInput *ritual_cute_place_QAudioInput(
    void *memory,
    void *end) {
  return new (memory) CutePlacedQAudioInput(
      reinterpret_cast<CutePlacedQAudioInput::CuteEnd>(end));
}

//  QAudioInput::~QAudioInput()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QAudioInputD1Ev(QAudioInput *self) {
  delete self;
}

//  QAudioDevice QAudioInput::device() const
extern "C" Q_DECL_EXPORT
QAudioDevice *ritual_ZNK11QAudioInput6deviceEv(const QAudioInput *self) {
  return new QAudioDevice(self->device());
}

//  float QAudioInput::volume() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK11QAudioInput6volumeEv(const QAudioInput *self) {
  return self->volume();
}

//  bool QAudioInput::isMuted() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QAudioInput7isMutedEv(const QAudioInput *self) {
  return self->isMuted();
}

//  void QAudioInput::setDevice(const QAudioDevice &device)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QAudioInput9setDeviceERK12QAudioDevice(
    QAudioInput *self,
    const QAudioDevice *device) {
  self->setDevice(*device);
}

//  void QAudioInput::setVolume(float volume)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QAudioInput9setVolumeEf(QAudioInput *self, float volume) {
  self->setVolume(volume);
}

//  void QAudioInput::setMuted(bool muted)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QAudioInput8setMutedEb(QAudioInput *self, bool muted) {
  self->setMuted(muted);
}

//  void QAudioInput::deviceChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QAudioInput13deviceChangedEv(QAudioInput *self) {
  self->deviceChanged();
}

//  void QAudioInput::volumeChanged(float volume)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QAudioInput13volumeChangedEf(
    QAudioInput *self,
    float volume) {
  self->volumeChanged(volume);
}

//  void QAudioInput::mutedChanged(bool muted)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QAudioInput12mutedChangedEb(QAudioInput *self, bool muted) {
  self->mutedChanged(muted);
}

//  a Python function taken by a CuteQAudioInput, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAudioInput(
    QAudioInput *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAudioInput *>(self)->take(key, call);
}

//  the method list moc wrote for QAudioInput, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QAudioInput() {
  return &QAudioInput::staticMetaObject;
}
