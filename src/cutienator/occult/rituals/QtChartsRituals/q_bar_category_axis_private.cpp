//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/6.12.0/QtCharts/private/qbarcategoryaxis_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCharts/6.12.0/QtCharts/private/qchartglobal_p.h>
#include <QtCharts/qbarcategoryaxis.h>
#include <QtCharts/QtCharts>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCharts/6.12.0/QtCharts/private/qbarcategoryaxis_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QBarCategoryAxisPrivate that Python can take functions over in. Every QBarCategoryAxisPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQBarCategoryAxisPrivateCall0)(const void *, QGraphicsItem *, int *);
typedef void (*CuteQBarCategoryAxisPrivateCall1)(const void *, AbstractDomain *, int *);
typedef void (*CuteQBarCategoryAxisPrivateCall2)(const void *, const QVariant *, const QVariant *, int *);
typedef void (*CuteQBarCategoryAxisPrivateCall3)(const void *, const QVariant *, int *);
typedef void (*CuteQBarCategoryAxisPrivateCall4)(const void *, const QVariant *, int *);
typedef qreal (*CuteQBarCategoryAxisPrivateCall5)(const void *, int *);
typedef qreal (*CuteQBarCategoryAxisPrivateCall6)(const void *, int *);
typedef void (*CuteQBarCategoryAxisPrivateCall7)(const void *, qreal, qreal, int *);
typedef void (*CuteQBarCategoryAxisPrivateCall8)(const void *, ChartTheme *, bool, int *);
typedef void (*CuteQBarCategoryAxisPrivateCall9)(const void *, int, int, QEasingCurve *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQBarCategoryAxisPrivateCall10)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQBarCategoryAxisPrivateCall11)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBarCategoryAxisPrivateCall12)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBarCategoryAxisPrivateCall13)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBarCategoryAxisPrivateCall14)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBarCategoryAxisPrivateCall15)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBarCategoryAxisPrivateCall16)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQBarCategoryAxisPrivate : public QBarCategoryAxisPrivate {
public:
  using QBarCategoryAxisPrivate::QBarCategoryAxisPrivate;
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
    if (!std::strcmp(key, "_ZN20QAbstractAxisPrivate8setRangeERK8QVariantS2_")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractAxisPrivate6setMinERK8QVariant")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractAxisPrivate6setMaxERK8QVariant")) {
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

  //  void QBarCategoryAxisPrivate::initializeGraphics(QGraphicsItem
  //      *parent)
  void initializeGraphics(QGraphicsItem *parent) override {
    if (taken[0]) {
      int handled = 0;
      CuteQBarCategoryAxisPrivateCall0 call = reinterpret_cast<CuteQBarCategoryAxisPrivateCall0>(taken[0]);
      call(this, parent, &handled);
      if (handled) return;
    }
    QBarCategoryAxisPrivate::initializeGraphics(parent);
  }

  //  void QBarCategoryAxisPrivate::initializeDomain(AbstractDomain
  //      *domain)
  void initializeDomain(AbstractDomain *domain) override {
    if (taken[1]) {
      int handled = 0;
      CuteQBarCategoryAxisPrivateCall1 call = reinterpret_cast<CuteQBarCategoryAxisPrivateCall1>(taken[1]);
      call(this, domain, &handled);
      if (handled) return;
    }
    QBarCategoryAxisPrivate::initializeDomain(domain);
  }

  //  void QBarCategoryAxisPrivate::setRange(const QVariant &min, const
  //      QVariant &max)
  void setRange(const QVariant &min, const QVariant &max) override {
    if (taken[2]) {
      int handled = 0;
      CuteQBarCategoryAxisPrivateCall2 call = reinterpret_cast<CuteQBarCategoryAxisPrivateCall2>(taken[2]);
      call(this, &min, &max, &handled);
      if (handled) return;
    }
    QBarCategoryAxisPrivate::setRange(min, max);
  }

  //  void QBarCategoryAxisPrivate::setMin(const QVariant &min)
  void setMin(const QVariant &min) override {
    if (taken[3]) {
      int handled = 0;
      CuteQBarCategoryAxisPrivateCall3 call = reinterpret_cast<CuteQBarCategoryAxisPrivateCall3>(taken[3]);
      call(this, &min, &handled);
      if (handled) return;
    }
    QBarCategoryAxisPrivate::setMin(min);
  }

  //  void QBarCategoryAxisPrivate::setMax(const QVariant &max)
  void setMax(const QVariant &max) override {
    if (taken[4]) {
      int handled = 0;
      CuteQBarCategoryAxisPrivateCall4 call = reinterpret_cast<CuteQBarCategoryAxisPrivateCall4>(taken[4]);
      call(this, &max, &handled);
      if (handled) return;
    }
    QBarCategoryAxisPrivate::setMax(max);
  }

  //  qreal QBarCategoryAxisPrivate::min()
  qreal min() override {
    if (taken[5]) {
      int handled = 0;
      CuteQBarCategoryAxisPrivateCall5 call = reinterpret_cast<CuteQBarCategoryAxisPrivateCall5>(taken[5]);
      qreal given = call(this, &handled);
      if (handled) return given;
    }
    return QBarCategoryAxisPrivate::min();
  }

  //  qreal QBarCategoryAxisPrivate::max()
  qreal max() override {
    if (taken[6]) {
      int handled = 0;
      CuteQBarCategoryAxisPrivateCall6 call = reinterpret_cast<CuteQBarCategoryAxisPrivateCall6>(taken[6]);
      qreal given = call(this, &handled);
      if (handled) return given;
    }
    return QBarCategoryAxisPrivate::max();
  }

  //  void QBarCategoryAxisPrivate::setRange(qreal min, qreal max)
  void setRange(qreal min, qreal max) override {
    if (taken[7]) {
      int handled = 0;
      CuteQBarCategoryAxisPrivateCall7 call = reinterpret_cast<CuteQBarCategoryAxisPrivateCall7>(taken[7]);
      call(this, min, max, &handled);
      if (handled) return;
    }
    QBarCategoryAxisPrivate::setRange(min, max);
  }

  //  void QAbstractAxisPrivate::initializeTheme(ChartTheme *theme, bool
  //      forced)
  void initializeTheme(ChartTheme *theme, bool forced) override {
    if (taken[8]) {
      int handled = 0;
      CuteQBarCategoryAxisPrivateCall8 call = reinterpret_cast<CuteQBarCategoryAxisPrivateCall8>(taken[8]);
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
      CuteQBarCategoryAxisPrivateCall9 call = reinterpret_cast<CuteQBarCategoryAxisPrivateCall9>(taken[9]);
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
      CuteQBarCategoryAxisPrivateCall10 call = reinterpret_cast<CuteQBarCategoryAxisPrivateCall10>(taken[10]);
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
      CuteQBarCategoryAxisPrivateCall11 call = reinterpret_cast<CuteQBarCategoryAxisPrivateCall11>(taken[11]);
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
      CuteQBarCategoryAxisPrivateCall12 call = reinterpret_cast<CuteQBarCategoryAxisPrivateCall12>(taken[12]);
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
      CuteQBarCategoryAxisPrivateCall13 call = reinterpret_cast<CuteQBarCategoryAxisPrivateCall13>(taken[13]);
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
      CuteQBarCategoryAxisPrivateCall14 call = reinterpret_cast<CuteQBarCategoryAxisPrivateCall14>(taken[14]);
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
      CuteQBarCategoryAxisPrivateCall15 call = reinterpret_cast<CuteQBarCategoryAxisPrivateCall15>(taken[15]);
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
      CuteQBarCategoryAxisPrivateCall16 call = reinterpret_cast<CuteQBarCategoryAxisPrivateCall16>(taken[16]);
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
    return cuteClassMeta ? cuteClassMeta : QBarCategoryAxisPrivate::metaObject();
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
    return QBarCategoryAxisPrivate::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QBarCategoryAxisPrivate::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK23QBarCategoryAxisPrivate10metaObjectEv(
    const QBarCategoryAxisPrivate *self) {
  return self->metaObject();
}

//  void *QBarCategoryAxisPrivate::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN23QBarCategoryAxisPrivate11qt_metacastEPKc(
    QBarCategoryAxisPrivate *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QBarCategoryAxisPrivate::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN23QBarCategoryAxisPrivate11qt_metacallEN11QMetaObject4CallEiPPv(
    QBarCategoryAxisPrivate *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QBarCategoryAxisPrivate::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN23QBarCategoryAxisPrivate2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QBarCategoryAxisPrivate::tr(s, c, n));
}

//  QBarCategoryAxisPrivate::QBarCategoryAxisPrivate(QBarCategoryAxis *q)
extern "C" Q_DECL_EXPORT
QBarCategoryAxisPrivate *ritual_ZN23QBarCategoryAxisPrivateC1EP16QBarCategoryAxis(
    QBarCategoryAxis *q) {
  return new CuteQBarCategoryAxisPrivate(q);
}

//  QBarCategoryAxisPrivate::~QBarCategoryAxisPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QBarCategoryAxisPrivateD1Ev(QBarCategoryAxisPrivate *self) {
  delete self;
}

//  void QBarCategoryAxisPrivate::initializeGraphics(QGraphicsItem *parent)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QBarCategoryAxisPrivate18initializeGraphicsEP13QGraphicsItem(
    QBarCategoryAxisPrivate *self,
    QGraphicsItem *parent) {
  self->initializeGraphics(parent);
}

//  void QBarCategoryAxisPrivate::initializeDomain(AbstractDomain *domain)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QBarCategoryAxisPrivate16initializeDomainEP14AbstractDomain(
    QBarCategoryAxisPrivate *self,
    AbstractDomain *domain) {
  self->initializeDomain(domain);
}

//  void QBarCategoryAxisPrivate::updateCategoryDomain()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QBarCategoryAxisPrivate20updateCategoryDomainEv(
    QBarCategoryAxisPrivate *self) {
  self->updateCategoryDomain();
}

//  void QBarCategoryAxisPrivate::setRange(const QVariant &min, const
//      QVariant &max)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QBarCategoryAxisPrivate8setRangeERK8QVariantS2_(
    QBarCategoryAxisPrivate *self,
    const QVariant *min,
    const QVariant *max) {
  self->setRange(*min, *max);
}

//  void QBarCategoryAxisPrivate::setMin(const QVariant &min)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QBarCategoryAxisPrivate6setMinERK8QVariant(
    QBarCategoryAxisPrivate *self,
    const QVariant *min) {
  self->setMin(*min);
}

//  void QBarCategoryAxisPrivate::setMax(const QVariant &max)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QBarCategoryAxisPrivate6setMaxERK8QVariant(
    QBarCategoryAxisPrivate *self,
    const QVariant *max) {
  self->setMax(*max);
}

//  qreal QBarCategoryAxisPrivate::min()
extern "C" Q_DECL_EXPORT
qreal ritual_ZN23QBarCategoryAxisPrivate3minEv(
    QBarCategoryAxisPrivate *self) {
  return self->min();
}

//  qreal QBarCategoryAxisPrivate::max()
extern "C" Q_DECL_EXPORT
qreal ritual_ZN23QBarCategoryAxisPrivate3maxEv(
    QBarCategoryAxisPrivate *self) {
  return self->max();
}

//  void QBarCategoryAxisPrivate::setRange(qreal min, qreal max)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QBarCategoryAxisPrivate8setRangeEdd(
    QBarCategoryAxisPrivate *self,
    qreal min,
    qreal max) {
  self->setRange(min, max);
}

//  void QBarCategoryAxisPrivate::setRange(const QString &minCategory, const
//      QString &maxCategory)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QBarCategoryAxisPrivate8setRangeERK7QStringS2_(
    QBarCategoryAxisPrivate *self,
    const QString *minCategory,
    const QString *maxCategory) {
  self->setRange(*minCategory, *maxCategory);
}

//  QBarCategoryAxis *QBarCategoryAxisPrivate::q_func()
extern "C" Q_DECL_EXPORT
QBarCategoryAxis *ritual_ZN23QBarCategoryAxisPrivate6q_funcEv(
    QBarCategoryAxisPrivate *self) {
  return self->q_func();
}

//  const QBarCategoryAxis *QBarCategoryAxisPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QBarCategoryAxis *ritual_ZNK23QBarCategoryAxisPrivate6q_funcEv(
    const QBarCategoryAxisPrivate *self) {
  return self->q_func();
}

//  a Python function taken by a CuteQBarCategoryAxisPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QBarCategoryAxisPrivate(
    QBarCategoryAxisPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQBarCategoryAxisPrivate *>(self)->take(key, call);
}

//  the method list moc wrote for QBarCategoryAxisPrivate, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QBarCategoryAxisPrivate() {
  return &QBarCategoryAxisPrivate::staticMetaObject;
}

//  void QBarCategoryAxisPrivate::initializeGraphics(QGraphicsItem *parent)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN23QBarCategoryAxisPrivate18initializeGraphicsEP13QGraphicsItem(
    QBarCategoryAxisPrivate *self,
    QGraphicsItem *parent) {
  self->QBarCategoryAxisPrivate::initializeGraphics(parent);
}

//  void QBarCategoryAxisPrivate::initializeDomain(AbstractDomain *domain)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN23QBarCategoryAxisPrivate16initializeDomainEP14AbstractDomain(
    QBarCategoryAxisPrivate *self,
    AbstractDomain *domain) {
  self->QBarCategoryAxisPrivate::initializeDomain(domain);
}

//  void QBarCategoryAxisPrivate::setRange(const QVariant &min, const
//      QVariant &max)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN23QBarCategoryAxisPrivate8setRangeERK8QVariantS2_(
    QBarCategoryAxisPrivate *self,
    const QVariant *min,
    const QVariant *max) {
  self->QBarCategoryAxisPrivate::setRange(*min, *max);
}

//  void QBarCategoryAxisPrivate::setMin(const QVariant &min)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN23QBarCategoryAxisPrivate6setMinERK8QVariant(
    QBarCategoryAxisPrivate *self,
    const QVariant *min) {
  self->QBarCategoryAxisPrivate::setMin(*min);
}

//  void QBarCategoryAxisPrivate::setMax(const QVariant &max)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN23QBarCategoryAxisPrivate6setMaxERK8QVariant(
    QBarCategoryAxisPrivate *self,
    const QVariant *max) {
  self->QBarCategoryAxisPrivate::setMax(*max);
}

//  qreal QBarCategoryAxisPrivate::min()
extern "C" Q_DECL_EXPORT
qreal ritual_own_ZN23QBarCategoryAxisPrivate3minEv(
    QBarCategoryAxisPrivate *self) {
  return self->QBarCategoryAxisPrivate::min();
}

//  qreal QBarCategoryAxisPrivate::max()
extern "C" Q_DECL_EXPORT
qreal ritual_own_ZN23QBarCategoryAxisPrivate3maxEv(
    QBarCategoryAxisPrivate *self) {
  return self->QBarCategoryAxisPrivate::max();
}

//  void QBarCategoryAxisPrivate::setRange(qreal min, qreal max)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN23QBarCategoryAxisPrivate8setRangeEdd(
    QBarCategoryAxisPrivate *self,
    qreal min,
    qreal max) {
  self->QBarCategoryAxisPrivate::setRange(min, max);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  reads the data member QStringList QBarCategoryAxisPrivate::m_categories
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_23QBarCategoryAxisPrivate12m_categories(
    QBarCategoryAxisPrivate *self) {
  return &self->m_categories;
}

//  writes the data member QStringList QBarCategoryAxisPrivate::m_categories
extern "C" Q_DECL_EXPORT
void ritual_set_23QBarCategoryAxisPrivate12m_categories(
    QBarCategoryAxisPrivate *self,
    const QList<QString> *value) {
  self->m_categories = *value;
}

//  reads the data member QString QBarCategoryAxisPrivate::m_minCategory
extern "C" Q_DECL_EXPORT
QString *ritual_get_23QBarCategoryAxisPrivate13m_minCategory(
    QBarCategoryAxisPrivate *self) {
  return new QString(self->m_minCategory);
}

//  writes the data member QString QBarCategoryAxisPrivate::m_minCategory
extern "C" Q_DECL_EXPORT
void ritual_set_23QBarCategoryAxisPrivate13m_minCategory(
    QBarCategoryAxisPrivate *self,
    const QString *value) {
  self->m_minCategory = *value;
}

//  reads the data member QString QBarCategoryAxisPrivate::m_maxCategory
extern "C" Q_DECL_EXPORT
QString *ritual_get_23QBarCategoryAxisPrivate13m_maxCategory(
    QBarCategoryAxisPrivate *self) {
  return new QString(self->m_maxCategory);
}

//  writes the data member QString QBarCategoryAxisPrivate::m_maxCategory
extern "C" Q_DECL_EXPORT
void ritual_set_23QBarCategoryAxisPrivate13m_maxCategory(
    QBarCategoryAxisPrivate *self,
    const QString *value) {
  self->m_maxCategory = *value;
}

//  reads the data member qreal QBarCategoryAxisPrivate::m_min
extern "C" Q_DECL_EXPORT
qreal ritual_get_23QBarCategoryAxisPrivate5m_min(
    QBarCategoryAxisPrivate *self) {
  return self->m_min;
}

//  writes the data member qreal QBarCategoryAxisPrivate::m_min
extern "C" Q_DECL_EXPORT
void ritual_set_23QBarCategoryAxisPrivate5m_min(
    QBarCategoryAxisPrivate *self,
    qreal value) {
  self->m_min = value;
}

//  reads the data member qreal QBarCategoryAxisPrivate::m_max
extern "C" Q_DECL_EXPORT
qreal ritual_get_23QBarCategoryAxisPrivate5m_max(
    QBarCategoryAxisPrivate *self) {
  return self->m_max;
}

//  writes the data member qreal QBarCategoryAxisPrivate::m_max
extern "C" Q_DECL_EXPORT
void ritual_set_23QBarCategoryAxisPrivate5m_max(
    QBarCategoryAxisPrivate *self,
    qreal value) {
  self->m_max = value;
}

//  reads the data member int QBarCategoryAxisPrivate::m_count
extern "C" Q_DECL_EXPORT
int ritual_get_23QBarCategoryAxisPrivate7m_count(
    QBarCategoryAxisPrivate *self) {
  return self->m_count;
}

//  writes the data member int QBarCategoryAxisPrivate::m_count
extern "C" Q_DECL_EXPORT
void ritual_set_23QBarCategoryAxisPrivate7m_count(
    QBarCategoryAxisPrivate *self,
    int value) {
  self->m_count = value;
}
