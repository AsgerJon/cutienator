//  Written by dev_tooling.RitualGenerator from the records of
//  QtWaylandCompositor/qwaylandtouch.h, Qt 6.12.0. Changes made here are
//  lost, save 'QWaylandTouch', written by hand on 2026-12-24, and kept by
//  hand; see bin/dev_tooling/by_hand.txt.
#include <QtWaylandCompositor/qwaylandtouch.h>
#include <QtCore/qstring.h>
#include <QtCore/qpoint.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <QtWaylandCompositor/qwaylandclient.h>
#if __has_include(<wayland-server-core.h>)
#include <QtWaylandCompositor/private/qwaylandtouch_p.h>
#include <wayland-server-core.h>

//  By hand, 2026-12-23 (the ledger's P247): Qt hands what
//  'wl_resource_create' gave on without a look, and libwayland gives nothing
//  for a number that the client has not asked for as its next one. Nor may
//  the client name another object by it. Null for both, with nothing bound;
//  0 has libwayland choose the number. As in q_wayland_text_input.cpp.
static ::wl_resource *cuteResource(
    const ::wl_interface *interface,
    ::wl_client *client,
    unsigned int id,
    int version) {
  if (id != 0 && wl_client_get_object(client, id)) return nullptr;
  return wl_resource_create(client, interface, version, id);
}
#endif

//  Qt's 'QWaylandTouch::addClient', with a look at what libwayland gave: false
//  where it gave nothing.
extern "C" Q_DECL_EXPORT
bool ritual_cute_touch_add_client(
    QWaylandTouch *self,
    QWaylandClient *client,
    unsigned int id,
    unsigned int version) {
#if __has_include(<wayland-server-core.h>)
  using Server = QtWaylandServer::wl_touch;
  ::wl_resource *handle = cuteResource(
      Server::interface(), client->client(), id,
      int(qMin<uint32_t>(Server::interfaceVersion(), version)));
  if (!handle) return false;
  auto *d = self->d_func();
  Server::Resource *resource = d->Server::bind(handle);
  d->Server::m_resource_map.insert(client->client(), resource);
#else
  self->QWaylandTouch::addClient(client, id, version);
#endif
  return true;
}

//  A QWaylandTouch that Python can take functions over in. Every QWaylandTouch
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef uint (*CuteQWaylandTouchCall0)(const void *, QWaylandSurface *, int, const QPointF *, int, int *);
typedef void (*CuteQWaylandTouchCall1)(const void *, QWaylandClient *, int *);
typedef void (*CuteQWaylandTouchCall2)(const void *, QWaylandClient *, int *);
typedef void (*CuteQWaylandTouchCall3)(const void *, QWaylandSurface *, QTouchEvent *, int *);
typedef void (*CuteQWaylandTouchCall4)(const void *, QWaylandClient *, uint32_t, uint32_t, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQWaylandTouchCall5)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQWaylandTouchCall6)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandTouchCall7)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandTouchCall8)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandTouchCall9)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandTouchCall10)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandTouchCall11)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQWaylandTouch : public QWaylandTouch {
public:
  using QWaylandTouch::QWaylandTouch;
  void *taken[12] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN13QWaylandTouch19sendTouchPointEventEP15QWaylandSurfaceiRK7QPointFN2Qt15TouchPointStateE")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN13QWaylandTouch14sendFrameEventEP14QWaylandClient")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN13QWaylandTouch15sendCancelEventEP14QWaylandClient")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN13QWaylandTouch18sendFullTouchEventEP15QWaylandSurfaceP11QTouchEvent")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN13QWaylandTouch9addClientEP14QWaylandClientjj")) {
      taken[4] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[11] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  uint QWaylandTouch::sendTouchPointEvent(QWaylandSurface *surface, int
  //      id, const QPointF &position, Qt::TouchPointState state)
  uint sendTouchPointEvent(
      QWaylandSurface *surface,
      int id,
      const QPointF &position,
      Qt::TouchPointState state) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQWaylandTouchCall0 cuteCall = reinterpret_cast<CuteQWaylandTouchCall0>(taken[0]);
      uint cuteGiven = cuteCall(this, surface, id, &position, static_cast<int>(state), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWaylandTouch::sendTouchPointEvent(surface, id, position, state);
  }

  //  void QWaylandTouch::sendFrameEvent(QWaylandClient *client)
  void sendFrameEvent(QWaylandClient *client) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQWaylandTouchCall1 cuteCall = reinterpret_cast<CuteQWaylandTouchCall1>(taken[1]);
      cuteCall(this, client, &cuteHandled);
      if (cuteHandled) return;
    }
    QWaylandTouch::sendFrameEvent(client);
  }

  //  void QWaylandTouch::sendCancelEvent(QWaylandClient *client)
  void sendCancelEvent(QWaylandClient *client) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQWaylandTouchCall2 cuteCall = reinterpret_cast<CuteQWaylandTouchCall2>(taken[2]);
      cuteCall(this, client, &cuteHandled);
      if (cuteHandled) return;
    }
    QWaylandTouch::sendCancelEvent(client);
  }

  //  void QWaylandTouch::sendFullTouchEvent(QWaylandSurface *surface,
  //      QTouchEvent *event)
  void sendFullTouchEvent(
      QWaylandSurface *surface,
      QTouchEvent *event) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQWaylandTouchCall3 cuteCall = reinterpret_cast<CuteQWaylandTouchCall3>(taken[3]);
      cuteCall(this, surface, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWaylandTouch::sendFullTouchEvent(surface, event);
  }

  //  void QWaylandTouch::addClient(QWaylandClient *client, uint32_t id,
  //      uint32_t version)
  void addClient(
      QWaylandClient *client,
      uint32_t id,
      uint32_t version) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQWaylandTouchCall4 cuteCall = reinterpret_cast<CuteQWaylandTouchCall4>(taken[4]);
      cuteCall(this, client, id, version, &cuteHandled);
      if (cuteHandled) return;
    }
    QWaylandTouch::addClient(client, id, version);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQWaylandTouchCall5 cuteCall = reinterpret_cast<CuteQWaylandTouchCall5>(taken[5]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQWaylandTouchCall6 cuteCall = reinterpret_cast<CuteQWaylandTouchCall6>(taken[6]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQWaylandTouchCall7 cuteCall = reinterpret_cast<CuteQWaylandTouchCall7>(taken[7]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQWaylandTouchCall8 cuteCall = reinterpret_cast<CuteQWaylandTouchCall8>(taken[8]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQWaylandTouchCall9 cuteCall = reinterpret_cast<CuteQWaylandTouchCall9>(taken[9]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQWaylandTouchCall10 cuteCall = reinterpret_cast<CuteQWaylandTouchCall10>(taken[10]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQWaylandTouchCall11 cuteCall = reinterpret_cast<CuteQWaylandTouchCall11>(taken[11]);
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
    return cuteClassMeta ? cuteClassMeta : QWaylandTouch::metaObject();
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
    return QWaylandTouch::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QWaylandTouch::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK13QWaylandTouch10metaObjectEv(
    const QWaylandTouch *self) {
  return self->metaObject();
}

//  void *QWaylandTouch::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN13QWaylandTouch11qt_metacastEPKc(
    QWaylandTouch *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QWaylandTouch::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN13QWaylandTouch11qt_metacallEN11QMetaObject4CallEiPPv(
    QWaylandTouch *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QWaylandTouch::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN13QWaylandTouch2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QWaylandTouch::tr(s, c, n));
}

//  QWaylandTouch::QWaylandTouch(QWaylandSeat *seat, QObject *parent)
extern "C" Q_DECL_EXPORT
QWaylandTouch *ritual_ZN13QWaylandTouchC1EP12QWaylandSeatP7QObject(
    QWaylandSeat *seat,
    QObject *parent) {
  auto *made = new CuteQWaylandTouch(seat, parent);
  //  By hand on 2026-12-24 (the ledger's P272): it goes with its seat, which
  //  Qt has it ask without a look, a keyboard as it goes too.
  QObject::connect(seat, &QObject::destroyed, made, [made] {
    delete made;
  });
  return made;
}

//  QWaylandSeat *QWaylandTouch::seat() const
extern "C" Q_DECL_EXPORT
QWaylandSeat *ritual_ZNK13QWaylandTouch4seatEv(const QWaylandTouch *self) {
  return self->seat();
}

//  QWaylandCompositor *QWaylandTouch::compositor() const
extern "C" Q_DECL_EXPORT
QWaylandCompositor *ritual_ZNK13QWaylandTouch10compositorEv(
    const QWaylandTouch *self) {
  return self->compositor();
}

//  uint QWaylandTouch::sendTouchPointEvent(QWaylandSurface *surface, int id,
//      const QPointF &position, Qt::TouchPointState state)
extern "C" Q_DECL_EXPORT
uint ritual_ZN13QWaylandTouch19sendTouchPointEventEP15QWaylandSurfaceiRK7QPointFN2Qt15TouchPointStateE(
    QWaylandTouch *self,
    QWaylandSurface *surface,
    int id,
    const QPointF *position,
    Qt::TouchPointState state) {
  return self->sendTouchPointEvent(surface, id, *position, state);
}

//  void QWaylandTouch::sendFrameEvent(QWaylandClient *client)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QWaylandTouch14sendFrameEventEP14QWaylandClient(
    QWaylandTouch *self,
    QWaylandClient *client) {
  self->sendFrameEvent(client);
}

//  void QWaylandTouch::sendCancelEvent(QWaylandClient *client)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QWaylandTouch15sendCancelEventEP14QWaylandClient(
    QWaylandTouch *self,
    QWaylandClient *client) {
  self->sendCancelEvent(client);
}

//  void QWaylandTouch::sendFullTouchEvent(QWaylandSurface *surface,
//      QTouchEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QWaylandTouch18sendFullTouchEventEP15QWaylandSurfaceP11QTouchEvent(
    QWaylandTouch *self,
    QWaylandSurface *surface,
    QTouchEvent *event) {
  self->sendFullTouchEvent(surface, event);
}

//  void QWaylandTouch::addClient(QWaylandClient *client, uint32_t id,
//      uint32_t version)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QWaylandTouch9addClientEP14QWaylandClientjj(
    QWaylandTouch *self,
    QWaylandClient *client,
    uint32_t id,
    uint32_t version) {
  self->addClient(client, id, version);
}

//  a Python function taken by a CuteQWaylandTouch, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QWaylandTouch(
    QWaylandTouch *self,
    const char *key,
    void *call) {
  return static_cast<CuteQWaylandTouch *>(self)->take(key, call);
}

//  the method list moc wrote for QWaylandTouch, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QWaylandTouch() {
  return &QWaylandTouch::staticMetaObject;
}

//  uint QWaylandTouch::sendTouchPointEvent(QWaylandSurface *surface, int id,
//      const QPointF &position, Qt::TouchPointState state)
extern "C" Q_DECL_EXPORT
uint ritual_own_ZN13QWaylandTouch19sendTouchPointEventEP15QWaylandSurfaceiRK7QPointFN2Qt15TouchPointStateE(
    QWaylandTouch *self,
    QWaylandSurface *surface,
    int id,
    const QPointF *position,
    Qt::TouchPointState state) {
  return self->QWaylandTouch::sendTouchPointEvent(
      surface,
      id,
      *position,
      state);
}

//  void QWaylandTouch::sendFrameEvent(QWaylandClient *client)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QWaylandTouch14sendFrameEventEP14QWaylandClient(
    QWaylandTouch *self,
    QWaylandClient *client) {
  self->QWaylandTouch::sendFrameEvent(client);
}

//  void QWaylandTouch::sendCancelEvent(QWaylandClient *client)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QWaylandTouch15sendCancelEventEP14QWaylandClient(
    QWaylandTouch *self,
    QWaylandClient *client) {
  self->QWaylandTouch::sendCancelEvent(client);
}

//  void QWaylandTouch::sendFullTouchEvent(QWaylandSurface *surface,
//      QTouchEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QWaylandTouch18sendFullTouchEventEP15QWaylandSurfaceP11QTouchEvent(
    QWaylandTouch *self,
    QWaylandSurface *surface,
    QTouchEvent *event) {
  self->QWaylandTouch::sendFullTouchEvent(surface, event);
}

//  void QWaylandTouch::addClient(QWaylandClient *client, uint32_t id,
//      uint32_t version)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QWaylandTouch9addClientEP14QWaylandClientjj(
    QWaylandTouch *self,
    QWaylandClient *client,
    uint32_t id,
    uint32_t version) {
  self->QWaylandTouch::addClient(client, id, version);
}
