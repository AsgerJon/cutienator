//  Written by hand on 2026-12-23, whole, and kept by hand (the ledger's
//  P237): whether what an index of the program reads is still there.
//
//  A QModelIndex has a row, a column, the address of its model and one more
//  address, which the model alone knows the meaning of: the item for a row
//  of a QTreeWidget, the parent of the item in a QStandardItemModel. Qt
//  reads through both and looks at neither, so an index a program kept ended
//  it once the row was gone. Qt's word for that is that an index is for the
//  moment. Python cannot leave it there, so each index the program has is
//  noted here, with what tells whether its row is still there:
//
//  - An item tells of its own end, by its destructor; see 'cute_ends.cpp' of
//    QtGui and QtWidgets.
//  - A QSortFilterProxyModel makes the inside of its rows anew where its
//    layout changes or it is reset, and says so. The index is given the new
//    address then: it says 'row 2 of this parent' all the time, as after a
//    sort, where Qt keeps the address.
//  - A proxy that hands the address of its source on, as a
//    QIdentityProxyModel, has the index of the source asked.
//  - Of any other model of Qt, as a QFileSystemModel, a
//    QPersistentModelIndex tells. It is not used for items: Qt looks at each
//    of them wherever a row goes in or out, and a program may take out every
//    one of ten thousand rows it has the indexes of.
//  - A model of a program puts there what it likes, and Qt does not read it.
//
//  An index that comes out of a QVariant is one that went into it, mostly:
//  what is known of the last thousand that did is remembered. Whose age
//  nobody knows, as one QML hands back, is looked for in its model, within
//  limits.
//
//  'IndexUgly' asks here. Nothing here calls a model while it holds the
//  lock: the model may be the program's, and wait for Python.
#include <QtCore/qglobal.h>
#if QT_CONFIG(itemmodel)
#include <QtCore/qabstractitemmodel.h>
#include <QtCore/qabstractproxymodel.h>
#include <QtCore/qconcatenatetablesproxymodel.h>
#include <QtCore/qhash.h>
#include <QtCore/qidentityproxymodel.h>
#include <QtCore/qlist.h>
#include <QtCore/qmutex.h>
#include <QtCore/qpointer.h>
#include <QtCore/qqueue.h>
#if QT_CONFIG(rangemodel)
#include <QtCore/qrangemodel.h>
#endif
#include <QtCore/qset.h>
#include <QtCore/qsortfilterproxymodel.h>
#include <QtCore/qthread.h>
#include <QtCore/qtransposeproxymodel.h>
#include <array>
#include <atomic>
#include <cstring>
#include <memory>
#include <typeinfo>
#include <utility>

namespace {

//  What a model has inside of its indexes.
enum class CuteInside {
  Nothing,   //  what Qt does not read through
  Items,     //  the address of an item, which tells of its end
  Filter,    //  what a QSortFilterProxyModel makes anew
  Through,   //  what the source of a proxy has inside
  Joined,    //  nothing Qt reads, but a row it takes to be there
  Ranged,    //  the same in a QRangeModel, and a column (P247)
  Watched,   //  something else: a QPersistentModelIndex tells
};

//  The answers of 'ritual_cute_index_state'.
enum CuteState { There = 0, ModelGone = 1, RowGone = 2, Unknown = 3 };

//  What is noted of one model.
struct CuteModel {
  QPointer<const QAbstractItemModel> model;
  std::atomic<CuteInside> inside{CuteInside::Nothing};
  int part = 0;  //  whose items: 1 QtGui, 2 QtWidgets
  //  Whether the program makes its indexes, by an 'index' of its own.
  bool isOwn = false;
  //  Of a filter: how often it has made its rows anew, whether it does now,
  //  and the source listened to.
  std::atomic<int> remade{0};
  std::atomic<bool> remaking{false};
  QPointer<const QAbstractItemModel> source;
  //  What hears it, which 'disconnect()' with nothing named ends.
  std::array<QMetaObject::Connection, 4> hears;
  //  What another thread let go of, until the thread of the model comes by.
  QList<QPersistentModelIndex> parked;
};
using CuteNoted = std::shared_ptr<CuteModel>;

//  Tells whether the inside of an index is there.
class CuteHold {
public:
  virtual ~CuteHold() = default;
  //  Whether Qt may read through the index, whose model is there. The index
  //  is given another address where its model has given its row one.
  virtual bool settle(QModelIndex &index) = 0;
  //  One for a copy of the index, or null where the two may share this one.
  virtual std::shared_ptr<CuteHold> another() const { return nullptr; }
};
using CuteHeld = std::shared_ptr<CuteHold>;

//  What is noted of one index.
struct CuteKept {
  CuteNoted noted;
  CuteHeld held;         //  null where there is nothing to look at
  bool doubted = false;  //  nobody knows yet whether its row is there

  CuteKept another() const {
    CuteKept out = *this;
    if (held)
      if (CuteHeld own = held->another())
        out.held = own;
    return out;
  }
};

//  An index by what it says, for those in a list.
struct CuteCell {
  const void *model;
  const void *inside;
  int row;
  int column;

  explicit CuteCell(const QModelIndex &index)
      : model(index.model()), inside(index.internalPointer()),
        row(index.row()), column(index.column()) {}
  friend bool operator==(const CuteCell &one, const CuteCell &other) {
    return one.model == other.model && one.inside == other.inside &&
        one.row == other.row && one.column == other.column;
  }
  friend size_t qHash(const CuteCell &cell, size_t seed = 0) {
    return qHashMulti(seed, cell.model, cell.inside, cell.row, cell.column);
  }
};
using CuteCells = QHash<CuteCell, CuteKept>;

class CuteItemHold;

//  All that is noted. It is never removed: an item may go after everything
//  of this file has, as the program ends.
struct CuteBook {
  QBasicMutex lock;
  QHash<const void *, CuteNoted> models;
  //  Where a model was that is gone, until there is another one.
  QSet<const void *> ended;
  QHash<const QModelIndex *, CuteKept> indexes;
  QHash<const void *, CuteCells> lists;
  QHash<const void *, std::weak_ptr<CuteItemHold>> items;
  //  Of the indexes that went into a QVariant, and in which order they did:
  //  one that went in again stands there again, with a later number.
  QHash<CuteCell, std::pair<CuteKept, quint64>> packed;
  QQueue<std::pair<CuteCell, quint64>> packedOrder;
  quint64 packedCount = 0;
};
constexpr int cutePackedMost = 1000;

//  How many models are noted, and how many addresses of models that are
//  gone: every QObject that comes or goes looks here first.
std::atomic<int> cuteModelCount{0};
std::atomic<int> cuteEndedCount{0};

CuteBook &cuteBook() {
  static CuteBook *const book = new CuteBook;
  return *book;
}

//  What gives an item a destructor that tells, by its part; see 'join'.
typedef bool (*CuteTellCall)(void *);
std::atomic<void *> cuteTellCalls[3] = {{nullptr}, {nullptr}, {nullptr}};

//  An item, the same for every index that has it inside.
class CuteItemHold final : public CuteHold {
public:
  explicit CuteItemHold(const void *item) : m_item(item) {}
  ~CuteItemHold() override {
    CuteBook &book = cuteBook();
    QMutexLocker locker(&book.lock);
    const auto found = book.items.constFind(m_item);
    if (found != book.items.constEnd() && found->expired())
      book.items.erase(found);
  }
  bool settle(QModelIndex &) override { return !m_went.load(); }
  bool isThere() const { return !m_went.load(); }
  void end() { m_went.store(true); }

private:
  const void *const m_item;
  std::atomic<bool> m_went{false};
};

//  A persistent index that may be let go of on any thread: Qt has them in a
//  table of the model, which is for the thread of the model alone.
class CuteWatch {
public:
  CuteWatch() = default;
  CuteWatch(const CuteNoted &noted, const QModelIndex &index)
      : m_noted(noted), m_index(index) {}
  CuteWatch(const CuteWatch &other) = default;
  CuteWatch &operator=(const CuteWatch &other) = delete;
  ~CuteWatch() {
    if (!m_noted || !m_index.isValid())
      return;
    const QAbstractItemModel *model = m_noted->model.data();
    if (!model || model->thread() == QThread::currentThread())
      return;
    QMutexLocker locker(&cuteBook().lock);
    m_noted->parked.append(std::move(m_index));
  }
  const QPersistentModelIndex &index() const { return m_index; }

private:
  CuteNoted m_noted;
  QPersistentModelIndex m_index;
};

//  A row a persistent index tells of.
class CuteWatchedHold final : public CuteHold {
public:
  CuteWatchedHold(const CuteNoted &noted, const QModelIndex &index)
      : m_watch(noted, index) {}
  bool settle(QModelIndex &index) override {
    return m_watch.index().isValid() &&
        m_watch.index().internalPointer() == index.internalPointer();
  }

private:
  const CuteWatch m_watch;
};

//  A row of a filter: 'row 2 of this parent'.
class CuteFilterHold final : public CuteHold {
public:
  CuteFilterHold(const CuteNoted &noted, const QModelIndex &parent)
      : m_noted(noted), m_nested(parent.isValid()), m_seen(noted->remade),
        m_parent(noted, parent) {}
  bool settle(QModelIndex &index) override;
  CuteHeld another() const override {
    return std::make_shared<CuteFilterHold>(*this);
  }

private:
  const CuteNoted m_noted;
  const bool m_nested;
  int m_seen;
  const CuteWatch m_parent;
};

//  A row of several tables, one after the other: 'flags' of the proxy reads
//  through nothing for one that is not there.
class CuteJoinedHold final : public CuteHold {
public:
  bool settle(QModelIndex &index) override {
    return index.row() < static_cast<const QConcatenateTablesProxyModel *>(
        index.model())->QConcatenateTablesProxyModel::rowCount();
  }
};

#if QT_CONFIG(rangemodel)
//  A row of a QRangeModel, which reads its range at the place an index says
//  (P247). One of a tree of rows has an address inside, and is watched.
class CuteRangedHold final : public CuteHold {
public:
  bool settle(QModelIndex &index) override {
    const auto *model = static_cast<const QRangeModel *>(index.model());
    return index.row() < model->QRangeModel::rowCount() &&
           index.column() < model->QRangeModel::columnCount();
  }
};
#endif

//  A row that was looked for and is not there.
class CuteLostHold final : public CuteHold {
public:
  bool settle(QModelIndex &) override { return false; }
};

//  A row of a proxy that has inside what its source has.
class CuteThroughHold final : public CuteHold {
public:
  CuteThroughHold(const QModelIndex &inner, const CuteKept &kept)
      : m_inner(inner), m_kept(kept) {}
  bool settle(QModelIndex &index) override;
  CuteHeld another() const override {
    return std::make_shared<CuteThroughHold>(m_inner, m_kept.another());
  }

private:
  QModelIndex m_inner;
  CuteKept m_kept;
};

//  Gives what is noted of a model that is there, or null.
CuteNoted cuteNotedOf(const QAbstractItemModel *model) {
  CuteBook &book = cuteBook();
  QMutexLocker locker(&book.lock);
  return book.models.value(model);
}

//  Lets go of what other threads have parked, on the thread of the model.
void cuteUnpark(const CuteNoted &noted) {
  const QAbstractItemModel *model = noted->model.data();
  if (!model || model->thread() != QThread::currentThread())
    return;
  QList<QPersistentModelIndex> parked;
  {
    QMutexLocker locker(&cuteBook().lock);
    parked.swap(noted->parked);
  }
}

//  Whether Qt may read through an index that is noted.
CuteState cuteSettle(const CuteKept &kept, QModelIndex &index) {
  if (!kept.noted->model)
    return ModelGone;
  if (!kept.held || kept.held->settle(index))
    return There;
  return RowGone;
}

//  Whether a filter is heard as it makes its rows anew.
bool cuteHears(const CuteModel &noted) {
  for (const QMetaObject::Connection &each : noted.hears)
    if (!each)
      return false;
  return true;
}

bool CuteFilterHold::settle(QModelIndex &index) {
  if (m_nested && !m_parent.index().isValid())
    return false;
  const auto *filter = static_cast<const QSortFilterProxyModel *>(
      m_noted->model.data());
  const int now = m_noted->remade;
  if (!m_noted->remaking && m_seen == now && m_noted->source &&
      m_noted->source == filter->sourceModel() && cuteHears(*m_noted))
    return true;
  const QModelIndex fresh = filter->QSortFilterProxyModel::index(
      index.row(), index.column(), m_parent.index());
  if (!fresh.isValid())
    return false;
  index = fresh;
  m_seen = now;
  return true;
}

bool CuteThroughHold::settle(QModelIndex &index) {
  const auto *proxy =
      static_cast<const QAbstractProxyModel *>(index.model());
  if (!m_kept.noted->model || proxy->sourceModel() != m_kept.noted->model)
    return false;
  const void *before = m_inner.internalPointer();
  if (cuteSettle(m_kept, m_inner) != There)
    return false;
  if (m_inner.internalPointer() == before)
    return true;
  if (const auto *same = qobject_cast<const QIdentityProxyModel *>(proxy))
    index = same->QIdentityProxyModel::mapFromSource(m_inner);
  else
    index = static_cast<const QTransposeProxyModel *>(proxy)
                ->QTransposeProxyModel::mapFromSource(m_inner);
  return true;
}

//  Whether a model is of a Cute++ class: of a class of the program.
bool cuteIsOfProgram(const QAbstractItemModel *model, const char *which) {
  return std::strstr(typeid(*model).name(), which) != nullptr;
}

//  Says what a model has inside of its indexes, by its class.
void cuteFindInside(CuteModel &noted, const QAbstractItemModel *model) {
  if (qobject_cast<const QSortFilterProxyModel *>(model)) {
    noted.inside = CuteInside::Filter;
    return;
  }
  if (qobject_cast<const QIdentityProxyModel *>(model) ||
      qobject_cast<const QTransposeProxyModel *>(model)) {
    noted.inside = CuteInside::Through;
    return;
  }
  if (qobject_cast<const QConcatenateTablesProxyModel *>(model)) {
    noted.inside = CuteInside::Joined;
    return;
  }
#if QT_CONFIG(rangemodel)
  if (qobject_cast<const QRangeModel *>(model)) {
    noted.inside = CuteInside::Ranged;
    return;
  }
#endif
  if (cuteIsOfProgram(model, "CuteQ")) {
    //  A class of the program may have the name of one of Qt.
    if (cuteIsOfProgram(model, "CuteQStandardItemModel")) {
      noted.inside = CuteInside::Items;
      noted.part = 1;
    } else if (!cuteIsOfProgram(model, "CuteQAbstract")) {
      noted.inside = CuteInside::Watched;
    }
    return;
  }
  if (model->inherits("QStandardItemModel")) {
    noted.inside = CuteInside::Items;
    noted.part = 1;
  } else if (model->inherits("QTreeModel")) {
    noted.inside = CuteInside::Items;
    noted.part = 2;
  } else if (!model->inherits("QListModel") &&
             !model->inherits("QTableModel")) {
    noted.inside = CuteInside::Watched;
  }
}

//  Listens to the source of a filter where the filter itself is not heard:
//  its signals may be blocked, and it follows its source all the same.
void cuteListenToSource(const CuteNoted &noted) {
  auto *filter = const_cast<QSortFilterProxyModel *>(
      static_cast<const QSortFilterProxyModel *>(noted->model.data()));
  QAbstractItemModel *source = filter->sourceModel();
  if (noted->source == source)
    return;
  noted->source = source;
  ++noted->remade;
  if (!source)
    return;
  const std::weak_ptr<CuteModel> weak = noted;
  const auto unheard = [weak, filter, source] {
    if (const CuteNoted mine = weak.lock())
      if (mine->source == source && filter->signalsBlocked())
        ++mine->remade;
  };
  QObject::connect(source, &QAbstractItemModel::modelReset, filter, unheard,
                   Qt::DirectConnection);
  QObject::connect(source, &QAbstractItemModel::layoutChanged, filter,
                   unheard, Qt::DirectConnection);
  QObject::connect(source, &QAbstractItemModel::rowsMoved, filter, unheard,
                   Qt::DirectConnection);
  QObject::connect(source, &QAbstractItemModel::columnsMoved, filter,
                   unheard, Qt::DirectConnection);
}

//  Listens to a filter making its rows anew: as it is reset, and as its
//  layout changes, but for a sort, which leaves them where they are. While
//  it does, 'remaking' has every use look again: other functions connected
//  to the same signals run before this one and after it.
void cuteListenToFilter(const CuteNoted &noted) {
  auto *filter = const_cast<QAbstractItemModel *>(noted->model.data());
  const std::weak_ptr<CuteModel> weak = noted;
  const auto starts = [weak] {
    if (const CuteNoted mine = weak.lock())
      mine->remaking = true;
  };
  const auto ends = [weak] {
    if (const CuteNoted mine = weak.lock()) {
      ++mine->remade;
      mine->remaking = false;
    }
  };
  using Parents = QList<QPersistentModelIndex>;
  using Hint = QAbstractItemModel::LayoutChangeHint;
  for (const QMetaObject::Connection &each : noted->hears)
    QObject::disconnect(each);
  noted->hears[0] = QObject::connect(
      filter, &QAbstractItemModel::modelAboutToBeReset, filter, starts,
      Qt::DirectConnection);
  noted->hears[1] = QObject::connect(
      filter, &QAbstractItemModel::modelReset, filter, ends,
      Qt::DirectConnection);
  noted->hears[2] = QObject::connect(
      filter, &QAbstractItemModel::layoutAboutToBeChanged, filter,
      [starts](const Parents &, Hint hint) {
        if (hint != QAbstractItemModel::VerticalSortHint)
          starts();
      },
      Qt::DirectConnection);
  noted->hears[3] = QObject::connect(
      filter, &QAbstractItemModel::layoutChanged, filter,
      [ends](const Parents &, Hint hint) {
        if (hint != QAbstractItemModel::VerticalSortHint)
          ends();
      },
      Qt::DirectConnection);
}

//  Gives what tells of the item at an address that is there, made to tell
//  here where nothing did, or null where it cannot be: one of a class C++
//  code built on Qt's.
CuteHeld cuteItemHold(void *item, int part) {
  CuteBook &book = cuteBook();
  {
    QMutexLocker locker(&book.lock);
    if (const auto found = book.items.value(item).lock())
      return found;
  }
  void *const call = cuteTellCalls[part].load();
  if (!call || !reinterpret_cast<CuteTellCall>(call)(item))
    return nullptr;
  auto made = std::make_shared<CuteItemHold>(item);
  QMutexLocker locker(&book.lock);
  //  Another thread may have been here meanwhile.
  if (const auto found = book.items.value(item).lock()) {
    locker.unlock();
    return found;
  }
  book.items.insert(item, made);
  return made;
}

//  Gives the index of the source an index of a proxy stands for, that has
//  the same inside; reads nothing of that.
QModelIndex cuteInnerOf(const QModelIndex &index) {
  if (const auto *same =
          qobject_cast<const QIdentityProxyModel *>(index.model()))
    return same->QIdentityProxyModel::mapToSource(index);
  return static_cast<const QTransposeProxyModel *>(index.model())
      ->QTransposeProxyModel::mapToSource(index);
}

//  Notes what tells of an index Qt has given just now. Gives the address of
//  a model nothing is noted of, which Python is to say more about first; see
//  'ritual_cute_index_learn'. Null where it is done.
const QAbstractItemModel *cuteHoldFresh(
    const QModelIndex &index, CuteKept &kept) {
  const QAbstractItemModel *model = index.model();
  if (!kept.noted)
    kept.noted = cuteNotedOf(model);
  if (!kept.noted)
    return model;
  cuteUnpark(kept.noted);
  void *const inside = index.internalPointer();
  switch (kept.noted->inside) {
  case CuteInside::Nothing:
    break;
  case CuteInside::Joined:
    kept.held = std::make_shared<CuteJoinedHold>();
    break;
  case CuteInside::Ranged:
    if (inside)
      kept.held = std::make_shared<CuteWatchedHold>(kept.noted, index);
#if QT_CONFIG(rangemodel)
    else
      kept.held = std::make_shared<CuteRangedHold>();
#endif
    break;
  case CuteInside::Items:
    if (inside)
      kept.held = cuteItemHold(inside, kept.noted->part);
    if (inside && !kept.held)
      kept.held = std::make_shared<CuteWatchedHold>(kept.noted, index);
    break;
  case CuteInside::Watched:
    if (inside)
      kept.held = std::make_shared<CuteWatchedHold>(kept.noted, index);
    break;
  case CuteInside::Filter:
    if (!inside)
      break;
    if (!cuteHears(*kept.noted)) {
      cuteListenToFilter(kept.noted);
      ++kept.noted->remade;
    }
    cuteListenToSource(kept.noted);
    kept.held = std::make_shared<CuteFilterHold>(
        kept.noted, static_cast<const QSortFilterProxyModel *>(model)
                        ->QSortFilterProxyModel::parent(index));
    break;
  case CuteInside::Through: {
    const QModelIndex inner = cuteInnerOf(index);
    if (!inner.isValid())
      break;
    CuteKept own;
    if (const QAbstractItemModel *asks = cuteHoldFresh(inner, own))
      return asks;
    kept.held = std::make_shared<CuteThroughHold>(inner, own);
    break;
  }
  }
  return nullptr;
}

//  How many places of a model are looked at for one index: fewer where a
//  model of the program answers, here or under a proxy, which may make its
//  rows as it is asked for them, without end.
int cuteMostPlaces(const QAbstractItemModel *model) {
  while (model) {
    if (cuteIsOfProgram(model, "CuteQ"))
      return 1000;
    const auto *proxy = qobject_cast<const QAbstractProxyModel *>(model);
    model = proxy ? proxy->sourceModel() : nullptr;
  }
  return 100000;
}

//  Looks through a model for an index with something inside, reading nothing
//  of that itself, the nearest to the top first. Gives none where there is
//  none, and says in 'isWhole' whether it has looked everywhere.
QModelIndex cuteFindInModel(
    const QAbstractItemModel *model, const QModelIndex &wanted,
    bool *isWhole) {
  int places = cuteMostPlaces(model);
  *isWhole = true;
  const void *inside = wanted.internalPointer();
  const QModelIndex same = model->index(wanted.row(), wanted.column());
  if (same.isValid() && same.internalPointer() == inside)
    return same;
  QList<QModelIndex> parents{QModelIndex()};
  QSet<const void *> seen;
  while (!parents.isEmpty()) {
    const QModelIndex parent = parents.takeFirst();
    const int rows = model->rowCount(parent);
    const int columns = model->columnCount(parent);
    if (rows < 1 || columns < 1)
      continue;
    //  Every cell of a row of a tree has the same children.
    const QModelIndex first = model->index(0, 0, parent);
    if (!first.isValid() || seen.contains(first.internalPointer()))
      continue;
    seen.insert(first.internalPointer());
    for (int row = 0; row < rows; ++row)
      for (int column = 0; column < columns; ++column) {
        if (--places < 0) {
          *isWhole = false;
          return QModelIndex();
        }
        const QModelIndex each = model->index(row, column, parent);
        if (!each.isValid())
          continue;
        if (each.internalPointer() == inside)
          return each;
        if (model->hasChildren(each))
          parents.append(each);
      }
  }
  return QModelIndex();
}

//  Finds out about an index nobody knows the age of, as one out of a
//  QVariant. Says 'Unknown' where Python is to say more about its model.
CuteState cuteResolve(const QModelIndex &index, CuteKept &kept) {
  CuteBook &book = cuteBook();
  {
    QMutexLocker locker(&book.lock);
    const bool isEnded = book.ended.contains(index.model());
    const auto found = book.packed.constFind(CuteCell(index));
    if (found != book.packed.constEnd() &&
        (isEnded || found->first.noted->model)) {
      const CuteKept known = found->first;
      locker.unlock();
      kept = known.another();
      return There;
    }
    kept.noted = book.models.value(index.model());
    if (!kept.noted)
      return isEnded ? ModelGone : Unknown;
  }
  const QAbstractItemModel *model = kept.noted->model.data();
  if (!model)
    return ModelGone;
  const CuteInside inside = kept.noted->inside;
  QModelIndex fresh = index;
  if (inside == CuteInside::Through) {
    const QModelIndex inner = cuteInnerOf(index);
    if (inner.isValid()) {
      CuteKept own;
      const CuteState state = cuteResolve(inner, own);
      if (state == Unknown)
        return Unknown;
      if (state == There)
        kept.held = std::make_shared<CuteThroughHold>(inner, own);
      else
        kept.held = std::make_shared<CuteLostHold>();
    }
    kept.doubted = false;
    return There;
  }
  if (inside != CuteInside::Nothing && inside != CuteInside::Joined &&
      index.internalPointer()) {
    if (inside == CuteInside::Items) {
      QMutexLocker locker(&book.lock);
      if (const auto found =
              book.items.value(index.internalPointer()).lock()) {
        kept.held = found;
        kept.doubted = false;
        return There;
      }
    }
    bool isWhole = false;
    fresh = cuteFindInModel(model, index, &isWhole);
    if (!fresh.isValid()) {
      //  Where it was not looked for everywhere nobody knows, as in C++.
      if (isWhole)
        kept.held = std::make_shared<CuteLostHold>();
      kept.doubted = false;
      return There;
    }
  }
  if (cuteHoldFresh(fresh, kept))
    return Unknown;
  kept.doubted = false;
  return There;
}

//  Whether an index the program has is there; see 'CuteState'.
CuteState cuteStateOf(QModelIndex *index) {
  CuteBook &book = cuteBook();
  CuteKept kept;
  {
    QMutexLocker locker(&book.lock);
    const auto found = book.indexes.constFind(index);
    if (found == book.indexes.constEnd())
      return There;
    kept = *found;
  }
  if (kept.doubted) {
    const CuteState state = cuteResolve(*index, kept);
    if (state != There)
      return state;
    CuteKept before;
    QMutexLocker locker(&book.lock);
    before = std::exchange(book.indexes[index], kept);
    locker.unlock();
  }
  return cuteSettle(kept, *index);
}

//  Puts down what tells of an index, in the place of what did.
void cutePut(const QModelIndex *index, const CuteKept &kept) {
  CuteKept before;
  QMutexLocker locker(&cuteBook().lock);
  before = std::exchange(cuteBook().indexes[index], kept);
  locker.unlock();
}

//  An item goes: its destructor calls this; see 'join'.
void cuteItemWent(const void *item) {
  CuteBook &book = cuteBook();
  std::shared_ptr<CuteItemHold> held;
  QMutexLocker locker(&book.lock);
  const auto found = book.items.constFind(item);
  if (found == book.items.constEnd())
    return;
  held = found->lock();
  book.items.erase(found);
  if (held)
    held->end();
  locker.unlock();
}

}  // namespace

//  One index was made as a copy of another: what is known of that one is
//  known of it. See 'q_model_index.cpp' and 'cute_slot_object.cpp'.
void cuteIndexCopied(const QModelIndex *from, const QModelIndex *to) {
  CuteBook &book = cuteBook();
  CuteKept kept;
  {
    QMutexLocker locker(&book.lock);
    const auto found = book.indexes.constFind(from);
    if (found == book.indexes.constEnd())
      return;
    kept = *found;
  }
  cutePut(to, kept.another());
}

//  Python removes an index.
void cuteIndexDropped(const QModelIndex *index) {
  CuteKept kept;
  QMutexLocker locker(&cuteBook().lock);
  kept = cuteBook().indexes.take(index);
  locker.unlock();
}

//  An index was copied out of a list: what the list knows of it is known of
//  it, and where it knows nothing, nobody does.
void cuteIndexTaken(const void *list, const QModelIndex *index) {
  if (!index->isValid())
    return;
  CuteBook &book = cuteBook();
  CuteKept kept;
  {
    QMutexLocker locker(&book.lock);
    const auto cells = book.lists.constFind(list);
    if (cells != book.lists.constEnd())
      kept = cells->value(CuteCell(*index));
  }
  if (kept.noted) {
    cutePut(index, kept.another());
    return;
  }
  kept.doubted = true;
  cutePut(index, kept);
}

//  A list of indexes goes, or another one begins where one was.
void cuteIndexesDropped(const void *list) {
  CuteCells cells;
  QMutexLocker locker(&cuteBook().lock);
  cells = cuteBook().lists.take(list);
  locker.unlock();
}

//  An index of the program goes into a QVariant.
void cuteIndexPacked(const QModelIndex *index) {
  if (!index->isValid())
    return;
  CuteBook &book = cuteBook();
  CuteKept kept, before, oldest;
  const CuteCell cell(*index);
  {
    QMutexLocker locker(&book.lock);
    const auto found = book.indexes.constFind(index);
    if (found == book.indexes.constEnd() || found->doubted)
      return;
    kept = *found;
  }
  kept = kept.another();
  QMutexLocker locker(&book.lock);
  const quint64 number = ++book.packedCount;
  before = std::exchange(book.packed[cell], {kept, number}).first;
  book.packedOrder.enqueue({cell, number});
  if (book.packedOrder.size() > cutePackedMost) {
    const auto first = book.packedOrder.dequeue();
    const auto found = book.packed.constFind(first.first);
    if (found != book.packed.constEnd() && found->second == first.second) {
      oldest = found->first;
      book.packed.erase(found);
    }
  }
  locker.unlock();
}

//  A QObject has gone, as Qt's hook says of every one: a model, maybe. See
//  cute_loops.cpp.
void cuteObjectWent(const QObject *object) {
  if (!cuteModelCount.load(std::memory_order_relaxed))
    return;
  CuteBook &book = cuteBook();
  CuteNoted gone;
  QMutexLocker locker(&book.lock);
  const auto found = book.models.constFind(object);
  if (found == book.models.constEnd())
    return;
  gone = *found;
  book.models.erase(found);
  --cuteModelCount;
  book.ended.insert(object);
  ++cuteEndedCount;
  locker.unlock();
}

//  One has come, where a model may have been that is gone.
void cuteObjectCame(const QObject *object) {
  if (!cuteEndedCount.load(std::memory_order_relaxed))
    return;
  CuteBook &book = cuteBook();
  const QMutexLocker locker(&book.lock);
  if (book.ended.remove(object))
    --cuteEndedCount;
}

//  A filter has made its rows anew and could tell nobody.
void cuteFilterRemade(const QAbstractItemModel *filter) {
  if (filter->signalsBlocked())
    if (const CuteNoted noted = cuteNotedOf(filter))
      ++noted->remade;
}

//  Notes an index Qt has given just now, which the program has from here on.
//  Gives the address of a model Python is to say more about first, or null.
extern "C" Q_DECL_EXPORT
const void *ritual_cute_index_keep(const QModelIndex *index) {
  if (!index->isValid())
    return nullptr;
  CuteBook &book = cuteBook();
  CuteKept kept;
  {
    QMutexLocker locker(&book.lock);
    //  A copy, or one out of a list.
    if (book.indexes.contains(index))
      return nullptr;
    kept.noted = book.models.value(index->model());
    if (kept.noted && kept.noted->inside == CuteInside::Nothing) {
      book.indexes.insert(index, kept);
      return nullptr;
    }
  }
  if (const QAbstractItemModel *asks = cuteHoldFresh(*index, kept))
    return asks;
  cutePut(index, kept);
  return nullptr;
}

//  Python says of a model that is there whether the program makes its
//  indexes itself: what is inside of them is Qt's still, as long as it makes
//  none by 'createIndex'; see 'ritual_cute_index_trust'. Gives the part of
//  Qt whose items it has, 1 for QtGui and 2 for QtWidgets, until that has
//  been joined; else 0, or -1 where there is another QObject since, and no
//  model.
extern "C" Q_DECL_EXPORT
int ritual_cute_index_learn(QObject *object, bool ownIndexes) {
  auto *model = qobject_cast<QAbstractItemModel *>(object);
  if (!model)
    return -1;
  CuteNoted noted = cuteNotedOf(model);
  if (!noted) {
    noted = std::make_shared<CuteModel>();
    noted->model = model;
    noted->isOwn = ownIndexes;
    cuteFindInside(*noted, model);
    CuteBook &book = cuteBook();
    CuteNoted before;
    {
      QMutexLocker locker(&book.lock);
      before = std::exchange(book.models[model], noted);
      if (!before)
        ++cuteModelCount;
    }
    if (noted->inside == CuteInside::Filter)
      cuteListenToFilter(noted);
  }
  return cuteTellCalls[noted->part].load() ? 0 : noted->part;
}

//  Takes what gives an item of a part of Qt a destructor that tells.
extern "C" Q_DECL_EXPORT
void ritual_cute_index_join(int part, void *call) {
  if (part == 1 || part == 2)
    cuteTellCalls[part].store(call);
}

//  Gives what such a destructor is to call.
extern "C" Q_DECL_EXPORT
void *ritual_cute_index_went_call() {
  return reinterpret_cast<void *>(&cuteItemWent);
}

//  Notes an index the program made by 'createIndex': nobody but the program
//  knows what is inside of it. Nor of any other of the model from here on,
//  where that has an 'index' of its own, or something is inside of this one:
//  Qt may hand it back as any other.
extern "C" Q_DECL_EXPORT
const void *ritual_cute_index_trust(const QModelIndex *index) {
  if (!index->isValid())
    return nullptr;
  CuteKept kept;
  kept.noted = cuteNotedOf(index->model());
  if (!kept.noted)
    return index->model();
  if (kept.noted->isOwn || index->internalPointer())
    kept.noted->inside = CuteInside::Nothing;
  cutePut(index, kept);
  return nullptr;
}

//  Notes an index nobody knows the age of: it is looked for in its model
//  before Qt reads it, and not sooner.
extern "C" Q_DECL_EXPORT
void ritual_cute_index_doubt(const QModelIndex *index) {
  if (!index->isValid())
    return;
  CuteBook &book = cuteBook();
  {
    QMutexLocker locker(&book.lock);
    //  A copy of one that is known.
    if (book.indexes.contains(index))
      return;
  }
  CuteKept kept;
  kept.doubted = true;
  cutePut(index, kept);
}

//  Says whether Qt may read what an index of the program says: 0 for yes, 1
//  where its model is gone, 2 where its row is, and 3 where Python is to say
//  more about the model first.
extern "C" Q_DECL_EXPORT
int ritual_cute_index_state(QModelIndex *index) {
  return cuteStateOf(index);
}

//  Notes every index of a list Qt has given just now; as
//  'ritual_cute_index_keep'.
extern "C" Q_DECL_EXPORT
const void *ritual_cute_indexes_keep(const QList<QModelIndex> *list) {
  CuteCells cells;
  for (const QModelIndex &index : *list) {
    if (!index.isValid())
      continue;
    const CuteCell cell(index);
    if (cells.contains(cell))
      continue;
    CuteKept kept;
    if (const QAbstractItemModel *asks = cuteHoldFresh(index, kept))
      return asks;
    cells.insert(cell, kept);
  }
  QMutexLocker locker(&cuteBook().lock);
  cuteBook().lists[list].swap(cells);
  locker.unlock();
  return nullptr;
}

//  Has a list know of an index the program puts into it what is known of
//  that.
extern "C" Q_DECL_EXPORT
void ritual_cute_indexes_give(
    const QList<QModelIndex> *list, const QModelIndex *index) {
  if (!index->isValid())
    return;
  CuteBook &book = cuteBook();
  CuteKept kept, before;
  CuteCells old;
  {
    QMutexLocker locker(&book.lock);
    const auto found = book.indexes.constFind(index);
    if (found == book.indexes.constEnd())
      return;
    kept = *found;
  }
  kept = kept.another();
  QMutexLocker locker(&book.lock);
  CuteCells &cells = book.lists[list];
  before = std::exchange(cells[CuteCell(*index)], kept);
  if (cells.size() > 64 + 2 * list->size()) {
    //  One that is emptied and filled again and again.
    old.swap(cells);
    for (const QModelIndex &each : *list) {
      const auto found = old.constFind(CuteCell(each));
      if (found != old.constEnd())
        cells.insert(found.key(), *found);
    }
  }
  locker.unlock();
}

//  Says whether Qt may read the indexes of a list, as
//  'ritual_cute_index_state' does of one. Those that have another address
//  now are given it in the list.
extern "C" Q_DECL_EXPORT
int ritual_cute_indexes_state(QList<QModelIndex> *list) {
  CuteBook &book = cuteBook();
  for (qsizetype place = 0; place < list->size(); ++place) {
    const QModelIndex was = list->at(place);
    if (!was.isValid())
      continue;
    const CuteCell cell(was);
    CuteKept kept;
    {
      QMutexLocker locker(&book.lock);
      const auto cells = book.lists.constFind(list);
      if (cells != book.lists.constEnd())
        kept = cells->value(cell);
    }
    const bool isNew = !kept.noted || kept.doubted;
    if (isNew) {
      const CuteState state = cuteResolve(was, kept);
      if (state != There)
        return state;
    }
    QModelIndex now = was;
    const CuteState state = cuteSettle(kept, now);
    const bool isMoved = now.internalPointer() != was.internalPointer();
    if (isNew || isMoved) {
      CuteKept before;
      QMutexLocker locker(&book.lock);
      before = std::exchange(book.lists[list][CuteCell(now)], kept);
      locker.unlock();
    }
    if (state != There)
      return state;
    if (isMoved)
      list->replace(place, now);
  }
  return There;
}
#endif  // QT_CONFIG(itemmodel)
