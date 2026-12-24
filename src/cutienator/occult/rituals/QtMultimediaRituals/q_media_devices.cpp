//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/qmediadevices.h, Qt 6.12.0. Changes made here are lost, save
//  'CuteQMediaDevices', 'CutePlacedQMediaDevices',
//  'ritual_cute_placed_size_QMediaDevices',
//  'ritual_cute_place_QMediaDevices', written by hand on 2026-12-24, and
//  kept by hand; see bin/dev_tooling/by_hand.txt.
#include <new>
#include <QtMultimedia/qmediadevices.h>
#include <QtCore/qstring.h>
#include <QtMultimedia/qaudiodevice.h>
#include <QtMultimedia/qcameradevice.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  Only a class built on QMediaDevices may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQMediaDevices : QMediaDevices {
  using QMediaDevices::connectNotify;
};

//  A QMediaDevices that Python can take functions over in. Every QMediaDevices
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQMediaDevicesCall0)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQMediaDevicesCall1)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQMediaDevicesCall2)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQMediaDevicesCall3)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQMediaDevicesCall4)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQMediaDevicesCall5)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQMediaDevicesCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQMediaDevices : public QMediaDevices {
public:
  using QMediaDevices::QMediaDevices;
  void *taken[7] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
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
  //  void QMediaDevices::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQMediaDevicesCall0 cuteCall = reinterpret_cast<CuteQMediaDevicesCall0>(taken[0]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QMediaDevices::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQMediaDevicesCall1 cuteCall = reinterpret_cast<CuteQMediaDevicesCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQMediaDevicesCall2 cuteCall = reinterpret_cast<CuteQMediaDevicesCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQMediaDevicesCall3 cuteCall = reinterpret_cast<CuteQMediaDevicesCall3>(taken[3]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQMediaDevicesCall4 cuteCall = reinterpret_cast<CuteQMediaDevicesCall4>(taken[4]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQMediaDevicesCall5 cuteCall = reinterpret_cast<CuteQMediaDevicesCall5>(taken[5]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQMediaDevicesCall6 cuteCall = reinterpret_cast<CuteQMediaDevicesCall6>(taken[6]);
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
    return QMediaDevices::metaObject();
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
    return QMediaDevices::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QMediaDevices::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK13QMediaDevices10metaObjectEv(
    const QMediaDevices *self) {
  return self->metaObject();
}

//  void *QMediaDevices::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN13QMediaDevices11qt_metacastEPKc(
    QMediaDevices *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QMediaDevices::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN13QMediaDevices11qt_metacallEN11QMetaObject4CallEiPPv(
    QMediaDevices *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QMediaDevices::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN13QMediaDevices2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QMediaDevices::tr(s, c, n));
}

//  QMediaDevices::QMediaDevices(QObject *parent)
extern "C" Q_DECL_EXPORT
QMediaDevices *ritual_ZN13QMediaDevicesC1EP7QObject(QObject *parent) {
  return new CuteQMediaDevices(parent);
}

//  By hand on 2026-12-24 (the ledger's P288): an object of a class of
//  Python made in memory QML reserved for it, for a class of Python that
//  is a type of QML. It is to QML what Qt's own 'QQmlPrivate::
//  QQmlElement' is: as it goes, QML lets go of it first, by the function
//  'end' a ritual of QtQml hands over, and its memory is given back
//  without its size, as QML keeps more behind it.
class CutePlacedQMediaDevices final : public CuteQMediaDevices {
public:
  typedef void (*CuteEnd)(QObject *);
  explicit CutePlacedQMediaDevices(CuteEnd end)
      : CuteQMediaDevices(static_cast<QObject *>(nullptr)),
        cuteEnd(end) {}
  ~CutePlacedQMediaDevices() override { cuteEnd(this); }
  static void operator delete(void *memory) { ::operator delete(memory); }
  static void operator delete(void *, void *) {}

private:
  CuteEnd cuteEnd;
};

//  How many bytes such an object takes. Where its QQmlParserStatus
//  begins is written to 'status': -1, as it has none.
extern "C" Q_DECL_EXPORT
int ritual_cute_placed_size_QMediaDevices(int *status) {
  *status = -1;
  return static_cast<int>(sizeof(CutePlacedQMediaDevices));
}

//  Makes one at 'memory' and gives its address.
extern "C" Q_DECL_EXPORT
QMediaDevices *ritual_cute_place_QMediaDevices(
    void *memory,
    void *end) {
  return new (memory) CutePlacedQMediaDevices(
      reinterpret_cast<CutePlacedQMediaDevices::CuteEnd>(end));
}

//  QMediaDevices::~QMediaDevices()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QMediaDevicesD1Ev(QMediaDevices *self) {
  delete self;
}

//  QList<QAudioDevice> QMediaDevices::audioInputs()
extern "C" Q_DECL_EXPORT
QList<QAudioDevice> *ritual_ZN13QMediaDevices11audioInputsEv() {
  return new QList<QAudioDevice>(QMediaDevices::audioInputs());
}

//  QList<QAudioDevice> QMediaDevices::audioOutputs()
extern "C" Q_DECL_EXPORT
QList<QAudioDevice> *ritual_ZN13QMediaDevices12audioOutputsEv() {
  return new QList<QAudioDevice>(QMediaDevices::audioOutputs());
}

//  QList<QCameraDevice> QMediaDevices::videoInputs()
extern "C" Q_DECL_EXPORT
QList<QCameraDevice> *ritual_ZN13QMediaDevices11videoInputsEv() {
  return new QList<QCameraDevice>(QMediaDevices::videoInputs());
}

//  QAudioDevice QMediaDevices::defaultAudioInput()
extern "C" Q_DECL_EXPORT
QAudioDevice *ritual_ZN13QMediaDevices17defaultAudioInputEv() {
  return new QAudioDevice(QMediaDevices::defaultAudioInput());
}

//  QAudioDevice QMediaDevices::defaultAudioOutput()
extern "C" Q_DECL_EXPORT
QAudioDevice *ritual_ZN13QMediaDevices18defaultAudioOutputEv() {
  return new QAudioDevice(QMediaDevices::defaultAudioOutput());
}

//  QCameraDevice QMediaDevices::defaultVideoInput()
extern "C" Q_DECL_EXPORT
QCameraDevice *ritual_ZN13QMediaDevices17defaultVideoInputEv() {
  return new QCameraDevice(QMediaDevices::defaultVideoInput());
}

//  void QMediaDevices::audioInputsChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QMediaDevices18audioInputsChangedEv(QMediaDevices *self) {
  self->audioInputsChanged();
}

//  void QMediaDevices::audioOutputsChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QMediaDevices19audioOutputsChangedEv(QMediaDevices *self) {
  self->audioOutputsChanged();
}

//  void QMediaDevices::videoInputsChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QMediaDevices18videoInputsChangedEv(QMediaDevices *self) {
  self->videoInputsChanged();
}

//  void QMediaDevices::connectNotify(const QMetaMethod &signal)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QMediaDevices13connectNotifyERK11QMetaMethod(
    QMediaDevices *self,
    const QMetaMethod *signal) {
  self->connectNotify(*signal);
}

//  a Python function taken by a CuteQMediaDevices, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QMediaDevices(
    QMediaDevices *self,
    const char *key,
    void *call) {
  return static_cast<CuteQMediaDevices *>(self)->take(key, call);
}

//  the method list moc wrote for QMediaDevices, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QMediaDevices() {
  return &QMediaDevices::staticMetaObject;
}

//  void QMediaDevices::connectNotify(const QMetaMethod &signal)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QMediaDevices13connectNotifyERK11QMetaMethod(
    QMediaDevices *self,
    const QMetaMethod *signal) {
  static_cast<OwnQMediaDevices *>(self)->OwnQMediaDevices::connectNotify(
      *signal);
}
