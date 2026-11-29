//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qabstractscrollarea_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/6.12.0/QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(scrollarea)
#include <QtWidgets/6.12.0/QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/6.12.0/QtWidgets/private/qabstractscrollarea_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/qwidget.h>
#include <QtCore/qlist.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/qabstractscrollarea.h>
#if QT_CONFIG(scrollarea)
#include <QtWidgets/qscrollbar.h>
#include <QtWidgets/qapplication.h>
#include <QtWidgets/qstyle.h>
#include <QtWidgets/qstyleoption.h>
#include <QtGui/qevent.h>
#include <QtCore/qdebug.h>
#include <QtWidgets/qboxlayout.h>
#include <QtGui/qpainter.h>
#include <QtCore/qmargins.h>
#if QT_CONFIG(itemviews)
#include <QtWidgets/qheaderview.h>
#endif
#include <QtCore/QDebug>
#include <QtWidgets/private/qabstractscrollarea_p.h>
#include <QtWidgets/private/qscrollbar_p.h>
#include <QtWidgets/qwidget.h>
#include <QtGui/private/qguiapplication_p.h>
#include <QtGui/qpa/qplatformtheme.h>
#include <QtWidgets/private/qapplication_p.h>
#ifdef Q_OS_WIN
#  include <QtCore/qt_windows.h>
#endif
#endif
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

using namespace Qt::StringLiterals;

//  from src/widgets/widgets/qabstractscrollarea.cpp, line 145, as _ZN37QAbstractScrollAreaScrollBarContainerC1EN2Qt11OrientationEP7QWidget
#if QT_CONFIG(scrollarea)
inline QAbstractScrollAreaScrollBarContainer::QAbstractScrollAreaScrollBarContainer(Qt::Orientation orientation, QWidget *parent)
    :QWidget(parent), scrollBar(new QScrollBar(orientation, this)),
     layout(new QBoxLayout(orientation == Qt::Horizontal ? QBoxLayout::LeftToRight : QBoxLayout::TopToBottom)),
     orientation(orientation)
{
    setLayout(layout);
    layout->setContentsMargins(QMargins());
    layout->setSpacing(0);
    layout->addWidget(scrollBar);
    layout->setSizeConstraint(QLayout::SetMaximumSize);
}
#endif  // QT_CONFIG(scrollarea)

//  from src/widgets/widgets/qabstractscrollarea.cpp, line 160, as _ZN37QAbstractScrollAreaScrollBarContainer9addWidgetEP7QWidgetNS_15LogicalPositionE
#if QT_CONFIG(scrollarea)
inline void QAbstractScrollAreaScrollBarContainer::addWidget(QWidget *widget, LogicalPosition position)
{
    QSizePolicy policy = widget->sizePolicy();
    if (orientation == Qt::Vertical)
        policy.setHorizontalPolicy(QSizePolicy::Ignored);
    else
        policy.setVerticalPolicy(QSizePolicy::Ignored);
    widget->setSizePolicy(policy);
    widget->setParent(this);

    const int insertIndex = (position & LogicalLeft) ? 0 : scrollBarLayoutIndex() + 1;
    layout->insertWidget(insertIndex, widget);
}
#endif  // QT_CONFIG(scrollarea)

//  from src/widgets/widgets/qabstractscrollarea.cpp, line 178, as _ZN37QAbstractScrollAreaScrollBarContainer7widgetsENS_15LogicalPositionE
#if QT_CONFIG(scrollarea)
inline QWidgetList QAbstractScrollAreaScrollBarContainer::widgets(LogicalPosition position)
{
    QWidgetList list;
    const int scrollBarIndex = scrollBarLayoutIndex();
    if (position == LogicalLeft) {
        list.reserve(scrollBarIndex);
        for (int i = 0; i < scrollBarIndex; ++i)
            list.append(layout->itemAt(i)->widget());
    } else if (position == LogicalRight) {
        const int layoutItemCount = layout->count();
        list.reserve(layoutItemCount - (scrollBarIndex + 1));
        for (int i = scrollBarIndex + 1; i < layoutItemCount; ++i)
            list.append(layout->itemAt(i)->widget());
    }
    return list;
}
#endif  // QT_CONFIG(scrollarea)

//  from src/widgets/widgets/qabstractscrollarea.cpp, line 201, as _ZNK37QAbstractScrollAreaScrollBarContainer20scrollBarLayoutIndexEv
#if QT_CONFIG(scrollarea)
inline int QAbstractScrollAreaScrollBarContainer::scrollBarLayoutIndex() const
{
    const int layoutItemCount = layout->count();
    for (int i = 0; i < layoutItemCount; ++i) {
        if (qobject_cast<QScrollBar *>(layout->itemAt(i)->widget()))
            return i;
    }
    return -1;
}
#endif  // QT_CONFIG(scrollarea)
//  -----------------------------------------------------------------------

//  QAbstractScrollAreaScrollBarContainer::QAbstractScrollAreaScrollBarContai
//      ner(Qt::Orientation orientation, QWidget *parent)
extern "C" Q_DECL_EXPORT
QAbstractScrollAreaScrollBarContainer *ritual_ZN37QAbstractScrollAreaScrollBarContainerC1EN2Qt11OrientationEP7QWidget(
    Qt::Orientation orientation,
    QWidget *parent) {
  return new QAbstractScrollAreaScrollBarContainer(orientation, parent);
}

#if QT_CONFIG(scrollarea)
//  void QAbstractScrollAreaScrollBarContainer::addWidget(QWidget *widget,
//      LogicalPosition position)
extern "C" Q_DECL_EXPORT
void ritual_ZN37QAbstractScrollAreaScrollBarContainer9addWidgetEP7QWidgetNS_15LogicalPositionE(
    QAbstractScrollAreaScrollBarContainer *self,
    QWidget *widget,
    QAbstractScrollAreaScrollBarContainer::LogicalPosition position) {
  self->addWidget(widget, position);
}
#endif  // QT_CONFIG(scrollarea)

#if QT_CONFIG(scrollarea)
//  QWidgetList
//      QAbstractScrollAreaScrollBarContainer::widgets(LogicalPosition
//      position)
extern "C" Q_DECL_EXPORT
QList<QWidget *> *ritual_ZN37QAbstractScrollAreaScrollBarContainer7widgetsENS_15LogicalPositionE(
    QAbstractScrollAreaScrollBarContainer *self,
    QAbstractScrollAreaScrollBarContainer::LogicalPosition position) {
  return new QList<QWidget *>(self->widgets(position));
}
#endif  // QT_CONFIG(scrollarea)

#if QT_CONFIG(scrollarea)
//  int QAbstractScrollAreaScrollBarContainer::scrollBarLayoutIndex() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK37QAbstractScrollAreaScrollBarContainer20scrollBarLayoutIndexEv(
    const QAbstractScrollAreaScrollBarContainer *self) {
  return self->scrollBarLayoutIndex();
}
#endif  // QT_CONFIG(scrollarea)

#endif  // QT_CONFIG(scrollarea)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(scrollarea)

//  reads the data member QScrollBar *
//      QAbstractScrollAreaScrollBarContainer::scrollBar
extern "C" Q_DECL_EXPORT
QScrollBar *ritual_get_37QAbstractScrollAreaScrollBarContainer9scrollBar(
    QAbstractScrollAreaScrollBarContainer *self) {
  return self->scrollBar;
}

//  writes the data member QScrollBar *
//      QAbstractScrollAreaScrollBarContainer::scrollBar
extern "C" Q_DECL_EXPORT
void ritual_set_37QAbstractScrollAreaScrollBarContainer9scrollBar(
    QAbstractScrollAreaScrollBarContainer *self,
    QScrollBar *value) {
  self->scrollBar = value;
}

//  reads the data member QBoxLayout *
//      QAbstractScrollAreaScrollBarContainer::layout
extern "C" Q_DECL_EXPORT
QBoxLayout *ritual_get_37QAbstractScrollAreaScrollBarContainer6layout(
    QAbstractScrollAreaScrollBarContainer *self) {
  return self->layout;
}

//  writes the data member QBoxLayout *
//      QAbstractScrollAreaScrollBarContainer::layout
extern "C" Q_DECL_EXPORT
void ritual_set_37QAbstractScrollAreaScrollBarContainer6layout(
    QAbstractScrollAreaScrollBarContainer *self,
    QBoxLayout *value) {
  self->layout = value;
}

//  reads the data member Qt::Orientation
//      QAbstractScrollAreaScrollBarContainer::orientation
extern "C" Q_DECL_EXPORT
Qt::Orientation ritual_get_37QAbstractScrollAreaScrollBarContainer11orientation(
    QAbstractScrollAreaScrollBarContainer *self) {
  return self->orientation;
}

//  writes the data member Qt::Orientation
//      QAbstractScrollAreaScrollBarContainer::orientation
extern "C" Q_DECL_EXPORT
void ritual_set_37QAbstractScrollAreaScrollBarContainer11orientation(
    QAbstractScrollAreaScrollBarContainer *self,
    Qt::Orientation value) {
  self->orientation = value;
}

#endif  // QT_CONFIG(scrollarea)
