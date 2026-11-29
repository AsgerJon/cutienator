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

//  bool QTableModelLessThan::operator()(QTableWidgetItem *i1,
//      QTableWidgetItem *i2) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QTableModelLessThanclEP16QTableWidgetItemS1_(
    const QTableModelLessThan *self,
    QTableWidgetItem *i1,
    QTableWidgetItem *i2) {
  return self->operator()(i1, i2);
}

//  QTableModelLessThan::~QTableModelLessThan()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QTableModelLessThanD1Ev(QTableModelLessThan *self) {
  delete self;
}

#endif  // QT_CONFIG(tablewidget)
#endif  // QT_CONFIG(tablewidget)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(tablewidget)
#if QT_CONFIG(tablewidget)

//  QTableModelLessThan::QTableModelLessThan()
extern "C" Q_DECL_EXPORT
QTableModelLessThan *ritual_ZN19QTableModelLessThanC1Ev() {
  return new QTableModelLessThan();
}

//  QTableModelLessThan::QTableModelLessThan(const QTableModelLessThan
//      &other)
extern "C" Q_DECL_EXPORT
QTableModelLessThan *ritual_ZN19QTableModelLessThanC1ERKS_(
    const QTableModelLessThan *other) {
  return new QTableModelLessThan(*other);
}

#endif  // QT_CONFIG(tablewidget)
#endif  // QT_CONFIG(tablewidget)
