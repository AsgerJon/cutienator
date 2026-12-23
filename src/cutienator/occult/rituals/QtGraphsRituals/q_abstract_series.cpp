//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphs/qabstractseries.h, Qt 6.12.0. Changes made here are lost, save
//  the class CuteAxisUsers, the four rituals of 'axisX' and 'axisY' that ask
//  it, CuteHeldUsers, cuteNoteHeld, cuteLeaveGraph, CuteSeriesLeaver, and
//  the rituals ritual_ZNK15QAbstractSeries5graphEv and
//  ritual_cute_abstract_series_leave_later, written by hand on 2026-12-16,
//  and the look at some properties ('cuteChecked'), written by hand on
//  2026-12-23, and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <QtGraphs/qgraphsglobal.h>
#if (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom)))
#include <QtGraphs/QtGraphs>
#include <QtGraphs/qabstractseries.h>
#include <QtCore/qstring.h>
#include <QtCore/qpoint.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qcoreapplication.h>
#include <QtCore/qhash.h>
#include <QtCore/qpointer.h>
#include <QtGui/qevent.h>
#include <QtQuick/qquickitem.h>
#include <QtCore/qlist.h>
#include <cstring>
#include <QtQml/QQmlListProperty>
#include <QtCore/QObject>
#include <utility>

//  Only a class built on QAbstractSeries may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQAbstractSeries : QAbstractSeries {
  using QAbstractSeries::classBegin;
  using QAbstractSeries::componentComplete;
};

//  Written by hand on 2026-12-16: which series has which axis of its own, of
//  those a program was given or set. Qt tells a series that its axis is gone
//  only where the series is in a graph; else it goes on reading where the
//  axis was. So as one goes, while it can still be read, each series that
//  has it is given none.
class CuteAxisUsers : public QObject {
public:
  QMultiHash<QObject *, QPointer<QAbstractSeries>> users;

  void note(QAbstractSeries *series, QObject *axis) {
    if (!axis || users.contains(axis, QPointer<QAbstractSeries>(series)))
      return;
    users.insert(axis, QPointer<QAbstractSeries>(series));
    connect(
        axis, &QObject::destroyed, this, &CuteAxisUsers::forget,
        static_cast<Qt::ConnectionType>(
            Qt::DirectConnection | Qt::UniqueConnection));
  }

  void forget(QObject *gone) {
    const QList<QPointer<QAbstractSeries>> found = users.values(gone);
    users.remove(gone);
    for (const QPointer<QAbstractSeries> &series : found) {
      if (series && static_cast<QObject *>(series->axisX()) == gone)
        series->setAxisX(nullptr);
      if (series && static_cast<QObject *>(series->axisY()) == gone)
        series->setAxisY(nullptr);
    }
  }

  //  Never removed: Qt may remove an axis as the program ends.
  static CuteAxisUsers *all() {
    static CuteAxisUsers *one = new CuteAxisUsers();
    return one;
  }
};

//  Written by hand on 2026-12-16 (the ledger's P122): who has what that Qt
//  goes on reading after it is gone: the edges of an area, the bar sets of
//  a series, the slices of a pie and of a slice, the component of a
//  delegate. Each 'user' is told by the function handed over with it, as
//  the one it has goes: while that is still whole, where 'deleteLater'
//  removes it; else as it says 'destroyed'.
class CuteHeldUsers : public QObject {
public:
  typedef void (*LetGo)(QObject *user, QObject *gone);
  QMultiHash<QObject *, std::pair<QPointer<QObject>, LetGo>> users;

  void note(QObject *user, QObject *held, LetGo letGo) {
    if (!held)
      return;
    const std::pair<QPointer<QObject>, LetGo> one(user, letGo);
    for (auto at = users.find(held);
         at != users.end() && at.key() == held;) {
      if (*at == one)
        return;
      if (at->first)
        ++at;
      else
        at = users.erase(at);
    }
    if (!users.contains(held) && held->thread() == thread())
      held->installEventFilter(this);
    users.insert(held, one);
    connect(
        held, &QObject::destroyed, this, &CuteHeldUsers::forget,
        static_cast<Qt::ConnectionType>(
            Qt::DirectConnection | Qt::UniqueConnection));
  }

  void forget(QObject *gone) {
    const QList<std::pair<QPointer<QObject>, LetGo>> found =
        users.values(gone);
    users.remove(gone);
    for (const std::pair<QPointer<QObject>, LetGo> &one : found) {
      if (one.first)
        one.second(one.first, gone);
    }
  }

  bool eventFilter(QObject *watched, QEvent *event) override {
    if (event->type() == QEvent::DeferredDelete)
      forget(watched);
    return false;
  }

  //  Never removed: Qt may remove a series as the program ends.
  static CuteHeldUsers *all() {
    static CuteHeldUsers *one = new CuteHeldUsers();
    return one;
  }
};

//  Notes that 'user' has 'held'. The ritual files of the series, of a slice
//  and of an axis declare this function, and call it where such an object
//  is handed over or handed out.
void cuteNoteHeld(
    QObject *user,
    QObject *held,
    void (*letGo)(QObject *user, QObject *gone)) {
  CuteHeldUsers::all()->note(user, held, letGo);
}

#if QT_CONFIG(graphs_2d_donut_pie)
//  Has a pie tell of the slices inside of its slices; written by hand in
//  q_pie_series.cpp.
void cuteNotePie(QPieSeries *pie);
#endif  // QT_CONFIG(graphs_2d_donut_pie)

//  Written by hand on 2026-12-16: takes a series out of its graph, while it
//  is still whole. Three come here: 'removeSeries' of QGraphsView,
//  'deleteLater', and the destructor of each Cute++ class of a series, which
//  declares this. Qt's own destructor of a series tells the graph when the
//  series is no QLineSeries any more, so that what draws it goes on reading
//  it; and what draws bars and pies remembers three things of a series that
//  has left, which ended the program at the next move of the mouse or the
//  next drawing:
//  - that the pointer is over it: so the pointer leaves the graph first;
//  - where each bar is, unless it can be neither selected nor hovered: so it
//    is drawn once as one that can not, with nobody told;
//  - the slices of a pie, which Qt removes then: so the pie is emptied.
//  The graph is asked by name: its header is a private one.
void cuteLeaveGraph(QAbstractSeries *series) {
  QObject *asked = reinterpret_cast<QObject *>(series->graph());
  QQuickItem *graph = qobject_cast<QQuickItem *>(asked);
  if (!graph)
    return;
  if (series->isHovered()) {
    const QPointer<QAbstractSeries> held(series);
    const QPointF away(-1e6, -1e6);
    QHoverEvent left(QEvent::HoverMove, away, away, away);
    QCoreApplication::sendEvent(graph, &left);
    //  A function of the program was told, and may have done anything.
    if (!held || reinterpret_cast<QObject *>(series->graph()) != asked)
      return;
  }
#if QT_CONFIG(graphs_2d_bar)
  if (qobject_cast<QBarSeries *>(series)) {
    const bool selectable = series->isSelectable();
    const bool hoverable = series->isHoverable();
    if (selectable || hoverable) {
      const QSignalBlocker quiet(series);
      series->setSelectable(false);
      series->setHoverable(false);
      graph->ensurePolished();
      series->setSelectable(selectable);
      series->setHoverable(hoverable);
    }
  }
#endif  // QT_CONFIG(graphs_2d_bar)
#if QT_CONFIG(graphs_2d_donut_pie)
  if (QPieSeries *pie = qobject_cast<QPieSeries *>(series)) {
    cuteNotePie(pie);
    pie->clear();
  }
#endif  // QT_CONFIG(graphs_2d_donut_pie)
  QMetaObject::invokeMethod(
      graph, "removeSeries", Qt::DirectConnection,
      Q_ARG(QObject *, static_cast<QObject *>(series)));
}

//  A QAbstractSeries that Python can take functions over in. Every QAbstractSeries
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQAbstractSeriesCall0)(const void *, int *);
typedef void (*CuteQAbstractSeriesCall1)(const void *, int *);
typedef int (*CuteQAbstractSeriesCall2)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQAbstractSeriesCall3)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQAbstractSeriesCall4)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractSeriesCall5)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractSeriesCall6)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractSeriesCall7)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractSeriesCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractSeriesCall9)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQAbstractSeries : public QAbstractSeries {
public:
  using QAbstractSeries::QAbstractSeries;
  void *taken[10] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN16QQmlParserStatus10classBeginEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQmlParserStatus17componentCompleteEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK15QAbstractSeries4typeEv")) {
      taken[2] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  void QAbstractSeries::classBegin()
  void classBegin() override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQAbstractSeriesCall0 cuteCall = reinterpret_cast<CuteQAbstractSeriesCall0>(taken[0]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSeries::classBegin();
  }

  //  void QAbstractSeries::componentComplete()
  void componentComplete() override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQAbstractSeriesCall1 cuteCall = reinterpret_cast<CuteQAbstractSeriesCall1>(taken[1]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSeries::componentComplete();
  }

  //  SeriesType QAbstractSeries::type() const
  QAbstractSeries::SeriesType type() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQAbstractSeriesCall2 cuteCall = reinterpret_cast<CuteQAbstractSeriesCall2>(taken[2]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAbstractSeries::SeriesType>(cuteGiven);
    }
    return QAbstractSeries::SeriesType();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQAbstractSeriesCall3 cuteCall = reinterpret_cast<CuteQAbstractSeriesCall3>(taken[3]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQAbstractSeriesCall4 cuteCall = reinterpret_cast<CuteQAbstractSeriesCall4>(taken[4]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQAbstractSeriesCall5 cuteCall = reinterpret_cast<CuteQAbstractSeriesCall5>(taken[5]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQAbstractSeriesCall6 cuteCall = reinterpret_cast<CuteQAbstractSeriesCall6>(taken[6]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQAbstractSeriesCall7 cuteCall = reinterpret_cast<CuteQAbstractSeriesCall7>(taken[7]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQAbstractSeriesCall8 cuteCall = reinterpret_cast<CuteQAbstractSeriesCall8>(taken[8]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQAbstractSeriesCall9 cuteCall = reinterpret_cast<CuteQAbstractSeriesCall9>(taken[9]);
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
  //  By hand on 2026-12-23 (the ledger's P250): what asks the cute class
  //  before Qt reads or writes some properties, and the list of these; see
  //  'cuteCheckedProperty' of cute_slot_object.
  bool (*cuteChecked)(QObject *, const void *, QMetaObject::Call, int,
                      void **) = nullptr;
  const void *cuteCheckedList = nullptr;

  const QMetaObject *metaObject() const override {
    return cuteClassMeta ? cuteClassMeta : QAbstractSeries::metaObject();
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
    //  By hand on 2026-12-23: that function and its list, and each read
    //  and write of a property handed to it.
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757467) {
      cuteChecked = reinterpret_cast<bool (*)(
          QObject *, const void *, QMetaObject::Call, int, void **)>(
          cuteArguments[0]);
      cuteCheckedList = cuteArguments[1];
      return 1;
    }
    if (cuteChecked
        && cuteChecked(this, cuteCheckedList, cuteKind, cuteIndex,
                       cuteArguments))
      return -1;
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
    return QAbstractSeries::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QAbstractSeries::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK15QAbstractSeries10metaObjectEv(
    const QAbstractSeries *self) {
  return self->metaObject();
}

//  void *QAbstractSeries::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN15QAbstractSeries11qt_metacastEPKc(
    QAbstractSeries *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QAbstractSeries::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN15QAbstractSeries11qt_metacallEN11QMetaObject4CallEiPPv(
    QAbstractSeries *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QAbstractSeries::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN15QAbstractSeries2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QAbstractSeries::tr(s, c, n));
}

//  void QAbstractSeries::classBegin()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractSeries10classBeginEv(QAbstractSeries *self) {
  self->classBegin();
}

//  void QAbstractSeries::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractSeries17componentCompleteEv(QAbstractSeries *self) {
  self->componentComplete();
}

//  QAbstractSeries::~QAbstractSeries()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractSeriesD1Ev(QAbstractSeries *self) {
  delete self;
}

//  SeriesType QAbstractSeries::type() const
extern "C" Q_DECL_EXPORT
QAbstractSeries::SeriesType ritual_ZNK15QAbstractSeries4typeEv(
    const QAbstractSeries *self) {
  return self->type();
}

//  QString QAbstractSeries::name() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK15QAbstractSeries4nameEv(const QAbstractSeries *self) {
  return new QString(self->name());
}

//  void QAbstractSeries::setName(const QString &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractSeries7setNameERK7QString(
    QAbstractSeries *self,
    const QString *name) {
  self->setName(*name);
}

//  bool QAbstractSeries::isVisible() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QAbstractSeries9isVisibleEv(const QAbstractSeries *self) {
  return self->isVisible();
}

//  void QAbstractSeries::setVisible(bool visible)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractSeries10setVisibleEb(
    QAbstractSeries *self,
    bool visible) {
  self->setVisible(visible);
}

//  bool QAbstractSeries::isSelectable() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QAbstractSeries12isSelectableEv(
    const QAbstractSeries *self) {
  return self->isSelectable();
}

//  void QAbstractSeries::setSelectable(bool selectable)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractSeries13setSelectableEb(
    QAbstractSeries *self,
    bool selectable) {
  self->setSelectable(selectable);
}

//  qreal QAbstractSeries::opacity() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK15QAbstractSeries7opacityEv(const QAbstractSeries *self) {
  return self->opacity();
}

//  void QAbstractSeries::setOpacity(qreal opacity)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractSeries10setOpacityEd(
    QAbstractSeries *self,
    qreal opacity) {
  self->setOpacity(opacity);
}

//  qreal QAbstractSeries::valuesMultiplier() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK15QAbstractSeries16valuesMultiplierEv(
    const QAbstractSeries *self) {
  return self->valuesMultiplier();
}

//  void QAbstractSeries::setValuesMultiplier(qreal valuesMultiplier)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractSeries19setValuesMultiplierEd(
    QAbstractSeries *self,
    qreal valuesMultiplier) {
  self->setValuesMultiplier(valuesMultiplier);
}

//  const QList<QLegendData> QAbstractSeries::legendData() const
extern "C" Q_DECL_EXPORT
QList<QLegendData> *ritual_ZNK15QAbstractSeries10legendDataEv(
    const QAbstractSeries *self) {
  return new QList<QLegendData>(self->legendData());
}

//  void QAbstractSeries::show()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractSeries4showEv(QAbstractSeries *self) {
  self->show();
}

//  void QAbstractSeries::hide()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractSeries4hideEv(QAbstractSeries *self) {
  self->hide();
}

//  QQmlListProperty<QObject> QAbstractSeries::seriesChildren()
extern "C" Q_DECL_EXPORT
QQmlListProperty<QObject> *ritual_ZN15QAbstractSeries14seriesChildrenEv(
    QAbstractSeries *self) {
  return new QQmlListProperty<QObject>(self->seriesChildren());
}

//  bool QAbstractSeries::isHoverable() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QAbstractSeries11isHoverableEv(
    const QAbstractSeries *self) {
  return self->isHoverable();
}

//  void QAbstractSeries::setHoverable(bool newHoverable)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractSeries12setHoverableEb(
    QAbstractSeries *self,
    bool newHoverable) {
  self->setHoverable(newHoverable);
}

//  bool QAbstractSeries::hasLoaded() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QAbstractSeries9hasLoadedEv(const QAbstractSeries *self) {
  return self->hasLoaded();
}

//  bool QAbstractSeries::isHovered() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QAbstractSeries9isHoveredEv(const QAbstractSeries *self) {
  return self->isHovered();
}

//  void QAbstractSeries::setHovered(bool enabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractSeries10setHoveredEb(
    QAbstractSeries *self,
    bool enabled) {
  self->setHovered(enabled);
}

//  QAbstractAxis *QAbstractSeries::axisX() const
extern "C" Q_DECL_EXPORT
QAbstractAxis *ritual_ZNK15QAbstractSeries5axisXEv(
    QAbstractSeries *self) {
  QAbstractAxis *given = self->axisX();
  CuteAxisUsers::all()->note(self, given);
  return given;
}

//  void QAbstractSeries::setAxisX(QAbstractAxis *newAxisX)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractSeries8setAxisXEP13QAbstractAxis(
    QAbstractSeries *self,
    QAbstractAxis *newAxisX) {
  CuteAxisUsers::all()->note(self, newAxisX);
  self->setAxisX(newAxisX);
}

//  QAbstractAxis *QAbstractSeries::axisY() const
extern "C" Q_DECL_EXPORT
QAbstractAxis *ritual_ZNK15QAbstractSeries5axisYEv(
    QAbstractSeries *self) {
  QAbstractAxis *given = self->axisY();
  CuteAxisUsers::all()->note(self, given);
  return given;
}

//  void QAbstractSeries::setAxisY(QAbstractAxis *newAxisY)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractSeries8setAxisYEP13QAbstractAxis(
    QAbstractSeries *self,
    QAbstractAxis *newAxisY) {
  CuteAxisUsers::all()->note(self, newAxisY);
  self->setAxisY(newAxisY);
}

//  QGraphsView *QAbstractSeries::graph() const, written by hand on
//  2026-12-16: an eldritch class, which Qt hands out here.
extern "C" Q_DECL_EXPORT
QGraphsView *ritual_ZNK15QAbstractSeries5graphEv(
    const QAbstractSeries *self) {
  return self->graph();
}

//  Written by hand on 2026-12-16: has a series leave its graph right before
//  Qt removes it on a 'deleteLater', for a series QML made, which has no
//  Cute++ class; see 'cuteLeaveGraph'.
class CuteSeriesLeaver : public QObject {
public:
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (event->type() == QEvent::DeferredDelete) {
      if (QAbstractSeries *series = qobject_cast<QAbstractSeries *>(watched))
        cuteLeaveGraph(series);
    }
    return false;
  }

  //  Never removed: Qt may remove a series as the program ends.
  static CuteSeriesLeaver *all() {
    static CuteSeriesLeaver *one = new CuteSeriesLeaver();
    return one;
  }
};

extern "C" Q_DECL_EXPORT
void ritual_cute_abstract_series_leave_later(QAbstractSeries *self) {
  self->installEventFilter(CuteSeriesLeaver::all());
}

//  int QAbstractSeries::zValue() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK15QAbstractSeries6zValueEv(const QAbstractSeries *self) {
  return self->zValue();
}

//  void QAbstractSeries::setZValue(int newDrawOrder)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractSeries9setZValueEi(
    QAbstractSeries *self,
    int newDrawOrder) {
  self->setZValue(newDrawOrder);
}

//  void QAbstractSeries::update()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractSeries6updateEv(QAbstractSeries *self) {
  self->update();
}

//  void QAbstractSeries::nameChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractSeries11nameChangedEv(QAbstractSeries *self) {
  self->nameChanged();
}

//  void QAbstractSeries::visibleChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractSeries14visibleChangedEv(QAbstractSeries *self) {
  self->visibleChanged();
}

//  void QAbstractSeries::selectableChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractSeries17selectableChangedEv(QAbstractSeries *self) {
  self->selectableChanged();
}

//  void QAbstractSeries::hoverableChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractSeries16hoverableChangedEv(QAbstractSeries *self) {
  self->hoverableChanged();
}

//  void QAbstractSeries::opacityChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractSeries14opacityChangedEv(QAbstractSeries *self) {
  self->opacityChanged();
}

//  void QAbstractSeries::valuesMultiplierChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractSeries23valuesMultiplierChangedEv(
    QAbstractSeries *self) {
  self->valuesMultiplierChanged();
}

//  void QAbstractSeries::legendDataChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractSeries17legendDataChangedEv(QAbstractSeries *self) {
  self->legendDataChanged();
}

//  void QAbstractSeries::hoverEnter(const QString &seriesName, QPointF
//      position, QPointF value)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractSeries10hoverEnterERK7QString7QPointFS3_(
    QAbstractSeries *self,
    const QString *seriesName,
    const QPointF *position,
    const QPointF *value) {
  self->hoverEnter(*seriesName, *position, *value);
}

//  void QAbstractSeries::hoverExit(const QString &seriesName, QPointF
//      position)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractSeries9hoverExitERK7QString7QPointF(
    QAbstractSeries *self,
    const QString *seriesName,
    const QPointF *position) {
  self->hoverExit(*seriesName, *position);
}

//  void QAbstractSeries::hover(const QString &seriesName, QPointF position,
//      QPointF value)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractSeries5hoverERK7QString7QPointFS3_(
    QAbstractSeries *self,
    const QString *seriesName,
    const QPointF *position,
    const QPointF *value) {
  self->hover(*seriesName, *position, *value);
}

//  void QAbstractSeries::hoveredChanged(bool hovered)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractSeries14hoveredChangedEb(
    QAbstractSeries *self,
    bool hovered) {
  self->hoveredChanged(hovered);
}

//  void QAbstractSeries::axisXChanged(QAbstractAxis *newAxis)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractSeries12axisXChangedEP13QAbstractAxis(
    QAbstractSeries *self,
    QAbstractAxis *newAxis) {
  self->axisXChanged(newAxis);
}

//  void QAbstractSeries::axisYChanged(QAbstractAxis *newAxis)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractSeries12axisYChangedEP13QAbstractAxis(
    QAbstractSeries *self,
    QAbstractAxis *newAxis) {
  self->axisYChanged(newAxis);
}

//  void QAbstractSeries::zValueChanged(int z)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QAbstractSeries13zValueChangedEi(
    QAbstractSeries *self,
    int z) {
  self->zValueChanged(z);
}

//  QAbstractSeries as the QQmlParserStatus it is built on
extern "C" Q_DECL_EXPORT
QQmlParserStatus *ritual_cast_QAbstractSeries_QQmlParserStatus(
    QAbstractSeries *self) {
  return static_cast<QQmlParserStatus *>(self);
}

//  a Python function taken by a CuteQAbstractSeries, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAbstractSeries(
    QAbstractSeries *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAbstractSeries *>(self)->take(key, call);
}

//  the method list moc wrote for QAbstractSeries, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QAbstractSeries() {
  return &QAbstractSeries::staticMetaObject;
}

//  void QAbstractSeries::classBegin()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QAbstractSeries10classBeginEv(QAbstractSeries *self) {
  static_cast<OwnQAbstractSeries *>(self)->OwnQAbstractSeries::classBegin();
}

//  void QAbstractSeries::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QAbstractSeries17componentCompleteEv(
    QAbstractSeries *self) {
  static_cast<OwnQAbstractSeries *>(self)->OwnQAbstractSeries::componentComplete();
}

//  a QQmlListProperty<QObject> a ritual of QAbstractSeries gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QAbstractSeries__QQmlListProperty_QObject(
    QQmlListProperty<QObject> *self) {
  delete self;
}

#endif  // (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom)))
