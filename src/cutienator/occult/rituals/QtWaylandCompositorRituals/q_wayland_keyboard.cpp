//  Written by dev_tooling.RitualGenerator from the records of
//  QtWaylandCompositor/qwaylandkeyboard.h, Qt 6.12.0. Changes made here are
//  lost, save 'QWaylandKeyboard', written by hand on 2026-12-24, and kept by
//  hand; see bin/dev_tooling/by_hand.txt.
#include <QtWaylandCompositor/qwaylandkeyboard.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <QtWaylandCompositor/qwaylandclient.h>
#if __has_include(<wayland-server-core.h>) && __has_include(<xkbcommon/xkbcommon.h>)
#include <QtWaylandCompositor/private/qwaylandkeyboard_p.h>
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

//  Qt's 'QWaylandKeyboard::addClient', with a look at what libwayland gave: false
//  where it gave nothing.
extern "C" Q_DECL_EXPORT
bool ritual_cute_keyboard_add_client(
    QWaylandKeyboard *self,
    QWaylandClient *client,
    unsigned int id,
    unsigned int version) {
#if __has_include(<wayland-server-core.h>) && __has_include(<xkbcommon/xkbcommon.h>)
  using Server = QtWaylandServer::wl_keyboard;
  ::wl_resource *handle = cuteResource(
      Server::interface(), client->client(), id,
      int(qMin<uint32_t>(Server::interfaceVersion(), version)));
  if (!handle) return false;
  auto *d = self->d_func();
  Server::Resource *resource = d->Server::bind(handle);
  d->Server::m_resource_map.insert(client->client(), resource);
#else
  self->QWaylandKeyboard::addClient(client, id, version);
#endif
  return true;
}

//  A QWaylandKeyboard that Python can take functions over in. Every QWaylandKeyboard
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQWaylandKeyboardCall0)(const void *, QWaylandSurface *, int *);
typedef void (*CuteQWaylandKeyboardCall1)(const void *, QWaylandClient *, uint32_t, int *);
typedef void (*CuteQWaylandKeyboardCall2)(const void *, uint, int *);
typedef void (*CuteQWaylandKeyboardCall3)(const void *, uint, int *);
typedef void (*CuteQWaylandKeyboardCall4)(const void *, QWaylandClient *, uint32_t, uint32_t, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQWaylandKeyboardCall5)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQWaylandKeyboardCall6)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandKeyboardCall7)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandKeyboardCall8)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandKeyboardCall9)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandKeyboardCall10)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandKeyboardCall11)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQWaylandKeyboard : public QWaylandKeyboard {
public:
  using QWaylandKeyboard::QWaylandKeyboard;
  void *taken[12] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN16QWaylandKeyboard8setFocusEP15QWaylandSurface")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QWaylandKeyboard16sendKeyModifiersEP14QWaylandClientj")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QWaylandKeyboard17sendKeyPressEventEj")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QWaylandKeyboard19sendKeyReleaseEventEj")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QWaylandKeyboard9addClientEP14QWaylandClientjj")) {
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

  //  void QWaylandKeyboard::setFocus(QWaylandSurface *surface)
  void setFocus(QWaylandSurface *surface) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQWaylandKeyboardCall0 cuteCall = reinterpret_cast<CuteQWaylandKeyboardCall0>(taken[0]);
      cuteCall(this, surface, &cuteHandled);
      if (cuteHandled) return;
    }
    QWaylandKeyboard::setFocus(surface);
  }

  //  void QWaylandKeyboard::sendKeyModifiers(QWaylandClient *client,
  //      uint32_t serial)
  void sendKeyModifiers(QWaylandClient *client, uint32_t serial) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQWaylandKeyboardCall1 cuteCall = reinterpret_cast<CuteQWaylandKeyboardCall1>(taken[1]);
      cuteCall(this, client, serial, &cuteHandled);
      if (cuteHandled) return;
    }
    QWaylandKeyboard::sendKeyModifiers(client, serial);
  }

  //  void QWaylandKeyboard::sendKeyPressEvent(uint code)
  void sendKeyPressEvent(uint code) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQWaylandKeyboardCall2 cuteCall = reinterpret_cast<CuteQWaylandKeyboardCall2>(taken[2]);
      cuteCall(this, code, &cuteHandled);
      if (cuteHandled) return;
    }
    QWaylandKeyboard::sendKeyPressEvent(code);
  }

  //  void QWaylandKeyboard::sendKeyReleaseEvent(uint code)
  void sendKeyReleaseEvent(uint code) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQWaylandKeyboardCall3 cuteCall = reinterpret_cast<CuteQWaylandKeyboardCall3>(taken[3]);
      cuteCall(this, code, &cuteHandled);
      if (cuteHandled) return;
    }
    QWaylandKeyboard::sendKeyReleaseEvent(code);
  }

  //  void QWaylandKeyboard::addClient(QWaylandClient *client, uint32_t id,
  //      uint32_t version)
  void addClient(
      QWaylandClient *client,
      uint32_t id,
      uint32_t version) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQWaylandKeyboardCall4 cuteCall = reinterpret_cast<CuteQWaylandKeyboardCall4>(taken[4]);
      cuteCall(this, client, id, version, &cuteHandled);
      if (cuteHandled) return;
    }
    QWaylandKeyboard::addClient(client, id, version);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQWaylandKeyboardCall5 cuteCall = reinterpret_cast<CuteQWaylandKeyboardCall5>(taken[5]);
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
      CuteQWaylandKeyboardCall6 cuteCall = reinterpret_cast<CuteQWaylandKeyboardCall6>(taken[6]);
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
      CuteQWaylandKeyboardCall7 cuteCall = reinterpret_cast<CuteQWaylandKeyboardCall7>(taken[7]);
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
      CuteQWaylandKeyboardCall8 cuteCall = reinterpret_cast<CuteQWaylandKeyboardCall8>(taken[8]);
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
      CuteQWaylandKeyboardCall9 cuteCall = reinterpret_cast<CuteQWaylandKeyboardCall9>(taken[9]);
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
      CuteQWaylandKeyboardCall10 cuteCall = reinterpret_cast<CuteQWaylandKeyboardCall10>(taken[10]);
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
      CuteQWaylandKeyboardCall11 cuteCall = reinterpret_cast<CuteQWaylandKeyboardCall11>(taken[11]);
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
    return cuteClassMeta ? cuteClassMeta : QWaylandKeyboard::metaObject();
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
    return QWaylandKeyboard::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QWaylandKeyboard::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK16QWaylandKeyboard10metaObjectEv(
    const QWaylandKeyboard *self) {
  return self->metaObject();
}

//  void *QWaylandKeyboard::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN16QWaylandKeyboard11qt_metacastEPKc(
    QWaylandKeyboard *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QWaylandKeyboard::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN16QWaylandKeyboard11qt_metacallEN11QMetaObject4CallEiPPv(
    QWaylandKeyboard *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QWaylandKeyboard::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN16QWaylandKeyboard2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QWaylandKeyboard::tr(s, c, n));
}

//  QWaylandKeyboard::QWaylandKeyboard(QWaylandSeat *seat, QObject *parent)
extern "C" Q_DECL_EXPORT
QWaylandKeyboard *ritual_ZN16QWaylandKeyboardC1EP12QWaylandSeatP7QObject(
    QWaylandSeat *seat,
    QObject *parent) {
  auto *made = new CuteQWaylandKeyboard(seat, parent);
  //  By hand on 2026-12-24 (the ledger's P272): it goes with its seat, which
  //  Qt has it ask without a look, a keyboard as it goes too.
  QObject::connect(seat, &QObject::destroyed, made, [made] {
    delete made;
  });
  return made;
}

//  QWaylandSeat *QWaylandKeyboard::seat() const
extern "C" Q_DECL_EXPORT
QWaylandSeat *ritual_ZNK16QWaylandKeyboard4seatEv(
    const QWaylandKeyboard *self) {
  return self->seat();
}

//  QWaylandCompositor *QWaylandKeyboard::compositor() const
extern "C" Q_DECL_EXPORT
QWaylandCompositor *ritual_ZNK16QWaylandKeyboard10compositorEv(
    const QWaylandKeyboard *self) {
  return self->compositor();
}

//  quint32 QWaylandKeyboard::repeatRate() const
extern "C" Q_DECL_EXPORT
quint32 ritual_ZNK16QWaylandKeyboard10repeatRateEv(
    const QWaylandKeyboard *self) {
  return self->repeatRate();
}

//  void QWaylandKeyboard::setRepeatRate(quint32 rate)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QWaylandKeyboard13setRepeatRateEj(
    QWaylandKeyboard *self,
    quint32 rate) {
  self->setRepeatRate(rate);
}

//  quint32 QWaylandKeyboard::repeatDelay() const
extern "C" Q_DECL_EXPORT
quint32 ritual_ZNK16QWaylandKeyboard11repeatDelayEv(
    const QWaylandKeyboard *self) {
  return self->repeatDelay();
}

//  void QWaylandKeyboard::setRepeatDelay(quint32 delay)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QWaylandKeyboard14setRepeatDelayEj(
    QWaylandKeyboard *self,
    quint32 delay) {
  self->setRepeatDelay(delay);
}

//  void QWaylandKeyboard::setFocus(QWaylandSurface *surface)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QWaylandKeyboard8setFocusEP15QWaylandSurface(
    QWaylandKeyboard *self,
    QWaylandSurface *surface) {
  self->setFocus(surface);
}

//  void QWaylandKeyboard::sendKeyModifiers(QWaylandClient *client, uint32_t
//      serial)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QWaylandKeyboard16sendKeyModifiersEP14QWaylandClientj(
    QWaylandKeyboard *self,
    QWaylandClient *client,
    uint32_t serial) {
  self->sendKeyModifiers(client, serial);
}

//  void QWaylandKeyboard::sendKeyPressEvent(uint code)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QWaylandKeyboard17sendKeyPressEventEj(
    QWaylandKeyboard *self,
    uint code) {
  self->sendKeyPressEvent(code);
}

//  void QWaylandKeyboard::sendKeyReleaseEvent(uint code)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QWaylandKeyboard19sendKeyReleaseEventEj(
    QWaylandKeyboard *self,
    uint code) {
  self->sendKeyReleaseEvent(code);
}

//  QWaylandSurface *QWaylandKeyboard::focus() const
extern "C" Q_DECL_EXPORT
QWaylandSurface *ritual_ZNK16QWaylandKeyboard5focusEv(
    const QWaylandKeyboard *self) {
  return self->focus();
}

//  QWaylandClient *QWaylandKeyboard::focusClient() const
extern "C" Q_DECL_EXPORT
QWaylandClient *ritual_ZNK16QWaylandKeyboard11focusClientEv(
    const QWaylandKeyboard *self) {
  return self->focusClient();
}

//  void QWaylandKeyboard::addClient(QWaylandClient *client, uint32_t id,
//      uint32_t version)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QWaylandKeyboard9addClientEP14QWaylandClientjj(
    QWaylandKeyboard *self,
    QWaylandClient *client,
    uint32_t id,
    uint32_t version) {
  self->addClient(client, id, version);
}

//  uint QWaylandKeyboard::keyToScanCode(int qtKey) const
extern "C" Q_DECL_EXPORT
uint ritual_ZNK16QWaylandKeyboard13keyToScanCodeEi(
    const QWaylandKeyboard *self,
    int qtKey) {
  return self->keyToScanCode(qtKey);
}

//  void QWaylandKeyboard::focusChanged(QWaylandSurface *surface)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QWaylandKeyboard12focusChangedEP15QWaylandSurface(
    QWaylandKeyboard *self,
    QWaylandSurface *surface) {
  self->focusChanged(surface);
}

//  void QWaylandKeyboard::repeatRateChanged(quint32 repeatRate)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QWaylandKeyboard17repeatRateChangedEj(
    QWaylandKeyboard *self,
    quint32 repeatRate) {
  self->repeatRateChanged(repeatRate);
}

//  void QWaylandKeyboard::repeatDelayChanged(quint32 repeatDelay)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QWaylandKeyboard18repeatDelayChangedEj(
    QWaylandKeyboard *self,
    quint32 repeatDelay) {
  self->repeatDelayChanged(repeatDelay);
}

//  a Python function taken by a CuteQWaylandKeyboard, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QWaylandKeyboard(
    QWaylandKeyboard *self,
    const char *key,
    void *call) {
  return static_cast<CuteQWaylandKeyboard *>(self)->take(key, call);
}

//  the method list moc wrote for QWaylandKeyboard, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QWaylandKeyboard() {
  return &QWaylandKeyboard::staticMetaObject;
}

//  void QWaylandKeyboard::setFocus(QWaylandSurface *surface)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN16QWaylandKeyboard8setFocusEP15QWaylandSurface(
    QWaylandKeyboard *self,
    QWaylandSurface *surface) {
  self->QWaylandKeyboard::setFocus(surface);
}

//  void QWaylandKeyboard::sendKeyModifiers(QWaylandClient *client, uint32_t
//      serial)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN16QWaylandKeyboard16sendKeyModifiersEP14QWaylandClientj(
    QWaylandKeyboard *self,
    QWaylandClient *client,
    uint32_t serial) {
  self->QWaylandKeyboard::sendKeyModifiers(client, serial);
}

//  void QWaylandKeyboard::sendKeyPressEvent(uint code)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN16QWaylandKeyboard17sendKeyPressEventEj(
    QWaylandKeyboard *self,
    uint code) {
  self->QWaylandKeyboard::sendKeyPressEvent(code);
}

//  void QWaylandKeyboard::sendKeyReleaseEvent(uint code)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN16QWaylandKeyboard19sendKeyReleaseEventEj(
    QWaylandKeyboard *self,
    uint code) {
  self->QWaylandKeyboard::sendKeyReleaseEvent(code);
}

//  void QWaylandKeyboard::addClient(QWaylandClient *client, uint32_t id,
//      uint32_t version)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN16QWaylandKeyboard9addClientEP14QWaylandClientjj(
    QWaylandKeyboard *self,
    QWaylandClient *client,
    uint32_t id,
    uint32_t version) {
  self->QWaylandKeyboard::addClient(client, id, version);
}
