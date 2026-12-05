//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/6.12.0/QtCharts/private/candlestickanimation_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCharts/qchartglobal.h>
#include <QtCharts/6.12.0/QtCharts/private/qchartglobal_p.h>
#if QT_CONFIG(charts_candlestick_chart)
#include <QtCharts/6.12.0/QtCharts/private/qchartglobal_p.h>
#include <QtCharts/QtCharts>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCharts/6.12.0/QtCharts/private/candlestickanimation_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A CandlestickAnimation that Python can take functions over in. Every CandlestickAnimation
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteCandlestickAnimationCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteCandlestickAnimationCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteCandlestickAnimationCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteCandlestickAnimationCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteCandlestickAnimationCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteCandlestickAnimationCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteCandlestickAnimationCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteCandlestickAnimation : public CandlestickAnimation {
public:
  using CandlestickAnimation::CandlestickAnimation;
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
      CuteCandlestickAnimationCall0 call = reinterpret_cast<CuteCandlestickAnimationCall0>(taken[0]);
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
      CuteCandlestickAnimationCall1 call = reinterpret_cast<CuteCandlestickAnimationCall1>(taken[1]);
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
      CuteCandlestickAnimationCall2 call = reinterpret_cast<CuteCandlestickAnimationCall2>(taken[2]);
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
      CuteCandlestickAnimationCall3 call = reinterpret_cast<CuteCandlestickAnimationCall3>(taken[3]);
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
      CuteCandlestickAnimationCall4 call = reinterpret_cast<CuteCandlestickAnimationCall4>(taken[4]);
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
      CuteCandlestickAnimationCall5 call = reinterpret_cast<CuteCandlestickAnimationCall5>(taken[5]);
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
      CuteCandlestickAnimationCall6 call = reinterpret_cast<CuteCandlestickAnimationCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : CandlestickAnimation::metaObject();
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
    return CandlestickAnimation::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *CandlestickAnimation::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK20CandlestickAnimation10metaObjectEv(
    const CandlestickAnimation *self) {
  return self->metaObject();
}

//  void *CandlestickAnimation::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN20CandlestickAnimation11qt_metacastEPKc(
    CandlestickAnimation *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int CandlestickAnimation::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN20CandlestickAnimation11qt_metacallEN11QMetaObject4CallEiPPv(
    CandlestickAnimation *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString CandlestickAnimation::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN20CandlestickAnimation2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(CandlestickAnimation::tr(s, c, n));
}

//  CandlestickAnimation::CandlestickAnimation(CandlestickChartItem *item,
//      int duration, QEasingCurve &curve)
extern "C" Q_DECL_EXPORT
CandlestickAnimation *ritual_ZN20CandlestickAnimationC1EP20CandlestickChartItemiR12QEasingCurve(
    CandlestickChartItem *item,
    int duration,
    QEasingCurve *curve) {
  return new CuteCandlestickAnimation(item, duration, *curve);
}

//  CandlestickAnimation::~CandlestickAnimation()
extern "C" Q_DECL_EXPORT
void ritual_ZN20CandlestickAnimationD1Ev(CandlestickAnimation *self) {
  delete self;
}

//  void CandlestickAnimation::addCandlestick(Candlestick *candlestick)
extern "C" Q_DECL_EXPORT
void ritual_ZN20CandlestickAnimation14addCandlestickEP11Candlestick(
    CandlestickAnimation *self,
    Candlestick *candlestick) {
  self->addCandlestick(candlestick);
}

//  ChartAnimation *CandlestickAnimation::candlestickAnimation(Candlestick
//      *candlestick)
extern "C" Q_DECL_EXPORT
ChartAnimation *ritual_ZN20CandlestickAnimation20candlestickAnimationEP11Candlestick(
    CandlestickAnimation *self,
    Candlestick *candlestick) {
  return self->candlestickAnimation(candlestick);
}

//  ChartAnimation
//      *CandlestickAnimation::candlestickChangeAnimation(Candlestick
//      *candlestick)
extern "C" Q_DECL_EXPORT
ChartAnimation *ritual_ZN20CandlestickAnimation26candlestickChangeAnimationEP11Candlestick(
    CandlestickAnimation *self,
    Candlestick *candlestick) {
  return self->candlestickChangeAnimation(candlestick);
}

//  void CandlestickAnimation::setAnimationStart(Candlestick *candlestick)
extern "C" Q_DECL_EXPORT
void ritual_ZN20CandlestickAnimation17setAnimationStartEP11Candlestick(
    CandlestickAnimation *self,
    Candlestick *candlestick) {
  self->setAnimationStart(candlestick);
}

//  void CandlestickAnimation::stopAll()
extern "C" Q_DECL_EXPORT
void ritual_ZN20CandlestickAnimation7stopAllEv(CandlestickAnimation *self) {
  self->stopAll();
}

//  void CandlestickAnimation::removeCandlestickAnimation(Candlestick
//      *candlestick)
extern "C" Q_DECL_EXPORT
void ritual_ZN20CandlestickAnimation26removeCandlestickAnimationEP11Candlestick(
    CandlestickAnimation *self,
    Candlestick *candlestick) {
  self->removeCandlestickAnimation(candlestick);
}

//  a Python function taken by a CuteCandlestickAnimation, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_CandlestickAnimation(
    CandlestickAnimation *self,
    const char *key,
    void *call) {
  return static_cast<CuteCandlestickAnimation *>(self)->take(key, call);
}

//  the method list moc wrote for CandlestickAnimation, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_CandlestickAnimation() {
  return &CandlestickAnimation::staticMetaObject;
}

#endif  // QT_CONFIG(charts_candlestick_chart)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(charts_candlestick_chart)
#include <QtCore/qeasingcurve.h>

//  reads the data member CandlestickChartItem * CandlestickAnimation::m_item
extern "C" Q_DECL_EXPORT
CandlestickChartItem *ritual_get_20CandlestickAnimation6m_item(
    CandlestickAnimation *self) {
  return self->m_item;
}

//  writes the data member CandlestickChartItem *
//      CandlestickAnimation::m_item
extern "C" Q_DECL_EXPORT
void ritual_set_20CandlestickAnimation6m_item(
    CandlestickAnimation *self,
    CandlestickChartItem *value) {
  self->m_item = value;
}

//  reads the data member int CandlestickAnimation::m_animationDuration
extern "C" Q_DECL_EXPORT
int ritual_get_20CandlestickAnimation19m_animationDuration(
    CandlestickAnimation *self) {
  return self->m_animationDuration;
}

//  writes the data member int CandlestickAnimation::m_animationDuration
extern "C" Q_DECL_EXPORT
void ritual_set_20CandlestickAnimation19m_animationDuration(
    CandlestickAnimation *self,
    int value) {
  self->m_animationDuration = value;
}

//  reads the data member QEasingCurve CandlestickAnimation::m_animationCurve
extern "C" Q_DECL_EXPORT
QEasingCurve *ritual_get_20CandlestickAnimation16m_animationCurve(
    CandlestickAnimation *self) {
  return &self->m_animationCurve;
}

//  writes the data member QEasingCurve
//      CandlestickAnimation::m_animationCurve
extern "C" Q_DECL_EXPORT
void ritual_set_20CandlestickAnimation16m_animationCurve(
    CandlestickAnimation *self,
    const QEasingCurve *value) {
  self->m_animationCurve = *value;
}

#endif  // QT_CONFIG(charts_candlestick_chart)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

#if QT_CONFIG(charts_candlestick_chart)

//  reads the data member QHash<Candlestick *, CandlestickBodyWicksAnimation
//      *> CandlestickAnimation::m_animations
extern "C" Q_DECL_EXPORT
QHash<Candlestick *, CandlestickBodyWicksAnimation *> *ritual_get_20CandlestickAnimation12m_animations(
    CandlestickAnimation *self) {
  return &self->m_animations;
}

//  writes the data member QHash<Candlestick *, CandlestickBodyWicksAnimation
//      *> CandlestickAnimation::m_animations
extern "C" Q_DECL_EXPORT
void ritual_set_20CandlestickAnimation12m_animations(
    CandlestickAnimation *self,
    const QHash<Candlestick *, CandlestickBodyWicksAnimation *> *value) {
  self->m_animations = *value;
}

#endif  // QT_CONFIG(charts_candlestick_chart)
