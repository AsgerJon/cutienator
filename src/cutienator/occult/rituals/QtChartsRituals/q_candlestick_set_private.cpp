//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/6.12.0/QtCharts/private/qcandlestickset_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCharts/qchartglobal.h>
#include <QtCharts/6.12.0/QtCharts/private/qchartglobal_p.h>
#if QT_CONFIG(charts_candlestick_chart)
#include <QtCharts/6.12.0/QtCharts/private/qchartglobal_p.h>
#if QT_CONFIG(charts_candlestick_chart)
#include <QtCharts/qcandlestickset.h>
#endif
#include <QtCharts/QtCharts>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCharts/6.12.0/QtCharts/private/qcandlestickset_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QCandlestickSetPrivate that Python can take functions over in. Every QCandlestickSetPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQCandlestickSetPrivateCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQCandlestickSetPrivateCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQCandlestickSetPrivateCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQCandlestickSetPrivateCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQCandlestickSetPrivateCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQCandlestickSetPrivateCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQCandlestickSetPrivateCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQCandlestickSetPrivate : public QCandlestickSetPrivate {
public:
  using QCandlestickSetPrivate::QCandlestickSetPrivate;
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
      CuteQCandlestickSetPrivateCall0 call = reinterpret_cast<CuteQCandlestickSetPrivateCall0>(taken[0]);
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
      CuteQCandlestickSetPrivateCall1 call = reinterpret_cast<CuteQCandlestickSetPrivateCall1>(taken[1]);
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
      CuteQCandlestickSetPrivateCall2 call = reinterpret_cast<CuteQCandlestickSetPrivateCall2>(taken[2]);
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
      CuteQCandlestickSetPrivateCall3 call = reinterpret_cast<CuteQCandlestickSetPrivateCall3>(taken[3]);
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
      CuteQCandlestickSetPrivateCall4 call = reinterpret_cast<CuteQCandlestickSetPrivateCall4>(taken[4]);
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
      CuteQCandlestickSetPrivateCall5 call = reinterpret_cast<CuteQCandlestickSetPrivateCall5>(taken[5]);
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
      CuteQCandlestickSetPrivateCall6 call = reinterpret_cast<CuteQCandlestickSetPrivateCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QCandlestickSetPrivate::metaObject();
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
    return QCandlestickSetPrivate::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QCandlestickSetPrivate::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK22QCandlestickSetPrivate10metaObjectEv(
    const QCandlestickSetPrivate *self) {
  return self->metaObject();
}

//  void *QCandlestickSetPrivate::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN22QCandlestickSetPrivate11qt_metacastEPKc(
    QCandlestickSetPrivate *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QCandlestickSetPrivate::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN22QCandlestickSetPrivate11qt_metacallEN11QMetaObject4CallEiPPv(
    QCandlestickSetPrivate *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QCandlestickSetPrivate::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN22QCandlestickSetPrivate2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QCandlestickSetPrivate::tr(s, c, n));
}

//  QCandlestickSetPrivate::QCandlestickSetPrivate(qreal timestamp,
//      QCandlestickSet *parent)
extern "C" Q_DECL_EXPORT
QCandlestickSetPrivate *ritual_ZN22QCandlestickSetPrivateC1EdP15QCandlestickSet(
    qreal timestamp,
    QCandlestickSet *parent) {
  return new CuteQCandlestickSetPrivate(timestamp, parent);
}

//  QCandlestickSetPrivate::~QCandlestickSetPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QCandlestickSetPrivateD1Ev(QCandlestickSetPrivate *self) {
  delete self;
}

//  bool QCandlestickSetPrivate::setTimestamp(qreal timestamp)
extern "C" Q_DECL_EXPORT
bool ritual_ZN22QCandlestickSetPrivate12setTimestampEd(
    QCandlestickSetPrivate *self,
    qreal timestamp) {
  return self->setTimestamp(timestamp);
}

//  void QCandlestickSetPrivate::updatedLayout()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QCandlestickSetPrivate13updatedLayoutEv(
    QCandlestickSetPrivate *self) {
  self->updatedLayout();
}

//  void QCandlestickSetPrivate::updatedCandlestick()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QCandlestickSetPrivate18updatedCandlestickEv(
    QCandlestickSetPrivate *self) {
  self->updatedCandlestick();
}

//  QCandlestickSet *QCandlestickSetPrivate::q_func()
extern "C" Q_DECL_EXPORT
QCandlestickSet *ritual_ZN22QCandlestickSetPrivate6q_funcEv(
    QCandlestickSetPrivate *self) {
  return self->q_func();
}

//  const QCandlestickSet *QCandlestickSetPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QCandlestickSet *ritual_ZNK22QCandlestickSetPrivate6q_funcEv(
    const QCandlestickSetPrivate *self) {
  return self->q_func();
}

//  a Python function taken by a CuteQCandlestickSetPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QCandlestickSetPrivate(
    QCandlestickSetPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQCandlestickSetPrivate *>(self)->take(key, call);
}

//  the method list moc wrote for QCandlestickSetPrivate, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QCandlestickSetPrivate() {
  return &QCandlestickSetPrivate::staticMetaObject;
}

#endif  // QT_CONFIG(charts_candlestick_chart)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(charts_candlestick_chart)
#include <QtGui/qbrush.h>
#include <QtGui/qpen.h>

//  reads the data member QCandlestickSet * QCandlestickSetPrivate::q_ptr
extern "C" Q_DECL_EXPORT
QCandlestickSet *ritual_get_22QCandlestickSetPrivate5q_ptr(
    QCandlestickSetPrivate *self) {
  return self->q_ptr;
}

//  writes the data member QCandlestickSet * QCandlestickSetPrivate::q_ptr
extern "C" Q_DECL_EXPORT
void ritual_set_22QCandlestickSetPrivate5q_ptr(
    QCandlestickSetPrivate *self,
    QCandlestickSet *value) {
  self->q_ptr = value;
}

//  reads the data member qreal QCandlestickSetPrivate::m_timestamp
extern "C" Q_DECL_EXPORT
qreal ritual_get_22QCandlestickSetPrivate11m_timestamp(
    QCandlestickSetPrivate *self) {
  return self->m_timestamp;
}

//  writes the data member qreal QCandlestickSetPrivate::m_timestamp
extern "C" Q_DECL_EXPORT
void ritual_set_22QCandlestickSetPrivate11m_timestamp(
    QCandlestickSetPrivate *self,
    qreal value) {
  self->m_timestamp = value;
}

//  reads the data member qreal QCandlestickSetPrivate::m_open
extern "C" Q_DECL_EXPORT
qreal ritual_get_22QCandlestickSetPrivate6m_open(
    QCandlestickSetPrivate *self) {
  return self->m_open;
}

//  writes the data member qreal QCandlestickSetPrivate::m_open
extern "C" Q_DECL_EXPORT
void ritual_set_22QCandlestickSetPrivate6m_open(
    QCandlestickSetPrivate *self,
    qreal value) {
  self->m_open = value;
}

//  reads the data member qreal QCandlestickSetPrivate::m_high
extern "C" Q_DECL_EXPORT
qreal ritual_get_22QCandlestickSetPrivate6m_high(
    QCandlestickSetPrivate *self) {
  return self->m_high;
}

//  writes the data member qreal QCandlestickSetPrivate::m_high
extern "C" Q_DECL_EXPORT
void ritual_set_22QCandlestickSetPrivate6m_high(
    QCandlestickSetPrivate *self,
    qreal value) {
  self->m_high = value;
}

//  reads the data member qreal QCandlestickSetPrivate::m_low
extern "C" Q_DECL_EXPORT
qreal ritual_get_22QCandlestickSetPrivate5m_low(
    QCandlestickSetPrivate *self) {
  return self->m_low;
}

//  writes the data member qreal QCandlestickSetPrivate::m_low
extern "C" Q_DECL_EXPORT
void ritual_set_22QCandlestickSetPrivate5m_low(
    QCandlestickSetPrivate *self,
    qreal value) {
  self->m_low = value;
}

//  reads the data member qreal QCandlestickSetPrivate::m_close
extern "C" Q_DECL_EXPORT
qreal ritual_get_22QCandlestickSetPrivate7m_close(
    QCandlestickSetPrivate *self) {
  return self->m_close;
}

//  writes the data member qreal QCandlestickSetPrivate::m_close
extern "C" Q_DECL_EXPORT
void ritual_set_22QCandlestickSetPrivate7m_close(
    QCandlestickSetPrivate *self,
    qreal value) {
  self->m_close = value;
}

//  reads the data member QBrush QCandlestickSetPrivate::m_brush
extern "C" Q_DECL_EXPORT
QBrush *ritual_get_22QCandlestickSetPrivate7m_brush(
    QCandlestickSetPrivate *self) {
  return &self->m_brush;
}

//  writes the data member QBrush QCandlestickSetPrivate::m_brush
extern "C" Q_DECL_EXPORT
void ritual_set_22QCandlestickSetPrivate7m_brush(
    QCandlestickSetPrivate *self,
    const QBrush *value) {
  self->m_brush = *value;
}

//  reads the data member QPen QCandlestickSetPrivate::m_pen
extern "C" Q_DECL_EXPORT
QPen *ritual_get_22QCandlestickSetPrivate5m_pen(
    QCandlestickSetPrivate *self) {
  return &self->m_pen;
}

//  writes the data member QPen QCandlestickSetPrivate::m_pen
extern "C" Q_DECL_EXPORT
void ritual_set_22QCandlestickSetPrivate5m_pen(
    QCandlestickSetPrivate *self,
    const QPen *value) {
  self->m_pen = *value;
}

//  reads the data member QCandlestickSeriesPrivate *
//      QCandlestickSetPrivate::m_series
extern "C" Q_DECL_EXPORT
QCandlestickSeriesPrivate *ritual_get_22QCandlestickSetPrivate8m_series(
    QCandlestickSetPrivate *self) {
  return self->m_series;
}

//  writes the data member QCandlestickSeriesPrivate *
//      QCandlestickSetPrivate::m_series
extern "C" Q_DECL_EXPORT
void ritual_set_22QCandlestickSetPrivate8m_series(
    QCandlestickSetPrivate *self,
    QCandlestickSeriesPrivate *value) {
  self->m_series = value;
}

#endif  // QT_CONFIG(charts_candlestick_chart)
