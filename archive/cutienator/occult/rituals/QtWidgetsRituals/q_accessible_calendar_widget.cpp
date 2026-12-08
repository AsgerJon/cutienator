//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qaccessiblewidgets_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(calendarwidget)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qaccessiblewidgets_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qaccessiblewidgets_p.h>
#include <QtGui/qabstracttextdocumentlayout.h>
#include <QtWidgets/qapplication.h>
#include <QtGui/qclipboard.h>
#include <QtGui/qtextdocument.h>
#include <QtGui/qtextobject.h>
#if QT_CONFIG(textedit)
#include <QtWidgets/qplaintextedit.h>
#include <QtWidgets/qtextedit.h>
#include <QtWidgets/private/qtextedit_p.h>
#endif
#include <QtCore/qtextboundaryfinder.h>
#if QT_CONFIG(scrollbar)
#include <QtWidgets/qscrollbar.h>
#endif
#include <QtCore/qdebug.h>
#include <QtWidgets/QApplication>
#if QT_CONFIG(stackedwidget)
#include <QtWidgets/QStackedWidget>
#endif
#if QT_CONFIG(toolbox)
#include <QtWidgets/QToolBox>
#endif
#if QT_CONFIG(mdiarea)
#include <QtWidgets/QMdiArea>
#include <QtWidgets/QMdiSubWindow>
#endif
#if QT_CONFIG(dialogbuttonbox)
#include <QtWidgets/QDialogButtonBox>
#endif
#include <limits.h>
#if QT_CONFIG(rubberband)
#include <QtWidgets/QRubberBand>
#endif
#if QT_CONFIG(textbrowser)
#include <QtWidgets/QTextBrowser>
#endif
#if QT_CONFIG(calendarwidget)
#include <QtWidgets/QCalendarWidget>
#endif
#if QT_CONFIG(itemviews)
#include <QtWidgets/QAbstractItemView>
#endif
#if QT_CONFIG(dockwidget)
#include <QtWidgets/QDockWidget>
#include <QtWidgets/private/qdockwidget_p.h>
#endif
#if QT_CONFIG(mainwindow)
#include <QtWidgets/QMainWindow>
#endif
#include <QtWidgets/QFocusFrame>
#if QT_CONFIG(menu)
#include <QtWidgets/QMenu>
#endif
#if QT_CONFIG(accessibility)
#include <QtGui/private/qaccessiblehelper_p.h>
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

//  from src/widgets/accessible/qaccessiblewidgets.cpp, line 510, as _ZNK25QAccessibleCalendarWidget10childCountEv
#if QT_CONFIG(accessibility)
#if QT_CONFIG(calendarwidget)
inline int QAccessibleCalendarWidget::childCount() const
{
   return calendarWidget()->isNavigationBarVisible() ? 2 : 1;
}
#endif  // QT_CONFIG(calendarwidget)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblewidgets.cpp, line 515, as _ZNK25QAccessibleCalendarWidget12indexOfChildEPK20QAccessibleInterface
#if QT_CONFIG(accessibility)
#if QT_CONFIG(calendarwidget)
inline int QAccessibleCalendarWidget::indexOfChild(const QAccessibleInterface *child) const
{
    if (!child || !child->object() || childCount() <= 0)
        return -1;
    if (qobject_cast<QAbstractItemView *>(child->object()))
        return childCount() - 1; // FIXME
    return 0;
}
#endif  // QT_CONFIG(calendarwidget)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblewidgets.cpp, line 524, as _ZNK25QAccessibleCalendarWidget5childEi
#if QT_CONFIG(accessibility)
#if QT_CONFIG(calendarwidget)
inline QAccessibleInterface *QAccessibleCalendarWidget::child(int index) const
{
    if (index < 0 || index >= childCount())
        return nullptr;

    if (childCount() > 1 && index == 0)
        return QAccessible::queryAccessibleInterface(navigationBar());

    return QAccessible::queryAccessibleInterface(calendarView());
}
#endif  // QT_CONFIG(calendarwidget)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblewidgets.cpp, line 504, as _ZN25QAccessibleCalendarWidgetC1EP7QWidget
#if QT_CONFIG(accessibility)
#if QT_CONFIG(calendarwidget)
inline QAccessibleCalendarWidget::QAccessibleCalendarWidget(QWidget *widget)
    : QAccessibleWidgetV2(widget, QAccessible::Table)
{
    Q_ASSERT(qobject_cast<QCalendarWidget *>(widget));
}
#endif  // QT_CONFIG(calendarwidget)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblewidgets.cpp, line 535, as _ZNK25QAccessibleCalendarWidget14calendarWidgetEv
#if QT_CONFIG(accessibility)
#if QT_CONFIG(calendarwidget)
inline QCalendarWidget *QAccessibleCalendarWidget::calendarWidget() const
{
    return static_cast<QCalendarWidget *>(object());
}
#endif  // QT_CONFIG(calendarwidget)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblewidgets.cpp, line 540, as _ZNK25QAccessibleCalendarWidget12calendarViewEv
#if QT_CONFIG(accessibility)
#if QT_CONFIG(calendarwidget)
inline QAbstractItemView *QAccessibleCalendarWidget::calendarView() const
{
    for (QObject *child : calendarWidget()->children()) {
        if (child->objectName() == "qt_calendar_calendarview"_L1)
            return static_cast<QAbstractItemView *>(child);
    }
    return nullptr;
}
#endif  // QT_CONFIG(calendarwidget)
#endif  // QT_CONFIG(accessibility)

//  from src/widgets/accessible/qaccessiblewidgets.cpp, line 549, as _ZNK25QAccessibleCalendarWidget13navigationBarEv
#if QT_CONFIG(accessibility)
#if QT_CONFIG(calendarwidget)
inline QWidget *QAccessibleCalendarWidget::navigationBar() const
{
    for (QObject *child : calendarWidget()->children()) {
        if (child->objectName() == "qt_calendar_navigationbar"_L1)
            return static_cast<QWidget *>(child);
    }
    return nullptr;
}
#endif  // QT_CONFIG(calendarwidget)
#endif  // QT_CONFIG(accessibility)
//  -----------------------------------------------------------------------

#if QT_CONFIG(accessibility)
#if QT_CONFIG(calendarwidget)
//  QAccessibleCalendarWidget::QAccessibleCalendarWidget(QWidget *widget)
extern "C" Q_DECL_EXPORT
QAccessibleCalendarWidget *ritual_ZN25QAccessibleCalendarWidgetC1EP7QWidget(
    QWidget *widget) {
  return new QAccessibleCalendarWidget(widget);
}
#endif  // QT_CONFIG(calendarwidget)
#endif  // QT_CONFIG(accessibility)

//  int QAccessibleCalendarWidget::childCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK25QAccessibleCalendarWidget10childCountEv(
    const QAccessibleCalendarWidget *self) {
  return self->childCount();
}

//  int QAccessibleCalendarWidget::indexOfChild(const QAccessibleInterface
//      *child) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK25QAccessibleCalendarWidget12indexOfChildEPK20QAccessibleInterface(
    const QAccessibleCalendarWidget *self,
    const QAccessibleInterface *child) {
  return self->indexOfChild(child);
}

//  QAccessibleInterface *QAccessibleCalendarWidget::child(int index) const
extern "C" Q_DECL_EXPORT
QAccessibleInterface *ritual_ZNK25QAccessibleCalendarWidget5childEi(
    const QAccessibleCalendarWidget *self,
    int index) {
  return self->child(index);
}

#if QT_CONFIG(accessibility)
#if QT_CONFIG(calendarwidget)
//  QCalendarWidget *QAccessibleCalendarWidget::calendarWidget() const
extern "C" Q_DECL_EXPORT
QCalendarWidget *ritual_ZNK25QAccessibleCalendarWidget14calendarWidgetEv(
    const QAccessibleCalendarWidget *self) {
  return self->calendarWidget();
}
#endif  // QT_CONFIG(calendarwidget)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(calendarwidget)
//  QAbstractItemView *QAccessibleCalendarWidget::calendarView() const
extern "C" Q_DECL_EXPORT
QAbstractItemView *ritual_ZNK25QAccessibleCalendarWidget12calendarViewEv(
    const QAccessibleCalendarWidget *self) {
  return self->calendarView();
}
#endif  // QT_CONFIG(calendarwidget)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(calendarwidget)
//  QWidget *QAccessibleCalendarWidget::navigationBar() const
extern "C" Q_DECL_EXPORT
QWidget *ritual_ZNK25QAccessibleCalendarWidget13navigationBarEv(
    const QAccessibleCalendarWidget *self) {
  return self->navigationBar();
}
#endif  // QT_CONFIG(calendarwidget)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(calendarwidget)
//  int QAccessibleCalendarWidget::childCount() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK25QAccessibleCalendarWidget10childCountEv(
    const QAccessibleCalendarWidget *self) {
  return self->QAccessibleCalendarWidget::childCount();
}
#endif  // QT_CONFIG(calendarwidget)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(calendarwidget)
//  int QAccessibleCalendarWidget::indexOfChild(const QAccessibleInterface
//      *child) const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK25QAccessibleCalendarWidget12indexOfChildEPK20QAccessibleInterface(
    const QAccessibleCalendarWidget *self,
    const QAccessibleInterface *child) {
  return self->QAccessibleCalendarWidget::indexOfChild(child);
}
#endif  // QT_CONFIG(calendarwidget)
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
#if QT_CONFIG(calendarwidget)
//  QAccessibleInterface *QAccessibleCalendarWidget::child(int index) const
extern "C" Q_DECL_EXPORT
QAccessibleInterface *ritual_own_ZNK25QAccessibleCalendarWidget5childEi(
    const QAccessibleCalendarWidget *self,
    int index) {
  return self->QAccessibleCalendarWidget::child(index);
}
#endif  // QT_CONFIG(calendarwidget)
#endif  // QT_CONFIG(accessibility)

#endif  // QT_CONFIG(calendarwidget)
#endif  // QT_CONFIG(accessibility)
#endif  // QT_CONFIG(accessibility)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
#if QT_CONFIG(calendarwidget)

//  the QMetaType of QAccessibleCalendarWidget, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAccessibleCalendarWidget() {
  return new QMetaType(QMetaType::fromType<QAccessibleCalendarWidget>());
}

#endif  // QT_CONFIG(calendarwidget)
#endif  // QT_CONFIG(accessibility)
#endif  // QT_CONFIG(accessibility)
