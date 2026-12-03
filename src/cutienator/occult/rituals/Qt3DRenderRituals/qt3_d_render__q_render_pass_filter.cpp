//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/qrenderpassfilter.h, Qt 6.12.0. Changes made here are lost.
#include <Qt3DRender/qrenderpassfilter.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <QtCore/QList>
#include <Qt3DRender/Qt3DRender>

//  A Qt3DRender::QRenderPassFilter that Python can take functions over in. Every Qt3DRender::QRenderPassFilter
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DRender_QRenderPassFilterCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DRender_QRenderPassFilterCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QRenderPassFilterCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QRenderPassFilterCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QRenderPassFilterCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QRenderPassFilterCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_QRenderPassFilterCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQt3DRender_QRenderPassFilter : public Qt3DRender::QRenderPassFilter {
public:
  using Qt3DRender::QRenderPassFilter::QRenderPassFilter;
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
      CuteQt3DRender_QRenderPassFilterCall0 call = reinterpret_cast<CuteQt3DRender_QRenderPassFilterCall0>(taken[0]);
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
      CuteQt3DRender_QRenderPassFilterCall1 call = reinterpret_cast<CuteQt3DRender_QRenderPassFilterCall1>(taken[1]);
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
      CuteQt3DRender_QRenderPassFilterCall2 call = reinterpret_cast<CuteQt3DRender_QRenderPassFilterCall2>(taken[2]);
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
      CuteQt3DRender_QRenderPassFilterCall3 call = reinterpret_cast<CuteQt3DRender_QRenderPassFilterCall3>(taken[3]);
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
      CuteQt3DRender_QRenderPassFilterCall4 call = reinterpret_cast<CuteQt3DRender_QRenderPassFilterCall4>(taken[4]);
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
      CuteQt3DRender_QRenderPassFilterCall5 call = reinterpret_cast<CuteQt3DRender_QRenderPassFilterCall5>(taken[5]);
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
      CuteQt3DRender_QRenderPassFilterCall6 call = reinterpret_cast<CuteQt3DRender_QRenderPassFilterCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : Qt3DRender::QRenderPassFilter::metaObject();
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
    return Qt3DRender::QRenderPassFilter::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *Qt3DRender::QRenderPassFilter::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK10Qt3DRender17QRenderPassFilter10metaObjectEv(
    const Qt3DRender::QRenderPassFilter *self) {
  return self->metaObject();
}

//  void *Qt3DRender::QRenderPassFilter::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN10Qt3DRender17QRenderPassFilter11qt_metacastEPKc(
    Qt3DRender::QRenderPassFilter *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int Qt3DRender::QRenderPassFilter::qt_metacall(QMetaObject::Call a0, int
//      a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN10Qt3DRender17QRenderPassFilter11qt_metacallEN11QMetaObject4CallEiPPv(
    Qt3DRender::QRenderPassFilter *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString Qt3DRender::QRenderPassFilter::tr(const char *s, const char *c,
//      int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN10Qt3DRender17QRenderPassFilter2trEPKcS2_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(Qt3DRender::QRenderPassFilter::tr(s, c, n));
}

//  Qt3DRender::QRenderPassFilter::QRenderPassFilter(Qt3DCore::QNode *parent)
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderPassFilter *ritual_ZN10Qt3DRender17QRenderPassFilterC1EPN8Qt3DCore5QNodeE(
    Qt3DCore::QNode *parent) {
  return new CuteQt3DRender_QRenderPassFilter(parent);
}

//  Qt3DRender::QRenderPassFilter::~QRenderPassFilter()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender17QRenderPassFilterD1Ev(
    Qt3DRender::QRenderPassFilter *self) {
  delete self;
}

//  QList<QFilterKey *> Qt3DRender::QRenderPassFilter::matchAny() const
extern "C" Q_DECL_EXPORT
QList<Qt3DRender::QFilterKey *> *ritual_ZNK10Qt3DRender17QRenderPassFilter8matchAnyEv(
    const Qt3DRender::QRenderPassFilter *self) {
  return new QList<Qt3DRender::QFilterKey *>(self->matchAny());
}

//  void Qt3DRender::QRenderPassFilter::addMatch(QFilterKey *filterKey)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender17QRenderPassFilter8addMatchEPNS_10QFilterKeyE(
    Qt3DRender::QRenderPassFilter *self,
    Qt3DRender::QFilterKey *filterKey) {
  self->addMatch(filterKey);
}

//  void Qt3DRender::QRenderPassFilter::removeMatch(QFilterKey *filterKey)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender17QRenderPassFilter11removeMatchEPNS_10QFilterKeyE(
    Qt3DRender::QRenderPassFilter *self,
    Qt3DRender::QFilterKey *filterKey) {
  self->removeMatch(filterKey);
}

//  void Qt3DRender::QRenderPassFilter::addParameter(QParameter *parameter)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender17QRenderPassFilter12addParameterEPNS_10QParameterE(
    Qt3DRender::QRenderPassFilter *self,
    Qt3DRender::QParameter *parameter) {
  self->addParameter(parameter);
}

//  void Qt3DRender::QRenderPassFilter::removeParameter(QParameter
//      *parameter)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender17QRenderPassFilter15removeParameterEPNS_10QParameterE(
    Qt3DRender::QRenderPassFilter *self,
    Qt3DRender::QParameter *parameter) {
  self->removeParameter(parameter);
}

//  QList<QParameter *> Qt3DRender::QRenderPassFilter::parameters() const
extern "C" Q_DECL_EXPORT
QList<Qt3DRender::QParameter *> *ritual_ZNK10Qt3DRender17QRenderPassFilter10parametersEv(
    const Qt3DRender::QRenderPassFilter *self) {
  return new QList<Qt3DRender::QParameter *>(self->parameters());
}

//  Qt3DRender::QRenderPassFilter::QRenderPassFilter(QRenderPassFilterPrivate
//      &dd, Qt3DCore::QNode *parent)
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderPassFilter *ritual_ZN10Qt3DRender17QRenderPassFilterC1ERNS_24QRenderPassFilterPrivateEPN8Qt3DCore5QNodeE(
    Qt3DRender::QRenderPassFilterPrivate *dd,
    Qt3DCore::QNode *parent) {
  return new CuteQt3DRender_QRenderPassFilter(*dd, parent);
}

//  QRenderPassFilterPrivate *Qt3DRender::QRenderPassFilter::d_func()
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderPassFilterPrivate *ritual_ZN10Qt3DRender17QRenderPassFilter6d_funcEv(
    Qt3DRender::QRenderPassFilter *self) {
  return self->d_func();
}

//  const QRenderPassFilterPrivate *Qt3DRender::QRenderPassFilter::d_func()
//      const
extern "C" Q_DECL_EXPORT
const Qt3DRender::QRenderPassFilterPrivate *ritual_ZNK10Qt3DRender17QRenderPassFilter6d_funcEv(
    const Qt3DRender::QRenderPassFilter *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQt3DRender_QRenderPassFilter, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_QRenderPassFilter(
    Qt3DRender::QRenderPassFilter *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_QRenderPassFilter *>(self)->take(key, call);
}

//  the method list moc wrote for Qt3DRender::QRenderPassFilter, for the
//      extra method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_Qt3DRender_QRenderPassFilter() {
  return &Qt3DRender::QRenderPassFilter::staticMetaObject;
}

//  a QList<Qt3DRender::QFilterKey *> a ritual of
//      Qt3DRender::QRenderPassFilter gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DRender_QRenderPassFilter__QList_Qt3DRender_QFilterKey(
    QList<Qt3DRender::QFilterKey *> *self) {
  delete self;
}

//  a QList<Qt3DRender::QParameter *> a ritual of
//      Qt3DRender::QRenderPassFilter gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DRender_QRenderPassFilter__QList_Qt3DRender_QParameter(
    QList<Qt3DRender::QParameter *> *self) {
  delete self;
}
