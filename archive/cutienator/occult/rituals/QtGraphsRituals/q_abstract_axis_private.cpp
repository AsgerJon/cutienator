//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphs/6.12.0/QtGraphs/private/qabstractaxis_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGraphs/qgraphsglobal.h>
#include <QtGraphs/private/qgraphsglobal_p.h>
#if (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom)))
#include <QtGraphs/private/qgraphsglobal_p.h>
#include <QtGraphs/QtGraphs>
#include <QtGraphs/qabstractaxis.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGraphs/private/qabstractaxis_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qvariant.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGraphs/QAbstractAxis>
#include <QtGraphs/private/qabstractaxis_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtgraphs/src/graphs2d/axis/qabstractaxis.cpp, line 699, as _ZN20QAbstractAxisPrivateD1Ev
inline QAbstractAxisPrivate::~QAbstractAxisPrivate()
{
    Q_Q(QAbstractAxis);
    if (m_graph)
        m_graph->removeAxis(q, true);
}

//  from ../qtgraphs/src/graphs2d/axis/qabstractaxis.cpp, line 310, as _Z8lcAxis2Dv
inline const QLoggingCategory &lcAxis2D()
{
    static const QLoggingCategory category("qt.graphs2d.axis.properties");
    return category;
}

//  from ../qtgraphs/src/graphs2d/axis/qabstractaxis.cpp, line 697, as _ZN20QAbstractAxisPrivateC1Ev
inline QAbstractAxisPrivate::QAbstractAxisPrivate() {}

//  from ../qtgraphs/src/graphs2d/axis/qabstractaxis.cpp, line 706, as _ZN20QAbstractAxisPrivate8setGraphEP11QGraphsView
inline void QAbstractAxisPrivate::setGraph(QGraphsView *graph)
{
    if (m_graph && graph && m_graph != graph)
        qCWarning(lcAxis2D, "%p axis already associated with %p", this, m_graph);

    m_graph = graph;
}

//  from ../qtgraphs/src/graphs2d/axis/qabstractaxis.cpp, line 714, as _ZN20QAbstractAxisPrivate18handleRangeChangedEdd
inline void QAbstractAxisPrivate::handleRangeChanged(qreal min, qreal max)
{
    setRange(min,max);
}
//  -----------------------------------------------------------------------

//  A QAbstractAxisPrivate that Python can take functions over in. Every QAbstractAxisPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQAbstractAxisPrivateCall0)(const void *, const QVariant *, int *);
typedef void (*CuteQAbstractAxisPrivateCall1)(const void *, const QVariant *, int *);
typedef void (*CuteQAbstractAxisPrivateCall2)(const void *, const QVariant *, const QVariant *, int *);
typedef void (*CuteQAbstractAxisPrivateCall3)(const void *, qreal, qreal, int *);
typedef qreal (*CuteQAbstractAxisPrivateCall4)(const void *, int *);
typedef qreal (*CuteQAbstractAxisPrivateCall5)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQAbstractAxisPrivateCall6)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQAbstractAxisPrivate : public QAbstractAxisPrivate {
public:
  using QAbstractAxisPrivate::QAbstractAxisPrivate;
  void *taken[7] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN20QAbstractAxisPrivate6setMinERK8QVariant")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractAxisPrivate6setMaxERK8QVariant")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractAxisPrivate8setRangeERK8QVariantS2_")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractAxisPrivate8setRangeEdd")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractAxisPrivate3minEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QAbstractAxisPrivate3maxEv")) {
      taken[5] = call;
      return true;
    }
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

  //  void QAbstractAxisPrivate::setMin(const QVariant &min)
  void setMin(const QVariant &min) override {
    if (taken[0]) {
      int handled = 0;
      CuteQAbstractAxisPrivateCall0 call = reinterpret_cast<CuteQAbstractAxisPrivateCall0>(taken[0]);
      call(this, &min, &handled);
      if (handled) return;
    }
  }

  //  void QAbstractAxisPrivate::setMax(const QVariant &max)
  void setMax(const QVariant &max) override {
    if (taken[1]) {
      int handled = 0;
      CuteQAbstractAxisPrivateCall1 call = reinterpret_cast<CuteQAbstractAxisPrivateCall1>(taken[1]);
      call(this, &max, &handled);
      if (handled) return;
    }
  }

  //  void QAbstractAxisPrivate::setRange(const QVariant &min, const
  //      QVariant &max)
  void setRange(const QVariant &min, const QVariant &max) override {
    if (taken[2]) {
      int handled = 0;
      CuteQAbstractAxisPrivateCall2 call = reinterpret_cast<CuteQAbstractAxisPrivateCall2>(taken[2]);
      call(this, &min, &max, &handled);
      if (handled) return;
    }
  }

  //  void QAbstractAxisPrivate::setRange(qreal min, qreal max)
  void setRange(qreal min, qreal max) override {
    if (taken[3]) {
      int handled = 0;
      CuteQAbstractAxisPrivateCall3 call = reinterpret_cast<CuteQAbstractAxisPrivateCall3>(taken[3]);
      call(this, min, max, &handled);
      if (handled) return;
    }
  }

  //  qreal QAbstractAxisPrivate::min()
  qreal min() override {
    if (taken[4]) {
      int handled = 0;
      CuteQAbstractAxisPrivateCall4 call = reinterpret_cast<CuteQAbstractAxisPrivateCall4>(taken[4]);
      qreal given = call(this, &handled);
      if (handled) return given;
    }
    return qreal();
  }

  //  qreal QAbstractAxisPrivate::max()
  qreal max() override {
    if (taken[5]) {
      int handled = 0;
      CuteQAbstractAxisPrivateCall5 call = reinterpret_cast<CuteQAbstractAxisPrivateCall5>(taken[5]);
      qreal given = call(this, &handled);
      if (handled) return given;
    }
    return qreal();
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[6]) {
      int handled = 0;
      CuteQAbstractAxisPrivateCall6 call = reinterpret_cast<CuteQAbstractAxisPrivateCall6>(taken[6]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QAbstractAxisPrivate::QAbstractAxisPrivate()
extern "C" Q_DECL_EXPORT
QAbstractAxisPrivate *ritual_ZN20QAbstractAxisPrivateC1Ev() {
  return new CuteQAbstractAxisPrivate();
}

//  QAbstractAxisPrivate::~QAbstractAxisPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QAbstractAxisPrivateD1Ev(QAbstractAxisPrivate *self) {
  delete self;
}

//  void QAbstractAxisPrivate::setGraph(QGraphsView *graph)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QAbstractAxisPrivate8setGraphEP11QGraphsView(
    QAbstractAxisPrivate *self,
    QGraphsView *graph) {
  self->setGraph(graph);
}

//  void QAbstractAxisPrivate::setMin(const QVariant &min)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QAbstractAxisPrivate6setMinERK8QVariant(
    QAbstractAxisPrivate *self,
    const QVariant *min) {
  self->setMin(*min);
}

//  void QAbstractAxisPrivate::setMax(const QVariant &max)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QAbstractAxisPrivate6setMaxERK8QVariant(
    QAbstractAxisPrivate *self,
    const QVariant *max) {
  self->setMax(*max);
}

//  void QAbstractAxisPrivate::setRange(const QVariant &min, const QVariant
//      &max)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QAbstractAxisPrivate8setRangeERK8QVariantS2_(
    QAbstractAxisPrivate *self,
    const QVariant *min,
    const QVariant *max) {
  self->setRange(*min, *max);
}

//  void QAbstractAxisPrivate::setRange(qreal min, qreal max)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QAbstractAxisPrivate8setRangeEdd(
    QAbstractAxisPrivate *self,
    qreal min,
    qreal max) {
  self->setRange(min, max);
}

//  qreal QAbstractAxisPrivate::min()
extern "C" Q_DECL_EXPORT
qreal ritual_ZN20QAbstractAxisPrivate3minEv(QAbstractAxisPrivate *self) {
  return self->min();
}

//  qreal QAbstractAxisPrivate::max()
extern "C" Q_DECL_EXPORT
qreal ritual_ZN20QAbstractAxisPrivate3maxEv(QAbstractAxisPrivate *self) {
  return self->max();
}

//  void QAbstractAxisPrivate::handleRangeChanged(qreal min, qreal max)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QAbstractAxisPrivate18handleRangeChangedEdd(
    QAbstractAxisPrivate *self,
    qreal min,
    qreal max) {
  self->handleRangeChanged(min, max);
}

//  QAbstractAxis *QAbstractAxisPrivate::q_func()
extern "C" Q_DECL_EXPORT
QAbstractAxis *ritual_ZN20QAbstractAxisPrivate6q_funcEv(
    QAbstractAxisPrivate *self) {
  return self->q_func();
}

//  const QAbstractAxis *QAbstractAxisPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QAbstractAxis *ritual_ZNK20QAbstractAxisPrivate6q_funcEv(
    const QAbstractAxisPrivate *self) {
  return self->q_func();
}

//  a Python function taken by a CuteQAbstractAxisPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAbstractAxisPrivate(
    QAbstractAxisPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAbstractAxisPrivate *>(self)->take(key, call);
}

#endif  // (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom)))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom)))
#include <QtGui/qcolor.h>
#include <QtGui/qfont.h>
#include <QtCore/qstring.h>

//  reads the data member QGraphsView * QAbstractAxisPrivate::m_graph
extern "C" Q_DECL_EXPORT
QGraphsView *ritual_get_20QAbstractAxisPrivate7m_graph(
    QAbstractAxisPrivate *self) {
  return self->m_graph;
}

//  writes the data member QGraphsView * QAbstractAxisPrivate::m_graph
extern "C" Q_DECL_EXPORT
void ritual_set_20QAbstractAxisPrivate7m_graph(
    QAbstractAxisPrivate *self,
    QGraphsView *value) {
  self->m_graph = value;
}

//  reads the data member bool QAbstractAxisPrivate::m_visible
extern "C" Q_DECL_EXPORT
bool ritual_get_20QAbstractAxisPrivate9m_visible(
    QAbstractAxisPrivate *self) {
  return self->m_visible;
}

//  writes the data member bool QAbstractAxisPrivate::m_visible
extern "C" Q_DECL_EXPORT
void ritual_set_20QAbstractAxisPrivate9m_visible(
    QAbstractAxisPrivate *self,
    bool value) {
  self->m_visible = value;
}

//  reads the data member bool QAbstractAxisPrivate::m_lineVisible
extern "C" Q_DECL_EXPORT
bool ritual_get_20QAbstractAxisPrivate13m_lineVisible(
    QAbstractAxisPrivate *self) {
  return self->m_lineVisible;
}

//  writes the data member bool QAbstractAxisPrivate::m_lineVisible
extern "C" Q_DECL_EXPORT
void ritual_set_20QAbstractAxisPrivate13m_lineVisible(
    QAbstractAxisPrivate *self,
    bool value) {
  self->m_lineVisible = value;
}

//  reads the data member bool QAbstractAxisPrivate::m_gridVisible
extern "C" Q_DECL_EXPORT
bool ritual_get_20QAbstractAxisPrivate13m_gridVisible(
    QAbstractAxisPrivate *self) {
  return self->m_gridVisible;
}

//  writes the data member bool QAbstractAxisPrivate::m_gridVisible
extern "C" Q_DECL_EXPORT
void ritual_set_20QAbstractAxisPrivate13m_gridVisible(
    QAbstractAxisPrivate *self,
    bool value) {
  self->m_gridVisible = value;
}

//  reads the data member bool QAbstractAxisPrivate::m_subGridVisible
extern "C" Q_DECL_EXPORT
bool ritual_get_20QAbstractAxisPrivate16m_subGridVisible(
    QAbstractAxisPrivate *self) {
  return self->m_subGridVisible;
}

//  writes the data member bool QAbstractAxisPrivate::m_subGridVisible
extern "C" Q_DECL_EXPORT
void ritual_set_20QAbstractAxisPrivate16m_subGridVisible(
    QAbstractAxisPrivate *self,
    bool value) {
  self->m_subGridVisible = value;
}

//  reads the data member bool QAbstractAxisPrivate::m_labelsVisible
extern "C" Q_DECL_EXPORT
bool ritual_get_20QAbstractAxisPrivate15m_labelsVisible(
    QAbstractAxisPrivate *self) {
  return self->m_labelsVisible;
}

//  writes the data member bool QAbstractAxisPrivate::m_labelsVisible
extern "C" Q_DECL_EXPORT
void ritual_set_20QAbstractAxisPrivate15m_labelsVisible(
    QAbstractAxisPrivate *self,
    bool value) {
  self->m_labelsVisible = value;
}

//  reads the data member qreal QAbstractAxisPrivate::m_labelsAngle
extern "C" Q_DECL_EXPORT
qreal ritual_get_20QAbstractAxisPrivate13m_labelsAngle(
    QAbstractAxisPrivate *self) {
  return self->m_labelsAngle;
}

//  writes the data member qreal QAbstractAxisPrivate::m_labelsAngle
extern "C" Q_DECL_EXPORT
void ritual_set_20QAbstractAxisPrivate13m_labelsAngle(
    QAbstractAxisPrivate *self,
    qreal value) {
  self->m_labelsAngle = value;
}

//  reads the data member QQmlComponent *
//      QAbstractAxisPrivate::m_labelDelegate
extern "C" Q_DECL_EXPORT
QQmlComponent *ritual_get_20QAbstractAxisPrivate15m_labelDelegate(
    QAbstractAxisPrivate *self) {
  return self->m_labelDelegate;
}

//  writes the data member QQmlComponent *
//      QAbstractAxisPrivate::m_labelDelegate
extern "C" Q_DECL_EXPORT
void ritual_set_20QAbstractAxisPrivate15m_labelDelegate(
    QAbstractAxisPrivate *self,
    QQmlComponent *value) {
  self->m_labelDelegate = value;
}

//  reads the data member bool QAbstractAxisPrivate::m_titleVisible
extern "C" Q_DECL_EXPORT
bool ritual_get_20QAbstractAxisPrivate14m_titleVisible(
    QAbstractAxisPrivate *self) {
  return self->m_titleVisible;
}

//  writes the data member bool QAbstractAxisPrivate::m_titleVisible
extern "C" Q_DECL_EXPORT
void ritual_set_20QAbstractAxisPrivate14m_titleVisible(
    QAbstractAxisPrivate *self,
    bool value) {
  self->m_titleVisible = value;
}

//  reads the data member QColor QAbstractAxisPrivate::m_titleColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_20QAbstractAxisPrivate12m_titleColor(
    QAbstractAxisPrivate *self) {
  return &self->m_titleColor;
}

//  writes the data member QColor QAbstractAxisPrivate::m_titleColor
extern "C" Q_DECL_EXPORT
void ritual_set_20QAbstractAxisPrivate12m_titleColor(
    QAbstractAxisPrivate *self,
    const QColor *value) {
  self->m_titleColor = *value;
}

//  reads the data member QFont QAbstractAxisPrivate::m_titleFont
extern "C" Q_DECL_EXPORT
QFont *ritual_get_20QAbstractAxisPrivate11m_titleFont(
    QAbstractAxisPrivate *self) {
  return &self->m_titleFont;
}

//  writes the data member QFont QAbstractAxisPrivate::m_titleFont
extern "C" Q_DECL_EXPORT
void ritual_set_20QAbstractAxisPrivate11m_titleFont(
    QAbstractAxisPrivate *self,
    const QFont *value) {
  self->m_titleFont = *value;
}

//  reads the data member QString QAbstractAxisPrivate::m_title
extern "C" Q_DECL_EXPORT
QString *ritual_get_20QAbstractAxisPrivate7m_title(
    QAbstractAxisPrivate *self) {
  return new QString(self->m_title);
}

//  writes the data member QString QAbstractAxisPrivate::m_title
extern "C" Q_DECL_EXPORT
void ritual_set_20QAbstractAxisPrivate7m_title(
    QAbstractAxisPrivate *self,
    const QString *value) {
  self->m_title = *value;
}

//  reads the data member Qt::Alignment QAbstractAxisPrivate::m_alignment
extern "C" Q_DECL_EXPORT
int ritual_get_20QAbstractAxisPrivate11m_alignment(
    QAbstractAxisPrivate *self) {
  return static_cast<int>(self->m_alignment.toInt());
}

//  writes the data member Qt::Alignment QAbstractAxisPrivate::m_alignment
extern "C" Q_DECL_EXPORT
void ritual_set_20QAbstractAxisPrivate11m_alignment(
    QAbstractAxisPrivate *self,
    int value) {
  self->m_alignment = QFlags<Qt::AlignmentFlag>::fromInt(value);
}

//  reads the data member Qt::TextElideMode QAbstractAxisPrivate::m_textElide
extern "C" Q_DECL_EXPORT
Qt::TextElideMode ritual_get_20QAbstractAxisPrivate11m_textElide(
    QAbstractAxisPrivate *self) {
  return self->m_textElide;
}

//  writes the data member Qt::TextElideMode
//      QAbstractAxisPrivate::m_textElide
extern "C" Q_DECL_EXPORT
void ritual_set_20QAbstractAxisPrivate11m_textElide(
    QAbstractAxisPrivate *self,
    Qt::TextElideMode value) {
  self->m_textElide = value;
}

//  reads the data member QColor QAbstractAxisPrivate::m_subColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_20QAbstractAxisPrivate10m_subColor(
    QAbstractAxisPrivate *self) {
  return &self->m_subColor;
}

//  writes the data member QColor QAbstractAxisPrivate::m_subColor
extern "C" Q_DECL_EXPORT
void ritual_set_20QAbstractAxisPrivate10m_subColor(
    QAbstractAxisPrivate *self,
    const QColor *value) {
  self->m_subColor = *value;
}

//  reads the data member QColor QAbstractAxisPrivate::m_color
extern "C" Q_DECL_EXPORT
QColor *ritual_get_20QAbstractAxisPrivate7m_color(
    QAbstractAxisPrivate *self) {
  return &self->m_color;
}

//  writes the data member QColor QAbstractAxisPrivate::m_color
extern "C" Q_DECL_EXPORT
void ritual_set_20QAbstractAxisPrivate7m_color(
    QAbstractAxisPrivate *self,
    const QColor *value) {
  self->m_color = *value;
}

#endif  // (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom)))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom)))

//  the QMetaType of QAbstractAxisPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAbstractAxisPrivate() {
  return new QMetaType(QMetaType::fromType<QAbstractAxisPrivate>());
}

#endif  // (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom)))
