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
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquicktableview_p.h>
#include <QtQuick/private/qquicktableview_p_p.h>
#include <QtCore/qdir.h>
#include <QtCore/qmimedata.h>
#include <QtCore/qtimer.h>
#include <QtQml/private/qqmlincubator_p.h>
#include <QtQml/qqmlinfo.h>
#include <QtQmlModels/private/qqmlchangeset_p.h>
#include <QtQmlModels/private/qqmldelegatecomponent_p.h>
#include <QtQmlModels/private/qqmldelegatemodel_p.h>
#include <QtQmlModels/private/qqmldelegatemodel_p_p.h>
#include <QtQuick/qquickitemgrabresult.h>
#include <QtQuick/private/qquickflickable_p_p.h>
#include <QtQuick/private/qquickitemviewfxitem_p_p.h>
#include <QtQuick/private/qquicktaphandler_p.h>
#include <QtCore/qtyperevision.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quick/items/qquicktableview.cpp, line 1634, as _ZN22QQuickTableViewPrivate9EdgeRangeC1Ev
inline QQuickTableViewPrivate::EdgeRange::EdgeRange()
    : startIndex(kEdgeIndexNotSet)
    , endIndex(kEdgeIndexNotSet)
    , size(0)
{}

//  from ../qtdeclarative/src/quick/items/qquicktableview.cpp, line 1640, as _ZN22QQuickTableViewPrivate9EdgeRange13containsIndexEN2Qt4EdgeEi
inline bool QQuickTableViewPrivate::EdgeRange::containsIndex(Qt::Edge edge, int index)
{
    if (startIndex == kEdgeIndexNotSet)
        return false;

    if (endIndex == kEdgeIndexAtEnd) {
        switch (edge) {
        case Qt::LeftEdge:
        case Qt::TopEdge:
            return index <= startIndex;
        case Qt::RightEdge:
        case Qt::BottomEdge:
            return index >= startIndex;
        }
    }

    const int s = std::min(startIndex, endIndex);
    const int e = std::max(startIndex, endIndex);
    return index >= s && index <= e;
}
//  -----------------------------------------------------------------------

//  QQuickTableViewPrivate::EdgeRange::EdgeRange()
extern "C" Q_DECL_EXPORT
QQuickTableViewPrivate::EdgeRange *ritual_ZN22QQuickTableViewPrivate9EdgeRangeC1Ev() {
  return new QQuickTableViewPrivate::EdgeRange();
}

//  bool QQuickTableViewPrivate::EdgeRange::containsIndex(Qt::Edge edge, int
//      index)
extern "C" Q_DECL_EXPORT
bool ritual_ZN22QQuickTableViewPrivate9EdgeRange13containsIndexEN2Qt4EdgeEi(
    QQuickTableViewPrivate::EdgeRange *self,
    Qt::Edge edge,
    int index) {
  return self->containsIndex(edge, index);
}

//  QQuickTableViewPrivate::EdgeRange::~EdgeRange()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate9EdgeRangeD1Ev(
    QQuickTableViewPrivate::EdgeRange *self) {
  delete self;
}

#endif  // QT_CONFIG(quick_tableview)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(quick_tableview)

//  QQuickTableViewPrivate::EdgeRange::EdgeRange(const
//      QQuickTableViewPrivate::EdgeRange &other)
extern "C" Q_DECL_EXPORT
QQuickTableViewPrivate::EdgeRange *ritual_ZN22QQuickTableViewPrivate9EdgeRangeC1ERKS0_(
    const QQuickTableViewPrivate::EdgeRange *other) {
  return new QQuickTableViewPrivate::EdgeRange(*other);
}

//  reads the data member int QQuickTableViewPrivate::EdgeRange::startIndex
extern "C" Q_DECL_EXPORT
int ritual_get_22QQuickTableViewPrivate9EdgeRange10startIndex(
    QQuickTableViewPrivate::EdgeRange *self) {
  return self->startIndex;
}

//  writes the data member int QQuickTableViewPrivate::EdgeRange::startIndex
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate9EdgeRange10startIndex(
    QQuickTableViewPrivate::EdgeRange *self,
    int value) {
  self->startIndex = value;
}

//  reads the data member int QQuickTableViewPrivate::EdgeRange::endIndex
extern "C" Q_DECL_EXPORT
int ritual_get_22QQuickTableViewPrivate9EdgeRange8endIndex(
    QQuickTableViewPrivate::EdgeRange *self) {
  return self->endIndex;
}

//  writes the data member int QQuickTableViewPrivate::EdgeRange::endIndex
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate9EdgeRange8endIndex(
    QQuickTableViewPrivate::EdgeRange *self,
    int value) {
  self->endIndex = value;
}

//  reads the data member qreal QQuickTableViewPrivate::EdgeRange::size
extern "C" Q_DECL_EXPORT
qreal ritual_get_22QQuickTableViewPrivate9EdgeRange4size(
    QQuickTableViewPrivate::EdgeRange *self) {
  return self->size;
}

//  writes the data member qreal QQuickTableViewPrivate::EdgeRange::size
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate9EdgeRange4size(
    QQuickTableViewPrivate::EdgeRange *self,
    qreal value) {
  self->size = value;
}

#endif  // QT_CONFIG(quick_tableview)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(quick_tableview)

//  the QMetaType of QQuickTableViewPrivate::EdgeRange, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickTableViewPrivate_EdgeRange() {
  return new QMetaType(QMetaType::fromType<QQuickTableViewPrivate::EdgeRange>());
}

#endif  // QT_CONFIG(quick_tableview)
