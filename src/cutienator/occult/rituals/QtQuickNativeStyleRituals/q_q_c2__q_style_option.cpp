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

#include <QtCore/qrect.h>
#include <QtGui/qfontmetrics.h>
#include <QtGui/qpalette.h>

//  reads the data member int QQC2::QStyleOption::version
extern "C" Q_DECL_EXPORT
int ritual_get_4QQC212QStyleOption7version(QQC2::QStyleOption *self) {
  return self->version;
}

//  writes the data member int QQC2::QStyleOption::version
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC212QStyleOption7version(
    QQC2::QStyleOption *self,
    int value) {
  self->version = value;
}

//  reads the data member int QQC2::QStyleOption::type
extern "C" Q_DECL_EXPORT
int ritual_get_4QQC212QStyleOption4type(QQC2::QStyleOption *self) {
  return self->type;
}

//  writes the data member int QQC2::QStyleOption::type
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC212QStyleOption4type(
    QQC2::QStyleOption *self,
    int value) {
  self->type = value;
}

//  reads the data member QStyle::State QQC2::QStyleOption::state
extern "C" Q_DECL_EXPORT
int ritual_get_4QQC212QStyleOption5state(QQC2::QStyleOption *self) {
  return static_cast<int>(self->state.toInt());
}

//  writes the data member QStyle::State QQC2::QStyleOption::state
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC212QStyleOption5state(
    QQC2::QStyleOption *self,
    int value) {
  self->state = QFlags<QQC2::QStyle::StateFlag>::fromInt(value);
}

//  reads the data member Qt::LayoutDirection QQC2::QStyleOption::direction
extern "C" Q_DECL_EXPORT
Qt::LayoutDirection ritual_get_4QQC212QStyleOption9direction(
    QQC2::QStyleOption *self) {
  return self->direction;
}

//  writes the data member Qt::LayoutDirection QQC2::QStyleOption::direction
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC212QStyleOption9direction(
    QQC2::QStyleOption *self,
    Qt::LayoutDirection value) {
  self->direction = value;
}

//  reads the data member QRect QQC2::QStyleOption::rect
extern "C" Q_DECL_EXPORT
QRect *ritual_get_4QQC212QStyleOption4rect(QQC2::QStyleOption *self) {
  return &self->rect;
}

//  writes the data member QRect QQC2::QStyleOption::rect
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC212QStyleOption4rect(
    QQC2::QStyleOption *self,
    const QRect *value) {
  self->rect = *value;
}

//  reads the data member QFontMetrics QQC2::QStyleOption::fontMetrics
extern "C" Q_DECL_EXPORT
QFontMetrics *ritual_get_4QQC212QStyleOption11fontMetrics(
    QQC2::QStyleOption *self) {
  return &self->fontMetrics;
}

//  writes the data member QFontMetrics QQC2::QStyleOption::fontMetrics
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC212QStyleOption11fontMetrics(
    QQC2::QStyleOption *self,
    const QFontMetrics *value) {
  self->fontMetrics = *value;
}

//  reads the data member QPalette QQC2::QStyleOption::palette
extern "C" Q_DECL_EXPORT
QPalette *ritual_get_4QQC212QStyleOption7palette(QQC2::QStyleOption *self) {
  return &self->palette;
}

//  writes the data member QPalette QQC2::QStyleOption::palette
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC212QStyleOption7palette(
    QQC2::QStyleOption *self,
    const QPalette *value) {
  self->palette = *value;
}

//  reads the data member QObject * QQC2::QStyleOption::styleObject
extern "C" Q_DECL_EXPORT
QObject *ritual_get_4QQC212QStyleOption11styleObject(
    QQC2::QStyleOption *self) {
  return self->styleObject;
}

//  writes the data member QObject * QQC2::QStyleOption::styleObject
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC212QStyleOption11styleObject(
    QQC2::QStyleOption *self,
    QObject *value) {
  self->styleObject = value;
}

//  reads the data member QQuickItem * QQC2::QStyleOption::control
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_get_4QQC212QStyleOption7control(
    QQC2::QStyleOption *self) {
  return self->control;
}

//  writes the data member QQuickItem * QQC2::QStyleOption::control
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC212QStyleOption7control(
    QQC2::QStyleOption *self,
    QQuickItem *value) {
  self->control = value;
}

//  reads the data member QWindow * QQC2::QStyleOption::window
extern "C" Q_DECL_EXPORT
QWindow *ritual_get_4QQC212QStyleOption6window(QQC2::QStyleOption *self) {
  return self->window;
}

//  writes the data member QWindow * QQC2::QStyleOption::window
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC212QStyleOption6window(
    QQC2::QStyleOption *self,
    QWindow *value) {
  self->window = value;
}
