//  Written by hand on 2026-12-23, whole, and kept by hand (the ledger's
//  P223): how Python is told that Qt has removed an object that is no
//  QObject, as the scene removes its items and a list its rows. Qt tells
//  nobody. One Python makes is of a Cute++ class, though, whose destructor
//  calls 'cuteEndOfQtWidgets'; each ritual file of such a class declares
//  that. See 'Ugly.noteEnd'.
//
//  An item Qt makes itself, as 'QListWidget::addItem(text)' does, is of
//  Qt's own class, and its destructor tells nobody. It is made to tell as
//  the program first holds it, by 'cuteHaveTell'. What C++ runs for a
//  virtual function of an object, its destructor among them, stands in the
//  table the first bytes of the object give the address of. So the item is
//  given the table of a class built on its own that has another destructor
//  and nothing else: whoever deletes it, wherever it is by then, deletes it
//  by that one.
#include <QtCore/qhash.h>
#include <QtCore/qlist.h>
#include <QtCore/qpointer.h>
#include <QtWidgets/qgraphicsitem.h>
#include <QtWidgets/qgraphicsscene.h>
#include <QtWidgets/qlayout.h>
#include <QtWidgets/qlistwidget.h>
#include <QtWidgets/qtablewidget.h>
#include <QtWidgets/qtreewidget.h>
#include <atomic>
#include <cstring>
#include <typeinfo>

//  The function of Python that is told the address of what goes, or null.
typedef void (*CuteEndCall)(const void *);
static std::atomic<void *> cuteEndCall{nullptr};

//  The function of QtCore that is told of an item which is inside of an
//  index the program has, or null: by hand on 2026-12-23 (the ledger's
//  P237); see cute_kept_indexes.cpp.
static std::atomic<void *> cuteIndexCall{nullptr};

static void cuteEndInIndexes(const void *object) {
  if (void *call = cuteIndexCall.load())
    reinterpret_cast<CuteEndCall>(call)(object);
}

#if QT_CONFIG(graphicsview)
//  By hand on 2026-12-24 (the ledger's P281 and P280); see
//  cute_scene_index.cpp and cute_layout_parents.cpp.
void cuteForgetBounds(const void *item);
void cuteLayoutItemGoes(const void *object);
#endif  // QT_CONFIG(graphicsview)

//  Tells Python that an object goes.
void cuteEndOfQtWidgets(const void *object) {
  cuteEndInIndexes(object);
#if QT_CONFIG(graphicsview)
  cuteForgetBounds(object);
  cuteLayoutItemGoes(object);
#endif  // QT_CONFIG(graphicsview)
  if (void *call = cuteEndCall.load())
    reinterpret_cast<CuteEndCall>(call)(object);
}

//  Takes the function of Python to tell, or null for none any more, as
//  Python ends.
extern "C" Q_DECL_EXPORT
void ritual_cute_tell_ends(void *call) { cuteEndCall.store(call); }

//  Whether an item is of a Cute++ class; see its ritual file.
bool cuteTellsEnd(const QListWidgetItem *item);
bool cuteTellsEnd(const QTableWidgetItem *item);
bool cuteTellsEnd(const QTreeWidgetItem *item);
bool cuteTellsEnd(const QLayoutItem *item);
bool cuteTellsEnd(const QWidgetItem *item);
bool cuteTellsEnd(const QWidgetItemV2 *item);
bool cuteTellsEnd(const QSpacerItem *item);

//  By hand on 2026-12-23 (the ledger's P227): the widget of a layout item is
//  watched while the item is there; see cute_layout_items.cpp.
void cuteNoteWidget(QWidgetItem *item, bool anew);
void cuteForgetWidget(const QWidgetItem *item);

namespace {

//  What else ends with an item: the watch on the widget of one for a widget.
void cuteEndBeside(const QWidgetItem *item) { cuteForgetWidget(item); }
void cuteEndBeside(const void *) {}

//  A class of Qt whose objects tell of their end, and that has nothing else.
template <typename Item>
class CuteTelling final : public Item {
public:
  using Item::Item;
  ~CuteTelling() override {
    cuteEndBeside(this);
    cuteEndOfQtWidgets(this);
  }
};

//  The same for an item Python has no cute object of: only the indexes it
//  is inside of are told.
template <typename Item>
class CuteQuiet final : public Item {
public:
  using Item::Item;
  ~CuteQuiet() override { cuteEndInIndexes(this); }
};

//  Gives an item the table of a class built on its own that has another
//  destructor alone. 'made' is what an item of the class is made with,
//  once, for its table.
template <typename Telling, typename Item, typename... Made>
void cuteGiveTable(Item *item, Made... made) {
  static_assert(sizeof(Telling) == sizeof(Item));
  static void *const table = [&] {
    Telling one(made...);
    void *found = nullptr;
    std::memcpy(&found, static_cast<void *>(&one), sizeof(found));
    return found;
  }();
  std::memcpy(static_cast<void *>(item), &table, sizeof(table));
}

//  Has an item Qt made tell of its end from here on, and says whether it
//  does: one of a class C++ code built on the class of Qt is left as it is.
template <typename Item, typename... Made>
bool cuteHaveTell(Item *item, Made... made) {
  if (typeid(*item) == typeid(CuteTelling<Item>))
    return true;
  if (typeid(*item) != typeid(Item) &&
      typeid(*item) != typeid(CuteQuiet<Item>))
    return false;
  cuteGiveTable<CuteTelling<Item>>(item, made...);
  return true;
}

//  The same for an item for a widget, whose widget is watched from here on.
template <typename Item>
bool cuteHaveTellOfWidget(Item *item) {
  if (cuteTellsEnd(item))
    return true;
  if (!item->widget() || !cuteHaveTell(item, item->widget()))
    return false;
  cuteNoteWidget(item, false);
  return true;
}

}  // namespace

extern "C" Q_DECL_EXPORT
bool ritual_cute_have_tell_QListWidgetItem(QListWidgetItem *item) {
  return cuteTellsEnd(item) || cuteHaveTell(item);
}

extern "C" Q_DECL_EXPORT
bool ritual_cute_have_tell_QTableWidgetItem(QTableWidgetItem *item) {
  return cuteTellsEnd(item) || cuteHaveTell(item);
}

//  Has an item tell the indexes it is inside of, and says whether it does;
//  by hand on 2026-12-23 (the ledger's P237).
static bool cuteTellIndexes(void *inside) {
  auto *item = static_cast<QTreeWidgetItem *>(inside);
  if (cuteTellsEnd(item) ||
      typeid(*item) == typeid(CuteTelling<QTreeWidgetItem>) ||
      typeid(*item) == typeid(CuteQuiet<QTreeWidgetItem>))
    return true;
  if (typeid(*item) != typeid(QTreeWidgetItem))
    return false;
  cuteGiveTable<CuteQuiet<QTreeWidgetItem>>(item);
  return true;
}

//  Takes what such an item is to call, and gives what has one do so; see
//  'ritual_cute_index_join' in cute_kept_indexes.cpp.
extern "C" Q_DECL_EXPORT
void *ritual_cute_join_indexes(void *call) {
  cuteIndexCall.store(call);
  return reinterpret_cast<void *>(&cuteTellIndexes);
}

extern "C" Q_DECL_EXPORT
bool ritual_cute_have_tell_QTreeWidgetItem(QTreeWidgetItem *item) {
  return cuteTellsEnd(item) || cuteHaveTell(item);
}

//  The same for every item of a list Qt gave; see 'QList._guardGiven'.
extern "C" Q_DECL_EXPORT
void ritual_cute_list_tells_QListWidgetItem(
    const QList<QListWidgetItem *> *items) {
  for (QListWidgetItem *item : *items)
    if (item)
      ritual_cute_have_tell_QListWidgetItem(item);
}

//  The same for every item of a list Qt gave; see 'QList._guardGiven'.
extern "C" Q_DECL_EXPORT
void ritual_cute_list_tells_QTableWidgetItem(
    const QList<QTableWidgetItem *> *items) {
  for (QTableWidgetItem *item : *items)
    if (item)
      ritual_cute_have_tell_QTableWidgetItem(item);
}

//  The same for every item of a list Qt gave; see 'QList._guardGiven'.
extern "C" Q_DECL_EXPORT
void ritual_cute_list_tells_QTreeWidgetItem(
    const QList<QTreeWidgetItem *> *items) {
  for (QTreeWidgetItem *item : *items)
    if (item)
      ritual_cute_have_tell_QTreeWidgetItem(item);
}

//  An item of a scene that Qt makes itself, as a line of a chart, of one of
//  its public classes. One of a class it keeps to itself does not tell: see
//  'SoughtUgly'. Neither does a QGraphicsObject, which a QPointer watches. One
//  of a Cute++ class does; their names all begin alike.
extern "C" Q_DECL_EXPORT
bool ritual_cute_have_tell_QGraphicsItem(QGraphicsItem *item) {
  if (std::strstr(typeid(*item).name(), "CuteQGraphics"))
    return true;
  if (auto *one = dynamic_cast<QGraphicsRectItem *>(item))
    return cuteHaveTell(one);
  if (auto *one = dynamic_cast<QGraphicsEllipseItem *>(item))
    return cuteHaveTell(one);
  if (auto *one = dynamic_cast<QGraphicsPathItem *>(item))
    return cuteHaveTell(one);
  if (auto *one = dynamic_cast<QGraphicsPolygonItem *>(item))
    return cuteHaveTell(one);
  if (auto *one = dynamic_cast<QGraphicsLineItem *>(item))
    return cuteHaveTell(one);
  if (auto *one = dynamic_cast<QGraphicsPixmapItem *>(item))
    return cuteHaveTell(one);
  if (auto *one = dynamic_cast<QGraphicsSimpleTextItem *>(item))
    return cuteHaveTell(one);
  if (auto *one = dynamic_cast<QGraphicsItemGroup *>(item))
    return cuteHaveTell(one);
  return false;
}

//  Whether an item is still in a scene, by its address alone, for one that
//  does not tell; see 'SoughtUgly'.
extern "C" Q_DECL_EXPORT
bool ritual_cute_scene_item_is_there(
    const QGraphicsScene *scene, const QGraphicsItem *item, int) {
  return scene->items().contains(const_cast<QGraphicsItem *>(item));
}

//  Watches the items of a list that are QObjects, as cute_guards.cpp of
//  QtCore does, by the addresses the list has, those of their QGraphicsItem;
//  every other tells of its end. Null where there is none to watch.
struct CuteItemGuard {
  QHash<const void *, QPointer<QObject>> held;
};

extern "C" Q_DECL_EXPORT
CuteItemGuard *ritual_cute_guard_items(
    const QList<QGraphicsItem *> *items) {
  CuteItemGuard *guard = nullptr;
  for (QGraphicsItem *item : *items) {
    if (!item)
      continue;
    if (QGraphicsObject *object = item->toGraphicsObject()) {
      if (!guard)
        guard = new CuteItemGuard;
      guard->held.insert(item, QPointer<QObject>(object));
    } else {
      ritual_cute_have_tell_QGraphicsItem(item);
    }
  }
  return guard;
}

extern "C" Q_DECL_EXPORT
bool ritual_cute_guard_gone(const CuteItemGuard *guard, const void *item) {
  const auto found = guard->held.constFind(item);
  return found != guard->held.constEnd() && found->isNull();
}

extern "C" Q_DECL_EXPORT
bool ritual_cute_guard_any_gone(const CuteItemGuard *guard) {
  for (const QPointer<QObject> &each : guard->held)
    if (each.isNull())
      return true;
  return false;
}

extern "C" Q_DECL_EXPORT
void ritual_cute_guard_drop(CuteItemGuard *guard) { delete guard; }

//  An item of a layout is of one of three classes of Qt. Of the two for a
//  widget each is made with that. A toolbar and a main window have classes
//  of their own, which do not tell: see 'SoughtUgly'.
extern "C" Q_DECL_EXPORT
bool ritual_cute_have_tell_QLayoutItem(QLayoutItem *item) {
  if (auto *spacer = dynamic_cast<QSpacerItem *>(item))
    return cuteTellsEnd(spacer) || cuteHaveTell(spacer, 0, 0);
  if (auto *lasting = dynamic_cast<QWidgetItemV2 *>(item))
    return cuteHaveTellOfWidget(lasting);
  if (auto *widget = dynamic_cast<QWidgetItem *>(item))
    return cuteHaveTellOfWidget(widget);
  return cuteTellsEnd(item);
}

//  Whether an item is still in a layout, by its address alone, for one that
//  does not tell; see 'SoughtUgly'.
extern "C" Q_DECL_EXPORT
bool ritual_cute_layout_item_is_there(
    const QLayout *layout, const QLayoutItem *item, int) {
  for (int i = 0; const QLayoutItem *each = layout->itemAt(i); ++i)
    if (each == item)
      return true;
  return false;
}

//  Whether an item of a scene is being removed or being made: 'QGraphicsItem'
//  is abstract, so an object is of that very class only while its destructor
//  or its constructor runs. The first tells the scene and its slots about the
//  item once more, the second tells its parent.
extern "C" Q_DECL_EXPORT
bool ritual_cute_graphics_item_is_bare(const QGraphicsItem *item) {
  return typeid(*item) == typeid(QGraphicsItem);
}

//  Gives the QObject of an item that is a QGraphicsObject, while that is being
//  made: asked by 'toGraphicsObject' it does not know yet that it is one.
extern "C" Q_DECL_EXPORT
QObject *ritual_cute_object_of_item(QGraphicsItem *item) {
  return static_cast<QGraphicsObject *>(item);
}
