//  Written by dev_tooling.RitualGenerator from the records of
//  QtDBus/qdbusvirtualobject.h, Qt 6.12.0. Changes made here are lost.
#include <QtDBus/qtdbusglobal.h>
#if !defined(QT_NO_DBUS)
#include <QtDBus/qdbusvirtualobject.h>
#include <QtCore/qstring.h>
#include <QtDBus/qdbusmessage.h>
#include <QtDBus/qdbusconnection.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QDBusVirtualObject that Python can take functions over in. Every QDBusVirtualObject
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DBUS)
typedef QString * (*CuteQDBusVirtualObjectCall0)(const void *, const QString *, int *);
#endif  // !defined(QT_NO_DBUS)
#if !defined(QT_NO_DBUS)
typedef bool (*CuteQDBusVirtualObjectCall1)(const void *, const QDBusMessage *, const QDBusConnection *, int *);
#endif  // !defined(QT_NO_DBUS)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQDBusVirtualObjectCall2)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQDBusVirtualObjectCall3)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDBusVirtualObjectCall4)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDBusVirtualObjectCall5)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDBusVirtualObjectCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDBusVirtualObjectCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDBusVirtualObjectCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQDBusVirtualObject : public QDBusVirtualObject {
public:
  using QDBusVirtualObject::QDBusVirtualObject;
  void *taken[9] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_DBUS)
    if (!std::strcmp(key, "_ZNK18QDBusVirtualObject10introspectERK7QString")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_DBUS)
#if !defined(QT_NO_DBUS)
    if (!std::strcmp(key, "_ZN18QDBusVirtualObject13handleMessageERK12QDBusMessageRK15QDBusConnection")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_DBUS)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if !defined(QT_NO_DBUS)
  //  QString QDBusVirtualObject::introspect(const QString &path) const
  QString introspect(const QString &path) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQDBusVirtualObjectCall0 cuteCall = reinterpret_cast<CuteQDBusVirtualObjectCall0>(taken[0]);
      QString * cuteGiven = cuteCall(this, &path, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QString();
  }
#endif  // !defined(QT_NO_DBUS)

#if !defined(QT_NO_DBUS)
  //  bool QDBusVirtualObject::handleMessage(const QDBusMessage &message,
  //      const QDBusConnection &connection)
  bool handleMessage(
      const QDBusMessage &message,
      const QDBusConnection &connection) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQDBusVirtualObjectCall1 cuteCall = reinterpret_cast<CuteQDBusVirtualObjectCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, &message, &connection, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }
#endif  // !defined(QT_NO_DBUS)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQDBusVirtualObjectCall2 cuteCall = reinterpret_cast<CuteQDBusVirtualObjectCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQDBusVirtualObjectCall3 cuteCall = reinterpret_cast<CuteQDBusVirtualObjectCall3>(taken[3]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQDBusVirtualObjectCall4 cuteCall = reinterpret_cast<CuteQDBusVirtualObjectCall4>(taken[4]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQDBusVirtualObjectCall5 cuteCall = reinterpret_cast<CuteQDBusVirtualObjectCall5>(taken[5]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQDBusVirtualObjectCall6 cuteCall = reinterpret_cast<CuteQDBusVirtualObjectCall6>(taken[6]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQDBusVirtualObjectCall7 cuteCall = reinterpret_cast<CuteQDBusVirtualObjectCall7>(taken[7]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQDBusVirtualObjectCall8 cuteCall = reinterpret_cast<CuteQDBusVirtualObjectCall8>(taken[8]);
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
    return cuteClassMeta ? cuteClassMeta : QDBusVirtualObject::metaObject();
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
    return QDBusVirtualObject::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QDBusVirtualObject::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK18QDBusVirtualObject10metaObjectEv(
    const QDBusVirtualObject *self) {
  return self->metaObject();
}

//  void *QDBusVirtualObject::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN18QDBusVirtualObject11qt_metacastEPKc(
    QDBusVirtualObject *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QDBusVirtualObject::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN18QDBusVirtualObject11qt_metacallEN11QMetaObject4CallEiPPv(
    QDBusVirtualObject *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QDBusVirtualObject::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN18QDBusVirtualObject2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QDBusVirtualObject::tr(s, c, n));
}

//  QDBusVirtualObject::QDBusVirtualObject(QObject *parent)
extern "C" Q_DECL_EXPORT
QDBusVirtualObject *ritual_ZN18QDBusVirtualObjectC1EP7QObject(
    QObject *parent) {
  return new CuteQDBusVirtualObject(parent);
}

//  QDBusVirtualObject::~QDBusVirtualObject()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QDBusVirtualObjectD1Ev(QDBusVirtualObject *self) {
  delete self;
}

//  QString QDBusVirtualObject::introspect(const QString &path) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK18QDBusVirtualObject10introspectERK7QString(
    const QDBusVirtualObject *self,
    const QString *path) {
  return new QString(self->introspect(*path));
}

//  bool QDBusVirtualObject::handleMessage(const QDBusMessage &message, const
//      QDBusConnection &connection)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QDBusVirtualObject13handleMessageERK12QDBusMessageRK15QDBusConnection(
    QDBusVirtualObject *self,
    const QDBusMessage *message,
    const QDBusConnection *connection) {
  return self->handleMessage(*message, *connection);
}

//  a Python function taken by a CuteQDBusVirtualObject, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QDBusVirtualObject(
    QDBusVirtualObject *self,
    const char *key,
    void *call) {
  return static_cast<CuteQDBusVirtualObject *>(self)->take(key, call);
}

//  the method list moc wrote for QDBusVirtualObject, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QDBusVirtualObject() {
  return &QDBusVirtualObject::staticMetaObject;
}

#endif  // !defined(QT_NO_DBUS)
