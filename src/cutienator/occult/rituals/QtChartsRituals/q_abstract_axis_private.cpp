//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/6.12.0/QtCharts/private/qabstractaxis_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCharts/6.12.0/QtCharts/private/qchartglobal_p.h>
#include <QtCharts/qabstractaxis.h>
#include <QtCharts/QtCharts>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCharts/6.12.0/QtCharts/private/qabstractaxis_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QAbstractAxisPrivate that Python can take functions over in. Every QAbstractAxisPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQAbstractAxisPrivateCall0)(const void *, AbstractDomain *, int *);
typedef void (*CuteQAbstractAxisPrivateCall1)(const void *, QGraphicsItem *, int *);
typedef void (*CuteQAbstractAxisPrivateCall2)(const void *, ChartTheme *, bool, int *);
typedef void (*CuteQAbstractAxisPrivateCall3)(const void *, int, int, QEasingCurve *, int *);
typedef void (*CuteQAbstractAxisPrivateCall4)(const void *, const QVariant *, int *);
typedef void (*CuteQAbstractAxisPrivateCall5)(const void *, const QVariant *, int *);
typedef void (*CuteQAbstractAxisPrivateCall6)(const void *, const QVariant *, const QVariant *, int *);
typedef void (*CuteQAbstractAxisPrivateCall7)(const void *, qreal, qreal, int *);
typedef qreal (*CuteQAbstractAxisPrivateCall8)(const void *, int *);
typedef qreal (*CuteQAbstractAxisPrivateCall9)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQAbstractAxisPrivateCall10)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQAbstractAxisPrivateCall11)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractAxisPrivateCall12)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractAxisPrivateCall13)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractAxisPrivateCall14)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractAxisPrivateCall15)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractAxisPrivateCall16)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQAbstractAxisPrivate : public QAbstractAxisPrivate {
public:
  using QAbstractAxisPrivate::QAbstractAxisPrivate;
  void *taken[17] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN20QAbstractAxisPrivate16initializeDomainEP14AbstractDomain")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractAxisPrivate18initializeGraphicsEP13QGraphicsItem")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractAxisPrivate15initializeThemeEP10ChartThemeb")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractAxisPrivate20initializeAnimationsE6QFlagsIN6QChart15AnimationOptionEEiR12QEasingCurve")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractAxisPrivate6setMinERK8QVariant")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractAxisPrivate6setMaxERK8QVariant")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractAxisPrivate8setRangeERK8QVariantS2_")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractAxisPrivate8setRangeEdd")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractAxisPrivate3minEv")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractAxisPrivate3maxEv")) {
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

  //  void QAbstractAxisPrivate::initializeDomain(AbstractDomain *domain)
  void initializeDomain(AbstractDomain *domain) override {
    if (taken[0]) {
      int handled = 0;
      CuteQAbstractAxisPrivateCall0 call = reinterpret_cast<CuteQAbstractAxisPrivateCall0>(taken[0]);
      call(this, domain, &handled);
      if (handled) return;
    }
  }

  //  void QAbstractAxisPrivate::initializeGraphics(QGraphicsItem *parent)
  void initializeGraphics(QGraphicsItem *parent) override {
    if (taken[1]) {
      int handled = 0;
      CuteQAbstractAxisPrivateCall1 call = reinterpret_cast<CuteQAbstractAxisPrivateCall1>(taken[1]);
      call(this, parent, &handled);
      if (handled) return;
    }
  }

  //  void QAbstractAxisPrivate::initializeTheme(ChartTheme *theme, bool
  //      forced)
  void initializeTheme(ChartTheme *theme, bool forced) override {
    if (taken[2]) {
      int handled = 0;
      CuteQAbstractAxisPrivateCall2 call = reinterpret_cast<CuteQAbstractAxisPrivateCall2>(taken[2]);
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
    if (taken[3]) {
      int handled = 0;
      CuteQAbstractAxisPrivateCall3 call = reinterpret_cast<CuteQAbstractAxisPrivateCall3>(taken[3]);
      call(this, static_cast<int>(options.toInt()), duration, &curve, &handled);
      if (handled) return;
    }
    QAbstractAxisPrivate::initializeAnimations(options, duration, curve);
  }

  //  void QAbstractAxisPrivate::setMin(const QVariant &min)
  void setMin(const QVariant &min) override {
    if (taken[4]) {
      int handled = 0;
      CuteQAbstractAxisPrivateCall4 call = reinterpret_cast<CuteQAbstractAxisPrivateCall4>(taken[4]);
      call(this, &min, &handled);
      if (handled) return;
    }
  }

  //  void QAbstractAxisPrivate::setMax(const QVariant &max)
  void setMax(const QVariant &max) override {
    if (taken[5]) {
      int handled = 0;
      CuteQAbstractAxisPrivateCall5 call = reinterpret_cast<CuteQAbstractAxisPrivateCall5>(taken[5]);
      call(this, &max, &handled);
      if (handled) return;
    }
  }

  //  void QAbstractAxisPrivate::setRange(const QVariant &min, const
  //      QVariant &max)
  void setRange(const QVariant &min, const QVariant &max) override {
    if (taken[6]) {
      int handled = 0;
      CuteQAbstractAxisPrivateCall6 call = reinterpret_cast<CuteQAbstractAxisPrivateCall6>(taken[6]);
      call(this, &min, &max, &handled);
      if (handled) return;
    }
  }

  //  void QAbstractAxisPrivate::setRange(qreal min, qreal max)
  void setRange(qreal min, qreal max) override {
    if (taken[7]) {
      int handled = 0;
      CuteQAbstractAxisPrivateCall7 call = reinterpret_cast<CuteQAbstractAxisPrivateCall7>(taken[7]);
      call(this, min, max, &handled);
      if (handled) return;
    }
  }

  //  qreal QAbstractAxisPrivate::min()
  qreal min() override {
    if (taken[8]) {
      int handled = 0;
      CuteQAbstractAxisPrivateCall8 call = reinterpret_cast<CuteQAbstractAxisPrivateCall8>(taken[8]);
      qreal given = call(this, &handled);
      if (handled) return given;
    }
    return qreal();
  }

  //  qreal QAbstractAxisPrivate::max()
  qreal max() override {
    if (taken[9]) {
      int handled = 0;
      CuteQAbstractAxisPrivateCall9 call = reinterpret_cast<CuteQAbstractAxisPrivateCall9>(taken[9]);
      qreal given = call(this, &handled);
      if (handled) return given;
    }
    return qreal();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[10]) {
      int handled = 0;
      CuteQAbstractAxisPrivateCall10 call = reinterpret_cast<CuteQAbstractAxisPrivateCall10>(taken[10]);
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
      CuteQAbstractAxisPrivateCall11 call = reinterpret_cast<CuteQAbstractAxisPrivateCall11>(taken[11]);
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
      CuteQAbstractAxisPrivateCall12 call = reinterpret_cast<CuteQAbstractAxisPrivateCall12>(taken[12]);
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
      CuteQAbstractAxisPrivateCall13 call = reinterpret_cast<CuteQAbstractAxisPrivateCall13>(taken[13]);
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
      CuteQAbstractAxisPrivateCall14 call = reinterpret_cast<CuteQAbstractAxisPrivateCall14>(taken[14]);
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
      CuteQAbstractAxisPrivateCall15 call = reinterpret_cast<CuteQAbstractAxisPrivateCall15>(taken[15]);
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
      CuteQAbstractAxisPrivateCall16 call = reinterpret_cast<CuteQAbstractAxisPrivateCall16>(taken[16]);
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
    return cuteClassMeta ? cuteClassMeta : QAbstractAxisPrivate::metaObject();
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
    return QAbstractAxisPrivate::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QAbstractAxisPrivate::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK20QAbstractAxisPrivate10metaObjectEv(
    const QAbstractAxisPrivate *self) {
  return self->metaObject();
}

//  void *QAbstractAxisPrivate::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN20QAbstractAxisPrivate11qt_metacastEPKc(
    QAbstractAxisPrivate *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QAbstractAxisPrivate::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN20QAbstractAxisPrivate11qt_metacallEN11QMetaObject4CallEiPPv(
    QAbstractAxisPrivate *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QAbstractAxisPrivate::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN20QAbstractAxisPrivate2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QAbstractAxisPrivate::tr(s, c, n));
}

//  QAbstractAxisPrivate::QAbstractAxisPrivate(QAbstractAxis *q)
extern "C" Q_DECL_EXPORT
QAbstractAxisPrivate *ritual_ZN20QAbstractAxisPrivateC1EP13QAbstractAxis(
    QAbstractAxis *q) {
  return new CuteQAbstractAxisPrivate(q);
}

//  QAbstractAxisPrivate::~QAbstractAxisPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QAbstractAxisPrivateD1Ev(QAbstractAxisPrivate *self) {
  delete self;
}

//  Qt::Alignment QAbstractAxisPrivate::alignment() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK20QAbstractAxisPrivate9alignmentEv(
    const QAbstractAxisPrivate *self) {
  return static_cast<int>(self->alignment().toInt());
}

//  Qt::Orientation QAbstractAxisPrivate::orientation() const
extern "C" Q_DECL_EXPORT
Qt::Orientation ritual_ZNK20QAbstractAxisPrivate11orientationEv(
    const QAbstractAxisPrivate *self) {
  return self->orientation();
}

//  void QAbstractAxisPrivate::setAlignment(Qt::Alignment alignment)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QAbstractAxisPrivate12setAlignmentE6QFlagsIN2Qt13AlignmentFlagEE(
    QAbstractAxisPrivate *self,
    int alignment) {
  self->setAlignment(QFlags<Qt::AlignmentFlag>::fromInt(alignment));
}

//  void QAbstractAxisPrivate::setLabelsTruncated(bool labelsTruncated)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QAbstractAxisPrivate18setLabelsTruncatedEb(
    QAbstractAxisPrivate *self,
    bool labelsTruncated) {
  self->setLabelsTruncated(labelsTruncated);
}

//  void QAbstractAxisPrivate::initializeDomain(AbstractDomain *domain)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QAbstractAxisPrivate16initializeDomainEP14AbstractDomain(
    QAbstractAxisPrivate *self,
    AbstractDomain *domain) {
  self->initializeDomain(domain);
}

//  void QAbstractAxisPrivate::initializeGraphics(QGraphicsItem *parent)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QAbstractAxisPrivate18initializeGraphicsEP13QGraphicsItem(
    QAbstractAxisPrivate *self,
    QGraphicsItem *parent) {
  self->initializeGraphics(parent);
}

//  void QAbstractAxisPrivate::initializeTheme(ChartTheme *theme, bool
//      forced)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QAbstractAxisPrivate15initializeThemeEP10ChartThemeb(
    QAbstractAxisPrivate *self,
    ChartTheme *theme,
    bool forced) {
  self->initializeTheme(theme, forced);
}

//  void QAbstractAxisPrivate::initializeAnimations(QChart::AnimationOptions
//      options, int duration, QEasingCurve &curve)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QAbstractAxisPrivate20initializeAnimationsE6QFlagsIN6QChart15AnimationOptionEEiR12QEasingCurve(
    QAbstractAxisPrivate *self,
    int options,
    int duration,
    QEasingCurve *curve) {
  self->initializeAnimations(
      QFlags<QChart::AnimationOption>::fromInt(options),
      duration,
      *curve);
}

//  void QAbstractAxisPrivate::setMin(const QVariant &min)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QAbstractAxisPrivate6setMinERK8QVariant(
    QAbstractAxisPrivate *self,
    const QVariant *min) {
  self->setMin(*min);
}

//  void QAbstractAxisPrivate::setMax(const QVariant &max)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QAbstractAxisPrivate6setMaxERK8QVariant(
    QAbstractAxisPrivate *self,
    const QVariant *max) {
  self->setMax(*max);
}

//  void QAbstractAxisPrivate::setRange(const QVariant &min, const QVariant
//      &max)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QAbstractAxisPrivate8setRangeERK8QVariantS2_(
    QAbstractAxisPrivate *self,
    const QVariant *min,
    const QVariant *max) {
  self->setRange(*min, *max);
}

//  void QAbstractAxisPrivate::setRange(qreal min, qreal max)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QAbstractAxisPrivate8setRangeEdd(
    QAbstractAxisPrivate *self,
    qreal min,
    qreal max) {
  self->setRange(min, max);
}

//  qreal QAbstractAxisPrivate::min()
extern "C" Q_DECL_EXPORT
qreal ritual_ZN20QAbstractAxisPrivate3minEv(QAbstractAxisPrivate *self) {
  return self->min();
}

//  qreal QAbstractAxisPrivate::max()
extern "C" Q_DECL_EXPORT
qreal ritual_ZN20QAbstractAxisPrivate3maxEv(QAbstractAxisPrivate *self) {
  return self->max();
}

//  ChartAxisElement *QAbstractAxisPrivate::axisItem()
extern "C" Q_DECL_EXPORT
ChartAxisElement *ritual_ZN20QAbstractAxisPrivate8axisItemEv(
    QAbstractAxisPrivate *self) {
  return self->axisItem();
}

//  void QAbstractAxisPrivate::handleRangeChanged(qreal min, qreal max)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QAbstractAxisPrivate18handleRangeChangedEdd(
    QAbstractAxisPrivate *self,
    qreal min,
    qreal max) {
  self->handleRangeChanged(min, max);
}

//  void QAbstractAxisPrivate::rangeChanged(qreal min, qreal max)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QAbstractAxisPrivate12rangeChangedEdd(
    QAbstractAxisPrivate *self,
    qreal min,
    qreal max) {
  self->rangeChanged(min, max);
}

//  QAbstractAxis *QAbstractAxisPrivate::q_func()
extern "C" Q_DECL_EXPORT
QAbstractAxis *ritual_ZN20QAbstractAxisPrivate6q_funcEv(
    QAbstractAxisPrivate *self) {
  return self->q_func();
}

//  const QAbstractAxis *QAbstractAxisPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QAbstractAxis *ritual_ZNK20QAbstractAxisPrivate6q_funcEv(
    const QAbstractAxisPrivate *self) {
  return self->q_func();
}

//  a Python function taken by a CuteQAbstractAxisPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAbstractAxisPrivate(
    QAbstractAxisPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAbstractAxisPrivate *>(self)->take(key, call);
}

//  the method list moc wrote for QAbstractAxisPrivate, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QAbstractAxisPrivate() {
  return &QAbstractAxisPrivate::staticMetaObject;
}

//  void QAbstractAxisPrivate::initializeTheme(ChartTheme *theme, bool
//      forced)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20QAbstractAxisPrivate15initializeThemeEP10ChartThemeb(
    QAbstractAxisPrivate *self,
    ChartTheme *theme,
    bool forced) {
  self->QAbstractAxisPrivate::initializeTheme(theme, forced);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCharts/qabstractseries.h>
#include <QtGui/qpen.h>
#include <QtGui/qbrush.h>
#include <QtGui/qfont.h>
#include <QtCore/qlist.h>

//  reads the data member QAbstractAxis * QAbstractAxisPrivate::q_ptr
extern "C" Q_DECL_EXPORT
QAbstractAxis *ritual_get_20QAbstractAxisPrivate5q_ptr(
    QAbstractAxisPrivate *self) {
  return self->q_ptr;
}

//  writes the data member QAbstractAxis * QAbstractAxisPrivate::q_ptr
extern "C" Q_DECL_EXPORT
void ritual_set_20QAbstractAxisPrivate5q_ptr(
    QAbstractAxisPrivate *self,
    QAbstractAxis *value) {
  self->q_ptr = value;
}

//  reads the data member QChart * QAbstractAxisPrivate::m_chart
extern "C" Q_DECL_EXPORT
QChart *ritual_get_20QAbstractAxisPrivate7m_chart(
    QAbstractAxisPrivate *self) {
  return self->m_chart;
}

//  writes the data member QChart * QAbstractAxisPrivate::m_chart
extern "C" Q_DECL_EXPORT
void ritual_set_20QAbstractAxisPrivate7m_chart(
    QAbstractAxisPrivate *self,
    QChart *value) {
  self->m_chart = value;
}

//  reads the data member QList<QAbstractSeries *>
//      QAbstractAxisPrivate::m_series
extern "C" Q_DECL_EXPORT
QList<QAbstractSeries *> *ritual_get_20QAbstractAxisPrivate8m_series(
    QAbstractAxisPrivate *self) {
  return &self->m_series;
}

//  writes the data member QList<QAbstractSeries *>
//      QAbstractAxisPrivate::m_series
extern "C" Q_DECL_EXPORT
void ritual_set_20QAbstractAxisPrivate8m_series(
    QAbstractAxisPrivate *self,
    const QList<QAbstractSeries *> *value) {
  self->m_series = *value;
}

//  reads the data member Qt::Alignment QAbstractAxisPrivate::m_alignment
extern "C" Q_DECL_EXPORT
int ritual_get_20QAbstractAxisPrivate11m_alignment(
    QAbstractAxisPrivate *self) {
  return static_cast<int>(self->m_alignment.toInt());
}

//  writes the data member Qt::Alignment QAbstractAxisPrivate::m_alignment
extern "C" Q_DECL_EXPORT
void ritual_set_20QAbstractAxisPrivate11m_alignment(
    QAbstractAxisPrivate *self,
    int value) {
  self->m_alignment = QFlags<Qt::AlignmentFlag>::fromInt(value);
}

//  reads the data member Qt::Orientation QAbstractAxisPrivate::m_orientation
extern "C" Q_DECL_EXPORT
Qt::Orientation ritual_get_20QAbstractAxisPrivate13m_orientation(
    QAbstractAxisPrivate *self) {
  return self->m_orientation;
}

//  writes the data member Qt::Orientation
//      QAbstractAxisPrivate::m_orientation
extern "C" Q_DECL_EXPORT
void ritual_set_20QAbstractAxisPrivate13m_orientation(
    QAbstractAxisPrivate *self,
    Qt::Orientation value) {
  self->m_orientation = value;
}

//  reads the data member bool QAbstractAxisPrivate::m_visible
extern "C" Q_DECL_EXPORT
bool ritual_get_20QAbstractAxisPrivate9m_visible(
    QAbstractAxisPrivate *self) {
  return self->m_visible;
}

//  writes the data member bool QAbstractAxisPrivate::m_visible
extern "C" Q_DECL_EXPORT
void ritual_set_20QAbstractAxisPrivate9m_visible(
    QAbstractAxisPrivate *self,
    bool value) {
  self->m_visible = value;
}

//  reads the data member bool QAbstractAxisPrivate::m_arrowVisible
extern "C" Q_DECL_EXPORT
bool ritual_get_20QAbstractAxisPrivate14m_arrowVisible(
    QAbstractAxisPrivate *self) {
  return self->m_arrowVisible;
}

//  writes the data member bool QAbstractAxisPrivate::m_arrowVisible
extern "C" Q_DECL_EXPORT
void ritual_set_20QAbstractAxisPrivate14m_arrowVisible(
    QAbstractAxisPrivate *self,
    bool value) {
  self->m_arrowVisible = value;
}

//  reads the data member QPen QAbstractAxisPrivate::m_axisPen
extern "C" Q_DECL_EXPORT
QPen *ritual_get_20QAbstractAxisPrivate9m_axisPen(
    QAbstractAxisPrivate *self) {
  return &self->m_axisPen;
}

//  writes the data member QPen QAbstractAxisPrivate::m_axisPen
extern "C" Q_DECL_EXPORT
void ritual_set_20QAbstractAxisPrivate9m_axisPen(
    QAbstractAxisPrivate *self,
    const QPen *value) {
  self->m_axisPen = *value;
}

//  reads the data member QBrush QAbstractAxisPrivate::m_axisBrush
extern "C" Q_DECL_EXPORT
QBrush *ritual_get_20QAbstractAxisPrivate11m_axisBrush(
    QAbstractAxisPrivate *self) {
  return &self->m_axisBrush;
}

//  writes the data member QBrush QAbstractAxisPrivate::m_axisBrush
extern "C" Q_DECL_EXPORT
void ritual_set_20QAbstractAxisPrivate11m_axisBrush(
    QAbstractAxisPrivate *self,
    const QBrush *value) {
  self->m_axisBrush = *value;
}

//  reads the data member bool QAbstractAxisPrivate::m_gridLineVisible
extern "C" Q_DECL_EXPORT
bool ritual_get_20QAbstractAxisPrivate17m_gridLineVisible(
    QAbstractAxisPrivate *self) {
  return self->m_gridLineVisible;
}

//  writes the data member bool QAbstractAxisPrivate::m_gridLineVisible
extern "C" Q_DECL_EXPORT
void ritual_set_20QAbstractAxisPrivate17m_gridLineVisible(
    QAbstractAxisPrivate *self,
    bool value) {
  self->m_gridLineVisible = value;
}

//  reads the data member QPen QAbstractAxisPrivate::m_gridLinePen
extern "C" Q_DECL_EXPORT
QPen *ritual_get_20QAbstractAxisPrivate13m_gridLinePen(
    QAbstractAxisPrivate *self) {
  return &self->m_gridLinePen;
}

//  writes the data member QPen QAbstractAxisPrivate::m_gridLinePen
extern "C" Q_DECL_EXPORT
void ritual_set_20QAbstractAxisPrivate13m_gridLinePen(
    QAbstractAxisPrivate *self,
    const QPen *value) {
  self->m_gridLinePen = *value;
}

//  reads the data member bool QAbstractAxisPrivate::m_minorGridLineVisible
extern "C" Q_DECL_EXPORT
bool ritual_get_20QAbstractAxisPrivate22m_minorGridLineVisible(
    QAbstractAxisPrivate *self) {
  return self->m_minorGridLineVisible;
}

//  writes the data member bool QAbstractAxisPrivate::m_minorGridLineVisible
extern "C" Q_DECL_EXPORT
void ritual_set_20QAbstractAxisPrivate22m_minorGridLineVisible(
    QAbstractAxisPrivate *self,
    bool value) {
  self->m_minorGridLineVisible = value;
}

//  reads the data member QPen QAbstractAxisPrivate::m_minorGridLinePen
extern "C" Q_DECL_EXPORT
QPen *ritual_get_20QAbstractAxisPrivate18m_minorGridLinePen(
    QAbstractAxisPrivate *self) {
  return &self->m_minorGridLinePen;
}

//  writes the data member QPen QAbstractAxisPrivate::m_minorGridLinePen
extern "C" Q_DECL_EXPORT
void ritual_set_20QAbstractAxisPrivate18m_minorGridLinePen(
    QAbstractAxisPrivate *self,
    const QPen *value) {
  self->m_minorGridLinePen = *value;
}

//  reads the data member bool QAbstractAxisPrivate::m_labelsVisible
extern "C" Q_DECL_EXPORT
bool ritual_get_20QAbstractAxisPrivate15m_labelsVisible(
    QAbstractAxisPrivate *self) {
  return self->m_labelsVisible;
}

//  writes the data member bool QAbstractAxisPrivate::m_labelsVisible
extern "C" Q_DECL_EXPORT
void ritual_set_20QAbstractAxisPrivate15m_labelsVisible(
    QAbstractAxisPrivate *self,
    bool value) {
  self->m_labelsVisible = value;
}

//  reads the data member bool QAbstractAxisPrivate::m_labelsEditable
extern "C" Q_DECL_EXPORT
bool ritual_get_20QAbstractAxisPrivate16m_labelsEditable(
    QAbstractAxisPrivate *self) {
  return self->m_labelsEditable;
}

//  writes the data member bool QAbstractAxisPrivate::m_labelsEditable
extern "C" Q_DECL_EXPORT
void ritual_set_20QAbstractAxisPrivate16m_labelsEditable(
    QAbstractAxisPrivate *self,
    bool value) {
  self->m_labelsEditable = value;
}

//  reads the data member QBrush QAbstractAxisPrivate::m_labelsBrush
extern "C" Q_DECL_EXPORT
QBrush *ritual_get_20QAbstractAxisPrivate13m_labelsBrush(
    QAbstractAxisPrivate *self) {
  return &self->m_labelsBrush;
}

//  writes the data member QBrush QAbstractAxisPrivate::m_labelsBrush
extern "C" Q_DECL_EXPORT
void ritual_set_20QAbstractAxisPrivate13m_labelsBrush(
    QAbstractAxisPrivate *self,
    const QBrush *value) {
  self->m_labelsBrush = *value;
}

//  reads the data member QFont QAbstractAxisPrivate::m_labelsFont
extern "C" Q_DECL_EXPORT
QFont *ritual_get_20QAbstractAxisPrivate12m_labelsFont(
    QAbstractAxisPrivate *self) {
  return &self->m_labelsFont;
}

//  writes the data member QFont QAbstractAxisPrivate::m_labelsFont
extern "C" Q_DECL_EXPORT
void ritual_set_20QAbstractAxisPrivate12m_labelsFont(
    QAbstractAxisPrivate *self,
    const QFont *value) {
  self->m_labelsFont = *value;
}

//  reads the data member int QAbstractAxisPrivate::m_labelsAngle
extern "C" Q_DECL_EXPORT
int ritual_get_20QAbstractAxisPrivate13m_labelsAngle(
    QAbstractAxisPrivate *self) {
  return self->m_labelsAngle;
}

//  writes the data member int QAbstractAxisPrivate::m_labelsAngle
extern "C" Q_DECL_EXPORT
void ritual_set_20QAbstractAxisPrivate13m_labelsAngle(
    QAbstractAxisPrivate *self,
    int value) {
  self->m_labelsAngle = value;
}

//  reads the data member bool QAbstractAxisPrivate::m_labelsTruncated
extern "C" Q_DECL_EXPORT
bool ritual_get_20QAbstractAxisPrivate17m_labelsTruncated(
    QAbstractAxisPrivate *self) {
  return self->m_labelsTruncated;
}

//  writes the data member bool QAbstractAxisPrivate::m_labelsTruncated
extern "C" Q_DECL_EXPORT
void ritual_set_20QAbstractAxisPrivate17m_labelsTruncated(
    QAbstractAxisPrivate *self,
    bool value) {
  self->m_labelsTruncated = value;
}

//  reads the data member bool QAbstractAxisPrivate::m_truncateLabels
extern "C" Q_DECL_EXPORT
bool ritual_get_20QAbstractAxisPrivate16m_truncateLabels(
    QAbstractAxisPrivate *self) {
  return self->m_truncateLabels;
}

//  writes the data member bool QAbstractAxisPrivate::m_truncateLabels
extern "C" Q_DECL_EXPORT
void ritual_set_20QAbstractAxisPrivate16m_truncateLabels(
    QAbstractAxisPrivate *self,
    bool value) {
  self->m_truncateLabels = value;
}

//  reads the data member bool QAbstractAxisPrivate::m_titleVisible
extern "C" Q_DECL_EXPORT
bool ritual_get_20QAbstractAxisPrivate14m_titleVisible(
    QAbstractAxisPrivate *self) {
  return self->m_titleVisible;
}

//  writes the data member bool QAbstractAxisPrivate::m_titleVisible
extern "C" Q_DECL_EXPORT
void ritual_set_20QAbstractAxisPrivate14m_titleVisible(
    QAbstractAxisPrivate *self,
    bool value) {
  self->m_titleVisible = value;
}

//  reads the data member QBrush QAbstractAxisPrivate::m_titleBrush
extern "C" Q_DECL_EXPORT
QBrush *ritual_get_20QAbstractAxisPrivate12m_titleBrush(
    QAbstractAxisPrivate *self) {
  return &self->m_titleBrush;
}

//  writes the data member QBrush QAbstractAxisPrivate::m_titleBrush
extern "C" Q_DECL_EXPORT
void ritual_set_20QAbstractAxisPrivate12m_titleBrush(
    QAbstractAxisPrivate *self,
    const QBrush *value) {
  self->m_titleBrush = *value;
}

//  reads the data member QFont QAbstractAxisPrivate::m_titleFont
extern "C" Q_DECL_EXPORT
QFont *ritual_get_20QAbstractAxisPrivate11m_titleFont(
    QAbstractAxisPrivate *self) {
  return &self->m_titleFont;
}

//  writes the data member QFont QAbstractAxisPrivate::m_titleFont
extern "C" Q_DECL_EXPORT
void ritual_set_20QAbstractAxisPrivate11m_titleFont(
    QAbstractAxisPrivate *self,
    const QFont *value) {
  self->m_titleFont = *value;
}

//  reads the data member QString QAbstractAxisPrivate::m_title
extern "C" Q_DECL_EXPORT
QString *ritual_get_20QAbstractAxisPrivate7m_title(
    QAbstractAxisPrivate *self) {
  return new QString(self->m_title);
}

//  writes the data member QString QAbstractAxisPrivate::m_title
extern "C" Q_DECL_EXPORT
void ritual_set_20QAbstractAxisPrivate7m_title(
    QAbstractAxisPrivate *self,
    const QString *value) {
  self->m_title = *value;
}

//  reads the data member bool QAbstractAxisPrivate::m_shadesVisible
extern "C" Q_DECL_EXPORT
bool ritual_get_20QAbstractAxisPrivate15m_shadesVisible(
    QAbstractAxisPrivate *self) {
  return self->m_shadesVisible;
}

//  writes the data member bool QAbstractAxisPrivate::m_shadesVisible
extern "C" Q_DECL_EXPORT
void ritual_set_20QAbstractAxisPrivate15m_shadesVisible(
    QAbstractAxisPrivate *self,
    bool value) {
  self->m_shadesVisible = value;
}

//  reads the data member QPen QAbstractAxisPrivate::m_shadesPen
extern "C" Q_DECL_EXPORT
QPen *ritual_get_20QAbstractAxisPrivate11m_shadesPen(
    QAbstractAxisPrivate *self) {
  return &self->m_shadesPen;
}

//  writes the data member QPen QAbstractAxisPrivate::m_shadesPen
extern "C" Q_DECL_EXPORT
void ritual_set_20QAbstractAxisPrivate11m_shadesPen(
    QAbstractAxisPrivate *self,
    const QPen *value) {
  self->m_shadesPen = *value;
}

//  reads the data member QBrush QAbstractAxisPrivate::m_shadesBrush
extern "C" Q_DECL_EXPORT
QBrush *ritual_get_20QAbstractAxisPrivate13m_shadesBrush(
    QAbstractAxisPrivate *self) {
  return &self->m_shadesBrush;
}

//  writes the data member QBrush QAbstractAxisPrivate::m_shadesBrush
extern "C" Q_DECL_EXPORT
void ritual_set_20QAbstractAxisPrivate13m_shadesBrush(
    QAbstractAxisPrivate *self,
    const QBrush *value) {
  self->m_shadesBrush = *value;
}

//  reads the data member qreal QAbstractAxisPrivate::m_shadesOpacity
extern "C" Q_DECL_EXPORT
qreal ritual_get_20QAbstractAxisPrivate15m_shadesOpacity(
    QAbstractAxisPrivate *self) {
  return self->m_shadesOpacity;
}

//  writes the data member qreal QAbstractAxisPrivate::m_shadesOpacity
extern "C" Q_DECL_EXPORT
void ritual_set_20QAbstractAxisPrivate15m_shadesOpacity(
    QAbstractAxisPrivate *self,
    qreal value) {
  self->m_shadesOpacity = value;
}

//  reads the data member bool QAbstractAxisPrivate::m_dirty
extern "C" Q_DECL_EXPORT
bool ritual_get_20QAbstractAxisPrivate7m_dirty(QAbstractAxisPrivate *self) {
  return self->m_dirty;
}

//  writes the data member bool QAbstractAxisPrivate::m_dirty
extern "C" Q_DECL_EXPORT
void ritual_set_20QAbstractAxisPrivate7m_dirty(
    QAbstractAxisPrivate *self,
    bool value) {
  self->m_dirty = value;
}

//  reads the data member bool QAbstractAxisPrivate::m_reverse
extern "C" Q_DECL_EXPORT
bool ritual_get_20QAbstractAxisPrivate9m_reverse(
    QAbstractAxisPrivate *self) {
  return self->m_reverse;
}

//  writes the data member bool QAbstractAxisPrivate::m_reverse
extern "C" Q_DECL_EXPORT
void ritual_set_20QAbstractAxisPrivate9m_reverse(
    QAbstractAxisPrivate *self,
    bool value) {
  self->m_reverse = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void QAbstractAxisPrivate::initializeAnimations(QChart::AnimationOptions
//      options, int duration, QEasingCurve &curve)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20QAbstractAxisPrivate20initializeAnimationsE6QFlagsIN6QChart15AnimationOptionEEiR12QEasingCurve(
    QAbstractAxisPrivate *self,
    int options,
    int duration,
    QEasingCurve *curve) {
  self->QAbstractAxisPrivate::initializeAnimations(
      QFlags<QChart::AnimationOption>::fromInt(options),
      duration,
      *curve);
}
