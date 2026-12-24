//  Written by hand on 2026-12-23, whole, and kept by hand (the ledger's
//  P231): whether an item is another, or stands above it, in a tree or in a
//  scene. Given to that as a child it would close a circle, which Qt then
//  goes around for ever: it looks at neither.
//
//  By hand on 2026-12-24 (P289): a QGraphicsObject is in two trees, that of
//  the items and that of the QObjects, and each takes along what is below it
//  as it goes. A circle may go through both.
#include <QtCore/qlist.h>
#include <QtCore/qobject.h>
#include <QtCore/qset.h>
#include <QtWidgets/qwidget.h>
#include <QtWidgets/qlayout.h>
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/qgraphicsitem.h>
#include <QtWidgets/qgraphicslayoutitem.h>
#include <QtWidgets/qtreewidget.h>
#include <utility>

namespace {

//  An object, an item, or what is both.
typedef std::pair<const QObject *, const QGraphicsItem *> CuteBoth;

CuteBoth bothOf(const QObject *object) {
  return {object, qobject_cast<const QGraphicsObject *>(object)};
}

CuteBoth bothOf(const QGraphicsItem *item) {
  return {item ? item->toGraphicsObject() : nullptr, item};
}

bool isAbove(const CuteBoth &above, const CuteBoth &below) {
  QList<CuteBoth> todo{below};
  QSet<const void *> seen;
  while (!todo.isEmpty()) {
    const auto [object, item] = todo.takeLast();
    if ((object && object == above.first) || (item && item == above.second))
      return true;
    const void *one = object ? static_cast<const void *>(object) : item;
    if (!one || seen.contains(one))
      continue;
    seen.insert(one);
    if (object && object->parent())
      todo.append(bothOf(object->parent()));
    if (item && item->parentItem())
      todo.append(bothOf(item->parentItem()));
  }
  return false;
}

}  // namespace

//  The same as 'ritual_cute_object_is_above' of QtCore, by both trees.
extern "C" Q_DECL_EXPORT
bool ritual_cute_object_is_above_all(
    const QObject *above, const QObject *below) {
  return isAbove(bothOf(above), bothOf(below));
}

//  Whether an item of a layout is another, or is what that one lies in.
extern "C" Q_DECL_EXPORT
bool ritual_cute_layout_item_is_above(
    const QGraphicsLayoutItem *above, const QGraphicsLayoutItem *below) {
  for (; below; below = below->parentLayoutItem())
    if (below == above)
      return true;
  return false;
}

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
  return isAbove(bothOf(above), bothOf(below));
}

//  Gives how many items stand above one.
extern "C" Q_DECL_EXPORT
int ritual_cute_item_depth(const QGraphicsItem *item) {
  int depth = 0;
  while ((item = item->parentItem()))
    ++depth;
  return depth;
}

//  Whether a layout, or one in it, has a widget that is the one given or has
//  it inside: 'setLayout' of that would put it inside of itself, and Qt goes
//  around for ever. By hand on 2026-12-24 (the ledger's P274).
extern "C" Q_DECL_EXPORT
bool ritual_cute_layout_has_room(QLayout *layout, QWidget *room) {
  for (int place = 0; place < layout->count(); ++place) {
    QLayoutItem *item = layout->itemAt(place);
    if (!item) continue;
    QWidget *widget = item->widget();
    if (widget && (widget == room || widget->isAncestorOf(room))) return true;
    QLayout *inner = item->layout();
    if (inner && inner != layout && ritual_cute_layout_has_room(inner, room))
      return true;
  }
  return false;
}
