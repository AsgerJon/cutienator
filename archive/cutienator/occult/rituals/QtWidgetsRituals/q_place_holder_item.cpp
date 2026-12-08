//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qdockarealayout_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(dockwidget)
#if QT_CONFIG(dockwidget)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qdockarealayout_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include "QtWidgets/qapplication.h"
#include "QtWidgets/qwidget.h"
#if QT_CONFIG(tabbar)
#include "QtWidgets/qtabbar.h"
#endif
#include "QtWidgets/qstyle.h"
#include "QtWidgets/qapplication.h"
#include "QtCore/qvariant.h"
#include <QtWidgets/private/qdockarealayout_p.h>
#include <QtWidgets/qdockwidget.h>
#include <QtWidgets/qmainwindow.h>
#include <QtWidgets/private/qmainwindowlayout_p.h>
#include <QtWidgets/private/qmenu_p.h>
#include <QtWidgets/private/qdockwidget_p.h>
#include <QtWidgets/private/qlayoutengine_p.h>
#if QT_CONFIG(toolbar)
#include <QtWidgets/qtoolbar.h>
#include <QtWidgets/private/qtoolbarlayout_p.h>
#endif
#include <QtGui/qpainter.h>
#include <QtWidgets/qstyleoption.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/widgets/widgets/qdockarealayout.cpp, line 52, as _ZN16QPlaceHolderItemC1EP7QWidget
inline QPlaceHolderItem::QPlaceHolderItem(QWidget *w)
{
    objectName = w->objectName();
    hidden = w->isHidden();
    window = w->isWindow();
    if (window)
        topLevelRect = w->geometry();
}
//  -----------------------------------------------------------------------

//  QPlaceHolderItem::QPlaceHolderItem()
extern "C" Q_DECL_EXPORT
QPlaceHolderItem *ritual_ZN16QPlaceHolderItemC1Ev() {
  return new QPlaceHolderItem();
}

//  QPlaceHolderItem::QPlaceHolderItem(QWidget *w)
extern "C" Q_DECL_EXPORT
QPlaceHolderItem *ritual_ZN16QPlaceHolderItemC1EP7QWidget(QWidget *w) {
  return new QPlaceHolderItem(w);
}

//  QPlaceHolderItem::~QPlaceHolderItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QPlaceHolderItemD1Ev(QPlaceHolderItem *self) {
  delete self;
}

#endif  // QT_CONFIG(dockwidget)
#endif  // QT_CONFIG(dockwidget)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(dockwidget)
#if QT_CONFIG(dockwidget)
#include <QtCore/qstring.h>
#include <QtCore/qrect.h>

//  QPlaceHolderItem::QPlaceHolderItem(const QPlaceHolderItem &other)
extern "C" Q_DECL_EXPORT
QPlaceHolderItem *ritual_ZN16QPlaceHolderItemC1ERKS_(
    const QPlaceHolderItem *other) {
  return new QPlaceHolderItem(*other);
}

//  reads the data member QString QPlaceHolderItem::objectName
extern "C" Q_DECL_EXPORT
QString *ritual_get_16QPlaceHolderItem10objectName(QPlaceHolderItem *self) {
  return new QString(self->objectName);
}

//  writes the data member QString QPlaceHolderItem::objectName
extern "C" Q_DECL_EXPORT
void ritual_set_16QPlaceHolderItem10objectName(
    QPlaceHolderItem *self,
    const QString *value) {
  self->objectName = *value;
}

//  reads the data member bool QPlaceHolderItem::hidden
extern "C" Q_DECL_EXPORT
bool ritual_get_16QPlaceHolderItem6hidden(QPlaceHolderItem *self) {
  return self->hidden;
}

//  writes the data member bool QPlaceHolderItem::hidden
extern "C" Q_DECL_EXPORT
void ritual_set_16QPlaceHolderItem6hidden(
    QPlaceHolderItem *self,
    bool value) {
  self->hidden = value;
}

//  reads the data member bool QPlaceHolderItem::window
extern "C" Q_DECL_EXPORT
bool ritual_get_16QPlaceHolderItem6window(QPlaceHolderItem *self) {
  return self->window;
}

//  writes the data member bool QPlaceHolderItem::window
extern "C" Q_DECL_EXPORT
void ritual_set_16QPlaceHolderItem6window(
    QPlaceHolderItem *self,
    bool value) {
  self->window = value;
}

//  reads the data member QRect QPlaceHolderItem::topLevelRect
extern "C" Q_DECL_EXPORT
QRect *ritual_get_16QPlaceHolderItem12topLevelRect(QPlaceHolderItem *self) {
  return &self->topLevelRect;
}

//  writes the data member QRect QPlaceHolderItem::topLevelRect
extern "C" Q_DECL_EXPORT
void ritual_set_16QPlaceHolderItem12topLevelRect(
    QPlaceHolderItem *self,
    const QRect *value) {
  self->topLevelRect = *value;
}

#endif  // QT_CONFIG(dockwidget)
#endif  // QT_CONFIG(dockwidget)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(dockwidget)
#if QT_CONFIG(dockwidget)

//  the QMetaType of QPlaceHolderItem, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPlaceHolderItem() {
  return new QMetaType(QMetaType::fromType<QPlaceHolderItem>());
}

#endif  // QT_CONFIG(dockwidget)
#endif  // QT_CONFIG(dockwidget)
