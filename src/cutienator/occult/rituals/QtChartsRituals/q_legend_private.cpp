//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/6.12.0/QtCharts/private/qlegend_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCharts/6.12.0/QtCharts/private/qchartglobal_p.h>
#include <QtCharts/QtCharts>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCharts/6.12.0/QtCharts/private/qlegend_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qpoint.h>
#include <QtCharts/qlegendmarker.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A QLegendPrivate that Python can take functions over in. Every QLegendPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQLegendPrivateCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQLegendPrivateCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQLegendPrivateCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQLegendPrivateCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQLegendPrivateCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQLegendPrivateCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQLegendPrivateCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQLegendPrivate : public QLegendPrivate {
public:
  using QLegendPrivate::QLegendPrivate;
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
      CuteQLegendPrivateCall0 call = reinterpret_cast<CuteQLegendPrivateCall0>(taken[0]);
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
      CuteQLegendPrivateCall1 call = reinterpret_cast<CuteQLegendPrivateCall1>(taken[1]);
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
      CuteQLegendPrivateCall2 call = reinterpret_cast<CuteQLegendPrivateCall2>(taken[2]);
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
      CuteQLegendPrivateCall3 call = reinterpret_cast<CuteQLegendPrivateCall3>(taken[3]);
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
      CuteQLegendPrivateCall4 call = reinterpret_cast<CuteQLegendPrivateCall4>(taken[4]);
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
      CuteQLegendPrivateCall5 call = reinterpret_cast<CuteQLegendPrivateCall5>(taken[5]);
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
      CuteQLegendPrivateCall6 call = reinterpret_cast<CuteQLegendPrivateCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QLegendPrivate::metaObject();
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
    return QLegendPrivate::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QLegendPrivate::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK14QLegendPrivate10metaObjectEv(
    const QLegendPrivate *self) {
  return self->metaObject();
}

//  void *QLegendPrivate::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN14QLegendPrivate11qt_metacastEPKc(
    QLegendPrivate *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QLegendPrivate::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN14QLegendPrivate11qt_metacallEN11QMetaObject4CallEiPPv(
    QLegendPrivate *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QLegendPrivate::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN14QLegendPrivate2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QLegendPrivate::tr(s, c, n));
}

//  QLegendPrivate::QLegendPrivate(ChartPresenter *presenter, QChart *chart,
//      QLegend *q)
extern "C" Q_DECL_EXPORT
QLegendPrivate *ritual_ZN14QLegendPrivateC1EP14ChartPresenterP6QChartP7QLegend(
    ChartPresenter *presenter,
    QChart *chart,
    QLegend *q) {
  return new CuteQLegendPrivate(presenter, chart, q);
}

//  QLegendPrivate::~QLegendPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QLegendPrivateD1Ev(QLegendPrivate *self) {
  delete self;
}

//  void QLegendPrivate::setOffset(const QPointF &offset)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QLegendPrivate9setOffsetERK7QPointF(
    QLegendPrivate *self,
    const QPointF *offset) {
  self->setOffset(*offset);
}

//  QPointF QLegendPrivate::offset() const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK14QLegendPrivate6offsetEv(const QLegendPrivate *self) {
  return new QPointF(self->offset());
}

//  int QLegendPrivate::roundness(qreal size)
extern "C" Q_DECL_EXPORT
int ritual_ZN14QLegendPrivate9roundnessEd(QLegendPrivate *self, qreal size) {
  return self->roundness(size);
}

//  QGraphicsItemGroup *QLegendPrivate::items()
extern "C" Q_DECL_EXPORT
QGraphicsItemGroup *ritual_ZN14QLegendPrivate5itemsEv(QLegendPrivate *self) {
  return self->items();
}

//  QList<QLegendMarker *> QLegendPrivate::markers(QAbstractSeries *series)
extern "C" Q_DECL_EXPORT
QList<QLegendMarker *> *ritual_ZN14QLegendPrivate7markersEP15QAbstractSeries(
    QLegendPrivate *self,
    QAbstractSeries *series) {
  return new QList<QLegendMarker *>(self->markers(series));
}

//  qreal QLegendPrivate::maxMarkerWidth() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK14QLegendPrivate14maxMarkerWidthEv(
    const QLegendPrivate *self) {
  return self->maxMarkerWidth();
}

//  QObject *QLegendPrivate::relatedObject(const QLegendMarker *l)
extern "C" Q_DECL_EXPORT
QObject *ritual_ZN14QLegendPrivate13relatedObjectEPK13QLegendMarker(
    const QLegendMarker *l) {
  return QLegendPrivate::relatedObject(l);
}

//  void QLegendPrivate::handleSeriesAdded(QAbstractSeries *series)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QLegendPrivate17handleSeriesAddedEP15QAbstractSeries(
    QLegendPrivate *self,
    QAbstractSeries *series) {
  self->handleSeriesAdded(series);
}

//  void QLegendPrivate::handleSeriesRemoved(QAbstractSeries *series)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QLegendPrivate19handleSeriesRemovedEP15QAbstractSeries(
    QLegendPrivate *self,
    QAbstractSeries *series) {
  self->handleSeriesRemoved(series);
}

//  void QLegendPrivate::handleSeriesVisibleChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QLegendPrivate26handleSeriesVisibleChangedEv(
    QLegendPrivate *self) {
  self->handleSeriesVisibleChanged();
}

//  void QLegendPrivate::handleCountChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QLegendPrivate18handleCountChangedEv(QLegendPrivate *self) {
  self->handleCountChanged();
}

//  void QLegendPrivate::insertMarkerHelper(QLegendMarker *marker)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QLegendPrivate18insertMarkerHelperEP13QLegendMarker(
    QLegendPrivate *self,
    QLegendMarker *marker) {
  self->insertMarkerHelper(marker);
}

//  void QLegendPrivate::addMarkers(const QList<QLegendMarker *> &markers)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QLegendPrivate10addMarkersERK5QListIP13QLegendMarkerE(
    QLegendPrivate *self,
    const QList<QLegendMarker *> *markers) {
  self->addMarkers(*markers);
}

//  void QLegendPrivate::removeMarkerHelper(QLegendMarker *marker)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QLegendPrivate18removeMarkerHelperEP13QLegendMarker(
    QLegendPrivate *self,
    QLegendMarker *marker) {
  self->removeMarkerHelper(marker);
}

//  void QLegendPrivate::removeMarkers(const QList<QLegendMarker *> &markers)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QLegendPrivate13removeMarkersERK5QListIP13QLegendMarkerE(
    QLegendPrivate *self,
    const QList<QLegendMarker *> *markers) {
  self->removeMarkers(*markers);
}

//  void QLegendPrivate::decorateMarker(QLegendMarker *marker)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QLegendPrivate14decorateMarkerEP13QLegendMarker(
    QLegendPrivate *self,
    QLegendMarker *marker) {
  self->decorateMarker(marker);
}

//  void QLegendPrivate::decorateMarkers(const QList<QLegendMarker *>
//      &markers)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QLegendPrivate15decorateMarkersERK5QListIP13QLegendMarkerE(
    QLegendPrivate *self,
    const QList<QLegendMarker *> *markers) {
  self->decorateMarkers(*markers);
}

//  void QLegendPrivate::updateToolTips()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QLegendPrivate14updateToolTipsEv(QLegendPrivate *self) {
  self->updateToolTips();
}

//  a Python function taken by a CuteQLegendPrivate, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QLegendPrivate(
    QLegendPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQLegendPrivate *>(self)->take(key, call);
}

//  the method list moc wrote for QLegendPrivate, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QLegendPrivate() {
  return &QLegendPrivate::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qbrush.h>
#include <QtGui/qpen.h>
#include <QtGui/qfont.h>
#include <QtCharts/qabstractseries.h>

//  reads the data member QLegend * QLegendPrivate::q_ptr
extern "C" Q_DECL_EXPORT
QLegend *ritual_get_14QLegendPrivate5q_ptr(QLegendPrivate *self) {
  return self->q_ptr;
}

//  writes the data member QLegend * QLegendPrivate::q_ptr
extern "C" Q_DECL_EXPORT
void ritual_set_14QLegendPrivate5q_ptr(
    QLegendPrivate *self,
    QLegend *value) {
  self->q_ptr = value;
}

//  reads the data member ChartPresenter * QLegendPrivate::m_presenter
extern "C" Q_DECL_EXPORT
ChartPresenter *ritual_get_14QLegendPrivate11m_presenter(
    QLegendPrivate *self) {
  return self->m_presenter;
}

//  writes the data member ChartPresenter * QLegendPrivate::m_presenter
extern "C" Q_DECL_EXPORT
void ritual_set_14QLegendPrivate11m_presenter(
    QLegendPrivate *self,
    ChartPresenter *value) {
  self->m_presenter = value;
}

//  reads the data member LegendLayout * QLegendPrivate::m_layout
extern "C" Q_DECL_EXPORT
LegendLayout *ritual_get_14QLegendPrivate8m_layout(QLegendPrivate *self) {
  return self->m_layout;
}

//  writes the data member LegendLayout * QLegendPrivate::m_layout
extern "C" Q_DECL_EXPORT
void ritual_set_14QLegendPrivate8m_layout(
    QLegendPrivate *self,
    LegendLayout *value) {
  self->m_layout = value;
}

//  reads the data member LegendMoveResizeHandler * QLegendPrivate::m_resizer
extern "C" Q_DECL_EXPORT
LegendMoveResizeHandler *ritual_get_14QLegendPrivate9m_resizer(
    QLegendPrivate *self) {
  return self->m_resizer;
}

//  writes the data member LegendMoveResizeHandler *
//      QLegendPrivate::m_resizer
extern "C" Q_DECL_EXPORT
void ritual_set_14QLegendPrivate9m_resizer(
    QLegendPrivate *self,
    LegendMoveResizeHandler *value) {
  self->m_resizer = value;
}

//  reads the data member QChart * QLegendPrivate::m_chart
extern "C" Q_DECL_EXPORT
QChart *ritual_get_14QLegendPrivate7m_chart(QLegendPrivate *self) {
  return self->m_chart;
}

//  writes the data member QChart * QLegendPrivate::m_chart
extern "C" Q_DECL_EXPORT
void ritual_set_14QLegendPrivate7m_chart(
    QLegendPrivate *self,
    QChart *value) {
  self->m_chart = value;
}

//  reads the data member QGraphicsItemGroup * QLegendPrivate::m_items
extern "C" Q_DECL_EXPORT
QGraphicsItemGroup *ritual_get_14QLegendPrivate7m_items(
    QLegendPrivate *self) {
  return self->m_items;
}

//  writes the data member QGraphicsItemGroup * QLegendPrivate::m_items
extern "C" Q_DECL_EXPORT
void ritual_set_14QLegendPrivate7m_items(
    QLegendPrivate *self,
    QGraphicsItemGroup *value) {
  self->m_items = value;
}

//  reads the data member Qt::Alignment QLegendPrivate::m_alignment
extern "C" Q_DECL_EXPORT
int ritual_get_14QLegendPrivate11m_alignment(QLegendPrivate *self) {
  return static_cast<int>(self->m_alignment.toInt());
}

//  writes the data member Qt::Alignment QLegendPrivate::m_alignment
extern "C" Q_DECL_EXPORT
void ritual_set_14QLegendPrivate11m_alignment(
    QLegendPrivate *self,
    int value) {
  self->m_alignment = QFlags<Qt::AlignmentFlag>::fromInt(value);
}

//  reads the data member QBrush QLegendPrivate::m_brush
extern "C" Q_DECL_EXPORT
QBrush *ritual_get_14QLegendPrivate7m_brush(QLegendPrivate *self) {
  return &self->m_brush;
}

//  writes the data member QBrush QLegendPrivate::m_brush
extern "C" Q_DECL_EXPORT
void ritual_set_14QLegendPrivate7m_brush(
    QLegendPrivate *self,
    const QBrush *value) {
  self->m_brush = *value;
}

//  reads the data member QPen QLegendPrivate::m_pen
extern "C" Q_DECL_EXPORT
QPen *ritual_get_14QLegendPrivate5m_pen(QLegendPrivate *self) {
  return &self->m_pen;
}

//  writes the data member QPen QLegendPrivate::m_pen
extern "C" Q_DECL_EXPORT
void ritual_set_14QLegendPrivate5m_pen(
    QLegendPrivate *self,
    const QPen *value) {
  self->m_pen = *value;
}

//  reads the data member QFont QLegendPrivate::m_font
extern "C" Q_DECL_EXPORT
QFont *ritual_get_14QLegendPrivate6m_font(QLegendPrivate *self) {
  return &self->m_font;
}

//  writes the data member QFont QLegendPrivate::m_font
extern "C" Q_DECL_EXPORT
void ritual_set_14QLegendPrivate6m_font(
    QLegendPrivate *self,
    const QFont *value) {
  self->m_font = *value;
}

//  reads the data member QBrush QLegendPrivate::m_labelBrush
extern "C" Q_DECL_EXPORT
QBrush *ritual_get_14QLegendPrivate12m_labelBrush(QLegendPrivate *self) {
  return &self->m_labelBrush;
}

//  writes the data member QBrush QLegendPrivate::m_labelBrush
extern "C" Q_DECL_EXPORT
void ritual_set_14QLegendPrivate12m_labelBrush(
    QLegendPrivate *self,
    const QBrush *value) {
  self->m_labelBrush = *value;
}

//  reads the data member qreal QLegendPrivate::m_diameter
extern "C" Q_DECL_EXPORT
qreal ritual_get_14QLegendPrivate10m_diameter(QLegendPrivate *self) {
  return self->m_diameter;
}

//  writes the data member qreal QLegendPrivate::m_diameter
extern "C" Q_DECL_EXPORT
void ritual_set_14QLegendPrivate10m_diameter(
    QLegendPrivate *self,
    qreal value) {
  self->m_diameter = value;
}

//  reads the data member bool QLegendPrivate::m_attachedToChart
extern "C" Q_DECL_EXPORT
bool ritual_get_14QLegendPrivate17m_attachedToChart(QLegendPrivate *self) {
  return self->m_attachedToChart;
}

//  writes the data member bool QLegendPrivate::m_attachedToChart
extern "C" Q_DECL_EXPORT
void ritual_set_14QLegendPrivate17m_attachedToChart(
    QLegendPrivate *self,
    bool value) {
  self->m_attachedToChart = value;
}

//  reads the data member bool QLegendPrivate::m_backgroundVisible
extern "C" Q_DECL_EXPORT
bool ritual_get_14QLegendPrivate19m_backgroundVisible(QLegendPrivate *self) {
  return self->m_backgroundVisible;
}

//  writes the data member bool QLegendPrivate::m_backgroundVisible
extern "C" Q_DECL_EXPORT
void ritual_set_14QLegendPrivate19m_backgroundVisible(
    QLegendPrivate *self,
    bool value) {
  self->m_backgroundVisible = value;
}

//  reads the data member bool QLegendPrivate::m_reverseMarkers
extern "C" Q_DECL_EXPORT
bool ritual_get_14QLegendPrivate16m_reverseMarkers(QLegendPrivate *self) {
  return self->m_reverseMarkers;
}

//  writes the data member bool QLegendPrivate::m_reverseMarkers
extern "C" Q_DECL_EXPORT
void ritual_set_14QLegendPrivate16m_reverseMarkers(
    QLegendPrivate *self,
    bool value) {
  self->m_reverseMarkers = value;
}

//  reads the data member bool QLegendPrivate::m_showToolTips
extern "C" Q_DECL_EXPORT
bool ritual_get_14QLegendPrivate14m_showToolTips(QLegendPrivate *self) {
  return self->m_showToolTips;
}

//  writes the data member bool QLegendPrivate::m_showToolTips
extern "C" Q_DECL_EXPORT
void ritual_set_14QLegendPrivate14m_showToolTips(
    QLegendPrivate *self,
    bool value) {
  self->m_showToolTips = value;
}

//  reads the data member bool QLegendPrivate::m_interactive
extern "C" Q_DECL_EXPORT
bool ritual_get_14QLegendPrivate13m_interactive(QLegendPrivate *self) {
  return self->m_interactive;
}

//  writes the data member bool QLegendPrivate::m_interactive
extern "C" Q_DECL_EXPORT
void ritual_set_14QLegendPrivate13m_interactive(
    QLegendPrivate *self,
    bool value) {
  self->m_interactive = value;
}

//  reads the data member QLegend::MarkerShape QLegendPrivate::m_markerShape
extern "C" Q_DECL_EXPORT
QLegend::MarkerShape ritual_get_14QLegendPrivate13m_markerShape(
    QLegendPrivate *self) {
  return self->m_markerShape;
}

//  writes the data member QLegend::MarkerShape QLegendPrivate::m_markerShape
extern "C" Q_DECL_EXPORT
void ritual_set_14QLegendPrivate13m_markerShape(
    QLegendPrivate *self,
    QLegend::MarkerShape value) {
  self->m_markerShape = value;
}

//  reads the data member QList<QLegendMarker *> QLegendPrivate::m_markers
extern "C" Q_DECL_EXPORT
QList<QLegendMarker *> *ritual_get_14QLegendPrivate9m_markers(
    QLegendPrivate *self) {
  return &self->m_markers;
}

//  writes the data member QList<QLegendMarker *> QLegendPrivate::m_markers
extern "C" Q_DECL_EXPORT
void ritual_set_14QLegendPrivate9m_markers(
    QLegendPrivate *self,
    const QList<QLegendMarker *> *value) {
  self->m_markers = *value;
}

//  reads the data member QList<QAbstractSeries *> QLegendPrivate::m_series
extern "C" Q_DECL_EXPORT
QList<QAbstractSeries *> *ritual_get_14QLegendPrivate8m_series(
    QLegendPrivate *self) {
  return &self->m_series;
}

//  writes the data member QList<QAbstractSeries *> QLegendPrivate::m_series
extern "C" Q_DECL_EXPORT
void ritual_set_14QLegendPrivate8m_series(
    QLegendPrivate *self,
    const QList<QAbstractSeries *> *value) {
  self->m_series = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  reads the data member QHash<QGraphicsItem *, QLegendMarker *>
//      QLegendPrivate::m_markerHash
extern "C" Q_DECL_EXPORT
QHash<QGraphicsItem *, QLegendMarker *> *ritual_get_14QLegendPrivate12m_markerHash(
    QLegendPrivate *self) {
  return &self->m_markerHash;
}

//  writes the data member QHash<QGraphicsItem *, QLegendMarker *>
//      QLegendPrivate::m_markerHash
extern "C" Q_DECL_EXPORT
void ritual_set_14QLegendPrivate12m_markerHash(
    QLegendPrivate *self,
    const QHash<QGraphicsItem *, QLegendMarker *> *value) {
  self->m_markerHash = *value;
}
