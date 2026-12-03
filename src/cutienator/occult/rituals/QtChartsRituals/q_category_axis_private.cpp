//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/6.12.0/QtCharts/private/qcategoryaxis_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCharts/6.12.0/QtCharts/private/qchartglobal_p.h>
#include <QtCharts/qcategoryaxis.h>
#include <QtCharts/QtCharts>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCharts/6.12.0/QtCharts/private/qcategoryaxis_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QCategoryAxisPrivate that Python can take functions over in. Every QCategoryAxisPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQCategoryAxisPrivateCall0)(const void *, QGraphicsItem *, int *);
typedef void (*CuteQCategoryAxisPrivateCall1)(const void *, AbstractDomain *, int *);
typedef qreal (*CuteQCategoryAxisPrivateCall2)(const void *, int *);
typedef qreal (*CuteQCategoryAxisPrivateCall3)(const void *, int *);
typedef void (*CuteQCategoryAxisPrivateCall4)(const void *, qreal, qreal, int *);
typedef void (*CuteQCategoryAxisPrivateCall5)(const void *, const QVariant *, int *);
typedef void (*CuteQCategoryAxisPrivateCall6)(const void *, const QVariant *, int *);
typedef void (*CuteQCategoryAxisPrivateCall7)(const void *, const QVariant *, const QVariant *, int *);
typedef void (*CuteQCategoryAxisPrivateCall8)(const void *, ChartTheme *, bool, int *);
typedef void (*CuteQCategoryAxisPrivateCall9)(const void *, int, int, QEasingCurve *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQCategoryAxisPrivateCall10)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQCategoryAxisPrivateCall11)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQCategoryAxisPrivateCall12)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQCategoryAxisPrivateCall13)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQCategoryAxisPrivateCall14)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQCategoryAxisPrivateCall15)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQCategoryAxisPrivateCall16)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQCategoryAxisPrivate : public QCategoryAxisPrivate {
public:
  using QCategoryAxisPrivate::QCategoryAxisPrivate;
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
    if (!std::strcmp(key, "_ZN20QAbstractAxisPrivate3minEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractAxisPrivate3maxEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractAxisPrivate8setRangeEdd")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractAxisPrivate6setMinERK8QVariant")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractAxisPrivate6setMaxERK8QVariant")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractAxisPrivate8setRangeERK8QVariantS2_")) {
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

  //  void QCategoryAxisPrivate::initializeGraphics(QGraphicsItem *parent)
  void initializeGraphics(QGraphicsItem *parent) override {
    if (taken[0]) {
      int handled = 0;
      CuteQCategoryAxisPrivateCall0 call = reinterpret_cast<CuteQCategoryAxisPrivateCall0>(taken[0]);
      call(this, parent, &handled);
      if (handled) return;
    }
    QCategoryAxisPrivate::initializeGraphics(parent);
  }

  //  void QValueAxisPrivate::initializeDomain(AbstractDomain *domain)
  void initializeDomain(AbstractDomain *domain) override {
    if (taken[1]) {
      int handled = 0;
      CuteQCategoryAxisPrivateCall1 call = reinterpret_cast<CuteQCategoryAxisPrivateCall1>(taken[1]);
      call(this, domain, &handled);
      if (handled) return;
    }
    QValueAxisPrivate::initializeDomain(domain);
  }

  //  qreal QValueAxisPrivate::min()
  qreal min() override {
    if (taken[2]) {
      int handled = 0;
      CuteQCategoryAxisPrivateCall2 call = reinterpret_cast<CuteQCategoryAxisPrivateCall2>(taken[2]);
      qreal given = call(this, &handled);
      if (handled) return given;
    }
    return QValueAxisPrivate::min();
  }

  //  qreal QValueAxisPrivate::max()
  qreal max() override {
    if (taken[3]) {
      int handled = 0;
      CuteQCategoryAxisPrivateCall3 call = reinterpret_cast<CuteQCategoryAxisPrivateCall3>(taken[3]);
      qreal given = call(this, &handled);
      if (handled) return given;
    }
    return QValueAxisPrivate::max();
  }

  //  void QValueAxisPrivate::setRange(qreal min, qreal max)
  void setRange(qreal min, qreal max) override {
    if (taken[4]) {
      int handled = 0;
      CuteQCategoryAxisPrivateCall4 call = reinterpret_cast<CuteQCategoryAxisPrivateCall4>(taken[4]);
      call(this, min, max, &handled);
      if (handled) return;
    }
    QValueAxisPrivate::setRange(min, max);
  }

  //  void QValueAxisPrivate::setMin(const QVariant &min)
  void setMin(const QVariant &min) override {
    if (taken[5]) {
      int handled = 0;
      CuteQCategoryAxisPrivateCall5 call = reinterpret_cast<CuteQCategoryAxisPrivateCall5>(taken[5]);
      call(this, &min, &handled);
      if (handled) return;
    }
    QValueAxisPrivate::setMin(min);
  }

  //  void QValueAxisPrivate::setMax(const QVariant &max)
  void setMax(const QVariant &max) override {
    if (taken[6]) {
      int handled = 0;
      CuteQCategoryAxisPrivateCall6 call = reinterpret_cast<CuteQCategoryAxisPrivateCall6>(taken[6]);
      call(this, &max, &handled);
      if (handled) return;
    }
    QValueAxisPrivate::setMax(max);
  }

  //  void QValueAxisPrivate::setRange(const QVariant &min, const QVariant
  //      &max)
  void setRange(const QVariant &min, const QVariant &max) override {
    if (taken[7]) {
      int handled = 0;
      CuteQCategoryAxisPrivateCall7 call = reinterpret_cast<CuteQCategoryAxisPrivateCall7>(taken[7]);
      call(this, &min, &max, &handled);
      if (handled) return;
    }
    QValueAxisPrivate::setRange(min, max);
  }

  //  void QAbstractAxisPrivate::initializeTheme(ChartTheme *theme, bool
  //      forced)
  void initializeTheme(ChartTheme *theme, bool forced) override {
    if (taken[8]) {
      int handled = 0;
      CuteQCategoryAxisPrivateCall8 call = reinterpret_cast<CuteQCategoryAxisPrivateCall8>(taken[8]);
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
      CuteQCategoryAxisPrivateCall9 call = reinterpret_cast<CuteQCategoryAxisPrivateCall9>(taken[9]);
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
      CuteQCategoryAxisPrivateCall10 call = reinterpret_cast<CuteQCategoryAxisPrivateCall10>(taken[10]);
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
      CuteQCategoryAxisPrivateCall11 call = reinterpret_cast<CuteQCategoryAxisPrivateCall11>(taken[11]);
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
      CuteQCategoryAxisPrivateCall12 call = reinterpret_cast<CuteQCategoryAxisPrivateCall12>(taken[12]);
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
      CuteQCategoryAxisPrivateCall13 call = reinterpret_cast<CuteQCategoryAxisPrivateCall13>(taken[13]);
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
      CuteQCategoryAxisPrivateCall14 call = reinterpret_cast<CuteQCategoryAxisPrivateCall14>(taken[14]);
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
      CuteQCategoryAxisPrivateCall15 call = reinterpret_cast<CuteQCategoryAxisPrivateCall15>(taken[15]);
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
      CuteQCategoryAxisPrivateCall16 call = reinterpret_cast<CuteQCategoryAxisPrivateCall16>(taken[16]);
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
    return cuteClassMeta ? cuteClassMeta : QCategoryAxisPrivate::metaObject();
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
    return QCategoryAxisPrivate::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QCategoryAxisPrivate::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK20QCategoryAxisPrivate10metaObjectEv(
    const QCategoryAxisPrivate *self) {
  return self->metaObject();
}

//  void *QCategoryAxisPrivate::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN20QCategoryAxisPrivate11qt_metacastEPKc(
    QCategoryAxisPrivate *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QCategoryAxisPrivate::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN20QCategoryAxisPrivate11qt_metacallEN11QMetaObject4CallEiPPv(
    QCategoryAxisPrivate *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QCategoryAxisPrivate::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN20QCategoryAxisPrivate2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QCategoryAxisPrivate::tr(s, c, n));
}

//  QCategoryAxisPrivate::QCategoryAxisPrivate(QCategoryAxis *q)
extern "C" Q_DECL_EXPORT
QCategoryAxisPrivate *ritual_ZN20QCategoryAxisPrivateC1EP13QCategoryAxis(
    QCategoryAxis *q) {
  return new CuteQCategoryAxisPrivate(q);
}

//  QCategoryAxisPrivate::~QCategoryAxisPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QCategoryAxisPrivateD1Ev(QCategoryAxisPrivate *self) {
  delete self;
}

//  void QCategoryAxisPrivate::initializeGraphics(QGraphicsItem *parent)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QCategoryAxisPrivate18initializeGraphicsEP13QGraphicsItem(
    QCategoryAxisPrivate *self,
    QGraphicsItem *parent) {
  self->initializeGraphics(parent);
}

//  int QCategoryAxisPrivate::ticksCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK20QCategoryAxisPrivate10ticksCountEv(
    const QCategoryAxisPrivate *self) {
  return self->ticksCount();
}

//  QCategoryAxis *QCategoryAxisPrivate::q_func()
extern "C" Q_DECL_EXPORT
QCategoryAxis *ritual_ZN20QCategoryAxisPrivate6q_funcEv(
    QCategoryAxisPrivate *self) {
  return self->q_func();
}

//  const QCategoryAxis *QCategoryAxisPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QCategoryAxis *ritual_ZNK20QCategoryAxisPrivate6q_funcEv(
    const QCategoryAxisPrivate *self) {
  return self->q_func();
}

//  a Python function taken by a CuteQCategoryAxisPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QCategoryAxisPrivate(
    QCategoryAxisPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQCategoryAxisPrivate *>(self)->take(key, call);
}

//  the method list moc wrote for QCategoryAxisPrivate, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QCategoryAxisPrivate() {
  return &QCategoryAxisPrivate::staticMetaObject;
}

//  void QCategoryAxisPrivate::initializeGraphics(QGraphicsItem *parent)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20QCategoryAxisPrivate18initializeGraphicsEP13QGraphicsItem(
    QCategoryAxisPrivate *self,
    QGraphicsItem *parent) {
  self->QCategoryAxisPrivate::initializeGraphics(parent);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  reads the data member QStringList QCategoryAxisPrivate::m_categories
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_20QCategoryAxisPrivate12m_categories(
    QCategoryAxisPrivate *self) {
  return &self->m_categories;
}

//  writes the data member QStringList QCategoryAxisPrivate::m_categories
extern "C" Q_DECL_EXPORT
void ritual_set_20QCategoryAxisPrivate12m_categories(
    QCategoryAxisPrivate *self,
    const QList<QString> *value) {
  self->m_categories = *value;
}

//  reads the data member qreal QCategoryAxisPrivate::m_categoryMinimum
extern "C" Q_DECL_EXPORT
qreal ritual_get_20QCategoryAxisPrivate17m_categoryMinimum(
    QCategoryAxisPrivate *self) {
  return self->m_categoryMinimum;
}

//  writes the data member qreal QCategoryAxisPrivate::m_categoryMinimum
extern "C" Q_DECL_EXPORT
void ritual_set_20QCategoryAxisPrivate17m_categoryMinimum(
    QCategoryAxisPrivate *self,
    qreal value) {
  self->m_categoryMinimum = value;
}

//  reads the data member QCategoryAxis::AxisLabelsPosition
//      QCategoryAxisPrivate::m_labelsPosition
extern "C" Q_DECL_EXPORT
QCategoryAxis::AxisLabelsPosition ritual_get_20QCategoryAxisPrivate16m_labelsPosition(
    QCategoryAxisPrivate *self) {
  return self->m_labelsPosition;
}

//  writes the data member QCategoryAxis::AxisLabelsPosition
//      QCategoryAxisPrivate::m_labelsPosition
extern "C" Q_DECL_EXPORT
void ritual_set_20QCategoryAxisPrivate16m_labelsPosition(
    QCategoryAxisPrivate *self,
    QCategoryAxis::AxisLabelsPosition value) {
  self->m_labelsPosition = value;
}
