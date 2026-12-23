//  Written by hand on 2026-12-23, whole, and kept by hand (the ledger's
//  P223): how Python is told that Qt has removed an object that is no
//  QObject, as the scene removes its items and a list its rows. Qt tells
//  nobody. One Python makes is of a Cute++ class, though, whose destructor
//  calls 'cuteEndOfQtGui'; each ritual file of such a class declares that.
//  See 'Ugly.noteEnd'.
//
//  An item Qt makes itself, as 'QStandardItemModel::setData' does for an
//  empty cell, is of Qt's own class, and its destructor tells nobody. It is
//  made to tell as the program first holds it, by 'cuteHaveTell'. What C++ runs for a
//  virtual function of an object, its destructor among them, stands in the
//  table the first bytes of the object give the address of. So the item is
//  given the table of a class built on its own that has another destructor
//  and nothing else: whoever deletes it, wherever it is by then, deletes it
//  by that one.
#include <QtGui/qstandarditemmodel.h>
#include <QtGui/qundostack.h>
#include <atomic>
#include <cstring>
#include <typeinfo>

//  The function of Python that is told the address of what goes, or null.
typedef void (*CuteEndCall)(const void *);
static std::atomic<void *> cuteEndCall{nullptr};

//  Tells Python that an object goes.
void cuteEndOfQtGui(const void *object) {
  if (void *call = cuteEndCall.load())
    reinterpret_cast<CuteEndCall>(call)(object);
}

//  Takes the function of Python to tell, or null for none any more, as
//  Python ends.
extern "C" Q_DECL_EXPORT
void ritual_cute_tell_ends(void *call) { cuteEndCall.store(call); }

//  Whether an item is of a Cute++ class; see its ritual file.
bool cuteTellsEnd(const QStandardItem *item);
bool cuteTellsEnd(const QUndoCommand *item);

namespace {

//  A class of Qt whose objects tell of their end, and that has nothing else.
template <typename Item>
class CuteTelling final : public Item {
public:
  using Item::Item;
  ~CuteTelling() override { cuteEndOfQtGui(this); }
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
bool ritual_cute_have_tell_QStandardItem(QStandardItem *item) {
  return cuteTellsEnd(item) || cuteHaveTell(item);
}

//  The same for every item of a list Qt gave; see 'QList._guardGiven'.
extern "C" Q_DECL_EXPORT
void ritual_cute_list_tells_QStandardItem(
    const QList<QStandardItem *> *items) {
  for (QStandardItem *item : *items)
    if (item)
      ritual_cute_have_tell_QStandardItem(item);
}

//  As the one of 'QUndoStack::beginMacro'.
extern "C" Q_DECL_EXPORT
bool ritual_cute_have_tell_QUndoCommand(QUndoCommand *item) {
  return cuteTellsEnd(item) || cuteHaveTell(item);
}
