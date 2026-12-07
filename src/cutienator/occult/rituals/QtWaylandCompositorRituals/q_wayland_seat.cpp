//  Written by dev_tooling.RitualGenerator from the records of
//  QtWaylandCompositor/qwaylandseat.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/qtguiglobal.h>
#include <QtWaylandCompositor/qwaylandseat.h>
#include <QtCore/qstring.h>
#include <QtCore/qpoint.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QWaylandSeat that Python can take functions over in. Every QWaylandSeat
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQWaylandSeatCall0)(const void *, int *);
typedef bool (*CuteQWaylandSeatCall1)(const void *, QInputEvent *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQWaylandSeatCall2)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQWaylandSeatCall3)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandSeatCall4)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandSeatCall5)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandSeatCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandSeatCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandSeatCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQWaylandSeat : public QWaylandSeat {
public:
  using QWaylandSeat::QWaylandSeat;
  void *taken[9] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN12QWaylandSeat10initializeEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QWaylandSeat7isOwnerEP11QInputEvent")) {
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

  //  void QWaylandSeat::initialize()
  void initialize() override {
    if (taken[0]) {
      int handled = 0;
      CuteQWaylandSeatCall0 call = reinterpret_cast<CuteQWaylandSeatCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    QWaylandSeat::initialize();
  }

  //  bool QWaylandSeat::isOwner(QInputEvent *inputEvent) const
  bool isOwner(QInputEvent *inputEvent) const override {
    if (taken[1]) {
      int handled = 0;
      CuteQWaylandSeatCall1 call = reinterpret_cast<CuteQWaylandSeatCall1>(taken[1]);
      bool given = call(this, inputEvent, &handled);
      if (handled) return given;
    }
    return QWaylandSeat::isOwner(inputEvent);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQWaylandSeatCall2 call = reinterpret_cast<CuteQWaylandSeatCall2>(taken[2]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQWaylandSeatCall3 call = reinterpret_cast<CuteQWaylandSeatCall3>(taken[3]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQWaylandSeatCall4 call = reinterpret_cast<CuteQWaylandSeatCall4>(taken[4]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[5]) {
      int handled = 0;
      CuteQWaylandSeatCall5 call = reinterpret_cast<CuteQWaylandSeatCall5>(taken[5]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[6]) {
      int handled = 0;
      CuteQWaylandSeatCall6 call = reinterpret_cast<CuteQWaylandSeatCall6>(taken[6]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[7]) {
      int handled = 0;
      CuteQWaylandSeatCall7 call = reinterpret_cast<CuteQWaylandSeatCall7>(taken[7]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[8]) {
      int handled = 0;
      CuteQWaylandSeatCall8 call = reinterpret_cast<CuteQWaylandSeatCall8>(taken[8]);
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
    return cuteClassMeta ? cuteClassMeta : QWaylandSeat::metaObject();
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
    return QWaylandSeat::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QWaylandSeat::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK12QWaylandSeat10metaObjectEv(
    const QWaylandSeat *self) {
  return self->metaObject();
}

//  void *QWaylandSeat::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN12QWaylandSeat11qt_metacastEPKc(
    QWaylandSeat *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QWaylandSeat::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN12QWaylandSeat11qt_metacallEN11QMetaObject4CallEiPPv(
    QWaylandSeat *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QWaylandSeat::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN12QWaylandSeat2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QWaylandSeat::tr(s, c, n));
}

//  QWaylandSeatPrivate *QWaylandSeat::d_func()
extern "C" Q_DECL_EXPORT
QWaylandSeatPrivate *ritual_ZN12QWaylandSeat6d_funcEv(QWaylandSeat *self) {
  return self->d_func();
}

//  const QWaylandSeatPrivate *QWaylandSeat::d_func() const
extern "C" Q_DECL_EXPORT
const QWaylandSeatPrivate *ritual_ZNK12QWaylandSeat6d_funcEv(
    const QWaylandSeat *self) {
  return self->d_func();
}

//  void QWaylandSeat::qt_qmlMarker_uncreatable()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QWaylandSeat24qt_qmlMarker_uncreatableEv(
    QWaylandSeat *self) {
  self->qt_qmlMarker_uncreatable();
}

//  QWaylandSeat::QWaylandSeat(QWaylandCompositor *compositor,
//      CapabilityFlags capabilityFlags)
extern "C" Q_DECL_EXPORT
QWaylandSeat *ritual_ZN12QWaylandSeatC1EP18QWaylandCompositor6QFlagsINS_14CapabilityFlagEE(
    QWaylandCompositor *compositor,
    int capabilityFlags) {
  return new CuteQWaylandSeat(
      compositor,
      QFlags<QWaylandSeat::CapabilityFlag>::fromInt(capabilityFlags));
}

//  QWaylandSeat::~QWaylandSeat()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QWaylandSeatD1Ev(QWaylandSeat *self) {
  delete self;
}

//  void QWaylandSeat::initialize()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QWaylandSeat10initializeEv(QWaylandSeat *self) {
  self->initialize();
}

//  bool QWaylandSeat::isInitialized() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QWaylandSeat13isInitializedEv(const QWaylandSeat *self) {
  return self->isInitialized();
}

//  void QWaylandSeat::sendMousePressEvent(Qt::MouseButton button)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QWaylandSeat19sendMousePressEventEN2Qt11MouseButtonE(
    QWaylandSeat *self,
    Qt::MouseButton button) {
  self->sendMousePressEvent(button);
}

//  void QWaylandSeat::sendMouseReleaseEvent(Qt::MouseButton button)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QWaylandSeat21sendMouseReleaseEventEN2Qt11MouseButtonE(
    QWaylandSeat *self,
    Qt::MouseButton button) {
  self->sendMouseReleaseEvent(button);
}

//  void QWaylandSeat::sendMouseMoveEvent(QWaylandView *surface, const
//      QPointF &localPos, const QPointF &outputSpacePos)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QWaylandSeat18sendMouseMoveEventEP12QWaylandViewRK7QPointFS4_(
    QWaylandSeat *self,
    QWaylandView *surface,
    const QPointF *localPos,
    const QPointF *outputSpacePos) {
  self->sendMouseMoveEvent(surface, *localPos, *outputSpacePos);
}

//  void QWaylandSeat::sendMouseWheelEvent(Qt::Orientation orientation, int
//      delta)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QWaylandSeat19sendMouseWheelEventEN2Qt11OrientationEi(
    QWaylandSeat *self,
    Qt::Orientation orientation,
    int delta) {
  self->sendMouseWheelEvent(orientation, delta);
}

//  void QWaylandSeat::sendKeyPressEvent(uint code)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QWaylandSeat17sendKeyPressEventEj(
    QWaylandSeat *self,
    uint code) {
  self->sendKeyPressEvent(code);
}

//  void QWaylandSeat::sendKeyReleaseEvent(uint code)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QWaylandSeat19sendKeyReleaseEventEj(
    QWaylandSeat *self,
    uint code) {
  self->sendKeyReleaseEvent(code);
}

//  void QWaylandSeat::sendFullKeyEvent(QKeyEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QWaylandSeat16sendFullKeyEventEP9QKeyEvent(
    QWaylandSeat *self,
    QKeyEvent *event) {
  self->sendFullKeyEvent(event);
}

//  void QWaylandSeat::sendKeyEvent(int qtKey, bool pressed)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QWaylandSeat12sendKeyEventEib(
    QWaylandSeat *self,
    int qtKey,
    bool pressed) {
  self->sendKeyEvent(qtKey, pressed);
}

//  void QWaylandSeat::sendUnicodeKeyPressEvent(uint unicode)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QWaylandSeat24sendUnicodeKeyPressEventEj(
    QWaylandSeat *self,
    uint unicode) {
  self->sendUnicodeKeyPressEvent(unicode);
}

//  void QWaylandSeat::sendUnicodeKeyReleaseEvent(uint unicode)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QWaylandSeat26sendUnicodeKeyReleaseEventEj(
    QWaylandSeat *self,
    uint unicode) {
  self->sendUnicodeKeyReleaseEvent(unicode);
}

//  uint QWaylandSeat::sendTouchPointEvent(QWaylandSurface *surface, int id,
//      const QPointF &point, Qt::TouchPointState state)
extern "C" Q_DECL_EXPORT
uint ritual_ZN12QWaylandSeat19sendTouchPointEventEP15QWaylandSurfaceiRK7QPointFN2Qt15TouchPointStateE(
    QWaylandSeat *self,
    QWaylandSurface *surface,
    int id,
    const QPointF *point,
    Qt::TouchPointState state) {
  return self->sendTouchPointEvent(surface, id, *point, state);
}

//  uint QWaylandSeat::sendTouchPointPressed(QWaylandSurface *surface, int
//      id, const QPointF &position)
extern "C" Q_DECL_EXPORT
uint ritual_ZN12QWaylandSeat21sendTouchPointPressedEP15QWaylandSurfaceiRK7QPointF(
    QWaylandSeat *self,
    QWaylandSurface *surface,
    int id,
    const QPointF *position) {
  return self->sendTouchPointPressed(surface, id, *position);
}

//  uint QWaylandSeat::sendTouchPointReleased(QWaylandSurface *surface, int
//      id, const QPointF &position)
extern "C" Q_DECL_EXPORT
uint ritual_ZN12QWaylandSeat22sendTouchPointReleasedEP15QWaylandSurfaceiRK7QPointF(
    QWaylandSeat *self,
    QWaylandSurface *surface,
    int id,
    const QPointF *position) {
  return self->sendTouchPointReleased(surface, id, *position);
}

//  uint QWaylandSeat::sendTouchPointMoved(QWaylandSurface *surface, int id,
//      const QPointF &position)
extern "C" Q_DECL_EXPORT
uint ritual_ZN12QWaylandSeat19sendTouchPointMovedEP15QWaylandSurfaceiRK7QPointF(
    QWaylandSeat *self,
    QWaylandSurface *surface,
    int id,
    const QPointF *position) {
  return self->sendTouchPointMoved(surface, id, *position);
}

//  void QWaylandSeat::sendTouchFrameEvent(QWaylandClient *client)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QWaylandSeat19sendTouchFrameEventEP14QWaylandClient(
    QWaylandSeat *self,
    QWaylandClient *client) {
  self->sendTouchFrameEvent(client);
}

//  void QWaylandSeat::sendTouchCancelEvent(QWaylandClient *client)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QWaylandSeat20sendTouchCancelEventEP14QWaylandClient(
    QWaylandSeat *self,
    QWaylandClient *client) {
  self->sendTouchCancelEvent(client);
}

//  void QWaylandSeat::sendFullTouchEvent(QWaylandSurface *surface,
//      QTouchEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QWaylandSeat18sendFullTouchEventEP15QWaylandSurfaceP11QTouchEvent(
    QWaylandSeat *self,
    QWaylandSurface *surface,
    QTouchEvent *event) {
  self->sendFullTouchEvent(surface, event);
}

//  QWaylandPointer *QWaylandSeat::pointer() const
extern "C" Q_DECL_EXPORT
QWaylandPointer *ritual_ZNK12QWaylandSeat7pointerEv(
    const QWaylandSeat *self) {
  return self->pointer();
}

//  QWaylandView *QWaylandSeat::mouseFocus() const
extern "C" Q_DECL_EXPORT
QWaylandView *ritual_ZNK12QWaylandSeat10mouseFocusEv(
    const QWaylandSeat *self) {
  return self->mouseFocus();
}

//  void QWaylandSeat::setMouseFocus(QWaylandView *view)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QWaylandSeat13setMouseFocusEP12QWaylandView(
    QWaylandSeat *self,
    QWaylandView *view) {
  self->setMouseFocus(view);
}

//  QWaylandKeyboard *QWaylandSeat::keyboard() const
extern "C" Q_DECL_EXPORT
QWaylandKeyboard *ritual_ZNK12QWaylandSeat8keyboardEv(
    const QWaylandSeat *self) {
  return self->keyboard();
}

//  QWaylandSurface *QWaylandSeat::keyboardFocus() const
extern "C" Q_DECL_EXPORT
QWaylandSurface *ritual_ZNK12QWaylandSeat13keyboardFocusEv(
    const QWaylandSeat *self) {
  return self->keyboardFocus();
}

//  bool QWaylandSeat::setKeyboardFocus(QWaylandSurface *surface)
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QWaylandSeat16setKeyboardFocusEP15QWaylandSurface(
    QWaylandSeat *self,
    QWaylandSurface *surface) {
  return self->setKeyboardFocus(surface);
}

//  QWaylandKeymap *QWaylandSeat::keymap()
extern "C" Q_DECL_EXPORT
QWaylandKeymap *ritual_ZN12QWaylandSeat6keymapEv(QWaylandSeat *self) {
  return self->keymap();
}

//  QWaylandTouch *QWaylandSeat::touch() const
extern "C" Q_DECL_EXPORT
QWaylandTouch *ritual_ZNK12QWaylandSeat5touchEv(const QWaylandSeat *self) {
  return self->touch();
}

//  QWaylandCompositor *QWaylandSeat::compositor() const
extern "C" Q_DECL_EXPORT
QWaylandCompositor *ritual_ZNK12QWaylandSeat10compositorEv(
    const QWaylandSeat *self) {
  return self->compositor();
}

#if QT_CONFIG(draganddrop)
//  QWaylandDrag *QWaylandSeat::drag() const
extern "C" Q_DECL_EXPORT
QWaylandDrag *ritual_ZNK12QWaylandSeat4dragEv(const QWaylandSeat *self) {
  return self->drag();
}
#endif  // QT_CONFIG(draganddrop)

//  QWaylandSeat::CapabilityFlags QWaylandSeat::capabilities() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK12QWaylandSeat12capabilitiesEv(const QWaylandSeat *self) {
  return static_cast<int>(self->capabilities().toInt());
}

//  bool QWaylandSeat::isOwner(QInputEvent *inputEvent) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QWaylandSeat7isOwnerEP11QInputEvent(
    const QWaylandSeat *self,
    QInputEvent *inputEvent) {
  return self->isOwner(inputEvent);
}

//  QWaylandSeat *QWaylandSeat::fromSeatResource(struct ::wl_resource
//      *resource)
extern "C" Q_DECL_EXPORT
QWaylandSeat *ritual_ZN12QWaylandSeat16fromSeatResourceEP11wl_resource(
    struct ::wl_resource *resource) {
  return QWaylandSeat::fromSeatResource(resource);
}

//  void QWaylandSeat::mouseFocusChanged(QWaylandView *newFocus, QWaylandView
//      *oldFocus)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QWaylandSeat17mouseFocusChangedEP12QWaylandViewS1_(
    QWaylandSeat *self,
    QWaylandView *newFocus,
    QWaylandView *oldFocus) {
  self->mouseFocusChanged(newFocus, oldFocus);
}

//  void QWaylandSeat::keyboardFocusChanged(QWaylandSurface *newFocus,
//      QWaylandSurface *oldFocus)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QWaylandSeat20keyboardFocusChangedEP15QWaylandSurfaceS1_(
    QWaylandSeat *self,
    QWaylandSurface *newFocus,
    QWaylandSurface *oldFocus) {
  self->keyboardFocusChanged(newFocus, oldFocus);
}

#if QT_DEPRECATED_SINCE(6, 1)
//  void QWaylandSeat::cursorSurfaceRequest(QWaylandSurface *surface, int
//      hotspotX, int hotspotY)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QWaylandSeat20cursorSurfaceRequestEP15QWaylandSurfaceii(
    QWaylandSeat *self,
    QWaylandSurface *surface,
    int hotspotX,
    int hotspotY) {
  self->cursorSurfaceRequest(surface, hotspotX, hotspotY);
}
#endif  // QT_DEPRECATED_SINCE(6, 1)

//  void QWaylandSeat::cursorSurfaceRequested(QWaylandSurface *surface, int
//      hotspotX, int hotspotY, QWaylandClient *client)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QWaylandSeat22cursorSurfaceRequestedEP15QWaylandSurfaceiiP14QWaylandClient(
    QWaylandSeat *self,
    QWaylandSurface *surface,
    int hotspotX,
    int hotspotY,
    QWaylandClient *client) {
  self->cursorSurfaceRequested(surface, hotspotX, hotspotY, client);
}

//  void QWaylandSeat::sendUnicodeKeyEvent(uint unicode, QEvent::Type type)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QWaylandSeat19sendUnicodeKeyEventEjN6QEvent4TypeE(
    QWaylandSeat *self,
    uint unicode,
    QEvent::Type type) {
  self->sendUnicodeKeyEvent(unicode, type);
}

//  void QWaylandSeat::handleMouseFocusDestroyed()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QWaylandSeat25handleMouseFocusDestroyedEv(
    QWaylandSeat *self) {
  self->handleMouseFocusDestroyed();
}

//  a Python function taken by a CuteQWaylandSeat, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QWaylandSeat(
    QWaylandSeat *self,
    const char *key,
    void *call) {
  return static_cast<CuteQWaylandSeat *>(self)->take(key, call);
}

//  the method list moc wrote for QWaylandSeat, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QWaylandSeat() {
  return &QWaylandSeat::staticMetaObject;
}

//  void QWaylandSeat::initialize()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN12QWaylandSeat10initializeEv(QWaylandSeat *self) {
  self->QWaylandSeat::initialize();
}

//  bool QWaylandSeat::isOwner(QInputEvent *inputEvent) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK12QWaylandSeat7isOwnerEP11QInputEvent(
    const QWaylandSeat *self,
    QInputEvent *inputEvent) {
  return self->QWaylandSeat::isOwner(inputEvent);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QList<QWaylandSeat *>::QList()
extern "C" Q_DECL_EXPORT
QList<QWaylandSeat *> *ritual_list_make_QWaylandSeat_ptr() {
  return new QList<QWaylandSeat *>();
}

//  void QList<QWaylandSeat *>::append(const QWaylandSeat * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QWaylandSeat_ptr(
    QList<QWaylandSeat *> *self,
    QWaylandSeat *element) {
  self->append(element);
}

//  qsizetype QList<QWaylandSeat *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QWaylandSeat_ptr(
    const QList<QWaylandSeat *> *self) {
  return self->size();
}

//  const QWaylandSeat * &QList<QWaylandSeat *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QWaylandSeat *ritual_list_at_QWaylandSeat_ptr(
    const QList<QWaylandSeat *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QWaylandSeat *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QWaylandSeat_ptr(QList<QWaylandSeat *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QList<QWaylandSeat *>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QWaylandSeat_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QWaylandSeat *>>());
}

//  the QMetaSequence of QList<QWaylandSeat *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QWaylandSeat_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QWaylandSeat *>>());
}
