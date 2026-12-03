//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/6.12.0/QtCharts/private/qpielegendmarker_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCharts/qchartglobal.h>
#include <QtCharts/6.12.0/QtCharts/private/qchartglobal_p.h>
#if QT_CONFIG(charts_pie_chart)
#include <QtCharts/6.12.0/QtCharts/private/qchartglobal_p.h>
#if QT_CONFIG(charts_pie_chart)
#include <QtCharts/qpielegendmarker.h>
#endif
#include <QtCharts/QtCharts>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCharts/6.12.0/QtCharts/private/qpielegendmarker_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QPieLegendMarkerPrivate that Python can take functions over in. Every QPieLegendMarkerPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQPieLegendMarkerPrivateCall0)(const void *, int *);
typedef void * (*CuteQPieLegendMarkerPrivateCall1)(const void *, int *);
typedef void (*CuteQPieLegendMarkerPrivateCall2)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQPieLegendMarkerPrivateCall3)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQPieLegendMarkerPrivateCall4)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPieLegendMarkerPrivateCall5)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPieLegendMarkerPrivateCall6)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPieLegendMarkerPrivateCall7)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPieLegendMarkerPrivateCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPieLegendMarkerPrivateCall9)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQPieLegendMarkerPrivate : public QPieLegendMarkerPrivate {
public:
  using QPieLegendMarkerPrivate::QPieLegendMarkerPrivate;
  void *taken[10] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN20QLegendMarkerPrivate6seriesEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QLegendMarkerPrivate13relatedObjectEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QLegendMarkerPrivate7updatedEv")) {
      taken[2] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  QPieSeries *QPieLegendMarkerPrivate::series()
  QPieSeries *series() override {
    if (taken[0]) {
      int handled = 0;
      CuteQPieLegendMarkerPrivateCall0 call = reinterpret_cast<CuteQPieLegendMarkerPrivateCall0>(taken[0]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QPieSeries *>(given);
    }
    return QPieLegendMarkerPrivate::series();
  }

  //  QObject *QPieLegendMarkerPrivate::relatedObject()
  QObject *relatedObject() override {
    if (taken[1]) {
      int handled = 0;
      CuteQPieLegendMarkerPrivateCall1 call = reinterpret_cast<CuteQPieLegendMarkerPrivateCall1>(taken[1]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QObject *>(given);
    }
    return QPieLegendMarkerPrivate::relatedObject();
  }

  //  void QPieLegendMarkerPrivate::updated()
  void updated() override {
    if (taken[2]) {
      int handled = 0;
      CuteQPieLegendMarkerPrivateCall2 call = reinterpret_cast<CuteQPieLegendMarkerPrivateCall2>(taken[2]);
      call(this, &handled);
      if (handled) return;
    }
    QPieLegendMarkerPrivate::updated();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQPieLegendMarkerPrivateCall3 call = reinterpret_cast<CuteQPieLegendMarkerPrivateCall3>(taken[3]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQPieLegendMarkerPrivateCall4 call = reinterpret_cast<CuteQPieLegendMarkerPrivateCall4>(taken[4]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[5]) {
      int handled = 0;
      CuteQPieLegendMarkerPrivateCall5 call = reinterpret_cast<CuteQPieLegendMarkerPrivateCall5>(taken[5]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[6]) {
      int handled = 0;
      CuteQPieLegendMarkerPrivateCall6 call = reinterpret_cast<CuteQPieLegendMarkerPrivateCall6>(taken[6]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[7]) {
      int handled = 0;
      CuteQPieLegendMarkerPrivateCall7 call = reinterpret_cast<CuteQPieLegendMarkerPrivateCall7>(taken[7]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[8]) {
      int handled = 0;
      CuteQPieLegendMarkerPrivateCall8 call = reinterpret_cast<CuteQPieLegendMarkerPrivateCall8>(taken[8]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[9]) {
      int handled = 0;
      CuteQPieLegendMarkerPrivateCall9 call = reinterpret_cast<CuteQPieLegendMarkerPrivateCall9>(taken[9]);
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
    return cuteClassMeta ? cuteClassMeta : QPieLegendMarkerPrivate::metaObject();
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
    return QPieLegendMarkerPrivate::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QPieLegendMarkerPrivate::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK23QPieLegendMarkerPrivate10metaObjectEv(
    const QPieLegendMarkerPrivate *self) {
  return self->metaObject();
}

//  void *QPieLegendMarkerPrivate::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN23QPieLegendMarkerPrivate11qt_metacastEPKc(
    QPieLegendMarkerPrivate *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QPieLegendMarkerPrivate::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN23QPieLegendMarkerPrivate11qt_metacallEN11QMetaObject4CallEiPPv(
    QPieLegendMarkerPrivate *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QPieLegendMarkerPrivate::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN23QPieLegendMarkerPrivate2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QPieLegendMarkerPrivate::tr(s, c, n));
}

//  QPieLegendMarkerPrivate::QPieLegendMarkerPrivate(QPieLegendMarker *q,
//      QPieSeries *series, QPieSlice *slice, QLegend *legend)
extern "C" Q_DECL_EXPORT
QPieLegendMarkerPrivate *ritual_ZN23QPieLegendMarkerPrivateC1EP16QPieLegendMarkerP10QPieSeriesP9QPieSliceP7QLegend(
    QPieLegendMarker *q,
    QPieSeries *series,
    QPieSlice *slice,
    QLegend *legend) {
  return new CuteQPieLegendMarkerPrivate(q, series, slice, legend);
}

//  QPieLegendMarkerPrivate::~QPieLegendMarkerPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QPieLegendMarkerPrivateD1Ev(QPieLegendMarkerPrivate *self) {
  delete self;
}

//  QPieSeries *QPieLegendMarkerPrivate::series()
extern "C" Q_DECL_EXPORT
QPieSeries *ritual_ZN23QPieLegendMarkerPrivate6seriesEv(
    QPieLegendMarkerPrivate *self) {
  return self->series();
}

//  QObject *QPieLegendMarkerPrivate::relatedObject()
extern "C" Q_DECL_EXPORT
QObject *ritual_ZN23QPieLegendMarkerPrivate13relatedObjectEv(
    QPieLegendMarkerPrivate *self) {
  return self->relatedObject();
}

//  void QPieLegendMarkerPrivate::updated()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QPieLegendMarkerPrivate7updatedEv(
    QPieLegendMarkerPrivate *self) {
  self->updated();
}

//  QPieLegendMarker *QPieLegendMarkerPrivate::q_func()
extern "C" Q_DECL_EXPORT
QPieLegendMarker *ritual_ZN23QPieLegendMarkerPrivate6q_funcEv(
    QPieLegendMarkerPrivate *self) {
  return self->q_func();
}

//  const QPieLegendMarker *QPieLegendMarkerPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QPieLegendMarker *ritual_ZNK23QPieLegendMarkerPrivate6q_funcEv(
    const QPieLegendMarkerPrivate *self) {
  return self->q_func();
}

//  a Python function taken by a CuteQPieLegendMarkerPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QPieLegendMarkerPrivate(
    QPieLegendMarkerPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQPieLegendMarkerPrivate *>(self)->take(key, call);
}

//  the method list moc wrote for QPieLegendMarkerPrivate, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QPieLegendMarkerPrivate() {
  return &QPieLegendMarkerPrivate::staticMetaObject;
}

//  QPieSeries *QPieLegendMarkerPrivate::series()
extern "C" Q_DECL_EXPORT
QPieSeries *ritual_own_ZN23QPieLegendMarkerPrivate6seriesEv(
    QPieLegendMarkerPrivate *self) {
  return self->QPieLegendMarkerPrivate::series();
}

//  QObject *QPieLegendMarkerPrivate::relatedObject()
extern "C" Q_DECL_EXPORT
QObject *ritual_own_ZN23QPieLegendMarkerPrivate13relatedObjectEv(
    QPieLegendMarkerPrivate *self) {
  return self->QPieLegendMarkerPrivate::relatedObject();
}

//  void QPieLegendMarkerPrivate::updated()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN23QPieLegendMarkerPrivate7updatedEv(
    QPieLegendMarkerPrivate *self) {
  self->QPieLegendMarkerPrivate::updated();
}

#endif  // QT_CONFIG(charts_pie_chart)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(charts_pie_chart)

//  reads the data member QPieLegendMarker * QPieLegendMarkerPrivate::q_ptr
extern "C" Q_DECL_EXPORT
QPieLegendMarker *ritual_get_23QPieLegendMarkerPrivate5q_ptr(
    QPieLegendMarkerPrivate *self) {
  return self->q_ptr;
}

//  writes the data member QPieLegendMarker * QPieLegendMarkerPrivate::q_ptr
extern "C" Q_DECL_EXPORT
void ritual_set_23QPieLegendMarkerPrivate5q_ptr(
    QPieLegendMarkerPrivate *self,
    QPieLegendMarker *value) {
  self->q_ptr = value;
}

//  reads the data member QPieSeries * QPieLegendMarkerPrivate::m_series
extern "C" Q_DECL_EXPORT
QPieSeries *ritual_get_23QPieLegendMarkerPrivate8m_series(
    QPieLegendMarkerPrivate *self) {
  return self->m_series;
}

//  writes the data member QPieSeries * QPieLegendMarkerPrivate::m_series
extern "C" Q_DECL_EXPORT
void ritual_set_23QPieLegendMarkerPrivate8m_series(
    QPieLegendMarkerPrivate *self,
    QPieSeries *value) {
  self->m_series = value;
}

//  reads the data member QPieSlice * QPieLegendMarkerPrivate::m_slice
extern "C" Q_DECL_EXPORT
QPieSlice *ritual_get_23QPieLegendMarkerPrivate7m_slice(
    QPieLegendMarkerPrivate *self) {
  return self->m_slice;
}

//  writes the data member QPieSlice * QPieLegendMarkerPrivate::m_slice
extern "C" Q_DECL_EXPORT
void ritual_set_23QPieLegendMarkerPrivate7m_slice(
    QPieLegendMarkerPrivate *self,
    QPieSlice *value) {
  self->m_slice = value;
}

#endif  // QT_CONFIG(charts_pie_chart)
