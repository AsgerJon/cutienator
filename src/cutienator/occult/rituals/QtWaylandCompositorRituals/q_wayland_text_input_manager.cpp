//  Written by dev_tooling.RitualGenerator from the records of
//  QtWaylandCompositor/qwaylandtextinputmanager.h, Qt 6.12.0. Changes made
//  here are lost, save the base class, what stands on it, by hand on
//  2026-12-26 (the ledger's P339), and kept by hand; see
//  bin/dev_tooling/by_hand.txt.
#include <QtWaylandCompositor/qwaylandtextinputmanager.h>
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QWaylandTextInputManager that Python can take functions over in. Every QWaylandTextInputManager
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQWaylandTextInputManagerCall0)(const void *, int *);
typedef void * (*CuteQWaylandTextInputManagerCall1)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQWaylandTextInputManagerCall2)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQWaylandTextInputManagerCall3)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandTextInputManagerCall4)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandTextInputManagerCall5)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandTextInputManagerCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandTextInputManagerCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandTextInputManagerCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQWaylandTextInputManager : public QWaylandTextInputManager {
public:
  using QWaylandTextInputManager::QWaylandTextInputManager;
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

  //  void QWaylandTextInputManager::initialize()
  void initialize() override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQWaylandTextInputManagerCall0 cuteCall = reinterpret_cast<CuteQWaylandTextInputManagerCall0>(taken[0]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QWaylandTextInputManager::initialize();
  }

  //  const struct wl_interface
  //      *QWaylandCompositorExtension::extensionInterface() const
  const struct wl_interface *extensionInterface() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQWaylandTextInputManagerCall1 cuteCall = reinterpret_cast<CuteQWaylandTextInputManagerCall1>(taken[1]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<const struct wl_interface *>(cuteGiven);
    }
    return QWaylandTextInputManager::extensionInterface();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QWaylandCompositorExtension::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQWaylandTextInputManagerCall2 cuteCall = reinterpret_cast<CuteQWaylandTextInputManagerCall2>(taken[2]);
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
      CuteQWaylandTextInputManagerCall3 cuteCall = reinterpret_cast<CuteQWaylandTextInputManagerCall3>(taken[3]);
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
      CuteQWaylandTextInputManagerCall4 cuteCall = reinterpret_cast<CuteQWaylandTextInputManagerCall4>(taken[4]);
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
      CuteQWaylandTextInputManagerCall5 cuteCall = reinterpret_cast<CuteQWaylandTextInputManagerCall5>(taken[5]);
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
      CuteQWaylandTextInputManagerCall6 cuteCall = reinterpret_cast<CuteQWaylandTextInputManagerCall6>(taken[6]);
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
      CuteQWaylandTextInputManagerCall7 cuteCall = reinterpret_cast<CuteQWaylandTextInputManagerCall7>(taken[7]);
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
      CuteQWaylandTextInputManagerCall8 cuteCall = reinterpret_cast<CuteQWaylandTextInputManagerCall8>(taken[8]);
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
    return cuteClassMeta ? cuteClassMeta : QWaylandTextInputManager::metaObject();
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
    return QWaylandTextInputManager::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QWaylandTextInputManager::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK24QWaylandTextInputManager10metaObjectEv(
    const QWaylandTextInputManager *self) {
  return self->metaObject();
}

//  void *QWaylandTextInputManager::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN24QWaylandTextInputManager11qt_metacastEPKc(
    QWaylandTextInputManager *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QWaylandTextInputManager::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN24QWaylandTextInputManager11qt_metacallEN11QMetaObject4CallEiPPv(
    QWaylandTextInputManager *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QWaylandTextInputManager::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN24QWaylandTextInputManager2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QWaylandTextInputManager::tr(s, c, n));
}

//  QWaylandTextInputManager::QWaylandTextInputManager()
extern "C" Q_DECL_EXPORT
QWaylandTextInputManager *ritual_ZN24QWaylandTextInputManagerC1Ev() {
  return new CuteQWaylandTextInputManager();
}

//  QWaylandTextInputManager::QWaylandTextInputManager(QWaylandCompositor
//      *compositor)
extern "C" Q_DECL_EXPORT
QWaylandTextInputManager *ritual_ZN24QWaylandTextInputManagerC1EP18QWaylandCompositor(
    QWaylandCompositor *compositor) {
  return new CuteQWaylandTextInputManager(compositor);
}

//  void QWaylandTextInputManager::initialize()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QWaylandTextInputManager10initializeEv(
    QWaylandTextInputManager *self) {
  self->initialize();
}

//  const struct wl_interface *QWaylandTextInputManager::interface()
extern "C" Q_DECL_EXPORT
const struct wl_interface *ritual_ZN24QWaylandTextInputManager9interfaceEv() {
  return QWaylandTextInputManager::interface();
}

//  QByteArray QWaylandTextInputManager::interfaceName()
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN24QWaylandTextInputManager13interfaceNameEv() {
  return new QByteArray(QWaylandTextInputManager::interfaceName());
}

//  a Python function taken by a CuteQWaylandTextInputManager, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QWaylandTextInputManager(
    QWaylandTextInputManager *self,
    const char *key,
    void *call) {
  return static_cast<CuteQWaylandTextInputManager *>(self)->take(key, call);
}

//  the method list moc wrote for QWaylandTextInputManager, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QWaylandTextInputManager() {
  return &QWaylandTextInputManager::staticMetaObject;
}

//  void QWaylandTextInputManager::initialize()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN24QWaylandTextInputManager10initializeEv(
    QWaylandTextInputManager *self) {
  self->QWaylandTextInputManager::initialize();
}
