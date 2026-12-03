//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/6.12.0/QtCharts/private/qcandlesticklegendmarker_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCharts/qchartglobal.h>
#include <QtCharts/6.12.0/QtCharts/private/qchartglobal_p.h>
#if QT_CONFIG(charts_candlestick_chart)
#include <QtCharts/6.12.0/QtCharts/private/qchartglobal_p.h>
#if QT_CONFIG(charts_candlestick_chart)
#include <QtCharts/qcandlesticklegendmarker.h>
#endif
#include <QtCharts/QtCharts>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCharts/6.12.0/QtCharts/private/qcandlesticklegendmarker_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QCandlestickLegendMarkerPrivate that Python can take functions over in. Every QCandlestickLegendMarkerPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQCandlestickLegendMarkerPrivateCall0)(const void *, int *);
typedef void * (*CuteQCandlestickLegendMarkerPrivateCall1)(const void *, int *);
typedef void (*CuteQCandlestickLegendMarkerPrivateCall2)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQCandlestickLegendMarkerPrivateCall3)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQCandlestickLegendMarkerPrivateCall4)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQCandlestickLegendMarkerPrivateCall5)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQCandlestickLegendMarkerPrivateCall6)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQCandlestickLegendMarkerPrivateCall7)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQCandlestickLegendMarkerPrivateCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQCandlestickLegendMarkerPrivateCall9)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQCandlestickLegendMarkerPrivate : public QCandlestickLegendMarkerPrivate {
public:
  using QCandlestickLegendMarkerPrivate::QCandlestickLegendMarkerPrivate;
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

  //  QAbstractSeries *QCandlestickLegendMarkerPrivate::series()
  QAbstractSeries *series() override {
    if (taken[0]) {
      int handled = 0;
      CuteQCandlestickLegendMarkerPrivateCall0 call = reinterpret_cast<CuteQCandlestickLegendMarkerPrivateCall0>(taken[0]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QAbstractSeries *>(given);
    }
    return QCandlestickLegendMarkerPrivate::series();
  }

  //  QObject *QCandlestickLegendMarkerPrivate::relatedObject()
  QObject *relatedObject() override {
    if (taken[1]) {
      int handled = 0;
      CuteQCandlestickLegendMarkerPrivateCall1 call = reinterpret_cast<CuteQCandlestickLegendMarkerPrivateCall1>(taken[1]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QObject *>(given);
    }
    return QCandlestickLegendMarkerPrivate::relatedObject();
  }

  //  void QCandlestickLegendMarkerPrivate::updated()
  void updated() override {
    if (taken[2]) {
      int handled = 0;
      CuteQCandlestickLegendMarkerPrivateCall2 call = reinterpret_cast<CuteQCandlestickLegendMarkerPrivateCall2>(taken[2]);
      call(this, &handled);
      if (handled) return;
    }
    QCandlestickLegendMarkerPrivate::updated();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQCandlestickLegendMarkerPrivateCall3 call = reinterpret_cast<CuteQCandlestickLegendMarkerPrivateCall3>(taken[3]);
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
      CuteQCandlestickLegendMarkerPrivateCall4 call = reinterpret_cast<CuteQCandlestickLegendMarkerPrivateCall4>(taken[4]);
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
      CuteQCandlestickLegendMarkerPrivateCall5 call = reinterpret_cast<CuteQCandlestickLegendMarkerPrivateCall5>(taken[5]);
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
      CuteQCandlestickLegendMarkerPrivateCall6 call = reinterpret_cast<CuteQCandlestickLegendMarkerPrivateCall6>(taken[6]);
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
      CuteQCandlestickLegendMarkerPrivateCall7 call = reinterpret_cast<CuteQCandlestickLegendMarkerPrivateCall7>(taken[7]);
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
      CuteQCandlestickLegendMarkerPrivateCall8 call = reinterpret_cast<CuteQCandlestickLegendMarkerPrivateCall8>(taken[8]);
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
      CuteQCandlestickLegendMarkerPrivateCall9 call = reinterpret_cast<CuteQCandlestickLegendMarkerPrivateCall9>(taken[9]);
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
    return cuteClassMeta ? cuteClassMeta : QCandlestickLegendMarkerPrivate::metaObject();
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
    return QCandlestickLegendMarkerPrivate::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QCandlestickLegendMarkerPrivate::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK31QCandlestickLegendMarkerPrivate10metaObjectEv(
    const QCandlestickLegendMarkerPrivate *self) {
  return self->metaObject();
}

//  void *QCandlestickLegendMarkerPrivate::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN31QCandlestickLegendMarkerPrivate11qt_metacastEPKc(
    QCandlestickLegendMarkerPrivate *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QCandlestickLegendMarkerPrivate::qt_metacall(QMetaObject::Call a0,
//      int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN31QCandlestickLegendMarkerPrivate11qt_metacallEN11QMetaObject4CallEiPPv(
    QCandlestickLegendMarkerPrivate *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QCandlestickLegendMarkerPrivate::tr(const char *s, const char *c,
//      int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN31QCandlestickLegendMarkerPrivate2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QCandlestickLegendMarkerPrivate::tr(s, c, n));
}

//  QCandlestickLegendMarkerPrivate::QCandlestickLegendMarkerPrivate(QCandles
//      tickLegendMarker *q, QCandlestickSeries *series, QLegend *legend)
extern "C" Q_DECL_EXPORT
QCandlestickLegendMarkerPrivate *ritual_ZN31QCandlestickLegendMarkerPrivateC1EP24QCandlestickLegendMarkerP18QCandlestickSeriesP7QLegend(
    QCandlestickLegendMarker *q,
    QCandlestickSeries *series,
    QLegend *legend) {
  return new CuteQCandlestickLegendMarkerPrivate(q, series, legend);
}

//  QCandlestickLegendMarkerPrivate::~QCandlestickLegendMarkerPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN31QCandlestickLegendMarkerPrivateD1Ev(
    QCandlestickLegendMarkerPrivate *self) {
  delete self;
}

//  QAbstractSeries *QCandlestickLegendMarkerPrivate::series()
extern "C" Q_DECL_EXPORT
QAbstractSeries *ritual_ZN31QCandlestickLegendMarkerPrivate6seriesEv(
    QCandlestickLegendMarkerPrivate *self) {
  return self->series();
}

//  QObject *QCandlestickLegendMarkerPrivate::relatedObject()
extern "C" Q_DECL_EXPORT
QObject *ritual_ZN31QCandlestickLegendMarkerPrivate13relatedObjectEv(
    QCandlestickLegendMarkerPrivate *self) {
  return self->relatedObject();
}

//  void QCandlestickLegendMarkerPrivate::updated()
extern "C" Q_DECL_EXPORT
void ritual_ZN31QCandlestickLegendMarkerPrivate7updatedEv(
    QCandlestickLegendMarkerPrivate *self) {
  self->updated();
}

//  QCandlestickLegendMarker *QCandlestickLegendMarkerPrivate::q_func()
extern "C" Q_DECL_EXPORT
QCandlestickLegendMarker *ritual_ZN31QCandlestickLegendMarkerPrivate6q_funcEv(
    QCandlestickLegendMarkerPrivate *self) {
  return self->q_func();
}

//  const QCandlestickLegendMarker *QCandlestickLegendMarkerPrivate::q_func()
//      const
extern "C" Q_DECL_EXPORT
const QCandlestickLegendMarker *ritual_ZNK31QCandlestickLegendMarkerPrivate6q_funcEv(
    const QCandlestickLegendMarkerPrivate *self) {
  return self->q_func();
}

//  a Python function taken by a CuteQCandlestickLegendMarkerPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QCandlestickLegendMarkerPrivate(
    QCandlestickLegendMarkerPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQCandlestickLegendMarkerPrivate *>(self)->take(key, call);
}

//  the method list moc wrote for QCandlestickLegendMarkerPrivate, for the
//      extra method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QCandlestickLegendMarkerPrivate() {
  return &QCandlestickLegendMarkerPrivate::staticMetaObject;
}

//  QAbstractSeries *QCandlestickLegendMarkerPrivate::series()
extern "C" Q_DECL_EXPORT
QAbstractSeries *ritual_own_ZN31QCandlestickLegendMarkerPrivate6seriesEv(
    QCandlestickLegendMarkerPrivate *self) {
  return self->QCandlestickLegendMarkerPrivate::series();
}

//  QObject *QCandlestickLegendMarkerPrivate::relatedObject()
extern "C" Q_DECL_EXPORT
QObject *ritual_own_ZN31QCandlestickLegendMarkerPrivate13relatedObjectEv(
    QCandlestickLegendMarkerPrivate *self) {
  return self->QCandlestickLegendMarkerPrivate::relatedObject();
}

//  void QCandlestickLegendMarkerPrivate::updated()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN31QCandlestickLegendMarkerPrivate7updatedEv(
    QCandlestickLegendMarkerPrivate *self) {
  self->QCandlestickLegendMarkerPrivate::updated();
}

#endif  // QT_CONFIG(charts_candlestick_chart)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(charts_candlestick_chart)

//  reads the data member QCandlestickLegendMarker *
//      QCandlestickLegendMarkerPrivate::q_ptr
extern "C" Q_DECL_EXPORT
QCandlestickLegendMarker *ritual_get_31QCandlestickLegendMarkerPrivate5q_ptr(
    QCandlestickLegendMarkerPrivate *self) {
  return self->q_ptr;
}

//  writes the data member QCandlestickLegendMarker *
//      QCandlestickLegendMarkerPrivate::q_ptr
extern "C" Q_DECL_EXPORT
void ritual_set_31QCandlestickLegendMarkerPrivate5q_ptr(
    QCandlestickLegendMarkerPrivate *self,
    QCandlestickLegendMarker *value) {
  self->q_ptr = value;
}

//  reads the data member QCandlestickSeries *
//      QCandlestickLegendMarkerPrivate::m_series
extern "C" Q_DECL_EXPORT
QCandlestickSeries *ritual_get_31QCandlestickLegendMarkerPrivate8m_series(
    QCandlestickLegendMarkerPrivate *self) {
  return self->m_series;
}

//  writes the data member QCandlestickSeries *
//      QCandlestickLegendMarkerPrivate::m_series
extern "C" Q_DECL_EXPORT
void ritual_set_31QCandlestickLegendMarkerPrivate8m_series(
    QCandlestickLegendMarkerPrivate *self,
    QCandlestickSeries *value) {
  self->m_series = value;
}

#endif  // QT_CONFIG(charts_candlestick_chart)
