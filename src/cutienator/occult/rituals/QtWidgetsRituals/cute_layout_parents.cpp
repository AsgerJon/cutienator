//  Written by hand on 2026-12-24, whole, and kept by hand (the ledger's
//  P280): what is in a layout of a scene hears that its parent has gone. Qt
//  keeps the address of the parent of each QGraphicsLayoutItem and says to
//  whoever writes a layout of their own that it has to take that back in its
//  destructor, which a class of Python has none of. The next use of the
//  item, or its own end, read freed memory.
//
//  Noted is what a program says by 'setParentLayoutItem' and by
//  'addChildLayoutItem'. The layouts of Qt take theirs back themselves. So is
//  the item of the scene a layout item draws by, which 'setGraphicsItem' says.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/qgraphicsanchorlayout.h>
#include <QtWidgets/qgraphicsgridlayout.h>
#include <QtWidgets/qgraphicslayout.h>
#include <QtWidgets/qgraphicslinearlayout.h>
#include <QtWidgets/qgraphicslayoutitem.h>
#include <QtWidgets/qgraphicswidget.h>
#include <QtCore/qhash.h>
#include <QtCore/qset.h>

#if QT_CONFIG(graphicsview)

namespace {

//  The parent of each, and every one among them. Never removed: the end of
//  these would come after that of Python.
struct CuteFamilies {
  QHash<QGraphicsLayoutItem *, const void *> parents;
  QHash<QGraphicsLayoutItem *, const void *> drawn;
  QSet<const void *> known;
};

CuteFamilies &cuteFamilies() {
  static auto *const families = new CuteFamilies;
  return *families;
}

}  // namespace

//  One of them goes, or anything else a Cute++ class stands for.
void cuteLayoutItemGoes(const void *object) {
  CuteFamilies &families = cuteFamilies();
  if (families.known.isEmpty() || !families.known.remove(object))
    return;
  auto &parents = families.parents;
  for (auto each = parents.begin(); each != parents.end();) {
    if (each.key() == object) {
      each = parents.erase(each);
    } else if (each.value() == object) {
      each.key()->setParentLayoutItem(nullptr);
      each = parents.erase(each);
    } else {
      ++each;
    }
  }
  auto &drawn = families.drawn;
  for (auto each = drawn.begin(); each != drawn.end();) {
    if (each.key() == object) {
      each = drawn.erase(each);
    } else if (each.value() == object) {
      each.key()->setGraphicsItem(nullptr);
      each = drawn.erase(each);
    } else {
      ++each;
    }
  }
}

//  Has the end of one heard: a QGraphicsWidget says so itself, and all else
//  Python makes by its destructor; see cute_ends.cpp.
static void cuteHearLayoutItem(QGraphicsLayoutItem *item) {
  CuteFamilies &families = cuteFamilies();
  if (families.known.contains(item))
    return;
  families.known.insert(item);
  QGraphicsItem *inside = item->graphicsItem();
  if (!inside || !inside->isWidget())
    return;
  auto *widget = static_cast<QGraphicsWidget *>(inside);
  if (static_cast<QGraphicsLayoutItem *>(widget) == item)
    QObject::connect(widget, &QObject::destroyed,
                     [item] { cuteLayoutItemGoes(item); });
}

//  Notes the parent an item was given just now.
void cuteNoteLayoutParent(QGraphicsLayoutItem *item) {
  QGraphicsLayoutItem *parent = item ? item->parentLayoutItem() : nullptr;
  if (!parent) {
    cuteFamilies().parents.remove(item);
    return;
  }
  cuteHearLayoutItem(item);
  cuteHearLayoutItem(parent);
  cuteFamilies().parents.insert(item, parent);
}

//  Says which class of Qt a layout item is of, as Qt hands each one out as a
//  QGraphicsLayoutItem or a QGraphicsLayout (the ledger's P282): 0 for none
//  of these.
extern "C" Q_DECL_EXPORT
int ritual_cute_graphics_layout_class(const QGraphicsLayoutItem *item) {
  if (dynamic_cast<const QGraphicsLinearLayout *>(item)) return 1;
  if (dynamic_cast<const QGraphicsGridLayout *>(item)) return 2;
  if (dynamic_cast<const QGraphicsAnchorLayout *>(item)) return 3;
  if (dynamic_cast<const QGraphicsLayout *>(item)) return 4;
  return 0;
}

//  The QGraphicsWidget a layout item is, or null for none.
extern "C" Q_DECL_EXPORT
QObject *ritual_cute_widget_of_layout_item(QGraphicsLayoutItem *item) {
  return dynamic_cast<QGraphicsWidget *>(item);
}

//  Notes the item of the scene a layout item was given just now.
void cuteNoteGraphicsItem(QGraphicsLayoutItem *item) {
  CuteFamilies &families = cuteFamilies();
  QGraphicsItem *drawn = item->graphicsItem();
  if (!drawn) {
    families.drawn.remove(item);
    return;
  }
  cuteHearLayoutItem(item);
  if (!families.known.contains(drawn)) {
    families.known.insert(drawn);
    if (const QGraphicsObject *object = drawn->toGraphicsObject())
      QObject::connect(object, &QObject::destroyed,
                       [drawn] { cuteLayoutItemGoes(drawn); });
  }
  families.drawn.insert(item, drawn);
}

#endif  // QT_CONFIG(graphicsview)
