//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphs/6.12.0/QtGraphs/private/qpieslice_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGraphs/qgraphsglobal.h>
#include <QtGraphs/private/qgraphsglobal_p.h>
#if (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_donut_pie))
#include <QtGraphs/private/qgraphsglobal_p.h>
#include <QtGraphs/QtGraphs>
#include <QtGraphs/qpieslice.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGraphs/private/qpieslice_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGraphs/qpieseries.h>
#include <QtQuick/private/qquicktext_p.h>
#include <QtGraphs/private/qpieslice_p.h>
#if QT_CONFIG(graphs_2d_high_quality_backend)
#include <QtQuickShapes/private/qquickshape_p.h>
#include <cstring>
#endif
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtgraphs/src/graphs2d/piechart/qpieslice.cpp, line 1317, as _ZN16QPieSlicePrivateD1Ev
inline QPieSlicePrivate::~QPieSlicePrivate() {}

//  from ../qtgraphs/src/graphs2d/piechart/qpieslice.cpp, line 1286, as _ZN16QPieSlicePrivateC1Ev
inline QPieSlicePrivate::QPieSlicePrivate()
    : m_isLabelVisible(false)
    , m_labelPosition(QPieSlice::LabelPosition::Outside)
    , m_labelArmLengthFactor(.15)
    , m_value(0.0)
    , m_percentage(0.0)
    , m_startAngle(0.0)
    , m_angleSpan(0.0)
    , m_hideLabel(false)
    , m_isExploded(false)
    , m_explodeDistanceFactor(.15)
    , m_labelDirty(false)
    , m_borderWidth(0.0)
    , m_labelItem(new QQuickText)
#if QT_CONFIG(graphs_2d_high_quality_backend)
    , m_shapePath(new QQuickShapePath)
    , m_labelShape(new QQuickShape)
    , m_labelPath(new QQuickShapePath)
#endif
{
    m_labelItem->setColor(Qt::transparent);
    m_labelItem->setVisible(m_isLabelVisible);
#if QT_CONFIG(graphs_2d_high_quality_backend)
    m_labelShape->setVisible(m_isLabelVisible);
    m_labelPath->setParent(m_labelShape);
    auto data = m_labelShape->data();
    data.append(&data, m_labelPath);
    m_labelPath->setFillColor(Qt::transparent);
#endif
}

//  from ../qtgraphs/src/graphs2d/piechart/qpieslice.cpp, line 1384, as _ZN16QPieSlicePrivate13setPercentageEd
inline void QPieSlicePrivate::setPercentage(qreal percentage)
{
    Q_Q(QPieSlice);
    if (QtPrivate::fuzzyCompare(m_percentage, percentage))
        return;
    m_percentage = percentage;
    emit q->percentageChanged();
}

//  from ../qtgraphs/src/graphs2d/piechart/qpieslice.cpp, line 1393, as _ZN16QPieSlicePrivate13setStartAngleEd
inline void QPieSlicePrivate::setStartAngle(qreal angle)
{
    Q_Q(QPieSlice);
    if (QtPrivate::fuzzyCompare(m_startAngle, angle))
        return;
    m_startAngle = angle;
    emit q->startAngleChanged();
}

//  from ../qtgraphs/src/graphs2d/piechart/qpieslice.cpp, line 1402, as _ZN16QPieSlicePrivate12setAngleSpanEd
inline void QPieSlicePrivate::setAngleSpan(qreal span)
{
    Q_Q(QPieSlice);
    if (QtPrivate::fuzzyCompare(m_angleSpan, span))
        return;

    m_angleSpan = span;
    emit q->angleSpanChanged();
}

//  from ../qtgraphs/src/graphs2d/piechart/qpieslice.cpp, line 1319, as _ZN16QPieSlicePrivate10updateDataEb
inline void QPieSlicePrivate::updateData(bool clearHidden)
{
    Q_Q(QPieSlice);
    // calculate sum of all slices
    qreal sum = 0;
    for (QPieSlice *s : std::as_const(m_subSlices))
        sum += s->value();

    Q_ASSERT(sum >= 0.0);

    if (!qFuzzyCompare(m_sum + 1, sum + 1)) {
        m_sum = sum;
        emit q->subSlicesSumChanged(m_sum);
    }
    // nothing to show..
    if (qFuzzyIsNull(m_sum))
        return;
    // update slice attributes
    for (QPieSlice *s : std::as_const(m_subSlices)) {
        QPieSlicePrivate *d = s->d_func();
        d->setPercentage(s->value() / m_sum);
        d->setAngleSpan(m_angleSpan * d->m_percentage);
    }
    if (!m_series)
        return;
    auto hideMode = m_series->angleSpanLabelVisibility();
    bool hideNextSmallSlice = false;
    for (QPieSlice *s : std::as_const(m_subSlices)) {
        QPieSlicePrivate *d = s->d_func();
        // Reset hidden status
        if (clearHidden) {
            d->m_hideLabel = false;
            d->setLabelVisible(true);
        }
        // Check if current slice is small, and if the previous slice was also small
        // Hide the label on this one if the mode matches
        if (d->m_angleSpan < m_series->angleSpanVisibleLimit()
            && ((!hideNextSmallSlice && hideMode == QPieSeries::LabelVisibility::Even)
                || (hideNextSmallSlice
                    && (hideMode == QPieSeries::LabelVisibility::Odd
                        || hideMode == QPieSeries::LabelVisibility::First))
                || hideMode == QPieSeries::LabelVisibility::None)) {
            d->setLabelVisible(false, true);
        }
        if (hideMode == QPieSeries::LabelVisibility::First) {
            // Hide every other small slice label after the first shown one
            hideNextSmallSlice = d->m_angleSpan < m_series->angleSpanVisibleLimit();
        } else {
            // Hide only every other odd/even small slice label
            hideNextSmallSlice = (!hideNextSmallSlice && d->m_angleSpan < m_series->angleSpanVisibleLimit());
        }
    }
    emit m_series->update();
}

//  from ../qtgraphs/src/graphs2d/piechart/qpieslice.cpp, line 1374, as _ZN16QPieSlicePrivate12updateSeriesEP10QPieSeries
inline void QPieSlicePrivate::updateSeries(QPieSeries *series)
{
    m_series = series;

    for (QPieSlice *s : std::as_const(m_subSlices)) {
        QPieSlicePrivate *d = s->d_func();
        d->updateSeries(series);
    }
}

//  from ../qtgraphs/src/graphs2d/piechart/qpieslice.cpp, line 1277, as _ZN16QPieSlicePrivate17handleSliceChangeEv
inline void QPieSlicePrivate::handleSliceChange()
{
    Q_Q(QPieSlice);

    QPieSlice *pSlice = qobject_cast<QPieSlice *>(q->sender());
    Q_ASSERT(m_subSlices.contains(pSlice));
    updateData();
}

//  from ../qtgraphs/src/graphs2d/piechart/qpieslice.cpp, line 1412, as _ZN16QPieSlicePrivate15setLabelVisibleEbb
inline void QPieSlicePrivate::setLabelVisible(bool visible, bool forceHidden)
{
    if (m_hideLabel)
        return;

    m_hideLabel = forceHidden;
    m_isLabelVisible = (visible && !m_hideLabel);
    m_labelItem->setVisible(m_isLabelVisible);
#if QT_CONFIG(graphs_2d_high_quality_backend)
    if (m_labelPosition == QPieSlice::LabelPosition::Outside)
        m_labelShape->setVisible(m_isLabelVisible);
#endif
}

//  from ../qtgraphs/src/graphs2d/piechart/qpieslice.cpp, line 1426, as _ZN16QPieSlicePrivate16setLabelPositionEN9QPieSlice13LabelPositionE
inline void QPieSlicePrivate::setLabelPosition(QPieSlice::LabelPosition position)
{
    m_labelPosition = position;

    if (position == QPieSlice::LabelPosition::Outside) {
#if QT_CONFIG(graphs_2d_high_quality_backend)
        m_labelShape->setVisible(m_isLabelVisible);
#endif
        m_isLabelPathVisible = m_isLabelVisible;
        qreal radian = qDegreesToRadians(m_startAngle + (m_angleSpan * .5));
        QQuickText *labelItem = m_labelItem;
        qreal height = labelItem->height();
        qreal labelWidth = radian > M_PI ? -labelItem->width() : labelItem->width();
        if (labelWidth > 0)
            labelItem->setX(m_labelArm.x());
        else
            labelItem->setX(m_labelArm.x() + labelWidth);
        labelItem->setY(m_labelArm.y() - height);
        labelItem->setRotation(0);
    } else {
#if QT_CONFIG(graphs_2d_high_quality_backend)
        m_labelShape->setVisible(false);
#endif
        m_isLabelPathVisible = false;
        qreal centerX = (m_largeArc.x() + m_centerLine.x()) / 2.0;
        qreal centerY = (m_largeArc.y() + m_centerLine.y()) / 2.0;
        QQuickText *labelItem = m_labelItem;
        centerX -= labelItem->width() * .5;
        centerY -= labelItem->height() * .5;
        labelItem->setPosition(QPointF(centerX, centerY));

        if (position == QPieSlice::LabelPosition::InsideHorizontal) {
            labelItem->setRotation(0);
        } else if (position == QPieSlice::LabelPosition::InsideTangential) {
            labelItem->setRotation(m_startAngle + (m_angleSpan * .5));
        } else if (position == QPieSlice::LabelPosition::InsideNormal) {
            qreal angle = m_startAngle + (m_angleSpan * .5);
            if (angle > 180)
                angle += 90;
            else
                angle -= 90;
            labelItem->setRotation(angle);
        }
    }
}
//  -----------------------------------------------------------------------

//  A QPieSlicePrivate that Python can take functions over in. Every QPieSlicePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQPieSlicePrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQPieSlicePrivate : public QPieSlicePrivate {
public:
  using QPieSlicePrivate::QPieSlicePrivate;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQPieSlicePrivateCall0 cuteCall = reinterpret_cast<CuteQPieSlicePrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QPieSlicePrivate *QPieSlicePrivate::get(QPieSlice *item)
extern "C" Q_DECL_EXPORT
QPieSlicePrivate *ritual_ZN16QPieSlicePrivate3getEP9QPieSlice(
    QPieSlice *item) {
  return QPieSlicePrivate::get(item);
}

//  const QPieSlicePrivate *QPieSlicePrivate::get(const QPieSlice *item)
extern "C" Q_DECL_EXPORT
const QPieSlicePrivate *ritual_ZN16QPieSlicePrivate3getEPK9QPieSlice(
    const QPieSlice *item) {
  return QPieSlicePrivate::get(item);
}

//  QPieSlicePrivate::QPieSlicePrivate()
extern "C" Q_DECL_EXPORT
QPieSlicePrivate *ritual_ZN16QPieSlicePrivateC1Ev() {
  return new CuteQPieSlicePrivate();
}

//  QPieSlicePrivate::~QPieSlicePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QPieSlicePrivateD1Ev(QPieSlicePrivate *self) {
  delete self;
}

//  void QPieSlicePrivate::setPercentage(qreal percentage)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QPieSlicePrivate13setPercentageEd(
    QPieSlicePrivate *self,
    qreal percentage) {
  self->setPercentage(percentage);
}

//  void QPieSlicePrivate::setStartAngle(qreal angle)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QPieSlicePrivate13setStartAngleEd(
    QPieSlicePrivate *self,
    qreal angle) {
  self->setStartAngle(angle);
}

//  void QPieSlicePrivate::setAngleSpan(qreal span)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QPieSlicePrivate12setAngleSpanEd(
    QPieSlicePrivate *self,
    qreal span) {
  self->setAngleSpan(span);
}

//  void QPieSlicePrivate::updateData(bool clearHidden)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QPieSlicePrivate10updateDataEb(
    QPieSlicePrivate *self,
    bool clearHidden) {
  self->updateData(clearHidden);
}

//  void QPieSlicePrivate::updateSeries(QPieSeries *series)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QPieSlicePrivate12updateSeriesEP10QPieSeries(
    QPieSlicePrivate *self,
    QPieSeries *series) {
  self->updateSeries(series);
}

//  void QPieSlicePrivate::handleSliceChange()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QPieSlicePrivate17handleSliceChangeEv(
    QPieSlicePrivate *self) {
  self->handleSliceChange();
}

//  void QPieSlicePrivate::setLabelVisible(bool visible, bool forceHidden)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QPieSlicePrivate15setLabelVisibleEbb(
    QPieSlicePrivate *self,
    bool visible,
    bool forceHidden) {
  self->setLabelVisible(visible, forceHidden);
}

//  void QPieSlicePrivate::setLabelPosition(QPieSlice::LabelPosition
//      position)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QPieSlicePrivate16setLabelPositionEN9QPieSlice13LabelPositionE(
    QPieSlicePrivate *self,
    QPieSlice::LabelPosition position) {
  self->setLabelPosition(position);
}

//  QPieSlice *QPieSlicePrivate::q_func()
extern "C" Q_DECL_EXPORT
QPieSlice *ritual_ZN16QPieSlicePrivate6q_funcEv(QPieSlicePrivate *self) {
  return self->q_func();
}

//  const QPieSlice *QPieSlicePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QPieSlice *ritual_ZNK16QPieSlicePrivate6q_funcEv(
    const QPieSlicePrivate *self) {
  return self->q_func();
}

#endif  // (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_donut_pie))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_donut_pie))
#include <QtCore/qstring.h>
#include <QtGui/qcolor.h>
#include <QtGui/qfont.h>
#include <QtGui/qpainterpath.h>
#include <QtCore/qpoint.h>
#include <QtCore/qlist.h>

//  reads the data member QString QPieSlicePrivate::m_labelText
extern "C" Q_DECL_EXPORT
QString *ritual_get_16QPieSlicePrivate11m_labelText(QPieSlicePrivate *self) {
  return new QString(self->m_labelText);
}

//  writes the data member QString QPieSlicePrivate::m_labelText
extern "C" Q_DECL_EXPORT
void ritual_set_16QPieSlicePrivate11m_labelText(
    QPieSlicePrivate *self,
    const QString *value) {
  self->m_labelText = *value;
}

//  reads the data member bool QPieSlicePrivate::m_isLabelVisible
extern "C" Q_DECL_EXPORT
bool ritual_get_16QPieSlicePrivate16m_isLabelVisible(
    QPieSlicePrivate *self) {
  return self->m_isLabelVisible;
}

//  writes the data member bool QPieSlicePrivate::m_isLabelVisible
extern "C" Q_DECL_EXPORT
void ritual_set_16QPieSlicePrivate16m_isLabelVisible(
    QPieSlicePrivate *self,
    bool value) {
  self->m_isLabelVisible = value;
}

//  reads the data member QPieSlice::LabelPosition
//      QPieSlicePrivate::m_labelPosition
extern "C" Q_DECL_EXPORT
QPieSlice::LabelPosition ritual_get_16QPieSlicePrivate15m_labelPosition(
    QPieSlicePrivate *self) {
  return self->m_labelPosition;
}

//  writes the data member QPieSlice::LabelPosition
//      QPieSlicePrivate::m_labelPosition
extern "C" Q_DECL_EXPORT
void ritual_set_16QPieSlicePrivate15m_labelPosition(
    QPieSlicePrivate *self,
    QPieSlice::LabelPosition value) {
  self->m_labelPosition = value;
}

//  reads the data member QColor QPieSlicePrivate::m_color
extern "C" Q_DECL_EXPORT
QColor *ritual_get_16QPieSlicePrivate7m_color(QPieSlicePrivate *self) {
  return &self->m_color;
}

//  writes the data member QColor QPieSlicePrivate::m_color
extern "C" Q_DECL_EXPORT
void ritual_set_16QPieSlicePrivate7m_color(
    QPieSlicePrivate *self,
    const QColor *value) {
  self->m_color = *value;
}

//  reads the data member QColor QPieSlicePrivate::m_labelColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_16QPieSlicePrivate12m_labelColor(QPieSlicePrivate *self) {
  return &self->m_labelColor;
}

//  writes the data member QColor QPieSlicePrivate::m_labelColor
extern "C" Q_DECL_EXPORT
void ritual_set_16QPieSlicePrivate12m_labelColor(
    QPieSlicePrivate *self,
    const QColor *value) {
  self->m_labelColor = *value;
}

//  reads the data member QFont QPieSlicePrivate::m_labelFont
extern "C" Q_DECL_EXPORT
QFont *ritual_get_16QPieSlicePrivate11m_labelFont(QPieSlicePrivate *self) {
  return &self->m_labelFont;
}

//  writes the data member QFont QPieSlicePrivate::m_labelFont
extern "C" Q_DECL_EXPORT
void ritual_set_16QPieSlicePrivate11m_labelFont(
    QPieSlicePrivate *self,
    const QFont *value) {
  self->m_labelFont = *value;
}

//  reads the data member qreal QPieSlicePrivate::m_labelArmLengthFactor
extern "C" Q_DECL_EXPORT
qreal ritual_get_16QPieSlicePrivate22m_labelArmLengthFactor(
    QPieSlicePrivate *self) {
  return self->m_labelArmLengthFactor;
}

//  writes the data member qreal QPieSlicePrivate::m_labelArmLengthFactor
extern "C" Q_DECL_EXPORT
void ritual_set_16QPieSlicePrivate22m_labelArmLengthFactor(
    QPieSlicePrivate *self,
    qreal value) {
  self->m_labelArmLengthFactor = value;
}

//  reads the data member qreal QPieSlicePrivate::m_value
extern "C" Q_DECL_EXPORT
qreal ritual_get_16QPieSlicePrivate7m_value(QPieSlicePrivate *self) {
  return self->m_value;
}

//  writes the data member qreal QPieSlicePrivate::m_value
extern "C" Q_DECL_EXPORT
void ritual_set_16QPieSlicePrivate7m_value(
    QPieSlicePrivate *self,
    qreal value) {
  self->m_value = value;
}

//  reads the data member qreal QPieSlicePrivate::m_percentage
extern "C" Q_DECL_EXPORT
qreal ritual_get_16QPieSlicePrivate12m_percentage(QPieSlicePrivate *self) {
  return self->m_percentage;
}

//  writes the data member qreal QPieSlicePrivate::m_percentage
extern "C" Q_DECL_EXPORT
void ritual_set_16QPieSlicePrivate12m_percentage(
    QPieSlicePrivate *self,
    qreal value) {
  self->m_percentage = value;
}

//  reads the data member qreal QPieSlicePrivate::m_startAngle
extern "C" Q_DECL_EXPORT
qreal ritual_get_16QPieSlicePrivate12m_startAngle(QPieSlicePrivate *self) {
  return self->m_startAngle;
}

//  writes the data member qreal QPieSlicePrivate::m_startAngle
extern "C" Q_DECL_EXPORT
void ritual_set_16QPieSlicePrivate12m_startAngle(
    QPieSlicePrivate *self,
    qreal value) {
  self->m_startAngle = value;
}

//  reads the data member qreal QPieSlicePrivate::m_angleSpan
extern "C" Q_DECL_EXPORT
qreal ritual_get_16QPieSlicePrivate11m_angleSpan(QPieSlicePrivate *self) {
  return self->m_angleSpan;
}

//  writes the data member qreal QPieSlicePrivate::m_angleSpan
extern "C" Q_DECL_EXPORT
void ritual_set_16QPieSlicePrivate11m_angleSpan(
    QPieSlicePrivate *self,
    qreal value) {
  self->m_angleSpan = value;
}

//  reads the data member bool QPieSlicePrivate::m_hideLabel
extern "C" Q_DECL_EXPORT
bool ritual_get_16QPieSlicePrivate11m_hideLabel(QPieSlicePrivate *self) {
  return self->m_hideLabel;
}

//  writes the data member bool QPieSlicePrivate::m_hideLabel
extern "C" Q_DECL_EXPORT
void ritual_set_16QPieSlicePrivate11m_hideLabel(
    QPieSlicePrivate *self,
    bool value) {
  self->m_hideLabel = value;
}

//  reads the data member bool QPieSlicePrivate::m_isExploded
extern "C" Q_DECL_EXPORT
bool ritual_get_16QPieSlicePrivate12m_isExploded(QPieSlicePrivate *self) {
  return self->m_isExploded;
}

//  writes the data member bool QPieSlicePrivate::m_isExploded
extern "C" Q_DECL_EXPORT
void ritual_set_16QPieSlicePrivate12m_isExploded(
    QPieSlicePrivate *self,
    bool value) {
  self->m_isExploded = value;
}

//  reads the data member qreal QPieSlicePrivate::m_explodeDistanceFactor
extern "C" Q_DECL_EXPORT
qreal ritual_get_16QPieSlicePrivate23m_explodeDistanceFactor(
    QPieSlicePrivate *self) {
  return self->m_explodeDistanceFactor;
}

//  writes the data member qreal QPieSlicePrivate::m_explodeDistanceFactor
extern "C" Q_DECL_EXPORT
void ritual_set_16QPieSlicePrivate23m_explodeDistanceFactor(
    QPieSlicePrivate *self,
    qreal value) {
  self->m_explodeDistanceFactor = value;
}

//  reads the data member bool QPieSlicePrivate::m_labelDirty
extern "C" Q_DECL_EXPORT
bool ritual_get_16QPieSlicePrivate12m_labelDirty(QPieSlicePrivate *self) {
  return self->m_labelDirty;
}

//  writes the data member bool QPieSlicePrivate::m_labelDirty
extern "C" Q_DECL_EXPORT
void ritual_set_16QPieSlicePrivate12m_labelDirty(
    QPieSlicePrivate *self,
    bool value) {
  self->m_labelDirty = value;
}

//  reads the data member QColor QPieSlicePrivate::m_borderColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_16QPieSlicePrivate13m_borderColor(
    QPieSlicePrivate *self) {
  return &self->m_borderColor;
}

//  writes the data member QColor QPieSlicePrivate::m_borderColor
extern "C" Q_DECL_EXPORT
void ritual_set_16QPieSlicePrivate13m_borderColor(
    QPieSlicePrivate *self,
    const QColor *value) {
  self->m_borderColor = *value;
}

//  reads the data member qreal QPieSlicePrivate::m_borderWidth
extern "C" Q_DECL_EXPORT
qreal ritual_get_16QPieSlicePrivate13m_borderWidth(QPieSlicePrivate *self) {
  return self->m_borderWidth;
}

//  writes the data member qreal QPieSlicePrivate::m_borderWidth
extern "C" Q_DECL_EXPORT
void ritual_set_16QPieSlicePrivate13m_borderWidth(
    QPieSlicePrivate *self,
    qreal value) {
  self->m_borderWidth = value;
}

//  reads the data member QPainterPath QPieSlicePrivate::m_shapePainterPath
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_get_16QPieSlicePrivate18m_shapePainterPath(
    QPieSlicePrivate *self) {
  return &self->m_shapePainterPath;
}

//  writes the data member QPainterPath QPieSlicePrivate::m_shapePainterPath
extern "C" Q_DECL_EXPORT
void ritual_set_16QPieSlicePrivate18m_shapePainterPath(
    QPieSlicePrivate *self,
    const QPainterPath *value) {
  self->m_shapePainterPath = *value;
}

//  reads the data member QPainterPath QPieSlicePrivate::m_labelPainterPath
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_get_16QPieSlicePrivate18m_labelPainterPath(
    QPieSlicePrivate *self) {
  return &self->m_labelPainterPath;
}

//  writes the data member QPainterPath QPieSlicePrivate::m_labelPainterPath
extern "C" Q_DECL_EXPORT
void ritual_set_16QPieSlicePrivate18m_labelPainterPath(
    QPieSlicePrivate *self,
    const QPainterPath *value) {
  self->m_labelPainterPath = *value;
}

//  reads the data member bool QPieSlicePrivate::m_isLabelPathVisible
extern "C" Q_DECL_EXPORT
bool ritual_get_16QPieSlicePrivate20m_isLabelPathVisible(
    QPieSlicePrivate *self) {
  return self->m_isLabelPathVisible;
}

//  writes the data member bool QPieSlicePrivate::m_isLabelPathVisible
extern "C" Q_DECL_EXPORT
void ritual_set_16QPieSlicePrivate20m_isLabelPathVisible(
    QPieSlicePrivate *self,
    bool value) {
  self->m_isLabelPathVisible = value;
}

//  reads the data member QQuickText * QPieSlicePrivate::m_labelItem
extern "C" Q_DECL_EXPORT
QQuickText *ritual_get_16QPieSlicePrivate11m_labelItem(
    QPieSlicePrivate *self) {
  return self->m_labelItem;
}

//  writes the data member QQuickText * QPieSlicePrivate::m_labelItem
extern "C" Q_DECL_EXPORT
void ritual_set_16QPieSlicePrivate11m_labelItem(
    QPieSlicePrivate *self,
    QQuickText *value) {
  self->m_labelItem = value;
}

//  reads the data member QQuickShapePath * QPieSlicePrivate::m_shapePath
extern "C" Q_DECL_EXPORT
QQuickShapePath *ritual_get_16QPieSlicePrivate11m_shapePath(
    QPieSlicePrivate *self) {
  return self->m_shapePath;
}

//  writes the data member QQuickShapePath * QPieSlicePrivate::m_shapePath
extern "C" Q_DECL_EXPORT
void ritual_set_16QPieSlicePrivate11m_shapePath(
    QPieSlicePrivate *self,
    QQuickShapePath *value) {
  self->m_shapePath = value;
}

//  reads the data member QQuickShape * QPieSlicePrivate::m_labelShape
extern "C" Q_DECL_EXPORT
QQuickShape *ritual_get_16QPieSlicePrivate12m_labelShape(
    QPieSlicePrivate *self) {
  return self->m_labelShape;
}

//  writes the data member QQuickShape * QPieSlicePrivate::m_labelShape
extern "C" Q_DECL_EXPORT
void ritual_set_16QPieSlicePrivate12m_labelShape(
    QPieSlicePrivate *self,
    QQuickShape *value) {
  self->m_labelShape = value;
}

//  reads the data member QQuickShapePath * QPieSlicePrivate::m_labelPath
extern "C" Q_DECL_EXPORT
QQuickShapePath *ritual_get_16QPieSlicePrivate11m_labelPath(
    QPieSlicePrivate *self) {
  return self->m_labelPath;
}

//  writes the data member QQuickShapePath * QPieSlicePrivate::m_labelPath
extern "C" Q_DECL_EXPORT
void ritual_set_16QPieSlicePrivate11m_labelPath(
    QPieSlicePrivate *self,
    QQuickShapePath *value) {
  self->m_labelPath = value;
}

//  reads the data member QPointF QPieSlicePrivate::m_largeArc
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_16QPieSlicePrivate10m_largeArc(QPieSlicePrivate *self) {
  return &self->m_largeArc;
}

//  writes the data member QPointF QPieSlicePrivate::m_largeArc
extern "C" Q_DECL_EXPORT
void ritual_set_16QPieSlicePrivate10m_largeArc(
    QPieSlicePrivate *self,
    const QPointF *value) {
  self->m_largeArc = *value;
}

//  reads the data member QPointF QPieSlicePrivate::m_centerLine
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_16QPieSlicePrivate12m_centerLine(
    QPieSlicePrivate *self) {
  return &self->m_centerLine;
}

//  writes the data member QPointF QPieSlicePrivate::m_centerLine
extern "C" Q_DECL_EXPORT
void ritual_set_16QPieSlicePrivate12m_centerLine(
    QPieSlicePrivate *self,
    const QPointF *value) {
  self->m_centerLine = *value;
}

//  reads the data member QPointF QPieSlicePrivate::m_labelArm
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_16QPieSlicePrivate10m_labelArm(QPieSlicePrivate *self) {
  return &self->m_labelArm;
}

//  writes the data member QPointF QPieSlicePrivate::m_labelArm
extern "C" Q_DECL_EXPORT
void ritual_set_16QPieSlicePrivate10m_labelArm(
    QPieSlicePrivate *self,
    const QPointF *value) {
  self->m_labelArm = *value;
}

//  reads the data member QPieSeries * QPieSlicePrivate::m_series
extern "C" Q_DECL_EXPORT
QPieSeries *ritual_get_16QPieSlicePrivate8m_series(QPieSlicePrivate *self) {
  return self->m_series;
}

//  writes the data member QPieSeries * QPieSlicePrivate::m_series
extern "C" Q_DECL_EXPORT
void ritual_set_16QPieSlicePrivate8m_series(
    QPieSlicePrivate *self,
    QPieSeries *value) {
  self->m_series = value;
}

//  reads the data member qreal QPieSlicePrivate::m_sum
extern "C" Q_DECL_EXPORT
qreal ritual_get_16QPieSlicePrivate5m_sum(QPieSlicePrivate *self) {
  return self->m_sum;
}

//  writes the data member qreal QPieSlicePrivate::m_sum
extern "C" Q_DECL_EXPORT
void ritual_set_16QPieSlicePrivate5m_sum(
    QPieSlicePrivate *self,
    qreal value) {
  self->m_sum = value;
}

//  reads the data member QList<QPieSlice *> QPieSlicePrivate::m_subSlices
extern "C" Q_DECL_EXPORT
QList<QPieSlice *> *ritual_get_16QPieSlicePrivate11m_subSlices(
    QPieSlicePrivate *self) {
  return &self->m_subSlices;
}

//  writes the data member QList<QPieSlice *> QPieSlicePrivate::m_subSlices
extern "C" Q_DECL_EXPORT
void ritual_set_16QPieSlicePrivate11m_subSlices(
    QPieSlicePrivate *self,
    const QList<QPieSlice *> *value) {
  self->m_subSlices = *value;
}

//  reads the data member qreal QPieSlicePrivate::m_subSlicesRatio
extern "C" Q_DECL_EXPORT
qreal ritual_get_16QPieSlicePrivate16m_subSlicesRatio(
    QPieSlicePrivate *self) {
  return self->m_subSlicesRatio;
}

//  writes the data member qreal QPieSlicePrivate::m_subSlicesRatio
extern "C" Q_DECL_EXPORT
void ritual_set_16QPieSlicePrivate16m_subSlicesRatio(
    QPieSlicePrivate *self,
    qreal value) {
  self->m_subSlicesRatio = value;
}

#endif  // (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_donut_pie))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_donut_pie))

//  a Python function taken by a CuteQPieSlicePrivate, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QPieSlicePrivate(
    QPieSlicePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQPieSlicePrivate *>(self)->take(key, call);
}

//  the QMetaType of QPieSlicePrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPieSlicePrivate() {
  return new QMetaType(QMetaType::fromType<QPieSlicePrivate>());
}

#endif  // (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_donut_pie))
