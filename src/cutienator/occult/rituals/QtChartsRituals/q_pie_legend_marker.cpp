//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/qpielegendmarker.h, Qt 6.12.0. Changes made here are lost.
#include <QtCharts/qchartglobal.h>
#if QT_CONFIG(charts_pie_chart)
#include <QtCharts/qpielegendmarker.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QPieLegendMarker that Python can take functions over in. Every QPieLegendMarker
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef int (*CuteQPieLegendMarkerCall0)(const void *, int *);
typedef void * (*CuteQPieLegendMarkerCall1)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQPieLegendMarkerCall2)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQPieLegendMarkerCall3)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPieLegendMarkerCall4)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPieLegendMarkerCall5)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPieLegendMarkerCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPieLegendMarkerCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPieLegendMarkerCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQPieLegendMarker : public QPieLegendMarker {
public:
  using QPieLegendMarker::QPieLegendMarker;
  void *taken[9] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN13QLegendMarker4typeEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN13QLegendMarker6seriesEv")) {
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

  //  LegendMarkerType QPieLegendMarker::type()
  QLegendMarker::LegendMarkerType type() override {
    if (taken[0]) {
      int handled = 0;
      CuteQPieLegendMarkerCall0 call = reinterpret_cast<CuteQPieLegendMarkerCall0>(taken[0]);
      int given = call(this, &handled);
      if (handled) return static_cast<QLegendMarker::LegendMarkerType>(given);
    }
    return QPieLegendMarker::type();
  }

  //  QPieSeries *QPieLegendMarker::series()
  QPieSeries *series() override {
    if (taken[1]) {
      int handled = 0;
      CuteQPieLegendMarkerCall1 call = reinterpret_cast<CuteQPieLegendMarkerCall1>(taken[1]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QPieSeries *>(given);
    }
    return QPieLegendMarker::series();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQPieLegendMarkerCall2 call = reinterpret_cast<CuteQPieLegendMarkerCall2>(taken[2]);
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
      CuteQPieLegendMarkerCall3 call = reinterpret_cast<CuteQPieLegendMarkerCall3>(taken[3]);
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
      CuteQPieLegendMarkerCall4 call = reinterpret_cast<CuteQPieLegendMarkerCall4>(taken[4]);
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
      CuteQPieLegendMarkerCall5 call = reinterpret_cast<CuteQPieLegendMarkerCall5>(taken[5]);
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
      CuteQPieLegendMarkerCall6 call = reinterpret_cast<CuteQPieLegendMarkerCall6>(taken[6]);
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
      CuteQPieLegendMarkerCall7 call = reinterpret_cast<CuteQPieLegendMarkerCall7>(taken[7]);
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
      CuteQPieLegendMarkerCall8 call = reinterpret_cast<CuteQPieLegendMarkerCall8>(taken[8]);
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
    return cuteClassMeta ? cuteClassMeta : QPieLegendMarker::metaObject();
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
    return QPieLegendMarker::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QPieLegendMarker::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK16QPieLegendMarker10metaObjectEv(
    const QPieLegendMarker *self) {
  return self->metaObject();
}

//  void *QPieLegendMarker::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN16QPieLegendMarker11qt_metacastEPKc(
    QPieLegendMarker *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QPieLegendMarker::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN16QPieLegendMarker11qt_metacallEN11QMetaObject4CallEiPPv(
    QPieLegendMarker *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QPieLegendMarker::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN16QPieLegendMarker2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QPieLegendMarker::tr(s, c, n));
}

//  QPieLegendMarker::QPieLegendMarker(QPieSeries *series, QPieSlice *slice,
//      QLegend *legend, QObject *parent)
extern "C" Q_DECL_EXPORT
QPieLegendMarker *ritual_ZN16QPieLegendMarkerC1EP10QPieSeriesP9QPieSliceP7QLegendP7QObject(
    QPieSeries *series,
    QPieSlice *slice,
    QLegend *legend,
    QObject *parent) {
  return new CuteQPieLegendMarker(series, slice, legend, parent);
}

//  QPieLegendMarker::~QPieLegendMarker()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QPieLegendMarkerD1Ev(QPieLegendMarker *self) {
  delete self;
}

//  LegendMarkerType QPieLegendMarker::type()
extern "C" Q_DECL_EXPORT
QLegendMarker::LegendMarkerType ritual_ZN16QPieLegendMarker4typeEv(
    QPieLegendMarker *self) {
  return self->type();
}

//  QPieSeries *QPieLegendMarker::series()
extern "C" Q_DECL_EXPORT
QPieSeries *ritual_ZN16QPieLegendMarker6seriesEv(QPieLegendMarker *self) {
  return self->series();
}

//  QPieSlice *QPieLegendMarker::slice()
extern "C" Q_DECL_EXPORT
QPieSlice *ritual_ZN16QPieLegendMarker5sliceEv(QPieLegendMarker *self) {
  return self->slice();
}

//  QPieLegendMarker::QPieLegendMarker(QPieLegendMarkerPrivate &d, QObject
//      *parent)
extern "C" Q_DECL_EXPORT
QPieLegendMarker *ritual_ZN16QPieLegendMarkerC1ER23QPieLegendMarkerPrivateP7QObject(
    QPieLegendMarkerPrivate *d,
    QObject *parent) {
  return new CuteQPieLegendMarker(*d, parent);
}

//  QPieLegendMarkerPrivate *QPieLegendMarker::d_func()
extern "C" Q_DECL_EXPORT
QPieLegendMarkerPrivate *ritual_ZN16QPieLegendMarker6d_funcEv(
    QPieLegendMarker *self) {
  return self->d_func();
}

//  const QPieLegendMarkerPrivate *QPieLegendMarker::d_func() const
extern "C" Q_DECL_EXPORT
const QPieLegendMarkerPrivate *ritual_ZNK16QPieLegendMarker6d_funcEv(
    const QPieLegendMarker *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQPieLegendMarker, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QPieLegendMarker(
    QPieLegendMarker *self,
    const char *key,
    void *call) {
  return static_cast<CuteQPieLegendMarker *>(self)->take(key, call);
}

//  the method list moc wrote for QPieLegendMarker, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QPieLegendMarker() {
  return &QPieLegendMarker::staticMetaObject;
}

//  LegendMarkerType QPieLegendMarker::type()
extern "C" Q_DECL_EXPORT
QLegendMarker::LegendMarkerType ritual_own_ZN16QPieLegendMarker4typeEv(
    QPieLegendMarker *self) {
  return self->QPieLegendMarker::type();
}

//  QPieSeries *QPieLegendMarker::series()
extern "C" Q_DECL_EXPORT
QPieSeries *ritual_own_ZN16QPieLegendMarker6seriesEv(
    QPieLegendMarker *self) {
  return self->QPieLegendMarker::series();
}

#endif  // QT_CONFIG(charts_pie_chart)
