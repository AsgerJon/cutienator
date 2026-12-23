//  Written by dev_tooling.RitualGenerator from the records of
//  QtDBus/qdbusabstractinterface.h, Qt 6.12.0. Edited by hand on 2026-12-23 (the
//  ledger's P247): cuteHasNoBus, before each call. Kept as it is when the
//  generator runs again.
#include <QtDBus/qtdbusglobal.h>
#if !defined(QT_NO_DBUS)
#include <QtDBus/qdbusabstractinterface.h>
#include <QtCore/qstring.h>
#include <QtDBus/qdbusconnection.h>
#include <QtDBus/qdbuserror.h>
#include <QtDBus/qdbusmessage.h>
#include <QtCore/qvariant.h>
#include <QtDBus/qdbuspendingcall.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  By hand on 2026-12-23 (the ledger's P247): whether an interface of no
//  service is one of no bus either. Qt asks the bus then which kind it is,
//  through nothing. For the rituals of all that calls or reads a property.
static bool cuteHasNoBus(const QDBusAbstractInterface *self) {
  return self->service().isEmpty() && !self->connection().isConnected();
}
static QDBusError cuteNoBusError() {
  return QDBusError(
      QDBusError::Disconnected,
      QStringLiteral("Not connected to D-Bus server"));
}

//  Only a class built on QDBusAbstractInterface may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQDBusAbstractInterface : QDBusAbstractInterface {
  using QDBusAbstractInterface::connectNotify;
  using QDBusAbstractInterface::disconnectNotify;
};

//  A QDBusAbstractInterface that Python can take functions over in. Every QDBusAbstractInterface
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_DBUS)
typedef void (*CuteQDBusAbstractInterfaceCall0)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_DBUS)
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_DBUS)
typedef void (*CuteQDBusAbstractInterfaceCall1)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_DBUS)
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQDBusAbstractInterfaceCall2)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQDBusAbstractInterfaceCall3)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDBusAbstractInterfaceCall4)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDBusAbstractInterfaceCall5)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDBusAbstractInterfaceCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQDBusAbstractInterface : public QDBusAbstractInterface {
public:
  using QDBusAbstractInterface::QDBusAbstractInterface;
  void *taken[7] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_DBUS)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_DBUS)
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_DBUS)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_DBUS)
#endif  // !defined(QT_NO_QOBJECT)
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
    return false;
  }

#if !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_DBUS)
  //  void QDBusAbstractInterface::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQDBusAbstractInterfaceCall0 cuteCall = reinterpret_cast<CuteQDBusAbstractInterfaceCall0>(taken[0]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QDBusAbstractInterface::connectNotify(signal);
  }
#endif  // !defined(QT_NO_DBUS)
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_DBUS)
  //  void QDBusAbstractInterface::disconnectNotify(const QMetaMethod
  //      &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQDBusAbstractInterfaceCall1 cuteCall = reinterpret_cast<CuteQDBusAbstractInterfaceCall1>(taken[1]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QDBusAbstractInterface::disconnectNotify(signal);
  }
#endif  // !defined(QT_NO_DBUS)
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQDBusAbstractInterfaceCall2 cuteCall = reinterpret_cast<CuteQDBusAbstractInterfaceCall2>(taken[2]);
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
      CuteQDBusAbstractInterfaceCall3 cuteCall = reinterpret_cast<CuteQDBusAbstractInterfaceCall3>(taken[3]);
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
      CuteQDBusAbstractInterfaceCall4 cuteCall = reinterpret_cast<CuteQDBusAbstractInterfaceCall4>(taken[4]);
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
      CuteQDBusAbstractInterfaceCall5 cuteCall = reinterpret_cast<CuteQDBusAbstractInterfaceCall5>(taken[5]);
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
      CuteQDBusAbstractInterfaceCall6 cuteCall = reinterpret_cast<CuteQDBusAbstractInterfaceCall6>(taken[6]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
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
    return cuteClassMeta ? cuteClassMeta : QDBusAbstractInterface::metaObject();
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
    return QDBusAbstractInterface::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QDBusAbstractInterface::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK22QDBusAbstractInterface10metaObjectEv(
    const QDBusAbstractInterface *self) {
  return self->metaObject();
}

//  void *QDBusAbstractInterface::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN22QDBusAbstractInterface11qt_metacastEPKc(
    QDBusAbstractInterface *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QDBusAbstractInterface::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN22QDBusAbstractInterface11qt_metacallEN11QMetaObject4CallEiPPv(
    QDBusAbstractInterface *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QDBusAbstractInterface::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN22QDBusAbstractInterface2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QDBusAbstractInterface::tr(s, c, n));
}

//  QDBusAbstractInterface::~QDBusAbstractInterface()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QDBusAbstractInterfaceD1Ev(QDBusAbstractInterface *self) {
  delete self;
}

//  bool QDBusAbstractInterface::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK22QDBusAbstractInterface7isValidEv(
    const QDBusAbstractInterface *self) {
  return self->isValid();
}

//  QDBusConnection QDBusAbstractInterface::connection() const
extern "C" Q_DECL_EXPORT
QDBusConnection *ritual_ZNK22QDBusAbstractInterface10connectionEv(
    const QDBusAbstractInterface *self) {
  return new QDBusConnection(self->connection());
}

//  QString QDBusAbstractInterface::service() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK22QDBusAbstractInterface7serviceEv(
    const QDBusAbstractInterface *self) {
  return new QString(self->service());
}

//  QString QDBusAbstractInterface::path() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK22QDBusAbstractInterface4pathEv(
    const QDBusAbstractInterface *self) {
  return new QString(self->path());
}

//  QString QDBusAbstractInterface::interface() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK22QDBusAbstractInterface9interfaceEv(
    const QDBusAbstractInterface *self) {
  return new QString(self->interface());
}

//  QDBusError QDBusAbstractInterface::lastError() const
extern "C" Q_DECL_EXPORT
QDBusError *ritual_ZNK22QDBusAbstractInterface9lastErrorEv(
    const QDBusAbstractInterface *self) {
  return new QDBusError(self->lastError());
}

//  void QDBusAbstractInterface::setTimeout(int timeout)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QDBusAbstractInterface10setTimeoutEi(
    QDBusAbstractInterface *self,
    int timeout) {
  self->setTimeout(timeout);
}

//  int QDBusAbstractInterface::timeout() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK22QDBusAbstractInterface7timeoutEv(
    const QDBusAbstractInterface *self) {
  return self->timeout();
}

//  void QDBusAbstractInterface::setInteractiveAuthorizationAllowed(bool
//      enable)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QDBusAbstractInterface34setInteractiveAuthorizationAllowedEb(
    QDBusAbstractInterface *self,
    bool enable) {
  self->setInteractiveAuthorizationAllowed(enable);
}

//  bool QDBusAbstractInterface::isInteractiveAuthorizationAllowed() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK22QDBusAbstractInterface33isInteractiveAuthorizationAllowedEv(
    const QDBusAbstractInterface *self) {
  return self->isInteractiveAuthorizationAllowed();
}

//  QDBusMessage QDBusAbstractInterface::call(const QString &method)
extern "C" Q_DECL_EXPORT
QDBusMessage *ritual_ZN22QDBusAbstractInterface4callERK7QString(
    QDBusAbstractInterface *self,
    const QString *method) {
  return new QDBusMessage(self->call(*method));
}

//  QDBusMessage QDBusAbstractInterface::call(QDBus::CallMode mode, const
//      QString &method)
extern "C" Q_DECL_EXPORT
QDBusMessage *ritual_ZN22QDBusAbstractInterface4callEN5QDBus8CallModeERK7QString(
    QDBusAbstractInterface *self,
    QDBus::CallMode mode,
    const QString *method) {
  if (cuteHasNoBus(self))
    return new QDBusMessage(
        QDBusMessage::createError(cuteNoBusError()));
  return new QDBusMessage(self->call(mode, *method));
}

//  QDBusMessage QDBusAbstractInterface::callWithArgumentList(QDBus::CallMode
//      mode, const QString &method, const QList<QVariant> &args)
extern "C" Q_DECL_EXPORT
QDBusMessage *ritual_ZN22QDBusAbstractInterface20callWithArgumentListEN5QDBus8CallModeERK7QStringRK5QListI8QVariantE(
    QDBusAbstractInterface *self,
    QDBus::CallMode mode,
    const QString *method,
    const QList<QVariant> *args) {
  if (cuteHasNoBus(self))
    return new QDBusMessage(
        QDBusMessage::createError(cuteNoBusError()));
  return new QDBusMessage(self->callWithArgumentList(mode, *method, *args));
}

//  bool QDBusAbstractInterface::callWithCallback(const QString &method,
//      const QList<QVariant> &args, QObject *receiver, const char *member,
//      const char *errorSlot)
extern "C" Q_DECL_EXPORT
bool ritual_ZN22QDBusAbstractInterface16callWithCallbackERK7QStringRK5QListI8QVariantEP7QObjectPKcSB_(
    QDBusAbstractInterface *self,
    const QString *method,
    const QList<QVariant> *args,
    QObject *receiver,
    const char *member,
    const char *errorSlot) {
  if (cuteHasNoBus(self))
    return false;
  return self->callWithCallback(*method, *args, receiver, member, errorSlot);
}

//  bool QDBusAbstractInterface::callWithCallback(const QString &method,
//      const QList<QVariant> &args, QObject *receiver, const char *member)
extern "C" Q_DECL_EXPORT
bool ritual_ZN22QDBusAbstractInterface16callWithCallbackERK7QStringRK5QListI8QVariantEP7QObjectPKc(
    QDBusAbstractInterface *self,
    const QString *method,
    const QList<QVariant> *args,
    QObject *receiver,
    const char *member) {
  if (cuteHasNoBus(self))
    return false;
  return self->callWithCallback(*method, *args, receiver, member);
}

//  QDBusPendingCall QDBusAbstractInterface::asyncCall(const QString &method)
extern "C" Q_DECL_EXPORT
QDBusPendingCall *ritual_ZN22QDBusAbstractInterface9asyncCallERK7QString(
    QDBusAbstractInterface *self,
    const QString *method) {
  if (cuteHasNoBus(self))
    return new QDBusPendingCall(
        QDBusPendingCall::fromError(cuteNoBusError()));
  return new QDBusPendingCall(self->asyncCall(*method));
}

//  QDBusPendingCall QDBusAbstractInterface::asyncCallWithArgumentList(const
//      QString &method, const QList<QVariant> &args)
extern "C" Q_DECL_EXPORT
QDBusPendingCall *ritual_ZN22QDBusAbstractInterface25asyncCallWithArgumentListERK7QStringRK5QListI8QVariantE(
    QDBusAbstractInterface *self,
    const QString *method,
    const QList<QVariant> *args) {
  if (cuteHasNoBus(self))
    return new QDBusPendingCall(
        QDBusPendingCall::fromError(cuteNoBusError()));
  return new QDBusPendingCall(
      self->asyncCallWithArgumentList(
          *method,
          *args));
}

//  QDBusAbstractInterface::QDBusAbstractInterface(const QString &service,
//      const QString &path, const char *interface, const QDBusConnection
//      &connection, QObject *parent)
extern "C" Q_DECL_EXPORT
QDBusAbstractInterface *ritual_ZN22QDBusAbstractInterfaceC1ERK7QStringS2_PKcRK15QDBusConnectionP7QObject(
    const QString *service,
    const QString *path,
    const char *interface,
    const QDBusConnection *connection,
    QObject *parent) {
  return new CuteQDBusAbstractInterface(
      *service,
      *path,
      interface,
      *connection,
      parent);
}

//  void QDBusAbstractInterface::connectNotify(const QMetaMethod &signal)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QDBusAbstractInterface13connectNotifyERK11QMetaMethod(
    QDBusAbstractInterface *self,
    const QMetaMethod *signal) {
  self->connectNotify(*signal);
}

//  void QDBusAbstractInterface::disconnectNotify(const QMetaMethod &signal)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QDBusAbstractInterface16disconnectNotifyERK11QMetaMethod(
    QDBusAbstractInterface *self,
    const QMetaMethod *signal) {
  self->disconnectNotify(*signal);
}

//  QVariant QDBusAbstractInterface::internalPropGet(const char *propname)
//      const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK22QDBusAbstractInterface15internalPropGetEPKc(
    const QDBusAbstractInterface *self,
    const char *propname) {
  if (cuteHasNoBus(self))
    return new QVariant();
  return new QVariant(self->internalPropGet(propname));
}

//  void QDBusAbstractInterface::internalPropSet(const char *propname, const
//      QVariant &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QDBusAbstractInterface15internalPropSetEPKcRK8QVariant(
    QDBusAbstractInterface *self,
    const char *propname,
    const QVariant *value) {
  if (cuteHasNoBus(self))
    return;
  self->internalPropSet(propname, *value);
}

//  QDBusMessage QDBusAbstractInterface::internalConstCall(QDBus::CallMode
//      mode, const QString &method, const QList<QVariant> &args) const
extern "C" Q_DECL_EXPORT
QDBusMessage *ritual_ZNK22QDBusAbstractInterface17internalConstCallEN5QDBus8CallModeERK7QStringRK5QListI8QVariantE(
    const QDBusAbstractInterface *self,
    QDBus::CallMode mode,
    const QString *method,
    const QList<QVariant> *args) {
  if (cuteHasNoBus(self))
    return new QDBusMessage(
        QDBusMessage::createError(cuteNoBusError()));
  return new QDBusMessage(self->internalConstCall(mode, *method, *args));
}

//  a Python function taken by a CuteQDBusAbstractInterface, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QDBusAbstractInterface(
    QDBusAbstractInterface *self,
    const char *key,
    void *call) {
  return static_cast<CuteQDBusAbstractInterface *>(self)->take(key, call);
}

//  the method list moc wrote for QDBusAbstractInterface, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QDBusAbstractInterface() {
  return &QDBusAbstractInterface::staticMetaObject;
}

//  void QDBusAbstractInterface::connectNotify(const QMetaMethod &signal)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN22QDBusAbstractInterface13connectNotifyERK11QMetaMethod(
    QDBusAbstractInterface *self,
    const QMetaMethod *signal) {
  static_cast<OwnQDBusAbstractInterface *>(self)->OwnQDBusAbstractInterface::connectNotify(
      *signal);
}

//  void QDBusAbstractInterface::disconnectNotify(const QMetaMethod &signal)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN22QDBusAbstractInterface16disconnectNotifyERK11QMetaMethod(
    QDBusAbstractInterface *self,
    const QMetaMethod *signal) {
  static_cast<OwnQDBusAbstractInterface *>(self)->OwnQDBusAbstractInterface::disconnectNotify(
      *signal);
}

#endif  // !defined(QT_NO_DBUS)
