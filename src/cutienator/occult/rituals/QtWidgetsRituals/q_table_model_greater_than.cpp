//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qtablewidget_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/6.12.0/QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(tablewidget)
#if QT_CONFIG(tablewidget)
#include <QtWidgets/6.12.0/QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/6.12.0/QtWidgets/private/qtablewidget_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool QTableModelGreaterThan::operator()(QTableWidgetItem *i1,
//      QTableWidgetItem *i2) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK22QTableModelGreaterThanclEP16QTableWidgetItemS1_(
    const QTableModelGreaterThan *self,
    QTableWidgetItem *i1,
    QTableWidgetItem *i2) {
  return self->operator()(i1, i2);
}

//  QTableModelGreaterThan::~QTableModelGreaterThan()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QTableModelGreaterThanD1Ev(QTableModelGreaterThan *self) {
  delete self;
}

#endif  // QT_CONFIG(tablewidget)
#endif  // QT_CONFIG(tablewidget)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(tablewidget)
#if QT_CONFIG(tablewidget)

//  QTableModelGreaterThan::QTableModelGreaterThan()
extern "C" Q_DECL_EXPORT
QTableModelGreaterThan *ritual_ZN22QTableModelGreaterThanC1Ev() {
  return new QTableModelGreaterThan();
}

//  QTableModelGreaterThan::QTableModelGreaterThan(const
//      QTableModelGreaterThan &other)
extern "C" Q_DECL_EXPORT
QTableModelGreaterThan *ritual_ZN22QTableModelGreaterThanC1ERKS_(
    const QTableModelGreaterThan *other) {
  return new QTableModelGreaterThan(*other);
}

#endif  // QT_CONFIG(tablewidget)
#endif  // QT_CONFIG(tablewidget)
