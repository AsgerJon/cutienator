//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/qcandlestickseries.h, Qt 6.12.0. Changes made here are lost,
//  save 'cuteSetHears', 'cuteSetIsOut', 'append', 'insert', 'take', written
//  by hand on 2026-12-24, and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <QtCharts/qchartglobal.h>
#if QT_CONFIG(charts_candlestick_chart)
#include <QtCharts/qcandlestickseries.h>
#include <QtCore/qcoreevent.h>
#include <QtCore/qpointer.h>
#include <QtCore/qstring.h>
#include <QtCharts/qcandlestickset.h>
#include <QtGui/qcolor.h>
#include <QtGui/qbrush.h>
#include <QtGui/qpen.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>
#include <utility>

//  A QCandlestickSeries that Python can take functions over in. Every QCandlestickSeries
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef int (*CuteQCandlestickSeriesCall0)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQCandlestickSeriesCall1)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQCandlestickSeriesCall2)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQCandlestickSeriesCall3)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQCandlestickSeriesCall4)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQCandlestickSeriesCall5)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQCandlestickSeriesCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQCandlestickSeriesCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQCandlestickSeries : public QCandlestickSeries {
public:
  using QCandlestickSeries::QCandlestickSeries;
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

  //  QAbstractSeries::SeriesType QCandlestickSeries::type() const
  QAbstractSeries::SeriesType type() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQCandlestickSeriesCall0 cuteCall = reinterpret_cast<CuteQCandlestickSeriesCall0>(taken[0]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAbstractSeries::SeriesType>(cuteGiven);
    }
    return QCandlestickSeries::type();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQCandlestickSeriesCall1 cuteCall = reinterpret_cast<CuteQCandlestickSeriesCall1>(taken[1]);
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
      CuteQCandlestickSeriesCall2 cuteCall = reinterpret_cast<CuteQCandlestickSeriesCall2>(taken[2]);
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
      CuteQCandlestickSeriesCall3 cuteCall = reinterpret_cast<CuteQCandlestickSeriesCall3>(taken[3]);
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
      CuteQCandlestickSeriesCall4 cuteCall = reinterpret_cast<CuteQCandlestickSeriesCall4>(taken[4]);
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
      CuteQCandlestickSeriesCall5 cuteCall = reinterpret_cast<CuteQCandlestickSeriesCall5>(taken[5]);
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
      CuteQCandlestickSeriesCall6 cuteCall = reinterpret_cast<CuteQCandlestickSeriesCall6>(taken[6]);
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
      CuteQCandlestickSeriesCall7 cuteCall = reinterpret_cast<CuteQCandlestickSeriesCall7>(taken[7]);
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
    return cuteClassMeta ? cuteClassMeta : QCandlestickSeries::metaObject();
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
    return QCandlestickSeries::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QCandlestickSeries::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK18QCandlestickSeries10metaObjectEv(
    const QCandlestickSeries *self) {
  return self->metaObject();
}

//  void *QCandlestickSeries::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN18QCandlestickSeries11qt_metacastEPKc(
    QCandlestickSeries *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QCandlestickSeries::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN18QCandlestickSeries11qt_metacallEN11QMetaObject4CallEiPPv(
    QCandlestickSeries *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QCandlestickSeries::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN18QCandlestickSeries2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QCandlestickSeries::tr(s, c, n));
}

//  QCandlestickSeries::QCandlestickSeries(QObject *parent)
extern "C" Q_DECL_EXPORT
QCandlestickSeries *ritual_ZN18QCandlestickSeriesC1EP7QObject(
    QObject *parent) {
  return new CuteQCandlestickSeries(parent);
}

//  QCandlestickSeries::~QCandlestickSeries()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QCandlestickSeriesD1Ev(QCandlestickSeries *self) {
  delete self;
}

//  By hand on 2026-12-23 (the ledger's P245): a set a program removes by
//  'deleteLater' is taken out of its series first, as the event that removes
//  it comes. Qt left it there, and the next look at the series read freed
//  memory. As in q_pie_series.cpp.
namespace {
class CuteSetGoing final : public QObject {
public:
  CuteSetGoing(QCandlestickSet *set, QCandlestickSeries *series) : m_series(series) {
    set->installEventFilter(this);
    connect(set, &QObject::destroyed, this, &QObject::deleteLater);
  }

  bool eventFilter(QObject *object, QEvent *event) override {
    if (event->type() == QEvent::DeferredDelete && m_series)
      m_series->take(static_cast<QCandlestickSet *>(object));
    return false;
  }

private:
  const QPointer<QCandlestickSeries> m_series;
};
}  // namespace

//  By hand on 2026-12-24 (the ledger's P280): a set is in its series from
//  here on and goes with it. Qt gives some of them no parent, or leaves them
//  that of before, which removed them under the feet of the series. One that
//  a model mapper removed as it came is there no more.
static void cuteSetHears(
    QCandlestickSeries *series,
    const QPointer<QCandlestickSet> &set) {
  if (!set)
    return;
  if (set->parent() != series)
    set->setParent(series);
  new CuteSetGoing(set, series);
}

//  One that is taken out of it belongs to nobody.
static bool cuteSetIsOut(
    const QCandlestickSeries *series,
    bool isOut, QObject *set) {
  if (isOut && set && set->parent() == series)
    set->setParent(nullptr);
  return isOut;
}

//  bool QCandlestickSeries::append(QCandlestickSet *set)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QCandlestickSeries6appendEP15QCandlestickSet(
    QCandlestickSeries *self,
    QCandlestickSet *set) {
  const QPointer<QCandlestickSet> held(set);
  const bool isIn = self->append(set);
  if (isIn)
    cuteSetHears(self, held);
  return isIn;
}

//  bool QCandlestickSeries::remove(QCandlestickSet *set)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QCandlestickSeries6removeEP15QCandlestickSet(
    QCandlestickSeries *self,
    QCandlestickSet *set) {
  return self->remove(set);
}

//  bool QCandlestickSeries::append(const QList<QCandlestickSet *> &sets)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QCandlestickSeries6appendERK5QListIP15QCandlestickSetE(
    QCandlestickSeries *self,
    const QList<QCandlestickSet *> *sets) {
  QList<QPointer<QCandlestickSet>> held;
  for (QCandlestickSet *each : *sets)
    held.append(each);
  const bool isIn = self->append(*sets);
  if (isIn)
    for (const auto &each : std::as_const(held))
      cuteSetHears(self, each);
  return isIn;
}

//  bool QCandlestickSeries::remove(const QList<QCandlestickSet *> &sets)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QCandlestickSeries6removeERK5QListIP15QCandlestickSetE(
    QCandlestickSeries *self,
    const QList<QCandlestickSet *> *sets) {
  return self->remove(*sets);
}

//  bool QCandlestickSeries::insert(int index, QCandlestickSet *set)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QCandlestickSeries6insertEiP15QCandlestickSet(
    QCandlestickSeries *self,
    int index,
    QCandlestickSet *set) {
  const QPointer<QCandlestickSet> held(set);
  const bool isIn = self->insert(index, set);
  if (isIn)
    cuteSetHears(self, held);
  return isIn;
}

//  bool QCandlestickSeries::take(QCandlestickSet *set)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QCandlestickSeries4takeEP15QCandlestickSet(
    QCandlestickSeries *self,
    QCandlestickSet *set) {
  return cuteSetIsOut(self, self->take(set), set);
}

//  void QCandlestickSeries::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QCandlestickSeries5clearEv(QCandlestickSeries *self) {
  self->clear();
}

//  QList<QCandlestickSet *> QCandlestickSeries::sets() const
extern "C" Q_DECL_EXPORT
QList<QCandlestickSet *> *ritual_ZNK18QCandlestickSeries4setsEv(
    const QCandlestickSeries *self) {
  return new QList<QCandlestickSet *>(self->sets());
}

//  int QCandlestickSeries::count() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK18QCandlestickSeries5countEv(const QCandlestickSeries *self) {
  return self->count();
}

//  QAbstractSeries::SeriesType QCandlestickSeries::type() const
extern "C" Q_DECL_EXPORT
QAbstractSeries::SeriesType ritual_ZNK18QCandlestickSeries4typeEv(
    const QCandlestickSeries *self) {
  return self->type();
}

//  void QCandlestickSeries::setMaximumColumnWidth(qreal maximumColumnWidth)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QCandlestickSeries21setMaximumColumnWidthEd(
    QCandlestickSeries *self,
    qreal maximumColumnWidth) {
  self->setMaximumColumnWidth(maximumColumnWidth);
}

//  qreal QCandlestickSeries::maximumColumnWidth() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK18QCandlestickSeries18maximumColumnWidthEv(
    const QCandlestickSeries *self) {
  return self->maximumColumnWidth();
}

//  void QCandlestickSeries::setMinimumColumnWidth(qreal minimumColumnWidth)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QCandlestickSeries21setMinimumColumnWidthEd(
    QCandlestickSeries *self,
    qreal minimumColumnWidth) {
  self->setMinimumColumnWidth(minimumColumnWidth);
}

//  qreal QCandlestickSeries::minimumColumnWidth() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK18QCandlestickSeries18minimumColumnWidthEv(
    const QCandlestickSeries *self) {
  return self->minimumColumnWidth();
}

//  void QCandlestickSeries::setBodyWidth(qreal bodyWidth)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QCandlestickSeries12setBodyWidthEd(
    QCandlestickSeries *self,
    qreal bodyWidth) {
  self->setBodyWidth(bodyWidth);
}

//  qreal QCandlestickSeries::bodyWidth() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK18QCandlestickSeries9bodyWidthEv(
    const QCandlestickSeries *self) {
  return self->bodyWidth();
}

//  void QCandlestickSeries::setBodyOutlineVisible(bool bodyOutlineVisible)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QCandlestickSeries21setBodyOutlineVisibleEb(
    QCandlestickSeries *self,
    bool bodyOutlineVisible) {
  self->setBodyOutlineVisible(bodyOutlineVisible);
}

//  bool QCandlestickSeries::bodyOutlineVisible() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QCandlestickSeries18bodyOutlineVisibleEv(
    const QCandlestickSeries *self) {
  return self->bodyOutlineVisible();
}

//  void QCandlestickSeries::setCapsWidth(qreal capsWidth)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QCandlestickSeries12setCapsWidthEd(
    QCandlestickSeries *self,
    qreal capsWidth) {
  self->setCapsWidth(capsWidth);
}

//  qreal QCandlestickSeries::capsWidth() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK18QCandlestickSeries9capsWidthEv(
    const QCandlestickSeries *self) {
  return self->capsWidth();
}

//  void QCandlestickSeries::setCapsVisible(bool capsVisible)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QCandlestickSeries14setCapsVisibleEb(
    QCandlestickSeries *self,
    bool capsVisible) {
  self->setCapsVisible(capsVisible);
}

//  bool QCandlestickSeries::capsVisible() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QCandlestickSeries11capsVisibleEv(
    const QCandlestickSeries *self) {
  return self->capsVisible();
}

//  void QCandlestickSeries::setIncreasingColor(const QColor
//      &increasingColor)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QCandlestickSeries18setIncreasingColorERK6QColor(
    QCandlestickSeries *self,
    const QColor *increasingColor) {
  self->setIncreasingColor(*increasingColor);
}

//  QColor QCandlestickSeries::increasingColor() const
extern "C" Q_DECL_EXPORT
QColor *ritual_ZNK18QCandlestickSeries15increasingColorEv(
    const QCandlestickSeries *self) {
  return new QColor(self->increasingColor());
}

//  void QCandlestickSeries::setDecreasingColor(const QColor
//      &decreasingColor)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QCandlestickSeries18setDecreasingColorERK6QColor(
    QCandlestickSeries *self,
    const QColor *decreasingColor) {
  self->setDecreasingColor(*decreasingColor);
}

//  QColor QCandlestickSeries::decreasingColor() const
extern "C" Q_DECL_EXPORT
QColor *ritual_ZNK18QCandlestickSeries15decreasingColorEv(
    const QCandlestickSeries *self) {
  return new QColor(self->decreasingColor());
}

//  void QCandlestickSeries::setBrush(const QBrush &brush)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QCandlestickSeries8setBrushERK6QBrush(
    QCandlestickSeries *self,
    const QBrush *brush) {
  self->setBrush(*brush);
}

//  QBrush QCandlestickSeries::brush() const
extern "C" Q_DECL_EXPORT
QBrush *ritual_ZNK18QCandlestickSeries5brushEv(
    const QCandlestickSeries *self) {
  return new QBrush(self->brush());
}

//  void QCandlestickSeries::setPen(const QPen &pen)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QCandlestickSeries6setPenERK4QPen(
    QCandlestickSeries *self,
    const QPen *pen) {
  self->setPen(*pen);
}

//  QPen QCandlestickSeries::pen() const
extern "C" Q_DECL_EXPORT
QPen *ritual_ZNK18QCandlestickSeries3penEv(const QCandlestickSeries *self) {
  return new QPen(self->pen());
}

//  void QCandlestickSeries::clicked(QCandlestickSet *set)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QCandlestickSeries7clickedEP15QCandlestickSet(
    QCandlestickSeries *self,
    QCandlestickSet *set) {
  self->clicked(set);
}

//  void QCandlestickSeries::hovered(bool status, QCandlestickSet *set)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QCandlestickSeries7hoveredEbP15QCandlestickSet(
    QCandlestickSeries *self,
    bool status,
    QCandlestickSet *set) {
  self->hovered(status, set);
}

//  void QCandlestickSeries::pressed(QCandlestickSet *set)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QCandlestickSeries7pressedEP15QCandlestickSet(
    QCandlestickSeries *self,
    QCandlestickSet *set) {
  self->pressed(set);
}

//  void QCandlestickSeries::released(QCandlestickSet *set)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QCandlestickSeries8releasedEP15QCandlestickSet(
    QCandlestickSeries *self,
    QCandlestickSet *set) {
  self->released(set);
}

//  void QCandlestickSeries::doubleClicked(QCandlestickSet *set)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QCandlestickSeries13doubleClickedEP15QCandlestickSet(
    QCandlestickSeries *self,
    QCandlestickSet *set) {
  self->doubleClicked(set);
}

//  void QCandlestickSeries::candlestickSetsAdded(const QList<QCandlestickSet
//      *> &sets)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QCandlestickSeries20candlestickSetsAddedERK5QListIP15QCandlestickSetE(
    QCandlestickSeries *self,
    const QList<QCandlestickSet *> *sets) {
  self->candlestickSetsAdded(*sets);
}

//  void QCandlestickSeries::candlestickSetsRemoved(const
//      QList<QCandlestickSet *> &sets)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QCandlestickSeries22candlestickSetsRemovedERK5QListIP15QCandlestickSetE(
    QCandlestickSeries *self,
    const QList<QCandlestickSet *> *sets) {
  self->candlestickSetsRemoved(*sets);
}

//  void QCandlestickSeries::countChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QCandlestickSeries12countChangedEv(
    QCandlestickSeries *self) {
  self->countChanged();
}

//  void QCandlestickSeries::maximumColumnWidthChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QCandlestickSeries25maximumColumnWidthChangedEv(
    QCandlestickSeries *self) {
  self->maximumColumnWidthChanged();
}

//  void QCandlestickSeries::minimumColumnWidthChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QCandlestickSeries25minimumColumnWidthChangedEv(
    QCandlestickSeries *self) {
  self->minimumColumnWidthChanged();
}

//  void QCandlestickSeries::bodyWidthChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QCandlestickSeries16bodyWidthChangedEv(
    QCandlestickSeries *self) {
  self->bodyWidthChanged();
}

//  void QCandlestickSeries::bodyOutlineVisibilityChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QCandlestickSeries28bodyOutlineVisibilityChangedEv(
    QCandlestickSeries *self) {
  self->bodyOutlineVisibilityChanged();
}

//  void QCandlestickSeries::capsWidthChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QCandlestickSeries16capsWidthChangedEv(
    QCandlestickSeries *self) {
  self->capsWidthChanged();
}

//  void QCandlestickSeries::capsVisibilityChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QCandlestickSeries21capsVisibilityChangedEv(
    QCandlestickSeries *self) {
  self->capsVisibilityChanged();
}

//  void QCandlestickSeries::increasingColorChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QCandlestickSeries22increasingColorChangedEv(
    QCandlestickSeries *self) {
  self->increasingColorChanged();
}

//  void QCandlestickSeries::decreasingColorChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QCandlestickSeries22decreasingColorChangedEv(
    QCandlestickSeries *self) {
  self->decreasingColorChanged();
}

//  void QCandlestickSeries::brushChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QCandlestickSeries12brushChangedEv(
    QCandlestickSeries *self) {
  self->brushChanged();
}

//  void QCandlestickSeries::penChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QCandlestickSeries10penChangedEv(QCandlestickSeries *self) {
  self->penChanged();
}

//  a Python function taken by a CuteQCandlestickSeries, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QCandlestickSeries(
    QCandlestickSeries *self,
    const char *key,
    void *call) {
  return static_cast<CuteQCandlestickSeries *>(self)->take(key, call);
}

//  the method list moc wrote for QCandlestickSeries, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QCandlestickSeries() {
  return &QCandlestickSeries::staticMetaObject;
}

//  QAbstractSeries::SeriesType QCandlestickSeries::type() const
extern "C" Q_DECL_EXPORT
QAbstractSeries::SeriesType ritual_own_ZNK18QCandlestickSeries4typeEv(
    const QCandlestickSeries *self) {
  return self->QCandlestickSeries::type();
}

#endif  // QT_CONFIG(charts_candlestick_chart)
