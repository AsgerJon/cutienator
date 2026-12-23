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
#include <QtWidgets/qgraphicsitem.h>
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

//  Tells Python that an object goes.
void cuteEndOfQtWidgets(const void *object) {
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

namespace {

//  A class of Qt whose objects tell of their end, and that has nothing else.
template <typename Item>
class CuteTelling final : public Item {
public:
  using Item::Item;
  ~CuteTelling() override { cuteEndOfQtWidgets(this); }
};

//  Has an item Qt made tell of its end from here on, and says whether it
//  does: one of a class C++ code built on the class of Qt is left as it is.
//  'made' is what an item of the class is made with, once, for its table.
template <typename Item, typename... Made>
bool cuteHaveTell(Item *item, Made... made) {
  static_assert(sizeof(CuteTelling<Item>) == sizeof(Item));
  if (typeid(*item) == typeid(CuteTelling<Item>))
    return true;
  if (typeid(*item) != typeid(Item))
    return false;
  static void *const table = [&] {
    CuteTelling<Item> one(made...);
    void *found = nullptr;
    std::memcpy(&found, static_cast<void *>(&one), sizeof(found));
    return found;
  }();
  std::memcpy(static_cast<void *>(item), &table, sizeof(table));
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

extern "C" Q_DECL_EXPORT
bool ritual_cute_have_tell_QTreeWidgetItem(QTreeWidgetItem *item) {
  return cuteTellsEnd(item) || cuteHaveTell(item);
}

//  An item of a layout is of one of three classes of Qt. Of the two for a
//  widget each is made with that. A toolbar and a main window have classes
//  of their own, which do not tell: see 'SoughtUgly'.
extern "C" Q_DECL_EXPORT
bool ritual_cute_have_tell_QLayoutItem(QLayoutItem *item) {
  if (auto *spacer = dynamic_cast<QSpacerItem *>(item))
    return cuteTellsEnd(spacer) || cuteHaveTell(spacer, 0, 0);
  if (auto *lasting = dynamic_cast<QWidgetItemV2 *>(item))
    return cuteTellsEnd(lasting) || (
        lasting->widget() && cuteHaveTell(lasting, lasting->widget()));
  if (auto *widget = dynamic_cast<QWidgetItem *>(item))
    return cuteTellsEnd(widget) || (
        widget->widget() && cuteHaveTell(widget, widget->widget()));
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

//  Whether an item of a scene is being removed: 'QGraphicsItem' is abstract,
//  so an object is of that very class only while its destructor runs, which
//  tells the scene and its slots about the item once more.
extern "C" Q_DECL_EXPORT
bool ritual_cute_graphics_item_is_going(const QGraphicsItem *item) {
  return typeid(*item) == typeid(QGraphicsItem);
}
