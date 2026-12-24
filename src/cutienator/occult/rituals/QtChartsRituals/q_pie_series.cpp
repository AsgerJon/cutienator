//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/qpieseries.h, Qt 6.12.0. Changes made here are lost, save
//  'cuteSliceHears', 'append', 'QPieSeries', 'insert', 'take', written by
//  hand on 2026-12-24, and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <QtCharts/qchartglobal.h>
#include <QtCore/qcoreevent.h>
#include <QtCore/qpointer.h>
#if QT_CONFIG(charts_pie_chart)
#include <QtCharts/qpieseries.h>
#include <QtCore/qstring.h>
#include <QtCharts/qpieslice.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>
#include <utility>

//  A QPieSeries that Python can take functions over in. Every QPieSeries
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef int (*CuteQPieSeriesCall0)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQPieSeriesCall1)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQPieSeriesCall2)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPieSeriesCall3)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPieSeriesCall4)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPieSeriesCall5)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPieSeriesCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPieSeriesCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQPieSeries : public QPieSeries {
public:
  using QPieSeries::QPieSeries;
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

  //  QAbstractSeries::SeriesType QPieSeries::type() const
  QAbstractSeries::SeriesType type() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQPieSeriesCall0 cuteCall = reinterpret_cast<CuteQPieSeriesCall0>(taken[0]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAbstractSeries::SeriesType>(cuteGiven);
    }
    return QPieSeries::type();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQPieSeriesCall1 cuteCall = reinterpret_cast<CuteQPieSeriesCall1>(taken[1]);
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
      CuteQPieSeriesCall2 cuteCall = reinterpret_cast<CuteQPieSeriesCall2>(taken[2]);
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
      CuteQPieSeriesCall3 cuteCall = reinterpret_cast<CuteQPieSeriesCall3>(taken[3]);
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
      CuteQPieSeriesCall4 cuteCall = reinterpret_cast<CuteQPieSeriesCall4>(taken[4]);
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
      CuteQPieSeriesCall5 cuteCall = reinterpret_cast<CuteQPieSeriesCall5>(taken[5]);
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
      CuteQPieSeriesCall6 cuteCall = reinterpret_cast<CuteQPieSeriesCall6>(taken[6]);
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
      CuteQPieSeriesCall7 cuteCall = reinterpret_cast<CuteQPieSeriesCall7>(taken[7]);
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
    return cuteClassMeta ? cuteClassMeta : QPieSeries::metaObject();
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
    return QPieSeries::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QPieSeries::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK10QPieSeries10metaObjectEv(
    const QPieSeries *self) {
  return self->metaObject();
}

//  void *QPieSeries::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN10QPieSeries11qt_metacastEPKc(
    QPieSeries *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QPieSeries::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN10QPieSeries11qt_metacallEN11QMetaObject4CallEiPPv(
    QPieSeries *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QPieSeries::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN10QPieSeries2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QPieSeries::tr(s, c, n));
}

//  QPieSeries::QPieSeries(QObject *parent)
extern "C" Q_DECL_EXPORT
QPieSeries *ritual_ZN10QPieSeriesC1EP7QObject(QObject *parent) {
  return new CuteQPieSeries(parent);
}

//  QPieSeries::~QPieSeries()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QPieSeriesD1Ev(QPieSeries *self) {
  delete self;
}

//  QAbstractSeries::SeriesType QPieSeries::type() const
extern "C" Q_DECL_EXPORT
QAbstractSeries::SeriesType ritual_ZNK10QPieSeries4typeEv(
    const QPieSeries *self) {
  return self->type();
}

//  By hand on 2026-12-23 (the ledger's P245): a slice a program removes by
//  'deleteLater' is taken out of its series first, as the event that removes
//  it comes. Qt left it there, and the next look at the series read freed
//  memory.
namespace {
class CuteSliceGoing final : public QObject {
public:
  CuteSliceGoing(QPieSlice *slice, QPieSeries *series) : m_series(series) {
    slice->installEventFilter(this);
    connect(slice, &QObject::destroyed, this, &QObject::deleteLater);
  }

  bool eventFilter(QObject *object, QEvent *event) override {
    if (event->type() == QEvent::DeferredDelete && m_series)
      m_series->take(static_cast<QPieSlice *>(object));
    return false;
  }

private:
  const QPointer<QPieSeries> m_series;
};
}  // namespace

static void cuteSliceHears(QPieSeries *series,
                           const QPointer<QPieSlice> &slice) {
  if (slice && slice->series() == series)
    new CuteSliceGoing(slice, series);
}

//  bool QPieSeries::append(QPieSlice *slice)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10QPieSeries6appendEP9QPieSlice(
    QPieSeries *self,
    QPieSlice *slice) {
  const QPointer<QPieSlice> held(slice);
  const bool isIn = self->append(slice);
  if (isIn)
    cuteSliceHears(self, held);
  return isIn;
}

//  bool QPieSeries::append(const QList<QPieSlice *> &slices)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10QPieSeries6appendERK5QListIP9QPieSliceE(
    QPieSeries *self,
    const QList<QPieSlice *> *slices) {
  QList<QPointer<QPieSlice>> held;
  for (QPieSlice *each : *slices)
    held.append(each);
  const bool isIn = self->append(*slices);
  if (isIn)
    for (const auto &each : std::as_const(held))
      cuteSliceHears(self, each);
  return isIn;
}

//  QPieSeries &QPieSeries::operator<<(QPieSlice *slice)
extern "C" Q_DECL_EXPORT
QPieSeries *ritual_ZN10QPieSerieslsEP9QPieSlice(
    QPieSeries *self,
    QPieSlice *slice) {
  const QPointer<QPieSlice> held(slice);
  self->operator<<(slice);
  cuteSliceHears(self, held);
  return self;
}

//  QPieSlice *QPieSeries::append(const QString &label, qreal value)
extern "C" Q_DECL_EXPORT
QPieSlice *ritual_ZN10QPieSeries6appendERK7QStringd(
    QPieSeries *self,
    const QString *label,
    qreal value) {
  QPieSlice *const slice = self->append(*label, value);
  cuteSliceHears(self, slice);
  return slice;
}

//  bool QPieSeries::insert(int index, QPieSlice *slice)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10QPieSeries6insertEiP9QPieSlice(
    QPieSeries *self,
    int index,
    QPieSlice *slice) {
  const QPointer<QPieSlice> held(slice);
  const bool isIn = self->insert(index, slice);
  if (isIn)
    cuteSliceHears(self, held);
  return isIn;
}

//  bool QPieSeries::remove(QPieSlice *slice)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10QPieSeries6removeEP9QPieSlice(
    QPieSeries *self,
    QPieSlice *slice) {
  return self->remove(slice);
}

//  bool QPieSeries::take(QPieSlice *slice)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10QPieSeries4takeEP9QPieSlice(
    QPieSeries *self,
    QPieSlice *slice) {
  //  By hand on 2026-12-24 (the ledger's P280): Qt leaves it the series as
  //  its parent, with which it went.
  const bool isOut = self->take(slice);
  if (isOut && slice->parent() == self)
    slice->setParent(nullptr);
  return isOut;
}

//  void QPieSeries::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QPieSeries5clearEv(QPieSeries *self) {
  self->clear();
}

//  QList<QPieSlice *> QPieSeries::slices() const
extern "C" Q_DECL_EXPORT
QList<QPieSlice *> *ritual_ZNK10QPieSeries6slicesEv(const QPieSeries *self) {
  return new QList<QPieSlice *>(self->slices());
}

//  int QPieSeries::count() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10QPieSeries5countEv(const QPieSeries *self) {
  return self->count();
}

//  bool QPieSeries::isEmpty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QPieSeries7isEmptyEv(const QPieSeries *self) {
  return self->isEmpty();
}

//  qreal QPieSeries::sum() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK10QPieSeries3sumEv(const QPieSeries *self) {
  return self->sum();
}

//  void QPieSeries::setHoleSize(qreal holeSize)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QPieSeries11setHoleSizeEd(QPieSeries *self, qreal holeSize) {
  self->setHoleSize(holeSize);
}

//  qreal QPieSeries::holeSize() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK10QPieSeries8holeSizeEv(const QPieSeries *self) {
  return self->holeSize();
}

//  void QPieSeries::setHorizontalPosition(qreal relativePosition)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QPieSeries21setHorizontalPositionEd(
    QPieSeries *self,
    qreal relativePosition) {
  self->setHorizontalPosition(relativePosition);
}

//  qreal QPieSeries::horizontalPosition() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK10QPieSeries18horizontalPositionEv(const QPieSeries *self) {
  return self->horizontalPosition();
}

//  void QPieSeries::setVerticalPosition(qreal relativePosition)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QPieSeries19setVerticalPositionEd(
    QPieSeries *self,
    qreal relativePosition) {
  self->setVerticalPosition(relativePosition);
}

//  qreal QPieSeries::verticalPosition() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK10QPieSeries16verticalPositionEv(const QPieSeries *self) {
  return self->verticalPosition();
}

//  void QPieSeries::setPieSize(qreal relativeSize)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QPieSeries10setPieSizeEd(
    QPieSeries *self,
    qreal relativeSize) {
  self->setPieSize(relativeSize);
}

//  qreal QPieSeries::pieSize() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK10QPieSeries7pieSizeEv(const QPieSeries *self) {
  return self->pieSize();
}

//  void QPieSeries::setPieStartAngle(qreal startAngle)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QPieSeries16setPieStartAngleEd(
    QPieSeries *self,
    qreal startAngle) {
  self->setPieStartAngle(startAngle);
}

//  qreal QPieSeries::pieStartAngle() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK10QPieSeries13pieStartAngleEv(const QPieSeries *self) {
  return self->pieStartAngle();
}

//  void QPieSeries::setPieEndAngle(qreal endAngle)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QPieSeries14setPieEndAngleEd(
    QPieSeries *self,
    qreal endAngle) {
  self->setPieEndAngle(endAngle);
}

//  qreal QPieSeries::pieEndAngle() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK10QPieSeries11pieEndAngleEv(const QPieSeries *self) {
  return self->pieEndAngle();
}

//  void QPieSeries::setLabelsVisible(bool visible)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QPieSeries16setLabelsVisibleEb(
    QPieSeries *self,
    bool visible) {
  self->setLabelsVisible(visible);
}

//  void QPieSeries::setLabelsPosition(QPieSlice::LabelPosition position)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QPieSeries17setLabelsPositionEN9QPieSlice13LabelPositionE(
    QPieSeries *self,
    QPieSlice::LabelPosition position) {
  self->setLabelsPosition(position);
}

//  void QPieSeries::added(const QList<QPieSlice *> &slices)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QPieSeries5addedERK5QListIP9QPieSliceE(
    QPieSeries *self,
    const QList<QPieSlice *> *slices) {
  self->added(*slices);
}

//  void QPieSeries::removed(const QList<QPieSlice *> &slices)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QPieSeries7removedERK5QListIP9QPieSliceE(
    QPieSeries *self,
    const QList<QPieSlice *> *slices) {
  self->removed(*slices);
}

//  void QPieSeries::clicked(QPieSlice *slice)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QPieSeries7clickedEP9QPieSlice(
    QPieSeries *self,
    QPieSlice *slice) {
  self->clicked(slice);
}

//  void QPieSeries::hovered(QPieSlice *slice, bool state)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QPieSeries7hoveredEP9QPieSliceb(
    QPieSeries *self,
    QPieSlice *slice,
    bool state) {
  self->hovered(slice, state);
}

//  void QPieSeries::pressed(QPieSlice *slice)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QPieSeries7pressedEP9QPieSlice(
    QPieSeries *self,
    QPieSlice *slice) {
  self->pressed(slice);
}

//  void QPieSeries::released(QPieSlice *slice)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QPieSeries8releasedEP9QPieSlice(
    QPieSeries *self,
    QPieSlice *slice) {
  self->released(slice);
}

//  void QPieSeries::doubleClicked(QPieSlice *slice)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QPieSeries13doubleClickedEP9QPieSlice(
    QPieSeries *self,
    QPieSlice *slice) {
  self->doubleClicked(slice);
}

//  void QPieSeries::countChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QPieSeries12countChangedEv(QPieSeries *self) {
  self->countChanged();
}

//  void QPieSeries::sumChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QPieSeries10sumChangedEv(QPieSeries *self) {
  self->sumChanged();
}

//  a Python function taken by a CuteQPieSeries, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QPieSeries(QPieSeries *self, const char *key, void *call) {
  return static_cast<CuteQPieSeries *>(self)->take(key, call);
}

//  the method list moc wrote for QPieSeries, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QPieSeries() {
  return &QPieSeries::staticMetaObject;
}

//  QAbstractSeries::SeriesType QPieSeries::type() const
extern "C" Q_DECL_EXPORT
QAbstractSeries::SeriesType ritual_own_ZNK10QPieSeries4typeEv(
    const QPieSeries *self) {
  return self->QPieSeries::type();
}

#endif  // QT_CONFIG(charts_pie_chart)
