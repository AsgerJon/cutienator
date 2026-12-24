//  Written by hand on 2026-12-23, whole, and kept by hand (the ledger's
//  P227): a list of Qt, as that of 'QObject::children()', holds the bare
//  addresses of objects, and Qt may remove one before the program reads it.
//  A guard watches each of a list with a QPointer, all in one call, and says
//  which are gone. See 'QList._holdGiven'.
#include <QtCore/qabstractitemmodel.h>
#include <QtCore/qabstractproxymodel.h>
#include <QtCore/qconcatenatetablesproxymodel.h>
#include <QtCore/qhash.h>
#include <QtCore/qlist.h>
#include <QtCore/qobject.h>
#include <QtCore/qpointer.h>
#include <QtCore/private/qobject_p.h>

//  Whether there is a QObject at an address; see cute_loops.cpp (P245).
extern "C" bool ritual_cute_is_object(const void *address);

struct CuteObjectGuard {
  QHash<const void *, QPointer<QObject>> held;
};

//  Guards the objects of a list, of whatever class built on QObject first:
//  C++ lays every list of addresses out alike. One that is gone already, as a
//  marker the program removed and its legend still lists, is gone here too:
//  it is not touched (2026-12-24, the ledger's P269).
extern "C" Q_DECL_EXPORT
CuteObjectGuard *ritual_cute_guard_objects(const QList<QObject *> *objects) {
  auto *guard = new CuteObjectGuard;
  guard->held.reserve(objects->size());
  for (QObject *object : *objects)
    if (object)
      guard->held.insert(object, ritual_cute_is_object(object)
                                     ? QPointer<QObject>(object)
                                     : QPointer<QObject>());
  return guard;
}

//  Whether an object the guard watches is gone. One it does not is not.
extern "C" Q_DECL_EXPORT
bool ritual_cute_guard_gone(
    const CuteObjectGuard *guard, const void *object) {
  const auto found = guard->held.constFind(object);
  return found != guard->held.constEnd() && found->isNull();
}

//  Whether any of them is.
extern "C" Q_DECL_EXPORT
bool ritual_cute_guard_any_gone(const CuteObjectGuard *guard) {
  for (const QPointer<QObject> &each : guard->held)
    if (each.isNull())
      return true;
  return false;
}

extern "C" Q_DECL_EXPORT
void ritual_cute_guard_drop(CuteObjectGuard *guard) { delete guard; }

//  Whether an object is another or stands above it: as the child of that it
//  would close a circle, which Qt goes around for ever (the ledger's P231).
//  Of a layout the widget it is for is left out, which Qt refuses itself.
extern "C" Q_DECL_EXPORT
bool ritual_cute_object_is_above(
    const QObject *above, const QObject *below, bool isLayout) {
  for (; below; below = below->parent()) {
    if (below == above)
      return !(isLayout && below->isWidgetType());
    if (below->isWidgetType())
      isLayout = false;
  }
  return false;
}

//  Whether another model hears of a change of the layout of one, as a proxy
//  does: such a one, or a filter over it, keeps what is to be moved. A view
//  alone needs no word before the change, and one with much selected takes
//  long for it (by hand on 2026-12-23, the ledger's P242).
extern "C" Q_DECL_EXPORT
bool ritual_cute_model_hears_model(QAbstractItemModel *model) {
  const QObjectList hearing = QObjectPrivate::get(model)->receiverList(
      "layoutChanged(QList<QPersistentModelIndex>,"
      "QAbstractItemModel::LayoutChangeHint)");
  for (const QObject *each : hearing)
    if (each != model && qobject_cast<const QAbstractItemModel *>(each))
      return true;
  return false;
}

#if QT_CONFIG(proxymodel)
//  Whether a model is another, or shows what that has: as the source of that
//  it would close a circle (by hand on 2026-12-23, the ledger's P241).
extern "C" Q_DECL_EXPORT
bool ritual_cute_model_shows(const QObject *model, const QObject *other) {
  if (model == other)
    return true;
  if (const auto *proxy = qobject_cast<const QAbstractProxyModel *>(model))
    return proxy->sourceModel() &&
        ritual_cute_model_shows(proxy->sourceModel(), other);
#if QT_CONFIG(concatenatetablesproxymodel)
  if (const auto *joined =
          qobject_cast<const QConcatenateTablesProxyModel *>(model)) {
    const QList<QAbstractItemModel *> sources = joined->sourceModels();
    for (const QAbstractItemModel *each : sources)
      if (ritual_cute_model_shows(each, other))
        return true;
  }
#endif  // QT_CONFIG(concatenatetablesproxymodel)
  return false;
}
#endif  // QT_CONFIG(proxymodel)

//  Opens to this file the mark Qt sets on an object as 'deleteLater' is
//  called for it, by a program or by Qt itself: 'QObjectData' is public, and
//  its place in a QObject protected.
struct CuteObjectMark : QObject {
  static bool waits(const QObject *object) {
    return (object->*(&CuteObjectMark::d_ptr))->deleteLaterCalled;
  }
};

//  Gives the topmost object one is a child of, itself where it has no parent,
//  or null where one of them waits for its removal, which takes its children
//  along (by hand on 2026-12-23, the ledger's P234). See 'Ugly.isGoingAt'.
extern "C" Q_DECL_EXPORT
const QObject *ritual_cute_top_that_stays(const QObject *object) {
  while (object) {
    if (CuteObjectMark::waits(object))
      return nullptr;
    const QObject *parent = object->parent();
    if (!parent)
      return object;
    object = parent;
  }
  return nullptr;
}

//  Gives where a list has its addresses, one after the other, whatever they
//  are of.
extern "C" Q_DECL_EXPORT
const void *ritual_cute_list_begin(const QList<const void *> *list) {
  return list->constData();
}

//  Gives the addresses of the models of a list of indexes, each once, as far
//  as there is room, and how many there are.
extern "C" Q_DECL_EXPORT
int ritual_cute_index_models(
    const QList<QModelIndex> *indexes, const void **room, int count) {
  int found = 0;
  const void *last = nullptr;
  for (const QModelIndex &index : *indexes) {
    const void *model = index.model();
    if (!model || model == last)
      continue;
    last = model;
    bool known = false;
    for (int i = 0; i < found && i < count && !known; ++i)
      known = room[i] == model;
    if (known)
      continue;
    if (found < count)
      room[found] = model;
    ++found;
  }
  return found;
}
