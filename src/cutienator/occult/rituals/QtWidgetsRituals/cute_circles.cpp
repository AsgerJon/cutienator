//  Written by hand on 2026-12-23, whole, and kept by hand (the ledger's
//  P231): whether an item is another, or stands above it, in a tree or in a
//  scene. Given to that as a child it would close a circle, which Qt then
//  goes around for ever: it looks at neither.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/qgraphicsitem.h>
#include <QtWidgets/qtreewidget.h>

extern "C" Q_DECL_EXPORT
bool ritual_cute_row_is_above(
    const QTreeWidgetItem *above, const QTreeWidgetItem *below) {
  for (; below; below = below->parent())
    if (below == above)
      return true;
  return false;
}

extern "C" Q_DECL_EXPORT
bool ritual_cute_item_is_above(
    const QGraphicsItem *above, const QGraphicsItem *below) {
  for (; below; below = below->parentItem())
    if (below == above)
      return true;
  return false;
}

//  Gives how many items stand above one.
extern "C" Q_DECL_EXPORT
int ritual_cute_item_depth(const QGraphicsItem *item) {
  int depth = 0;
  while ((item = item->parentItem()))
    ++depth;
  return depth;
}
