//  Written by dev_tooling.RitualGenerator from the records of
//  QtDataVisualization/qtouch3dinputhandler.h, Qt 6.12.0. Edited by hand on
//  2026-12-22 (the ledger's P215): ritual_cute_touch_handler_watch added.
#include <QtGui/qtguiglobal.h>
#include <QtDataVisualization/qtouch3dinputhandler.h>
#include <QtDataVisualization/q3dscene.h>
#include <QtGui/qevent.h>
#include <QtCore/qstring.h>
#include <QtCore/qpoint.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QTouch3DInputHandler that Python can take functions over in. Every QTouch3DInputHandler
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQTouch3DInputHandlerCall0)(const void *, QTouchEvent *, int *);
typedef void (*CuteQTouch3DInputHandlerCall1)(const void *, QMouseEvent *, const QPoint *, int *);
typedef void (*CuteQTouch3DInputHandlerCall2)(const void *, QMouseEvent *, const QPoint *, int *);
typedef void (*CuteQTouch3DInputHandlerCall3)(const void *, QMouseEvent *, const QPoint *, int *);
#if QT_CONFIG(wheelevent)
typedef void (*CuteQTouch3DInputHandlerCall4)(const void *, QWheelEvent *, int *);
#endif  // QT_CONFIG(wheelevent)
typedef void (*CuteQTouch3DInputHandlerCall5)(const void *, QMouseEvent *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQTouch3DInputHandlerCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQTouch3DInputHandlerCall7)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTouch3DInputHandlerCall8)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTouch3DInputHandlerCall9)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTouch3DInputHandlerCall10)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTouch3DInputHandlerCall11)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTouch3DInputHandlerCall12)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQTouch3DInputHandler : public QTouch3DInputHandler {
public:
  using QTouch3DInputHandler::QTouch3DInputHandler;
  void *taken[13] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN23QAbstract3DInputHandler10touchEventEP11QTouchEvent")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN23QAbstract3DInputHandler15mousePressEventEP11QMouseEventRK6QPoint")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN23QAbstract3DInputHandler17mouseReleaseEventEP11QMouseEventRK6QPoint")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN23QAbstract3DInputHandler14mouseMoveEventEP11QMouseEventRK6QPoint")) {
      taken[3] = call;
      return true;
    }
#if QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN23QAbstract3DInputHandler10wheelEventEP11QWheelEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN23QAbstract3DInputHandler21mouseDoubleClickEventEP11QMouseEvent")) {
      taken[5] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[11] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[12] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  void QTouch3DInputHandler::touchEvent(QTouchEvent *event)
  void touchEvent(QTouchEvent *event) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQTouch3DInputHandlerCall0 cuteCall = reinterpret_cast<CuteQTouch3DInputHandlerCall0>(taken[0]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QTouch3DInputHandler::touchEvent(event);
  }

  //  void Q3DInputHandler::mousePressEvent(QMouseEvent *event, const
  //      QPoint &mousePos)
  void mousePressEvent(QMouseEvent *event, const QPoint &mousePos) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQTouch3DInputHandlerCall1 cuteCall = reinterpret_cast<CuteQTouch3DInputHandlerCall1>(taken[1]);
      cuteCall(this, event, &mousePos, &cuteHandled);
      if (cuteHandled) return;
    }
    Q3DInputHandler::mousePressEvent(event, mousePos);
  }

  //  void Q3DInputHandler::mouseReleaseEvent(QMouseEvent *event, const
  //      QPoint &mousePos)
  void mouseReleaseEvent(
      QMouseEvent *event,
      const QPoint &mousePos) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQTouch3DInputHandlerCall2 cuteCall = reinterpret_cast<CuteQTouch3DInputHandlerCall2>(taken[2]);
      cuteCall(this, event, &mousePos, &cuteHandled);
      if (cuteHandled) return;
    }
    Q3DInputHandler::mouseReleaseEvent(event, mousePos);
  }

  //  void Q3DInputHandler::mouseMoveEvent(QMouseEvent *event, const QPoint
  //      &mousePos)
  void mouseMoveEvent(QMouseEvent *event, const QPoint &mousePos) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQTouch3DInputHandlerCall3 cuteCall = reinterpret_cast<CuteQTouch3DInputHandlerCall3>(taken[3]);
      cuteCall(this, event, &mousePos, &cuteHandled);
      if (cuteHandled) return;
    }
    Q3DInputHandler::mouseMoveEvent(event, mousePos);
  }

#if QT_CONFIG(wheelevent)
  //  void Q3DInputHandler::wheelEvent(QWheelEvent *event)
  void wheelEvent(QWheelEvent *event) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQTouch3DInputHandlerCall4 cuteCall = reinterpret_cast<CuteQTouch3DInputHandlerCall4>(taken[4]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    Q3DInputHandler::wheelEvent(event);
  }
#endif  // QT_CONFIG(wheelevent)

  //  void QAbstract3DInputHandler::mouseDoubleClickEvent(QMouseEvent
  //      *event)
  void mouseDoubleClickEvent(QMouseEvent *event) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQTouch3DInputHandlerCall5 cuteCall = reinterpret_cast<CuteQTouch3DInputHandlerCall5>(taken[5]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstract3DInputHandler::mouseDoubleClickEvent(event);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQTouch3DInputHandlerCall6 cuteCall = reinterpret_cast<CuteQTouch3DInputHandlerCall6>(taken[6]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQTouch3DInputHandlerCall7 cuteCall = reinterpret_cast<CuteQTouch3DInputHandlerCall7>(taken[7]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQTouch3DInputHandlerCall8 cuteCall = reinterpret_cast<CuteQTouch3DInputHandlerCall8>(taken[8]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQTouch3DInputHandlerCall9 cuteCall = reinterpret_cast<CuteQTouch3DInputHandlerCall9>(taken[9]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQTouch3DInputHandlerCall10 cuteCall = reinterpret_cast<CuteQTouch3DInputHandlerCall10>(taken[10]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQTouch3DInputHandlerCall11 cuteCall = reinterpret_cast<CuteQTouch3DInputHandlerCall11>(taken[11]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQTouch3DInputHandlerCall12 cuteCall = reinterpret_cast<CuteQTouch3DInputHandlerCall12>(taken[12]);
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
    return cuteClassMeta ? cuteClassMeta : QTouch3DInputHandler::metaObject();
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
    return QTouch3DInputHandler::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QTouch3DInputHandler::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK20QTouch3DInputHandler10metaObjectEv(
    const QTouch3DInputHandler *self) {
  return self->metaObject();
}

//  void *QTouch3DInputHandler::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN20QTouch3DInputHandler11qt_metacastEPKc(
    QTouch3DInputHandler *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QTouch3DInputHandler::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN20QTouch3DInputHandler11qt_metacallEN11QMetaObject4CallEiPPv(
    QTouch3DInputHandler *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QTouch3DInputHandler::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN20QTouch3DInputHandler2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QTouch3DInputHandler::tr(s, c, n));
}

//  QTouch3DInputHandler::QTouch3DInputHandler(QObject *parent)
extern "C" Q_DECL_EXPORT
QTouch3DInputHandler *ritual_ZN20QTouch3DInputHandlerC1EP7QObject(
    QObject *parent) {
  return new CuteQTouch3DInputHandler(parent);
}

//  QTouch3DInputHandler::~QTouch3DInputHandler()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QTouch3DInputHandlerD1Ev(QTouch3DInputHandler *self) {
  delete self;
}

//  void QTouch3DInputHandler::touchEvent(QTouchEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QTouch3DInputHandler10touchEventEP11QTouchEvent(
    QTouch3DInputHandler *self,
    QTouchEvent *event) {
  self->touchEvent(event);
}

//  a Python function taken by a CuteQTouch3DInputHandler, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QTouch3DInputHandler(
    QTouch3DInputHandler *self,
    const char *key,
    void *call) {
  return static_cast<CuteQTouch3DInputHandler *>(self)->take(key, call);
}

//  the method list moc wrote for QTouch3DInputHandler, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QTouch3DInputHandler() {
  return &QTouch3DInputHandler::staticMetaObject;
}

//  void QTouch3DInputHandler::touchEvent(QTouchEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20QTouch3DInputHandler10touchEventEP11QTouchEvent(
    QTouch3DInputHandler *self,
    QTouchEvent *event) {
  self->QTouch3DInputHandler::touchEvent(event);
}

//  Written by hand on 2026-12-22 (the ledger's P215): has the clock of a
//  finger that is held down stopped as the handler loses its scene, by
//  'setScene' or by the graph it is taken out of. Qt lets it run on, and
//  reads the scene without a look as it runs out. An event of no finger
//  stops it, which Qt reads with a scene alone, so the handler is given one
//  for that, and nobody is told of it.
extern "C" Q_DECL_EXPORT
void ritual_cute_touch_handler_watch(QTouch3DInputHandler *self) {
  static const char noted[] = "_cute_touch_handler_watched";
  if (self->property(noted).toBool()) return;
  self->setProperty(noted, true);
  QObject::connect(
      self, &QAbstract3DInputHandler::sceneChanged, self,
      [self](Q3DScene *scene) {
        if (scene) return;
        const QSignalBlocker quiet(self);
        Q3DScene aside;
        self->setScene(&aside);
        QTouchEvent none(QEvent::TouchCancel);
        self->QTouch3DInputHandler::touchEvent(&none);
        self->setScene(nullptr);
      });
}
