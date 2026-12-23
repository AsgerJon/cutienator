//  Written by hand on 2026-12-23, whole, and kept by hand (the ledger's
//  P227): what a QTreeWidgetItemIterator the program keeps has to know of its
//  tree. Qt's iterator holds the bare addresses of the model of the tree and
//  of the item it stands at, and two things leave it with what is gone:
//
//  - 'QTreeWidget::clear' removes the items and tells no iterator, and the
//    next row taken out of the tree has the model ask every iterator there is
//    where it stands. So each is led past the last item as the model says it
//    is about to be reset, while the items are there still, and remembers it:
//    'ritual_cute_iterator_was_reset'.
//  - The destructor takes the iterator off the list of the model, which may
//    be gone with its tree. It is left out then: 'ritual_cute_iterator_remove'
//    gives the memory back alone.
#include <QtWidgets/qtwidgetsglobal.h>
#if QT_CONFIG(treewidget)
#include <QtCore/qabstractitemmodel.h>
#include <QtCore/qhash.h>
#include <QtCore/qmutex.h>
#include <QtCore/qpointer.h>
#include <QtWidgets/qtreewidget.h>
#include <QtWidgets/qtreewidgetitemiterator.h>
#include <new>

namespace {

struct CuteIteratorWatch {
  QPointer<QAbstractItemModel> model;
  QMetaObject::Connection reset;
  bool wasReset = false;
};

//  By the address of each iterator Python made. The lock is for a program
//  that lets go of one on another thread, as Python's collector may.
QMutex cuteIteratorLock;

QHash<const QTreeWidgetItemIterator *, CuteIteratorWatch> &cuteIterators() {
  static QHash<const QTreeWidgetItemIterator *, CuteIteratorWatch> held;
  return held;
}

void cuteWatchIterator(
    QTreeWidgetItemIterator *iterator, QAbstractItemModel *model) {
  CuteIteratorWatch watch;
  watch.model = model;
  if (model)
    watch.reset = QObject::connect(
        model, &QAbstractItemModel::modelAboutToBeReset, model, [iterator] {
          if (!**iterator)
            return;
          while (**iterator)
            ++*iterator;
          const QMutexLocker locked(&cuteIteratorLock);
          cuteIterators()[iterator].wasReset = true;
        });
  const QMutexLocker locked(&cuteIteratorLock);
  cuteIterators().insert(iterator, watch);
}

}  // namespace

//  Watches the tree of an iterator just made of it, or of one of its items.
extern "C" Q_DECL_EXPORT
void ritual_cute_iterator_watch(
    QTreeWidgetItemIterator *iterator, const QTreeWidget *tree) {
  cuteWatchIterator(iterator, tree->model());
}

//  Gives a copy of an iterator, which watches the same tree; null where that
//  is gone.
extern "C" Q_DECL_EXPORT
QTreeWidgetItemIterator *ritual_cute_iterator_copy(
    const QTreeWidgetItemIterator *other) {
  QPointer<QAbstractItemModel> model;
  bool wasReset = false;
  {
    const QMutexLocker locked(&cuteIteratorLock);
    const CuteIteratorWatch watch = cuteIterators().value(other);
    model = watch.model;
    wasReset = watch.wasReset;
  }
  if (!model)
    return nullptr;
  auto *made = new QTreeWidgetItemIterator(*other);
  cuteWatchIterator(made, model);
  if (wasReset) {
    const QMutexLocker locked(&cuteIteratorLock);
    cuteIterators()[made].wasReset = true;
  }
  return made;
}

//  Whether the item an iterator stood at went with all of its tree.
extern "C" Q_DECL_EXPORT
bool ritual_cute_iterator_was_reset(const QTreeWidgetItemIterator *iterator) {
  const QMutexLocker locked(&cuteIteratorLock);
  const CuteIteratorWatch watch = cuteIterators().value(iterator);
  return watch.wasReset || !watch.model;
}

//  Removes an iterator.
extern "C" Q_DECL_EXPORT
void ritual_cute_iterator_remove(QTreeWidgetItemIterator *iterator) {
  CuteIteratorWatch watch;
  {
    const QMutexLocker locked(&cuteIteratorLock);
    watch = cuteIterators().take(iterator);
  }
  QObject::disconnect(watch.reset);
  if (watch.model)
    delete iterator;
  else
    ::operator delete(static_cast<void *>(iterator));
}
#endif
