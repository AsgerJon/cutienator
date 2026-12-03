//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/6.12.0/QtCharts/private/qboxplotseries_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCharts/qchartglobal.h>
#include <QtCharts/6.12.0/QtCharts/private/qchartglobal_p.h>
#if QT_CONFIG(charts_boxplot_chart)
#include <QtCharts/6.12.0/QtCharts/private/qchartglobal_p.h>
#if QT_CONFIG(charts_boxplot_chart)
#include <QtCharts/qboxplotseries.h>
#endif
#include <QtCharts/QtCharts>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCharts/6.12.0/QtCharts/private/qboxplotseries_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCharts/qlegendmarker.h>
#if QT_CONFIG(charts_boxplot_chart)
#include <QtCharts/qboxset.h>
#endif
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A QBoxPlotSeriesPrivate that Python can take functions over in. Every QBoxPlotSeriesPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQBoxPlotSeriesPrivateCall0)(const void *, QGraphicsItem *, int *);
typedef void (*CuteQBoxPlotSeriesPrivateCall1)(const void *, int *);
typedef void (*CuteQBoxPlotSeriesPrivateCall2)(const void *, int *);
typedef void (*CuteQBoxPlotSeriesPrivateCall3)(const void *, int, int, QEasingCurve *, int *);
typedef void (*CuteQBoxPlotSeriesPrivateCall4)(const void *, int, ChartTheme *, bool, int *);
typedef const QList<QLegendMarker *> * (*CuteQBoxPlotSeriesPrivateCall5)(const void *, QLegend *, int *);
typedef int (*CuteQBoxPlotSeriesPrivateCall6)(const void *, int, int *);
typedef void * (*CuteQBoxPlotSeriesPrivateCall7)(const void *, int, int *);
typedef void (*CuteQBoxPlotSeriesPrivateCall8)(const void *, AbstractDomain *, int *);
typedef void (*CuteQBoxPlotSeriesPrivateCall9)(const void *, ChartPresenter *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQBoxPlotSeriesPrivateCall10)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQBoxPlotSeriesPrivateCall11)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBoxPlotSeriesPrivateCall12)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBoxPlotSeriesPrivateCall13)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBoxPlotSeriesPrivateCall14)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBoxPlotSeriesPrivateCall15)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBoxPlotSeriesPrivateCall16)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQBoxPlotSeriesPrivate : public QBoxPlotSeriesPrivate {
public:
  using QBoxPlotSeriesPrivate::QBoxPlotSeriesPrivate;
  void *taken[17] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN22QAbstractSeriesPrivate18initializeGraphicsEP13QGraphicsItem")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QAbstractSeriesPrivate16initializeDomainEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QAbstractSeriesPrivate14initializeAxesEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QAbstractSeriesPrivate20initializeAnimationsE6QFlagsIN6QChart15AnimationOptionEEiR12QEasingCurve")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QAbstractSeriesPrivate15initializeThemeEiP10ChartThemeb")) {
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

  //  void QBoxPlotSeriesPrivate::initializeGraphics(QGraphicsItem *parent)
  void initializeGraphics(QGraphicsItem *parent) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQBoxPlotSeriesPrivateCall0 cuteCall = reinterpret_cast<CuteQBoxPlotSeriesPrivateCall0>(taken[0]);
      cuteCall(this, parent, &cuteHandled);
      if (cuteHandled) return;
    }
    QBoxPlotSeriesPrivate::initializeGraphics(parent);
  }

  //  void QBoxPlotSeriesPrivate::initializeDomain()
  void initializeDomain() override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQBoxPlotSeriesPrivateCall1 cuteCall = reinterpret_cast<CuteQBoxPlotSeriesPrivateCall1>(taken[1]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QBoxPlotSeriesPrivate::initializeDomain();
  }

  //  void QBoxPlotSeriesPrivate::initializeAxes()
  void initializeAxes() override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQBoxPlotSeriesPrivateCall2 cuteCall = reinterpret_cast<CuteQBoxPlotSeriesPrivateCall2>(taken[2]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QBoxPlotSeriesPrivate::initializeAxes();
  }

  //  void
  //      QBoxPlotSeriesPrivate::initializeAnimations(QChart::AnimationOpti
  //      ons options, int duration, QEasingCurve &curve)
  void initializeAnimations(
      QChart::AnimationOptions options,
      int duration,
      QEasingCurve &curve) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQBoxPlotSeriesPrivateCall3 cuteCall = reinterpret_cast<CuteQBoxPlotSeriesPrivateCall3>(taken[3]);
      cuteCall(this, static_cast<int>(options.toInt()), duration, &curve, &cuteHandled);
      if (cuteHandled) return;
    }
    QBoxPlotSeriesPrivate::initializeAnimations(options, duration, curve);
  }

  //  void QBoxPlotSeriesPrivate::initializeTheme(int index, ChartTheme
  //      *theme, bool forced)
  void initializeTheme(int index, ChartTheme *theme, bool forced) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQBoxPlotSeriesPrivateCall4 cuteCall = reinterpret_cast<CuteQBoxPlotSeriesPrivateCall4>(taken[4]);
      cuteCall(this, index, theme, forced, &cuteHandled);
      if (cuteHandled) return;
    }
    QBoxPlotSeriesPrivate::initializeTheme(index, theme, forced);
  }

  //  QList<QLegendMarker *>
  //      QBoxPlotSeriesPrivate::createLegendMarkers(QLegend *legend)
  QList<QLegendMarker *> createLegendMarkers(QLegend *legend) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQBoxPlotSeriesPrivateCall5 cuteCall = reinterpret_cast<CuteQBoxPlotSeriesPrivateCall5>(taken[5]);
      const QList<QLegendMarker *> * cuteGiven = cuteCall(this, legend, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QBoxPlotSeriesPrivate::createLegendMarkers(legend);
  }

  //  QAbstractAxis::AxisType
  //      QBoxPlotSeriesPrivate::defaultAxisType(Qt::Orientation
  //      orientation) const
  QAbstractAxis::AxisType defaultAxisType(
      Qt::Orientation orientation) const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQBoxPlotSeriesPrivateCall6 cuteCall = reinterpret_cast<CuteQBoxPlotSeriesPrivateCall6>(taken[6]);
      int cuteGiven = cuteCall(this, static_cast<int>(orientation), &cuteHandled);
      if (cuteHandled) return static_cast<QAbstractAxis::AxisType>(cuteGiven);
    }
    return QBoxPlotSeriesPrivate::defaultAxisType(orientation);
  }

  //  QAbstractAxis
  //      *QBoxPlotSeriesPrivate::createDefaultAxis(Qt::Orientation
  //      orientation) const
  QAbstractAxis *createDefaultAxis(
      Qt::Orientation orientation) const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQBoxPlotSeriesPrivateCall7 cuteCall = reinterpret_cast<CuteQBoxPlotSeriesPrivateCall7>(taken[7]);
      void * cuteGiven = cuteCall(this, static_cast<int>(orientation), &cuteHandled);
      if (cuteHandled) return static_cast<QAbstractAxis *>(cuteGiven);
    }
    return QBoxPlotSeriesPrivate::createDefaultAxis(orientation);
  }

  //  void QAbstractSeriesPrivate::setDomain(AbstractDomain *domain)
  void setDomain(AbstractDomain *domain) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQBoxPlotSeriesPrivateCall8 cuteCall = reinterpret_cast<CuteQBoxPlotSeriesPrivateCall8>(taken[8]);
      cuteCall(this, domain, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSeriesPrivate::setDomain(domain);
  }

  //  void QAbstractSeriesPrivate::setPresenter(ChartPresenter *presenter)
  void setPresenter(ChartPresenter *presenter) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQBoxPlotSeriesPrivateCall9 cuteCall = reinterpret_cast<CuteQBoxPlotSeriesPrivateCall9>(taken[9]);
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
      CuteQBoxPlotSeriesPrivateCall10 cuteCall = reinterpret_cast<CuteQBoxPlotSeriesPrivateCall10>(taken[10]);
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
      CuteQBoxPlotSeriesPrivateCall11 cuteCall = reinterpret_cast<CuteQBoxPlotSeriesPrivateCall11>(taken[11]);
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
      CuteQBoxPlotSeriesPrivateCall12 cuteCall = reinterpret_cast<CuteQBoxPlotSeriesPrivateCall12>(taken[12]);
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
      CuteQBoxPlotSeriesPrivateCall13 cuteCall = reinterpret_cast<CuteQBoxPlotSeriesPrivateCall13>(taken[13]);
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
      CuteQBoxPlotSeriesPrivateCall14 cuteCall = reinterpret_cast<CuteQBoxPlotSeriesPrivateCall14>(taken[14]);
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
      CuteQBoxPlotSeriesPrivateCall15 cuteCall = reinterpret_cast<CuteQBoxPlotSeriesPrivateCall15>(taken[15]);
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
      CuteQBoxPlotSeriesPrivateCall16 cuteCall = reinterpret_cast<CuteQBoxPlotSeriesPrivateCall16>(taken[16]);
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
    return cuteClassMeta ? cuteClassMeta : QBoxPlotSeriesPrivate::metaObject();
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
    return QBoxPlotSeriesPrivate::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QBoxPlotSeriesPrivate::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK21QBoxPlotSeriesPrivate10metaObjectEv(
    const QBoxPlotSeriesPrivate *self) {
  return self->metaObject();
}

//  void *QBoxPlotSeriesPrivate::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN21QBoxPlotSeriesPrivate11qt_metacastEPKc(
    QBoxPlotSeriesPrivate *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QBoxPlotSeriesPrivate::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN21QBoxPlotSeriesPrivate11qt_metacallEN11QMetaObject4CallEiPPv(
    QBoxPlotSeriesPrivate *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QBoxPlotSeriesPrivate::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN21QBoxPlotSeriesPrivate2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QBoxPlotSeriesPrivate::tr(s, c, n));
}

//  QBoxPlotSeriesPrivate::QBoxPlotSeriesPrivate(QBoxPlotSeries *q)
extern "C" Q_DECL_EXPORT
QBoxPlotSeriesPrivate *ritual_ZN21QBoxPlotSeriesPrivateC1EP14QBoxPlotSeries(
    QBoxPlotSeries *q) {
  return new CuteQBoxPlotSeriesPrivate(q);
}

//  QBoxPlotSeriesPrivate::~QBoxPlotSeriesPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QBoxPlotSeriesPrivateD1Ev(QBoxPlotSeriesPrivate *self) {
  delete self;
}

//  void QBoxPlotSeriesPrivate::initializeGraphics(QGraphicsItem *parent)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QBoxPlotSeriesPrivate18initializeGraphicsEP13QGraphicsItem(
    QBoxPlotSeriesPrivate *self,
    QGraphicsItem *parent) {
  self->initializeGraphics(parent);
}

//  void QBoxPlotSeriesPrivate::initializeDomain()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QBoxPlotSeriesPrivate16initializeDomainEv(
    QBoxPlotSeriesPrivate *self) {
  self->initializeDomain();
}

//  void QBoxPlotSeriesPrivate::initializeAxes()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QBoxPlotSeriesPrivate14initializeAxesEv(
    QBoxPlotSeriesPrivate *self) {
  self->initializeAxes();
}

//  void QBoxPlotSeriesPrivate::initializeAnimations(QChart::AnimationOptions
//      options, int duration, QEasingCurve &curve)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QBoxPlotSeriesPrivate20initializeAnimationsE6QFlagsIN6QChart15AnimationOptionEEiR12QEasingCurve(
    QBoxPlotSeriesPrivate *self,
    int options,
    int duration,
    QEasingCurve *curve) {
  self->initializeAnimations(
      QFlags<QChart::AnimationOption>::fromInt(options),
      duration,
      *curve);
}

//  void QBoxPlotSeriesPrivate::initializeTheme(int index, ChartTheme *theme,
//      bool forced)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QBoxPlotSeriesPrivate15initializeThemeEiP10ChartThemeb(
    QBoxPlotSeriesPrivate *self,
    int index,
    ChartTheme *theme,
    bool forced) {
  self->initializeTheme(index, theme, forced);
}

//  QList<QLegendMarker *> QBoxPlotSeriesPrivate::createLegendMarkers(QLegend
//      *legend)
extern "C" Q_DECL_EXPORT
QList<QLegendMarker *> *ritual_ZN21QBoxPlotSeriesPrivate19createLegendMarkersEP7QLegend(
    QBoxPlotSeriesPrivate *self,
    QLegend *legend) {
  return new QList<QLegendMarker *>(self->createLegendMarkers(legend));
}

//  QAbstractAxis::AxisType
//      QBoxPlotSeriesPrivate::defaultAxisType(Qt::Orientation orientation)
//      const
extern "C" Q_DECL_EXPORT
QAbstractAxis::AxisType ritual_ZNK21QBoxPlotSeriesPrivate15defaultAxisTypeEN2Qt11OrientationE(
    const QBoxPlotSeriesPrivate *self,
    Qt::Orientation orientation) {
  return self->defaultAxisType(orientation);
}

//  QAbstractAxis *QBoxPlotSeriesPrivate::createDefaultAxis(Qt::Orientation
//      orientation) const
extern "C" Q_DECL_EXPORT
QAbstractAxis *ritual_ZNK21QBoxPlotSeriesPrivate17createDefaultAxisEN2Qt11OrientationE(
    const QBoxPlotSeriesPrivate *self,
    Qt::Orientation orientation) {
  return self->createDefaultAxis(orientation);
}

//  bool QBoxPlotSeriesPrivate::append(QBoxSet *set)
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QBoxPlotSeriesPrivate6appendEP7QBoxSet(
    QBoxPlotSeriesPrivate *self,
    QBoxSet *set) {
  return self->append(set);
}

//  bool QBoxPlotSeriesPrivate::remove(QBoxSet *set)
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QBoxPlotSeriesPrivate6removeEP7QBoxSet(
    QBoxPlotSeriesPrivate *self,
    QBoxSet *set) {
  return self->remove(set);
}

//  bool QBoxPlotSeriesPrivate::append(const QList<QBoxSet *> &sets)
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QBoxPlotSeriesPrivate6appendERK5QListIP7QBoxSetE(
    QBoxPlotSeriesPrivate *self,
    const QList<QBoxSet *> *sets) {
  return self->append(*sets);
}

//  bool QBoxPlotSeriesPrivate::remove(const QList<QBoxSet *> &sets)
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QBoxPlotSeriesPrivate6removeERK5QListIP7QBoxSetE(
    QBoxPlotSeriesPrivate *self,
    const QList<QBoxSet *> *sets) {
  return self->remove(*sets);
}

//  bool QBoxPlotSeriesPrivate::insert(int index, QBoxSet *set)
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QBoxPlotSeriesPrivate6insertEiP7QBoxSet(
    QBoxPlotSeriesPrivate *self,
    int index,
    QBoxSet *set) {
  return self->insert(index, set);
}

//  QBoxSet *QBoxPlotSeriesPrivate::boxSetAt(int index)
extern "C" Q_DECL_EXPORT
QBoxSet *ritual_ZN21QBoxPlotSeriesPrivate8boxSetAtEi(
    QBoxPlotSeriesPrivate *self,
    int index) {
  return self->boxSetAt(index);
}

//  qreal QBoxPlotSeriesPrivate::max()
extern "C" Q_DECL_EXPORT
qreal ritual_ZN21QBoxPlotSeriesPrivate3maxEv(QBoxPlotSeriesPrivate *self) {
  return self->max();
}

//  qreal QBoxPlotSeriesPrivate::min()
extern "C" Q_DECL_EXPORT
qreal ritual_ZN21QBoxPlotSeriesPrivate3minEv(QBoxPlotSeriesPrivate *self) {
  return self->min();
}

//  void QBoxPlotSeriesPrivate::populateCategories(QBarCategoryAxis *axis)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QBoxPlotSeriesPrivate18populateCategoriesEP16QBarCategoryAxis(
    QBoxPlotSeriesPrivate *self,
    QBarCategoryAxis *axis) {
  self->populateCategories(axis);
}

//  void QBoxPlotSeriesPrivate::updated()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QBoxPlotSeriesPrivate7updatedEv(
    QBoxPlotSeriesPrivate *self) {
  self->updated();
}

//  void QBoxPlotSeriesPrivate::clicked(int index, QBoxSet *barset)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QBoxPlotSeriesPrivate7clickedEiP7QBoxSet(
    QBoxPlotSeriesPrivate *self,
    int index,
    QBoxSet *barset) {
  self->clicked(index, barset);
}

//  void QBoxPlotSeriesPrivate::pressed(int index, QBoxSet *barset)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QBoxPlotSeriesPrivate7pressedEiP7QBoxSet(
    QBoxPlotSeriesPrivate *self,
    int index,
    QBoxSet *barset) {
  self->pressed(index, barset);
}

//  void QBoxPlotSeriesPrivate::released(int index, QBoxSet *barset)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QBoxPlotSeriesPrivate8releasedEiP7QBoxSet(
    QBoxPlotSeriesPrivate *self,
    int index,
    QBoxSet *barset) {
  self->released(index, barset);
}

//  void QBoxPlotSeriesPrivate::doubleClicked(int index, QBoxSet *barset)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QBoxPlotSeriesPrivate13doubleClickedEiP7QBoxSet(
    QBoxPlotSeriesPrivate *self,
    int index,
    QBoxSet *barset) {
  self->doubleClicked(index, barset);
}

//  void QBoxPlotSeriesPrivate::updatedBoxes()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QBoxPlotSeriesPrivate12updatedBoxesEv(
    QBoxPlotSeriesPrivate *self) {
  self->updatedBoxes();
}

//  void QBoxPlotSeriesPrivate::updatedLayout()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QBoxPlotSeriesPrivate13updatedLayoutEv(
    QBoxPlotSeriesPrivate *self) {
  self->updatedLayout();
}

//  void QBoxPlotSeriesPrivate::restructuredBoxes()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QBoxPlotSeriesPrivate17restructuredBoxesEv(
    QBoxPlotSeriesPrivate *self) {
  self->restructuredBoxes();
}

//  void QBoxPlotSeriesPrivate::handleSeriesChange(QAbstractSeries *series)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QBoxPlotSeriesPrivate18handleSeriesChangeEP15QAbstractSeries(
    QBoxPlotSeriesPrivate *self,
    QAbstractSeries *series) {
  self->handleSeriesChange(series);
}

//  void QBoxPlotSeriesPrivate::handleSeriesRemove(QAbstractSeries *series)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QBoxPlotSeriesPrivate18handleSeriesRemoveEP15QAbstractSeries(
    QBoxPlotSeriesPrivate *self,
    QAbstractSeries *series) {
  self->handleSeriesRemove(series);
}

//  QBoxPlotSeries *QBoxPlotSeriesPrivate::q_func()
extern "C" Q_DECL_EXPORT
QBoxPlotSeries *ritual_ZN21QBoxPlotSeriesPrivate6q_funcEv(
    QBoxPlotSeriesPrivate *self) {
  return self->q_func();
}

//  const QBoxPlotSeries *QBoxPlotSeriesPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QBoxPlotSeries *ritual_ZNK21QBoxPlotSeriesPrivate6q_funcEv(
    const QBoxPlotSeriesPrivate *self) {
  return self->q_func();
}

//  a Python function taken by a CuteQBoxPlotSeriesPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QBoxPlotSeriesPrivate(
    QBoxPlotSeriesPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQBoxPlotSeriesPrivate *>(self)->take(key, call);
}

//  the method list moc wrote for QBoxPlotSeriesPrivate, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QBoxPlotSeriesPrivate() {
  return &QBoxPlotSeriesPrivate::staticMetaObject;
}

//  void QBoxPlotSeriesPrivate::initializeGraphics(QGraphicsItem *parent)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN21QBoxPlotSeriesPrivate18initializeGraphicsEP13QGraphicsItem(
    QBoxPlotSeriesPrivate *self,
    QGraphicsItem *parent) {
  self->QBoxPlotSeriesPrivate::initializeGraphics(parent);
}

//  void QBoxPlotSeriesPrivate::initializeDomain()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN21QBoxPlotSeriesPrivate16initializeDomainEv(
    QBoxPlotSeriesPrivate *self) {
  self->QBoxPlotSeriesPrivate::initializeDomain();
}

//  void QBoxPlotSeriesPrivate::initializeAxes()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN21QBoxPlotSeriesPrivate14initializeAxesEv(
    QBoxPlotSeriesPrivate *self) {
  self->QBoxPlotSeriesPrivate::initializeAxes();
}

//  void QBoxPlotSeriesPrivate::initializeTheme(int index, ChartTheme *theme,
//      bool forced)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN21QBoxPlotSeriesPrivate15initializeThemeEiP10ChartThemeb(
    QBoxPlotSeriesPrivate *self,
    int index,
    ChartTheme *theme,
    bool forced) {
  self->QBoxPlotSeriesPrivate::initializeTheme(index, theme, forced);
}

//  QAbstractAxis::AxisType
//      QBoxPlotSeriesPrivate::defaultAxisType(Qt::Orientation orientation)
//      const
extern "C" Q_DECL_EXPORT
QAbstractAxis::AxisType ritual_own_ZNK21QBoxPlotSeriesPrivate15defaultAxisTypeEN2Qt11OrientationE(
    const QBoxPlotSeriesPrivate *self,
    Qt::Orientation orientation) {
  return self->QBoxPlotSeriesPrivate::defaultAxisType(orientation);
}

//  QAbstractAxis *QBoxPlotSeriesPrivate::createDefaultAxis(Qt::Orientation
//      orientation) const
extern "C" Q_DECL_EXPORT
QAbstractAxis *ritual_own_ZNK21QBoxPlotSeriesPrivate17createDefaultAxisEN2Qt11OrientationE(
    const QBoxPlotSeriesPrivate *self,
    Qt::Orientation orientation) {
  return self->QBoxPlotSeriesPrivate::createDefaultAxis(orientation);
}

#endif  // QT_CONFIG(charts_boxplot_chart)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(charts_boxplot_chart)
#include <QtGui/qpen.h>
#include <QtGui/qbrush.h>

//  reads the data member QList<QBoxSet *> QBoxPlotSeriesPrivate::m_boxSets
extern "C" Q_DECL_EXPORT
QList<QBoxSet *> *ritual_get_21QBoxPlotSeriesPrivate9m_boxSets(
    QBoxPlotSeriesPrivate *self) {
  return &self->m_boxSets;
}

//  writes the data member QList<QBoxSet *> QBoxPlotSeriesPrivate::m_boxSets
extern "C" Q_DECL_EXPORT
void ritual_set_21QBoxPlotSeriesPrivate9m_boxSets(
    QBoxPlotSeriesPrivate *self,
    const QList<QBoxSet *> *value) {
  self->m_boxSets = *value;
}

//  reads the data member QPen QBoxPlotSeriesPrivate::m_pen
extern "C" Q_DECL_EXPORT
QPen *ritual_get_21QBoxPlotSeriesPrivate5m_pen(QBoxPlotSeriesPrivate *self) {
  return &self->m_pen;
}

//  writes the data member QPen QBoxPlotSeriesPrivate::m_pen
extern "C" Q_DECL_EXPORT
void ritual_set_21QBoxPlotSeriesPrivate5m_pen(
    QBoxPlotSeriesPrivate *self,
    const QPen *value) {
  self->m_pen = *value;
}

//  reads the data member QBrush QBoxPlotSeriesPrivate::m_brush
extern "C" Q_DECL_EXPORT
QBrush *ritual_get_21QBoxPlotSeriesPrivate7m_brush(
    QBoxPlotSeriesPrivate *self) {
  return &self->m_brush;
}

//  writes the data member QBrush QBoxPlotSeriesPrivate::m_brush
extern "C" Q_DECL_EXPORT
void ritual_set_21QBoxPlotSeriesPrivate7m_brush(
    QBoxPlotSeriesPrivate *self,
    const QBrush *value) {
  self->m_brush = *value;
}

//  reads the data member bool QBoxPlotSeriesPrivate::m_boxOutlineVisible
extern "C" Q_DECL_EXPORT
bool ritual_get_21QBoxPlotSeriesPrivate19m_boxOutlineVisible(
    QBoxPlotSeriesPrivate *self) {
  return self->m_boxOutlineVisible;
}

//  writes the data member bool QBoxPlotSeriesPrivate::m_boxOutlineVisible
extern "C" Q_DECL_EXPORT
void ritual_set_21QBoxPlotSeriesPrivate19m_boxOutlineVisible(
    QBoxPlotSeriesPrivate *self,
    bool value) {
  self->m_boxOutlineVisible = value;
}

//  reads the data member int QBoxPlotSeriesPrivate::m_index
extern "C" Q_DECL_EXPORT
int ritual_get_21QBoxPlotSeriesPrivate7m_index(QBoxPlotSeriesPrivate *self) {
  return self->m_index;
}

//  writes the data member int QBoxPlotSeriesPrivate::m_index
extern "C" Q_DECL_EXPORT
void ritual_set_21QBoxPlotSeriesPrivate7m_index(
    QBoxPlotSeriesPrivate *self,
    int value) {
  self->m_index = value;
}

//  reads the data member BoxPlotAnimation *
//      QBoxPlotSeriesPrivate::m_animation
extern "C" Q_DECL_EXPORT
BoxPlotAnimation *ritual_get_21QBoxPlotSeriesPrivate11m_animation(
    QBoxPlotSeriesPrivate *self) {
  return self->m_animation;
}

//  writes the data member BoxPlotAnimation *
//      QBoxPlotSeriesPrivate::m_animation
extern "C" Q_DECL_EXPORT
void ritual_set_21QBoxPlotSeriesPrivate11m_animation(
    QBoxPlotSeriesPrivate *self,
    BoxPlotAnimation *value) {
  self->m_animation = value;
}

//  reads the data member qreal QBoxPlotSeriesPrivate::m_boxWidth
extern "C" Q_DECL_EXPORT
qreal ritual_get_21QBoxPlotSeriesPrivate10m_boxWidth(
    QBoxPlotSeriesPrivate *self) {
  return self->m_boxWidth;
}

//  writes the data member qreal QBoxPlotSeriesPrivate::m_boxWidth
extern "C" Q_DECL_EXPORT
void ritual_set_21QBoxPlotSeriesPrivate10m_boxWidth(
    QBoxPlotSeriesPrivate *self,
    qreal value) {
  self->m_boxWidth = value;
}

#endif  // QT_CONFIG(charts_boxplot_chart)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(charts_boxplot_chart)

//  void QBoxPlotSeriesPrivate::initializeAnimations(QChart::AnimationOptions
//      options, int duration, QEasingCurve &curve)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN21QBoxPlotSeriesPrivate20initializeAnimationsE6QFlagsIN6QChart15AnimationOptionEEiR12QEasingCurve(
    QBoxPlotSeriesPrivate *self,
    int options,
    int duration,
    QEasingCurve *curve) {
  self->QBoxPlotSeriesPrivate::initializeAnimations(
      QFlags<QChart::AnimationOption>::fromInt(options),
      duration,
      *curve);
}

#endif  // QT_CONFIG(charts_boxplot_chart)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(charts_boxplot_chart)

//  QList<QLegendMarker *> QBoxPlotSeriesPrivate::createLegendMarkers(QLegend
//      *legend)
extern "C" Q_DECL_EXPORT
QList<QLegendMarker *> *ritual_own_ZN21QBoxPlotSeriesPrivate19createLegendMarkersEP7QLegend(
    QBoxPlotSeriesPrivate *self,
    QLegend *legend) {
  return new QList<QLegendMarker *>(
      self->QBoxPlotSeriesPrivate::createLegendMarkers(
          legend));
}

#endif  // QT_CONFIG(charts_boxplot_chart)
