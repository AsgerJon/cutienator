//  Written by dev_tooling.RitualGenerator from the records of
//  QtWaylandCompositor/qwaylandpointer.h, Qt 6.12.0. Changes made here are
//  lost, save 'QWaylandPointer', written by hand on 2026-12-24, and kept by
//  hand; see bin/dev_tooling/by_hand.txt.
#include <QtWaylandCompositor/qwaylandpointer.h>
#include <QtCore/qstring.h>
#include <QtCore/qpoint.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <QtWaylandCompositor/qwaylandclient.h>
#if __has_include(<wayland-server-core.h>)
#include <QtWaylandCompositor/private/qwaylandpointer_p.h>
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

//  Qt's 'QWaylandPointer::addClient', with a look at what libwayland gave: false
//  where it gave nothing.
extern "C" Q_DECL_EXPORT
bool ritual_cute_pointer_add_client(
    QWaylandPointer *self,
    QWaylandClient *client,
    unsigned int id,
    unsigned int version) {
#if __has_include(<wayland-server-core.h>)
  using Server = QtWaylandServer::wl_pointer;
  ::wl_resource *handle = cuteResource(
      Server::interface(), client->client(), id,
      int(qMin<uint32_t>(Server::interfaceVersion(), version)));
  if (!handle) return false;
  auto *d = self->d_func();
  Server::Resource *resource = d->Server::bind(handle);
  d->Server::m_resource_map.insert(client->client(), resource);
  if (d->enteredSurface && client == d->enteredSurface->client()) {
    d->send_enter(handle, d->enterSerial, d->enteredSurface->resource(),
                  wl_fixed_from_double(d->localPosition.x()),
                  wl_fixed_from_double(d->localPosition.y()));
  }
#else
  self->QWaylandPointer::addClient(client, id, version);
#endif
  return true;
}

//  A QWaylandPointer that Python can take functions over in. Every QWaylandPointer
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef uint (*CuteQWaylandPointerCall0)(const void *, int, int *);
typedef uint (*CuteQWaylandPointerCall1)(const void *, int, int *);
typedef void (*CuteQWaylandPointerCall2)(const void *, QWaylandView *, const QPointF *, const QPointF *, int *);
typedef void (*CuteQWaylandPointerCall3)(const void *, int, int, int *);
typedef void (*CuteQWaylandPointerCall4)(const void *, QWaylandClient *, uint32_t, uint32_t, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQWaylandPointerCall5)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQWaylandPointerCall6)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandPointerCall7)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandPointerCall8)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandPointerCall9)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandPointerCall10)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandPointerCall11)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQWaylandPointer : public QWaylandPointer {
public:
  using QWaylandPointer::QWaylandPointer;
  void *taken[12] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN15QWaylandPointer19sendMousePressEventEN2Qt11MouseButtonE")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QWaylandPointer21sendMouseReleaseEventEN2Qt11MouseButtonE")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QWaylandPointer18sendMouseMoveEventEP12QWaylandViewRK7QPointFS4_")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QWaylandPointer19sendMouseWheelEventEN2Qt11OrientationEi")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QWaylandPointer9addClientEP14QWaylandClientjj")) {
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

  //  uint QWaylandPointer::sendMousePressEvent(Qt::MouseButton button)
  uint sendMousePressEvent(Qt::MouseButton button) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQWaylandPointerCall0 cuteCall = reinterpret_cast<CuteQWaylandPointerCall0>(taken[0]);
      uint cuteGiven = cuteCall(this, static_cast<int>(button), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWaylandPointer::sendMousePressEvent(button);
  }

  //  uint QWaylandPointer::sendMouseReleaseEvent(Qt::MouseButton button)
  uint sendMouseReleaseEvent(Qt::MouseButton button) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQWaylandPointerCall1 cuteCall = reinterpret_cast<CuteQWaylandPointerCall1>(taken[1]);
      uint cuteGiven = cuteCall(this, static_cast<int>(button), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWaylandPointer::sendMouseReleaseEvent(button);
  }

  //  void QWaylandPointer::sendMouseMoveEvent(QWaylandView *view, const
  //      QPointF &localPos, const QPointF &outputSpacePos)
  void sendMouseMoveEvent(
      QWaylandView *view,
      const QPointF &localPos,
      const QPointF &outputSpacePos) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQWaylandPointerCall2 cuteCall = reinterpret_cast<CuteQWaylandPointerCall2>(taken[2]);
      cuteCall(this, view, &localPos, &outputSpacePos, &cuteHandled);
      if (cuteHandled) return;
    }
    QWaylandPointer::sendMouseMoveEvent(view, localPos, outputSpacePos);
  }

  //  void QWaylandPointer::sendMouseWheelEvent(Qt::Orientation
  //      orientation, int delta)
  void sendMouseWheelEvent(Qt::Orientation orientation, int delta) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQWaylandPointerCall3 cuteCall = reinterpret_cast<CuteQWaylandPointerCall3>(taken[3]);
      cuteCall(this, static_cast<int>(orientation), delta, &cuteHandled);
      if (cuteHandled) return;
    }
    QWaylandPointer::sendMouseWheelEvent(orientation, delta);
  }

  //  void QWaylandPointer::addClient(QWaylandClient *client, uint32_t id,
  //      uint32_t version)
  void addClient(
      QWaylandClient *client,
      uint32_t id,
      uint32_t version) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQWaylandPointerCall4 cuteCall = reinterpret_cast<CuteQWaylandPointerCall4>(taken[4]);
      cuteCall(this, client, id, version, &cuteHandled);
      if (cuteHandled) return;
    }
    QWaylandPointer::addClient(client, id, version);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQWaylandPointerCall5 cuteCall = reinterpret_cast<CuteQWaylandPointerCall5>(taken[5]);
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
      CuteQWaylandPointerCall6 cuteCall = reinterpret_cast<CuteQWaylandPointerCall6>(taken[6]);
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
      CuteQWaylandPointerCall7 cuteCall = reinterpret_cast<CuteQWaylandPointerCall7>(taken[7]);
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
      CuteQWaylandPointerCall8 cuteCall = reinterpret_cast<CuteQWaylandPointerCall8>(taken[8]);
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
      CuteQWaylandPointerCall9 cuteCall = reinterpret_cast<CuteQWaylandPointerCall9>(taken[9]);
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
      CuteQWaylandPointerCall10 cuteCall = reinterpret_cast<CuteQWaylandPointerCall10>(taken[10]);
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
      CuteQWaylandPointerCall11 cuteCall = reinterpret_cast<CuteQWaylandPointerCall11>(taken[11]);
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
    return cuteClassMeta ? cuteClassMeta : QWaylandPointer::metaObject();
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
    return QWaylandPointer::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QWaylandPointer::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK15QWaylandPointer10metaObjectEv(
    const QWaylandPointer *self) {
  return self->metaObject();
}

//  void *QWaylandPointer::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN15QWaylandPointer11qt_metacastEPKc(
    QWaylandPointer *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QWaylandPointer::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN15QWaylandPointer11qt_metacallEN11QMetaObject4CallEiPPv(
    QWaylandPointer *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QWaylandPointer::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN15QWaylandPointer2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QWaylandPointer::tr(s, c, n));
}

//  QWaylandPointer::QWaylandPointer(QWaylandSeat *seat, QObject *parent)
extern "C" Q_DECL_EXPORT
QWaylandPointer *ritual_ZN15QWaylandPointerC1EP12QWaylandSeatP7QObject(
    QWaylandSeat *seat,
    QObject *parent) {
  auto *made = new CuteQWaylandPointer(seat, parent);
  //  By hand on 2026-12-24 (the ledger's P272): it goes with its seat, which
  //  Qt has it ask without a look, a keyboard as it goes too.
  QObject::connect(seat, &QObject::destroyed, made, [made] {
    delete made;
  });
  return made;
}

//  QWaylandSeat *QWaylandPointer::seat() const
extern "C" Q_DECL_EXPORT
QWaylandSeat *ritual_ZNK15QWaylandPointer4seatEv(
    const QWaylandPointer *self) {
  return self->seat();
}

//  QWaylandCompositor *QWaylandPointer::compositor() const
extern "C" Q_DECL_EXPORT
QWaylandCompositor *ritual_ZNK15QWaylandPointer10compositorEv(
    const QWaylandPointer *self) {
  return self->compositor();
}

//  QWaylandOutput *QWaylandPointer::output() const
extern "C" Q_DECL_EXPORT
QWaylandOutput *ritual_ZNK15QWaylandPointer6outputEv(
    const QWaylandPointer *self) {
  return self->output();
}

//  void QWaylandPointer::setOutput(QWaylandOutput *output)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QWaylandPointer9setOutputEP14QWaylandOutput(
    QWaylandPointer *self,
    QWaylandOutput *output) {
  self->setOutput(output);
}

//  uint QWaylandPointer::sendMousePressEvent(Qt::MouseButton button)
extern "C" Q_DECL_EXPORT
uint ritual_ZN15QWaylandPointer19sendMousePressEventEN2Qt11MouseButtonE(
    QWaylandPointer *self,
    Qt::MouseButton button) {
  return self->sendMousePressEvent(button);
}

//  uint QWaylandPointer::sendMouseReleaseEvent(Qt::MouseButton button)
extern "C" Q_DECL_EXPORT
uint ritual_ZN15QWaylandPointer21sendMouseReleaseEventEN2Qt11MouseButtonE(
    QWaylandPointer *self,
    Qt::MouseButton button) {
  return self->sendMouseReleaseEvent(button);
}

//  void QWaylandPointer::sendMouseMoveEvent(QWaylandView *view, const
//      QPointF &localPos, const QPointF &outputSpacePos)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QWaylandPointer18sendMouseMoveEventEP12QWaylandViewRK7QPointFS4_(
    QWaylandPointer *self,
    QWaylandView *view,
    const QPointF *localPos,
    const QPointF *outputSpacePos) {
  self->sendMouseMoveEvent(view, *localPos, *outputSpacePos);
}

//  void QWaylandPointer::sendMouseWheelEvent(Qt::Orientation orientation,
//      int delta)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QWaylandPointer19sendMouseWheelEventEN2Qt11OrientationEi(
    QWaylandPointer *self,
    Qt::Orientation orientation,
    int delta) {
  self->sendMouseWheelEvent(orientation, delta);
}

//  QWaylandView *QWaylandPointer::mouseFocus() const
extern "C" Q_DECL_EXPORT
QWaylandView *ritual_ZNK15QWaylandPointer10mouseFocusEv(
    const QWaylandPointer *self) {
  return self->mouseFocus();
}

//  QPointF QWaylandPointer::currentLocalPosition() const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK15QWaylandPointer20currentLocalPositionEv(
    const QWaylandPointer *self) {
  return new QPointF(self->currentLocalPosition());
}

//  QPointF QWaylandPointer::currentSpacePosition() const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK15QWaylandPointer20currentSpacePositionEv(
    const QWaylandPointer *self) {
  return new QPointF(self->currentSpacePosition());
}

//  bool QWaylandPointer::isButtonPressed() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QWaylandPointer15isButtonPressedEv(
    const QWaylandPointer *self) {
  return self->isButtonPressed();
}

//  void QWaylandPointer::addClient(QWaylandClient *client, uint32_t id,
//      uint32_t version)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QWaylandPointer9addClientEP14QWaylandClientjj(
    QWaylandPointer *self,
    QWaylandClient *client,
    uint32_t id,
    uint32_t version) {
  self->addClient(client, id, version);
}

//  wl_resource *QWaylandPointer::focusResource() const
extern "C" Q_DECL_EXPORT
wl_resource *ritual_ZNK15QWaylandPointer13focusResourceEv(
    const QWaylandPointer *self) {
  return self->focusResource();
}

//  uint32_t QWaylandPointer::toWaylandButton(Qt::MouseButton button)
extern "C" Q_DECL_EXPORT
uint32_t ritual_ZN15QWaylandPointer15toWaylandButtonEN2Qt11MouseButtonE(
    Qt::MouseButton button) {
  return QWaylandPointer::toWaylandButton(button);
}

//  uint QWaylandPointer::sendButton(struct wl_resource *resource, uint32_t
//      time, Qt::MouseButton button, uint32_t state)
extern "C" Q_DECL_EXPORT
uint ritual_ZN15QWaylandPointer10sendButtonEP11wl_resourcejN2Qt11MouseButtonEj(
    QWaylandPointer *self,
    struct wl_resource *resource,
    uint32_t time,
    Qt::MouseButton button,
    uint32_t state) {
  return self->sendButton(resource, time, button, state);
}

//  void QWaylandPointer::outputChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QWaylandPointer13outputChangedEv(QWaylandPointer *self) {
  self->outputChanged();
}

//  void QWaylandPointer::buttonPressedChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QWaylandPointer20buttonPressedChangedEv(
    QWaylandPointer *self) {
  self->buttonPressedChanged();
}

//  a Python function taken by a CuteQWaylandPointer, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QWaylandPointer(
    QWaylandPointer *self,
    const char *key,
    void *call) {
  return static_cast<CuteQWaylandPointer *>(self)->take(key, call);
}

//  the method list moc wrote for QWaylandPointer, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QWaylandPointer() {
  return &QWaylandPointer::staticMetaObject;
}

//  uint QWaylandPointer::sendMousePressEvent(Qt::MouseButton button)
extern "C" Q_DECL_EXPORT
uint ritual_own_ZN15QWaylandPointer19sendMousePressEventEN2Qt11MouseButtonE(
    QWaylandPointer *self,
    Qt::MouseButton button) {
  return self->QWaylandPointer::sendMousePressEvent(button);
}

//  uint QWaylandPointer::sendMouseReleaseEvent(Qt::MouseButton button)
extern "C" Q_DECL_EXPORT
uint ritual_own_ZN15QWaylandPointer21sendMouseReleaseEventEN2Qt11MouseButtonE(
    QWaylandPointer *self,
    Qt::MouseButton button) {
  return self->QWaylandPointer::sendMouseReleaseEvent(button);
}

//  void QWaylandPointer::sendMouseMoveEvent(QWaylandView *view, const
//      QPointF &localPos, const QPointF &outputSpacePos)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QWaylandPointer18sendMouseMoveEventEP12QWaylandViewRK7QPointFS4_(
    QWaylandPointer *self,
    QWaylandView *view,
    const QPointF *localPos,
    const QPointF *outputSpacePos) {
  self->QWaylandPointer::sendMouseMoveEvent(
      view,
      *localPos,
      *outputSpacePos);
}

//  void QWaylandPointer::sendMouseWheelEvent(Qt::Orientation orientation,
//      int delta)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QWaylandPointer19sendMouseWheelEventEN2Qt11OrientationEi(
    QWaylandPointer *self,
    Qt::Orientation orientation,
    int delta) {
  self->QWaylandPointer::sendMouseWheelEvent(orientation, delta);
}

//  void QWaylandPointer::addClient(QWaylandClient *client, uint32_t id,
//      uint32_t version)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QWaylandPointer9addClientEP14QWaylandClientjj(
    QWaylandPointer *self,
    QWaylandClient *client,
    uint32_t id,
    uint32_t version) {
  self->QWaylandPointer::addClient(client, id, version);
}
