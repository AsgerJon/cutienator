//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/qabstractbarseries.h, Qt 6.12.0. Changes made here are lost,
//  save 'cuteSetHears', 'cuteSetIsOut', 'append', 'take', 'insert', written
//  by hand on 2026-12-24, and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <QtCharts/qchartglobal.h>
#if QT_CONFIG(charts_bar_chart)
#include <QtCharts/qabstractbarseries.h>
#include <QtCore/qcoreevent.h>
#include <QtCore/qpointer.h>
#include <QtCore/qstring.h>
#include <QtCharts/qbarset.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>
#include <utility>

//  A QAbstractBarSeries that Python can take functions over in. Every QAbstractBarSeries
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef int (*CuteQAbstractBarSeriesCall0)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQAbstractBarSeriesCall1)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQAbstractBarSeriesCall2)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractBarSeriesCall3)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractBarSeriesCall4)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractBarSeriesCall5)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractBarSeriesCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractBarSeriesCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQAbstractBarSeries : public QAbstractBarSeries {
public:
  using QAbstractBarSeries::QAbstractBarSeries;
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

  //  SeriesType QAbstractSeries::type() const
  QAbstractSeries::SeriesType type() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQAbstractBarSeriesCall0 cuteCall = reinterpret_cast<CuteQAbstractBarSeriesCall0>(taken[0]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAbstractSeries::SeriesType>(cuteGiven);
    }
    return QAbstractSeries::SeriesType();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQAbstractBarSeriesCall1 cuteCall = reinterpret_cast<CuteQAbstractBarSeriesCall1>(taken[1]);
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
      CuteQAbstractBarSeriesCall2 cuteCall = reinterpret_cast<CuteQAbstractBarSeriesCall2>(taken[2]);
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
      CuteQAbstractBarSeriesCall3 cuteCall = reinterpret_cast<CuteQAbstractBarSeriesCall3>(taken[3]);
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
      CuteQAbstractBarSeriesCall4 cuteCall = reinterpret_cast<CuteQAbstractBarSeriesCall4>(taken[4]);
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
      CuteQAbstractBarSeriesCall5 cuteCall = reinterpret_cast<CuteQAbstractBarSeriesCall5>(taken[5]);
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
      CuteQAbstractBarSeriesCall6 cuteCall = reinterpret_cast<CuteQAbstractBarSeriesCall6>(taken[6]);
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
      CuteQAbstractBarSeriesCall7 cuteCall = reinterpret_cast<CuteQAbstractBarSeriesCall7>(taken[7]);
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
    return cuteClassMeta ? cuteClassMeta : QAbstractBarSeries::metaObject();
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
    return QAbstractBarSeries::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QAbstractBarSeries::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK18QAbstractBarSeries10metaObjectEv(
    const QAbstractBarSeries *self) {
  return self->metaObject();
}

//  void *QAbstractBarSeries::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN18QAbstractBarSeries11qt_metacastEPKc(
    QAbstractBarSeries *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QAbstractBarSeries::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN18QAbstractBarSeries11qt_metacallEN11QMetaObject4CallEiPPv(
    QAbstractBarSeries *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QAbstractBarSeries::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN18QAbstractBarSeries2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QAbstractBarSeries::tr(s, c, n));
}

//  QAbstractBarSeries::~QAbstractBarSeries()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractBarSeriesD1Ev(QAbstractBarSeries *self) {
  delete self;
}

//  void QAbstractBarSeries::setBarWidth(qreal width)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractBarSeries11setBarWidthEd(
    QAbstractBarSeries *self,
    qreal width) {
  self->setBarWidth(width);
}

//  qreal QAbstractBarSeries::barWidth() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK18QAbstractBarSeries8barWidthEv(
    const QAbstractBarSeries *self) {
  return self->barWidth();
}

//  By hand on 2026-12-23 (the ledger's P245): a set a program removes by
//  'deleteLater' is taken out of its series first, as the event that removes
//  it comes. Qt left it there, and the next look at the series read freed
//  memory. As in q_pie_series.cpp.
namespace {
class CuteSetGoing final : public QObject {
public:
  CuteSetGoing(QBarSet *set, QAbstractBarSeries *series) : m_series(series) {
    set->installEventFilter(this);
    connect(set, &QObject::destroyed, this, &QObject::deleteLater);
  }

  bool eventFilter(QObject *object, QEvent *event) override {
    if (event->type() == QEvent::DeferredDelete && m_series)
      m_series->take(static_cast<QBarSet *>(object));
    return false;
  }

private:
  const QPointer<QAbstractBarSeries> m_series;
};
}  // namespace

//  By hand on 2026-12-24 (the ledger's P280): a set is in its series from
//  here on and goes with it. Qt gives some of them no parent, or leaves them
//  that of before, which removed them under the feet of the series. One that
//  a model mapper removed as it came is there no more.
static void cuteSetHears(
    QAbstractBarSeries *series,
    const QPointer<QBarSet> &set) {
  if (!set)
    return;
  if (set->parent() != series)
    set->setParent(series);
  new CuteSetGoing(set, series);
}

//  One that is taken out of it belongs to nobody.
static bool cuteSetIsOut(
    const QAbstractBarSeries *series,
    bool isOut, QObject *set) {
  if (isOut && set && set->parent() == series)
    set->setParent(nullptr);
  return isOut;
}

//  bool QAbstractBarSeries::append(QBarSet *set)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QAbstractBarSeries6appendEP7QBarSet(
    QAbstractBarSeries *self,
    QBarSet *set) {
  const QPointer<QBarSet> held(set);
  const bool isIn = self->append(set);
  if (isIn)
    cuteSetHears(self, held);
  return isIn;
}

//  bool QAbstractBarSeries::remove(QBarSet *set)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QAbstractBarSeries6removeEP7QBarSet(
    QAbstractBarSeries *self,
    QBarSet *set) {
  return self->remove(set);
}

//  bool QAbstractBarSeries::take(QBarSet *set)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QAbstractBarSeries4takeEP7QBarSet(
    QAbstractBarSeries *self,
    QBarSet *set) {
  return cuteSetIsOut(self, self->take(set), set);
}

//  bool QAbstractBarSeries::append(const QList<QBarSet *> &sets)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QAbstractBarSeries6appendERK5QListIP7QBarSetE(
    QAbstractBarSeries *self,
    const QList<QBarSet *> *sets) {
  QList<QPointer<QBarSet>> held;
  for (QBarSet *each : *sets)
    held.append(each);
  const bool isIn = self->append(*sets);
  if (isIn)
    for (const auto &each : std::as_const(held))
      cuteSetHears(self, each);
  return isIn;
}

//  bool QAbstractBarSeries::insert(int index, QBarSet *set)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QAbstractBarSeries6insertEiP7QBarSet(
    QAbstractBarSeries *self,
    int index,
    QBarSet *set) {
  const QPointer<QBarSet> held(set);
  const bool isIn = self->insert(index, set);
  if (isIn)
    cuteSetHears(self, held);
  return isIn;
}

//  int QAbstractBarSeries::count() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK18QAbstractBarSeries5countEv(const QAbstractBarSeries *self) {
  return self->count();
}

//  QList<QBarSet *> QAbstractBarSeries::barSets() const
extern "C" Q_DECL_EXPORT
QList<QBarSet *> *ritual_ZNK18QAbstractBarSeries7barSetsEv(
    const QAbstractBarSeries *self) {
  return new QList<QBarSet *>(self->barSets());
}

//  void QAbstractBarSeries::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractBarSeries5clearEv(QAbstractBarSeries *self) {
  self->clear();
}

//  void QAbstractBarSeries::setLabelsVisible(bool visible)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractBarSeries16setLabelsVisibleEb(
    QAbstractBarSeries *self,
    bool visible) {
  self->setLabelsVisible(visible);
}

//  bool QAbstractBarSeries::isLabelsVisible() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QAbstractBarSeries15isLabelsVisibleEv(
    const QAbstractBarSeries *self) {
  return self->isLabelsVisible();
}

//  void QAbstractBarSeries::setLabelsFormat(const QString &format)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractBarSeries15setLabelsFormatERK7QString(
    QAbstractBarSeries *self,
    const QString *format) {
  self->setLabelsFormat(*format);
}

//  QString QAbstractBarSeries::labelsFormat() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK18QAbstractBarSeries12labelsFormatEv(
    const QAbstractBarSeries *self) {
  return new QString(self->labelsFormat());
}

//  void QAbstractBarSeries::setLabelsAngle(qreal angle)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractBarSeries14setLabelsAngleEd(
    QAbstractBarSeries *self,
    qreal angle) {
  self->setLabelsAngle(angle);
}

//  qreal QAbstractBarSeries::labelsAngle() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK18QAbstractBarSeries11labelsAngleEv(
    const QAbstractBarSeries *self) {
  return self->labelsAngle();
}

//  void
//      QAbstractBarSeries::setLabelsPosition(QAbstractBarSeries::LabelsPosit
//      ion position)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractBarSeries17setLabelsPositionENS_14LabelsPositionE(
    QAbstractBarSeries *self,
    QAbstractBarSeries::LabelsPosition position) {
  self->setLabelsPosition(position);
}

//  QAbstractBarSeries::LabelsPosition QAbstractBarSeries::labelsPosition()
//      const
extern "C" Q_DECL_EXPORT
QAbstractBarSeries::LabelsPosition ritual_ZNK18QAbstractBarSeries14labelsPositionEv(
    const QAbstractBarSeries *self) {
  return self->labelsPosition();
}

//  void QAbstractBarSeries::setLabelsPrecision(int precision)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractBarSeries18setLabelsPrecisionEi(
    QAbstractBarSeries *self,
    int precision) {
  self->setLabelsPrecision(precision);
}

//  int QAbstractBarSeries::labelsPrecision() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK18QAbstractBarSeries15labelsPrecisionEv(
    const QAbstractBarSeries *self) {
  return self->labelsPrecision();
}

//  void QAbstractBarSeries::clicked(int index, QBarSet *barset)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractBarSeries7clickedEiP7QBarSet(
    QAbstractBarSeries *self,
    int index,
    QBarSet *barset) {
  self->clicked(index, barset);
}

//  void QAbstractBarSeries::hovered(bool status, int index, QBarSet *barset)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractBarSeries7hoveredEbiP7QBarSet(
    QAbstractBarSeries *self,
    bool status,
    int index,
    QBarSet *barset) {
  self->hovered(status, index, barset);
}

//  void QAbstractBarSeries::pressed(int index, QBarSet *barset)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractBarSeries7pressedEiP7QBarSet(
    QAbstractBarSeries *self,
    int index,
    QBarSet *barset) {
  self->pressed(index, barset);
}

//  void QAbstractBarSeries::released(int index, QBarSet *barset)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractBarSeries8releasedEiP7QBarSet(
    QAbstractBarSeries *self,
    int index,
    QBarSet *barset) {
  self->released(index, barset);
}

//  void QAbstractBarSeries::doubleClicked(int index, QBarSet *barset)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractBarSeries13doubleClickedEiP7QBarSet(
    QAbstractBarSeries *self,
    int index,
    QBarSet *barset) {
  self->doubleClicked(index, barset);
}

//  void QAbstractBarSeries::countChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractBarSeries12countChangedEv(
    QAbstractBarSeries *self) {
  self->countChanged();
}

//  void QAbstractBarSeries::labelsVisibleChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractBarSeries20labelsVisibleChangedEv(
    QAbstractBarSeries *self) {
  self->labelsVisibleChanged();
}

//  void QAbstractBarSeries::labelsFormatChanged(const QString &format)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractBarSeries19labelsFormatChangedERK7QString(
    QAbstractBarSeries *self,
    const QString *format) {
  self->labelsFormatChanged(*format);
}

//  void QAbstractBarSeries::labelsPositionChanged(QAbstractBarSeries::Labels
//      Position position)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractBarSeries21labelsPositionChangedENS_14LabelsPositionE(
    QAbstractBarSeries *self,
    QAbstractBarSeries::LabelsPosition position) {
  self->labelsPositionChanged(position);
}

//  void QAbstractBarSeries::labelsAngleChanged(qreal angle)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractBarSeries18labelsAngleChangedEd(
    QAbstractBarSeries *self,
    qreal angle) {
  self->labelsAngleChanged(angle);
}

//  void QAbstractBarSeries::labelsPrecisionChanged(int precision)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractBarSeries22labelsPrecisionChangedEi(
    QAbstractBarSeries *self,
    int precision) {
  self->labelsPrecisionChanged(precision);
}

//  void QAbstractBarSeries::barsetsAdded(const QList<QBarSet *> &sets)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractBarSeries12barsetsAddedERK5QListIP7QBarSetE(
    QAbstractBarSeries *self,
    const QList<QBarSet *> *sets) {
  self->barsetsAdded(*sets);
}

//  void QAbstractBarSeries::barsetsRemoved(const QList<QBarSet *> &sets)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractBarSeries14barsetsRemovedERK5QListIP7QBarSetE(
    QAbstractBarSeries *self,
    const QList<QBarSet *> *sets) {
  self->barsetsRemoved(*sets);
}

//  a Python function taken by a CuteQAbstractBarSeries, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAbstractBarSeries(
    QAbstractBarSeries *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAbstractBarSeries *>(self)->take(key, call);
}

//  the method list moc wrote for QAbstractBarSeries, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QAbstractBarSeries() {
  return &QAbstractBarSeries::staticMetaObject;
}

#endif  // QT_CONFIG(charts_bar_chart)
