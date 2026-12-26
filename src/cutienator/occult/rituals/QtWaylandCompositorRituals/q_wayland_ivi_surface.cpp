//  Written by dev_tooling.RitualGenerator from the records of
//  QtWaylandCompositor/qwaylandivisurface.h, Qt 6.12.0. Changes made here
//  are lost, save the base class, what stands on it, by hand on 2026-12-26
//  (the ledger's P339), and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <QtWaylandCompositor/qwaylandivisurface.h>
#include <QtCore/qstring.h>
#include <QtWaylandCompositor/qwaylandresource.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qsize.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <QtQml/QQmlListProperty>
#include <QtCore/QObject>

//  A QWaylandIviSurface that Python can take functions over in. Every QWaylandIviSurface
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(wayland_compositor_quick)
typedef void * (*CuteQWaylandIviSurfaceCall0)(const void *, QWaylandQuickShellSurfaceItem *, int *);
#endif  // QT_CONFIG(wayland_compositor_quick)
typedef int (*CuteQWaylandIviSurfaceCall1)(const void *, int *);
typedef void * (*CuteQWaylandIviSurfaceCall2)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQWaylandIviSurfaceCall3)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQWaylandIviSurfaceCall4)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandIviSurfaceCall5)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandIviSurfaceCall6)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandIviSurfaceCall7)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandIviSurfaceCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandIviSurfaceCall9)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQWaylandIviSurface : public QWaylandIviSurface {
public:
  using QWaylandIviSurface::QWaylandIviSurface;
  void *taken[10] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(wayland_compositor_quick)
    if (!std::strcmp(key, "_ZN20QWaylandShellSurface17createIntegrationEP29QWaylandQuickShellSurfaceItem")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(wayland_compositor_quick)
    if (!std::strcmp(key, "_ZNK20QWaylandShellSurface10windowTypeEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK27QWaylandCompositorExtension18extensionInterfaceEv")) {
      taken[2] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if QT_CONFIG(wayland_compositor_quick)
  //  QWaylandQuickShellIntegration
  //      *QWaylandIviSurface::createIntegration(QWaylandQuickShellSurfaceI
  //      tem *item)
  QWaylandQuickShellIntegration *createIntegration(
      QWaylandQuickShellSurfaceItem *item) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQWaylandIviSurfaceCall0 cuteCall = reinterpret_cast<CuteQWaylandIviSurfaceCall0>(taken[0]);
      void * cuteGiven = cuteCall(this, item, &cuteHandled);
      if (cuteHandled) return static_cast<QWaylandQuickShellIntegration *>(cuteGiven);
    }
    return QWaylandIviSurface::createIntegration(item);
  }
#endif  // QT_CONFIG(wayland_compositor_quick)

  //  Qt::WindowType QWaylandShellSurface::windowType() const
  Qt::WindowType windowType() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQWaylandIviSurfaceCall1 cuteCall = reinterpret_cast<CuteQWaylandIviSurfaceCall1>(taken[1]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<Qt::WindowType>(cuteGiven);
    }
    return QWaylandShellSurface::windowType();
  }

  //  const struct wl_interface
  //      *QWaylandCompositorExtension::extensionInterface() const
  const struct wl_interface *extensionInterface() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQWaylandIviSurfaceCall2 cuteCall = reinterpret_cast<CuteQWaylandIviSurfaceCall2>(taken[2]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<const struct wl_interface *>(cuteGiven);
    }
    return QWaylandIviSurface::extensionInterface();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QWaylandCompositorExtension::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQWaylandIviSurfaceCall3 cuteCall = reinterpret_cast<CuteQWaylandIviSurfaceCall3>(taken[3]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWaylandCompositorExtension::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQWaylandIviSurfaceCall4 cuteCall = reinterpret_cast<CuteQWaylandIviSurfaceCall4>(taken[4]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQWaylandIviSurfaceCall5 cuteCall = reinterpret_cast<CuteQWaylandIviSurfaceCall5>(taken[5]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQWaylandIviSurfaceCall6 cuteCall = reinterpret_cast<CuteQWaylandIviSurfaceCall6>(taken[6]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQWaylandIviSurfaceCall7 cuteCall = reinterpret_cast<CuteQWaylandIviSurfaceCall7>(taken[7]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQWaylandIviSurfaceCall8 cuteCall = reinterpret_cast<CuteQWaylandIviSurfaceCall8>(taken[8]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQWaylandIviSurfaceCall9 cuteCall = reinterpret_cast<CuteQWaylandIviSurfaceCall9>(taken[9]);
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
    return cuteClassMeta ? cuteClassMeta : QWaylandIviSurface::metaObject();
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
    return QWaylandIviSurface::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QWaylandIviSurface::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK18QWaylandIviSurface10metaObjectEv(
    const QWaylandIviSurface *self) {
  return self->metaObject();
}

//  void *QWaylandIviSurface::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN18QWaylandIviSurface11qt_metacastEPKc(
    QWaylandIviSurface *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QWaylandIviSurface::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN18QWaylandIviSurface11qt_metacallEN11QMetaObject4CallEiPPv(
    QWaylandIviSurface *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QWaylandIviSurface::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN18QWaylandIviSurface2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QWaylandIviSurface::tr(s, c, n));
}

#if QT_CONFIG(wayland_compositor_quick)
//  QQmlListProperty<QObject> QWaylandIviSurface::data()
extern "C" Q_DECL_EXPORT
QQmlListProperty<QObject> *ritual_ZN18QWaylandIviSurface4dataEv(
    QWaylandIviSurface *self) {
  return new QQmlListProperty<QObject>(self->data());
}
#endif  // QT_CONFIG(wayland_compositor_quick)

#if QT_CONFIG(wayland_compositor_quick)
//  void QWaylandIviSurface::appendFunction(QQmlListProperty<QObject> *list,
//      QObject *object)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QWaylandIviSurface14appendFunctionEP16QQmlListPropertyI7QObjectEPS1_(
    QQmlListProperty<QObject> *list,
    QObject *object) {
  QWaylandIviSurface::appendFunction(list, object);
}
#endif  // QT_CONFIG(wayland_compositor_quick)

#if QT_CONFIG(wayland_compositor_quick)
//  qsizetype QWaylandIviSurface::countFunction(QQmlListProperty<QObject>
//      *list)
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZN18QWaylandIviSurface13countFunctionEP16QQmlListPropertyI7QObjectE(
    QQmlListProperty<QObject> *list) {
  return QWaylandIviSurface::countFunction(list);
}
#endif  // QT_CONFIG(wayland_compositor_quick)

#if QT_CONFIG(wayland_compositor_quick)
//  QObject *QWaylandIviSurface::atFunction(QQmlListProperty<QObject> *list,
//      qsizetype index)
extern "C" Q_DECL_EXPORT
QObject *ritual_ZN18QWaylandIviSurface10atFunctionEP16QQmlListPropertyI7QObjectEx(
    QQmlListProperty<QObject> *list,
    qsizetype index) {
  return QWaylandIviSurface::atFunction(list, index);
}
#endif  // QT_CONFIG(wayland_compositor_quick)

#if QT_CONFIG(wayland_compositor_quick)
//  void QWaylandIviSurface::clearFunction(QQmlListProperty<QObject> *list)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QWaylandIviSurface13clearFunctionEP16QQmlListPropertyI7QObjectE(
    QQmlListProperty<QObject> *list) {
  QWaylandIviSurface::clearFunction(list);
}
#endif  // QT_CONFIG(wayland_compositor_quick)

//  QWaylandIviSurface::QWaylandIviSurface()
extern "C" Q_DECL_EXPORT
QWaylandIviSurface *ritual_ZN18QWaylandIviSurfaceC1Ev() {
  return new CuteQWaylandIviSurface();
}

//  QWaylandIviSurface::QWaylandIviSurface(QWaylandIviApplication
//      *application, QWaylandSurface *surface, uint iviId, const
//      QWaylandResource &resource)
extern "C" Q_DECL_EXPORT
QWaylandIviSurface *ritual_ZN18QWaylandIviSurfaceC1EP22QWaylandIviApplicationP15QWaylandSurfacejRK16QWaylandResource(
    QWaylandIviApplication *application,
    QWaylandSurface *surface,
    uint iviId,
    const QWaylandResource *resource) {
  return new CuteQWaylandIviSurface(application, surface, iviId, *resource);
}

//  void QWaylandIviSurface::initialize(QWaylandIviApplication
//      *iviApplication, QWaylandSurface *surface, uint iviId, const
//      QWaylandResource &resource)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QWaylandIviSurface10initializeEP22QWaylandIviApplicationP15QWaylandSurfacejRK16QWaylandResource(
    QWaylandIviSurface *self,
    QWaylandIviApplication *iviApplication,
    QWaylandSurface *surface,
    uint iviId,
    const QWaylandResource *resource) {
  self->initialize(iviApplication, surface, iviId, *resource);
}

//  QWaylandSurface *QWaylandIviSurface::surface() const
extern "C" Q_DECL_EXPORT
QWaylandSurface *ritual_ZNK18QWaylandIviSurface7surfaceEv(
    const QWaylandIviSurface *self) {
  return self->surface();
}

//  uint QWaylandIviSurface::iviId() const
extern "C" Q_DECL_EXPORT
uint ritual_ZNK18QWaylandIviSurface5iviIdEv(const QWaylandIviSurface *self) {
  return self->iviId();
}

//  const struct wl_interface *QWaylandIviSurface::interface()
extern "C" Q_DECL_EXPORT
const struct wl_interface *ritual_ZN18QWaylandIviSurface9interfaceEv() {
  return QWaylandIviSurface::interface();
}

//  QByteArray QWaylandIviSurface::interfaceName()
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN18QWaylandIviSurface13interfaceNameEv() {
  return new QByteArray(QWaylandIviSurface::interfaceName());
}

//  QWaylandSurfaceRole *QWaylandIviSurface::role()
extern "C" Q_DECL_EXPORT
QWaylandSurfaceRole *ritual_ZN18QWaylandIviSurface4roleEv() {
  return QWaylandIviSurface::role();
}

//  QWaylandIviSurface *QWaylandIviSurface::fromResource(::wl_resource
//      *resource)
extern "C" Q_DECL_EXPORT
QWaylandIviSurface *ritual_ZN18QWaylandIviSurface12fromResourceEP11wl_resource(
    ::wl_resource *resource) {
  return QWaylandIviSurface::fromResource(resource);
}

//  void QWaylandIviSurface::sendConfigure(const QSize &size)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QWaylandIviSurface13sendConfigureERK5QSize(
    QWaylandIviSurface *self,
    const QSize *size) {
  self->sendConfigure(*size);
}

#if QT_CONFIG(wayland_compositor_quick)
//  QWaylandQuickShellIntegration
//      *QWaylandIviSurface::createIntegration(QWaylandQuickShellSurfaceItem
//      *item)
extern "C" Q_DECL_EXPORT
QWaylandQuickShellIntegration *ritual_ZN18QWaylandIviSurface17createIntegrationEP29QWaylandQuickShellSurfaceItem(
    QWaylandIviSurface *self,
    QWaylandQuickShellSurfaceItem *item) {
  return self->createIntegration(item);
}
#endif  // QT_CONFIG(wayland_compositor_quick)

//  void QWaylandIviSurface::surfaceChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QWaylandIviSurface14surfaceChangedEv(
    QWaylandIviSurface *self) {
  self->surfaceChanged();
}

//  void QWaylandIviSurface::iviIdChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QWaylandIviSurface12iviIdChangedEv(
    QWaylandIviSurface *self) {
  self->iviIdChanged();
}

//  void QWaylandIviSurface::initialize()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QWaylandIviSurface10initializeEv(QWaylandIviSurface *self) {
  static_cast<QWaylandCompositorExtension *>(self)->initialize();
}

//  a Python function taken by a CuteQWaylandIviSurface, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QWaylandIviSurface(
    QWaylandIviSurface *self,
    const char *key,
    void *call) {
  return static_cast<CuteQWaylandIviSurface *>(self)->take(key, call);
}

//  the method list moc wrote for QWaylandIviSurface, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QWaylandIviSurface() {
  return &QWaylandIviSurface::staticMetaObject;
}

#if QT_CONFIG(wayland_compositor_quick)
//  QWaylandQuickShellIntegration
//      *QWaylandIviSurface::createIntegration(QWaylandQuickShellSurfaceItem
//      *item)
extern "C" Q_DECL_EXPORT
QWaylandQuickShellIntegration *ritual_own_ZN18QWaylandIviSurface17createIntegrationEP29QWaylandQuickShellSurfaceItem(
    QWaylandIviSurface *self,
    QWaylandQuickShellSurfaceItem *item) {
  return self->QWaylandIviSurface::createIntegration(item);
}
#endif  // QT_CONFIG(wayland_compositor_quick)

//  a QQmlListProperty<QObject> a ritual of QWaylandIviSurface gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QWaylandIviSurface__QQmlListProperty_QObject(
    QQmlListProperty<QObject> *self) {
  delete self;
}
