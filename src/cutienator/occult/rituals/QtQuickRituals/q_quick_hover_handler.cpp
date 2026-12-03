//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickhoverhandler_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/6.12.0/QtQuick/private/qquickhoverhandler_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtGui/qeventpoint.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  Only a class built on QQuickHoverHandler may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQQuickHoverHandler : QQuickHoverHandler {
  using QQuickHoverHandler::componentComplete;
  using QQuickHoverHandler::wantsPointerEvent;
  using QQuickHoverHandler::handleEventPoint;
};

//  A QQuickHoverHandler that Python can take functions over in. Every QQuickHoverHandler
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickHoverHandlerCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickHoverHandlerCall1)(const void *, int *);
typedef bool (*CuteQQuickHoverHandlerCall2)(const void *, QPointerEvent *, int *);
typedef void (*CuteQQuickHoverHandlerCall3)(const void *, QPointerEvent *, QEventPoint *, int *);
typedef void (*CuteQQuickHoverHandlerCall4)(const void *, QPointerEvent *, int *);
typedef void (*CuteQQuickHoverHandlerCall5)(const void *, QQuickPointerHandler *, int, QPointerEvent *, QEventPoint *, int *);
typedef void (*CuteQQuickHoverHandlerCall6)(const void *, int *);
typedef bool (*CuteQQuickHoverHandlerCall7)(const void *, const QPointerEvent *, const QEventPoint *, int *);
typedef void (*CuteQQuickHoverHandlerCall8)(const void *, QQuickItem *, int *);
typedef void (*CuteQQuickHoverHandlerCall9)(const void *, int *);
typedef bool (*CuteQQuickHoverHandlerCall10)(const void *, QPointerEvent *, const QEventPoint *, int *);
typedef bool (*CuteQQuickHoverHandlerCall11)(const void *, QPointerEvent *, const QEventPoint *, QObject *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickHoverHandlerCall12)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickHoverHandlerCall13)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickHoverHandlerCall14)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickHoverHandlerCall15)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickHoverHandlerCall16)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickHoverHandlerCall17)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQuickHoverHandler : public QQuickHoverHandler {
public:
  using QQuickHoverHandler::QQuickHoverHandler;
  void *taken[18] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN16QQmlParserStatus17componentCompleteEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QQuickPointerHandler17wantsPointerEventEP13QPointerEvent")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN24QQuickSinglePointHandler16handleEventPointEP13QPointerEventR11QEventPoint")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QQuickPointerHandler22handlePointerEventImplEP13QPointerEvent")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QQuickPointerHandler13onGrabChangedEPS_N15QPointingDevice14GrabTransitionEP13QPointerEventR11QEventPoint")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQmlParserStatus10classBeginEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QQuickPointerHandler15wantsEventPointEPK13QPointerEventRK11QEventPoint")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QQuickPointerHandler15onTargetChangedEP10QQuickItem")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QQuickPointerHandler15onActiveChangedEv")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QQuickPointerHandler7canGrabEP13QPointerEventRK11QEventPoint")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QQuickPointerHandler21approveGrabTransitionEP13QPointerEventRK11QEventPointP7QObject")) {
      taken[11] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[12] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[13] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[14] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[15] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[16] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[17] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QQuickHoverHandler::event(QEvent *a0)
  bool event(QEvent *a0) override {
    if (taken[0]) {
      int handled = 0;
      CuteQQuickHoverHandlerCall0 call = reinterpret_cast<CuteQQuickHoverHandlerCall0>(taken[0]);
      bool given = call(this, a0, &handled);
      if (handled) return given;
    }
    return QQuickHoverHandler::event(a0);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  void QQuickHoverHandler::componentComplete()
  void componentComplete() override {
    if (taken[1]) {
      int handled = 0;
      CuteQQuickHoverHandlerCall1 call = reinterpret_cast<CuteQQuickHoverHandlerCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickHoverHandler::componentComplete();
  }

  //  bool QQuickHoverHandler::wantsPointerEvent(QPointerEvent *event)
  bool wantsPointerEvent(QPointerEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQQuickHoverHandlerCall2 call = reinterpret_cast<CuteQQuickHoverHandlerCall2>(taken[2]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QQuickHoverHandler::wantsPointerEvent(event);
  }

  //  void QQuickHoverHandler::handleEventPoint(QPointerEvent *ev,
  //      QEventPoint &point)
  void handleEventPoint(QPointerEvent *ev, QEventPoint &point) override {
    if (taken[3]) {
      int handled = 0;
      CuteQQuickHoverHandlerCall3 call = reinterpret_cast<CuteQQuickHoverHandlerCall3>(taken[3]);
      call(this, ev, &point, &handled);
      if (handled) return;
    }
    QQuickHoverHandler::handleEventPoint(ev, point);
  }

  //  void QQuickSinglePointHandler::handlePointerEventImpl(QPointerEvent
  //      *event)
  void handlePointerEventImpl(QPointerEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQQuickHoverHandlerCall4 call = reinterpret_cast<CuteQQuickHoverHandlerCall4>(taken[4]);
      call(this, event, &handled);
      if (handled) return;
    }
    QQuickSinglePointHandler::handlePointerEventImpl(event);
  }

  //  void QQuickSinglePointHandler::onGrabChanged(QQuickPointerHandler
  //      *grabber, QPointingDevice::GrabTransition transition,
  //      QPointerEvent *event, QEventPoint &point)
  void onGrabChanged(
      QQuickPointerHandler *grabber,
      QPointingDevice::GrabTransition transition,
      QPointerEvent *event,
      QEventPoint &point) override {
    if (taken[5]) {
      int handled = 0;
      CuteQQuickHoverHandlerCall5 call = reinterpret_cast<CuteQQuickHoverHandlerCall5>(taken[5]);
      call(this, grabber, static_cast<int>(transition), event, &point, &handled);
      if (handled) return;
    }
    QQuickSinglePointHandler::onGrabChanged(grabber, transition, event, point);
  }

  //  void QQuickPointerHandler::classBegin()
  void classBegin() override {
    if (taken[6]) {
      int handled = 0;
      CuteQQuickHoverHandlerCall6 call = reinterpret_cast<CuteQQuickHoverHandlerCall6>(taken[6]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickPointerHandler::classBegin();
  }

  //  bool QQuickPointerHandler::wantsEventPoint(const QPointerEvent
  //      *event, const QEventPoint &point)
  bool wantsEventPoint(
      const QPointerEvent *event,
      const QEventPoint &point) override {
    if (taken[7]) {
      int handled = 0;
      CuteQQuickHoverHandlerCall7 call = reinterpret_cast<CuteQQuickHoverHandlerCall7>(taken[7]);
      bool given = call(this, event, &point, &handled);
      if (handled) return given;
    }
    return QQuickPointerHandler::wantsEventPoint(event, point);
  }

  //  void QQuickPointerHandler::onTargetChanged(QQuickItem *oldTarget)
  void onTargetChanged(QQuickItem *oldTarget) override {
    if (taken[8]) {
      int handled = 0;
      CuteQQuickHoverHandlerCall8 call = reinterpret_cast<CuteQQuickHoverHandlerCall8>(taken[8]);
      call(this, oldTarget, &handled);
      if (handled) return;
    }
    QQuickPointerHandler::onTargetChanged(oldTarget);
  }

  //  void QQuickPointerHandler::onActiveChanged()
  void onActiveChanged() override {
    if (taken[9]) {
      int handled = 0;
      CuteQQuickHoverHandlerCall9 call = reinterpret_cast<CuteQQuickHoverHandlerCall9>(taken[9]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickPointerHandler::onActiveChanged();
  }

  //  bool QQuickPointerHandler::canGrab(QPointerEvent *event, const
  //      QEventPoint &point)
  bool canGrab(QPointerEvent *event, const QEventPoint &point) override {
    if (taken[10]) {
      int handled = 0;
      CuteQQuickHoverHandlerCall10 call = reinterpret_cast<CuteQQuickHoverHandlerCall10>(taken[10]);
      bool given = call(this, event, &point, &handled);
      if (handled) return given;
    }
    return QQuickPointerHandler::canGrab(event, point);
  }

  //  bool QQuickPointerHandler::approveGrabTransition(QPointerEvent
  //      *event, const QEventPoint &point, QObject *proposedGrabber)
  bool approveGrabTransition(
      QPointerEvent *event,
      const QEventPoint &point,
      QObject *proposedGrabber) override {
    if (taken[11]) {
      int handled = 0;
      CuteQQuickHoverHandlerCall11 call = reinterpret_cast<CuteQQuickHoverHandlerCall11>(taken[11]);
      bool given = call(this, event, &point, proposedGrabber, &handled);
      if (handled) return given;
    }
    return QQuickPointerHandler::approveGrabTransition(event, point, proposedGrabber);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[12]) {
      int handled = 0;
      CuteQQuickHoverHandlerCall12 call = reinterpret_cast<CuteQQuickHoverHandlerCall12>(taken[12]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[13]) {
      int handled = 0;
      CuteQQuickHoverHandlerCall13 call = reinterpret_cast<CuteQQuickHoverHandlerCall13>(taken[13]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[14]) {
      int handled = 0;
      CuteQQuickHoverHandlerCall14 call = reinterpret_cast<CuteQQuickHoverHandlerCall14>(taken[14]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[15]) {
      int handled = 0;
      CuteQQuickHoverHandlerCall15 call = reinterpret_cast<CuteQQuickHoverHandlerCall15>(taken[15]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[16]) {
      int handled = 0;
      CuteQQuickHoverHandlerCall16 call = reinterpret_cast<CuteQQuickHoverHandlerCall16>(taken[16]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[17]) {
      int handled = 0;
      CuteQQuickHoverHandlerCall17 call = reinterpret_cast<CuteQQuickHoverHandlerCall17>(taken[17]);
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
    return cuteClassMeta ? cuteClassMeta : QQuickHoverHandler::metaObject();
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
    return QQuickHoverHandler::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QQuickHoverHandler::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK18QQuickHoverHandler10metaObjectEv(
    const QQuickHoverHandler *self) {
  return self->metaObject();
}

//  void *QQuickHoverHandler::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN18QQuickHoverHandler11qt_metacastEPKc(
    QQuickHoverHandler *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickHoverHandler::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN18QQuickHoverHandler11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickHoverHandler *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuickHoverHandler::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN18QQuickHoverHandler2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuickHoverHandler::tr(s, c, n));
}

//  QQuickHoverHandler::QQuickHoverHandler(QQuickItem *parent)
extern "C" Q_DECL_EXPORT
QQuickHoverHandler *ritual_ZN18QQuickHoverHandlerC1EP10QQuickItem(
    QQuickItem *parent) {
  return new CuteQQuickHoverHandler(parent);
}

//  QQuickHoverHandler::~QQuickHoverHandler()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickHoverHandlerD1Ev(QQuickHoverHandler *self) {
  delete self;
}

//  bool QQuickHoverHandler::event(QEvent *a0)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QQuickHoverHandler5eventEP6QEvent(
    QQuickHoverHandler *self,
    QEvent *a0) {
  return self->event(a0);
}

//  bool QQuickHoverHandler::isHovered() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QQuickHoverHandler9isHoveredEv(
    const QQuickHoverHandler *self) {
  return self->isHovered();
}

//  bool QQuickHoverHandler::isBlocking() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QQuickHoverHandler10isBlockingEv(
    const QQuickHoverHandler *self) {
  return self->isBlocking();
}

//  void QQuickHoverHandler::setBlocking(bool blocking)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickHoverHandler11setBlockingEb(
    QQuickHoverHandler *self,
    bool blocking) {
  self->setBlocking(blocking);
}

//  void QQuickHoverHandler::hoveredChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickHoverHandler14hoveredChangedEv(
    QQuickHoverHandler *self) {
  self->hoveredChanged();
}

//  void QQuickHoverHandler::blockingChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickHoverHandler15blockingChangedEv(
    QQuickHoverHandler *self) {
  self->blockingChanged();
}

//  void QQuickHoverHandler::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickHoverHandler17componentCompleteEv(
    QQuickHoverHandler *self) {
  self->componentComplete();
}

//  bool QQuickHoverHandler::wantsPointerEvent(QPointerEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QQuickHoverHandler17wantsPointerEventEP13QPointerEvent(
    QQuickHoverHandler *self,
    QPointerEvent *event) {
  return self->wantsPointerEvent(event);
}

//  void QQuickHoverHandler::handleEventPoint(QPointerEvent *ev, QEventPoint
//      &point)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickHoverHandler16handleEventPointEP13QPointerEventR11QEventPoint(
    QQuickHoverHandler *self,
    QPointerEvent *ev,
    QEventPoint *point) {
  self->handleEventPoint(ev, *point);
}

//  QQuickHoverHandlerPrivate *QQuickHoverHandler::d_func()
extern "C" Q_DECL_EXPORT
QQuickHoverHandlerPrivate *ritual_ZN18QQuickHoverHandler6d_funcEv(
    QQuickHoverHandler *self) {
  return self->d_func();
}

//  const QQuickHoverHandlerPrivate *QQuickHoverHandler::d_func() const
extern "C" Q_DECL_EXPORT
const QQuickHoverHandlerPrivate *ritual_ZNK18QQuickHoverHandler6d_funcEv(
    const QQuickHoverHandler *self) {
  return self->d_func();
}

//  void QQuickHoverHandler::setHovered(bool hovered)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQuickHoverHandler10setHoveredEb(
    QQuickHoverHandler *self,
    bool hovered) {
  self->setHovered(hovered);
}

//  a Python function taken by a CuteQQuickHoverHandler, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickHoverHandler(
    QQuickHoverHandler *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickHoverHandler *>(self)->take(key, call);
}

//  the method list moc wrote for QQuickHoverHandler, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQuickHoverHandler() {
  return &QQuickHoverHandler::staticMetaObject;
}

//  bool QQuickHoverHandler::event(QEvent *a0)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN18QQuickHoverHandler5eventEP6QEvent(
    QQuickHoverHandler *self,
    QEvent *a0) {
  return self->QQuickHoverHandler::event(a0);
}

//  void QQuickHoverHandler::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18QQuickHoverHandler17componentCompleteEv(
    QQuickHoverHandler *self) {
  static_cast<OwnQQuickHoverHandler *>(self)->OwnQQuickHoverHandler::componentComplete();
}

//  bool QQuickHoverHandler::wantsPointerEvent(QPointerEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN18QQuickHoverHandler17wantsPointerEventEP13QPointerEvent(
    QQuickHoverHandler *self,
    QPointerEvent *event) {
  return static_cast<OwnQQuickHoverHandler *>(self)->OwnQQuickHoverHandler::wantsPointerEvent(
      event);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member bool QQuickHoverHandler::m_hovered
extern "C" Q_DECL_EXPORT
bool ritual_get_18QQuickHoverHandler9m_hovered(QQuickHoverHandler *self) {
  return self->m_hovered;
}

//  writes the data member bool QQuickHoverHandler::m_hovered
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickHoverHandler9m_hovered(
    QQuickHoverHandler *self,
    bool value) {
  self->m_hovered = value;
}

//  reads the data member bool QQuickHoverHandler::m_hoveredTablet
extern "C" Q_DECL_EXPORT
bool ritual_get_18QQuickHoverHandler15m_hoveredTablet(
    QQuickHoverHandler *self) {
  return self->m_hoveredTablet;
}

//  writes the data member bool QQuickHoverHandler::m_hoveredTablet
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickHoverHandler15m_hoveredTablet(
    QQuickHoverHandler *self,
    bool value) {
  self->m_hoveredTablet = value;
}

//  reads the data member bool QQuickHoverHandler::m_blocking
extern "C" Q_DECL_EXPORT
bool ritual_get_18QQuickHoverHandler10m_blocking(QQuickHoverHandler *self) {
  return self->m_blocking;
}

//  writes the data member bool QQuickHoverHandler::m_blocking
extern "C" Q_DECL_EXPORT
void ritual_set_18QQuickHoverHandler10m_blocking(
    QQuickHoverHandler *self,
    bool value) {
  self->m_blocking = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void QQuickHoverHandler::handleEventPoint(QPointerEvent *ev, QEventPoint
//      &point)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18QQuickHoverHandler16handleEventPointEP13QPointerEventR11QEventPoint(
    QQuickHoverHandler *self,
    QPointerEvent *ev,
    QEventPoint *point) {
  static_cast<OwnQQuickHoverHandler *>(self)->OwnQQuickHoverHandler::handleEventPoint(
      ev,
      *point);
}
