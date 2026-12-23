//  Written by dev_tooling.RitualGenerator from the records of
//  QtWaylandCompositor/qwaylandquickoutput.h, Qt 6.12.0. Changes made here
//  are lost, save the look at some properties ('cuteChecked'), written by
//  hand on 2026-12-23, and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <QtWaylandCompositor/qtwaylandcompositorglobal.h>
#if QT_CONFIG(wayland_compositor_quick)
#if QT_CONFIG(wayland_compositor_quick)
#include <QtWaylandCompositor/qwaylandquickoutput.h>
#include <QtCore/qstring.h>
#include <QtCore/qpoint.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <QtWaylandCompositor/qwaylandcompositor.h>
#include <QtQuick/qquickwindow.h>
#include <QtQml/QQmlListProperty>
#include <QtCore/QObject>

//  Only a class built on QWaylandQuickOutput may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQWaylandQuickOutput : QWaylandQuickOutput {
  using QWaylandQuickOutput::initialize;
  using QWaylandQuickOutput::classBegin;
  using QWaylandQuickOutput::componentComplete;
};

//  An output tells its compositor when it goes, and Qt removes only those
//  outputs with a compositor that are initialized or its default one: any
//  other then told a compositor that was gone. It goes with it too. By hand,
//  2026-12-23 (the ledger's P247); the same function stands in
//  q_wayland_output.cpp.
static void cuteGoWithCompositor(QWaylandOutput *output) {
  QWaylandCompositor *compositor = output->compositor();
  if (!compositor) return;
  QObject::connect(compositor, &QObject::destroyed, output,
                   [output, compositor] {
    if (output->compositor() == compositor
        && !compositor->outputs().contains(output)) {
      delete output;
    }
  });
}

//  Qt's 'update' takes the window for a QQuickWindow without a look. Where
//  it is none, what a QWaylandOutput does is right: it asks a window for an
//  update and does nothing without one. By hand, 2026-12-23 (the ledger's
//  P247).
static void cuteUpdate(QWaylandQuickOutput *self) {
  if (qobject_cast<QQuickWindow *>(self->window())) {
    self->QWaylandQuickOutput::update();
  } else {
    self->QWaylandOutput::update();
  }
}

//  An output is initialized once, and only for a compositor that is created:
//  Qt only asserts both, and calls 'initialize' itself, for the event that
//  the compositor sends, also where a program has called it before. A second
//  time puts the output twice into libwayland's lists. By hand, 2026-12-23
//  (the ledger's P247); the same class stands in q_wayland_output.cpp.
struct CuteOnceInitialized {
  bool cuteInitialized = false;
  virtual ~CuteOnceInitialized() = default;

  static bool mayInitialize(const QWaylandOutput *output) {
    const QWaylandCompositor *compositor = output->compositor();
    if (!compositor || !compositor->isCreated()) return false;
    //  One that Qt made for itself is initialized by Qt alone.
    auto *once = dynamic_cast<const CuteOnceInitialized *>(output);
    if (!once || once->cuteInitialized) return false;
    const_cast<CuteOnceInitialized *>(once)->cuteInitialized = true;
    return true;
  }
};

//  A QWaylandQuickOutput that Python can take functions over in. Every QWaylandQuickOutput
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(wayland_compositor_quick)
typedef void (*CuteQWaylandQuickOutputCall0)(const void *, int *);
#endif  // QT_CONFIG(wayland_compositor_quick)
#if QT_CONFIG(wayland_compositor_quick)
typedef void (*CuteQWaylandQuickOutputCall1)(const void *, int *);
#endif  // QT_CONFIG(wayland_compositor_quick)
#if QT_CONFIG(wayland_compositor_quick)
typedef void (*CuteQWaylandQuickOutputCall2)(const void *, int *);
#endif  // QT_CONFIG(wayland_compositor_quick)
#if QT_CONFIG(wayland_compositor_quick)
typedef void (*CuteQWaylandQuickOutputCall3)(const void *, int *);
#endif  // QT_CONFIG(wayland_compositor_quick)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQWaylandQuickOutputCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQWaylandQuickOutputCall5)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandQuickOutputCall6)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandQuickOutputCall7)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandQuickOutputCall8)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandQuickOutputCall9)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandQuickOutputCall10)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQWaylandQuickOutput : public QWaylandQuickOutput, public CuteOnceInitialized {
public:
  using QWaylandQuickOutput::QWaylandQuickOutput;
  void *taken[11] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(wayland_compositor_quick)
    if (!std::strcmp(key, "_ZN14QWaylandOutput6updateEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(wayland_compositor_quick)
#if QT_CONFIG(wayland_compositor_quick)
    if (!std::strcmp(key, "_ZN14QWaylandOutput10initializeEv")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(wayland_compositor_quick)
#if QT_CONFIG(wayland_compositor_quick)
    if (!std::strcmp(key, "_ZN16QQmlParserStatus10classBeginEv")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(wayland_compositor_quick)
#if QT_CONFIG(wayland_compositor_quick)
    if (!std::strcmp(key, "_ZN16QQmlParserStatus17componentCompleteEv")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(wayland_compositor_quick)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if QT_CONFIG(wayland_compositor_quick)
  //  void QWaylandQuickOutput::update()
  void update() override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQWaylandQuickOutputCall0 cuteCall = reinterpret_cast<CuteQWaylandQuickOutputCall0>(taken[0]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    cuteUpdate(this);
  }
#endif  // QT_CONFIG(wayland_compositor_quick)

#if QT_CONFIG(wayland_compositor_quick)
  //  void QWaylandQuickOutput::initialize()
  void initialize() override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQWaylandQuickOutputCall1 cuteCall = reinterpret_cast<CuteQWaylandQuickOutputCall1>(taken[1]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    if (mayInitialize(this)) QWaylandQuickOutput::initialize();
  }
#endif  // QT_CONFIG(wayland_compositor_quick)

#if QT_CONFIG(wayland_compositor_quick)
  //  void QWaylandQuickOutput::classBegin()
  void classBegin() override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQWaylandQuickOutputCall2 cuteCall = reinterpret_cast<CuteQWaylandQuickOutputCall2>(taken[2]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QWaylandQuickOutput::classBegin();
  }
#endif  // QT_CONFIG(wayland_compositor_quick)

#if QT_CONFIG(wayland_compositor_quick)
  //  void QWaylandQuickOutput::componentComplete()
  void componentComplete() override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQWaylandQuickOutputCall3 cuteCall = reinterpret_cast<CuteQWaylandQuickOutputCall3>(taken[3]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    const bool cuteNew = !compositor();
    QWaylandQuickOutput::componentComplete();
    if (cuteNew) cuteGoWithCompositor(this);
  }
#endif  // QT_CONFIG(wayland_compositor_quick)

#if !defined(QT_NO_QOBJECT)
  //  bool QWaylandOutput::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQWaylandQuickOutputCall4 cuteCall = reinterpret_cast<CuteQWaylandQuickOutputCall4>(taken[4]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWaylandOutput::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQWaylandQuickOutputCall5 cuteCall = reinterpret_cast<CuteQWaylandQuickOutputCall5>(taken[5]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQWaylandQuickOutputCall6 cuteCall = reinterpret_cast<CuteQWaylandQuickOutputCall6>(taken[6]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQWaylandQuickOutputCall7 cuteCall = reinterpret_cast<CuteQWaylandQuickOutputCall7>(taken[7]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQWaylandQuickOutputCall8 cuteCall = reinterpret_cast<CuteQWaylandQuickOutputCall8>(taken[8]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQWaylandQuickOutputCall9 cuteCall = reinterpret_cast<CuteQWaylandQuickOutputCall9>(taken[9]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQWaylandQuickOutputCall10 cuteCall = reinterpret_cast<CuteQWaylandQuickOutputCall10>(taken[10]);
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
  //  By hand on 2026-12-23 (the ledger's P250): what asks the cute class
  //  before Qt reads or writes some properties, and the list of these; see
  //  'cuteCheckedProperty' of cute_slot_object.
  bool (*cuteChecked)(QObject *, const void *, QMetaObject::Call, int,
                      void **) = nullptr;
  const void *cuteCheckedList = nullptr;

  const QMetaObject *metaObject() const override {
    return cuteClassMeta ? cuteClassMeta : QWaylandQuickOutput::metaObject();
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
    //  By hand on 2026-12-23: that function and its list, and each read
    //  and write of a property handed to it.
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757467) {
      cuteChecked = reinterpret_cast<bool (*)(
          QObject *, const void *, QMetaObject::Call, int, void **)>(
          cuteArguments[0]);
      cuteCheckedList = cuteArguments[1];
      return 1;
    }
    if (cuteChecked
        && cuteChecked(this, cuteCheckedList, cuteKind, cuteIndex,
                       cuteArguments))
      return -1;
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
    return QWaylandQuickOutput::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QWaylandQuickOutput::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK19QWaylandQuickOutput10metaObjectEv(
    const QWaylandQuickOutput *self) {
  return self->metaObject();
}

//  void *QWaylandQuickOutput::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN19QWaylandQuickOutput11qt_metacastEPKc(
    QWaylandQuickOutput *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QWaylandQuickOutput::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN19QWaylandQuickOutput11qt_metacallEN11QMetaObject4CallEiPPv(
    QWaylandQuickOutput *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QWaylandQuickOutput::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN19QWaylandQuickOutput2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QWaylandQuickOutput::tr(s, c, n));
}

//  QQmlListProperty<QObject> QWaylandQuickOutput::data()
extern "C" Q_DECL_EXPORT
QQmlListProperty<QObject> *ritual_ZN19QWaylandQuickOutput4dataEv(
    QWaylandQuickOutput *self) {
  return new QQmlListProperty<QObject>(self->data());
}

//  void QWaylandQuickOutput::appendFunction(QQmlListProperty<QObject> *list,
//      QObject *object)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QWaylandQuickOutput14appendFunctionEP16QQmlListPropertyI7QObjectEPS1_(
    QQmlListProperty<QObject> *list,
    QObject *object) {
  QWaylandQuickOutput::appendFunction(list, object);
}

//  qsizetype QWaylandQuickOutput::countFunction(QQmlListProperty<QObject>
//      *list)
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZN19QWaylandQuickOutput13countFunctionEP16QQmlListPropertyI7QObjectE(
    QQmlListProperty<QObject> *list) {
  return QWaylandQuickOutput::countFunction(list);
}

//  QObject *QWaylandQuickOutput::atFunction(QQmlListProperty<QObject> *list,
//      qsizetype index)
extern "C" Q_DECL_EXPORT
QObject *ritual_ZN19QWaylandQuickOutput10atFunctionEP16QQmlListPropertyI7QObjectEx(
    QQmlListProperty<QObject> *list,
    qsizetype index) {
  return QWaylandQuickOutput::atFunction(list, index);
}

//  void QWaylandQuickOutput::clearFunction(QQmlListProperty<QObject> *list)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QWaylandQuickOutput13clearFunctionEP16QQmlListPropertyI7QObjectE(
    QQmlListProperty<QObject> *list) {
  QWaylandQuickOutput::clearFunction(list);
}

//  QWaylandQuickOutput::QWaylandQuickOutput()
extern "C" Q_DECL_EXPORT
QWaylandQuickOutput *ritual_ZN19QWaylandQuickOutputC1Ev() {
  return new CuteQWaylandQuickOutput();
}

//  QWaylandQuickOutput::QWaylandQuickOutput(QWaylandCompositor *compositor,
//      QWindow *window)
extern "C" Q_DECL_EXPORT
QWaylandQuickOutput *ritual_ZN19QWaylandQuickOutputC1EP18QWaylandCompositorP7QWindow(
    QWaylandCompositor *compositor,
    QWindow *window) {
  QWaylandQuickOutput *made = new CuteQWaylandQuickOutput(
      compositor, window);
  cuteGoWithCompositor(made);
  return made;
}

//  void QWaylandQuickOutput::update()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QWaylandQuickOutput6updateEv(QWaylandQuickOutput *self) {
  self->update();
}

//  bool QWaylandQuickOutput::automaticFrameCallback() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QWaylandQuickOutput22automaticFrameCallbackEv(
    const QWaylandQuickOutput *self) {
  return self->automaticFrameCallback();
}

//  void QWaylandQuickOutput::setAutomaticFrameCallback(bool automatic)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QWaylandQuickOutput25setAutomaticFrameCallbackEb(
    QWaylandQuickOutput *self,
    bool automatic) {
  self->setAutomaticFrameCallback(automatic);
}

//  QQuickItem *QWaylandQuickOutput::pickClickableItem(const QPointF
//      &position)
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_ZN19QWaylandQuickOutput17pickClickableItemERK7QPointF(
    QWaylandQuickOutput *self,
    const QPointF *position) {
  return self->pickClickableItem(*position);
}

//  void QWaylandQuickOutput::updateStarted()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QWaylandQuickOutput13updateStartedEv(
    QWaylandQuickOutput *self) {
  self->updateStarted();
}

//  void QWaylandQuickOutput::automaticFrameCallbackChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QWaylandQuickOutput29automaticFrameCallbackChangedEv(
    QWaylandQuickOutput *self) {
  self->automaticFrameCallbackChanged();
}

//  void QWaylandQuickOutput::initialize()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QWaylandQuickOutput10initializeEv(
    QWaylandQuickOutput *self) {
  self->initialize();
}

//  void QWaylandQuickOutput::classBegin()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QWaylandQuickOutput10classBeginEv(
    QWaylandQuickOutput *self) {
  self->classBegin();
}

//  void QWaylandQuickOutput::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QWaylandQuickOutput17componentCompleteEv(
    QWaylandQuickOutput *self) {
  self->componentComplete();
}

//  QWaylandQuickOutput as the QQmlParserStatus it is built on
extern "C" Q_DECL_EXPORT
QQmlParserStatus *ritual_cast_QWaylandQuickOutput_QQmlParserStatus(
    QWaylandQuickOutput *self) {
  return static_cast<QQmlParserStatus *>(self);
}

//  a Python function taken by a CuteQWaylandQuickOutput, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QWaylandQuickOutput(
    QWaylandQuickOutput *self,
    const char *key,
    void *call) {
  return static_cast<CuteQWaylandQuickOutput *>(self)->take(key, call);
}

//  the method list moc wrote for QWaylandQuickOutput, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QWaylandQuickOutput() {
  return &QWaylandQuickOutput::staticMetaObject;
}

//  void QWaylandQuickOutput::update()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QWaylandQuickOutput6updateEv(QWaylandQuickOutput *self) {
  cuteUpdate(self);
}

//  void QWaylandQuickOutput::initialize()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QWaylandQuickOutput10initializeEv(
    QWaylandQuickOutput *self) {
  if (!CuteOnceInitialized::mayInitialize(self)) return;
  static_cast<OwnQWaylandQuickOutput *>(self)->OwnQWaylandQuickOutput::initialize();
}

//  void QWaylandQuickOutput::classBegin()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QWaylandQuickOutput10classBeginEv(
    QWaylandQuickOutput *self) {
  static_cast<OwnQWaylandQuickOutput *>(self)->OwnQWaylandQuickOutput::classBegin();
}

//  void QWaylandQuickOutput::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QWaylandQuickOutput17componentCompleteEv(
    QWaylandQuickOutput *self) {
  const bool cuteNew = !self->compositor();
  static_cast<OwnQWaylandQuickOutput *>(self)->OwnQWaylandQuickOutput::componentComplete();
  if (cuteNew) cuteGoWithCompositor(self);
}

//  a QQmlListProperty<QObject> a ritual of QWaylandQuickOutput gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QWaylandQuickOutput__QQmlListProperty_QObject(
    QQmlListProperty<QObject> *self) {
  delete self;
}

#endif  // QT_CONFIG(wayland_compositor_quick)
#endif  // QT_CONFIG(wayland_compositor_quick)
