//  Written by dev_tooling.RitualGenerator from the records of
//  QtTaskTree/qtasktree.h, Qt 6.12.0. Changes made here are lost.
//  Edited by hand on 2026-12-06: ritual_cute_with_cancel, for
//  ExecutableItem.withCancel, ritual_cute_with_accept, for
//  ExecutableItem.withAccept, and ritual_cute_connect_trigger, for
//  ExecutableItem.connectWrapper; ritual_cute_with_timeout, for
//  ExecutableItem.withTimeout.
#include <QtTaskTree/qtasktree.h>
#include <QtCore/qstring.h>
#include <QtCore/qobject.h>
#include <QtCore/qmetaobject.h>
#include <functional>
#include <memory>

//  Group QtTaskTree::ExecutableItem::withTimeout(std::chrono::milliseconds
//      timeout, const std::function<void ()> &handler) const
extern "C" Q_DECL_EXPORT
QtTaskTree::Group *ritual_ZNK10QtTaskTree14ExecutableItem11withTimeoutENSt6chrono8durationIlSt5ratioILl1ELl1000EEEERKSt8functionIFvvEE(
    const QtTaskTree::ExecutableItem *self,
    long long timeout,
    const std::function<void ()> *handler) {
  return new QtTaskTree::Group(
      self->withTimeout(
          std::chrono::milliseconds(timeout),
          *handler));
}

//  Group QtTaskTree::ExecutableItem::withLog(const QString &logName) const
extern "C" Q_DECL_EXPORT
QtTaskTree::Group *ritual_ZNK10QtTaskTree14ExecutableItem7withLogERK7QString(
    const QtTaskTree::ExecutableItem *self,
    const QString *logName) {
  return new QtTaskTree::Group(self->withLog(*logName));
}

//  QtTaskTree::ExecutableItem::ExecutableItem()
extern "C" Q_DECL_EXPORT
QtTaskTree::ExecutableItem *ritual_ZN10QtTaskTree14ExecutableItemC1Ev() {
  return new QtTaskTree::ExecutableItem();
}

//  QtTaskTree::ExecutableItem::ExecutableItem(const TaskHandler &handler)
extern "C" Q_DECL_EXPORT
QtTaskTree::ExecutableItem *ritual_ZN10QtTaskTree14ExecutableItemC1ERKNS_9GroupItem11TaskHandlerE(
    const QtTaskTree::GroupItem::TaskHandler *handler) {
  return new QtTaskTree::ExecutableItem(*handler);
}

//  Group operator!(const ExecutableItem &item)
extern "C" Q_DECL_EXPORT
QtTaskTree::Group *ritual_ZN10QtTaskTreentERKNS_14ExecutableItemE(
    const QtTaskTree::ExecutableItem *item) {
  return new QtTaskTree::Group(operator!(*item));
}

//  Group operator&&(const ExecutableItem &first, const ExecutableItem
//      &second)
extern "C" Q_DECL_EXPORT
QtTaskTree::Group *ritual_ZN10QtTaskTreeaaERKNS_14ExecutableItemES2_(
    const QtTaskTree::ExecutableItem *first,
    const QtTaskTree::ExecutableItem *second) {
  return new QtTaskTree::Group(operator&&(*first, *second));
}

//  Group operator||(const ExecutableItem &first, const ExecutableItem
//      &second)
extern "C" Q_DECL_EXPORT
QtTaskTree::Group *ritual_ZN10QtTaskTreeooERKNS_14ExecutableItemES2_(
    const QtTaskTree::ExecutableItem *first,
    const QtTaskTree::ExecutableItem *second) {
  return new QtTaskTree::Group(operator||(*first, *second));
}

//  Group operator&&(const ExecutableItem &item, DoneResult result)
extern "C" Q_DECL_EXPORT
QtTaskTree::Group *ritual_ZN10QtTaskTreeaaERKNS_14ExecutableItemENS_10DoneResultE(
    const QtTaskTree::ExecutableItem *item,
    QtTaskTree::DoneResult result) {
  return new QtTaskTree::Group(operator&&(*item, result));
}

//  Group operator||(const ExecutableItem &item, DoneResult result)
extern "C" Q_DECL_EXPORT
QtTaskTree::Group *ritual_ZN10QtTaskTreeooERKNS_14ExecutableItemENS_10DoneResultE(
    const QtTaskTree::ExecutableItem *item,
    QtTaskTree::DoneResult result) {
  return new QtTaskTree::Group(operator||(*item, result));
}

//  Group QtTaskTree::ExecutableItem::withCancelImpl(const ConnectWrapper
//      &connectWrapper, const GroupItems &postCancelRecipe) const
extern "C" Q_DECL_EXPORT
QtTaskTree::Group *ritual_ZNK10QtTaskTree14ExecutableItem14withCancelImplERKSt8functionIFvP7QObjectRKS1_IFvvEEEERK5QListINS_9GroupItemEE(
    const QtTaskTree::ExecutableItem *self,
    const QtTaskTree::ExecutableItem::ConnectWrapper *connectWrapper,
    const QtTaskTree::GroupItems *postCancelRecipe) {
  return new QtTaskTree::Group(
      self->withCancelImpl(
          *connectWrapper,
          *postCancelRecipe));
}

//  Group QtTaskTree::ExecutableItem::withAcceptImpl(const ConnectWrapper
//      &connectWrapper) const
extern "C" Q_DECL_EXPORT
QtTaskTree::Group *ritual_ZNK10QtTaskTree14ExecutableItem14withAcceptImplERKSt8functionIFvP7QObjectRKS1_IFvvEEEE(
    const QtTaskTree::ExecutableItem *self,
    const QtTaskTree::ExecutableItem::ConnectWrapper *connectWrapper) {
  return new QtTaskTree::Group(self->withAcceptImpl(*connectWrapper));
}

//  QtTaskTree::ExecutableItem::~ExecutableItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtTaskTree14ExecutableItemD1Ev(
    QtTaskTree::ExecutableItem *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtTaskTree::ExecutableItem::ExecutableItem(const
//      QtTaskTree::ExecutableItem &other)
extern "C" Q_DECL_EXPORT
QtTaskTree::ExecutableItem *ritual_ZN10QtTaskTree14ExecutableItemC1ERKS0_(
    const QtTaskTree::ExecutableItem *other) {
  return new QtTaskTree::ExecutableItem(*other);
}

//  QtTaskTree::ExecutableItem::withCancel<ObjectSignalGetter>(
//      ObjectSignalGetter &&getter, std::initializer_list<GroupItem>
//      postCancelRecipe) const, written by hand on 2026-12-06, for
//  ExecutableItem.withCancel: the one line of Qt's template,
//  'withCancelImpl(connectWrapper(getter), postCancelRecipe)', with a
//  connect wrapper of C++ around two functions of C that Python hands
//  over. The wrapper of Qt's own 'connectWrapper' connects a signal C++
//  names as a member function, which a signal of Python is not, so it is
//  not used: as the task starts, Qt calls this wrapper, which calls 'call'
//  with 'key', the guard and the trigger, and Python connects the signal
//  its getter gives, by ritual_cute_connect_trigger. Qt keeps the wrapper
//  in the group and in every copy of it, a running task tree among them,
//  and Python its function as long: 'drop' is called with 'key' when the
//  last copy of the wrapper goes, which the shared pointer counts. The
//  recipe is the items at the 'count' addresses of 'items', a copy of each.
extern "C" Q_DECL_EXPORT
QtTaskTree::Group *ritual_cute_with_cancel(
    void (*call)(void *, QObject *, const std::function<void()> *),
    void (*drop)(void *),
    void *key,
    const QtTaskTree::ExecutableItem *self,
    const QtTaskTree::GroupItem *const *items,
    int count) {
  std::shared_ptr<void> held(key, drop);
  QtTaskTree::GroupItems recipe;
  for (int i = 0; i < count; ++i)
    recipe.append(*items[i]);
  return new QtTaskTree::Group(self->withCancelImpl(
      [call, held](QObject *guard, const std::function<void()> &trigger) {
        call(held.get(), guard, &trigger);
      },
      recipe));
}

//  QtTaskTree::ExecutableItem::withAccept<ObjectSignalGetter>(
//      ObjectSignalGetter &&getter) const, written by hand on 2026-12-06,
//  for ExecutableItem.withAccept: the one line of Qt's template,
//  'withAcceptImpl(connectWrapper(getter))', with the connect wrapper of
//  ritual_cute_with_cancel, kept and let go the same way.
extern "C" Q_DECL_EXPORT
QtTaskTree::Group *ritual_cute_with_accept(
    void (*call)(void *, QObject *, const std::function<void()> *),
    void (*drop)(void *),
    void *key,
    const QtTaskTree::ExecutableItem *self) {
  std::shared_ptr<void> held(key, drop);
  return new QtTaskTree::Group(self->withAcceptImpl(
      [call, held](QObject *guard, const std::function<void()> &trigger) {
        call(held.get(), guard, &trigger);
      }));
}

//  Connects for ExecutableItem.connectWrapper, written by hand on
//  2026-12-06, as the wrapper of Qt's template 'connectWrapper' connects:
//  the signal of 'sender' at a method index of its meta-object to a copy
//  of Qt's trigger, queued and for one emission, with the guard as the
//  context, so the connection ends with the guard. The signal is a
//  QMetaMethod where Qt's template has a member function, so
//  'QMetaObject::connect' makes the connection 'QObject::connect' makes
//  there. Gives false where Qt refused to connect, and where there is no
//  sender, no guard or no trigger to connect.
extern "C" Q_DECL_EXPORT
bool ritual_cute_connect_trigger(
    const QObject *sender,
    int signalIndex,
    const QObject *guard,
    const std::function<void()> *trigger) {
  if (!sender || !guard || !trigger)
    return false;
  const QMetaMethod signal = sender->metaObject()->method(signalIndex);
  const QMetaObject::Connection made = QMetaObject::connect(
      sender, signal, guard, std::function<void()>(*trigger),
      static_cast<Qt::ConnectionType>(
          Qt::QueuedConnection | Qt::SingleShotConnection));
  return static_cast<bool>(made);
}

//  Group QtTaskTree::ExecutableItem::withTimeout(std::chrono::milliseconds
//      timeout, const std::function<void ()> &handler) const, written by
//  hand on 2026-12-06, for ExecutableItem.withTimeout: the handler is a
//  functor of C++ around two functions of C that Python hands over, as
//  for ritual_cute_with_cancel. Qt keeps the handler in the timeout task
//  of the group and in every copy of it, a running task tree among them,
//  and Python its function as long: 'drop' is called with 'key' when the
//  last copy goes, which the shared pointer counts. Without 'call' Qt's
//  own form without a handler runs, as the empty std::function Qt takes
//  by default; nothing is kept then.
extern "C" Q_DECL_EXPORT
QtTaskTree::Group *ritual_cute_with_timeout(
    void (*call)(void *),
    void (*drop)(void *),
    void *key,
    const QtTaskTree::ExecutableItem *self,
    long long timeout) {
  const std::chrono::milliseconds wait(timeout);
  if (!call)
    return new QtTaskTree::Group(self->withTimeout(wait));
  std::shared_ptr<void> held(key, drop);
  return new QtTaskTree::Group(self->withTimeout(
      wait, [call, held] { call(held.get()); }));
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QtTaskTree::ExecutableItem, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtTaskTree_ExecutableItem() {
  return new QMetaType(QMetaType::fromType<QtTaskTree::ExecutableItem>());
}
