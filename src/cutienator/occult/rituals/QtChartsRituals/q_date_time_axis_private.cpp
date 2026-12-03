//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/6.12.0/QtCharts/private/qdatetimeaxis_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCharts/qchartglobal.h>
#include <QtCharts/6.12.0/QtCharts/private/qchartglobal_p.h>
#if QT_CONFIG(charts_datetime_axis)
#include <QtCharts/6.12.0/QtCharts/private/qchartglobal_p.h>
#include <QtCharts/qdatetimeaxis.h>
#include <QtCharts/QtCharts>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCharts/6.12.0/QtCharts/private/qdatetimeaxis_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QDateTimeAxisPrivate that Python can take functions over in. Every QDateTimeAxisPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQDateTimeAxisPrivateCall0)(const void *, QGraphicsItem *, int *);
typedef void (*CuteQDateTimeAxisPrivateCall1)(const void *, AbstractDomain *, int *);
typedef void (*CuteQDateTimeAxisPrivateCall2)(const void *, const QVariant *, int *);
typedef void (*CuteQDateTimeAxisPrivateCall3)(const void *, const QVariant *, int *);
typedef void (*CuteQDateTimeAxisPrivateCall4)(const void *, const QVariant *, const QVariant *, int *);
typedef qreal (*CuteQDateTimeAxisPrivateCall5)(const void *, int *);
typedef qreal (*CuteQDateTimeAxisPrivateCall6)(const void *, int *);
typedef void (*CuteQDateTimeAxisPrivateCall7)(const void *, qreal, qreal, int *);
typedef void (*CuteQDateTimeAxisPrivateCall8)(const void *, ChartTheme *, bool, int *);
typedef void (*CuteQDateTimeAxisPrivateCall9)(const void *, int, int, QEasingCurve *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQDateTimeAxisPrivateCall10)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQDateTimeAxisPrivateCall11)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDateTimeAxisPrivateCall12)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDateTimeAxisPrivateCall13)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDateTimeAxisPrivateCall14)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDateTimeAxisPrivateCall15)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDateTimeAxisPrivateCall16)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQDateTimeAxisPrivate : public QDateTimeAxisPrivate {
public:
  using QDateTimeAxisPrivate::QDateTimeAxisPrivate;
  void *taken[17] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN20QAbstractAxisPrivate18initializeGraphicsEP13QGraphicsItem")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractAxisPrivate16initializeDomainEP14AbstractDomain")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractAxisPrivate6setMinERK8QVariant")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractAxisPrivate6setMaxERK8QVariant")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractAxisPrivate8setRangeERK8QVariantS2_")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractAxisPrivate3minEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractAxisPrivate3maxEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractAxisPrivate8setRangeEdd")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractAxisPrivate15initializeThemeEP10ChartThemeb")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractAxisPrivate20initializeAnimationsE6QFlagsIN6QChart15AnimationOptionEEiR12QEasingCurve")) {
      taken[9] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[11] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[12] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[13] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[14] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[15] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[16] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  void QDateTimeAxisPrivate::initializeGraphics(QGraphicsItem *parent)
  void initializeGraphics(QGraphicsItem *parent) override {
    if (taken[0]) {
      int handled = 0;
      CuteQDateTimeAxisPrivateCall0 call = reinterpret_cast<CuteQDateTimeAxisPrivateCall0>(taken[0]);
      call(this, parent, &handled);
      if (handled) return;
    }
    QDateTimeAxisPrivate::initializeGraphics(parent);
  }

  //  void QDateTimeAxisPrivate::initializeDomain(AbstractDomain *domain)
  void initializeDomain(AbstractDomain *domain) override {
    if (taken[1]) {
      int handled = 0;
      CuteQDateTimeAxisPrivateCall1 call = reinterpret_cast<CuteQDateTimeAxisPrivateCall1>(taken[1]);
      call(this, domain, &handled);
      if (handled) return;
    }
    QDateTimeAxisPrivate::initializeDomain(domain);
  }

  //  void QDateTimeAxisPrivate::setMin(const QVariant &min)
  void setMin(const QVariant &min) override {
    if (taken[2]) {
      int handled = 0;
      CuteQDateTimeAxisPrivateCall2 call = reinterpret_cast<CuteQDateTimeAxisPrivateCall2>(taken[2]);
      call(this, &min, &handled);
      if (handled) return;
    }
    QDateTimeAxisPrivate::setMin(min);
  }

  //  void QDateTimeAxisPrivate::setMax(const QVariant &max)
  void setMax(const QVariant &max) override {
    if (taken[3]) {
      int handled = 0;
      CuteQDateTimeAxisPrivateCall3 call = reinterpret_cast<CuteQDateTimeAxisPrivateCall3>(taken[3]);
      call(this, &max, &handled);
      if (handled) return;
    }
    QDateTimeAxisPrivate::setMax(max);
  }

  //  void QDateTimeAxisPrivate::setRange(const QVariant &min, const
  //      QVariant &max)
  void setRange(const QVariant &min, const QVariant &max) override {
    if (taken[4]) {
      int handled = 0;
      CuteQDateTimeAxisPrivateCall4 call = reinterpret_cast<CuteQDateTimeAxisPrivateCall4>(taken[4]);
      call(this, &min, &max, &handled);
      if (handled) return;
    }
    QDateTimeAxisPrivate::setRange(min, max);
  }

  //  qreal QDateTimeAxisPrivate::min()
  qreal min() override {
    if (taken[5]) {
      int handled = 0;
      CuteQDateTimeAxisPrivateCall5 call = reinterpret_cast<CuteQDateTimeAxisPrivateCall5>(taken[5]);
      qreal given = call(this, &handled);
      if (handled) return given;
    }
    return QDateTimeAxisPrivate::min();
  }

  //  qreal QDateTimeAxisPrivate::max()
  qreal max() override {
    if (taken[6]) {
      int handled = 0;
      CuteQDateTimeAxisPrivateCall6 call = reinterpret_cast<CuteQDateTimeAxisPrivateCall6>(taken[6]);
      qreal given = call(this, &handled);
      if (handled) return given;
    }
    return QDateTimeAxisPrivate::max();
  }

  //  void QDateTimeAxisPrivate::setRange(qreal min, qreal max)
  void setRange(qreal min, qreal max) override {
    if (taken[7]) {
      int handled = 0;
      CuteQDateTimeAxisPrivateCall7 call = reinterpret_cast<CuteQDateTimeAxisPrivateCall7>(taken[7]);
      call(this, min, max, &handled);
      if (handled) return;
    }
    QDateTimeAxisPrivate::setRange(min, max);
  }

  //  void QAbstractAxisPrivate::initializeTheme(ChartTheme *theme, bool
  //      forced)
  void initializeTheme(ChartTheme *theme, bool forced) override {
    if (taken[8]) {
      int handled = 0;
      CuteQDateTimeAxisPrivateCall8 call = reinterpret_cast<CuteQDateTimeAxisPrivateCall8>(taken[8]);
      call(this, theme, forced, &handled);
      if (handled) return;
    }
    QAbstractAxisPrivate::initializeTheme(theme, forced);
  }

  //  void
  //      QAbstractAxisPrivate::initializeAnimations(QChart::AnimationOptio
  //      ns options, int duration, QEasingCurve &curve)
  void initializeAnimations(
      QChart::AnimationOptions options,
      int duration,
      QEasingCurve &curve) override {
    if (taken[9]) {
      int handled = 0;
      CuteQDateTimeAxisPrivateCall9 call = reinterpret_cast<CuteQDateTimeAxisPrivateCall9>(taken[9]);
      call(this, static_cast<int>(options.toInt()), duration, &curve, &handled);
      if (handled) return;
    }
    QAbstractAxisPrivate::initializeAnimations(options, duration, curve);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[10]) {
      int handled = 0;
      CuteQDateTimeAxisPrivateCall10 call = reinterpret_cast<CuteQDateTimeAxisPrivateCall10>(taken[10]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[11]) {
      int handled = 0;
      CuteQDateTimeAxisPrivateCall11 call = reinterpret_cast<CuteQDateTimeAxisPrivateCall11>(taken[11]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[12]) {
      int handled = 0;
      CuteQDateTimeAxisPrivateCall12 call = reinterpret_cast<CuteQDateTimeAxisPrivateCall12>(taken[12]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[13]) {
      int handled = 0;
      CuteQDateTimeAxisPrivateCall13 call = reinterpret_cast<CuteQDateTimeAxisPrivateCall13>(taken[13]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[14]) {
      int handled = 0;
      CuteQDateTimeAxisPrivateCall14 call = reinterpret_cast<CuteQDateTimeAxisPrivateCall14>(taken[14]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[15]) {
      int handled = 0;
      CuteQDateTimeAxisPrivateCall15 call = reinterpret_cast<CuteQDateTimeAxisPrivateCall15>(taken[15]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[16]) {
      int handled = 0;
      CuteQDateTimeAxisPrivateCall16 call = reinterpret_cast<CuteQDateTimeAxisPrivateCall16>(taken[16]);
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
    return cuteClassMeta ? cuteClassMeta : QDateTimeAxisPrivate::metaObject();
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
    return QDateTimeAxisPrivate::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QDateTimeAxisPrivate::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK20QDateTimeAxisPrivate10metaObjectEv(
    const QDateTimeAxisPrivate *self) {
  return self->metaObject();
}

//  void *QDateTimeAxisPrivate::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN20QDateTimeAxisPrivate11qt_metacastEPKc(
    QDateTimeAxisPrivate *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QDateTimeAxisPrivate::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN20QDateTimeAxisPrivate11qt_metacallEN11QMetaObject4CallEiPPv(
    QDateTimeAxisPrivate *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QDateTimeAxisPrivate::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN20QDateTimeAxisPrivate2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QDateTimeAxisPrivate::tr(s, c, n));
}

//  QDateTimeAxisPrivate::QDateTimeAxisPrivate(QDateTimeAxis *q)
extern "C" Q_DECL_EXPORT
QDateTimeAxisPrivate *ritual_ZN20QDateTimeAxisPrivateC1EP13QDateTimeAxis(
    QDateTimeAxis *q) {
  return new CuteQDateTimeAxisPrivate(q);
}

//  QDateTimeAxisPrivate::~QDateTimeAxisPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QDateTimeAxisPrivateD1Ev(QDateTimeAxisPrivate *self) {
  delete self;
}

//  void QDateTimeAxisPrivate::initializeGraphics(QGraphicsItem *parent)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QDateTimeAxisPrivate18initializeGraphicsEP13QGraphicsItem(
    QDateTimeAxisPrivate *self,
    QGraphicsItem *parent) {
  self->initializeGraphics(parent);
}

//  void QDateTimeAxisPrivate::initializeDomain(AbstractDomain *domain)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QDateTimeAxisPrivate16initializeDomainEP14AbstractDomain(
    QDateTimeAxisPrivate *self,
    AbstractDomain *domain) {
  self->initializeDomain(domain);
}

//  void QDateTimeAxisPrivate::setMin(const QVariant &min)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QDateTimeAxisPrivate6setMinERK8QVariant(
    QDateTimeAxisPrivate *self,
    const QVariant *min) {
  self->setMin(*min);
}

//  void QDateTimeAxisPrivate::setMax(const QVariant &max)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QDateTimeAxisPrivate6setMaxERK8QVariant(
    QDateTimeAxisPrivate *self,
    const QVariant *max) {
  self->setMax(*max);
}

//  void QDateTimeAxisPrivate::setRange(const QVariant &min, const QVariant
//      &max)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QDateTimeAxisPrivate8setRangeERK8QVariantS2_(
    QDateTimeAxisPrivate *self,
    const QVariant *min,
    const QVariant *max) {
  self->setRange(*min, *max);
}

//  qreal QDateTimeAxisPrivate::min()
extern "C" Q_DECL_EXPORT
qreal ritual_ZN20QDateTimeAxisPrivate3minEv(QDateTimeAxisPrivate *self) {
  return self->min();
}

//  qreal QDateTimeAxisPrivate::max()
extern "C" Q_DECL_EXPORT
qreal ritual_ZN20QDateTimeAxisPrivate3maxEv(QDateTimeAxisPrivate *self) {
  return self->max();
}

//  void QDateTimeAxisPrivate::setRange(qreal min, qreal max)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QDateTimeAxisPrivate8setRangeEdd(
    QDateTimeAxisPrivate *self,
    qreal min,
    qreal max) {
  self->setRange(min, max);
}

//  QDateTimeAxis *QDateTimeAxisPrivate::q_func()
extern "C" Q_DECL_EXPORT
QDateTimeAxis *ritual_ZN20QDateTimeAxisPrivate6q_funcEv(
    QDateTimeAxisPrivate *self) {
  return self->q_func();
}

//  const QDateTimeAxis *QDateTimeAxisPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QDateTimeAxis *ritual_ZNK20QDateTimeAxisPrivate6q_funcEv(
    const QDateTimeAxisPrivate *self) {
  return self->q_func();
}

//  a Python function taken by a CuteQDateTimeAxisPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QDateTimeAxisPrivate(
    QDateTimeAxisPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQDateTimeAxisPrivate *>(self)->take(key, call);
}

//  the method list moc wrote for QDateTimeAxisPrivate, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QDateTimeAxisPrivate() {
  return &QDateTimeAxisPrivate::staticMetaObject;
}

//  void QDateTimeAxisPrivate::initializeGraphics(QGraphicsItem *parent)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20QDateTimeAxisPrivate18initializeGraphicsEP13QGraphicsItem(
    QDateTimeAxisPrivate *self,
    QGraphicsItem *parent) {
  self->QDateTimeAxisPrivate::initializeGraphics(parent);
}

//  void QDateTimeAxisPrivate::initializeDomain(AbstractDomain *domain)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20QDateTimeAxisPrivate16initializeDomainEP14AbstractDomain(
    QDateTimeAxisPrivate *self,
    AbstractDomain *domain) {
  self->QDateTimeAxisPrivate::initializeDomain(domain);
}

//  void QDateTimeAxisPrivate::setMin(const QVariant &min)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20QDateTimeAxisPrivate6setMinERK8QVariant(
    QDateTimeAxisPrivate *self,
    const QVariant *min) {
  self->QDateTimeAxisPrivate::setMin(*min);
}

//  void QDateTimeAxisPrivate::setMax(const QVariant &max)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20QDateTimeAxisPrivate6setMaxERK8QVariant(
    QDateTimeAxisPrivate *self,
    const QVariant *max) {
  self->QDateTimeAxisPrivate::setMax(*max);
}

//  void QDateTimeAxisPrivate::setRange(const QVariant &min, const QVariant
//      &max)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20QDateTimeAxisPrivate8setRangeERK8QVariantS2_(
    QDateTimeAxisPrivate *self,
    const QVariant *min,
    const QVariant *max) {
  self->QDateTimeAxisPrivate::setRange(*min, *max);
}

//  qreal QDateTimeAxisPrivate::min()
extern "C" Q_DECL_EXPORT
qreal ritual_own_ZN20QDateTimeAxisPrivate3minEv(QDateTimeAxisPrivate *self) {
  return self->QDateTimeAxisPrivate::min();
}

//  qreal QDateTimeAxisPrivate::max()
extern "C" Q_DECL_EXPORT
qreal ritual_own_ZN20QDateTimeAxisPrivate3maxEv(QDateTimeAxisPrivate *self) {
  return self->QDateTimeAxisPrivate::max();
}

//  void QDateTimeAxisPrivate::setRange(qreal min, qreal max)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20QDateTimeAxisPrivate8setRangeEdd(
    QDateTimeAxisPrivate *self,
    qreal min,
    qreal max) {
  self->QDateTimeAxisPrivate::setRange(min, max);
}

#endif  // QT_CONFIG(charts_datetime_axis)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(charts_datetime_axis)

//  reads the data member qreal QDateTimeAxisPrivate::m_min
extern "C" Q_DECL_EXPORT
qreal ritual_get_20QDateTimeAxisPrivate5m_min(QDateTimeAxisPrivate *self) {
  return self->m_min;
}

//  writes the data member qreal QDateTimeAxisPrivate::m_min
extern "C" Q_DECL_EXPORT
void ritual_set_20QDateTimeAxisPrivate5m_min(
    QDateTimeAxisPrivate *self,
    qreal value) {
  self->m_min = value;
}

//  reads the data member qreal QDateTimeAxisPrivate::m_max
extern "C" Q_DECL_EXPORT
qreal ritual_get_20QDateTimeAxisPrivate5m_max(QDateTimeAxisPrivate *self) {
  return self->m_max;
}

//  writes the data member qreal QDateTimeAxisPrivate::m_max
extern "C" Q_DECL_EXPORT
void ritual_set_20QDateTimeAxisPrivate5m_max(
    QDateTimeAxisPrivate *self,
    qreal value) {
  self->m_max = value;
}

//  reads the data member int QDateTimeAxisPrivate::m_tickCount
extern "C" Q_DECL_EXPORT
int ritual_get_20QDateTimeAxisPrivate11m_tickCount(
    QDateTimeAxisPrivate *self) {
  return self->m_tickCount;
}

//  writes the data member int QDateTimeAxisPrivate::m_tickCount
extern "C" Q_DECL_EXPORT
void ritual_set_20QDateTimeAxisPrivate11m_tickCount(
    QDateTimeAxisPrivate *self,
    int value) {
  self->m_tickCount = value;
}

//  reads the data member QString QDateTimeAxisPrivate::m_format
extern "C" Q_DECL_EXPORT
QString *ritual_get_20QDateTimeAxisPrivate8m_format(
    QDateTimeAxisPrivate *self) {
  return new QString(self->m_format);
}

//  writes the data member QString QDateTimeAxisPrivate::m_format
extern "C" Q_DECL_EXPORT
void ritual_set_20QDateTimeAxisPrivate8m_format(
    QDateTimeAxisPrivate *self,
    const QString *value) {
  self->m_format = *value;
}

#endif  // QT_CONFIG(charts_datetime_axis)
