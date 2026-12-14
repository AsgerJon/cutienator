//  Written by dev_tooling.RitualGenerator from the records of
//  QtGrpcQuick/qqmlabstractgrpcchannel.h, Qt 6.12.0. Edited by hand on
//  2026-12-14 (the ledger's P48): the Cute++ class takes 'channel' over,
//  the one function Qt leaves open, so it can be made, and has a
//  constructor ritual; see bin/dev_tooling/by_hand.txt. Kept as it is
//  when RitualGenerator runs again.
#include <QtGrpcQuick/QtGrpcQuick>
#include <QtGrpcQuick/qqmlabstractgrpcchannel.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <memory>
#include <QtGrpc/QAbstractGrpcChannel>

//  A QQmlAbstractGrpcChannel that Python can take functions over in. Every QQmlAbstractGrpcChannel
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQmlAbstractGrpcChannelCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQmlAbstractGrpcChannelCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlAbstractGrpcChannelCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlAbstractGrpcChannelCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlAbstractGrpcChannelCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlAbstractGrpcChannelCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlAbstractGrpcChannelCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
//  Written by hand on 2026-12-14: the function of Python hands back the
//  address of a copy of the shared pointer its channel holds, or none.
typedef std::shared_ptr<QAbstractGrpcChannel> *(*CuteQQmlAbstractGrpcChannelCall7)(const void *, int *);
class CuteQQmlAbstractGrpcChannel : public QQmlAbstractGrpcChannel {
public:
  using QQmlAbstractGrpcChannel::QQmlAbstractGrpcChannel;
  void *taken[8] = {};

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
    if (!std::strcmp(key, "_ZNK23QQmlAbstractGrpcChannel7channelEv")) {
      taken[7] = call;
      return true;
    }
    return false;
  }

  //  std::shared_ptr<QAbstractGrpcChannel>
  //      QQmlAbstractGrpcChannel::channel() const
  //  Written by hand on 2026-12-14. Qt leaves the function open, so there
  //  is none of Qt's own to run: where Python took it and gives a
  //  channel, the pointer handed back is copied, which shares the
  //  channel with the copy Python holds; else the pointer is to none.
  std::shared_ptr<QAbstractGrpcChannel> channel() const override {
    if (taken[7]) {
      int handled = 0;
      CuteQQmlAbstractGrpcChannelCall7 call = reinterpret_cast<CuteQQmlAbstractGrpcChannelCall7>(taken[7]);
      std::shared_ptr<QAbstractGrpcChannel> *given = call(this, &handled);
      if (handled && given) return *given;
    }
    return std::shared_ptr<QAbstractGrpcChannel>();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[0]) {
      int handled = 0;
      CuteQQmlAbstractGrpcChannelCall0 call = reinterpret_cast<CuteQQmlAbstractGrpcChannelCall0>(taken[0]);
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
      CuteQQmlAbstractGrpcChannelCall1 call = reinterpret_cast<CuteQQmlAbstractGrpcChannelCall1>(taken[1]);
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
      CuteQQmlAbstractGrpcChannelCall2 call = reinterpret_cast<CuteQQmlAbstractGrpcChannelCall2>(taken[2]);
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
      CuteQQmlAbstractGrpcChannelCall3 call = reinterpret_cast<CuteQQmlAbstractGrpcChannelCall3>(taken[3]);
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
      CuteQQmlAbstractGrpcChannelCall4 call = reinterpret_cast<CuteQQmlAbstractGrpcChannelCall4>(taken[4]);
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
      CuteQQmlAbstractGrpcChannelCall5 call = reinterpret_cast<CuteQQmlAbstractGrpcChannelCall5>(taken[5]);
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
      CuteQQmlAbstractGrpcChannelCall6 call = reinterpret_cast<CuteQQmlAbstractGrpcChannelCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QQmlAbstractGrpcChannel::metaObject();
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
    return QQmlAbstractGrpcChannel::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QQmlAbstractGrpcChannel::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK23QQmlAbstractGrpcChannel10metaObjectEv(
    const QQmlAbstractGrpcChannel *self) {
  return self->metaObject();
}

//  void *QQmlAbstractGrpcChannel::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN23QQmlAbstractGrpcChannel11qt_metacastEPKc(
    QQmlAbstractGrpcChannel *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQmlAbstractGrpcChannel::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN23QQmlAbstractGrpcChannel11qt_metacallEN11QMetaObject4CallEiPPv(
    QQmlAbstractGrpcChannel *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQmlAbstractGrpcChannel::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN23QQmlAbstractGrpcChannel2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQmlAbstractGrpcChannel::tr(s, c, n));
}

//  QQmlAbstractGrpcChannel::~QQmlAbstractGrpcChannel()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQmlAbstractGrpcChannelD1Ev(QQmlAbstractGrpcChannel *self) {
  delete self;
}

//  std::shared_ptr<QAbstractGrpcChannel> QQmlAbstractGrpcChannel::channel()
//      const
extern "C" Q_DECL_EXPORT
std::shared_ptr<QAbstractGrpcChannel> *ritual_ZNK23QQmlAbstractGrpcChannel7channelEv(
    const QQmlAbstractGrpcChannel *self) {
  return new std::shared_ptr<QAbstractGrpcChannel>(self->channel());
}



//  a Python function taken by a CuteQQmlAbstractGrpcChannel, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlAbstractGrpcChannel(
    QQmlAbstractGrpcChannel *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlAbstractGrpcChannel *>(self)->take(key, call);
}

//  the method list moc wrote for QQmlAbstractGrpcChannel, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQmlAbstractGrpcChannel() {
  return &QQmlAbstractGrpcChannel::staticMetaObject;
}

//  a std::shared_ptr<QAbstractGrpcChannel> a ritual of
//      QQmlAbstractGrpcChannel gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQmlAbstractGrpcChannel__std_shared_ptr_QAbstractGrpcChannel(
    std::shared_ptr<QAbstractGrpcChannel> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtGrpc/qabstractgrpcchannel.h>

//  a std::shared_ptr<QAbstractGrpcChannel> Python holds (get)
extern "C" Q_DECL_EXPORT
QAbstractGrpcChannel *ritual_get_QQmlAbstractGrpcChannel__ssp_QAbstractGrpcChannel(
    std::shared_ptr<QAbstractGrpcChannel> *self) {
  return self->get();
}

//  a std::shared_ptr<QAbstractGrpcChannel> Python holds (share)
extern "C" Q_DECL_EXPORT
std::shared_ptr<QAbstractGrpcChannel> *ritual_share_QQmlAbstractGrpcChannel__ssp_QAbstractGrpcChannel(
    QAbstractGrpcChannel *self) {
  return new std::shared_ptr<QAbstractGrpcChannel>(self);
}

//  a std::shared_ptr<QAbstractGrpcChannel> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_QQmlAbstractGrpcChannel__ssp_QAbstractGrpcChannel(
    std::shared_ptr<QAbstractGrpcChannel> *self) {
  delete self;
}

//  QQmlAbstractGrpcChannel::QQmlAbstractGrpcChannel(QObject *parent)
//  Written by hand on 2026-12-14 (the ledger's P48): the Cute++ class
//  leaves no function of the class open, so one can be made.
extern "C" Q_DECL_EXPORT
QQmlAbstractGrpcChannel *ritual_ZN23QQmlAbstractGrpcChannelC1EP7QObject(
    QObject *parent) {
  return new CuteQQmlAbstractGrpcChannel(parent);
}
