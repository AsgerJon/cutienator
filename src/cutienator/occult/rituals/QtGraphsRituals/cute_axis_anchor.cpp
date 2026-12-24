//  Written by hand on 2026-12-24, whole, and kept by hand (the ledger's
//  P299): the first tick of a QValueAxis is found at once.
//
//  Qt walks to it from the anchor of the ticks, 0 where a program says
//  nothing, one step at a time and anew for each frame. With a range of time
//  stamps, 1.7e12 to 1.7e12 + 100, that is more steps than anyone waits for;
//  where the step is smaller than what a double tells apart there, or the
//  range has no end, as with a zoom of 0, it goes on for ever. So the anchor
//  is moved by whole steps next to the range, which gives the same ticks,
//  and is 'nan' where there is no first tick: Qt shows none then. The anchor
//  the program gave is kept, for 'tickAnchor' and for the next range.
#include <QtGraphs/qgraphsglobal.h>
#if (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom)))
#include <QtGraphs/QtGraphs>
#include <QtGraphs/qvalueaxis.h>
#include <QtCore/qdebug.h>
#include <QtCore/qhash.h>
#include <QtCore/qnumeric.h>
#include <QtCore/qscopedvaluerollback.h>
#include <cmath>
#include <memory>

namespace {
struct CuteAnchor {
  qreal own = 0;  // what the program gave
  qreal put = 0;  // what Qt has instead, where 'isHeld'
  bool isHeld = false;
  bool isBusy = false;
  bool isTold = false;
};

QHash<const QObject *, std::shared_ptr<CuteAnchor>> &cuteAnchors() {
  static QHash<const QObject *, std::shared_ptr<CuteAnchor>> all;
  return all;
}

bool isSame(qreal one, qreal other) {
  return one == other || (qIsNaN(one) && qIsNaN(other));
}

//  What the first tick comes from.
struct CutePlace {
  qreal min, max, pan, zoom, interval;

  explicit CutePlace(const QValueAxis *axis)
      : min(axis->min()), max(axis->max()), pan(axis->pan()),
        zoom(axis->zoom()), interval(axis->tickInterval()) {}

  //  The step between two ticks, as AxisRenderer of Qt reckons it.
  qreal step() const {
    if (interval > 0)
      return interval;
    const qreal span = max - min;
    if (!(span > 0))
      return 0.0001;
    const qreal scale = std::pow(10.0, 1 - std::ceil(std::log10(span)));
    return qMax(0.0001, std::ceil(span * scale) / scale * 0.1);
  }

  //  The anchor Qt finds the first tick from at once, for one given.
  qreal near(qreal own) const {
    const qreal span = max - min;
    const qreal low = span / 2 + min + pan - span / zoom / 2;
    if (qIsNaN(own) || qIsNaN(low))
      return own;
    const qreal one = step();
    if (!qIsFinite(own) || !qIsFinite(low) || !qIsFinite(one)
        || low + one / 4 == low)
      return qQNaN();
    const qreal steps = (low - own) / one;
    return qAbs(steps) <= 1000 ? own : own + std::floor(steps) * one;
  }
};

//  Gives Qt an anchor in the place of the one of the program.
void cutePut(QValueAxis *axis, CuteAnchor *one, qreal anchor) {
  one->put = anchor;
  one->isHeld = !isSame(anchor, one->own);
  if (isSame(anchor, axis->tickAnchor()))
    return;
  const QScopedValueRollback<bool> busy(one->isBusy, true);
  axis->setTickAnchor(anchor);
}

//  Says so, once, where an axis shows no tick.
void cuteTell(const QValueAxis *axis, CuteAnchor *one) {
  const bool isNone =
      qIsNaN(one->put) && one->isHeld && axis->max() > axis->min();
  const bool isNew = isNone && !one->isTold;
  one->isTold = isNone;
  if (isNew)
    qWarning().noquote() << "A QValueAxis from" << axis->min() << "to"
        << axis->max() << "with a zoom of" << axis->zoom()
        << "has no first tick, and shows none";
}

void cuteLook(QValueAxis *axis, CuteAnchor *one) {
  if (one->isBusy)
    return;
  const qreal now = axis->tickAnchor();
  if (!one->isHeld || !isSame(now, one->put))
    one->own = now;
  const qreal near = CutePlace(axis).near(one->own);
  if (isSame(near, one->put) && isSame(near, now))
    return;
  cutePut(axis, one, near);
  cuteTell(axis, one);
}

std::shared_ptr<CuteAnchor> cuteAnchorOf(QValueAxis *axis) {
  auto &all = cuteAnchors();
  std::shared_ptr<CuteAnchor> one = all.value(axis);
  if (one)
    return one;
  one = std::make_shared<CuteAnchor>();
  one->own = one->put = axis->tickAnchor();
  all.insert(axis, one);
  CuteAnchor *const held = one.get();
  const auto look = [axis, held] { cuteLook(axis, held); };
  QObject::connect(axis, &QValueAxis::minChanged, axis, look);
  QObject::connect(axis, &QValueAxis::maxChanged, axis, look);
  QObject::connect(axis, &QValueAxis::panChanged, axis, look);
  QObject::connect(axis, &QValueAxis::zoomChanged, axis, look);
  QObject::connect(axis, &QValueAxis::tickAnchorChanged, axis, look);
  QObject::connect(axis, &QValueAxis::tickIntervalChanged, axis, look);
  QObject::connect(axis, &QObject::destroyed,
                   [axis, one] { cuteAnchors().remove(axis); });
  return one;
}

//  Makes a change to an axis. Qt lays the view out inside of it, before it
//  tells of the change: where the anchor is to be another one after it, there
//  is none in between.
template <typename Change>
void cuteChange(QValueAxis *axis, const CutePlace &after, Change change) {
  const auto one = cuteAnchorOf(axis);
  const qreal near = after.near(one->own);
  if (!isSame(near, axis->tickAnchor()))
    cutePut(axis, one.get(), qQNaN());
  {
    const QScopedValueRollback<bool> busy(one->isBusy, true);
    change();
  }
  cutePut(axis, one.get(), near);
  cuteTell(axis, one.get());
}
}  // namespace

//  Has the anchor of an axis looked at, now and whenever something changes.
void cuteLookAtAnchor(QValueAxis *axis) {
  cuteLook(axis, cuteAnchorOf(axis).get());
}

void cuteSetPan(QValueAxis *axis, qreal pan) {
  CutePlace after(axis);
  after.pan = pan;
  cuteChange(axis, after, [&] { axis->setPan(pan); });
}

void cuteSetZoom(QValueAxis *axis, qreal zoom) {
  CutePlace after(axis);
  after.zoom = zoom;
  cuteChange(axis, after, [&] { axis->setZoom(zoom); });
}

void cuteSetTickInterval(QValueAxis *axis, qreal interval) {
  CutePlace after(axis);
  after.interval = interval;
  cuteChange(axis, after, [&] { axis->setTickInterval(interval); });
}

void cuteSetTickAnchor(QValueAxis *axis, qreal anchor) {
  cuteAnchorOf(axis)->own = anchor;
  cuteChange(axis, CutePlace(axis), [] {});
}

//  The anchor Qt has just now, for the tests.
extern "C" Q_DECL_EXPORT
qreal ritual_cute_axis_anchor(const QValueAxis *axis) {
  return axis->tickAnchor();
}

//  The anchor the program gave.
qreal cuteOwnAnchor(const QValueAxis *axis) {
  const std::shared_ptr<CuteAnchor> one = cuteAnchors().value(axis);
  const qreal now = axis->tickAnchor();
  return one && one->isHeld && isSame(now, one->put) ? one->own : now;
}

#endif  // (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom)))
