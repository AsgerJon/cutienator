//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/qboxplotseries.h, Qt 6.12.0. Changes made here are lost, save
//  'cuteSetHears', 'cuteSetIsOut', 'append', 'take', 'insert', written by
//  hand on 2026-12-24, and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <QtCharts/qchartglobal.h>
#if QT_CONFIG(charts_boxplot_chart)
#include <QtCharts/qboxplotseries.h>
#include <QtCore/qcoreevent.h>
#include <QtCore/qpointer.h>
#include <QtCore/qstring.h>
#include <QtCharts/qboxset.h>
#include <QtGui/qbrush.h>
#include <QtGui/qpen.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>
#include <utility>

//  A QBoxPlotSeries that Python can take functions over in. Every QBoxPlotSeries
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef int (*CuteQBoxPlotSeriesCall0)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQBoxPlotSeriesCall1)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQBoxPlotSeriesCall2)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBoxPlotSeriesCall3)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBoxPlotSeriesCall4)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBoxPlotSeriesCall5)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBoxPlotSeriesCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBoxPlotSeriesCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQBoxPlotSeries : public QBoxPlotSeries {
public:
  using QBoxPlotSeries::QBoxPlotSeries;
  void *taken[8] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK15QAbstractSeries4typeEv")) {
      taken[0] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  QAbstractSeries::SeriesType QBoxPlotSeries::type() const
  QAbstractSeries::SeriesType type() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQBoxPlotSeriesCall0 cuteCall = reinterpret_cast<CuteQBoxPlotSeriesCall0>(taken[0]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAbstractSeries::SeriesType>(cuteGiven);
    }
    return QBoxPlotSeries::type();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQBoxPlotSeriesCall1 cuteCall = reinterpret_cast<CuteQBoxPlotSeriesCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQBoxPlotSeriesCall2 cuteCall = reinterpret_cast<CuteQBoxPlotSeriesCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQBoxPlotSeriesCall3 cuteCall = reinterpret_cast<CuteQBoxPlotSeriesCall3>(taken[3]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQBoxPlotSeriesCall4 cuteCall = reinterpret_cast<CuteQBoxPlotSeriesCall4>(taken[4]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQBoxPlotSeriesCall5 cuteCall = reinterpret_cast<CuteQBoxPlotSeriesCall5>(taken[5]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQBoxPlotSeriesCall6 cuteCall = reinterpret_cast<CuteQBoxPlotSeriesCall6>(taken[6]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQBoxPlotSeriesCall7 cuteCall = reinterpret_cast<CuteQBoxPlotSeriesCall7>(taken[7]);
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
    return cuteClassMeta ? cuteClassMeta : QBoxPlotSeries::metaObject();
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
    return QBoxPlotSeries::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QBoxPlotSeries::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK14QBoxPlotSeries10metaObjectEv(
    const QBoxPlotSeries *self) {
  return self->metaObject();
}

//  void *QBoxPlotSeries::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN14QBoxPlotSeries11qt_metacastEPKc(
    QBoxPlotSeries *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QBoxPlotSeries::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN14QBoxPlotSeries11qt_metacallEN11QMetaObject4CallEiPPv(
    QBoxPlotSeries *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QBoxPlotSeries::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN14QBoxPlotSeries2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QBoxPlotSeries::tr(s, c, n));
}

//  QBoxPlotSeries::QBoxPlotSeries(QObject *parent)
extern "C" Q_DECL_EXPORT
QBoxPlotSeries *ritual_ZN14QBoxPlotSeriesC1EP7QObject(QObject *parent) {
  return new CuteQBoxPlotSeries(parent);
}

//  QBoxPlotSeries::~QBoxPlotSeries()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QBoxPlotSeriesD1Ev(QBoxPlotSeries *self) {
  delete self;
}

//  By hand on 2026-12-23 (the ledger's P245): a set a program removes by
//  'deleteLater' is taken out of its series first, as the event that removes
//  it comes. Qt left it there, and the next look at the series read freed
//  memory. As in q_pie_series.cpp.
namespace {
class CuteSetGoing final : public QObject {
public:
  CuteSetGoing(QBoxSet *set, QBoxPlotSeries *series) : m_series(series) {
    set->installEventFilter(this);
    connect(set, &QObject::destroyed, this, &QObject::deleteLater);
  }

  bool eventFilter(QObject *object, QEvent *event) override {
    if (event->type() == QEvent::DeferredDelete && m_series)
      m_series->take(static_cast<QBoxSet *>(object));
    return false;
  }

private:
  const QPointer<QBoxPlotSeries> m_series;
};
}  // namespace

//  By hand on 2026-12-24 (the ledger's P280): a set is in its series from
//  here on and goes with it. Qt gives some of them no parent, or leaves them
//  that of before, which removed them under the feet of the series. One that
//  a model mapper removed as it came is there no more.
static void cuteSetHears(
    QBoxPlotSeries *series,
    const QPointer<QBoxSet> &set) {
  if (!set)
    return;
  if (set->parent() != series)
    set->setParent(series);
  new CuteSetGoing(set, series);
}

//  One that is taken out of it belongs to nobody.
static bool cuteSetIsOut(
    const QBoxPlotSeries *series,
    bool isOut, QObject *set) {
  if (isOut && set && set->parent() == series)
    set->setParent(nullptr);
  return isOut;
}

//  bool QBoxPlotSeries::append(QBoxSet *box)
extern "C" Q_DECL_EXPORT
bool ritual_ZN14QBoxPlotSeries6appendEP7QBoxSet(
    QBoxPlotSeries *self,
    QBoxSet *box) {
  const QPointer<QBoxSet> held(box);
  const bool isIn = self->append(box);
  if (isIn)
    cuteSetHears(self, held);
  return isIn;
}

//  bool QBoxPlotSeries::remove(QBoxSet *box)
extern "C" Q_DECL_EXPORT
bool ritual_ZN14QBoxPlotSeries6removeEP7QBoxSet(
    QBoxPlotSeries *self,
    QBoxSet *box) {
  return self->remove(box);
}

//  bool QBoxPlotSeries::take(QBoxSet *box)
extern "C" Q_DECL_EXPORT
bool ritual_ZN14QBoxPlotSeries4takeEP7QBoxSet(
    QBoxPlotSeries *self,
    QBoxSet *box) {
  return cuteSetIsOut(self, self->take(box), box);
}

//  bool QBoxPlotSeries::append(const QList<QBoxSet *> &boxes)
extern "C" Q_DECL_EXPORT
bool ritual_ZN14QBoxPlotSeries6appendERK5QListIP7QBoxSetE(
    QBoxPlotSeries *self,
    const QList<QBoxSet *> *boxes) {
  QList<QPointer<QBoxSet>> held;
  for (QBoxSet *each : *boxes)
    held.append(each);
  const bool isIn = self->append(*boxes);
  if (isIn)
    for (const auto &each : std::as_const(held))
      cuteSetHears(self, each);
  return isIn;
}

//  bool QBoxPlotSeries::insert(int index, QBoxSet *box)
extern "C" Q_DECL_EXPORT
bool ritual_ZN14QBoxPlotSeries6insertEiP7QBoxSet(
    QBoxPlotSeries *self,
    int index,
    QBoxSet *box) {
  const QPointer<QBoxSet> held(box);
  const bool isIn = self->insert(index, box);
  if (isIn)
    cuteSetHears(self, held);
  return isIn;
}

//  int QBoxPlotSeries::count() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK14QBoxPlotSeries5countEv(const QBoxPlotSeries *self) {
  return self->count();
}

//  QList<QBoxSet *> QBoxPlotSeries::boxSets() const
extern "C" Q_DECL_EXPORT
QList<QBoxSet *> *ritual_ZNK14QBoxPlotSeries7boxSetsEv(
    const QBoxPlotSeries *self) {
  return new QList<QBoxSet *>(self->boxSets());
}

//  void QBoxPlotSeries::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QBoxPlotSeries5clearEv(QBoxPlotSeries *self) {
  self->clear();
}

//  QAbstractSeries::SeriesType QBoxPlotSeries::type() const
extern "C" Q_DECL_EXPORT
QAbstractSeries::SeriesType ritual_ZNK14QBoxPlotSeries4typeEv(
    const QBoxPlotSeries *self) {
  return self->type();
}

//  void QBoxPlotSeries::setBoxOutlineVisible(bool visible)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QBoxPlotSeries20setBoxOutlineVisibleEb(
    QBoxPlotSeries *self,
    bool visible) {
  self->setBoxOutlineVisible(visible);
}

//  bool QBoxPlotSeries::boxOutlineVisible()
extern "C" Q_DECL_EXPORT
bool ritual_ZN14QBoxPlotSeries17boxOutlineVisibleEv(QBoxPlotSeries *self) {
  return self->boxOutlineVisible();
}

//  void QBoxPlotSeries::setBoxWidth(qreal width)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QBoxPlotSeries11setBoxWidthEd(
    QBoxPlotSeries *self,
    qreal width) {
  self->setBoxWidth(width);
}

//  qreal QBoxPlotSeries::boxWidth()
extern "C" Q_DECL_EXPORT
qreal ritual_ZN14QBoxPlotSeries8boxWidthEv(QBoxPlotSeries *self) {
  return self->boxWidth();
}

//  void QBoxPlotSeries::setBrush(const QBrush &brush)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QBoxPlotSeries8setBrushERK6QBrush(
    QBoxPlotSeries *self,
    const QBrush *brush) {
  self->setBrush(*brush);
}

//  QBrush QBoxPlotSeries::brush() const
extern "C" Q_DECL_EXPORT
QBrush *ritual_ZNK14QBoxPlotSeries5brushEv(const QBoxPlotSeries *self) {
  return new QBrush(self->brush());
}

//  void QBoxPlotSeries::setPen(const QPen &pen)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QBoxPlotSeries6setPenERK4QPen(
    QBoxPlotSeries *self,
    const QPen *pen) {
  self->setPen(*pen);
}

//  QPen QBoxPlotSeries::pen() const
extern "C" Q_DECL_EXPORT
QPen *ritual_ZNK14QBoxPlotSeries3penEv(const QBoxPlotSeries *self) {
  return new QPen(self->pen());
}

//  void QBoxPlotSeries::clicked(QBoxSet *boxset)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QBoxPlotSeries7clickedEP7QBoxSet(
    QBoxPlotSeries *self,
    QBoxSet *boxset) {
  self->clicked(boxset);
}

//  void QBoxPlotSeries::hovered(bool status, QBoxSet *boxset)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QBoxPlotSeries7hoveredEbP7QBoxSet(
    QBoxPlotSeries *self,
    bool status,
    QBoxSet *boxset) {
  self->hovered(status, boxset);
}

//  void QBoxPlotSeries::pressed(QBoxSet *boxset)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QBoxPlotSeries7pressedEP7QBoxSet(
    QBoxPlotSeries *self,
    QBoxSet *boxset) {
  self->pressed(boxset);
}

//  void QBoxPlotSeries::released(QBoxSet *boxset)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QBoxPlotSeries8releasedEP7QBoxSet(
    QBoxPlotSeries *self,
    QBoxSet *boxset) {
  self->released(boxset);
}

//  void QBoxPlotSeries::doubleClicked(QBoxSet *boxset)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QBoxPlotSeries13doubleClickedEP7QBoxSet(
    QBoxPlotSeries *self,
    QBoxSet *boxset) {
  self->doubleClicked(boxset);
}

//  void QBoxPlotSeries::countChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QBoxPlotSeries12countChangedEv(QBoxPlotSeries *self) {
  self->countChanged();
}

//  void QBoxPlotSeries::penChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QBoxPlotSeries10penChangedEv(QBoxPlotSeries *self) {
  self->penChanged();
}

//  void QBoxPlotSeries::brushChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QBoxPlotSeries12brushChangedEv(QBoxPlotSeries *self) {
  self->brushChanged();
}

//  void QBoxPlotSeries::boxOutlineVisibilityChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QBoxPlotSeries27boxOutlineVisibilityChangedEv(
    QBoxPlotSeries *self) {
  self->boxOutlineVisibilityChanged();
}

//  void QBoxPlotSeries::boxWidthChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QBoxPlotSeries15boxWidthChangedEv(QBoxPlotSeries *self) {
  self->boxWidthChanged();
}

//  void QBoxPlotSeries::boxsetsAdded(const QList<QBoxSet *> &sets)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QBoxPlotSeries12boxsetsAddedERK5QListIP7QBoxSetE(
    QBoxPlotSeries *self,
    const QList<QBoxSet *> *sets) {
  self->boxsetsAdded(*sets);
}

//  void QBoxPlotSeries::boxsetsRemoved(const QList<QBoxSet *> &sets)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QBoxPlotSeries14boxsetsRemovedERK5QListIP7QBoxSetE(
    QBoxPlotSeries *self,
    const QList<QBoxSet *> *sets) {
  self->boxsetsRemoved(*sets);
}

//  a Python function taken by a CuteQBoxPlotSeries, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QBoxPlotSeries(
    QBoxPlotSeries *self,
    const char *key,
    void *call) {
  return static_cast<CuteQBoxPlotSeries *>(self)->take(key, call);
}

//  the method list moc wrote for QBoxPlotSeries, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QBoxPlotSeries() {
  return &QBoxPlotSeries::staticMetaObject;
}

//  QAbstractSeries::SeriesType QBoxPlotSeries::type() const
extern "C" Q_DECL_EXPORT
QAbstractSeries::SeriesType ritual_own_ZNK14QBoxPlotSeries4typeEv(
    const QBoxPlotSeries *self) {
  return self->QBoxPlotSeries::type();
}

#endif  // QT_CONFIG(charts_boxplot_chart)
