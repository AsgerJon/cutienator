//  Written by hand on 2026-12-24, whole, and kept by hand (the ledger's
//  P299): a QValueAxis has no more ticks than can be drawn.
//
//  With 'TicksDynamic' Qt makes one tick after another from one end of the
//  range to the other, and several objects for each. An interval of 1, right
//  for a range of 100, gives 1.7e12 of them for one of time stamps, and one
//  too small to tell apart there, or below 0, gives them without end: the
//  memory was used up. Such an axis shows no tick, which an interval of 0
//  has Qt do, until they fit. The interval the program gave is kept, for
//  'tickInterval' and for the next range. 'minChanged' and 'maxChanged' come
//  before Qt makes the ticks, whoever changes the range.
#include <QtCharts/qvalueaxis.h>
#include <QtCore/qdebug.h>
#include <QtCore/qhash.h>
#include <QtCore/qscopedvaluerollback.h>
#include <memory>

namespace {
constexpr qreal MOST_TICKS = 10000;

struct CuteTicks {
  qreal own = 0;  // the interval the program gave, where 'isHeld'
  bool isHeld = false;
  bool isBusy = false;
  bool isTold = false;
};

QHash<const QObject *, std::shared_ptr<CuteTicks>> &cuteTicks() {
  static QHash<const QObject *, std::shared_ptr<CuteTicks>> all;
  return all;
}

//  What the ticks of an axis come from.
struct CuteScale {
  qreal low, high, interval, anchor;
  int minor;
  QValueAxis::TickType type;

  bool isTooMuch() const {
    if (type != QValueAxis::TicksDynamic || !(interval > 0 || interval < 0))
      return false;
    const qreal step = interval / (qMax(minor, 0) + 1);
    const qreal far = qMax(qMax(qAbs(low), qAbs(high)), qAbs(anchor));
    return interval < 0 || far + step / 4 == far
        || (high - low) / step > MOST_TICKS;
  }
};

CuteScale cuteScaleOf(const QValueAxis *axis, const CuteTicks &one) {
  return {axis->min(), axis->max(),
          one.isHeld ? one.own : axis->tickInterval(), axis->tickAnchor(),
          axis->minorTickCount(), axis->tickType()};
}

//  Holds the ticks back, or lets them be, as a scale has it.
void cuteSettle(QValueAxis *axis, CuteTicks *one, const CuteScale &scale) {
  const bool isTooMuch = scale.isTooMuch();
  if (one->isBusy || isTooMuch == one->isHeld)
    return;
  one->own = scale.interval;
  one->isHeld = isTooMuch;
  one->isTold = false;
  const QScopedValueRollback<bool> busy(one->isBusy, true);
  axis->setTickInterval(isTooMuch ? 0 : scale.interval);
}

//  Says so, once, where an axis shows no tick.
void cuteTell(const QValueAxis *axis, CuteTicks *one) {
  if (!one->isHeld || one->isTold)
    return;
  one->isTold = true;
  qWarning().noquote() << "A QValueAxis from" << axis->min() << "to"
      << axis->max() << "with a tick each" << one->own
      << "has more ticks than can be drawn, and shows none";
}

std::shared_ptr<CuteTicks> cuteTicksOf(QValueAxis *axis) {
  auto &all = cuteTicks();
  std::shared_ptr<CuteTicks> one = all.value(axis);
  if (one)
    return one;
  one = std::make_shared<CuteTicks>();
  all.insert(axis, one);
  CuteTicks *const held = one.get();
  const auto look = [axis, held] {
    //  An interval that came another way than by the ritual.
    if (held->isHeld && !held->isBusy && axis->tickInterval() != 0)
      held->isHeld = false;
    cuteSettle(axis, held, cuteScaleOf(axis, *held));
  };
  const auto lookAndTell = [axis, held, look] {
    look();
    if (!held->isBusy)
      cuteTell(axis, held);
  };
  QObject::connect(axis, &QValueAxis::minChanged, axis, look);
  QObject::connect(axis, &QValueAxis::maxChanged, axis, look);
  QObject::connect(axis, &QValueAxis::rangeChanged, axis,
                   [axis, held] { cuteTell(axis, held); });
  QObject::connect(axis, &QValueAxis::tickTypeChanged, axis,
                   lookAndTell);
  QObject::connect(axis, &QValueAxis::tickAnchorChanged, axis, look);
  QObject::connect(axis, &QValueAxis::tickIntervalChanged, axis,
                   lookAndTell);
  QObject::connect(axis, &QValueAxis::minorTickCountChanged, axis, look);
  QObject::connect(axis, &QObject::destroyed,
                   [axis, one] { cuteTicks().remove(axis); });
  return one;
}

//  Makes a change to an axis: held back before, where the ticks would be too
//  many after it, and let be after, where they fit then.
template <typename Change>
void cuteChange(QValueAxis *axis, CuteTicks *one, const CuteScale &after,
                Change change) {
  if (after.isTooMuch())
    cuteSettle(axis, one, after);
  change();
  cuteSettle(axis, one, cuteScaleOf(axis, *one));
  cuteTell(axis, one);
}
}  // namespace

//  Has the ticks of an axis looked at whenever something changes.
void cuteWatchTicks(QValueAxis *axis) {
  cuteTicksOf(axis);
}

void cuteSetRange(QValueAxis *axis, qreal low, qreal high) {
  const auto one = cuteTicksOf(axis);
  CuteScale after = cuteScaleOf(axis, *one);
  after.low = low;
  after.high = high;
  cuteChange(axis, one.get(), after, [&] { axis->setRange(low, high); });
}

void cuteSetMinorTickCount(QValueAxis *axis, int count) {
  const auto one = cuteTicksOf(axis);
  CuteScale after = cuteScaleOf(axis, *one);
  after.minor = count;
  cuteChange(axis, one.get(), after,
             [&] { axis->setMinorTickCount(count); });
}

void cuteSetTickAnchor(QValueAxis *axis, qreal anchor) {
  const auto one = cuteTicksOf(axis);
  CuteScale after = cuteScaleOf(axis, *one);
  after.anchor = anchor;
  cuteChange(axis, one.get(), after, [&] { axis->setTickAnchor(anchor); });
}

void cuteSetTickType(QValueAxis *axis, QValueAxis::TickType type) {
  const auto one = cuteTicksOf(axis);
  CuteScale after = cuteScaleOf(axis, *one);
  after.type = type;
  cuteChange(axis, one.get(), after, [&] { axis->setTickType(type); });
}

void cuteSetTickInterval(QValueAxis *axis, qreal interval) {
  const auto one = cuteTicksOf(axis);
  CuteScale after = cuteScaleOf(axis, *one);
  after.interval = interval;
  if (one->isHeld)
    one->own = interval;
  const bool isTooMuch = after.isTooMuch();
  cuteChange(axis, one.get(), after, [&] {
    if (!isTooMuch) {
      one->isHeld = false;
      axis->setTickInterval(interval);
    }
  });
}

//  The interval the program gave.
qreal cuteOwnInterval(const QValueAxis *axis) {
  const std::shared_ptr<CuteTicks> one = cuteTicks().value(axis);
  return one && one->isHeld ? one->own : axis->tickInterval();
}
