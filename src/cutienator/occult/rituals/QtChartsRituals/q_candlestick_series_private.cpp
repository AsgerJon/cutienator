//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/6.12.0/QtCharts/private/qcandlestickseries_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCharts/qchartglobal.h>
#include <QtCharts/6.12.0/QtCharts/private/qchartglobal_p.h>
#if QT_CONFIG(charts_candlestick_chart)
#include <QtCharts/6.12.0/QtCharts/private/qchartglobal_p.h>
#if QT_CONFIG(charts_candlestick_chart)
#include <QtCharts/qcandlestickseries.h>
#endif
#include <QtCharts/QtCharts>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCharts/6.12.0/QtCharts/private/qcandlestickseries_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCharts/qlegendmarker.h>
#if QT_CONFIG(charts_candlestick_chart)
#include <QtCharts/qcandlestickset.h>
#endif
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A QCandlestickSeriesPrivate that Python can take functions over in. Every QCandlestickSeriesPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQCandlestickSeriesPrivateCall0)(const void *, int *);
typedef void (*CuteQCandlestickSeriesPrivateCall1)(const void *, int *);
typedef void (*CuteQCandlestickSeriesPrivateCall2)(const void *, int, ChartTheme *, bool, int *);
typedef void (*CuteQCandlestickSeriesPrivateCall3)(const void *, QGraphicsItem *, int *);
typedef void (*CuteQCandlestickSeriesPrivateCall4)(const void *, int, int, QEasingCurve *, int *);
typedef const QList<QLegendMarker *> * (*CuteQCandlestickSeriesPrivateCall5)(const void *, QLegend *, int *);
typedef int (*CuteQCandlestickSeriesPrivateCall6)(const void *, int, int *);
typedef void * (*CuteQCandlestickSeriesPrivateCall7)(const void *, int, int *);
typedef void (*CuteQCandlestickSeriesPrivateCall8)(const void *, AbstractDomain *, int *);
typedef void (*CuteQCandlestickSeriesPrivateCall9)(const void *, ChartPresenter *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQCandlestickSeriesPrivateCall10)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQCandlestickSeriesPrivateCall11)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQCandlestickSeriesPrivateCall12)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQCandlestickSeriesPrivateCall13)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQCandlestickSeriesPrivateCall14)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQCandlestickSeriesPrivateCall15)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQCandlestickSeriesPrivateCall16)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQCandlestickSeriesPrivate : public QCandlestickSeriesPrivate {
public:
  using QCandlestickSeriesPrivate::QCandlestickSeriesPrivate;
  void *taken[17] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN22QAbstractSeriesPrivate16initializeDomainEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QAbstractSeriesPrivate14initializeAxesEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QAbstractSeriesPrivate15initializeThemeEiP10ChartThemeb")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QAbstractSeriesPrivate18initializeGraphicsEP13QGraphicsItem")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QAbstractSeriesPrivate20initializeAnimationsE6QFlagsIN6QChart15AnimationOptionEEiR12QEasingCurve")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QAbstractSeriesPrivate19createLegendMarkersEP7QLegend")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK22QAbstractSeriesPrivate15defaultAxisTypeEN2Qt11OrientationE")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK22QAbstractSeriesPrivate17createDefaultAxisEN2Qt11OrientationE")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QAbstractSeriesPrivate9setDomainEP14AbstractDomain")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QAbstractSeriesPrivate12setPresenterEP14ChartPresenter")) {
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

  //  void QCandlestickSeriesPrivate::initializeDomain()
  void initializeDomain() override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQCandlestickSeriesPrivateCall0 cuteCall = reinterpret_cast<CuteQCandlestickSeriesPrivateCall0>(taken[0]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QCandlestickSeriesPrivate::initializeDomain();
  }

  //  void QCandlestickSeriesPrivate::initializeAxes()
  void initializeAxes() override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQCandlestickSeriesPrivateCall1 cuteCall = reinterpret_cast<CuteQCandlestickSeriesPrivateCall1>(taken[1]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QCandlestickSeriesPrivate::initializeAxes();
  }

  //  void QCandlestickSeriesPrivate::initializeTheme(int index, ChartTheme
  //      *theme, bool forced)
  void initializeTheme(int index, ChartTheme *theme, bool forced) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQCandlestickSeriesPrivateCall2 cuteCall = reinterpret_cast<CuteQCandlestickSeriesPrivateCall2>(taken[2]);
      cuteCall(this, index, theme, forced, &cuteHandled);
      if (cuteHandled) return;
    }
    QCandlestickSeriesPrivate::initializeTheme(index, theme, forced);
  }

  //  void QCandlestickSeriesPrivate::initializeGraphics(QGraphicsItem
  //      *parent)
  void initializeGraphics(QGraphicsItem *parent) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQCandlestickSeriesPrivateCall3 cuteCall = reinterpret_cast<CuteQCandlestickSeriesPrivateCall3>(taken[3]);
      cuteCall(this, parent, &cuteHandled);
      if (cuteHandled) return;
    }
    QCandlestickSeriesPrivate::initializeGraphics(parent);
  }

  //  void QCandlestickSeriesPrivate::initializeAnimations(QChart::Animatio
  //      nOptions options, int duration, QEasingCurve &curve)
  void initializeAnimations(
      QChart::AnimationOptions options,
      int duration,
      QEasingCurve &curve) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQCandlestickSeriesPrivateCall4 cuteCall = reinterpret_cast<CuteQCandlestickSeriesPrivateCall4>(taken[4]);
      cuteCall(this, static_cast<int>(options.toInt()), duration, &curve, &cuteHandled);
      if (cuteHandled) return;
    }
    QCandlestickSeriesPrivate::initializeAnimations(options, duration, curve);
  }

  //  QList<QLegendMarker *>
  //      QCandlestickSeriesPrivate::createLegendMarkers(QLegend *legend)
  QList<QLegendMarker *> createLegendMarkers(QLegend *legend) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQCandlestickSeriesPrivateCall5 cuteCall = reinterpret_cast<CuteQCandlestickSeriesPrivateCall5>(taken[5]);
      const QList<QLegendMarker *> * cuteGiven = cuteCall(this, legend, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QCandlestickSeriesPrivate::createLegendMarkers(legend);
  }

  //  QAbstractAxis::AxisType
  //      QCandlestickSeriesPrivate::defaultAxisType(Qt::Orientation
  //      orientation) const
  QAbstractAxis::AxisType defaultAxisType(
      Qt::Orientation orientation) const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQCandlestickSeriesPrivateCall6 cuteCall = reinterpret_cast<CuteQCandlestickSeriesPrivateCall6>(taken[6]);
      int cuteGiven = cuteCall(this, static_cast<int>(orientation), &cuteHandled);
      if (cuteHandled) return static_cast<QAbstractAxis::AxisType>(cuteGiven);
    }
    return QCandlestickSeriesPrivate::defaultAxisType(orientation);
  }

  //  QAbstractAxis
  //      *QCandlestickSeriesPrivate::createDefaultAxis(Qt::Orientation
  //      orientation) const
  QAbstractAxis *createDefaultAxis(
      Qt::Orientation orientation) const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQCandlestickSeriesPrivateCall7 cuteCall = reinterpret_cast<CuteQCandlestickSeriesPrivateCall7>(taken[7]);
      void * cuteGiven = cuteCall(this, static_cast<int>(orientation), &cuteHandled);
      if (cuteHandled) return static_cast<QAbstractAxis *>(cuteGiven);
    }
    return QCandlestickSeriesPrivate::createDefaultAxis(orientation);
  }

  //  void QAbstractSeriesPrivate::setDomain(AbstractDomain *domain)
  void setDomain(AbstractDomain *domain) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQCandlestickSeriesPrivateCall8 cuteCall = reinterpret_cast<CuteQCandlestickSeriesPrivateCall8>(taken[8]);
      cuteCall(this, domain, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSeriesPrivate::setDomain(domain);
  }

  //  void QAbstractSeriesPrivate::setPresenter(ChartPresenter *presenter)
  void setPresenter(ChartPresenter *presenter) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQCandlestickSeriesPrivateCall9 cuteCall = reinterpret_cast<CuteQCandlestickSeriesPrivateCall9>(taken[9]);
      cuteCall(this, presenter, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSeriesPrivate::setPresenter(presenter);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQCandlestickSeriesPrivateCall10 cuteCall = reinterpret_cast<CuteQCandlestickSeriesPrivateCall10>(taken[10]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQCandlestickSeriesPrivateCall11 cuteCall = reinterpret_cast<CuteQCandlestickSeriesPrivateCall11>(taken[11]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQCandlestickSeriesPrivateCall12 cuteCall = reinterpret_cast<CuteQCandlestickSeriesPrivateCall12>(taken[12]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQCandlestickSeriesPrivateCall13 cuteCall = reinterpret_cast<CuteQCandlestickSeriesPrivateCall13>(taken[13]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQCandlestickSeriesPrivateCall14 cuteCall = reinterpret_cast<CuteQCandlestickSeriesPrivateCall14>(taken[14]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQCandlestickSeriesPrivateCall15 cuteCall = reinterpret_cast<CuteQCandlestickSeriesPrivateCall15>(taken[15]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQCandlestickSeriesPrivateCall16 cuteCall = reinterpret_cast<CuteQCandlestickSeriesPrivateCall16>(taken[16]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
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
    return cuteClassMeta ? cuteClassMeta : QCandlestickSeriesPrivate::metaObject();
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
    return QCandlestickSeriesPrivate::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QCandlestickSeriesPrivate::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK25QCandlestickSeriesPrivate10metaObjectEv(
    const QCandlestickSeriesPrivate *self) {
  return self->metaObject();
}

//  void *QCandlestickSeriesPrivate::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN25QCandlestickSeriesPrivate11qt_metacastEPKc(
    QCandlestickSeriesPrivate *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QCandlestickSeriesPrivate::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN25QCandlestickSeriesPrivate11qt_metacallEN11QMetaObject4CallEiPPv(
    QCandlestickSeriesPrivate *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QCandlestickSeriesPrivate::tr(const char *s, const char *c, int
//      n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN25QCandlestickSeriesPrivate2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QCandlestickSeriesPrivate::tr(s, c, n));
}

//  QCandlestickSeriesPrivate::QCandlestickSeriesPrivate(QCandlestickSeries
//      *q)
extern "C" Q_DECL_EXPORT
QCandlestickSeriesPrivate *ritual_ZN25QCandlestickSeriesPrivateC1EP18QCandlestickSeries(
    QCandlestickSeries *q) {
  return new CuteQCandlestickSeriesPrivate(q);
}

//  QCandlestickSeriesPrivate::~QCandlestickSeriesPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QCandlestickSeriesPrivateD1Ev(
    QCandlestickSeriesPrivate *self) {
  delete self;
}

//  void QCandlestickSeriesPrivate::initializeDomain()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QCandlestickSeriesPrivate16initializeDomainEv(
    QCandlestickSeriesPrivate *self) {
  self->initializeDomain();
}

//  void QCandlestickSeriesPrivate::initializeAxes()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QCandlestickSeriesPrivate14initializeAxesEv(
    QCandlestickSeriesPrivate *self) {
  self->initializeAxes();
}

//  void QCandlestickSeriesPrivate::initializeTheme(int index, ChartTheme
//      *theme, bool forced)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QCandlestickSeriesPrivate15initializeThemeEiP10ChartThemeb(
    QCandlestickSeriesPrivate *self,
    int index,
    ChartTheme *theme,
    bool forced) {
  self->initializeTheme(index, theme, forced);
}

//  void QCandlestickSeriesPrivate::initializeGraphics(QGraphicsItem *parent)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QCandlestickSeriesPrivate18initializeGraphicsEP13QGraphicsItem(
    QCandlestickSeriesPrivate *self,
    QGraphicsItem *parent) {
  self->initializeGraphics(parent);
}

//  void
//      QCandlestickSeriesPrivate::initializeAnimations(QChart::AnimationOpti
//      ons options, int duration, QEasingCurve &curve)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QCandlestickSeriesPrivate20initializeAnimationsE6QFlagsIN6QChart15AnimationOptionEEiR12QEasingCurve(
    QCandlestickSeriesPrivate *self,
    int options,
    int duration,
    QEasingCurve *curve) {
  self->initializeAnimations(
      QFlags<QChart::AnimationOption>::fromInt(options),
      duration,
      *curve);
}

//  QList<QLegendMarker *>
//      QCandlestickSeriesPrivate::createLegendMarkers(QLegend *legend)
extern "C" Q_DECL_EXPORT
QList<QLegendMarker *> *ritual_ZN25QCandlestickSeriesPrivate19createLegendMarkersEP7QLegend(
    QCandlestickSeriesPrivate *self,
    QLegend *legend) {
  return new QList<QLegendMarker *>(self->createLegendMarkers(legend));
}

//  QAbstractAxis::AxisType
//      QCandlestickSeriesPrivate::defaultAxisType(Qt::Orientation
//      orientation) const
extern "C" Q_DECL_EXPORT
QAbstractAxis::AxisType ritual_ZNK25QCandlestickSeriesPrivate15defaultAxisTypeEN2Qt11OrientationE(
    const QCandlestickSeriesPrivate *self,
    Qt::Orientation orientation) {
  return self->defaultAxisType(orientation);
}

//  QAbstractAxis
//      *QCandlestickSeriesPrivate::createDefaultAxis(Qt::Orientation
//      orientation) const
extern "C" Q_DECL_EXPORT
QAbstractAxis *ritual_ZNK25QCandlestickSeriesPrivate17createDefaultAxisEN2Qt11OrientationE(
    const QCandlestickSeriesPrivate *self,
    Qt::Orientation orientation) {
  return self->createDefaultAxis(orientation);
}

//  bool QCandlestickSeriesPrivate::append(const QList<QCandlestickSet *>
//      &sets)
extern "C" Q_DECL_EXPORT
bool ritual_ZN25QCandlestickSeriesPrivate6appendERK5QListIP15QCandlestickSetE(
    QCandlestickSeriesPrivate *self,
    const QList<QCandlestickSet *> *sets) {
  return self->append(*sets);
}

//  bool QCandlestickSeriesPrivate::remove(const QList<QCandlestickSet *>
//      &sets)
extern "C" Q_DECL_EXPORT
bool ritual_ZN25QCandlestickSeriesPrivate6removeERK5QListIP15QCandlestickSetE(
    QCandlestickSeriesPrivate *self,
    const QList<QCandlestickSet *> *sets) {
  return self->remove(*sets);
}

//  bool QCandlestickSeriesPrivate::insert(int index, QCandlestickSet *set)
extern "C" Q_DECL_EXPORT
bool ritual_ZN25QCandlestickSeriesPrivate6insertEiP15QCandlestickSet(
    QCandlestickSeriesPrivate *self,
    int index,
    QCandlestickSet *set) {
  return self->insert(index, set);
}

//  void QCandlestickSeriesPrivate::clicked(int index, QCandlestickSet *set)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QCandlestickSeriesPrivate7clickedEiP15QCandlestickSet(
    QCandlestickSeriesPrivate *self,
    int index,
    QCandlestickSet *set) {
  self->clicked(index, set);
}

//  void QCandlestickSeriesPrivate::pressed(int index, QCandlestickSet *set)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QCandlestickSeriesPrivate7pressedEiP15QCandlestickSet(
    QCandlestickSeriesPrivate *self,
    int index,
    QCandlestickSet *set) {
  self->pressed(index, set);
}

//  void QCandlestickSeriesPrivate::released(int index, QCandlestickSet *set)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QCandlestickSeriesPrivate8releasedEiP15QCandlestickSet(
    QCandlestickSeriesPrivate *self,
    int index,
    QCandlestickSet *set) {
  self->released(index, set);
}

//  void QCandlestickSeriesPrivate::doubleClicked(int index, QCandlestickSet
//      *set)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QCandlestickSeriesPrivate13doubleClickedEiP15QCandlestickSet(
    QCandlestickSeriesPrivate *self,
    int index,
    QCandlestickSet *set) {
  self->doubleClicked(index, set);
}

//  void QCandlestickSeriesPrivate::updated()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QCandlestickSeriesPrivate7updatedEv(
    QCandlestickSeriesPrivate *self) {
  self->updated();
}

//  void QCandlestickSeriesPrivate::updatedLayout()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QCandlestickSeriesPrivate13updatedLayoutEv(
    QCandlestickSeriesPrivate *self) {
  self->updatedLayout();
}

//  void QCandlestickSeriesPrivate::updatedCandlesticks()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QCandlestickSeriesPrivate19updatedCandlesticksEv(
    QCandlestickSeriesPrivate *self) {
  self->updatedCandlesticks();
}

//  void QCandlestickSeriesPrivate::handleSeriesChange(QAbstractSeries
//      *series)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QCandlestickSeriesPrivate18handleSeriesChangeEP15QAbstractSeries(
    QCandlestickSeriesPrivate *self,
    QAbstractSeries *series) {
  self->handleSeriesChange(series);
}

//  void QCandlestickSeriesPrivate::handleSeriesRemove(QAbstractSeries
//      *series)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QCandlestickSeriesPrivate18handleSeriesRemoveEP15QAbstractSeries(
    QCandlestickSeriesPrivate *self,
    QAbstractSeries *series) {
  self->handleSeriesRemove(series);
}

//  void QCandlestickSeriesPrivate::populateBarCategories(QBarCategoryAxis
//      *axis)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QCandlestickSeriesPrivate21populateBarCategoriesEP16QBarCategoryAxis(
    QCandlestickSeriesPrivate *self,
    QBarCategoryAxis *axis) {
  self->populateBarCategories(axis);
}

//  QCandlestickSeries *QCandlestickSeriesPrivate::q_func()
extern "C" Q_DECL_EXPORT
QCandlestickSeries *ritual_ZN25QCandlestickSeriesPrivate6q_funcEv(
    QCandlestickSeriesPrivate *self) {
  return self->q_func();
}

//  const QCandlestickSeries *QCandlestickSeriesPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QCandlestickSeries *ritual_ZNK25QCandlestickSeriesPrivate6q_funcEv(
    const QCandlestickSeriesPrivate *self) {
  return self->q_func();
}

//  a Python function taken by a CuteQCandlestickSeriesPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QCandlestickSeriesPrivate(
    QCandlestickSeriesPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQCandlestickSeriesPrivate *>(self)->take(key, call);
}

//  the method list moc wrote for QCandlestickSeriesPrivate, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QCandlestickSeriesPrivate() {
  return &QCandlestickSeriesPrivate::staticMetaObject;
}

//  void QCandlestickSeriesPrivate::initializeDomain()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN25QCandlestickSeriesPrivate16initializeDomainEv(
    QCandlestickSeriesPrivate *self) {
  self->QCandlestickSeriesPrivate::initializeDomain();
}

//  void QCandlestickSeriesPrivate::initializeAxes()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN25QCandlestickSeriesPrivate14initializeAxesEv(
    QCandlestickSeriesPrivate *self) {
  self->QCandlestickSeriesPrivate::initializeAxes();
}

//  void QCandlestickSeriesPrivate::initializeTheme(int index, ChartTheme
//      *theme, bool forced)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN25QCandlestickSeriesPrivate15initializeThemeEiP10ChartThemeb(
    QCandlestickSeriesPrivate *self,
    int index,
    ChartTheme *theme,
    bool forced) {
  self->QCandlestickSeriesPrivate::initializeTheme(index, theme, forced);
}

//  void QCandlestickSeriesPrivate::initializeGraphics(QGraphicsItem *parent)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN25QCandlestickSeriesPrivate18initializeGraphicsEP13QGraphicsItem(
    QCandlestickSeriesPrivate *self,
    QGraphicsItem *parent) {
  self->QCandlestickSeriesPrivate::initializeGraphics(parent);
}

//  QAbstractAxis::AxisType
//      QCandlestickSeriesPrivate::defaultAxisType(Qt::Orientation
//      orientation) const
extern "C" Q_DECL_EXPORT
QAbstractAxis::AxisType ritual_own_ZNK25QCandlestickSeriesPrivate15defaultAxisTypeEN2Qt11OrientationE(
    const QCandlestickSeriesPrivate *self,
    Qt::Orientation orientation) {
  return self->QCandlestickSeriesPrivate::defaultAxisType(orientation);
}

//  QAbstractAxis
//      *QCandlestickSeriesPrivate::createDefaultAxis(Qt::Orientation
//      orientation) const
extern "C" Q_DECL_EXPORT
QAbstractAxis *ritual_own_ZNK25QCandlestickSeriesPrivate17createDefaultAxisEN2Qt11OrientationE(
    const QCandlestickSeriesPrivate *self,
    Qt::Orientation orientation) {
  return self->QCandlestickSeriesPrivate::createDefaultAxis(orientation);
}

#endif  // QT_CONFIG(charts_candlestick_chart)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(charts_candlestick_chart)
#include <QtGui/qcolor.h>
#include <QtGui/qbrush.h>
#include <QtGui/qpen.h>

//  reads the data member QList<QCandlestickSet *>
//      QCandlestickSeriesPrivate::m_sets
extern "C" Q_DECL_EXPORT
QList<QCandlestickSet *> *ritual_get_25QCandlestickSeriesPrivate6m_sets(
    QCandlestickSeriesPrivate *self) {
  return &self->m_sets;
}

//  writes the data member QList<QCandlestickSet *>
//      QCandlestickSeriesPrivate::m_sets
extern "C" Q_DECL_EXPORT
void ritual_set_25QCandlestickSeriesPrivate6m_sets(
    QCandlestickSeriesPrivate *self,
    const QList<QCandlestickSet *> *value) {
  self->m_sets = *value;
}

//  reads the data member qreal
//      QCandlestickSeriesPrivate::m_maximumColumnWidth
extern "C" Q_DECL_EXPORT
qreal ritual_get_25QCandlestickSeriesPrivate20m_maximumColumnWidth(
    QCandlestickSeriesPrivate *self) {
  return self->m_maximumColumnWidth;
}

//  writes the data member qreal
//      QCandlestickSeriesPrivate::m_maximumColumnWidth
extern "C" Q_DECL_EXPORT
void ritual_set_25QCandlestickSeriesPrivate20m_maximumColumnWidth(
    QCandlestickSeriesPrivate *self,
    qreal value) {
  self->m_maximumColumnWidth = value;
}

//  reads the data member qreal
//      QCandlestickSeriesPrivate::m_minimumColumnWidth
extern "C" Q_DECL_EXPORT
qreal ritual_get_25QCandlestickSeriesPrivate20m_minimumColumnWidth(
    QCandlestickSeriesPrivate *self) {
  return self->m_minimumColumnWidth;
}

//  writes the data member qreal
//      QCandlestickSeriesPrivate::m_minimumColumnWidth
extern "C" Q_DECL_EXPORT
void ritual_set_25QCandlestickSeriesPrivate20m_minimumColumnWidth(
    QCandlestickSeriesPrivate *self,
    qreal value) {
  self->m_minimumColumnWidth = value;
}

//  reads the data member qreal QCandlestickSeriesPrivate::m_bodyWidth
extern "C" Q_DECL_EXPORT
qreal ritual_get_25QCandlestickSeriesPrivate11m_bodyWidth(
    QCandlestickSeriesPrivate *self) {
  return self->m_bodyWidth;
}

//  writes the data member qreal QCandlestickSeriesPrivate::m_bodyWidth
extern "C" Q_DECL_EXPORT
void ritual_set_25QCandlestickSeriesPrivate11m_bodyWidth(
    QCandlestickSeriesPrivate *self,
    qreal value) {
  self->m_bodyWidth = value;
}

//  reads the data member bool
//      QCandlestickSeriesPrivate::m_bodyOutlineVisible
extern "C" Q_DECL_EXPORT
bool ritual_get_25QCandlestickSeriesPrivate20m_bodyOutlineVisible(
    QCandlestickSeriesPrivate *self) {
  return self->m_bodyOutlineVisible;
}

//  writes the data member bool
//      QCandlestickSeriesPrivate::m_bodyOutlineVisible
extern "C" Q_DECL_EXPORT
void ritual_set_25QCandlestickSeriesPrivate20m_bodyOutlineVisible(
    QCandlestickSeriesPrivate *self,
    bool value) {
  self->m_bodyOutlineVisible = value;
}

//  reads the data member qreal QCandlestickSeriesPrivate::m_capsWidth
extern "C" Q_DECL_EXPORT
qreal ritual_get_25QCandlestickSeriesPrivate11m_capsWidth(
    QCandlestickSeriesPrivate *self) {
  return self->m_capsWidth;
}

//  writes the data member qreal QCandlestickSeriesPrivate::m_capsWidth
extern "C" Q_DECL_EXPORT
void ritual_set_25QCandlestickSeriesPrivate11m_capsWidth(
    QCandlestickSeriesPrivate *self,
    qreal value) {
  self->m_capsWidth = value;
}

//  reads the data member bool QCandlestickSeriesPrivate::m_capsVisible
extern "C" Q_DECL_EXPORT
bool ritual_get_25QCandlestickSeriesPrivate13m_capsVisible(
    QCandlestickSeriesPrivate *self) {
  return self->m_capsVisible;
}

//  writes the data member bool QCandlestickSeriesPrivate::m_capsVisible
extern "C" Q_DECL_EXPORT
void ritual_set_25QCandlestickSeriesPrivate13m_capsVisible(
    QCandlestickSeriesPrivate *self,
    bool value) {
  self->m_capsVisible = value;
}

//  reads the data member QColor QCandlestickSeriesPrivate::m_increasingColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_25QCandlestickSeriesPrivate17m_increasingColor(
    QCandlestickSeriesPrivate *self) {
  return &self->m_increasingColor;
}

//  writes the data member QColor
//      QCandlestickSeriesPrivate::m_increasingColor
extern "C" Q_DECL_EXPORT
void ritual_set_25QCandlestickSeriesPrivate17m_increasingColor(
    QCandlestickSeriesPrivate *self,
    const QColor *value) {
  self->m_increasingColor = *value;
}

//  reads the data member QColor QCandlestickSeriesPrivate::m_decreasingColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_25QCandlestickSeriesPrivate17m_decreasingColor(
    QCandlestickSeriesPrivate *self) {
  return &self->m_decreasingColor;
}

//  writes the data member QColor
//      QCandlestickSeriesPrivate::m_decreasingColor
extern "C" Q_DECL_EXPORT
void ritual_set_25QCandlestickSeriesPrivate17m_decreasingColor(
    QCandlestickSeriesPrivate *self,
    const QColor *value) {
  self->m_decreasingColor = *value;
}

//  reads the data member bool
//      QCandlestickSeriesPrivate::m_customIncreasingColor
extern "C" Q_DECL_EXPORT
bool ritual_get_25QCandlestickSeriesPrivate23m_customIncreasingColor(
    QCandlestickSeriesPrivate *self) {
  return self->m_customIncreasingColor;
}

//  writes the data member bool
//      QCandlestickSeriesPrivate::m_customIncreasingColor
extern "C" Q_DECL_EXPORT
void ritual_set_25QCandlestickSeriesPrivate23m_customIncreasingColor(
    QCandlestickSeriesPrivate *self,
    bool value) {
  self->m_customIncreasingColor = value;
}

//  reads the data member bool
//      QCandlestickSeriesPrivate::m_customDecreasingColor
extern "C" Q_DECL_EXPORT
bool ritual_get_25QCandlestickSeriesPrivate23m_customDecreasingColor(
    QCandlestickSeriesPrivate *self) {
  return self->m_customDecreasingColor;
}

//  writes the data member bool
//      QCandlestickSeriesPrivate::m_customDecreasingColor
extern "C" Q_DECL_EXPORT
void ritual_set_25QCandlestickSeriesPrivate23m_customDecreasingColor(
    QCandlestickSeriesPrivate *self,
    bool value) {
  self->m_customDecreasingColor = value;
}

//  reads the data member QBrush QCandlestickSeriesPrivate::m_brush
extern "C" Q_DECL_EXPORT
QBrush *ritual_get_25QCandlestickSeriesPrivate7m_brush(
    QCandlestickSeriesPrivate *self) {
  return &self->m_brush;
}

//  writes the data member QBrush QCandlestickSeriesPrivate::m_brush
extern "C" Q_DECL_EXPORT
void ritual_set_25QCandlestickSeriesPrivate7m_brush(
    QCandlestickSeriesPrivate *self,
    const QBrush *value) {
  self->m_brush = *value;
}

//  reads the data member QPen QCandlestickSeriesPrivate::m_pen
extern "C" Q_DECL_EXPORT
QPen *ritual_get_25QCandlestickSeriesPrivate5m_pen(
    QCandlestickSeriesPrivate *self) {
  return &self->m_pen;
}

//  writes the data member QPen QCandlestickSeriesPrivate::m_pen
extern "C" Q_DECL_EXPORT
void ritual_set_25QCandlestickSeriesPrivate5m_pen(
    QCandlestickSeriesPrivate *self,
    const QPen *value) {
  self->m_pen = *value;
}

//  reads the data member CandlestickAnimation *
//      QCandlestickSeriesPrivate::m_animation
extern "C" Q_DECL_EXPORT
CandlestickAnimation *ritual_get_25QCandlestickSeriesPrivate11m_animation(
    QCandlestickSeriesPrivate *self) {
  return self->m_animation;
}

//  writes the data member CandlestickAnimation *
//      QCandlestickSeriesPrivate::m_animation
extern "C" Q_DECL_EXPORT
void ritual_set_25QCandlestickSeriesPrivate11m_animation(
    QCandlestickSeriesPrivate *self,
    CandlestickAnimation *value) {
  self->m_animation = value;
}

#endif  // QT_CONFIG(charts_candlestick_chart)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(charts_candlestick_chart)

//  void
//      QCandlestickSeriesPrivate::initializeAnimations(QChart::AnimationOpti
//      ons options, int duration, QEasingCurve &curve)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN25QCandlestickSeriesPrivate20initializeAnimationsE6QFlagsIN6QChart15AnimationOptionEEiR12QEasingCurve(
    QCandlestickSeriesPrivate *self,
    int options,
    int duration,
    QEasingCurve *curve) {
  self->QCandlestickSeriesPrivate::initializeAnimations(
      QFlags<QChart::AnimationOption>::fromInt(options),
      duration,
      *curve);
}

#endif  // QT_CONFIG(charts_candlestick_chart)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(charts_candlestick_chart)

//  QList<QLegendMarker *>
//      QCandlestickSeriesPrivate::createLegendMarkers(QLegend *legend)
extern "C" Q_DECL_EXPORT
QList<QLegendMarker *> *ritual_own_ZN25QCandlestickSeriesPrivate19createLegendMarkersEP7QLegend(
    QCandlestickSeriesPrivate *self,
    QLegend *legend) {
  return new QList<QLegendMarker *>(
      self->QCandlestickSeriesPrivate::createLegendMarkers(
          legend));
}

#endif  // QT_CONFIG(charts_candlestick_chart)
