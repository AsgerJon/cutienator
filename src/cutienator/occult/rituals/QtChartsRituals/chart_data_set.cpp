//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/6.12.0/QtCharts/private/chartdataset_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCharts/6.12.0/QtCharts/private/qchartglobal_p.h>
#include <QtCharts/QtCharts>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCharts/6.12.0/QtCharts/private/chartdataset_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCharts/qabstractseries.h>
#include <QtCharts/qabstractaxis.h>
#include <QtCore/qrect.h>
#include <QtCore/qpoint.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A ChartDataSet that Python can take functions over in. Every ChartDataSet
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteChartDataSetCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteChartDataSetCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteChartDataSetCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteChartDataSetCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteChartDataSetCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteChartDataSetCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteChartDataSetCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteChartDataSet : public ChartDataSet {
public:
  using ChartDataSet::ChartDataSet;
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
      CuteChartDataSetCall0 call = reinterpret_cast<CuteChartDataSetCall0>(taken[0]);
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
      CuteChartDataSetCall1 call = reinterpret_cast<CuteChartDataSetCall1>(taken[1]);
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
      CuteChartDataSetCall2 call = reinterpret_cast<CuteChartDataSetCall2>(taken[2]);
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
      CuteChartDataSetCall3 call = reinterpret_cast<CuteChartDataSetCall3>(taken[3]);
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
      CuteChartDataSetCall4 call = reinterpret_cast<CuteChartDataSetCall4>(taken[4]);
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
      CuteChartDataSetCall5 call = reinterpret_cast<CuteChartDataSetCall5>(taken[5]);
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
      CuteChartDataSetCall6 call = reinterpret_cast<CuteChartDataSetCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : ChartDataSet::metaObject();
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
    return ChartDataSet::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *ChartDataSet::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK12ChartDataSet10metaObjectEv(
    const ChartDataSet *self) {
  return self->metaObject();
}

//  void *ChartDataSet::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN12ChartDataSet11qt_metacastEPKc(
    ChartDataSet *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int ChartDataSet::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN12ChartDataSet11qt_metacallEN11QMetaObject4CallEiPPv(
    ChartDataSet *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString ChartDataSet::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN12ChartDataSet2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(ChartDataSet::tr(s, c, n));
}

//  ChartDataSet::ChartDataSet(QChart *chart)
extern "C" Q_DECL_EXPORT
ChartDataSet *ritual_ZN12ChartDataSetC1EP6QChart(QChart *chart) {
  return new CuteChartDataSet(chart);
}

//  ChartDataSet::~ChartDataSet()
extern "C" Q_DECL_EXPORT
void ritual_ZN12ChartDataSetD1Ev(ChartDataSet *self) {
  delete self;
}

//  void ChartDataSet::addSeries(QAbstractSeries *series)
extern "C" Q_DECL_EXPORT
void ritual_ZN12ChartDataSet9addSeriesEP15QAbstractSeries(
    ChartDataSet *self,
    QAbstractSeries *series) {
  self->addSeries(series);
}

//  void ChartDataSet::removeSeries(QAbstractSeries *series)
extern "C" Q_DECL_EXPORT
void ritual_ZN12ChartDataSet12removeSeriesEP15QAbstractSeries(
    ChartDataSet *self,
    QAbstractSeries *series) {
  self->removeSeries(series);
}

//  QList<QAbstractSeries *> ChartDataSet::series() const
extern "C" Q_DECL_EXPORT
QList<QAbstractSeries *> *ritual_ZNK12ChartDataSet6seriesEv(
    const ChartDataSet *self) {
  return new QList<QAbstractSeries *>(self->series());
}

//  void ChartDataSet::addAxis(QAbstractAxis *axis, Qt::Alignment alignment)
extern "C" Q_DECL_EXPORT
void ritual_ZN12ChartDataSet7addAxisEP13QAbstractAxis6QFlagsIN2Qt13AlignmentFlagEE(
    ChartDataSet *self,
    QAbstractAxis *axis,
    int alignment) {
  self->addAxis(axis, QFlags<Qt::AlignmentFlag>::fromInt(alignment));
}

//  void ChartDataSet::removeAxis(QAbstractAxis *axis)
extern "C" Q_DECL_EXPORT
void ritual_ZN12ChartDataSet10removeAxisEP13QAbstractAxis(
    ChartDataSet *self,
    QAbstractAxis *axis) {
  self->removeAxis(axis);
}

//  QList<QAbstractAxis *> ChartDataSet::axes() const
extern "C" Q_DECL_EXPORT
QList<QAbstractAxis *> *ritual_ZNK12ChartDataSet4axesEv(
    const ChartDataSet *self) {
  return new QList<QAbstractAxis *>(self->axes());
}

//  bool ChartDataSet::attachAxis(QAbstractSeries *series, QAbstractAxis
//      *axis)
extern "C" Q_DECL_EXPORT
bool ritual_ZN12ChartDataSet10attachAxisEP15QAbstractSeriesP13QAbstractAxis(
    ChartDataSet *self,
    QAbstractSeries *series,
    QAbstractAxis *axis) {
  return self->attachAxis(series, axis);
}

//  bool ChartDataSet::detachAxis(QAbstractSeries *series, QAbstractAxis
//      *axis)
extern "C" Q_DECL_EXPORT
bool ritual_ZN12ChartDataSet10detachAxisEP15QAbstractSeriesP13QAbstractAxis(
    ChartDataSet *self,
    QAbstractSeries *series,
    QAbstractAxis *axis) {
  return self->detachAxis(series, axis);
}

//  void ChartDataSet::createDefaultAxes()
extern "C" Q_DECL_EXPORT
void ritual_ZN12ChartDataSet17createDefaultAxesEv(ChartDataSet *self) {
  self->createDefaultAxes();
}

//  void ChartDataSet::zoomInDomain(const QRectF &rect)
extern "C" Q_DECL_EXPORT
void ritual_ZN12ChartDataSet12zoomInDomainERK6QRectF(
    ChartDataSet *self,
    const QRectF *rect) {
  self->zoomInDomain(*rect);
}

//  void ChartDataSet::zoomOutDomain(const QRectF &rect)
extern "C" Q_DECL_EXPORT
void ritual_ZN12ChartDataSet13zoomOutDomainERK6QRectF(
    ChartDataSet *self,
    const QRectF *rect) {
  self->zoomOutDomain(*rect);
}

//  void ChartDataSet::zoomResetDomain()
extern "C" Q_DECL_EXPORT
void ritual_ZN12ChartDataSet15zoomResetDomainEv(ChartDataSet *self) {
  self->zoomResetDomain();
}

//  bool ChartDataSet::isZoomedDomain()
extern "C" Q_DECL_EXPORT
bool ritual_ZN12ChartDataSet14isZoomedDomainEv(ChartDataSet *self) {
  return self->isZoomedDomain();
}

//  void ChartDataSet::scrollDomain(qreal dx, qreal dy)
extern "C" Q_DECL_EXPORT
void ritual_ZN12ChartDataSet12scrollDomainEdd(
    ChartDataSet *self,
    qreal dx,
    qreal dy) {
  self->scrollDomain(dx, dy);
}

//  QPointF ChartDataSet::mapToValue(const QPointF &position, QAbstractSeries
//      *series)
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZN12ChartDataSet10mapToValueERK7QPointFP15QAbstractSeries(
    ChartDataSet *self,
    const QPointF *position,
    QAbstractSeries *series) {
  return new QPointF(self->mapToValue(*position, series));
}

//  QPointF ChartDataSet::mapToPosition(const QPointF &value, QAbstractSeries
//      *series)
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZN12ChartDataSet13mapToPositionERK7QPointFP15QAbstractSeries(
    ChartDataSet *self,
    const QPointF *value,
    QAbstractSeries *series) {
  return new QPointF(self->mapToPosition(*value, series));
}

//  GLXYSeriesDataManager *ChartDataSet::glXYSeriesDataManager()
extern "C" Q_DECL_EXPORT
GLXYSeriesDataManager *ritual_ZN12ChartDataSet21glXYSeriesDataManagerEv(
    ChartDataSet *self) {
  return self->glXYSeriesDataManager();
}

//  AbstractDomain *ChartDataSet::createDomain(AbstractDomain::DomainType
//      type)
extern "C" Q_DECL_EXPORT
AbstractDomain *ritual_ZN12ChartDataSet12createDomainEN14AbstractDomain10DomainTypeE(
    ChartDataSet *self,
    AbstractDomain::DomainType type) {
  return self->createDomain(type);
}

//  AbstractDomain *ChartDataSet::domainForSeries(QAbstractSeries *series)
//      const
extern "C" Q_DECL_EXPORT
AbstractDomain *ritual_ZNK12ChartDataSet15domainForSeriesEP15QAbstractSeries(
    const ChartDataSet *self,
    QAbstractSeries *series) {
  return self->domainForSeries(series);
}

//  void ChartDataSet::axisAdded(QAbstractAxis *axis)
extern "C" Q_DECL_EXPORT
void ritual_ZN12ChartDataSet9axisAddedEP13QAbstractAxis(
    ChartDataSet *self,
    QAbstractAxis *axis) {
  self->axisAdded(axis);
}

//  void ChartDataSet::axisRemoved(QAbstractAxis *axis)
extern "C" Q_DECL_EXPORT
void ritual_ZN12ChartDataSet11axisRemovedEP13QAbstractAxis(
    ChartDataSet *self,
    QAbstractAxis *axis) {
  self->axisRemoved(axis);
}

//  void ChartDataSet::seriesAdded(QAbstractSeries *series)
extern "C" Q_DECL_EXPORT
void ritual_ZN12ChartDataSet11seriesAddedEP15QAbstractSeries(
    ChartDataSet *self,
    QAbstractSeries *series) {
  self->seriesAdded(series);
}

//  void ChartDataSet::seriesRemoved(QAbstractSeries *series)
extern "C" Q_DECL_EXPORT
void ritual_ZN12ChartDataSet13seriesRemovedEP15QAbstractSeries(
    ChartDataSet *self,
    QAbstractSeries *series) {
  self->seriesRemoved(series);
}

//  void ChartDataSet::reverseChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN12ChartDataSet14reverseChangedEv(ChartDataSet *self) {
  self->reverseChanged();
}

//  void ChartDataSet::createAxes(QAbstractAxis::AxisTypes type,
//      Qt::Orientation orientation)
extern "C" Q_DECL_EXPORT
void ritual_ZN12ChartDataSet10createAxesE6QFlagsIN13QAbstractAxis8AxisTypeEEN2Qt11OrientationE(
    ChartDataSet *self,
    int type,
    Qt::Orientation orientation) {
  self->createAxes(
      QFlags<QAbstractAxis::AxisType>::fromInt(type),
      orientation);
}

//  AbstractDomain::DomainType ChartDataSet::selectDomain(const
//      QList<QAbstractAxis *> &axes)
extern "C" Q_DECL_EXPORT
AbstractDomain::DomainType ritual_ZN12ChartDataSet12selectDomainERK5QListIP13QAbstractAxisE(
    ChartDataSet *self,
    const QList<QAbstractAxis *> *axes) {
  return self->selectDomain(*axes);
}

//  void ChartDataSet::deleteAllAxes()
extern "C" Q_DECL_EXPORT
void ritual_ZN12ChartDataSet13deleteAllAxesEv(ChartDataSet *self) {
  self->deleteAllAxes();
}

//  void ChartDataSet::deleteAllSeries()
extern "C" Q_DECL_EXPORT
void ritual_ZN12ChartDataSet15deleteAllSeriesEv(ChartDataSet *self) {
  self->deleteAllSeries();
}

//  void ChartDataSet::findMinMaxForSeries(const QList<QAbstractSeries *>
//      &series, Qt::Orientations orientation, qreal &min, qreal &max)
extern "C" Q_DECL_EXPORT
void ritual_ZN12ChartDataSet19findMinMaxForSeriesERK5QListIP15QAbstractSeriesE6QFlagsIN2Qt11OrientationEERdSA_(
    ChartDataSet *self,
    const QList<QAbstractSeries *> *series,
    int orientation,
    qreal *min,
    qreal *max) {
  self->findMinMaxForSeries(
      *series,
      QFlags<Qt::Orientation>::fromInt(orientation),
      *min,
      *max);
}

//  a Python function taken by a CuteChartDataSet, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_ChartDataSet(
    ChartDataSet *self,
    const char *key,
    void *call) {
  return static_cast<CuteChartDataSet *>(self)->take(key, call);
}

//  the method list moc wrote for ChartDataSet, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_ChartDataSet() {
  return &ChartDataSet::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QList<QAbstractSeries *> ChartDataSet::m_seriesList
extern "C" Q_DECL_EXPORT
QList<QAbstractSeries *> *ritual_get_12ChartDataSet12m_seriesList(
    ChartDataSet *self) {
  return &self->m_seriesList;
}

//  writes the data member QList<QAbstractSeries *>
//      ChartDataSet::m_seriesList
extern "C" Q_DECL_EXPORT
void ritual_set_12ChartDataSet12m_seriesList(
    ChartDataSet *self,
    const QList<QAbstractSeries *> *value) {
  self->m_seriesList = *value;
}

//  reads the data member QList<QAbstractAxis *> ChartDataSet::m_axisList
extern "C" Q_DECL_EXPORT
QList<QAbstractAxis *> *ritual_get_12ChartDataSet10m_axisList(
    ChartDataSet *self) {
  return &self->m_axisList;
}

//  writes the data member QList<QAbstractAxis *> ChartDataSet::m_axisList
extern "C" Q_DECL_EXPORT
void ritual_set_12ChartDataSet10m_axisList(
    ChartDataSet *self,
    const QList<QAbstractAxis *> *value) {
  self->m_axisList = *value;
}

//  reads the data member QChart * ChartDataSet::m_chart
extern "C" Q_DECL_EXPORT
QChart *ritual_get_12ChartDataSet7m_chart(ChartDataSet *self) {
  return self->m_chart;
}

//  writes the data member QChart * ChartDataSet::m_chart
extern "C" Q_DECL_EXPORT
void ritual_set_12ChartDataSet7m_chart(ChartDataSet *self, QChart *value) {
  self->m_chart = value;
}

//  reads the data member GLXYSeriesDataManager *
//      ChartDataSet::m_glXYSeriesDataManager
extern "C" Q_DECL_EXPORT
GLXYSeriesDataManager *ritual_get_12ChartDataSet23m_glXYSeriesDataManager(
    ChartDataSet *self) {
  return self->m_glXYSeriesDataManager;
}

//  writes the data member GLXYSeriesDataManager *
//      ChartDataSet::m_glXYSeriesDataManager
extern "C" Q_DECL_EXPORT
void ritual_set_12ChartDataSet23m_glXYSeriesDataManager(
    ChartDataSet *self,
    GLXYSeriesDataManager *value) {
  self->m_glXYSeriesDataManager = value;
}
