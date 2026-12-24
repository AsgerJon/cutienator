//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DLogic/qframeaction.h, Qt 6.12.0. Changes made here are lost, save
//  'CuteQt3DLogic_QFrameAction', 'CutePlacedQt3DLogic_QFrameAction',
//  'ritual_cute_placed_size_Qt3DLogic_QFrameAction',
//  'ritual_cute_place_Qt3DLogic_QFrameAction', written by hand on
//  2026-12-24, and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <new>
#include <Qt3DLogic/qframeaction.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A Qt3DLogic::QFrameAction that Python can take functions over in. Every Qt3DLogic::QFrameAction
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DLogic_QFrameActionCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DLogic_QFrameActionCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DLogic_QFrameActionCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DLogic_QFrameActionCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DLogic_QFrameActionCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DLogic_QFrameActionCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DLogic_QFrameActionCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQt3DLogic_QFrameAction : public Qt3DLogic::QFrameAction {
public:
  using Qt3DLogic::QFrameAction::QFrameAction;
  void *taken[7] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQt3DLogic_QFrameActionCall0 cuteCall = reinterpret_cast<CuteQt3DLogic_QFrameActionCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQt3DLogic_QFrameActionCall1 cuteCall = reinterpret_cast<CuteQt3DLogic_QFrameActionCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQt3DLogic_QFrameActionCall2 cuteCall = reinterpret_cast<CuteQt3DLogic_QFrameActionCall2>(taken[2]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQt3DLogic_QFrameActionCall3 cuteCall = reinterpret_cast<CuteQt3DLogic_QFrameActionCall3>(taken[3]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQt3DLogic_QFrameActionCall4 cuteCall = reinterpret_cast<CuteQt3DLogic_QFrameActionCall4>(taken[4]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQt3DLogic_QFrameActionCall5 cuteCall = reinterpret_cast<CuteQt3DLogic_QFrameActionCall5>(taken[5]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQt3DLogic_QFrameActionCall6 cuteCall = reinterpret_cast<CuteQt3DLogic_QFrameActionCall6>(taken[6]);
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

  //  By hand on 2026-12-24 (the ledger's P288): the function reading and
  //  writing the properties of the list (cuteMetaProperty of
  //  cute_slot_object), handed over by ritual_cute_set_class_properties.
  bool (*cuteMetaProperty)(QObject *, const QMetaObject *,
                           QMetaObject::Call, int, void **) = nullptr;

  //  The list QML makes for one object that adds something to it, as a
  //  property of 'Page { property int extra }', stands in front of
  //  the list of its class, as for every class moc wrote.
  const QMetaObject *metaObject() const override {
    if (cuteClassMeta && !QObject::d_ptr->metaObject)
      return cuteClassMeta;
    return Qt3DLogic::QFrameAction::metaObject();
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
    //  By hand on 2026-12-24: the function of the properties, and each
    //  read and write of one handed to it.
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757466) {
      cuteMetaProperty = reinterpret_cast<bool (*)(
          QObject *, const QMetaObject *, QMetaObject::Call, int,
          void **)>(cuteArguments[0]);
      return 1;
    }
    if (cuteClassMeta && cuteMetaProperty
        && cuteMetaProperty(this, cuteClassMeta, cuteKind, cuteIndex,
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
    return Qt3DLogic::QFrameAction::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *Qt3DLogic::QFrameAction::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK9Qt3DLogic12QFrameAction10metaObjectEv(
    const Qt3DLogic::QFrameAction *self) {
  return self->metaObject();
}

//  void *Qt3DLogic::QFrameAction::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN9Qt3DLogic12QFrameAction11qt_metacastEPKc(
    Qt3DLogic::QFrameAction *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int Qt3DLogic::QFrameAction::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN9Qt3DLogic12QFrameAction11qt_metacallEN11QMetaObject4CallEiPPv(
    Qt3DLogic::QFrameAction *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString Qt3DLogic::QFrameAction::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN9Qt3DLogic12QFrameAction2trEPKcS2_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(Qt3DLogic::QFrameAction::tr(s, c, n));
}

//  Qt3DLogic::QFrameAction::QFrameAction(Qt3DCore::QNode *parent)
extern "C" Q_DECL_EXPORT
Qt3DLogic::QFrameAction *ritual_ZN9Qt3DLogic12QFrameActionC1EPN8Qt3DCore5QNodeE(
    Qt3DCore::QNode *parent) {
  return new CuteQt3DLogic_QFrameAction(parent);
}

//  By hand on 2026-12-24 (the ledger's P288): an object of a class of
//  Python made in memory QML reserved for it, for a class of Python that
//  is a type of QML. It is to QML what Qt's own 'QQmlPrivate::
//  QQmlElement' is: as it goes, QML lets go of it first, by the function
//  'end' a ritual of QtQml hands over, and its memory is given back
//  without its size, as QML keeps more behind it.
class CutePlacedQt3DLogic_QFrameAction final : public CuteQt3DLogic_QFrameAction {
public:
  typedef void (*CuteEnd)(QObject *);
  explicit CutePlacedQt3DLogic_QFrameAction(CuteEnd end)
      : CuteQt3DLogic_QFrameAction(static_cast<Qt3DCore::QNode *>(nullptr)),
        cuteEnd(end) {}
  ~CutePlacedQt3DLogic_QFrameAction() override { cuteEnd(this); }
  static void operator delete(void *memory) { ::operator delete(memory); }
  static void operator delete(void *, void *) {}

private:
  CuteEnd cuteEnd;
};

//  How many bytes such an object takes. Where its QQmlParserStatus
//  begins is written to 'status': -1, as it has none.
extern "C" Q_DECL_EXPORT
int ritual_cute_placed_size_Qt3DLogic_QFrameAction(int *status) {
  *status = -1;
  return static_cast<int>(sizeof(CutePlacedQt3DLogic_QFrameAction));
}

//  Makes one at 'memory' and gives its address.
extern "C" Q_DECL_EXPORT
Qt3DLogic::QFrameAction *ritual_cute_place_Qt3DLogic_QFrameAction(
    void *memory,
    void *end) {
  return new (memory) CutePlacedQt3DLogic_QFrameAction(
      reinterpret_cast<CutePlacedQt3DLogic_QFrameAction::CuteEnd>(end));
}

//  Qt3DLogic::QFrameAction::~QFrameAction()
extern "C" Q_DECL_EXPORT
void ritual_ZN9Qt3DLogic12QFrameActionD1Ev(Qt3DLogic::QFrameAction *self) {
  delete self;
}

//  void Qt3DLogic::QFrameAction::triggered(float dt)
extern "C" Q_DECL_EXPORT
void ritual_ZN9Qt3DLogic12QFrameAction9triggeredEf(
    Qt3DLogic::QFrameAction *self,
    float dt) {
  self->triggered(dt);
}

//  a Python function taken by a CuteQt3DLogic_QFrameAction, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DLogic_QFrameAction(
    Qt3DLogic::QFrameAction *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DLogic_QFrameAction *>(self)->take(key, call);
}

//  the method list moc wrote for Qt3DLogic::QFrameAction, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_Qt3DLogic_QFrameAction() {
  return &Qt3DLogic::QFrameAction::staticMetaObject;
}
