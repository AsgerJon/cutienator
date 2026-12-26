//  Written by dev_tooling.RitualGenerator from the records of
//  QtWaylandCompositor/qwaylandxdgshell.h, Qt 6.12.0. Changes made here are
//  lost, save the base class, what stands on it, by hand on 2026-12-26 (the
//  ledger's P339), and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <QtWaylandCompositor/qwaylandxdgshell.h>
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QWaylandXdgShell that Python can take functions over in. Every QWaylandXdgShell
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQWaylandXdgShellCall0)(const void *, int *);
typedef void * (*CuteQWaylandXdgShellCall1)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQWaylandXdgShellCall2)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQWaylandXdgShellCall3)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandXdgShellCall4)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandXdgShellCall5)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandXdgShellCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandXdgShellCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandXdgShellCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQWaylandXdgShell : public QWaylandXdgShell {
public:
  using QWaylandXdgShell::QWaylandXdgShell;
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

  //  void QWaylandXdgShell::initialize()
  void initialize() override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQWaylandXdgShellCall0 cuteCall = reinterpret_cast<CuteQWaylandXdgShellCall0>(taken[0]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QWaylandXdgShell::initialize();
  }

  //  const struct wl_interface
  //      *QWaylandCompositorExtension::extensionInterface() const
  const struct wl_interface *extensionInterface() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQWaylandXdgShellCall1 cuteCall = reinterpret_cast<CuteQWaylandXdgShellCall1>(taken[1]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<const struct wl_interface *>(cuteGiven);
    }
    return QWaylandXdgShell::extensionInterface();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QWaylandCompositorExtension::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQWaylandXdgShellCall2 cuteCall = reinterpret_cast<CuteQWaylandXdgShellCall2>(taken[2]);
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
      CuteQWaylandXdgShellCall3 cuteCall = reinterpret_cast<CuteQWaylandXdgShellCall3>(taken[3]);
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
      CuteQWaylandXdgShellCall4 cuteCall = reinterpret_cast<CuteQWaylandXdgShellCall4>(taken[4]);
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
      CuteQWaylandXdgShellCall5 cuteCall = reinterpret_cast<CuteQWaylandXdgShellCall5>(taken[5]);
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
      CuteQWaylandXdgShellCall6 cuteCall = reinterpret_cast<CuteQWaylandXdgShellCall6>(taken[6]);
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
      CuteQWaylandXdgShellCall7 cuteCall = reinterpret_cast<CuteQWaylandXdgShellCall7>(taken[7]);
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
      CuteQWaylandXdgShellCall8 cuteCall = reinterpret_cast<CuteQWaylandXdgShellCall8>(taken[8]);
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
    return cuteClassMeta ? cuteClassMeta : QWaylandXdgShell::metaObject();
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
    return QWaylandXdgShell::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QWaylandXdgShell::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK16QWaylandXdgShell10metaObjectEv(
    const QWaylandXdgShell *self) {
  return self->metaObject();
}

//  void *QWaylandXdgShell::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN16QWaylandXdgShell11qt_metacastEPKc(
    QWaylandXdgShell *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QWaylandXdgShell::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN16QWaylandXdgShell11qt_metacallEN11QMetaObject4CallEiPPv(
    QWaylandXdgShell *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QWaylandXdgShell::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN16QWaylandXdgShell2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QWaylandXdgShell::tr(s, c, n));
}

//  QWaylandXdgShell::QWaylandXdgShell()
extern "C" Q_DECL_EXPORT
QWaylandXdgShell *ritual_ZN16QWaylandXdgShellC1Ev() {
  return new CuteQWaylandXdgShell();
}

//  QWaylandXdgShell::QWaylandXdgShell(QWaylandCompositor *compositor)
extern "C" Q_DECL_EXPORT
QWaylandXdgShell *ritual_ZN16QWaylandXdgShellC1EP18QWaylandCompositor(
    QWaylandCompositor *compositor) {
  return new CuteQWaylandXdgShell(compositor);
}

//  void QWaylandXdgShell::initialize()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QWaylandXdgShell10initializeEv(QWaylandXdgShell *self) {
  self->initialize();
}

//  const struct wl_interface *QWaylandXdgShell::interface()
extern "C" Q_DECL_EXPORT
const struct wl_interface *ritual_ZN16QWaylandXdgShell9interfaceEv() {
  return QWaylandXdgShell::interface();
}

//  QByteArray QWaylandXdgShell::interfaceName()
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN16QWaylandXdgShell13interfaceNameEv() {
  return new QByteArray(QWaylandXdgShell::interfaceName());
}

//  uint QWaylandXdgShell::ping(QWaylandClient *client)
extern "C" Q_DECL_EXPORT
uint ritual_ZN16QWaylandXdgShell4pingEP14QWaylandClient(
    QWaylandXdgShell *self,
    QWaylandClient *client) {
  return self->ping(client);
}

//  void QWaylandXdgShell::xdgSurfaceCreated(QWaylandXdgSurface *xdgSurface)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QWaylandXdgShell17xdgSurfaceCreatedEP18QWaylandXdgSurface(
    QWaylandXdgShell *self,
    QWaylandXdgSurface *xdgSurface) {
  self->xdgSurfaceCreated(xdgSurface);
}

//  void QWaylandXdgShell::toplevelCreated(QWaylandXdgToplevel *toplevel,
//      QWaylandXdgSurface *xdgSurface)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QWaylandXdgShell15toplevelCreatedEP19QWaylandXdgToplevelP18QWaylandXdgSurface(
    QWaylandXdgShell *self,
    QWaylandXdgToplevel *toplevel,
    QWaylandXdgSurface *xdgSurface) {
  self->toplevelCreated(toplevel, xdgSurface);
}

//  void QWaylandXdgShell::popupCreated(QWaylandXdgPopup *popup,
//      QWaylandXdgSurface *xdgSurface)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QWaylandXdgShell12popupCreatedEP16QWaylandXdgPopupP18QWaylandXdgSurface(
    QWaylandXdgShell *self,
    QWaylandXdgPopup *popup,
    QWaylandXdgSurface *xdgSurface) {
  self->popupCreated(popup, xdgSurface);
}

//  void QWaylandXdgShell::pong(uint serial)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QWaylandXdgShell4pongEj(
    QWaylandXdgShell *self,
    uint serial) {
  self->pong(serial);
}

//  a Python function taken by a CuteQWaylandXdgShell, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QWaylandXdgShell(
    QWaylandXdgShell *self,
    const char *key,
    void *call) {
  return static_cast<CuteQWaylandXdgShell *>(self)->take(key, call);
}

//  the method list moc wrote for QWaylandXdgShell, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QWaylandXdgShell() {
  return &QWaylandXdgShell::staticMetaObject;
}

//  void QWaylandXdgShell::initialize()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN16QWaylandXdgShell10initializeEv(QWaylandXdgShell *self) {
  self->QWaylandXdgShell::initialize();
}
