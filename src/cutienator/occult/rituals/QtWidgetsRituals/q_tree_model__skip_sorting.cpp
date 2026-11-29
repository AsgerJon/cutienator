//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qtreewidget_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/6.12.0/QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(treewidget)
#if QT_CONFIG(treewidget)
#include <QtWidgets/6.12.0/QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/6.12.0/QtWidgets/private/qtreewidget_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QTreeModel::SkipSorting::SkipSorting(const QTreeModel *m)
extern "C" Q_DECL_EXPORT
QTreeModel::SkipSorting *ritual_ZN10QTreeModel11SkipSortingC1EPKS_(
    const QTreeModel *m) {
  return new QTreeModel::SkipSorting(m);
}

//  QTreeModel::SkipSorting::~SkipSorting()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTreeModel11SkipSortingD1Ev(QTreeModel::SkipSorting *self) {
  delete self;
}

#endif  // QT_CONFIG(treewidget)
#endif  // QT_CONFIG(treewidget)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(treewidget)
#if QT_CONFIG(treewidget)

//  QTreeModel::SkipSorting::SkipSorting(const QTreeModel::SkipSorting
//      &other)
extern "C" Q_DECL_EXPORT
QTreeModel::SkipSorting *ritual_ZN10QTreeModel11SkipSortingC1ERKS0_(
    const QTreeModel::SkipSorting *other) {
  return new QTreeModel::SkipSorting(*other);
}

//  reads the data member const QTreeModel *const
//      QTreeModel::SkipSorting::model
extern "C" Q_DECL_EXPORT
const QTreeModel *ritual_get_10QTreeModel11SkipSorting5model(
    QTreeModel::SkipSorting *self) {
  return self->model;
}

//  reads the data member const bool QTreeModel::SkipSorting::previous
extern "C" Q_DECL_EXPORT
bool ritual_get_10QTreeModel11SkipSorting8previous(
    QTreeModel::SkipSorting *self) {
  return self->previous;
}

#endif  // QT_CONFIG(treewidget)
#endif  // QT_CONFIG(treewidget)
