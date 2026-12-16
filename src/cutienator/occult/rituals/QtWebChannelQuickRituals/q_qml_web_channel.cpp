//  Written by dev_tooling.RitualGenerator from the records of
//  QtWebChannelQuick/qqmlwebchannel.h, Qt 6.12.0. Changes made here are
//  lost, save CuteRegisteredObjects and the two rituals after it, written
//  by hand on 2026-12-16 and kept by hand; see
//  bin/dev_tooling/by_hand.txt.
#include <QtWebChannelQuick/QtWebChannelQuick>
#include <QtWebChannelQuick/qqmlwebchannel.h>
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>
#include <cstring>
#include <QtQml/QQmlListProperty>
#include <QtCore/QObject>
#include <QtCore/qlist.h>
#include <QtCore/qmutex.h>
#include <QtCore/qpointer.h>

//  A QQmlWebChannel that Python can take functions over in. Every QQmlWebChannel
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQmlWebChannelCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQmlWebChannelCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlWebChannelCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlWebChannelCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlWebChannelCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlWebChannelCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlWebChannelCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQmlWebChannel : public QQmlWebChannel {
public:
  using QQmlWebChannel::QQmlWebChannel;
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
      CuteQQmlWebChannelCall0 cuteCall = reinterpret_cast<CuteQQmlWebChannelCall0>(taken[0]);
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
      CuteQQmlWebChannelCall1 cuteCall = reinterpret_cast<CuteQQmlWebChannelCall1>(taken[1]);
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
      CuteQQmlWebChannelCall2 cuteCall = reinterpret_cast<CuteQQmlWebChannelCall2>(taken[2]);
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
      CuteQQmlWebChannelCall3 cuteCall = reinterpret_cast<CuteQQmlWebChannelCall3>(taken[3]);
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
      CuteQQmlWebChannelCall4 cuteCall = reinterpret_cast<CuteQQmlWebChannelCall4>(taken[4]);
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
      CuteQQmlWebChannelCall5 cuteCall = reinterpret_cast<CuteQQmlWebChannelCall5>(taken[5]);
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
      CuteQQmlWebChannelCall6 cuteCall = reinterpret_cast<CuteQQmlWebChannelCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QQmlWebChannel::metaObject();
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
    return QQmlWebChannel::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QQmlWebChannel::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK14QQmlWebChannel10metaObjectEv(
    const QQmlWebChannel *self) {
  return self->metaObject();
}

//  void *QQmlWebChannel::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN14QQmlWebChannel11qt_metacastEPKc(
    QQmlWebChannel *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQmlWebChannel::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN14QQmlWebChannel11qt_metacallEN11QMetaObject4CallEiPPv(
    QQmlWebChannel *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQmlWebChannel::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN14QQmlWebChannel2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQmlWebChannel::tr(s, c, n));
}

//  QQmlWebChannel::QQmlWebChannel(QObject *parent)
extern "C" Q_DECL_EXPORT
QQmlWebChannel *ritual_ZN14QQmlWebChannelC1EP7QObject(QObject *parent) {
  return new CuteQQmlWebChannel(parent);
}

//  QQmlWebChannel::~QQmlWebChannel()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQmlWebChannelD1Ev(QQmlWebChannel *self) {
  delete self;
}

//  void QQmlWebChannel::registerObjects(const QVariantMap &objects)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQmlWebChannel15registerObjectsERK4QMapI7QString8QVariantE(
    QQmlWebChannel *self,
    const QMap<QString, QVariant> *objects) {
  self->registerObjects(*objects);
}

//  QQmlListProperty<QObject> QQmlWebChannel::registeredObjects()
extern "C" Q_DECL_EXPORT
QQmlListProperty<QObject> *ritual_ZN14QQmlWebChannel17registeredObjectsEv(
    QQmlWebChannel *self) {
  return new QQmlListProperty<QObject>(self->registeredObjects());
}

//  QQmlListProperty<QObject> QQmlWebChannel::transports()
extern "C" Q_DECL_EXPORT
QQmlListProperty<QObject> *ritual_ZN14QQmlWebChannel10transportsEv(
    QQmlWebChannel *self) {
  return new QQmlListProperty<QObject>(self->transports());
}

//  void QQmlWebChannel::connectTo(QObject *transport)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQmlWebChannel9connectToEP7QObject(
    QQmlWebChannel *self,
    QObject *transport) {
  self->connectTo(transport);
}

//  void QQmlWebChannel::disconnectFrom(QObject *transport)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQmlWebChannel14disconnectFromEP7QObject(
    QQmlWebChannel *self,
    QObject *transport) {
  self->disconnectFrom(transport);
}

//  a Python function taken by a CuteQQmlWebChannel, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlWebChannel(
    QQmlWebChannel *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlWebChannel *>(self)->take(key, call);
}

//  the method list moc wrote for QQmlWebChannel, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQmlWebChannel() {
  return &QQmlWebChannel::staticMetaObject;
}

//  Written by hand on 2026-12-16. Qt keeps the registered objects of a
//  channel by their addresses, and neither 'at' nor 'clear' of that list
//  looks whether one has gone in between: both ended the program. So each
//  object a program puts into the list, or finds there, is noted here, at
//  its place in the list, by its address and a QPointer, which tells: a new
//  object may be at the address of one that has gone. What QML changes is
//  noted as it is read. The notes of a channel go as it goes.
class CuteRegisteredObjects {
public:
  //  The list as Qt gives it, with the 'append' and 'at' below.
  static QQmlListProperty<QObject> listOf(QQmlWebChannel *channel) {
    QQmlListProperty<QObject> list = channel->registeredObjects();
    list.append = &CuteRegisteredObjects::append;
    list.at = &CuteRegisteredObjects::at;
    return list;
  }

  static bool anyGone(QQmlWebChannel *channel) {
    QQmlListProperty<QObject> own = channel->registeredObjects();
    const qsizetype size = own.count(&own);
    for (qsizetype index = 0; index < size; ++index) {
      if (isGone(channel, index, own.at(&own, index))) return true;
    }
    return false;
  }

private:
  struct Note {
    QObject *address = nullptr;
    QPointer<QObject> object;
  };
  typedef QList<Note> Notes;

  static QMutex *lock() {
    static QMutex *const kept = new QMutex;
    return kept;
  }

  static QHash<QObject *, Notes> *notes() {
    static QHash<QObject *, Notes> *const kept =
        new QHash<QObject *, Notes>;
    return kept;
  }

  static void note(QObject *channel, qsizetype index, QObject *object) {
    QMutexLocker locked(lock());
    if (!notes()->contains(channel)) {
      QObject::connect(channel, &QObject::destroyed, [channel]() {
        QMutexLocker locked(lock());
        notes()->remove(channel);
      });
    }
    Notes &of = (*notes())[channel];
    if (of.size() <= index) of.resize(index + 1);
    of[index].address = object;
    of[index].object = object;
  }

  static bool isGone(QObject *channel, qsizetype index, QObject *object) {
    QMutexLocker locked(lock());
    const auto found = notes()->constFind(channel);
    if (found == notes()->constEnd() || found->size() <= index) return false;
    const Note &one = found->at(index);
    return one.address == object && one.object.isNull();
  }

  static QQmlListProperty<QObject> ownOf(QQmlListProperty<QObject> *list) {
    return static_cast<QQmlWebChannel *>(list->object)->registeredObjects();
  }

  static void append(QQmlListProperty<QObject> *list, QObject *object) {
    QQmlListProperty<QObject> own = ownOf(list);
    const qsizetype before = own.count(&own);
    own.append(&own, object);
    if (own.count(&own) > before) note(list->object, before, object);
  }

  static QObject *at(QQmlListProperty<QObject> *list, qsizetype index) {
    QQmlListProperty<QObject> own = ownOf(list);
    QObject *object = own.at(&own, index);
    if (!object || isGone(list->object, index, object)) return nullptr;
    note(list->object, index, object);
    return object;
  }
};

//  QQmlListProperty<QObject> QQmlWebChannel::registeredObjects(), giving
//      no object in the place of one that has gone
extern "C" Q_DECL_EXPORT
QQmlListProperty<QObject> *ritual_cute_qml_web_channel_registered_objects(
    QQmlWebChannel *self) {
  return new QQmlListProperty<QObject>(CuteRegisteredObjects::listOf(self));
}

//  whether one of those objects has gone
extern "C" Q_DECL_EXPORT
bool ritual_cute_qml_web_channel_any_gone(QQmlWebChannel *self) {
  return CuteRegisteredObjects::anyGone(self);
}

//  a QQmlListProperty<QObject> a ritual of QQmlWebChannel gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQmlWebChannel__QQmlListProperty_QObject(
    QQmlListProperty<QObject> *self) {
  delete self;
}
