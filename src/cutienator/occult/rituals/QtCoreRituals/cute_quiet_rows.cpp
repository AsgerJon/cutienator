//  Written by hand on 2026-12-23, whole, and kept by hand (the ledger's
//  P248): rows that go while the signals of their model are blocked, as in
//  'model.blockSignals(True); model.clear(); model.blockSignals(False)'. A
//  QTreeView keeps where its rows were, inside of items that are gone, and
//  reads there as it draws next; a proxy does the same. Qt tells nobody.
//
//  So the views and proxies are told that the layout will change, before the
//  rows go, and that it has, once the signals are open again: what is chosen
//  and what is open stays. A view that a program asks for something before
//  that is told at once. Nobody opens the signals: they are told as the
//  program is back in its loop, before anything is drawn.
//
//  The functions of the program that are connected to these two signals hear
//  nothing: it blocked the signals, often from inside of such a function, so
//  that it does not call itself. 'Signal._callSlot' asks here.
//
//  A proxy whose signals are blocked changes its rows by itself, as its
//  filter or its source changes. It is taken to change from then on.
#include <QtCore/qglobal.h>
#if QT_CONFIG(itemmodel)
#include <QtCore/qabstractitemmodel.h>
#include <QtCore/qabstractproxymodel.h>
#include <QtCore/qlist.h>
#include <QtCore/qmutex.h>
#include <QtCore/qpointer.h>
#include <QtCore/qthread.h>
#include <atomic>

namespace {

//  How many models are noted below, and how many are being told of now, for
//  Python to read without a call.
std::atomic<int> cuteRowCounts[2] = {};
static_assert(sizeof(cuteRowCounts) == 2 * sizeof(int));

//  The model this thread is telling of.
thread_local const QObject *cuteToldNow = nullptr;

//  A model that was said to change its layout; whether it is a proxy, which
//  may go on changing; and whether it was said in between that the layout
//  has changed, to a view that was asked for something.
struct CuteQuietModel {
  QPointer<QAbstractItemModel> model;
  bool isProxy = false;
  bool isTold = false;
};

class CuteQuietModels {
public:
  //  Notes a model; says whether it has to be said that its layout changes.
  bool note(QAbstractItemModel *model) {
    const QMutexLocker locker(&lock);
    models.removeIf([](const CuteQuietModel &each) {
      return each.model.isNull();
    });
    for (CuteQuietModel &each : models) {
      if (each.model != model) continue;
      const bool wasTold = each.isTold;
      each.isTold = false;
      return wasTold;
    }
    models.append(
        {model, qobject_cast<QAbstractProxyModel *>(model) != nullptr,
         false});
    count();
    return true;
  }

  //  Forgets a model. Gives 0 where it was not noted, 1 where it has to be
  //  said that its layout has changed, 2 where that was said before.
  int drop(QAbstractItemModel *model) {
    const QMutexLocker locker(&lock);
    for (qsizetype i = 0; i < models.size(); ++i) {
      if (models.at(i).model != model) continue;
      const bool wasTold = models.at(i).isTold;
      models.removeAt(i);
      count();
      return wasTold ? 2 : 1;
    }
    return 0;
  }

  //  Gives the models of this thread that are noted; 'isAsked' for those
  //  there is something to tell of, which are taken to be told now.
  QList<CuteQuietModel> here(bool isAsked) {
    const QMutexLocker locker(&lock);
    QList<CuteQuietModel> found;
    for (CuteQuietModel &each : models) {
      if (!each.model || each.model->thread() != QThread::currentThread())
        continue;
      if (isAsked && each.isTold && !each.isProxy) continue;
      found.append(each);
      if (isAsked) each.isTold = true;
    }
    return found;
  }

private:
  void count() { cuteRowCounts[0] = int(models.size()); }

  QMutex lock;
  QList<CuteQuietModel> models;
};

CuteQuietModels &cuteQuietModels() {
  static CuteQuietModels *models = new CuteQuietModels;
  return *models;
}

//  Sends one of the two signals, whether they are blocked or not.
void cuteTell(QAbstractItemModel *model, bool hasChanged) {
  const QPointer<QAbstractItemModel> watcher(model);
  const bool isBlocked = model->blockSignals(false);
  const QObject *const before = std::exchange(cuteToldNow, model);
  ++cuteRowCounts[1];
  if (hasChanged)
    emit model->layoutChanged();
  else
    emit model->layoutAboutToBeChanged();
  --cuteRowCounts[1];
  cuteToldNow = before;
  if (watcher) model->blockSignals(isBlocked);
}

//  Notes a model whose rows may go, and tells of it.
void cuteNote(QAbstractItemModel *model) {
  if (!cuteQuietModels().note(model)) return;
  cuteTell(model, false);
  QMetaObject::invokeMethod(model, [model] {
    const int state = cuteQuietModels().drop(model);
    if (state == 2) cuteTell(model, false);
    if (state) cuteTell(model, true);
  }, Qt::QueuedConnection);
}

//  Gives access to 'sender'.
struct CuteHearer : public QObject {
  using QObject::sender;
};

}  // namespace

//  The rows of a model may go now, if its signals are blocked.
extern "C" Q_DECL_EXPORT
void ritual_cute_rows_go(QAbstractItemModel *model) {
  if (model->signalsBlocked()) cuteNote(model);
}

//  The signals of a model may be open again.
extern "C" Q_DECL_EXPORT
void ritual_cute_rows_went(QAbstractItemModel *model) {
  if (model->signalsBlocked()) return;
  const int state = cuteQuietModels().drop(model);
  if (state == 2) cuteTell(model, false);
  if (state) cuteTell(model, true);
}

//  The signals of an object are blocked next: for a proxy that is when its
//  rows may go. 'q_signal_blocker.cpp' asks too.
extern "C" Q_DECL_EXPORT
void ritual_cute_rows_close(QObject *object) {
  if (!object || object->signalsBlocked()) return;
  if (auto *proxy = qobject_cast<QAbstractProxyModel *>(object))
    cuteNote(proxy);
}

//  A QSignalBlocker went, or let go: every model whose signals are open.
void cuteRowsOpened() {
  if (!cuteRowCounts[0]) return;
  const auto models = cuteQuietModels().here(false);
  for (const CuteQuietModel &each : models) {
    if (each.model) ritual_cute_rows_went(each.model);
  }
}

//  A program asks a view for something: it is told now. Not in the middle of
//  being told.
extern "C" Q_DECL_EXPORT
void ritual_cute_rows_look() {
  if (cuteToldNow) return;
  const auto models = cuteQuietModels().here(true);
  for (const CuteQuietModel &each : models) {
    if (each.model && each.isTold) cuteTell(each.model, false);
    if (each.model) cuteTell(each.model, true);
  }
}

//  The two numbers at the top: where they are.
extern "C" Q_DECL_EXPORT
const void *ritual_cute_rows_counts() { return cuteRowCounts; }

//  Whether this thread is telling of a model now: to the object given, where
//  there is one.
extern "C" Q_DECL_EXPORT
bool ritual_cute_rows_telling(QObject *hearer) {
  if (!cuteToldNow || !hearer) return cuteToldNow != nullptr;
  return static_cast<CuteHearer *>(hearer)->sender() == cuteToldNow;
}
#else
void cuteRowsOpened() {}
#endif  // QT_CONFIG(itemmodel)
