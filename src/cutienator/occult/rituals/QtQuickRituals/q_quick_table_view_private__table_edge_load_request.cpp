//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquicktableview_p_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/qtquickglobal.h>
#include <QtQuick/private/qtquickglobal_p.h>
#if QT_CONFIG(quick_tableview)
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquicktableview_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qpoint.h>
#include <QtCore/qstring.h>
#include <QtCore/QList>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qloggingcategory.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quick/items/qquicktableview.cpp, line 1575, as _Z28lcTableViewDelegateLifecyclev
inline const QLoggingCategory &lcTableViewDelegateLifecycle()
{
    static const QLoggingCategory category("qt.quick.tableview.lifecycle");
    return category;
}
//  -----------------------------------------------------------------------

//  void QQuickTableViewPrivate::TableEdgeLoadRequest::begin(const QPoint
//      &cell, const QPointF &pos, QQmlIncubator::IncubationMode
//      incubationMode)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate20TableEdgeLoadRequest5beginERK6QPointRK7QPointFN13QQmlIncubator14IncubationModeE(
    QQuickTableViewPrivate::TableEdgeLoadRequest *self,
    const QPoint *cell,
    const QPointF *pos,
    QQmlIncubator::IncubationMode incubationMode) {
  self->begin(*cell, *pos, incubationMode);
}

//  void QQuickTableViewPrivate::TableEdgeLoadRequest::begin(Qt::Edge
//      edgeToLoad, int edgeIndex, const QList<int> visibleCellsInEdge,
//      QQmlIncubator::IncubationMode incubationMode)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate20TableEdgeLoadRequest5beginEN2Qt4EdgeEi5QListIiEN13QQmlIncubator14IncubationModeE(
    QQuickTableViewPrivate::TableEdgeLoadRequest *self,
    Qt::Edge edgeToLoad,
    int edgeIndex,
    const QList<int> *visibleCellsInEdge,
    QQmlIncubator::IncubationMode incubationMode) {
  self->begin(edgeToLoad, edgeIndex, *visibleCellsInEdge, incubationMode);
}

//  void QQuickTableViewPrivate::TableEdgeLoadRequest::markAsDone()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate20TableEdgeLoadRequest10markAsDoneEv(
    QQuickTableViewPrivate::TableEdgeLoadRequest *self) {
  self->markAsDone();
}

//  bool QQuickTableViewPrivate::TableEdgeLoadRequest::isActive() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK22QQuickTableViewPrivate20TableEdgeLoadRequest8isActiveEv(
    const QQuickTableViewPrivate::TableEdgeLoadRequest *self) {
  return self->isActive();
}

//  QPoint QQuickTableViewPrivate::TableEdgeLoadRequest::currentCell() const
extern "C" Q_DECL_EXPORT
QPoint *ritual_ZNK22QQuickTableViewPrivate20TableEdgeLoadRequest11currentCellEv(
    const QQuickTableViewPrivate::TableEdgeLoadRequest *self) {
  return new QPoint(self->currentCell());
}

//  bool QQuickTableViewPrivate::TableEdgeLoadRequest::hasCurrentCell() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK22QQuickTableViewPrivate20TableEdgeLoadRequest14hasCurrentCellEv(
    const QQuickTableViewPrivate::TableEdgeLoadRequest *self) {
  return self->hasCurrentCell();
}

//  void QQuickTableViewPrivate::TableEdgeLoadRequest::moveToNextCell()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate20TableEdgeLoadRequest14moveToNextCellEv(
    QQuickTableViewPrivate::TableEdgeLoadRequest *self) {
  self->moveToNextCell();
}

//  Qt::Edge QQuickTableViewPrivate::TableEdgeLoadRequest::edge() const
extern "C" Q_DECL_EXPORT
Qt::Edge ritual_ZNK22QQuickTableViewPrivate20TableEdgeLoadRequest4edgeEv(
    const QQuickTableViewPrivate::TableEdgeLoadRequest *self) {
  return self->edge();
}

//  int QQuickTableViewPrivate::TableEdgeLoadRequest::row() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK22QQuickTableViewPrivate20TableEdgeLoadRequest3rowEv(
    const QQuickTableViewPrivate::TableEdgeLoadRequest *self) {
  return self->row();
}

//  int QQuickTableViewPrivate::TableEdgeLoadRequest::column() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK22QQuickTableViewPrivate20TableEdgeLoadRequest6columnEv(
    const QQuickTableViewPrivate::TableEdgeLoadRequest *self) {
  return self->column();
}

//  QQmlIncubator::IncubationMode
//      QQuickTableViewPrivate::TableEdgeLoadRequest::incubationMode() const
extern "C" Q_DECL_EXPORT
QQmlIncubator::IncubationMode ritual_ZNK22QQuickTableViewPrivate20TableEdgeLoadRequest14incubationModeEv(
    const QQuickTableViewPrivate::TableEdgeLoadRequest *self) {
  return self->incubationMode();
}

//  QPointF QQuickTableViewPrivate::TableEdgeLoadRequest::startPosition()
//      const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK22QQuickTableViewPrivate20TableEdgeLoadRequest13startPositionEv(
    const QQuickTableViewPrivate::TableEdgeLoadRequest *self) {
  return new QPointF(self->startPosition());
}

//  QString QQuickTableViewPrivate::TableEdgeLoadRequest::toString() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK22QQuickTableViewPrivate20TableEdgeLoadRequest8toStringEv(
    const QQuickTableViewPrivate::TableEdgeLoadRequest *self) {
  return new QString(self->toString());
}

//  QPoint QQuickTableViewPrivate::TableEdgeLoadRequest::cellAt(int index)
//      const
extern "C" Q_DECL_EXPORT
QPoint *ritual_ZNK22QQuickTableViewPrivate20TableEdgeLoadRequest6cellAtEi(
    const QQuickTableViewPrivate::TableEdgeLoadRequest *self,
    int index) {
  return new QPoint(self->cellAt(index));
}

//  QQuickTableViewPrivate::TableEdgeLoadRequest::~TableEdgeLoadRequest()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate20TableEdgeLoadRequestD1Ev(
    QQuickTableViewPrivate::TableEdgeLoadRequest *self) {
  delete self;
}

#endif  // QT_CONFIG(quick_tableview)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(quick_tableview)

//  QQuickTableViewPrivate::TableEdgeLoadRequest::TableEdgeLoadRequest()
extern "C" Q_DECL_EXPORT
QQuickTableViewPrivate::TableEdgeLoadRequest *ritual_ZN22QQuickTableViewPrivate20TableEdgeLoadRequestC1Ev() {
  return new QQuickTableViewPrivate::TableEdgeLoadRequest();
}

//  QQuickTableViewPrivate::TableEdgeLoadRequest::TableEdgeLoadRequest(const
//      QQuickTableViewPrivate::TableEdgeLoadRequest &other)
extern "C" Q_DECL_EXPORT
QQuickTableViewPrivate::TableEdgeLoadRequest *ritual_ZN22QQuickTableViewPrivate20TableEdgeLoadRequestC1ERKS0_(
    const QQuickTableViewPrivate::TableEdgeLoadRequest *other) {
  return new QQuickTableViewPrivate::TableEdgeLoadRequest(*other);
}

//  reads the data member Qt::Edge
//      QQuickTableViewPrivate::TableEdgeLoadRequest::m_edge
extern "C" Q_DECL_EXPORT
Qt::Edge ritual_get_22QQuickTableViewPrivate20TableEdgeLoadRequest6m_edge(
    QQuickTableViewPrivate::TableEdgeLoadRequest *self) {
  return self->m_edge;
}

//  writes the data member Qt::Edge
//      QQuickTableViewPrivate::TableEdgeLoadRequest::m_edge
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate20TableEdgeLoadRequest6m_edge(
    QQuickTableViewPrivate::TableEdgeLoadRequest *self,
    Qt::Edge value) {
  self->m_edge = value;
}

//  reads the data member QList<int>
//      QQuickTableViewPrivate::TableEdgeLoadRequest::m_visibleCellsInEdge
extern "C" Q_DECL_EXPORT
QList<int> *ritual_get_22QQuickTableViewPrivate20TableEdgeLoadRequest20m_visibleCellsInEdge(
    QQuickTableViewPrivate::TableEdgeLoadRequest *self) {
  return &self->m_visibleCellsInEdge;
}

//  writes the data member QList<int>
//      QQuickTableViewPrivate::TableEdgeLoadRequest::m_visibleCellsInEdge
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate20TableEdgeLoadRequest20m_visibleCellsInEdge(
    QQuickTableViewPrivate::TableEdgeLoadRequest *self,
    const QList<int> *value) {
  self->m_visibleCellsInEdge = *value;
}

//  reads the data member int
//      QQuickTableViewPrivate::TableEdgeLoadRequest::m_edgeIndex
extern "C" Q_DECL_EXPORT
int ritual_get_22QQuickTableViewPrivate20TableEdgeLoadRequest11m_edgeIndex(
    QQuickTableViewPrivate::TableEdgeLoadRequest *self) {
  return self->m_edgeIndex;
}

//  writes the data member int
//      QQuickTableViewPrivate::TableEdgeLoadRequest::m_edgeIndex
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate20TableEdgeLoadRequest11m_edgeIndex(
    QQuickTableViewPrivate::TableEdgeLoadRequest *self,
    int value) {
  self->m_edgeIndex = value;
}

//  reads the data member int
//      QQuickTableViewPrivate::TableEdgeLoadRequest::m_currentIndex
extern "C" Q_DECL_EXPORT
int ritual_get_22QQuickTableViewPrivate20TableEdgeLoadRequest14m_currentIndex(
    QQuickTableViewPrivate::TableEdgeLoadRequest *self) {
  return self->m_currentIndex;
}

//  writes the data member int
//      QQuickTableViewPrivate::TableEdgeLoadRequest::m_currentIndex
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate20TableEdgeLoadRequest14m_currentIndex(
    QQuickTableViewPrivate::TableEdgeLoadRequest *self,
    int value) {
  self->m_currentIndex = value;
}

//  reads the data member bool
//      QQuickTableViewPrivate::TableEdgeLoadRequest::m_active
extern "C" Q_DECL_EXPORT
bool ritual_get_22QQuickTableViewPrivate20TableEdgeLoadRequest8m_active(
    QQuickTableViewPrivate::TableEdgeLoadRequest *self) {
  return self->m_active;
}

//  writes the data member bool
//      QQuickTableViewPrivate::TableEdgeLoadRequest::m_active
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate20TableEdgeLoadRequest8m_active(
    QQuickTableViewPrivate::TableEdgeLoadRequest *self,
    bool value) {
  self->m_active = value;
}

//  reads the data member QQmlIncubator::IncubationMode
//      QQuickTableViewPrivate::TableEdgeLoadRequest::m_mode
extern "C" Q_DECL_EXPORT
QQmlIncubator::IncubationMode ritual_get_22QQuickTableViewPrivate20TableEdgeLoadRequest6m_mode(
    QQuickTableViewPrivate::TableEdgeLoadRequest *self) {
  return self->m_mode;
}

//  writes the data member QQmlIncubator::IncubationMode
//      QQuickTableViewPrivate::TableEdgeLoadRequest::m_mode
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate20TableEdgeLoadRequest6m_mode(
    QQuickTableViewPrivate::TableEdgeLoadRequest *self,
    QQmlIncubator::IncubationMode value) {
  self->m_mode = value;
}

//  reads the data member QPointF
//      QQuickTableViewPrivate::TableEdgeLoadRequest::m_startPos
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_22QQuickTableViewPrivate20TableEdgeLoadRequest10m_startPos(
    QQuickTableViewPrivate::TableEdgeLoadRequest *self) {
  return &self->m_startPos;
}

//  writes the data member QPointF
//      QQuickTableViewPrivate::TableEdgeLoadRequest::m_startPos
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate20TableEdgeLoadRequest10m_startPos(
    QQuickTableViewPrivate::TableEdgeLoadRequest *self,
    const QPointF *value) {
  self->m_startPos = *value;
}

#endif  // QT_CONFIG(quick_tableview)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(quick_tableview)

//  the QMetaType of QQuickTableViewPrivate::TableEdgeLoadRequest, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickTableViewPrivate_TableEdgeLoadRequest() {
  return new QMetaType(QMetaType::fromType<QQuickTableViewPrivate::TableEdgeLoadRequest>());
}

#endif  // QT_CONFIG(quick_tableview)
