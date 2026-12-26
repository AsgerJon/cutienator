//  Written by dev_tooling.RitualGenerator from the records of
//  QtWaylandCompositor/qwaylandwlshell.h, Qt 6.12.0. Changes made here are
//  lost, save the base class, what stands on it, by hand on 2026-12-26 (the
//  ledger's P339), and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <QtWaylandCompositor/qwaylandwlshell.h>
#include <QtCore/qstring.h>
#include <QtWaylandCompositor/qwaylandresource.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qsize.h>
#include <QtCore/qpoint.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>
#include <QtCore/qmetatype.h>
#include <QtQml/QQmlListProperty>
#include <QtCore/QObject>

//  A QWaylandWlShellSurface that Python can take functions over in. Every QWaylandWlShellSurface
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef int (*CuteQWaylandWlShellSurfaceCall0)(const void *, int *);
#if QT_CONFIG(wayland_compositor_quick)
typedef void * (*CuteQWaylandWlShellSurfaceCall1)(const void *, QWaylandQuickShellSurfaceItem *, int *);
#endif  // QT_CONFIG(wayland_compositor_quick)
typedef void * (*CuteQWaylandWlShellSurfaceCall2)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQWaylandWlShellSurfaceCall3)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQWaylandWlShellSurfaceCall4)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandWlShellSurfaceCall5)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandWlShellSurfaceCall6)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandWlShellSurfaceCall7)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandWlShellSurfaceCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandWlShellSurfaceCall9)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQWaylandWlShellSurface : public QWaylandWlShellSurface {
public:
  using QWaylandWlShellSurface::QWaylandWlShellSurface;
  void *taken[10] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK20QWaylandShellSurface10windowTypeEv")) {
      taken[0] = call;
      return true;
    }
#if QT_CONFIG(wayland_compositor_quick)
    if (!std::strcmp(key, "_ZN20QWaylandShellSurface17createIntegrationEP29QWaylandQuickShellSurfaceItem")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(wayland_compositor_quick)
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

  //  Qt::WindowType QWaylandWlShellSurface::windowType() const
  Qt::WindowType windowType() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQWaylandWlShellSurfaceCall0 cuteCall = reinterpret_cast<CuteQWaylandWlShellSurfaceCall0>(taken[0]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<Qt::WindowType>(cuteGiven);
    }
    return QWaylandWlShellSurface::windowType();
  }

#if QT_CONFIG(wayland_compositor_quick)
  //  QWaylandQuickShellIntegration *QWaylandWlShellSurface::createIntegrat
  //      ion(QWaylandQuickShellSurfaceItem *item)
  QWaylandQuickShellIntegration *createIntegration(
      QWaylandQuickShellSurfaceItem *item) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQWaylandWlShellSurfaceCall1 cuteCall = reinterpret_cast<CuteQWaylandWlShellSurfaceCall1>(taken[1]);
      void * cuteGiven = cuteCall(this, item, &cuteHandled);
      if (cuteHandled) return static_cast<QWaylandQuickShellIntegration *>(cuteGiven);
    }
    return QWaylandWlShellSurface::createIntegration(item);
  }
#endif  // QT_CONFIG(wayland_compositor_quick)

  //  const struct wl_interface
  //      *QWaylandCompositorExtension::extensionInterface() const
  const struct wl_interface *extensionInterface() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQWaylandWlShellSurfaceCall2 cuteCall = reinterpret_cast<CuteQWaylandWlShellSurfaceCall2>(taken[2]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<const struct wl_interface *>(cuteGiven);
    }
    return QWaylandWlShellSurface::extensionInterface();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QWaylandCompositorExtension::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQWaylandWlShellSurfaceCall3 cuteCall = reinterpret_cast<CuteQWaylandWlShellSurfaceCall3>(taken[3]);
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
      CuteQWaylandWlShellSurfaceCall4 cuteCall = reinterpret_cast<CuteQWaylandWlShellSurfaceCall4>(taken[4]);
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
      CuteQWaylandWlShellSurfaceCall5 cuteCall = reinterpret_cast<CuteQWaylandWlShellSurfaceCall5>(taken[5]);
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
      CuteQWaylandWlShellSurfaceCall6 cuteCall = reinterpret_cast<CuteQWaylandWlShellSurfaceCall6>(taken[6]);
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
      CuteQWaylandWlShellSurfaceCall7 cuteCall = reinterpret_cast<CuteQWaylandWlShellSurfaceCall7>(taken[7]);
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
      CuteQWaylandWlShellSurfaceCall8 cuteCall = reinterpret_cast<CuteQWaylandWlShellSurfaceCall8>(taken[8]);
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
      CuteQWaylandWlShellSurfaceCall9 cuteCall = reinterpret_cast<CuteQWaylandWlShellSurfaceCall9>(taken[9]);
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
    return cuteClassMeta ? cuteClassMeta : QWaylandWlShellSurface::metaObject();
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
    return QWaylandWlShellSurface::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QWaylandWlShellSurface::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK22QWaylandWlShellSurface10metaObjectEv(
    const QWaylandWlShellSurface *self) {
  return self->metaObject();
}

//  void *QWaylandWlShellSurface::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN22QWaylandWlShellSurface11qt_metacastEPKc(
    QWaylandWlShellSurface *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QWaylandWlShellSurface::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN22QWaylandWlShellSurface11qt_metacallEN11QMetaObject4CallEiPPv(
    QWaylandWlShellSurface *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QWaylandWlShellSurface::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN22QWaylandWlShellSurface2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QWaylandWlShellSurface::tr(s, c, n));
}

#if QT_CONFIG(wayland_compositor_quick)
//  QQmlListProperty<QObject> QWaylandWlShellSurface::data()
extern "C" Q_DECL_EXPORT
QQmlListProperty<QObject> *ritual_ZN22QWaylandWlShellSurface4dataEv(
    QWaylandWlShellSurface *self) {
  return new QQmlListProperty<QObject>(self->data());
}
#endif  // QT_CONFIG(wayland_compositor_quick)

#if QT_CONFIG(wayland_compositor_quick)
//  void QWaylandWlShellSurface::appendFunction(QQmlListProperty<QObject>
//      *list, QObject *object)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QWaylandWlShellSurface14appendFunctionEP16QQmlListPropertyI7QObjectEPS1_(
    QQmlListProperty<QObject> *list,
    QObject *object) {
  QWaylandWlShellSurface::appendFunction(list, object);
}
#endif  // QT_CONFIG(wayland_compositor_quick)

#if QT_CONFIG(wayland_compositor_quick)
//  qsizetype QWaylandWlShellSurface::countFunction(QQmlListProperty<QObject>
//      *list)
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZN22QWaylandWlShellSurface13countFunctionEP16QQmlListPropertyI7QObjectE(
    QQmlListProperty<QObject> *list) {
  return QWaylandWlShellSurface::countFunction(list);
}
#endif  // QT_CONFIG(wayland_compositor_quick)

#if QT_CONFIG(wayland_compositor_quick)
//  QObject *QWaylandWlShellSurface::atFunction(QQmlListProperty<QObject>
//      *list, qsizetype index)
extern "C" Q_DECL_EXPORT
QObject *ritual_ZN22QWaylandWlShellSurface10atFunctionEP16QQmlListPropertyI7QObjectEx(
    QQmlListProperty<QObject> *list,
    qsizetype index) {
  return QWaylandWlShellSurface::atFunction(list, index);
}
#endif  // QT_CONFIG(wayland_compositor_quick)

#if QT_CONFIG(wayland_compositor_quick)
//  void QWaylandWlShellSurface::clearFunction(QQmlListProperty<QObject>
//      *list)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QWaylandWlShellSurface13clearFunctionEP16QQmlListPropertyI7QObjectE(
    QQmlListProperty<QObject> *list) {
  QWaylandWlShellSurface::clearFunction(list);
}
#endif  // QT_CONFIG(wayland_compositor_quick)

//  QWaylandWlShellSurface::QWaylandWlShellSurface()
extern "C" Q_DECL_EXPORT
QWaylandWlShellSurface *ritual_ZN22QWaylandWlShellSurfaceC1Ev() {
  return new CuteQWaylandWlShellSurface();
}

//  QWaylandWlShellSurface::QWaylandWlShellSurface(QWaylandWlShell *shell,
//      QWaylandSurface *surface, const QWaylandResource &resource)
extern "C" Q_DECL_EXPORT
QWaylandWlShellSurface *ritual_ZN22QWaylandWlShellSurfaceC1EP15QWaylandWlShellP15QWaylandSurfaceRK16QWaylandResource(
    QWaylandWlShell *shell,
    QWaylandSurface *surface,
    const QWaylandResource *resource) {
  return new CuteQWaylandWlShellSurface(shell, surface, *resource);
}

//  QWaylandWlShellSurface::~QWaylandWlShellSurface()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QWaylandWlShellSurfaceD1Ev(QWaylandWlShellSurface *self) {
  delete self;
}

//  void QWaylandWlShellSurface::initialize(QWaylandWlShell *shell,
//      QWaylandSurface *surface, const QWaylandResource &resource)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QWaylandWlShellSurface10initializeEP15QWaylandWlShellP15QWaylandSurfaceRK16QWaylandResource(
    QWaylandWlShellSurface *self,
    QWaylandWlShell *shell,
    QWaylandSurface *surface,
    const QWaylandResource *resource) {
  self->initialize(shell, surface, *resource);
}

//  QString QWaylandWlShellSurface::title() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK22QWaylandWlShellSurface5titleEv(
    const QWaylandWlShellSurface *self) {
  return new QString(self->title());
}

//  QString QWaylandWlShellSurface::className() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK22QWaylandWlShellSurface9classNameEv(
    const QWaylandWlShellSurface *self) {
  return new QString(self->className());
}

//  QWaylandSurface *QWaylandWlShellSurface::surface() const
extern "C" Q_DECL_EXPORT
QWaylandSurface *ritual_ZNK22QWaylandWlShellSurface7surfaceEv(
    const QWaylandWlShellSurface *self) {
  return self->surface();
}

//  QWaylandWlShell *QWaylandWlShellSurface::shell() const
extern "C" Q_DECL_EXPORT
QWaylandWlShell *ritual_ZNK22QWaylandWlShellSurface5shellEv(
    const QWaylandWlShellSurface *self) {
  return self->shell();
}

//  Qt::WindowType QWaylandWlShellSurface::windowType() const
extern "C" Q_DECL_EXPORT
Qt::WindowType ritual_ZNK22QWaylandWlShellSurface10windowTypeEv(
    const QWaylandWlShellSurface *self) {
  return self->windowType();
}

//  const struct wl_interface *QWaylandWlShellSurface::interface()
extern "C" Q_DECL_EXPORT
const struct wl_interface *ritual_ZN22QWaylandWlShellSurface9interfaceEv() {
  return QWaylandWlShellSurface::interface();
}

//  QByteArray QWaylandWlShellSurface::interfaceName()
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN22QWaylandWlShellSurface13interfaceNameEv() {
  return new QByteArray(QWaylandWlShellSurface::interfaceName());
}

//  QWaylandSurfaceRole *QWaylandWlShellSurface::role()
extern "C" Q_DECL_EXPORT
QWaylandSurfaceRole *ritual_ZN22QWaylandWlShellSurface4roleEv() {
  return QWaylandWlShellSurface::role();
}

//  QWaylandWlShellSurface *QWaylandWlShellSurface::fromResource(wl_resource
//      *res)
extern "C" Q_DECL_EXPORT
QWaylandWlShellSurface *ritual_ZN22QWaylandWlShellSurface12fromResourceEP11wl_resource(
    wl_resource *res) {
  return QWaylandWlShellSurface::fromResource(res);
}

//  QSize QWaylandWlShellSurface::sizeForResize(const QSizeF &size, const
//      QPointF &delta, ResizeEdge edges)
extern "C" Q_DECL_EXPORT
QSize *ritual_ZN22QWaylandWlShellSurface13sizeForResizeERK6QSizeFRK7QPointFNS_10ResizeEdgeE(
    QWaylandWlShellSurface *self,
    const QSizeF *size,
    const QPointF *delta,
    QWaylandWlShellSurface::ResizeEdge edges) {
  return new QSize(self->sizeForResize(*size, *delta, edges));
}

//  void QWaylandWlShellSurface::sendConfigure(const QSize &size, ResizeEdge
//      edges)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QWaylandWlShellSurface13sendConfigureERK5QSizeNS_10ResizeEdgeE(
    QWaylandWlShellSurface *self,
    const QSize *size,
    QWaylandWlShellSurface::ResizeEdge edges) {
  self->sendConfigure(*size, edges);
}

//  void QWaylandWlShellSurface::sendPopupDone()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QWaylandWlShellSurface13sendPopupDoneEv(
    QWaylandWlShellSurface *self) {
  self->sendPopupDone();
}

#if QT_CONFIG(wayland_compositor_quick)
//  QWaylandQuickShellIntegration
//      *QWaylandWlShellSurface::createIntegration(QWaylandQuickShellSurfaceI
//      tem *item)
extern "C" Q_DECL_EXPORT
QWaylandQuickShellIntegration *ritual_ZN22QWaylandWlShellSurface17createIntegrationEP29QWaylandQuickShellSurfaceItem(
    QWaylandWlShellSurface *self,
    QWaylandQuickShellSurfaceItem *item) {
  return self->createIntegration(item);
}
#endif  // QT_CONFIG(wayland_compositor_quick)

//  void QWaylandWlShellSurface::ping()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QWaylandWlShellSurface4pingEv(QWaylandWlShellSurface *self) {
  self->ping();
}

//  void QWaylandWlShellSurface::surfaceChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QWaylandWlShellSurface14surfaceChangedEv(
    QWaylandWlShellSurface *self) {
  self->surfaceChanged();
}

//  void QWaylandWlShellSurface::shellChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QWaylandWlShellSurface12shellChangedEv(
    QWaylandWlShellSurface *self) {
  self->shellChanged();
}

//  void QWaylandWlShellSurface::titleChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QWaylandWlShellSurface12titleChangedEv(
    QWaylandWlShellSurface *self) {
  self->titleChanged();
}

//  void QWaylandWlShellSurface::classNameChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QWaylandWlShellSurface16classNameChangedEv(
    QWaylandWlShellSurface *self) {
  self->classNameChanged();
}

//  void QWaylandWlShellSurface::pong()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QWaylandWlShellSurface4pongEv(QWaylandWlShellSurface *self) {
  self->pong();
}

//  void QWaylandWlShellSurface::startMove(QWaylandSeat *seat)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QWaylandWlShellSurface9startMoveEP12QWaylandSeat(
    QWaylandWlShellSurface *self,
    QWaylandSeat *seat) {
  self->startMove(seat);
}

//  void QWaylandWlShellSurface::startResize(QWaylandSeat *seat, ResizeEdge
//      edges)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QWaylandWlShellSurface11startResizeEP12QWaylandSeatNS_10ResizeEdgeE(
    QWaylandWlShellSurface *self,
    QWaylandSeat *seat,
    QWaylandWlShellSurface::ResizeEdge edges) {
  self->startResize(seat, edges);
}

//  void QWaylandWlShellSurface::setDefaultToplevel()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QWaylandWlShellSurface18setDefaultToplevelEv(
    QWaylandWlShellSurface *self) {
  self->setDefaultToplevel();
}

//  void QWaylandWlShellSurface::setTransient(QWaylandSurface *parentSurface,
//      const QPoint &relativeToParent, bool inactive)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QWaylandWlShellSurface12setTransientEP15QWaylandSurfaceRK6QPointb(
    QWaylandWlShellSurface *self,
    QWaylandSurface *parentSurface,
    const QPoint *relativeToParent,
    bool inactive) {
  self->setTransient(parentSurface, *relativeToParent, inactive);
}

//  void QWaylandWlShellSurface::setFullScreen(FullScreenMethod method, uint
//      framerate, QWaylandOutput *output)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QWaylandWlShellSurface13setFullScreenENS_16FullScreenMethodEjP14QWaylandOutput(
    QWaylandWlShellSurface *self,
    QWaylandWlShellSurface::FullScreenMethod method,
    uint framerate,
    QWaylandOutput *output) {
  self->setFullScreen(method, framerate, output);
}

//  void QWaylandWlShellSurface::setPopup(QWaylandSeat *seat, QWaylandSurface
//      *parentSurface, const QPoint &relativeToParent)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QWaylandWlShellSurface8setPopupEP12QWaylandSeatP15QWaylandSurfaceRK6QPoint(
    QWaylandWlShellSurface *self,
    QWaylandSeat *seat,
    QWaylandSurface *parentSurface,
    const QPoint *relativeToParent) {
  self->setPopup(seat, parentSurface, *relativeToParent);
}

//  void QWaylandWlShellSurface::setMaximized(QWaylandOutput *output)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QWaylandWlShellSurface12setMaximizedEP14QWaylandOutput(
    QWaylandWlShellSurface *self,
    QWaylandOutput *output) {
  self->setMaximized(output);
}

//  void QWaylandWlShellSurface::initialize()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QWaylandWlShellSurface10initializeEv(
    QWaylandWlShellSurface *self) {
  static_cast<QWaylandCompositorExtension *>(self)->initialize();
}

//  a Python function taken by a CuteQWaylandWlShellSurface, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QWaylandWlShellSurface(
    QWaylandWlShellSurface *self,
    const char *key,
    void *call) {
  return static_cast<CuteQWaylandWlShellSurface *>(self)->take(key, call);
}

//  the method list moc wrote for QWaylandWlShellSurface, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QWaylandWlShellSurface() {
  return &QWaylandWlShellSurface::staticMetaObject;
}

//  Qt::WindowType QWaylandWlShellSurface::windowType() const
extern "C" Q_DECL_EXPORT
Qt::WindowType ritual_own_ZNK22QWaylandWlShellSurface10windowTypeEv(
    const QWaylandWlShellSurface *self) {
  return self->QWaylandWlShellSurface::windowType();
}

#if QT_CONFIG(wayland_compositor_quick)
//  QWaylandQuickShellIntegration
//      *QWaylandWlShellSurface::createIntegration(QWaylandQuickShellSurfaceI
//      tem *item)
extern "C" Q_DECL_EXPORT
QWaylandQuickShellIntegration *ritual_own_ZN22QWaylandWlShellSurface17createIntegrationEP29QWaylandQuickShellSurfaceItem(
    QWaylandWlShellSurface *self,
    QWaylandQuickShellSurfaceItem *item) {
  return self->QWaylandWlShellSurface::createIntegration(item);
}
#endif  // QT_CONFIG(wayland_compositor_quick)

//  QList<QWaylandWlShellSurface *>::QList()
extern "C" Q_DECL_EXPORT
QList<QWaylandWlShellSurface *> *ritual_list_make_QWaylandWlShellSurface_ptr() {
  return new QList<QWaylandWlShellSurface *>();
}

//  void QList<QWaylandWlShellSurface *>::append(const QWaylandWlShellSurface
//      * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QWaylandWlShellSurface_ptr(
    QList<QWaylandWlShellSurface *> *self,
    QWaylandWlShellSurface *element) {
  self->append(element);
}

//  qsizetype QList<QWaylandWlShellSurface *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QWaylandWlShellSurface_ptr(
    const QList<QWaylandWlShellSurface *> *self) {
  return self->size();
}

//  const QWaylandWlShellSurface * &QList<QWaylandWlShellSurface
//      *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QWaylandWlShellSurface *ritual_list_at_QWaylandWlShellSurface_ptr(
    const QList<QWaylandWlShellSurface *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QWaylandWlShellSurface *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QWaylandWlShellSurface_ptr(
    QList<QWaylandWlShellSurface *> *self) {
  delete self;
}

//  the QMetaType of QList<QWaylandWlShellSurface *>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QWaylandWlShellSurface_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QWaylandWlShellSurface *>>());
}

//  the QMetaSequence of QList<QWaylandWlShellSurface *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QWaylandWlShellSurface_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QWaylandWlShellSurface *>>());
}

//  a QQmlListProperty<QObject> a ritual of QWaylandWlShellSurface gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QWaylandWlShellSurface__QQmlListProperty_QObject(
    QQmlListProperty<QObject> *self) {
  delete self;
}
