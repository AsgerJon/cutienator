//  Written by dev_tooling.RitualGenerator from the records of
//  QtChartsQml/6.12.0/QtChartsQml/private/declarativecandlestickseries_p.h,
//  Qt 6.12.0.
//  Edited by hand on 2026-11-25: the header of 'DeclarativeAxes' is
//  included before Qt's header of the class, which only declares
//  'DeclarativeAxes' and then calls its functions inline, so the
//  compiler refused it as an incomplete type. Kept as it is when the
//  generator runs again.
#include <QtCharts/qchartglobal.h>
#include <QtChartsQml/qtchartsqmlexports.h>
#include <QtChartsQml/6.12.0/QtChartsQml/private/declarativechartglobal_p.h>
#if QT_CONFIG(charts_candlestick_chart)
#include <QtChartsQml/6.12.0/QtChartsQml/private/declarativechartglobal_p.h>
#include <QtChartsQml/QtChartsQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtChartsQml/6.12.0/QtChartsQml/private/declarativeaxes_p.h>
#include <QtChartsQml/6.12.0/QtChartsQml/private/declarativecandlestickseries_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCharts/QHCandlestickModelMapper>
#include <QtCharts/QVCandlestickModelMapper>
#include <QtChartsQml/private/declarativeaxes_p.h>
#include <QtChartsQml/private/declarativecandlestickseries_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtcharts/src/chartsqml2/declarativecandlestickseries.cpp, line 98, as _ZNK28DeclarativeCandlestickSeries13brushFilenameEv
inline QString DeclarativeCandlestickSeries::brushFilename() const
{
    return m_brushFilename;
}

//  from ../qtcharts/src/chartsqml2/declarativecandlestickseries.cpp, line 103, as _ZN28DeclarativeCandlestickSeries2atEi
inline DeclarativeCandlestickSet *DeclarativeCandlestickSeries::at(int index)
{
    QList<QCandlestickSet *> sets = this->sets();
    if (index >= 0 && index < sets.size())
        return qobject_cast<DeclarativeCandlestickSet *>(sets[index]);

    return 0;
}

//  from ../qtcharts/src/chartsqml2/declarativecandlestickseries.cpp, line 112, as _ZN28DeclarativeCandlestickSeries6appendEP25DeclarativeCandlestickSet
inline bool DeclarativeCandlestickSeries::append(DeclarativeCandlestickSet *set)
{
    return QCandlestickSeries::append(qobject_cast<QCandlestickSet *>(set));
}

//  from ../qtcharts/src/chartsqml2/declarativecandlestickseries.cpp, line 117, as _ZN28DeclarativeCandlestickSeries6removeEP25DeclarativeCandlestickSet
inline bool DeclarativeCandlestickSeries::remove(DeclarativeCandlestickSet *set)
{
    return QCandlestickSeries::remove(qobject_cast<QCandlestickSet *>(set));
}

//  from ../qtcharts/src/chartsqml2/declarativecandlestickseries.cpp, line 122, as _ZN28DeclarativeCandlestickSeries6appendEddddd
inline bool DeclarativeCandlestickSeries::append(qreal open, qreal high, qreal low, qreal close,
                                          qreal timestamp)
{
    QCandlestickSet *set = new QCandlestickSet(open, high, low, close, timestamp);
    if (!QCandlestickSeries::append(set)) {
        delete set;
        return false;
    }

    return true;
}

//  from ../qtcharts/src/chartsqml2/declarativecandlestickseries.cpp, line 134, as _ZN28DeclarativeCandlestickSeries6removeEd
inline bool DeclarativeCandlestickSeries::remove(qreal timestamp)
{
    for (int i = 0; i < count(); ++i) {
        QCandlestickSet *set = sets().at(i);
        if (set->timestamp() == timestamp)
            return QCandlestickSeries::remove(set);
    }

    return false;
}

//  from ../qtcharts/src/chartsqml2/declarativecandlestickseries.cpp, line 145, as _ZN28DeclarativeCandlestickSeries6insertEiP25DeclarativeCandlestickSet
inline bool DeclarativeCandlestickSeries::insert(int index, DeclarativeCandlestickSet *set)
{
    return QCandlestickSeries::insert(index, qobject_cast<QCandlestickSet *>(set));
}

//  from ../qtcharts/src/chartsqml2/declarativecandlestickseries.cpp, line 150, as _ZN28DeclarativeCandlestickSeries5clearEv
inline void DeclarativeCandlestickSeries::clear()
{
    QCandlestickSeries::clear();
}

//  from ../qtcharts/src/chartsqml2/declarativecandlestickseries.cpp, line 155, as _ZN28DeclarativeCandlestickSeries10classBeginEv
inline void DeclarativeCandlestickSeries::classBegin()
{
    // do nothing
}

//  from ../qtcharts/src/chartsqml2/declarativecandlestickseries.cpp, line 160, as _ZN28DeclarativeCandlestickSeries17componentCompleteEv
inline void DeclarativeCandlestickSeries::componentComplete()
{
    const auto childlist = children();
    for (QObject *child : childlist) {
        if (qobject_cast<DeclarativeCandlestickSet *>(child)) {
            QCandlestickSeries::append(qobject_cast<DeclarativeCandlestickSet *>(child));
        } else if (qobject_cast<QHCandlestickModelMapper *>(child)) {
            QHCandlestickModelMapper *mapper = qobject_cast<QHCandlestickModelMapper *>(child);
            mapper->setSeries(this);
        } else if (qobject_cast<QVCandlestickModelMapper *>(child)) {
            QVCandlestickModelMapper *mapper = qobject_cast<QVCandlestickModelMapper *>(child);
            mapper->setSeries(this);
        } // else: do nothing
    }
}

//  from ../qtcharts/src/chartsqml2/declarativecandlestickseries.cpp, line 176, as _ZN28DeclarativeCandlestickSeries20appendSeriesChildrenEP16QQmlListPropertyI7QObjectEPS1_
inline void DeclarativeCandlestickSeries::appendSeriesChildren(QQmlListProperty<QObject> *list,
                                                        QObject *element)
{
    // Empty implementation; the children are parsed in componentComplete instead
    Q_UNUSED(list);
    Q_UNUSED(element);
}

//  from ../qtcharts/src/chartsqml2/declarativecandlestickseries.cpp, line 76, as _ZN28DeclarativeCandlestickSeries14seriesChildrenEv
inline QQmlListProperty<QObject> DeclarativeCandlestickSeries::seriesChildren()
{
    return QQmlListProperty<QObject>(this, 0, &DeclarativeCandlestickSeries::appendSeriesChildren,
                                     0, 0, 0);
}
//  -----------------------------------------------------------------------

//  const QMetaObject *DeclarativeCandlestickSeries::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK28DeclarativeCandlestickSeries10metaObjectEv(
    const DeclarativeCandlestickSeries *self) {
  return self->metaObject();
}

//  void *DeclarativeCandlestickSeries::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN28DeclarativeCandlestickSeries11qt_metacastEPKc(
    DeclarativeCandlestickSeries *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  void DeclarativeCandlestickSeries::setAxisX(QAbstractAxis *axis)
extern "C" Q_DECL_EXPORT
void ritual_ZN28DeclarativeCandlestickSeries8setAxisXEP13QAbstractAxis(
    DeclarativeCandlestickSeries *self,
    QAbstractAxis *axis) {
  self->setAxisX(axis);
}

//  QAbstractAxis *DeclarativeCandlestickSeries::axisX()
extern "C" Q_DECL_EXPORT
QAbstractAxis *ritual_ZN28DeclarativeCandlestickSeries5axisXEv(
    DeclarativeCandlestickSeries *self) {
  return self->axisX();
}

//  void DeclarativeCandlestickSeries::setAxisY(QAbstractAxis *axis)
extern "C" Q_DECL_EXPORT
void ritual_ZN28DeclarativeCandlestickSeries8setAxisYEP13QAbstractAxis(
    DeclarativeCandlestickSeries *self,
    QAbstractAxis *axis) {
  self->setAxisY(axis);
}

//  QAbstractAxis *DeclarativeCandlestickSeries::axisY()
extern "C" Q_DECL_EXPORT
QAbstractAxis *ritual_ZN28DeclarativeCandlestickSeries5axisYEv(
    DeclarativeCandlestickSeries *self) {
  return self->axisY();
}

//  void DeclarativeCandlestickSeries::setAxisXTop(QAbstractAxis *axis)
extern "C" Q_DECL_EXPORT
void ritual_ZN28DeclarativeCandlestickSeries11setAxisXTopEP13QAbstractAxis(
    DeclarativeCandlestickSeries *self,
    QAbstractAxis *axis) {
  self->setAxisXTop(axis);
}

//  QAbstractAxis *DeclarativeCandlestickSeries::axisXTop()
extern "C" Q_DECL_EXPORT
QAbstractAxis *ritual_ZN28DeclarativeCandlestickSeries8axisXTopEv(
    DeclarativeCandlestickSeries *self) {
  return self->axisXTop();
}

//  void DeclarativeCandlestickSeries::setAxisYRight(QAbstractAxis *axis)
extern "C" Q_DECL_EXPORT
void ritual_ZN28DeclarativeCandlestickSeries13setAxisYRightEP13QAbstractAxis(
    DeclarativeCandlestickSeries *self,
    QAbstractAxis *axis) {
  self->setAxisYRight(axis);
}

//  QAbstractAxis *DeclarativeCandlestickSeries::axisYRight()
extern "C" Q_DECL_EXPORT
QAbstractAxis *ritual_ZN28DeclarativeCandlestickSeries10axisYRightEv(
    DeclarativeCandlestickSeries *self) {
  return self->axisYRight();
}

//  QString DeclarativeCandlestickSeries::brushFilename() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK28DeclarativeCandlestickSeries13brushFilenameEv(
    const DeclarativeCandlestickSeries *self) {
  return new QString(self->brushFilename());
}

//  DeclarativeCandlestickSet *DeclarativeCandlestickSeries::at(int index)
extern "C" Q_DECL_EXPORT
DeclarativeCandlestickSet *ritual_ZN28DeclarativeCandlestickSeries2atEi(
    DeclarativeCandlestickSeries *self,
    int index) {
  return self->at(index);
}

//  bool DeclarativeCandlestickSeries::append(DeclarativeCandlestickSet *set)
extern "C" Q_DECL_EXPORT
bool ritual_ZN28DeclarativeCandlestickSeries6appendEP25DeclarativeCandlestickSet(
    DeclarativeCandlestickSeries *self,
    DeclarativeCandlestickSet *set) {
  return self->append(set);
}

//  bool DeclarativeCandlestickSeries::remove(DeclarativeCandlestickSet *set)
extern "C" Q_DECL_EXPORT
bool ritual_ZN28DeclarativeCandlestickSeries6removeEP25DeclarativeCandlestickSet(
    DeclarativeCandlestickSeries *self,
    DeclarativeCandlestickSet *set) {
  return self->remove(set);
}

//  bool DeclarativeCandlestickSeries::append(qreal open, qreal high, qreal
//      low, qreal close, qreal timestamp)
extern "C" Q_DECL_EXPORT
bool ritual_ZN28DeclarativeCandlestickSeries6appendEddddd(
    DeclarativeCandlestickSeries *self,
    qreal open,
    qreal high,
    qreal low,
    qreal close,
    qreal timestamp) {
  return self->append(open, high, low, close, timestamp);
}

//  bool DeclarativeCandlestickSeries::remove(qreal timestamp)
extern "C" Q_DECL_EXPORT
bool ritual_ZN28DeclarativeCandlestickSeries6removeEd(
    DeclarativeCandlestickSeries *self,
    qreal timestamp) {
  return self->remove(timestamp);
}

//  bool DeclarativeCandlestickSeries::insert(int index,
//      DeclarativeCandlestickSet *set)
extern "C" Q_DECL_EXPORT
bool ritual_ZN28DeclarativeCandlestickSeries6insertEiP25DeclarativeCandlestickSet(
    DeclarativeCandlestickSeries *self,
    int index,
    DeclarativeCandlestickSet *set) {
  return self->insert(index, set);
}

//  void DeclarativeCandlestickSeries::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN28DeclarativeCandlestickSeries5clearEv(
    DeclarativeCandlestickSeries *self) {
  self->clear();
}

//  void DeclarativeCandlestickSeries::classBegin()
extern "C" Q_DECL_EXPORT
void ritual_ZN28DeclarativeCandlestickSeries10classBeginEv(
    DeclarativeCandlestickSeries *self) {
  self->classBegin();
}

//  void DeclarativeCandlestickSeries::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_ZN28DeclarativeCandlestickSeries17componentCompleteEv(
    DeclarativeCandlestickSeries *self) {
  self->componentComplete();
}

//  void DeclarativeCandlestickSeries::appendSeriesChildren(QQmlListProperty<
//      QObject> *list, QObject *element)
extern "C" Q_DECL_EXPORT
void ritual_ZN28DeclarativeCandlestickSeries20appendSeriesChildrenEP16QQmlListPropertyI7QObjectEPS1_(
    QQmlListProperty<QObject> *list,
    QObject *element) {
  DeclarativeCandlestickSeries::appendSeriesChildren(list, element);
}

//  DeclarativeCandlestickSeries as the QQmlParserStatus it is built on
extern "C" Q_DECL_EXPORT
QQmlParserStatus *ritual_cast_DeclarativeCandlestickSeries_QQmlParserStatus(
    DeclarativeCandlestickSeries *self) {
  return static_cast<QQmlParserStatus *>(self);
}

//  void DeclarativeCandlestickSeries::classBegin()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN28DeclarativeCandlestickSeries10classBeginEv(
    DeclarativeCandlestickSeries *self) {
  self->DeclarativeCandlestickSeries::classBegin();
}

//  void DeclarativeCandlestickSeries::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN28DeclarativeCandlestickSeries17componentCompleteEv(
    DeclarativeCandlestickSeries *self) {
  self->DeclarativeCandlestickSeries::componentComplete();
}

#endif  // QT_CONFIG(charts_candlestick_chart)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(charts_candlestick_chart)

//  reads the data member DeclarativeAxes *
//      DeclarativeCandlestickSeries::m_axes
extern "C" Q_DECL_EXPORT
DeclarativeAxes *ritual_get_28DeclarativeCandlestickSeries6m_axes(
    DeclarativeCandlestickSeries *self) {
  return self->m_axes;
}

//  writes the data member DeclarativeAxes *
//      DeclarativeCandlestickSeries::m_axes
extern "C" Q_DECL_EXPORT
void ritual_set_28DeclarativeCandlestickSeries6m_axes(
    DeclarativeCandlestickSeries *self,
    DeclarativeAxes *value) {
  self->m_axes = value;
}

//  reads the data member QString
//      DeclarativeCandlestickSeries::m_brushFilename
extern "C" Q_DECL_EXPORT
QString *ritual_get_28DeclarativeCandlestickSeries15m_brushFilename(
    DeclarativeCandlestickSeries *self) {
  return new QString(self->m_brushFilename);
}

//  writes the data member QString
//      DeclarativeCandlestickSeries::m_brushFilename
extern "C" Q_DECL_EXPORT
void ritual_set_28DeclarativeCandlestickSeries15m_brushFilename(
    DeclarativeCandlestickSeries *self,
    const QString *value) {
  self->m_brushFilename = *value;
}

//  reads the data member QImage DeclarativeCandlestickSeries::m_brushImage
extern "C" Q_DECL_EXPORT
QImage *ritual_get_28DeclarativeCandlestickSeries12m_brushImage(
    DeclarativeCandlestickSeries *self) {
  return &self->m_brushImage;
}

#endif  // QT_CONFIG(charts_candlestick_chart)

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#if QT_CONFIG(charts_candlestick_chart)

//  void DeclarativeCandlestickSeries::axisXChanged(QAbstractAxis *axis)
extern "C" Q_DECL_EXPORT
void ritual_ZN28DeclarativeCandlestickSeries12axisXChangedEP13QAbstractAxis(
    DeclarativeCandlestickSeries *self,
    QAbstractAxis *axis) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "DeclarativeCandlestickSeries")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "axisXChanged(QAbstractAxis *)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "axisXChanged(QAbstractAxis *)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(&axis)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void DeclarativeCandlestickSeries::axisYChanged(QAbstractAxis *axis)
extern "C" Q_DECL_EXPORT
void ritual_ZN28DeclarativeCandlestickSeries12axisYChangedEP13QAbstractAxis(
    DeclarativeCandlestickSeries *self,
    QAbstractAxis *axis) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "DeclarativeCandlestickSeries")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "axisYChanged(QAbstractAxis *)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "axisYChanged(QAbstractAxis *)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(&axis)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void DeclarativeCandlestickSeries::axisXTopChanged(QAbstractAxis *axis)
extern "C" Q_DECL_EXPORT
void ritual_ZN28DeclarativeCandlestickSeries15axisXTopChangedEP13QAbstractAxis(
    DeclarativeCandlestickSeries *self,
    QAbstractAxis *axis) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "DeclarativeCandlestickSeries")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "axisXTopChanged(QAbstractAxis *)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "axisXTopChanged(QAbstractAxis *)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(&axis)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void DeclarativeCandlestickSeries::axisYRightChanged(QAbstractAxis *axis)
extern "C" Q_DECL_EXPORT
void ritual_ZN28DeclarativeCandlestickSeries17axisYRightChangedEP13QAbstractAxis(
    DeclarativeCandlestickSeries *self,
    QAbstractAxis *axis) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "DeclarativeCandlestickSeries")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "axisYRightChanged(QAbstractAxis *)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "axisYRightChanged(QAbstractAxis *)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(&axis)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void DeclarativeCandlestickSeries::clicked(DeclarativeCandlestickSet
//      *set)
extern "C" Q_DECL_EXPORT
void ritual_ZN28DeclarativeCandlestickSeries7clickedEP25DeclarativeCandlestickSet(
    DeclarativeCandlestickSeries *self,
    DeclarativeCandlestickSet *set) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "DeclarativeCandlestickSeries")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "clicked(DeclarativeCandlestickSet *)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "clicked(DeclarativeCandlestickSet *)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(&set)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void DeclarativeCandlestickSeries::hovered(bool status,
//      DeclarativeCandlestickSet *set)
extern "C" Q_DECL_EXPORT
void ritual_ZN28DeclarativeCandlestickSeries7hoveredEbP25DeclarativeCandlestickSet(
    DeclarativeCandlestickSeries *self,
    bool status,
    DeclarativeCandlestickSet *set) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "DeclarativeCandlestickSeries")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "hovered(bool,DeclarativeCandlestickSet *)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "hovered(bool,DeclarativeCandlestickSet *)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(&status)),
      const_cast<void *>(static_cast<const void *>(&set)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void DeclarativeCandlestickSeries::pressed(DeclarativeCandlestickSet
//      *set)
extern "C" Q_DECL_EXPORT
void ritual_ZN28DeclarativeCandlestickSeries7pressedEP25DeclarativeCandlestickSet(
    DeclarativeCandlestickSeries *self,
    DeclarativeCandlestickSet *set) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "DeclarativeCandlestickSeries")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "pressed(DeclarativeCandlestickSet *)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "pressed(DeclarativeCandlestickSet *)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(&set)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void DeclarativeCandlestickSeries::released(DeclarativeCandlestickSet
//      *set)
extern "C" Q_DECL_EXPORT
void ritual_ZN28DeclarativeCandlestickSeries8releasedEP25DeclarativeCandlestickSet(
    DeclarativeCandlestickSeries *self,
    DeclarativeCandlestickSet *set) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "DeclarativeCandlestickSeries")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "released(DeclarativeCandlestickSet *)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "released(DeclarativeCandlestickSet *)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(&set)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void
//      DeclarativeCandlestickSeries::doubleClicked(DeclarativeCandlestickSet
//      *set)
extern "C" Q_DECL_EXPORT
void ritual_ZN28DeclarativeCandlestickSeries13doubleClickedEP25DeclarativeCandlestickSet(
    DeclarativeCandlestickSeries *self,
    DeclarativeCandlestickSet *set) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "DeclarativeCandlestickSeries")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "doubleClicked(DeclarativeCandlestickSet *)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "doubleClicked(DeclarativeCandlestickSet *)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(&set)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void DeclarativeCandlestickSeries::brushFilenameChanged(const QString
//      &brushFilename)
extern "C" Q_DECL_EXPORT
void ritual_ZN28DeclarativeCandlestickSeries20brushFilenameChangedERK7QString(
    DeclarativeCandlestickSeries *self,
    const QString *brushFilename) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "DeclarativeCandlestickSeries")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "brushFilenameChanged(const QString &)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "brushFilenameChanged(const QString &)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(brushFilename)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void DeclarativeCandlestickSeries::onClicked(QCandlestickSet *set)
extern "C" Q_DECL_EXPORT
void ritual_ZN28DeclarativeCandlestickSeries9onClickedEP15QCandlestickSet(
    DeclarativeCandlestickSeries *self,
    QCandlestickSet *set) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "DeclarativeCandlestickSeries")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "onClicked(QCandlestickSet *)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "onClicked(QCandlestickSet *)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(&set)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void DeclarativeCandlestickSeries::onHovered(bool status, QCandlestickSet
//      *set)
extern "C" Q_DECL_EXPORT
void ritual_ZN28DeclarativeCandlestickSeries9onHoveredEbP15QCandlestickSet(
    DeclarativeCandlestickSeries *self,
    bool status,
    QCandlestickSet *set) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "DeclarativeCandlestickSeries")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "onHovered(bool,QCandlestickSet *)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "onHovered(bool,QCandlestickSet *)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(&status)),
      const_cast<void *>(static_cast<const void *>(&set)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void DeclarativeCandlestickSeries::onPressed(QCandlestickSet *set)
extern "C" Q_DECL_EXPORT
void ritual_ZN28DeclarativeCandlestickSeries9onPressedEP15QCandlestickSet(
    DeclarativeCandlestickSeries *self,
    QCandlestickSet *set) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "DeclarativeCandlestickSeries")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "onPressed(QCandlestickSet *)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "onPressed(QCandlestickSet *)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(&set)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void DeclarativeCandlestickSeries::onReleased(QCandlestickSet *set)
extern "C" Q_DECL_EXPORT
void ritual_ZN28DeclarativeCandlestickSeries10onReleasedEP15QCandlestickSet(
    DeclarativeCandlestickSeries *self,
    QCandlestickSet *set) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "DeclarativeCandlestickSeries")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "onReleased(QCandlestickSet *)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "onReleased(QCandlestickSet *)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(&set)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void DeclarativeCandlestickSeries::onDoubleClicked(QCandlestickSet *set)
extern "C" Q_DECL_EXPORT
void ritual_ZN28DeclarativeCandlestickSeries15onDoubleClickedEP15QCandlestickSet(
    DeclarativeCandlestickSeries *self,
    QCandlestickSet *set) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "DeclarativeCandlestickSeries")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "onDoubleClicked(QCandlestickSet *)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "onDoubleClicked(QCandlestickSet *)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(&set)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void DeclarativeCandlestickSeries::handleBrushChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN28DeclarativeCandlestickSeries18handleBrushChangedEv(
    DeclarativeCandlestickSeries *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "DeclarativeCandlestickSeries")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "handleBrushChanged()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "handleBrushChanged()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

#endif  // QT_CONFIG(charts_candlestick_chart)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtGui/qimage.h>

#if QT_CONFIG(charts_candlestick_chart)

//  int DeclarativeCandlestickSeries::qt_metacall(QMetaObject::Call a0, int
//      a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN28DeclarativeCandlestickSeries11qt_metacallEN11QMetaObject4CallEiPPv(
    DeclarativeCandlestickSeries *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QQmlListProperty<QObject> DeclarativeCandlestickSeries::seriesChildren()
extern "C" Q_DECL_EXPORT
QQmlListProperty<QObject> *ritual_ZN28DeclarativeCandlestickSeries14seriesChildrenEv(
    DeclarativeCandlestickSeries *self) {
  return new QQmlListProperty<QObject>(self->seriesChildren());
}

//  writes the data member QImage DeclarativeCandlestickSeries::m_brushImage
extern "C" Q_DECL_EXPORT
void ritual_set_28DeclarativeCandlestickSeries12m_brushImage(
    DeclarativeCandlestickSeries *self,
    const QImage *value) {
  self->m_brushImage = *value;
}

//  a QQmlListProperty<QObject> a ritual of DeclarativeCandlestickSeries gave
extern "C" Q_DECL_EXPORT
void ritual_drop_DeclarativeCandlestickSeries__QQmlListProperty_QObject(
    QQmlListProperty<QObject> *self) {
  delete self;
}

#endif  // QT_CONFIG(charts_candlestick_chart)
