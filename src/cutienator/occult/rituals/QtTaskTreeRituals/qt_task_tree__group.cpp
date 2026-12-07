//  Written by dev_tooling.RitualGenerator from the records of
//  QtTaskTree/qtasktree.h, Qt 6.12.0. Changes made here are lost.
//  Edited by hand on 2026-12-06: ritual_cute_on_group_setup, for
//  Group.onGroupSetup, ritual_cute_on_group_done, for Group.onGroupDone,
//  and ritual_cute_group_item_drop, for the item the two give. Edited
//  by hand on 2026-12-07: the comment of ritual_cute_group_item_drop
//  says that GroupItem names it now.
#include <QtTaskTree/qtasktree.h>
#include <QtTaskTree/QtTaskTree>
#include <memory>

//  QtTaskTree::Group::Group(const GroupItems &children)
extern "C" Q_DECL_EXPORT
QtTaskTree::Group *ritual_ZN10QtTaskTree5GroupC1ERK5QListINS_9GroupItemEE(
    const QtTaskTree::GroupItems *children) {
  return new QtTaskTree::Group(*children);
}

//  QtTaskTree::Group::Group(std::initializer_list<GroupItem> children)
extern "C" Q_DECL_EXPORT
QtTaskTree::Group *ritual_ZN10QtTaskTree5GroupC1ESt16initializer_listINS_9GroupItemEE(
    const std::initializer_list<QtTaskTree::GroupItem> *children) {
  return new QtTaskTree::Group(*children);
}

//  QtTaskTree::Group::~Group()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtTaskTree5GroupD1Ev(QtTaskTree::Group *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtTaskTree::Group::Group(const QtTaskTree::Group &other)
extern "C" Q_DECL_EXPORT
QtTaskTree::Group *ritual_ZN10QtTaskTree5GroupC1ERKS0_(
    const QtTaskTree::Group *other) {
  return new QtTaskTree::Group(*other);
}

//  QtTaskTree::Group::onGroupSetup<Handler>(Handler &&handler), written by
//  hand on 2026-12-06, for Group.onGroupSetup: Qt's template with a functor
//  of C++ around two functions of C that Python hands over. Qt keeps the
//  functor in the item and in every copy of it, a recipe and a running task
//  tree among them, and calls it as a group holding the item starts: the
//  functor calls 'call' with 'key', and the number that gives is the
//  SetupResult. Python keeps its function as long: 'drop' is called with
//  'key' when the last copy of the functor goes. The shared pointer counts
//  the copies, as C++ copies a functor on its way in and with every item.
extern "C" Q_DECL_EXPORT
QtTaskTree::GroupItem *ritual_cute_on_group_setup(
    int (*call)(void *),
    void (*drop)(void *),
    void *key) {
  std::shared_ptr<void> held(key, drop);
  return new QtTaskTree::GroupItem(QtTaskTree::Group::onGroupSetup(
      [call, held]() {
        return static_cast<QtTaskTree::SetupResult>(call(held.get()));
      }));
}

//  QtTaskTree::Group::onGroupDone<Handler>(Handler &&handler, CallDone
//      callDone), written by hand on 2026-12-06, for Group.onGroupDone:
//  Qt's template with a functor of C++ around two functions of C that
//  Python hands over, kept and let go as that of
//  ritual_cute_on_group_setup. Qt calls the functor as a group holding the
//  item is done, where 'callDone' says so: it calls 'call' with 'key' and
//  the number of the DoneWith, and the number that gives is the
//  DoneResult.
extern "C" Q_DECL_EXPORT
QtTaskTree::GroupItem *ritual_cute_on_group_done(
    int (*call)(void *, int),
    void (*drop)(void *),
    void *key,
    int callDone) {
  std::shared_ptr<void> held(key, drop);
  return new QtTaskTree::GroupItem(QtTaskTree::Group::onGroupDone(
      [call, held](QtTaskTree::DoneWith result) {
        return static_cast<QtTaskTree::DoneResult>(
            call(held.get(), static_cast<int>(result)));
      },
      QFlags<QtTaskTree::CallDoneFlag>::fromInt(callDone)));
}

//  A QtTaskTree::GroupItem that ritual_cute_on_group_setup or
//  ritual_cute_on_group_done gave, written by hand on 2026-12-06: removes
//  it, when its cute object goes. The ritual file of GroupItem has no
//  ritual of '~GroupItem()'; the copy these two make for Python is
//  Python's own, and with it goes its copy of the functor. Since
//  2026-12-07 (by hand) the cute GroupItem names this ritual as its own,
//  so it removes as well every GroupItem Python makes, and the copies
//  the list of GroupItem gives.
extern "C" Q_DECL_EXPORT
void ritual_cute_group_item_drop(QtTaskTree::GroupItem *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QtTaskTree::Group, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtTaskTree_Group() {
  return new QMetaType(QMetaType::fromType<QtTaskTree::Group>());
}
