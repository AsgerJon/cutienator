//  Written by dev_tooling.RitualGenerator from the records of
//  QtWaylandCompositor/qwaylandqtwindowmanager.h, Qt 6.12.0. Changes made
//  here are lost, save the base class, what stands on it, by hand on
//  2026-12-26 (the ledger's P339), and kept by hand; see
//  bin/dev_tooling/by_hand.txt.
#include <QtWaylandCompositor/qwaylandqtwindowmanager.h>
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qurl.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QWaylandQtWindowManager that Python can take functions over in. Every QWaylandQtWindowManager
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQWaylandQtWindowManagerCall0)(const void *, int *);
typedef void * (*CuteQWaylandQtWindowManagerCall1)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQWaylandQtWindowManagerCall2)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQWaylandQtWindowManagerCall3)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandQtWindowManagerCall4)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandQtWindowManagerCall5)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandQtWindowManagerCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandQtWindowManagerCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandQtWindowManagerCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQWaylandQtWindowManager : public QWaylandQtWindowManager {
public:
  using QWaylandQtWindowManager::QWaylandQtWindowManager;
  void *taken[9] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN27QWaylandCompositorExtension10initializeEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK27QWaylandCompositorExtension18extensionInterfaceEv")) {
      taken[1] = call;
      return true;
    }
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

  //  void QWaylandQtWindowManager::initialize()
  void initialize() override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQWaylandQtWindowManagerCall0 cuteCall = reinterpret_cast<CuteQWaylandQtWindowManagerCall0>(taken[0]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QWaylandQtWindowManager::initialize();
  }

  //  const struct wl_interface
  //      *QWaylandCompositorExtension::extensionInterface() const
  const struct wl_interface *extensionInterface() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQWaylandQtWindowManagerCall1 cuteCall = reinterpret_cast<CuteQWaylandQtWindowManagerCall1>(taken[1]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<const struct wl_interface *>(cuteGiven);
    }
    return QWaylandQtWindowManager::extensionInterface();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QWaylandCompositorExtension::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQWaylandQtWindowManagerCall2 cuteCall = reinterpret_cast<CuteQWaylandQtWindowManagerCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWaylandCompositorExtension::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQWaylandQtWindowManagerCall3 cuteCall = reinterpret_cast<CuteQWaylandQtWindowManagerCall3>(taken[3]);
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
      CuteQWaylandQtWindowManagerCall4 cuteCall = reinterpret_cast<CuteQWaylandQtWindowManagerCall4>(taken[4]);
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
      CuteQWaylandQtWindowManagerCall5 cuteCall = reinterpret_cast<CuteQWaylandQtWindowManagerCall5>(taken[5]);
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
      CuteQWaylandQtWindowManagerCall6 cuteCall = reinterpret_cast<CuteQWaylandQtWindowManagerCall6>(taken[6]);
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
      CuteQWaylandQtWindowManagerCall7 cuteCall = reinterpret_cast<CuteQWaylandQtWindowManagerCall7>(taken[7]);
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
      CuteQWaylandQtWindowManagerCall8 cuteCall = reinterpret_cast<CuteQWaylandQtWindowManagerCall8>(taken[8]);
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
    return cuteClassMeta ? cuteClassMeta : QWaylandQtWindowManager::metaObject();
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
    return QWaylandQtWindowManager::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QWaylandQtWindowManager::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK23QWaylandQtWindowManager10metaObjectEv(
    const QWaylandQtWindowManager *self) {
  return self->metaObject();
}

//  void *QWaylandQtWindowManager::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN23QWaylandQtWindowManager11qt_metacastEPKc(
    QWaylandQtWindowManager *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QWaylandQtWindowManager::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN23QWaylandQtWindowManager11qt_metacallEN11QMetaObject4CallEiPPv(
    QWaylandQtWindowManager *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QWaylandQtWindowManager::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN23QWaylandQtWindowManager2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QWaylandQtWindowManager::tr(s, c, n));
}

//  QWaylandQtWindowManager::QWaylandQtWindowManager()
extern "C" Q_DECL_EXPORT
QWaylandQtWindowManager *ritual_ZN23QWaylandQtWindowManagerC1Ev() {
  return new CuteQWaylandQtWindowManager();
}

//  QWaylandQtWindowManager::QWaylandQtWindowManager(QWaylandCompositor
//      *compositor)
extern "C" Q_DECL_EXPORT
QWaylandQtWindowManager *ritual_ZN23QWaylandQtWindowManagerC1EP18QWaylandCompositor(
    QWaylandCompositor *compositor) {
  return new CuteQWaylandQtWindowManager(compositor);
}

//  bool QWaylandQtWindowManager::showIsFullScreen() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK23QWaylandQtWindowManager16showIsFullScreenEv(
    const QWaylandQtWindowManager *self) {
  return self->showIsFullScreen();
}

//  void QWaylandQtWindowManager::setShowIsFullScreen(bool value)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QWaylandQtWindowManager19setShowIsFullScreenEb(
    QWaylandQtWindowManager *self,
    bool value) {
  self->setShowIsFullScreen(value);
}

//  void QWaylandQtWindowManager::sendQuitMessage(QWaylandClient *client)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QWaylandQtWindowManager15sendQuitMessageEP14QWaylandClient(
    QWaylandQtWindowManager *self,
    QWaylandClient *client) {
  self->sendQuitMessage(client);
}

//  void QWaylandQtWindowManager::initialize()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QWaylandQtWindowManager10initializeEv(
    QWaylandQtWindowManager *self) {
  self->initialize();
}

//  const struct wl_interface *QWaylandQtWindowManager::interface()
extern "C" Q_DECL_EXPORT
const struct wl_interface *ritual_ZN23QWaylandQtWindowManager9interfaceEv() {
  return QWaylandQtWindowManager::interface();
}

//  QByteArray QWaylandQtWindowManager::interfaceName()
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN23QWaylandQtWindowManager13interfaceNameEv() {
  return new QByteArray(QWaylandQtWindowManager::interfaceName());
}

//  void QWaylandQtWindowManager::showIsFullScreenChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QWaylandQtWindowManager23showIsFullScreenChangedEv(
    QWaylandQtWindowManager *self) {
  self->showIsFullScreenChanged();
}

//  void QWaylandQtWindowManager::openUrl(QWaylandClient *client, const QUrl
//      &url)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QWaylandQtWindowManager7openUrlEP14QWaylandClientRK4QUrl(
    QWaylandQtWindowManager *self,
    QWaylandClient *client,
    const QUrl *url) {
  self->openUrl(client, *url);
}

//  a Python function taken by a CuteQWaylandQtWindowManager, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QWaylandQtWindowManager(
    QWaylandQtWindowManager *self,
    const char *key,
    void *call) {
  return static_cast<CuteQWaylandQtWindowManager *>(self)->take(key, call);
}

//  the method list moc wrote for QWaylandQtWindowManager, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QWaylandQtWindowManager() {
  return &QWaylandQtWindowManager::staticMetaObject;
}

//  void QWaylandQtWindowManager::initialize()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN23QWaylandQtWindowManager10initializeEv(
    QWaylandQtWindowManager *self) {
  self->QWaylandQtWindowManager::initialize();
}
