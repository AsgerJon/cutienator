//  Whether a tree is at a row it may draw. Written by hand on 2026-12-23,
//  whole, and kept by hand (the ledger's P247); see
//  bin/dev_tooling/by_hand.txt.
//
//  'QTreeView::drawRow' and 'QTreeView::drawBranches' read the row Qt is at,
//  a number 'drawTree' keeps, without a look. As a tree is painted that is
//  the row being drawn. Between two paintings it is the one drawn last, which
//  may be gone, and in a tree with no rows there is none: a program that
//  called one of them then ended.
#include <QtWidgets/qtwidgetsglobal.h>
#if QT_CONFIG(treeview)
#include <QtCore/qabstractitemmodel.h>
#include <QtGui/qpainter.h>
#include <QtGui/qregion.h>
#include <QtWidgets/qtreeview.h>
#include <algorithm>
#include <vector>

//  The trees that are drawing a row right now, the innermost last: a delegate
//  of one may paint another. 'CuteQTreeView' and 'CuteQTreeWidget' note it.
static std::vector<const QTreeView *> cuteTreesAtARow;

void cuteTreeBeginsRow(const QTreeView *tree) {
  cuteTreesAtARow.push_back(tree);
}

void cuteTreeEndsRow() { cuteTreesAtARow.pop_back(); }

//  Only a class built on QTreeView may call 'drawTree'.
struct CuteTreeDrawing : QTreeView {
  using QTreeView::drawTree;
};

//  Says whether the first row that is not hidden is laid out, in the first
//  column that is not: Qt has a rectangle for that then, and none before.
static bool cuteHasFirstRow(const QTreeView *tree) {
  const QAbstractItemModel *model = tree->model();
  if (!model) return false;
  const QModelIndex root = tree->rootIndex();
  int column = 0;
  while (column < model->columnCount(root) && tree->isColumnHidden(column)) {
    ++column;
  }
  for (int row = 0; row < model->rowCount(root); ++row) {
    if (tree->isRowHidden(row, root)) continue;
    const QModelIndex first = model->index(row, column, root);
    return tree->QTreeView::visualRect(first).height() > 0;
  }
  return false;
}

//  Says whether there is a row for these two to read, on behalf of a program
//  that is about to call one of them. Outside of a painting Qt is taken to
//  the first row, by a painting of no region at all.
extern "C" Q_DECL_EXPORT
bool ritual_cute_tree_has_row(const QTreeView *tree) {
  if (std::find(cuteTreesAtARow.begin(), cuteTreesAtARow.end(), tree)
      != cuteTreesAtARow.end()) {
    return true;
  }
  if (!cuteHasFirstRow(tree)) return false;
  QPainter onNothing;
  static_cast<const CuteTreeDrawing *>(tree)->drawTree(&onNothing, QRegion());
  return true;
}
#endif  // QT_CONFIG(treeview)
