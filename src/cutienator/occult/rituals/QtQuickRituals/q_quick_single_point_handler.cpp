//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquicksinglepointhandler_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/6.12.0/QtQuick/private/qquicksinglepointhandler_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/6.12.0/QtQuick/private/qquickhandlerpoint_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qpoint.h>
#include <QtGui/qeventpoint.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  Only a class built on QQuickSinglePointHandler may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQQuickSinglePointHandler : QQuickSinglePointHandler {
  using QQuickSinglePointHandler::wantsPointerEvent;
  using QQuickSinglePointHandler::handlePointerEventImpl;
  using QQuickSinglePointHandler::handleEventPoint;
  using QQuickSinglePointHandler::onGrabChanged;
};

//  A QQuickSinglePointHandler that Python can take functions over in. Every QQuickSinglePointHandler
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQQuickSinglePointHandlerCall0)(const void *, QPointerEvent *, int *);
typedef void (*CuteQQuickSinglePointHandlerCall1)(const void *, QPointerEvent *, int *);
typedef void (*CuteQQuickSinglePointHandlerCall2)(const void *, QPointerEvent *, QEventPoint *, int *);
typedef void (*CuteQQuickSinglePointHandlerCall3)(const void *, QQuickPointerHandler *, int, QPointerEvent *, QEventPoint *, int *);
typedef void (*CuteQQuickSinglePointHandlerCall4)(const void *, int *);
typedef void (*CuteQQuickSinglePointHandlerCall5)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickSinglePointHandlerCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickSinglePointHandlerCall7)(const void *, const QPointerEvent *, const QEventPoint *, int *);
typedef void (*CuteQQuickSinglePointHandlerCall8)(const void *, QQuickItem *, int *);
typedef void (*CuteQQuickSinglePointHandlerCall9)(const void *, int *);
typedef bool (*CuteQQuickSinglePointHandlerCall10)(const void *, QPointerEvent *, const QEventPoint *, int *);
typedef bool (*CuteQQuickSinglePointHandlerCall11)(const void *, QPointerEvent *, const QEventPoint *, QObject *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickSinglePointHandlerCall12)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickSinglePointHandlerCall13)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickSinglePointHandlerCall14)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickSinglePointHandlerCall15)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickSinglePointHandlerCall16)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickSinglePointHandlerCall17)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQuickSinglePointHandler : public QQuickSinglePointHandler {
public:
  using QQuickSinglePointHandler::QQuickSinglePointHandler;
  void *taken[18] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN20QQuickPointerHandler17wantsPointerEventEP13QPointerEvent")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QQuickPointerHandler22handlePointerEventImplEP13QPointerEvent")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN24QQuickSinglePointHandler16handleEventPointEP13QPointerEventR11QEventPoint")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QQuickPointerHandler13onGrabChangedEPS_N15QPointingDevice14GrabTransitionEP13QPointerEventR11QEventPoint")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQmlParserStatus10classBeginEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQmlParserStatus17componentCompleteEv")) {
      taken[5] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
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

  //  bool QQuickSinglePointHandler::wantsPointerEvent(QPointerEvent
  //      *event)
  bool wantsPointerEvent(QPointerEvent *event) override {
    if (taken[0]) {
      int handled = 0;
      CuteQQuickSinglePointHandlerCall0 call = reinterpret_cast<CuteQQuickSinglePointHandlerCall0>(taken[0]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QQuickSinglePointHandler::wantsPointerEvent(event);
  }

  //  void QQuickSinglePointHandler::handlePointerEventImpl(QPointerEvent
  //      *event)
  void handlePointerEventImpl(QPointerEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteQQuickSinglePointHandlerCall1 call = reinterpret_cast<CuteQQuickSinglePointHandlerCall1>(taken[1]);
      call(this, event, &handled);
      if (handled) return;
    }
    QQuickSinglePointHandler::handlePointerEventImpl(event);
  }

  //  void QQuickSinglePointHandler::handleEventPoint(QPointerEvent *event,
  //      QEventPoint &point)
  void handleEventPoint(QPointerEvent *event, QEventPoint &point) override {
    if (taken[2]) {
      int handled = 0;
      CuteQQuickSinglePointHandlerCall2 call = reinterpret_cast<CuteQQuickSinglePointHandlerCall2>(taken[2]);
      call(this, event, &point, &handled);
      if (handled) return;
    }
    QQuickSinglePointHandler::handleEventPoint(event, point);
  }

  //  void QQuickSinglePointHandler::onGrabChanged(QQuickPointerHandler
  //      *grabber, QPointingDevice::GrabTransition transition,
  //      QPointerEvent *event, QEventPoint &point)
  void onGrabChanged(
      QQuickPointerHandler *grabber,
      QPointingDevice::GrabTransition transition,
      QPointerEvent *event,
      QEventPoint &point) override {
    if (taken[3]) {
      int handled = 0;
      CuteQQuickSinglePointHandlerCall3 call = reinterpret_cast<CuteQQuickSinglePointHandlerCall3>(taken[3]);
      call(this, grabber, static_cast<int>(transition), event, &point, &handled);
      if (handled) return;
    }
    QQuickSinglePointHandler::onGrabChanged(grabber, transition, event, point);
  }

  //  void QQuickPointerHandler::classBegin()
  void classBegin() override {
    if (taken[4]) {
      int handled = 0;
      CuteQQuickSinglePointHandlerCall4 call = reinterpret_cast<CuteQQuickSinglePointHandlerCall4>(taken[4]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickPointerHandler::classBegin();
  }

  //  void QQuickPointerHandler::componentComplete()
  void componentComplete() override {
    if (taken[5]) {
      int handled = 0;
      CuteQQuickSinglePointHandlerCall5 call = reinterpret_cast<CuteQQuickSinglePointHandlerCall5>(taken[5]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickPointerHandler::componentComplete();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QQuickPointerHandler::event(QEvent *a0)
  bool event(QEvent *a0) override {
    if (taken[6]) {
      int handled = 0;
      CuteQQuickSinglePointHandlerCall6 call = reinterpret_cast<CuteQQuickSinglePointHandlerCall6>(taken[6]);
      bool given = call(this, a0, &handled);
      if (handled) return given;
    }
    return QQuickPointerHandler::event(a0);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  bool QQuickPointerHandler::wantsEventPoint(const QPointerEvent
  //      *event, const QEventPoint &point)
  bool wantsEventPoint(
      const QPointerEvent *event,
      const QEventPoint &point) override {
    if (taken[7]) {
      int handled = 0;
      CuteQQuickSinglePointHandlerCall7 call = reinterpret_cast<CuteQQuickSinglePointHandlerCall7>(taken[7]);
      bool given = call(this, event, &point, &handled);
      if (handled) return given;
    }
    return QQuickPointerHandler::wantsEventPoint(event, point);
  }

  //  void QQuickPointerHandler::onTargetChanged(QQuickItem *oldTarget)
  void onTargetChanged(QQuickItem *oldTarget) override {
    if (taken[8]) {
      int handled = 0;
      CuteQQuickSinglePointHandlerCall8 call = reinterpret_cast<CuteQQuickSinglePointHandlerCall8>(taken[8]);
      call(this, oldTarget, &handled);
      if (handled) return;
    }
    QQuickPointerHandler::onTargetChanged(oldTarget);
  }

  //  void QQuickPointerHandler::onActiveChanged()
  void onActiveChanged() override {
    if (taken[9]) {
      int handled = 0;
      CuteQQuickSinglePointHandlerCall9 call = reinterpret_cast<CuteQQuickSinglePointHandlerCall9>(taken[9]);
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
      CuteQQuickSinglePointHandlerCall10 call = reinterpret_cast<CuteQQuickSinglePointHandlerCall10>(taken[10]);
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
      CuteQQuickSinglePointHandlerCall11 call = reinterpret_cast<CuteQQuickSinglePointHandlerCall11>(taken[11]);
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
      CuteQQuickSinglePointHandlerCall12 call = reinterpret_cast<CuteQQuickSinglePointHandlerCall12>(taken[12]);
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
      CuteQQuickSinglePointHandlerCall13 call = reinterpret_cast<CuteQQuickSinglePointHandlerCall13>(taken[13]);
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
      CuteQQuickSinglePointHandlerCall14 call = reinterpret_cast<CuteQQuickSinglePointHandlerCall14>(taken[14]);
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
      CuteQQuickSinglePointHandlerCall15 call = reinterpret_cast<CuteQQuickSinglePointHandlerCall15>(taken[15]);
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
      CuteQQuickSinglePointHandlerCall16 call = reinterpret_cast<CuteQQuickSinglePointHandlerCall16>(taken[16]);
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
      CuteQQuickSinglePointHandlerCall17 call = reinterpret_cast<CuteQQuickSinglePointHandlerCall17>(taken[17]);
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
    return cuteClassMeta ? cuteClassMeta : QQuickSinglePointHandler::metaObject();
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
    return QQuickSinglePointHandler::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QQuickSinglePointHandler::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK24QQuickSinglePointHandler10metaObjectEv(
    const QQuickSinglePointHandler *self) {
  return self->metaObject();
}

//  void *QQuickSinglePointHandler::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN24QQuickSinglePointHandler11qt_metacastEPKc(
    QQuickSinglePointHandler *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickSinglePointHandler::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN24QQuickSinglePointHandler11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickSinglePointHandler *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuickSinglePointHandler::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN24QQuickSinglePointHandler2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuickSinglePointHandler::tr(s, c, n));
}

//  QQuickSinglePointHandler::QQuickSinglePointHandler(QQuickItem *parent)
extern "C" Q_DECL_EXPORT
QQuickSinglePointHandler *ritual_ZN24QQuickSinglePointHandlerC1EP10QQuickItem(
    QQuickItem *parent) {
  return new CuteQQuickSinglePointHandler(parent);
}

//  QQuickHandlerPoint QQuickSinglePointHandler::point() const
extern "C" Q_DECL_EXPORT
QQuickHandlerPoint *ritual_ZNK24QQuickSinglePointHandler5pointEv(
    const QQuickSinglePointHandler *self) {
  return new QQuickHandlerPoint(self->point());
}

//  void QQuickSinglePointHandler::pointChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuickSinglePointHandler12pointChangedEv(
    QQuickSinglePointHandler *self) {
  self->pointChanged();
}

//  QQuickSinglePointHandler::QQuickSinglePointHandler(QQuickSinglePointHandl
//      erPrivate &dd, QQuickItem *parent)
extern "C" Q_DECL_EXPORT
QQuickSinglePointHandler *ritual_ZN24QQuickSinglePointHandlerC1ER31QQuickSinglePointHandlerPrivateP10QQuickItem(
    QQuickSinglePointHandlerPrivate *dd,
    QQuickItem *parent) {
  return new CuteQQuickSinglePointHandler(*dd, parent);
}

//  bool QQuickSinglePointHandler::wantsPointerEvent(QPointerEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_ZN24QQuickSinglePointHandler17wantsPointerEventEP13QPointerEvent(
    QQuickSinglePointHandler *self,
    QPointerEvent *event) {
  return self->wantsPointerEvent(event);
}

//  void QQuickSinglePointHandler::handlePointerEventImpl(QPointerEvent
//      *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuickSinglePointHandler22handlePointerEventImplEP13QPointerEvent(
    QQuickSinglePointHandler *self,
    QPointerEvent *event) {
  self->handlePointerEventImpl(event);
}

//  void QQuickSinglePointHandler::handleEventPoint(QPointerEvent *event,
//      QEventPoint &point)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuickSinglePointHandler16handleEventPointEP13QPointerEventR11QEventPoint(
    QQuickSinglePointHandler *self,
    QPointerEvent *event,
    QEventPoint *point) {
  self->handleEventPoint(event, *point);
}

//  void QQuickSinglePointHandler::onGrabChanged(QQuickPointerHandler
//      *grabber, QPointingDevice::GrabTransition transition, QPointerEvent
//      *event, QEventPoint &point)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuickSinglePointHandler13onGrabChangedEP20QQuickPointerHandlerN15QPointingDevice14GrabTransitionEP13QPointerEventR11QEventPoint(
    QQuickSinglePointHandler *self,
    QQuickPointerHandler *grabber,
    QPointingDevice::GrabTransition transition,
    QPointerEvent *event,
    QEventPoint *point) {
  self->onGrabChanged(grabber, transition, event, *point);
}

//  void QQuickSinglePointHandler::setIgnoreAdditionalPoints(bool v)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuickSinglePointHandler25setIgnoreAdditionalPointsEb(
    QQuickSinglePointHandler *self,
    bool v) {
  self->setIgnoreAdditionalPoints(v);
}

//  void QQuickSinglePointHandler::moveTarget(QPointF pos, QEventPoint
//      &point)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuickSinglePointHandler10moveTargetE7QPointFR11QEventPoint(
    QQuickSinglePointHandler *self,
    const QPointF *pos,
    QEventPoint *point) {
  self->moveTarget(*pos, *point);
}

//  void QQuickSinglePointHandler::setPointId(int id)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QQuickSinglePointHandler10setPointIdEi(
    QQuickSinglePointHandler *self,
    int id) {
  self->setPointId(id);
}

//  QQuickSinglePointHandlerPrivate *QQuickSinglePointHandler::d_func()
extern "C" Q_DECL_EXPORT
QQuickSinglePointHandlerPrivate *ritual_ZN24QQuickSinglePointHandler6d_funcEv(
    QQuickSinglePointHandler *self) {
  return self->d_func();
}

//  const QQuickSinglePointHandlerPrivate *QQuickSinglePointHandler::d_func()
//      const
extern "C" Q_DECL_EXPORT
const QQuickSinglePointHandlerPrivate *ritual_ZNK24QQuickSinglePointHandler6d_funcEv(
    const QQuickSinglePointHandler *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQQuickSinglePointHandler, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickSinglePointHandler(
    QQuickSinglePointHandler *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickSinglePointHandler *>(self)->take(key, call);
}

//  the method list moc wrote for QQuickSinglePointHandler, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQuickSinglePointHandler() {
  return &QQuickSinglePointHandler::staticMetaObject;
}

//  bool QQuickSinglePointHandler::wantsPointerEvent(QPointerEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN24QQuickSinglePointHandler17wantsPointerEventEP13QPointerEvent(
    QQuickSinglePointHandler *self,
    QPointerEvent *event) {
  return static_cast<OwnQQuickSinglePointHandler *>(self)->OwnQQuickSinglePointHandler::wantsPointerEvent(
      event);
}

//  void QQuickSinglePointHandler::handlePointerEventImpl(QPointerEvent
//      *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN24QQuickSinglePointHandler22handlePointerEventImplEP13QPointerEvent(
    QQuickSinglePointHandler *self,
    QPointerEvent *event) {
  static_cast<OwnQQuickSinglePointHandler *>(self)->OwnQQuickSinglePointHandler::handlePointerEventImpl(
      event);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void QQuickSinglePointHandler::handleEventPoint(QPointerEvent *event,
//      QEventPoint &point)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN24QQuickSinglePointHandler16handleEventPointEP13QPointerEventR11QEventPoint(
    QQuickSinglePointHandler *self,
    QPointerEvent *event,
    QEventPoint *point) {
  static_cast<OwnQQuickSinglePointHandler *>(self)->OwnQQuickSinglePointHandler::handleEventPoint(
      event,
      *point);
}

//  void QQuickSinglePointHandler::onGrabChanged(QQuickPointerHandler
//      *grabber, QPointingDevice::GrabTransition transition, QPointerEvent
//      *event, QEventPoint &point)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN24QQuickSinglePointHandler13onGrabChangedEP20QQuickPointerHandlerN15QPointingDevice14GrabTransitionEP13QPointerEventR11QEventPoint(
    QQuickSinglePointHandler *self,
    QQuickPointerHandler *grabber,
    QPointingDevice::GrabTransition transition,
    QPointerEvent *event,
    QEventPoint *point) {
  static_cast<OwnQQuickSinglePointHandler *>(self)->OwnQQuickSinglePointHandler::onGrabChanged(
      grabber,
      transition,
      event,
      *point);
}
