//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qcssparser_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(cssparser)
#if !defined(QT_NO_CSSPARSER)
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qcssparser_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qcolor.h>

//  QCss::ColorData::ColorData()
extern "C" Q_DECL_EXPORT
QCss::ColorData *ritual_ZN4QCss9ColorDataC1Ev() {
  return new QCss::ColorData();
}

//  QCss::ColorData::ColorData(const QColor &col)
extern "C" Q_DECL_EXPORT
QCss::ColorData *ritual_ZN4QCss9ColorDataC1ERK6QColor(const QColor *col) {
  return new QCss::ColorData(*col);
}

//  QCss::ColorData::ColorData(QPalette::ColorRole r)
extern "C" Q_DECL_EXPORT
QCss::ColorData *ritual_ZN4QCss9ColorDataC1EN8QPalette9ColorRoleE(
    QPalette::ColorRole r) {
  return new QCss::ColorData(r);
}

//  QCss::ColorData::~ColorData()
extern "C" Q_DECL_EXPORT
void ritual_ZN4QCss9ColorDataD1Ev(QCss::ColorData *self) {
  delete self;
}

#endif  // !defined(QT_NO_CSSPARSER)
#endif  // QT_CONFIG(cssparser)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(cssparser)
#if !defined(QT_NO_CSSPARSER)

//  QCss::ColorData::ColorData(const QCss::ColorData &other)
extern "C" Q_DECL_EXPORT
QCss::ColorData *ritual_ZN4QCss9ColorDataC1ERKS0_(
    const QCss::ColorData *other) {
  return new QCss::ColorData(*other);
}

//  reads the data member QColor QCss::ColorData::color
extern "C" Q_DECL_EXPORT
QColor *ritual_get_4QCss9ColorData5color(QCss::ColorData *self) {
  return &self->color;
}

//  writes the data member QColor QCss::ColorData::color
extern "C" Q_DECL_EXPORT
void ritual_set_4QCss9ColorData5color(
    QCss::ColorData *self,
    const QColor *value) {
  self->color = *value;
}

//  reads the data member QPalette::ColorRole QCss::ColorData::role
extern "C" Q_DECL_EXPORT
QPalette::ColorRole ritual_get_4QCss9ColorData4role(QCss::ColorData *self) {
  return self->role;
}

//  writes the data member QPalette::ColorRole QCss::ColorData::role
extern "C" Q_DECL_EXPORT
void ritual_set_4QCss9ColorData4role(
    QCss::ColorData *self,
    QPalette::ColorRole value) {
  self->role = value;
}

#endif  // !defined(QT_NO_CSSPARSER)
#endif  // QT_CONFIG(cssparser)
