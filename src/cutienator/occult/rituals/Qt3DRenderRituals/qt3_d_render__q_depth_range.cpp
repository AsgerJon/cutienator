//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/qdepthrange.h, Qt 6.12.0. Changes made here are lost.
#include <Qt3DRender/qdepthrange.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A Qt3DRender::QDepthRange that Python can take functions over in. Every Qt3DRender::QDepthRange
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DRender_QDepthRangeCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DRender_QDepthRangeCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QDepthRangeCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QDepthRangeCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QDepthRangeCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QDepthRangeCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QDepthRangeCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQt3DRender_QDepthRange : public Qt3DRender::QDepthRange {
public:
  using Qt3DRender::QDepthRange::QDepthRange;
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
      int handled = 0;
      CuteQt3DRender_QDepthRangeCall0 call = reinterpret_cast<CuteQt3DRender_QDepthRangeCall0>(taken[0]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DRender_QDepthRangeCall1 call = reinterpret_cast<CuteQt3DRender_QDepthRangeCall1>(taken[1]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQt3DRender_QDepthRangeCall2 call = reinterpret_cast<CuteQt3DRender_QDepthRangeCall2>(taken[2]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQt3DRender_QDepthRangeCall3 call = reinterpret_cast<CuteQt3DRender_QDepthRangeCall3>(taken[3]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQt3DRender_QDepthRangeCall4 call = reinterpret_cast<CuteQt3DRender_QDepthRangeCall4>(taken[4]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[5]) {
      int handled = 0;
      CuteQt3DRender_QDepthRangeCall5 call = reinterpret_cast<CuteQt3DRender_QDepthRangeCall5>(taken[5]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int handled = 0;
      CuteQt3DRender_QDepthRangeCall6 call = reinterpret_cast<CuteQt3DRender_QDepthRangeCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : Qt3DRender::QDepthRange::metaObject();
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
    return Qt3DRender::QDepthRange::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *Qt3DRender::QDepthRange::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK10Qt3DRender11QDepthRange10metaObjectEv(
    const Qt3DRender::QDepthRange *self) {
  return self->metaObject();
}

//  void *Qt3DRender::QDepthRange::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN10Qt3DRender11QDepthRange11qt_metacastEPKc(
    Qt3DRender::QDepthRange *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int Qt3DRender::QDepthRange::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN10Qt3DRender11QDepthRange11qt_metacallEN11QMetaObject4CallEiPPv(
    Qt3DRender::QDepthRange *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString Qt3DRender::QDepthRange::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN10Qt3DRender11QDepthRange2trEPKcS2_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(Qt3DRender::QDepthRange::tr(s, c, n));
}

//  Qt3DRender::QDepthRange::QDepthRange(Qt3DCore::QNode *parent)
extern "C" Q_DECL_EXPORT
Qt3DRender::QDepthRange *ritual_ZN10Qt3DRender11QDepthRangeC1EPN8Qt3DCore5QNodeE(
    Qt3DCore::QNode *parent) {
  return new CuteQt3DRender_QDepthRange(parent);
}

//  Qt3DRender::QDepthRange::~QDepthRange()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender11QDepthRangeD1Ev(Qt3DRender::QDepthRange *self) {
  delete self;
}

//  double Qt3DRender::QDepthRange::nearValue() const
extern "C" Q_DECL_EXPORT
double ritual_ZNK10Qt3DRender11QDepthRange9nearValueEv(
    const Qt3DRender::QDepthRange *self) {
  return self->nearValue();
}

//  double Qt3DRender::QDepthRange::farValue() const
extern "C" Q_DECL_EXPORT
double ritual_ZNK10Qt3DRender11QDepthRange8farValueEv(
    const Qt3DRender::QDepthRange *self) {
  return self->farValue();
}

//  void Qt3DRender::QDepthRange::setNearValue(double value)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender11QDepthRange12setNearValueEd(
    Qt3DRender::QDepthRange *self,
    double value) {
  self->setNearValue(value);
}

//  void Qt3DRender::QDepthRange::setFarValue(double value)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender11QDepthRange11setFarValueEd(
    Qt3DRender::QDepthRange *self,
    double value) {
  self->setFarValue(value);
}

//  void Qt3DRender::QDepthRange::nearValueChanged(double nearValue)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender11QDepthRange16nearValueChangedEd(
    Qt3DRender::QDepthRange *self,
    double nearValue) {
  self->nearValueChanged(nearValue);
}

//  void Qt3DRender::QDepthRange::farValueChanged(double farValue)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender11QDepthRange15farValueChangedEd(
    Qt3DRender::QDepthRange *self,
    double farValue) {
  self->farValueChanged(farValue);
}

//  QDepthRangePrivate *Qt3DRender::QDepthRange::d_func()
extern "C" Q_DECL_EXPORT
Qt3DRender::QDepthRangePrivate *ritual_ZN10Qt3DRender11QDepthRange6d_funcEv(
    Qt3DRender::QDepthRange *self) {
  return self->d_func();
}

//  const QDepthRangePrivate *Qt3DRender::QDepthRange::d_func() const
extern "C" Q_DECL_EXPORT
const Qt3DRender::QDepthRangePrivate *ritual_ZNK10Qt3DRender11QDepthRange6d_funcEv(
    const Qt3DRender::QDepthRange *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQt3DRender_QDepthRange, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_QDepthRange(
    Qt3DRender::QDepthRange *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_QDepthRange *>(self)->take(key, call);
}

//  the method list moc wrote for Qt3DRender::QDepthRange, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_Qt3DRender_QDepthRange() {
  return &Qt3DRender::QDepthRange::staticMetaObject;
}
