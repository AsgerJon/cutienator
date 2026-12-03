//  Written by dev_tooling.RitualGenerator from the records of
//  QtDBus/qdbusservicewatcher.h, Qt 6.12.0. Changes made here are lost.
#include <QtDBus/qtdbusglobal.h>
#if !defined(QT_NO_DBUS) && !defined(QT_NO_QOBJECT)
#include <QtDBus/qdbusservicewatcher.h>
#include <QtCore/qstring.h>
#include <QtDBus/qdbusconnection.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>
#include <QtCore/QBindable>
#include <QtCore/QStringList>
#include <QtDBus/QDBusServiceWatcher>

//  A QDBusServiceWatcher that Python can take functions over in. Every QDBusServiceWatcher
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQDBusServiceWatcherCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQDBusServiceWatcherCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDBusServiceWatcherCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDBusServiceWatcherCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDBusServiceWatcherCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDBusServiceWatcherCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDBusServiceWatcherCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQDBusServiceWatcher : public QDBusServiceWatcher {
public:
  using QDBusServiceWatcher::QDBusServiceWatcher;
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
      CuteQDBusServiceWatcherCall0 call = reinterpret_cast<CuteQDBusServiceWatcherCall0>(taken[0]);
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
      CuteQDBusServiceWatcherCall1 call = reinterpret_cast<CuteQDBusServiceWatcherCall1>(taken[1]);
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
      CuteQDBusServiceWatcherCall2 call = reinterpret_cast<CuteQDBusServiceWatcherCall2>(taken[2]);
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
      CuteQDBusServiceWatcherCall3 call = reinterpret_cast<CuteQDBusServiceWatcherCall3>(taken[3]);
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
      CuteQDBusServiceWatcherCall4 call = reinterpret_cast<CuteQDBusServiceWatcherCall4>(taken[4]);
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
      CuteQDBusServiceWatcherCall5 call = reinterpret_cast<CuteQDBusServiceWatcherCall5>(taken[5]);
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
      CuteQDBusServiceWatcherCall6 call = reinterpret_cast<CuteQDBusServiceWatcherCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QDBusServiceWatcher::metaObject();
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
    return QDBusServiceWatcher::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QDBusServiceWatcher::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK19QDBusServiceWatcher10metaObjectEv(
    const QDBusServiceWatcher *self) {
  return self->metaObject();
}

//  void *QDBusServiceWatcher::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN19QDBusServiceWatcher11qt_metacastEPKc(
    QDBusServiceWatcher *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QDBusServiceWatcher::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN19QDBusServiceWatcher11qt_metacallEN11QMetaObject4CallEiPPv(
    QDBusServiceWatcher *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QDBusServiceWatcher::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN19QDBusServiceWatcher2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QDBusServiceWatcher::tr(s, c, n));
}

//  QDBusServiceWatcher::QDBusServiceWatcher(QObject *parent)
extern "C" Q_DECL_EXPORT
QDBusServiceWatcher *ritual_ZN19QDBusServiceWatcherC1EP7QObject(
    QObject *parent) {
  return new CuteQDBusServiceWatcher(parent);
}

//  QDBusServiceWatcher::QDBusServiceWatcher(const QString &service, const
//      QDBusConnection &connection, WatchMode watchMode, QObject *parent)
extern "C" Q_DECL_EXPORT
QDBusServiceWatcher *ritual_ZN19QDBusServiceWatcherC1ERK7QStringRK15QDBusConnection6QFlagsINS_13WatchModeFlagEEP7QObject(
    const QString *service,
    const QDBusConnection *connection,
    int watchMode,
    QObject *parent) {
  return new CuteQDBusServiceWatcher(
      *service,
      *connection,
      QFlags<QDBusServiceWatcher::WatchModeFlag>::fromInt(watchMode),
      parent);
}

//  QDBusServiceWatcher::~QDBusServiceWatcher()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QDBusServiceWatcherD1Ev(QDBusServiceWatcher *self) {
  delete self;
}

//  QStringList QDBusServiceWatcher::watchedServices() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK19QDBusServiceWatcher15watchedServicesEv(
    const QDBusServiceWatcher *self) {
  return new QList<QString>(self->watchedServices());
}

//  void QDBusServiceWatcher::setWatchedServices(const QStringList &services)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QDBusServiceWatcher18setWatchedServicesERK5QListI7QStringE(
    QDBusServiceWatcher *self,
    const QList<QString> *services) {
  self->setWatchedServices(*services);
}

//  void QDBusServiceWatcher::addWatchedService(const QString &newService)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QDBusServiceWatcher17addWatchedServiceERK7QString(
    QDBusServiceWatcher *self,
    const QString *newService) {
  self->addWatchedService(*newService);
}

//  bool QDBusServiceWatcher::removeWatchedService(const QString &service)
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QDBusServiceWatcher20removeWatchedServiceERK7QString(
    QDBusServiceWatcher *self,
    const QString *service) {
  return self->removeWatchedService(*service);
}

//  QBindable<QStringList> QDBusServiceWatcher::bindableWatchedServices()
extern "C" Q_DECL_EXPORT
QBindable<QStringList> *ritual_ZN19QDBusServiceWatcher23bindableWatchedServicesEv(
    QDBusServiceWatcher *self) {
  return new QBindable<QStringList>(self->bindableWatchedServices());
}

//  WatchMode QDBusServiceWatcher::watchMode() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK19QDBusServiceWatcher9watchModeEv(
    const QDBusServiceWatcher *self) {
  return static_cast<int>(self->watchMode().toInt());
}

//  void QDBusServiceWatcher::setWatchMode(WatchMode mode)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QDBusServiceWatcher12setWatchModeE6QFlagsINS_13WatchModeFlagEE(
    QDBusServiceWatcher *self,
    int mode) {
  self->setWatchMode(
      QFlags<QDBusServiceWatcher::WatchModeFlag>::fromInt(mode));
}

//  QBindable<WatchMode> QDBusServiceWatcher::bindableWatchMode()
extern "C" Q_DECL_EXPORT
QBindable<QDBusServiceWatcher::WatchMode> *ritual_ZN19QDBusServiceWatcher17bindableWatchModeEv(
    QDBusServiceWatcher *self) {
  return new QBindable<QDBusServiceWatcher::WatchMode>(
      self->bindableWatchMode());
}

//  QDBusConnection QDBusServiceWatcher::connection() const
extern "C" Q_DECL_EXPORT
QDBusConnection *ritual_ZNK19QDBusServiceWatcher10connectionEv(
    const QDBusServiceWatcher *self) {
  return new QDBusConnection(self->connection());
}

//  void QDBusServiceWatcher::setConnection(const QDBusConnection
//      &connection)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QDBusServiceWatcher13setConnectionERK15QDBusConnection(
    QDBusServiceWatcher *self,
    const QDBusConnection *connection) {
  self->setConnection(*connection);
}

//  void QDBusServiceWatcher::serviceRegistered(const QString &service)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QDBusServiceWatcher17serviceRegisteredERK7QString(
    QDBusServiceWatcher *self,
    const QString *service) {
  self->serviceRegistered(*service);
}

//  void QDBusServiceWatcher::serviceUnregistered(const QString &service)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QDBusServiceWatcher19serviceUnregisteredERK7QString(
    QDBusServiceWatcher *self,
    const QString *service) {
  self->serviceUnregistered(*service);
}

//  void QDBusServiceWatcher::serviceOwnerChanged(const QString &service,
//      const QString &oldOwner, const QString &newOwner)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QDBusServiceWatcher19serviceOwnerChangedERK7QStringS2_S2_(
    QDBusServiceWatcher *self,
    const QString *service,
    const QString *oldOwner,
    const QString *newOwner) {
  self->serviceOwnerChanged(*service, *oldOwner, *newOwner);
}

//  QDBusServiceWatcherPrivate *QDBusServiceWatcher::d_func()
extern "C" Q_DECL_EXPORT
QDBusServiceWatcherPrivate *ritual_ZN19QDBusServiceWatcher6d_funcEv(
    QDBusServiceWatcher *self) {
  return self->d_func();
}

//  const QDBusServiceWatcherPrivate *QDBusServiceWatcher::d_func() const
extern "C" Q_DECL_EXPORT
const QDBusServiceWatcherPrivate *ritual_ZNK19QDBusServiceWatcher6d_funcEv(
    const QDBusServiceWatcher *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQDBusServiceWatcher, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QDBusServiceWatcher(
    QDBusServiceWatcher *self,
    const char *key,
    void *call) {
  return static_cast<CuteQDBusServiceWatcher *>(self)->take(key, call);
}

//  the method list moc wrote for QDBusServiceWatcher, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QDBusServiceWatcher() {
  return &QDBusServiceWatcher::staticMetaObject;
}

//  a QBindable<QStringList> a ritual of QDBusServiceWatcher gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QDBusServiceWatcher__QBindable_QStringList(
    QBindable<QStringList> *self) {
  delete self;
}

//  a QBindable<QDBusServiceWatcher::WatchMode> a ritual of
//      QDBusServiceWatcher gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QDBusServiceWatcher__QBindable_QDBusServiceWatcher_WatchMode(
    QBindable<QDBusServiceWatcher::WatchMode> *self) {
  delete self;
}

#endif  // !defined(QT_NO_DBUS) && !defined(QT_NO_QOBJECT)
