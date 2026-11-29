//  Written by dev_tooling.RitualGenerator from the records of QtQuickNativeS
//  tyle/6.12.0/QtQuickNativeStyle/private/qqc2qstyleoption_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25: the whole file now stands under
//  the condition Qt builds this module under (macOS and Windows
//  only, as quickcontrols/CMakeLists.txt says), as the module
//  and its global header are not there on Linux. Kept as it is
//  when the generator runs again.
#include <QtCore/qglobal.h>
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#if defined(Q_OS_MACOS) || defined(Q_OS_WIN)
#include <QtQuickNativeStyle/QtQuickNativeStyle>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qqc2qstyleoption_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

#endif  // defined(Q_OS_MACOS) || defined(Q_OS_WIN)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>

//  QStyleOptionDockWidget &QQC2::QStyleOptionDockWidget::operator=(const
//      QStyleOptionDockWidget &a0)
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionDockWidget *ritual_ZN4QQC222QStyleOptionDockWidgetaSERKS0_(
    QQC2::QStyleOptionDockWidget *self,
    const QQC2::QStyleOptionDockWidget *a0) {
  return &(self->operator=(*a0));
}

//  reads the data member QString QQC2::QStyleOptionDockWidget::title
extern "C" Q_DECL_EXPORT
QString *ritual_get_4QQC222QStyleOptionDockWidget5title(
    QQC2::QStyleOptionDockWidget *self) {
  return new QString(self->title);
}

//  writes the data member QString QQC2::QStyleOptionDockWidget::title
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC222QStyleOptionDockWidget5title(
    QQC2::QStyleOptionDockWidget *self,
    const QString *value) {
  self->title = *value;
}

//  reads the data member bool QQC2::QStyleOptionDockWidget::closable
extern "C" Q_DECL_EXPORT
bool ritual_get_4QQC222QStyleOptionDockWidget8closable(
    QQC2::QStyleOptionDockWidget *self) {
  return self->closable;
}

//  writes the data member bool QQC2::QStyleOptionDockWidget::closable
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC222QStyleOptionDockWidget8closable(
    QQC2::QStyleOptionDockWidget *self,
    bool value) {
  self->closable = value;
}

//  reads the data member bool QQC2::QStyleOptionDockWidget::movable
extern "C" Q_DECL_EXPORT
bool ritual_get_4QQC222QStyleOptionDockWidget7movable(
    QQC2::QStyleOptionDockWidget *self) {
  return self->movable;
}

//  writes the data member bool QQC2::QStyleOptionDockWidget::movable
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC222QStyleOptionDockWidget7movable(
    QQC2::QStyleOptionDockWidget *self,
    bool value) {
  self->movable = value;
}

//  reads the data member bool QQC2::QStyleOptionDockWidget::floatable
extern "C" Q_DECL_EXPORT
bool ritual_get_4QQC222QStyleOptionDockWidget9floatable(
    QQC2::QStyleOptionDockWidget *self) {
  return self->floatable;
}

//  writes the data member bool QQC2::QStyleOptionDockWidget::floatable
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC222QStyleOptionDockWidget9floatable(
    QQC2::QStyleOptionDockWidget *self,
    bool value) {
  self->floatable = value;
}

//  reads the data member bool QQC2::QStyleOptionDockWidget::verticalTitleBar
extern "C" Q_DECL_EXPORT
bool ritual_get_4QQC222QStyleOptionDockWidget16verticalTitleBar(
    QQC2::QStyleOptionDockWidget *self) {
  return self->verticalTitleBar;
}

//  writes the data member bool
//      QQC2::QStyleOptionDockWidget::verticalTitleBar
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC222QStyleOptionDockWidget16verticalTitleBar(
    QQC2::QStyleOptionDockWidget *self,
    bool value) {
  self->verticalTitleBar = value;
}
