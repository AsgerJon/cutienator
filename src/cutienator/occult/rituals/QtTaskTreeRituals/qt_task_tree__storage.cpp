//  Written by hand on 2026-12-14 (the ledger's row 6): the rituals of
//  'QtTaskTree::Storage', a class template, 'template <typename
//  StorageStruct> class Storage', which the dev tooling writes no ritual
//  file for, and of the two function templates of QTaskTree that take one,
//  'onStorageSetup' and 'onStorageDone'. Python has one specialization of
//  it, 'Storage<CuteStorageStruct>', whose struct holds an object of
//  Python: the cute 'QtTaskTree.Storage[Data]' is that specialization
//  with the class of Python that Qt has made anew for each run of a tree.
//  Qt's public API alone: the constructor template of Storage, its
//  'activeStorage', the constructor template of GroupItem taking a
//  Storage, and QTaskTree's two templates, inside which Qt itself calls
//  what it declares private.
#include <QtTaskTree/qtasktree.h>
#include <memory>

//  The struct of every cute Storage. Qt makes one as a tree starts running
//  the group the storage is in, and removes it as that group is done.
//  Making it calls 'make' with the key of the class of Python, which
//  gives the key of a new object of that class; removing it calls 'drop'
//  with that key, and Python lets go of the object. 'kind' counts the
//  storages and structs that still name the class: Python lets go of the
//  class with the last of them.
struct CuteStorageStruct {
  CuteStorageStruct(
      void *(*make)(void *),
      void (*drop)(void *),
      std::shared_ptr<void> kind)
      : m_drop(drop), m_kind(std::move(kind)), m_key(make(m_kind.get())) {}
  ~CuteStorageStruct() { m_drop(m_key); }
  CuteStorageStruct(const CuteStorageStruct &) = delete;
  CuteStorageStruct &operator=(const CuteStorageStruct &) = delete;

  void (*m_drop)(void *);
  std::shared_ptr<void> m_kind;
  void *m_key;
};

//  QtTaskTree::Storage<StorageStruct>::Storage(const FirstArg &firstArg,
//      const Args &...args), for 'Storage[Data](...)': Qt keeps the three
//  and makes a CuteStorageStruct of them for each run. 'make' and
//  'dropKind' are two functions of C that Python hands over with 'key',
//  the key of the class and its arguments, as for
//  'ritual_cute_on_group_setup'; 'dropStruct' lets go of an object made.
extern "C" Q_DECL_EXPORT
QtTaskTree::Storage<CuteStorageStruct> *ritual_cute_storage_make(
    void *(*make)(void *),
    void (*dropKind)(void *),
    void *key,
    void (*dropStruct)(void *)) {
  std::shared_ptr<void> kind(key, dropKind);
  return new QtTaskTree::Storage<CuteStorageStruct>(make, dropStruct, kind);
}

//  QtTaskTree::Storage<StorageStruct>::Storage(const Storage &other), which
//  the compiler writes: the copy stands for the same storage, as in C++.
extern "C" Q_DECL_EXPORT
QtTaskTree::Storage<CuteStorageStruct> *ritual_cute_storage_copy(
    const QtTaskTree::Storage<CuteStorageStruct> *other) {
  return new QtTaskTree::Storage<CuteStorageStruct>(*other);
}

//  QtTaskTree::Storage<StorageStruct>::~Storage(), which the compiler
//  writes: removes a storage Python made, when its cute object goes.
extern "C" Q_DECL_EXPORT
void ritual_cute_storage_drop(QtTaskTree::Storage<CuteStorageStruct> *self) {
  delete self;
}

//  StorageStruct *QtTaskTree::Storage<StorageStruct>::activeStorage()
//      const: the key of the object of Python the running tree has for
//  the storage, or nothing where Qt gives no struct.
extern "C" Q_DECL_EXPORT
void *ritual_cute_storage_active(
    const QtTaskTree::Storage<CuteStorageStruct> *self) {
  CuteStorageStruct *active = self->activeStorage();
  return active ? active->m_key : nullptr;
}

//  QtTaskTree::GroupItem::GroupItem<StorageStruct>(const
//      Storage<StorageStruct> &storage): the item that puts the storage
//  into a group. Python owns the copy.
extern "C" Q_DECL_EXPORT
QtTaskTree::GroupItem *ritual_cute_storage_item(
    const QtTaskTree::Storage<CuteStorageStruct> *storage) {
  return new QtTaskTree::GroupItem(*storage);
}

//  void QtTaskTree::QTaskTree::onStorageSetup<StorageStruct, Handler>(const
//      Storage<StorageStruct> &storage, Handler &&handler): Qt's template
//  with a functor of C++ around two functions of C that Python hands over,
//  kept and let go as that of 'ritual_cute_on_group_setup'. Qt calls the
//  functor as the tree has made the struct of the storage: it calls 'call'
//  with 'key' and the key of the object of Python the struct holds.
extern "C" Q_DECL_EXPORT
void ritual_cute_on_storage_setup(
    void (*call)(void *, void *),
    void (*drop)(void *),
    void *key,
    QtTaskTree::QTaskTree *self,
    const QtTaskTree::Storage<CuteStorageStruct> *storage) {
  std::shared_ptr<void> held(key, drop);
  self->onStorageSetup(*storage, [call, held](CuteStorageStruct &active) {
    call(held.get(), active.m_key);
  });
}

//  void QtTaskTree::QTaskTree::onStorageDone<StorageStruct, Handler>(const
//      Storage<StorageStruct> &storage, Handler &&handler): as
//  'ritual_cute_on_storage_setup'; Qt calls the functor before it removes
//  the struct of the storage.
extern "C" Q_DECL_EXPORT
void ritual_cute_on_storage_done(
    void (*call)(void *, void *),
    void (*drop)(void *),
    void *key,
    QtTaskTree::QTaskTree *self,
    const QtTaskTree::Storage<CuteStorageStruct> *storage) {
  std::shared_ptr<void> held(key, drop);
  self->onStorageDone(
      *storage, [call, held](const CuteStorageStruct &active) {
        call(held.get(), active.m_key);
      });
}
