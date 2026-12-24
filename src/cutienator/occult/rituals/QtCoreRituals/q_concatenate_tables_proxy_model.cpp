//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qconcatenatetablesproxymodel.h, Qt 6.12.0. Changes made here are
//  lost, save CuteJoinedTables and all that is made of it, written by hand
//  on 2026-12-23, and 'CuteQConcatenateTablesProxyModel',
//  'CutePlacedQConcatenateTablesProxyModel',
//  'ritual_cute_placed_size_QConcatenateTablesProxyModel',
//  'ritual_cute_place_QConcatenateTablesProxyModel', written by hand on
//  2026-12-24, and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <new>
#include <QtCore/qglobal.h>
#if QT_CONFIG(concatenatetablesproxymodel) && QT_CONFIG(proxymodel)
#if QT_CONFIG(concatenatetablesproxymodel)
#include <QtCore/qconcatenatetablesproxymodel.h>
#include <QtCore/qstring.h>
#include <QtCore/qabstractitemmodel.h>
#include <QtCore/qvariant.h>
#include <QtCore/qsize.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <QtCore/qabstractproxymodel.h>
#include <QtCore/qmimedata.h>
#include <QtCore/qmutex.h>
#include <QtCore/qpointer.h>
#include <atomic>
#include <iterator>
#include <cstring>
#include <limits>
#include <typeinfo>
#include <utility>

//  By hand on 2026-12-23 (the ledger's P241): the joining proxy looks before
//  Qt reads. Qt keeps the bare address of each source, and is never told as
//  one goes: the next use of the proxy ended the program. Nor does it look
//  whether there is a source for a row, as there is none where one lost rows
//  with its signals blocked.

//  What cute_loops.cpp calls as a QObject goes, once a source was added.
extern std::atomic<void (*)(const QObject *)> cuteSourceWentCall;

namespace {

//  A source that is taken out as it goes, with the rows and columns the
//  proxy knows of it, before those that were gone about earlier.
struct CuteGoing {
  const QAbstractItemModel *source;
  int rows;
  int columns;
  const CuteGoing *before;
};
thread_local const CuteGoing *cuteGoing = nullptr;

//  What answers for a source as it goes. By then it is a QObject and nothing
//  more, and has no functions of a model; Qt asks it for its rows, though,
//  to take it out. It has nothing of its own: it stands in for another.
class CuteGoingSource final : public QAbstractItemModel {
public:
  int rowCount(const QModelIndex &parent = QModelIndex()) const override {
    const CuteGoing *mine = parent.isValid() ? nullptr : known();
    return mine ? mine->rows : 0;
  }
  int columnCount(const QModelIndex &parent = QModelIndex()) const override {
    const CuteGoing *mine = parent.isValid() ? nullptr : known();
    return mine ? mine->columns : 0;
  }
  QModelIndex index(
      int row,
      int column,
      const QModelIndex &parent = QModelIndex()) const override {
    if (parent.isValid() || row < 0 || column < 0)
      return QModelIndex();
    return createIndex(row, column);
  }
  QModelIndex parent(const QModelIndex &) const override {
    return QModelIndex();
  }
  QVariant data(const QModelIndex &, int) const override {
    return QVariant();
  }
  QVariant headerData(int, Qt::Orientation, int) const override {
    return QVariant();
  }
  Qt::ItemFlags flags(const QModelIndex &) const override {
    return Qt::NoItemFlags;
  }
  QHash<int, QByteArray> roleNames() const override { return {}; }
  QStringList mimeTypes() const override { return {}; }
  QMimeData *mimeData(const QModelIndexList &) const override {
    return nullptr;
  }
  bool canDropMimeData(const QMimeData *, Qt::DropAction, int, int,
                       const QModelIndex &) const override {
    return false;
  }
  bool dropMimeData(const QMimeData *, Qt::DropAction, int, int,
                    const QModelIndex &) override {
    return false;
  }

private:
  const CuteGoing *known() const {
    for (const CuteGoing *each = cuteGoing; each; each = each->before)
      if (each->source == this)
        return each;
    return nullptr;
  }
};

//  Has a CuteGoingSource answer for a source that goes, for as long as this
//  is there: the first bytes of an object give the address of the table of
//  its virtual functions. See also cute_ends.cpp of QtGui.
class CuteStandIn {
public:
  CuteStandIn(QAbstractItemModel *source, int rows, int columns)
      : m_going{source, rows, columns, cuteGoing},
        m_place(static_cast<void *>(source)) {
    static void *const table = [] {
      void *found = nullptr;
      std::memcpy(&found, static_cast<void *>(new CuteGoingSource),
                  sizeof(found));
      return found;
    }();
    std::memcpy(&m_was, m_place, sizeof(m_was));
    std::memcpy(m_place, &table, sizeof(table));
    cuteGoing = &m_going;
  }
  ~CuteStandIn() {
    cuteGoing = m_going.before;
    std::memcpy(m_place, &m_was, sizeof(m_was));
  }
  Q_DISABLE_COPY_MOVE(CuteStandIn)

private:
  const CuteGoing m_going;
  void *const m_place;
  void *m_was = nullptr;
};

//  A source with no rows that says it was reset: that has the proxy count
//  the rows of every source anew, for which Qt has no function.
class CuteNoRows final : public QAbstractTableModel {
public:
  int rowCount(const QModelIndex & = QModelIndex()) const override {
    return 0;
  }
  int columnCount(const QModelIndex & = QModelIndex()) const override {
    return std::numeric_limits<int>::max();
  }
  QVariant data(const QModelIndex &, int) const override {
    return QVariant();
  }
  QHash<int, QByteArray> roleNames() const override { return {}; }
  void tell() {
    beginResetModel();
    endResetModel();
  }
};

class CuteJoinedTables;

//  The proxies each source is in, by its address.
struct CuteJoins {
  QBasicMutex lock;
  QHash<const QObject *, QList<CuteJoinedTables *>> proxies;
};
CuteJoins &cuteJoins() {
  static CuteJoins *const joins = new CuteJoins;
  return *joins;
}

//  Qt's joining proxy, which takes a source out as it goes.
class CuteJoinedTables : public QConcatenateTablesProxyModel {
public:
  explicit CuteJoinedTables(QObject *parent = nullptr)
      : QConcatenateTablesProxyModel(parent) {}
  ~CuteJoinedTables() override {
    for (const Source &each : std::as_const(m_sources))
      note(each.source, false);
  }

  //  Adds a source, and says whether it did: not where it is one already.
  bool takeIn(QAbstractItemModel *source) {
    dropGoing();
    if (sourceModels().contains(source))
      return false;
    if (isStale())
      shake();
    cuteSourceWentCall.store(&CuteJoinedTables::sourceWent);
    note(source, true);
    m_sources.append({source, source, source->rowCount(), ++m_count});
    listen(source, true);
    QConcatenateTablesProxyModel::addSourceModel(source);
    listen(source, false);
    settle();
    return true;
  }

  //  Takes a source out, and says whether it was one.
  bool takeOut(QAbstractItemModel *source) {
    dropGoing();
    Source *const mine = find(source);
    if (!mine || mine->isLeaving)
      return false;
    if (isStale())
      shake();
    mine->isLeaving = true;
    mine->isChanging = false;
    const quint64 number = mine->number;
    if (isAnyChanging())
      shake();
    QObject::disconnect(source, nullptr, &m_ear, nullptr);
    QConcatenateTablesProxyModel::removeSourceModel(source);
    forget(source, number);
    settle();
    return true;
  }

  //  Takes out each source that goes just now. It is safe to use until the
  //  end of its destructor, where 'sourceWent' calls this at the latest.
  void dropGoing() const {
    for (const Source &each : m_sources)
      if (!each.there && !each.isLeaving) {
        const_cast<CuteJoinedTables *>(this)->drop(each);
        return;
      }
  }

  //  Gives the sources there are, without one that is on its way out.
  QList<QAbstractItemModel *> sourcesThere() const {
    dropGoing();
    QList<QAbstractItemModel *> out;
    for (const Source &each : m_sources)
      if (each.there && !each.isLeaving)
        out.append(each.source);
    return out;
  }

  //  Gives the place in its source, or none where there is no source.
  QModelIndex placeInSource(const QModelIndex &index) const {
    dropGoing();
    const QModelIndex out = mapToSource(index);
    for (const Source &each : m_sources)
      if (each.source == out.model() && each.there)
        return out;
    return QModelIndex();
  }

  //  Whether some places are all there, and of one source: Qt takes it to be
  //  so where they are dragged.
  bool isOfOneSource(const QModelIndexList &indexes) const {
    dropGoing();
    const QAbstractItemModel *source = nullptr;
    for (const QModelIndex &index : indexes) {
      const QModelIndex inner = mapToSource(index);
      if (!inner.isValid() || (source && inner.model() != source &&
                               !isWrittenInPython(source)))
        return false;
      if (!source)
        source = inner.model();
    }
    return true;
  }

  //  Whether a model is of a class a program built on one with no rows of
  //  its own: such a one reads what an index says, and nothing behind it,
  //  so it may be handed those of another.
  static bool isWrittenInPython(const QAbstractItemModel *model) {
    return std::strstr(typeid(*model).name(), "CuteQAbstract");
  }

  QVariant data(const QModelIndex &index, int role) const override {
    dropGoing();
    return QConcatenateTablesProxyModel::data(index, role);
  }
  bool setData(const QModelIndex &index, const QVariant &value,
               int role) override {
    dropGoing();
    return mapToSource(index).isValid() &&
        QConcatenateTablesProxyModel::setData(index, value, role);
  }
  QMap<int, QVariant> itemData(const QModelIndex &index) const override {
    dropGoing();
    if (!mapToSource(index).isValid())
      return {};
    return QConcatenateTablesProxyModel::itemData(index);
  }
  bool setItemData(const QModelIndex &index,
                   const QMap<int, QVariant> &roles) override {
    dropGoing();
    return mapToSource(index).isValid() &&
        QConcatenateTablesProxyModel::setItemData(index, roles);
  }
  Qt::ItemFlags flags(const QModelIndex &index) const override {
    dropGoing();
    if (!index.isValid())
      return QConcatenateTablesProxyModel::flags(index);
    //  As Qt's own, which looks for the source as well.
    const QModelIndex inner = mapToSource(index);
    return inner.isValid() ? inner.flags() : Qt::NoItemFlags;
  }
  QModelIndex index(int row, int column,
                    const QModelIndex &parent) const override {
    dropGoing();
    if (!hasIndex(row, column, parent))
      return QModelIndex();
    const At at = sourceAt(row);
    if (!at.source)
      return QModelIndex();
    return mapFromSource(at.source->index(at.row, column));
  }
  QVariant headerData(int section, Qt::Orientation orientation,
                      int role) const override {
    dropGoing();
    if (orientation == Qt::Vertical && !sourceAt(section).source)
      return QVariant();
    return QConcatenateTablesProxyModel::headerData(
        section, orientation, role);
  }
  QStringList mimeTypes() const override {
    dropGoing();
    return QConcatenateTablesProxyModel::mimeTypes();
  }
  QMimeData *mimeData(const QModelIndexList &indexes) const override {
    if (isOfOneSource(indexes))
      return QConcatenateTablesProxyModel::mimeData(indexes);
    qWarning("QConcatenateTablesProxyModel: rows of several sources cannot "
             "be dragged together");
    return nullptr;
  }
  bool canDropMimeData(const QMimeData *data, Qt::DropAction action, int row,
                       int column, const QModelIndex &parent) const override {
    dropGoing();
    return canLand(row, parent) &&
        QConcatenateTablesProxyModel::canDropMimeData(
            data, action, row, column, parent);
  }
  bool dropMimeData(const QMimeData *data, Qt::DropAction action, int row,
                    int column, const QModelIndex &parent) override {
    dropGoing();
    return canLand(row, parent) &&
        QConcatenateTablesProxyModel::dropMimeData(
            data, action, row, column, parent);
  }
  QSize span(const QModelIndex &index) const override {
    dropGoing();
    if (!mapToSource(index).isValid())
      return QSize();
    return QConcatenateTablesProxyModel::span(index);
  }
  QHash<int, QByteArray> roleNames() const override {
    dropGoing();
    return QConcatenateTablesProxyModel::roleNames();
  }

private:
  //  What is known of one source.
  struct Source {
    QAbstractItemModel *source;
    QPointer<QAbstractItemModel> there;
    int rows;                 //  as many as Qt's proxy has of it
    quint64 number;
    bool isChanging = false;  //  it said it is about to, and not yet that
    bool isLeaving = false;   //  Qt takes it out
    bool isLaying = false;    //  as isChanging, for its layout
  };
  struct At {
    QAbstractItemModel *source = nullptr;
    int row = -1;
  };

  Source *find(const QAbstractItemModel *source) {
    for (Source &each : m_sources)
      if (each.source == source)
        return &each;
    return nullptr;
  }

  bool isAnyChanging() const {
    for (const Source &each : m_sources)
      if (each.isChanging || each.isLaying)
        return true;
    return false;
  }

  //  Whether a source, but for one, has other rows than Qt's proxy heard of,
  //  as after a change with its signals blocked: the numbers of what comes
  //  next would not fit.
  bool isStale(const QAbstractItemModel *but = nullptr) const {
    for (const Source &each : m_sources)
      if (each.source != but && each.there &&
          each.source->rowCount() != each.rows)
        return true;
    return false;
  }

  //  Gives the source a row is of, as Qt finds it, or none.
  At sourceAt(int row) const {
    if (row < 0)
      return {};
    const QList<QAbstractItemModel *> sources = sourceModels();
    for (QAbstractItemModel *source : sources) {
      const int rows = source->rowCount();
      if (row < rows)
        return {source, row};
      row -= rows;
    }
    return {};
  }

  //  Whether something can be dropped there, as Qt reads the place: into a
  //  row, before one, or behind the last.
  bool canLand(int row, const QModelIndex &parent) const {
    if (parent.isValid())
      return mapToSource(parent).isValid();
    return row == -1 || row == QConcatenateTablesProxyModel::rowCount() ||
        sourceAt(row).source;
  }

  //  Notes that a source is in this proxy, or is not any more.
  void note(const QAbstractItemModel *source, bool isIn) {
    CuteJoins &joins = cuteJoins();
    const QMutexLocker locker(&joins.lock);
    QList<CuteJoinedTables *> &proxies = joins.proxies[source];
    if (isIn)
      proxies.append(this);
    else
      proxies.removeOne(this);
    if (proxies.isEmpty())
      joins.proxies.remove(source);
  }

  void forget(const QAbstractItemModel *source, quint64 number) {
    note(source, false);
    m_sources.removeIf(
        [number](const Source &each) { return each.number == number; });
  }

  //  Takes out one source that goes, and with it any other that does.
  void drop(const Source &given) {
    Source &mine = *find(given.source);
    QAbstractItemModel *const source = mine.source;
    const quint64 number = mine.number;
    mine.isLeaving = true;
    mine.isChanging = false;
    if (isAnyChanging() || isStale())
      shake();
    {
      const CuteStandIn standIn(source, mine.rows,
                                QConcatenateTablesProxyModel::columnCount());
      dropGoing();
      QConcatenateTablesProxyModel::removeSourceModel(source);
    }
    forget(source, number);
    settle();
  }

  //  What comes next is in the middle of a change of a source, which Qt goes
  //  on with by the numbers it had before, or is counted by numbers nobody
  //  heard of: nobody hears of it, and everybody is told to look anew.
  void shake() {
    if (m_isShaken)
      return;
    m_isShaken = true;
    m_wasBlocked = blockSignals(true);
  }

  void settle() {
    if (!m_isShaken || isAnyChanging())
      return;
    m_isShaken = false;
    blockSignals(m_wasBlocked);
    recount();
  }

  //  Whether the sources have other rows or columns than Qt's proxy.
  bool isOther() const {
    int columns = std::numeric_limits<int>::max();
    for (const Source &each : m_sources)
      if (each.there)
        columns = qMin(columns, each.source->columnCount());
    return isStale() ||
        (!m_sources.isEmpty() &&
         columns != QConcatenateTablesProxyModel::columnCount());
  }

  //  Looks at that once the program is back in the loop: it may have put in
  //  all its rows at once, and tell of them one by one.
  void lookLater() {
    if (m_isWaiting)
      return;
    m_isWaiting = true;
    QMetaObject::invokeMethod(this, [this] {
      m_isWaiting = false;
      dropGoing();
      if (!isAnyChanging() && isOther())
        recount();
    }, Qt::QueuedConnection);
  }

  void recount() {
    dropGoing();
    if (m_sources.isEmpty() || m_isRecounting)
      return;
    m_isRecounting = true;
    CuteNoRows none;
    QConcatenateTablesProxyModel::addSourceModel(&none);
    none.tell();
    QConcatenateTablesProxyModel::removeSourceModel(&none);
    countAll();
    m_isRecounting = false;
  }

  void countAll() {
    for (Source &each : m_sources)
      if (each.there)
        each.rows = each.source->rowCount();
  }

  //  A source says that it is about to have rows put in or taken out. Some
  //  programs say so a moment late, with the rows there or gone already.
  void hearRows(QAbstractItemModel *source, const QModelIndex &parent,
                int first, int last, bool isIn) {
    dropGoing();
    const Source *const mine = find(source);
    if (mine && !parent.isValid() && !isAnyChanging() &&
        (isStale(source) || (isIn ? first > mine->rows
                                  : last >= mine->rows))) {
      recount();
      m_isRecounted = true;
    }
    hearAbout(source);
  }

  //  The same for columns, of which the proxy has as many as the source with
  //  the fewest.
  void hearColumns(QAbstractItemModel *source, const QModelIndex &parent,
                   int first, int last) {
    dropGoing();
    if (!parent.isValid() && !isAnyChanging()) {
      int live = std::numeric_limits<int>::max();
      for (const Source &each : std::as_const(m_sources))
        if (each.there)
          live = qMin(live, each.source->columnCount());
      const int known = QConcatenateTablesProxyModel::columnCount();
      if (qAbs(live - known) > last - first + 1) {
        recount();
        m_isRecounted = true;
      }
    }
    hearAbout(source);
  }

  void hearAbout(const QAbstractItemModel *source) {
    dropGoing();
    if (Source *const mine = find(source))
      mine->isChanging = true;
  }

  //  One says that it has changed, and Qt's proxy has not heard it yet:
  //  how many rows more it has by that.
  void hearDone(const QAbstractItemModel *source, int more) {
    dropGoing();
    if (Source *const mine = find(source)) {
      mine->isChanging = false;
      mine->rows += more;
    }
  }

  //  Hears a source before Qt's proxy does, or after it.
  void listen(QAbstractItemModel *source, bool isBefore) {
    using Model = QAbstractItemModel;
    using Index = QModelIndex;
    const auto on = [this, source, isBefore](auto signal, auto call) {
      if (isBefore)
        connect(source, signal, &m_ear, call, Qt::DirectConnection);
      else
        connect(source, signal, &m_ear, [this] {
          settle();
          if (isAnyChanging())
            return;
          if (std::exchange(m_isRecounted, false) && isOther())
            recount();
          else
            lookLater();
        }, Qt::DirectConnection);
    };
    const auto done = [this, source] { hearDone(source, 0); };
    on(&Model::rowsInserted,
       [this, source](const Index &parent, int first, int last) {
         hearDone(source, parent.isValid() ? 0 : last - first + 1);
       });
    on(&Model::rowsRemoved,
       [this, source](const Index &parent, int first, int last) {
         hearDone(source, parent.isValid() ? 0 : first - last - 1);
       });
    on(&Model::rowsMoved, done);
    on(&Model::columnsInserted, done);
    on(&Model::columnsRemoved, done);
    on(&Model::columnsMoved, done);
    on(&Model::modelReset, [this, source] {
      hearDone(source, 0);
      countAll();
    });
    //  One in the middle of a change of rows ends nothing of that.
    on(&Model::layoutChanged, [this, source] {
      dropGoing();
      if (Source *const mine = find(source))
        mine->isLaying = false;
      if (!isAnyChanging() && isStale())
        recount();
    });
    if (!isBefore)
      return;
    const auto about = [this, source] { hearAbout(source); };
    on(&Model::rowsAboutToBeInserted,
       [this, source](const Index &parent, int first, int last) {
         hearRows(source, parent, first, last, true);
       });
    on(&Model::rowsAboutToBeRemoved,
       [this, source](const Index &parent, int first, int last) {
         hearRows(source, parent, first, last, false);
       });
    on(&Model::rowsAboutToBeMoved, [this, source](
           const Index &from, int, int last, const Index &, int row) {
      Source *const mine = find(source);
      if (mine && !from.isValid() && !isAnyChanging() &&
          (last >= mine->rows || row > mine->rows || isStale()))
        recount();
      hearAbout(source);
    });
    const auto columns = [this, source](
        const Index &parent, int first, int last) {
      hearColumns(source, parent, first, last);
    };
    on(&Model::columnsAboutToBeInserted, columns);
    on(&Model::columnsAboutToBeRemoved, columns);
    on(&Model::columnsAboutToBeMoved, about);
    on(&Model::layoutAboutToBeChanged, [this, source] {
      dropGoing();
      if (Source *const mine = find(source))
        mine->isLaying = true;
    });
    on(&Model::modelAboutToBeReset, about);
    on(&Model::dataChanged, [this] { dropGoing(); });
  }

  //  A QObject has come to the end of its destructor; see cute_loops.cpp.
  static void sourceWent(const QObject *object) {
    QList<QPointer<QObject>> proxies;
    {
      CuteJoins &joins = cuteJoins();
      const QMutexLocker locker(&joins.lock);
      const auto found = joins.proxies.constFind(object);
      if (found == joins.proxies.constEnd())
        return;
      for (CuteJoinedTables *each : *found)
        proxies.append(QPointer<QObject>(each));
    }
    for (const QPointer<QObject> &each : std::as_const(proxies))
      if (each)
        static_cast<CuteJoinedTables *>(each.data())->dropGoing();
  }

  QList<Source> m_sources;
  quint64 m_count = 0;
  bool m_isShaken = false;
  bool m_wasBlocked = false;
  bool m_isRecounting = false;
  bool m_isRecounted = false;  //  for the change that goes on
  bool m_isWaiting = false;
  //  What hears the sources: gone before the rest of the proxy is.
  QObject m_ear;
};

//  Every joining proxy is one Python made.
CuteJoinedTables *cuteJoined(QConcatenateTablesProxyModel *self) {
  return static_cast<CuteJoinedTables *>(self);
}
const CuteJoinedTables *cuteJoined(const QConcatenateTablesProxyModel *self) {
  return static_cast<const CuteJoinedTables *>(self);
}

}  // namespace


//  A QConcatenateTablesProxyModel that Python can take functions over in. Every QConcatenateTablesProxyModel
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
typedef const QVariant * (*CuteQConcatenateTablesProxyModelCall0)(const void *, const QModelIndex *, int, int *);
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
typedef bool (*CuteQConcatenateTablesProxyModelCall1)(const void *, const QModelIndex *, const QVariant *, int, int *);
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
typedef const QMap<int, QVariant> * (*CuteQConcatenateTablesProxyModelCall2)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
typedef bool (*CuteQConcatenateTablesProxyModelCall3)(const void *, const QModelIndex *, const QMap<int, QVariant> *, int *);
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
typedef int (*CuteQConcatenateTablesProxyModelCall4)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
typedef const QModelIndex * (*CuteQConcatenateTablesProxyModelCall5)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
typedef const QModelIndex * (*CuteQConcatenateTablesProxyModelCall6)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
typedef int (*CuteQConcatenateTablesProxyModelCall7)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
typedef const QVariant * (*CuteQConcatenateTablesProxyModelCall8)(const void *, int, int, int, int *);
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
typedef int (*CuteQConcatenateTablesProxyModelCall9)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
typedef const QList<QString> * (*CuteQConcatenateTablesProxyModelCall10)(const void *, int *);
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
typedef void * (*CuteQConcatenateTablesProxyModelCall11)(const void *, const QList<QModelIndex> *, int *);
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
typedef bool (*CuteQConcatenateTablesProxyModelCall12)(const void *, const QMimeData *, int, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
typedef bool (*CuteQConcatenateTablesProxyModelCall13)(const void *, const QMimeData *, int, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
typedef const QSize * (*CuteQConcatenateTablesProxyModelCall14)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
typedef const QHash<int, QByteArray> * (*CuteQConcatenateTablesProxyModelCall15)(const void *, int *);
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QModelIndex * (*CuteQConcatenateTablesProxyModelCall16)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQConcatenateTablesProxyModelCall17)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQConcatenateTablesProxyModelCall18)(const void *, int, int, const QVariant *, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQConcatenateTablesProxyModelCall19)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef int (*CuteQConcatenateTablesProxyModelCall20)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef int (*CuteQConcatenateTablesProxyModelCall21)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQConcatenateTablesProxyModelCall22)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQConcatenateTablesProxyModelCall23)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQConcatenateTablesProxyModelCall24)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQConcatenateTablesProxyModelCall25)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQConcatenateTablesProxyModelCall26)(const void *, const QModelIndex *, int, int, const QModelIndex *, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQConcatenateTablesProxyModelCall27)(const void *, const QModelIndex *, int, int, const QModelIndex *, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQConcatenateTablesProxyModelCall28)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQConcatenateTablesProxyModelCall29)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQConcatenateTablesProxyModelCall30)(const void *, int, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QModelIndex * (*CuteQConcatenateTablesProxyModelCall31)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QList<QModelIndex> * (*CuteQConcatenateTablesProxyModelCall32)(const void *, const QModelIndex *, int, const QVariant *, int, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQConcatenateTablesProxyModelCall33)(const void *, const QModelIndex *, const QModelRoleDataSpan *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQConcatenateTablesProxyModelCall34)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQConcatenateTablesProxyModelCall35)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQConcatenateTablesProxyModelCall36)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQConcatenateTablesProxyModelCall37)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQConcatenateTablesProxyModelCall38)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQConcatenateTablesProxyModelCall39)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQConcatenateTablesProxyModelCall40)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQConcatenateTablesProxyModelCall41)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQConcatenateTablesProxyModelCall42)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQConcatenateTablesProxyModelCall43)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQConcatenateTablesProxyModel : public CuteJoinedTables {
public:
  using CuteJoinedTables::CuteJoinedTables;
  void *taken[44] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel4dataERK11QModelIndexi")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel7setDataERK11QModelIndexRK8QVarianti")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel8itemDataERK11QModelIndex")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel11setItemDataERK11QModelIndexRK4QMapIi8QVariantE")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel5flagsERK11QModelIndex")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel5indexEiiRK11QModelIndex")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel6parentERK11QModelIndex")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel8rowCountERK11QModelIndex")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel10headerDataEiN2Qt11OrientationEi")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel11columnCountERK11QModelIndex")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel9mimeTypesEv")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel8mimeDataERK5QListI11QModelIndexE")) {
      taken[11] = call;
      return true;
    }
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel15canDropMimeDataEPK9QMimeDataN2Qt10DropActionEiiRK11QModelIndex")) {
      taken[12] = call;
      return true;
    }
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel12dropMimeDataEPK9QMimeDataN2Qt10DropActionEiiRK11QModelIndex")) {
      taken[13] = call;
      return true;
    }
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel4spanERK11QModelIndex")) {
      taken[14] = call;
      return true;
    }
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel9roleNamesEv")) {
      taken[15] = call;
      return true;
    }
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel7siblingEiiRK11QModelIndex")) {
      taken[16] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel11hasChildrenERK11QModelIndex")) {
      taken[17] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel13setHeaderDataEiN2Qt11OrientationERK8QVarianti")) {
      taken[18] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel13clearItemDataERK11QModelIndex")) {
      taken[19] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel20supportedDropActionsEv")) {
      taken[20] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel20supportedDragActionsEv")) {
      taken[21] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel10insertRowsEiiRK11QModelIndex")) {
      taken[22] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel13insertColumnsEiiRK11QModelIndex")) {
      taken[23] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel10removeRowsEiiRK11QModelIndex")) {
      taken[24] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel13removeColumnsEiiRK11QModelIndex")) {
      taken[25] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel8moveRowsERK11QModelIndexiiS2_i")) {
      taken[26] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel11moveColumnsERK11QModelIndexiiS2_i")) {
      taken[27] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel9fetchMoreERK11QModelIndex")) {
      taken[28] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel12canFetchMoreERK11QModelIndex")) {
      taken[29] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel4sortEiN2Qt9SortOrderE")) {
      taken[30] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel5buddyERK11QModelIndex")) {
      taken[31] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel5matchERK11QModelIndexiRK8QVarianti6QFlagsIN2Qt9MatchFlagEE")) {
      taken[32] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel9multiDataERK11QModelIndex18QModelRoleDataSpan")) {
      taken[33] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel6submitEv")) {
      taken[34] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel6revertEv")) {
      taken[35] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel17resetInternalDataEv")) {
      taken[36] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[37] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[38] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[39] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[40] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[41] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[42] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[43] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
  //  QVariant QConcatenateTablesProxyModel::data(const QModelIndex &index,
  //      int role) const
  QVariant data(const QModelIndex &index, int role) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall0 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall0>(taken[0]);
      const QVariant * cuteGiven = cuteCall(this, &index, role, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return CuteJoinedTables::data(index, role);
  }
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
  //  bool QConcatenateTablesProxyModel::setData(const QModelIndex &index,
  //      const QVariant &value, int role)
  bool setData(
      const QModelIndex &index,
      const QVariant &value,
      int role) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall1 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, &index, &value, role, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return CuteJoinedTables::setData(index, value, role);
  }
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
  //  QMap<int, QVariant> QConcatenateTablesProxyModel::itemData(const
  //      QModelIndex &proxyIndex) const
  QMap<int, QVariant> itemData(
      const QModelIndex &proxyIndex) const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall2 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall2>(taken[2]);
      const QMap<int, QVariant> * cuteGiven = cuteCall(this, &proxyIndex, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return CuteJoinedTables::itemData(proxyIndex);
  }
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
  //  bool QConcatenateTablesProxyModel::setItemData(const QModelIndex
  //      &index, const QMap<int, QVariant> &roles)
  bool setItemData(
      const QModelIndex &index,
      const QMap<int, QVariant> &roles) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall3 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall3>(taken[3]);
      bool cuteGiven = cuteCall(this, &index, &roles, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return CuteJoinedTables::setItemData(index, roles);
  }
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
  //  Qt::ItemFlags QConcatenateTablesProxyModel::flags(const QModelIndex
  //      &index) const
  Qt::ItemFlags flags(const QModelIndex &index) const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall4 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall4>(taken[4]);
      int cuteGiven = cuteCall(this, &index, &cuteHandled);
      if (cuteHandled) return QFlags<Qt::ItemFlag>::fromInt(cuteGiven);
    }
    return CuteJoinedTables::flags(index);
  }
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
  //  QModelIndex QConcatenateTablesProxyModel::index(int row, int column,
  //      const QModelIndex &parent) const
  QModelIndex index(
      int row,
      int column,
      const QModelIndex &parent) const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall5 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall5>(taken[5]);
      const QModelIndex * cuteGiven = cuteCall(this, row, column, &parent, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return CuteJoinedTables::index(row, column, parent);
  }
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
  //  QModelIndex QConcatenateTablesProxyModel::parent(const QModelIndex
  //      &index) const
  QModelIndex parent(const QModelIndex &index) const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall6 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall6>(taken[6]);
      const QModelIndex * cuteGiven = cuteCall(this, &index, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QConcatenateTablesProxyModel::parent(index);
  }
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
  //  int QConcatenateTablesProxyModel::rowCount(const QModelIndex &parent)
  //      const
  int rowCount(const QModelIndex &parent) const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall7 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall7>(taken[7]);
      int cuteGiven = cuteCall(this, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QConcatenateTablesProxyModel::rowCount(parent);
  }
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
  //  QVariant QConcatenateTablesProxyModel::headerData(int section,
  //      Qt::Orientation orientation, int role) const
  QVariant headerData(
      int section,
      Qt::Orientation orientation,
      int role) const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall8 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall8>(taken[8]);
      const QVariant * cuteGiven = cuteCall(this, section, static_cast<int>(orientation), role, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return CuteJoinedTables::headerData(section, orientation, role);
  }
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
  //  int QConcatenateTablesProxyModel::columnCount(const QModelIndex
  //      &parent) const
  int columnCount(const QModelIndex &parent) const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall9 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall9>(taken[9]);
      int cuteGiven = cuteCall(this, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QConcatenateTablesProxyModel::columnCount(parent);
  }
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
  //  QStringList QConcatenateTablesProxyModel::mimeTypes() const
  QStringList mimeTypes() const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall10 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall10>(taken[10]);
      const QList<QString> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return CuteJoinedTables::mimeTypes();
  }
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
  //  QMimeData *QConcatenateTablesProxyModel::mimeData(const
  //      QModelIndexList &indexes) const
  QMimeData *mimeData(const QModelIndexList &indexes) const override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall11 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall11>(taken[11]);
      void * cuteGiven = cuteCall(this, &indexes, &cuteHandled);
      if (cuteHandled) return static_cast<QMimeData *>(cuteGiven);
    }
    return CuteJoinedTables::mimeData(indexes);
  }
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
  //  bool QConcatenateTablesProxyModel::canDropMimeData(const QMimeData
  //      *data, Qt::DropAction action, int row, int column, const
  //      QModelIndex &parent) const
  bool canDropMimeData(
      const QMimeData *data,
      Qt::DropAction action,
      int row,
      int column,
      const QModelIndex &parent) const override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall12 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall12>(taken[12]);
      bool cuteGiven = cuteCall(this, data, static_cast<int>(action), row, column, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return CuteJoinedTables::canDropMimeData(data, action, row, column, parent);
  }
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
  //  bool QConcatenateTablesProxyModel::dropMimeData(const QMimeData
  //      *data, Qt::DropAction action, int row, int column, const
  //      QModelIndex &parent)
  bool dropMimeData(
      const QMimeData *data,
      Qt::DropAction action,
      int row,
      int column,
      const QModelIndex &parent) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall13 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall13>(taken[13]);
      bool cuteGiven = cuteCall(this, data, static_cast<int>(action), row, column, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return CuteJoinedTables::dropMimeData(data, action, row, column, parent);
  }
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
  //  QSize QConcatenateTablesProxyModel::span(const QModelIndex &index)
  //      const
  QSize span(const QModelIndex &index) const override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall14 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall14>(taken[14]);
      const QSize * cuteGiven = cuteCall(this, &index, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return CuteJoinedTables::span(index);
  }
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
  //  QHash<int, QByteArray> QConcatenateTablesProxyModel::roleNames()
  //      const
  QHash<int, QByteArray> roleNames() const override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall15 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall15>(taken[15]);
      const QHash<int, QByteArray> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return CuteJoinedTables::roleNames();
  }
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QModelIndex QAbstractItemModel::sibling(int row, int column, const
  //      QModelIndex &idx) const
  QModelIndex sibling(
      int row,
      int column,
      const QModelIndex &idx) const override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall16 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall16>(taken[16]);
      const QModelIndex * cuteGiven = cuteCall(this, row, column, &idx, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractItemModel::sibling(row, column, idx);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  bool QAbstractItemModel::hasChildren(const QModelIndex &parent) const
  bool hasChildren(const QModelIndex &parent) const override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall17 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall17>(taken[17]);
      bool cuteGiven = cuteCall(this, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::hasChildren(parent);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  bool QAbstractItemModel::setHeaderData(int section, Qt::Orientation
  //      orientation, const QVariant &value, int role)
  bool setHeaderData(
      int section,
      Qt::Orientation orientation,
      const QVariant &value,
      int role) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall18 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall18>(taken[18]);
      bool cuteGiven = cuteCall(this, section, static_cast<int>(orientation), &value, role, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::setHeaderData(section, orientation, value, role);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  bool QAbstractItemModel::clearItemData(const QModelIndex &index)
  bool clearItemData(const QModelIndex &index) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall19 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall19>(taken[19]);
      bool cuteGiven = cuteCall(this, &index, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::clearItemData(index);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  Qt::DropActions QAbstractItemModel::supportedDropActions() const
  Qt::DropActions supportedDropActions() const override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall20 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall20>(taken[20]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return QFlags<Qt::DropAction>::fromInt(cuteGiven);
    }
    return QAbstractItemModel::supportedDropActions();
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  Qt::DropActions QAbstractItemModel::supportedDragActions() const
  Qt::DropActions supportedDragActions() const override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall21 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall21>(taken[21]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return QFlags<Qt::DropAction>::fromInt(cuteGiven);
    }
    return QAbstractItemModel::supportedDragActions();
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  bool QAbstractItemModel::insertRows(int row, int count, const
  //      QModelIndex &parent)
  bool insertRows(int row, int count, const QModelIndex &parent) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall22 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall22>(taken[22]);
      bool cuteGiven = cuteCall(this, row, count, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::insertRows(row, count, parent);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  bool QAbstractItemModel::insertColumns(int column, int count, const
  //      QModelIndex &parent)
  bool insertColumns(
      int column,
      int count,
      const QModelIndex &parent) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall23 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall23>(taken[23]);
      bool cuteGiven = cuteCall(this, column, count, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::insertColumns(column, count, parent);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  bool QAbstractItemModel::removeRows(int row, int count, const
  //      QModelIndex &parent)
  bool removeRows(int row, int count, const QModelIndex &parent) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall24 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall24>(taken[24]);
      bool cuteGiven = cuteCall(this, row, count, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::removeRows(row, count, parent);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  bool QAbstractItemModel::removeColumns(int column, int count, const
  //      QModelIndex &parent)
  bool removeColumns(
      int column,
      int count,
      const QModelIndex &parent) override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall25 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall25>(taken[25]);
      bool cuteGiven = cuteCall(this, column, count, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::removeColumns(column, count, parent);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  bool QAbstractItemModel::moveRows(const QModelIndex &sourceParent,
  //      int sourceRow, int count, const QModelIndex &destinationParent,
  //      int destinationChild)
  bool moveRows(
      const QModelIndex &sourceParent,
      int sourceRow,
      int count,
      const QModelIndex &destinationParent,
      int destinationChild) override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall26 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall26>(taken[26]);
      bool cuteGiven = cuteCall(this, &sourceParent, sourceRow, count, &destinationParent, destinationChild, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::moveRows(sourceParent, sourceRow, count, destinationParent, destinationChild);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  bool QAbstractItemModel::moveColumns(const QModelIndex &sourceParent,
  //      int sourceColumn, int count, const QModelIndex
  //      &destinationParent, int destinationChild)
  bool moveColumns(
      const QModelIndex &sourceParent,
      int sourceColumn,
      int count,
      const QModelIndex &destinationParent,
      int destinationChild) override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall27 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall27>(taken[27]);
      bool cuteGiven = cuteCall(this, &sourceParent, sourceColumn, count, &destinationParent, destinationChild, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::moveColumns(sourceParent, sourceColumn, count, destinationParent, destinationChild);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  void QAbstractItemModel::fetchMore(const QModelIndex &parent)
  void fetchMore(const QModelIndex &parent) override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall28 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall28>(taken[28]);
      cuteCall(this, &parent, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemModel::fetchMore(parent);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  bool QAbstractItemModel::canFetchMore(const QModelIndex &parent)
  //      const
  bool canFetchMore(const QModelIndex &parent) const override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall29 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall29>(taken[29]);
      bool cuteGiven = cuteCall(this, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::canFetchMore(parent);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  void QAbstractItemModel::sort(int column, Qt::SortOrder order)
  void sort(int column, Qt::SortOrder order) override {
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall30 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall30>(taken[30]);
      cuteCall(this, column, static_cast<int>(order), &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemModel::sort(column, order);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QModelIndex QAbstractItemModel::buddy(const QModelIndex &index) const
  QModelIndex buddy(const QModelIndex &index) const override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall31 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall31>(taken[31]);
      const QModelIndex * cuteGiven = cuteCall(this, &index, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractItemModel::buddy(index);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QModelIndexList QAbstractItemModel::match(const QModelIndex &start,
  //      int role, const QVariant &value, int hits, Qt::MatchFlags flags)
  //      const
  QModelIndexList match(
      const QModelIndex &start,
      int role,
      const QVariant &value,
      int hits,
      Qt::MatchFlags flags) const override {
    if (taken[32]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall32 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall32>(taken[32]);
      const QList<QModelIndex> * cuteGiven = cuteCall(this, &start, role, &value, hits, static_cast<int>(flags.toInt()), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractItemModel::match(start, role, value, hits, flags);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  void QAbstractItemModel::multiData(const QModelIndex &index,
  //      QModelRoleDataSpan roleDataSpan) const
  void multiData(
      const QModelIndex &index,
      QModelRoleDataSpan roleDataSpan) const override {
    if (taken[33]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall33 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall33>(taken[33]);
      cuteCall(this, &index, &roleDataSpan, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemModel::multiData(index, roleDataSpan);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  bool QAbstractItemModel::submit()
  bool submit() override {
    if (taken[34]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall34 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall34>(taken[34]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::submit();
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  void QAbstractItemModel::revert()
  void revert() override {
    if (taken[35]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall35 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall35>(taken[35]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemModel::revert();
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  void QAbstractItemModel::resetInternalData()
  void resetInternalData() override {
    if (taken[36]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall36 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall36>(taken[36]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemModel::resetInternalData();
  }
#endif  // QT_CONFIG(itemmodel)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[37]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall37 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall37>(taken[37]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[38]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall38 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall38>(taken[38]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[39]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall39 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall39>(taken[39]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[40]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall40 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall40>(taken[40]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[41]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall41 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall41>(taken[41]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[42]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall42 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall42>(taken[42]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[43]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall43 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall43>(taken[43]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::disconnectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  The extra method list of the class of Python this object is
  //  of: one for each class, made by ritual_cute_class_meta and
  //  handed over by ritual_cute_set_class_meta, with the function
  //  running its methods (cuteMetaInvoke of cute_slot_object). Qt
  //  asks 'metaObject()' for the list, as of every class moc
  //  wrote.
  const QMetaObject *cuteClassMeta = nullptr;
  int (*cuteMetaInvoke)(QObject *, const QMetaObject *, int,
                        void **) = nullptr;

  //  By hand on 2026-12-24 (the ledger's P288): the function reading and
  //  writing the properties of the list (cuteMetaProperty of
  //  cute_slot_object), handed over by ritual_cute_set_class_properties.
  bool (*cuteMetaProperty)(QObject *, const QMetaObject *,
                           QMetaObject::Call, int, void **) = nullptr;

  //  The list QML makes for one object that adds something to it, as a
  //  property of 'Page { property int extra }', stands in front of
  //  the list of its class, as for every class moc wrote.
  const QMetaObject *metaObject() const override {
    if (cuteClassMeta && !QObject::d_ptr->metaObject)
      return cuteClassMeta;
    return QConcatenateTablesProxyModel::metaObject();
  }

  //  Takes the extra method list (the index -0x43757465 is 'Cute'
  //  in ASCII) and its function, and hands that function each
  //  call of a method of the list by its number, with the list
  //  the method is in and its place there; every other call goes
  //  to Qt. The lists of the classes of Python a class is built
  //  on come before its own, as moc chains them. A list Python
  //  made has no 'static_metacall', where every one moc wrote has
  //  one: so no 'staticMetaObject' is named, which Qt does not
  //  offer for every class.
  int qt_metacall(QMetaObject::Call cuteKind, int cuteIndex,
                  void **cuteArguments) override {
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757465) {
      cuteClassMeta =
          static_cast<const QMetaObject *>(cuteArguments[0]);
      cuteMetaInvoke = reinterpret_cast<int (*)(
          QObject *, const QMetaObject *, int, void **)>(
          cuteArguments[1]);
      return 1;
    }
    //  By hand on 2026-12-24: the function of the properties, and each
    //  read and write of one handed to it.
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757466) {
      cuteMetaProperty = reinterpret_cast<bool (*)(
          QObject *, const QMetaObject *, QMetaObject::Call, int,
          void **)>(cuteArguments[0]);
      return 1;
    }
    if (cuteClassMeta && cuteMetaProperty
        && cuteMetaProperty(this, cuteClassMeta, cuteKind, cuteIndex,
                            cuteArguments))
      return -1;
    if (cuteKind == QMetaObject::InvokeMetaMethod
        && cuteClassMeta && cuteMetaInvoke) {
      const QMetaObject *cuteOwner = cuteClassMeta;
      while (cuteOwner && cuteIndex < cuteOwner->methodOffset())
        cuteOwner = cuteOwner->superClass();
      if (cuteOwner && !cuteOwner->d.static_metacall)
        return cuteMetaInvoke(this, cuteOwner,
                              cuteIndex
                              - cuteOwner->methodOffset(),
                              cuteArguments);
    }
    return QConcatenateTablesProxyModel::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QConcatenateTablesProxyModel::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK28QConcatenateTablesProxyModel10metaObjectEv(
    const QConcatenateTablesProxyModel *self) {
  return self->metaObject();
}

//  void *QConcatenateTablesProxyModel::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN28QConcatenateTablesProxyModel11qt_metacastEPKc(
    QConcatenateTablesProxyModel *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QConcatenateTablesProxyModel::qt_metacall(QMetaObject::Call a0, int
//      a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN28QConcatenateTablesProxyModel11qt_metacallEN11QMetaObject4CallEiPPv(
    QConcatenateTablesProxyModel *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QConcatenateTablesProxyModel::tr(const char *s, const char *c,
//      int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN28QConcatenateTablesProxyModel2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QConcatenateTablesProxyModel::tr(s, c, n));
}

//  QConcatenateTablesProxyModel::QConcatenateTablesProxyModel(QObject
//      *parent)
extern "C" Q_DECL_EXPORT
QConcatenateTablesProxyModel *ritual_ZN28QConcatenateTablesProxyModelC1EP7QObject(
    QObject *parent) {
  return new CuteQConcatenateTablesProxyModel(parent);
}

//  By hand on 2026-12-24 (the ledger's P288): an object of a class of
//  Python made in memory QML reserved for it, for a class of Python that
//  is a type of QML. It is to QML what Qt's own 'QQmlPrivate::
//  QQmlElement' is: as it goes, QML lets go of it first, by the function
//  'end' a ritual of QtQml hands over, and its memory is given back
//  without its size, as QML keeps more behind it.
class CutePlacedQConcatenateTablesProxyModel final : public CuteQConcatenateTablesProxyModel {
public:
  typedef void (*CuteEnd)(QObject *);
  explicit CutePlacedQConcatenateTablesProxyModel(CuteEnd end)
      : CuteQConcatenateTablesProxyModel(static_cast<QObject *>(nullptr)),
        cuteEnd(end) {}
  ~CutePlacedQConcatenateTablesProxyModel() override { cuteEnd(this); }
  static void operator delete(void *memory) { ::operator delete(memory); }
  static void operator delete(void *, void *) {}

private:
  CuteEnd cuteEnd;
};

//  How many bytes such an object takes. Where its QQmlParserStatus
//  begins is written to 'status': -1, as it has none.
extern "C" Q_DECL_EXPORT
int ritual_cute_placed_size_QConcatenateTablesProxyModel(int *status) {
  *status = -1;
  return static_cast<int>(sizeof(CutePlacedQConcatenateTablesProxyModel));
}

//  Makes one at 'memory' and gives its address.
extern "C" Q_DECL_EXPORT
QConcatenateTablesProxyModel *ritual_cute_place_QConcatenateTablesProxyModel(
    void *memory,
    void *end) {
  return new (memory) CutePlacedQConcatenateTablesProxyModel(
      reinterpret_cast<CutePlacedQConcatenateTablesProxyModel::CuteEnd>(end));
}

//  QConcatenateTablesProxyModel::~QConcatenateTablesProxyModel()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QConcatenateTablesProxyModelD1Ev(
    QConcatenateTablesProxyModel *self) {
  delete self;
}

//  QList<QAbstractItemModel *> QConcatenateTablesProxyModel::sourceModels()
//      const
extern "C" Q_DECL_EXPORT
QList<QAbstractItemModel *> *ritual_ZNK28QConcatenateTablesProxyModel12sourceModelsEv(
    const QConcatenateTablesProxyModel *self) {
  return new QList<QAbstractItemModel *>(cuteJoined(self)->sourcesThere());
}

//  void QConcatenateTablesProxyModel::addSourceModel(QAbstractItemModel
//      *sourceModel)
//  Says whether it was added: not where it is a source already.
extern "C" Q_DECL_EXPORT
bool ritual_ZN28QConcatenateTablesProxyModel14addSourceModelEP18QAbstractItemModel(
    QConcatenateTablesProxyModel *self,
    QAbstractItemModel *sourceModel) {
  return cuteJoined(self)->takeIn(sourceModel);
}

//  void QConcatenateTablesProxyModel::removeSourceModel(QAbstractItemModel
//      *sourceModel)
//  Says whether it was one of its sources.
extern "C" Q_DECL_EXPORT
bool ritual_ZN28QConcatenateTablesProxyModel17removeSourceModelEP18QAbstractItemModel(
    QConcatenateTablesProxyModel *self,
    QAbstractItemModel *sourceModel) {
  return cuteJoined(self)->takeOut(sourceModel);
}

//  QModelIndex QConcatenateTablesProxyModel::mapFromSource(const QModelIndex
//      &sourceIndex) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZNK28QConcatenateTablesProxyModel13mapFromSourceERK11QModelIndex(
    const QConcatenateTablesProxyModel *self,
    const QModelIndex *sourceIndex) {
  cuteJoined(self)->dropGoing();
  return new QModelIndex(self->mapFromSource(*sourceIndex));
}

//  QModelIndex QConcatenateTablesProxyModel::mapToSource(const QModelIndex
//      &proxyIndex) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZNK28QConcatenateTablesProxyModel11mapToSourceERK11QModelIndex(
    const QConcatenateTablesProxyModel *self,
    const QModelIndex *proxyIndex) {
  return new QModelIndex(cuteJoined(self)->placeInSource(*proxyIndex));
}

//  QVariant QConcatenateTablesProxyModel::data(const QModelIndex &index, int
//      role) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK28QConcatenateTablesProxyModel4dataERK11QModelIndexi(
    const QConcatenateTablesProxyModel *self,
    const QModelIndex *index,
    int role) {
  return new QVariant(self->data(*index, role));
}

//  bool QConcatenateTablesProxyModel::setData(const QModelIndex &index,
//      const QVariant &value, int role)
extern "C" Q_DECL_EXPORT
bool ritual_ZN28QConcatenateTablesProxyModel7setDataERK11QModelIndexRK8QVarianti(
    QConcatenateTablesProxyModel *self,
    const QModelIndex *index,
    const QVariant *value,
    int role) {
  return self->setData(*index, *value, role);
}

//  QMap<int, QVariant> QConcatenateTablesProxyModel::itemData(const
//      QModelIndex &proxyIndex) const
extern "C" Q_DECL_EXPORT
QMap<int, QVariant> *ritual_ZNK28QConcatenateTablesProxyModel8itemDataERK11QModelIndex(
    const QConcatenateTablesProxyModel *self,
    const QModelIndex *proxyIndex) {
  return new QMap<int, QVariant>(self->itemData(*proxyIndex));
}

//  bool QConcatenateTablesProxyModel::setItemData(const QModelIndex &index,
//      const QMap<int, QVariant> &roles)
extern "C" Q_DECL_EXPORT
bool ritual_ZN28QConcatenateTablesProxyModel11setItemDataERK11QModelIndexRK4QMapIi8QVariantE(
    QConcatenateTablesProxyModel *self,
    const QModelIndex *index,
    const QMap<int, QVariant> *roles) {
  return self->setItemData(*index, *roles);
}

//  Qt::ItemFlags QConcatenateTablesProxyModel::flags(const QModelIndex
//      &index) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK28QConcatenateTablesProxyModel5flagsERK11QModelIndex(
    const QConcatenateTablesProxyModel *self,
    const QModelIndex *index) {
  return static_cast<int>(self->flags(*index).toInt());
}

//  QModelIndex QConcatenateTablesProxyModel::index(int row, int column,
//      const QModelIndex &parent) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZNK28QConcatenateTablesProxyModel5indexEiiRK11QModelIndex(
    const QConcatenateTablesProxyModel *self,
    int row,
    int column,
    const QModelIndex *parent) {
  return new QModelIndex(self->index(row, column, *parent));
}

//  QModelIndex QConcatenateTablesProxyModel::parent(const QModelIndex
//      &index) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZNK28QConcatenateTablesProxyModel6parentERK11QModelIndex(
    const QConcatenateTablesProxyModel *self,
    const QModelIndex *index) {
  return new QModelIndex(self->parent(*index));
}

//  int QConcatenateTablesProxyModel::rowCount(const QModelIndex &parent)
//      const
extern "C" Q_DECL_EXPORT
int ritual_ZNK28QConcatenateTablesProxyModel8rowCountERK11QModelIndex(
    const QConcatenateTablesProxyModel *self,
    const QModelIndex *parent) {
  return self->rowCount(*parent);
}

//  QVariant QConcatenateTablesProxyModel::headerData(int section,
//      Qt::Orientation orientation, int role) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK28QConcatenateTablesProxyModel10headerDataEiN2Qt11OrientationEi(
    const QConcatenateTablesProxyModel *self,
    int section,
    Qt::Orientation orientation,
    int role) {
  return new QVariant(self->headerData(section, orientation, role));
}

//  int QConcatenateTablesProxyModel::columnCount(const QModelIndex &parent)
//      const
extern "C" Q_DECL_EXPORT
int ritual_ZNK28QConcatenateTablesProxyModel11columnCountERK11QModelIndex(
    const QConcatenateTablesProxyModel *self,
    const QModelIndex *parent) {
  return self->columnCount(*parent);
}

//  QStringList QConcatenateTablesProxyModel::mimeTypes() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK28QConcatenateTablesProxyModel9mimeTypesEv(
    const QConcatenateTablesProxyModel *self) {
  return new QList<QString>(self->mimeTypes());
}

//  QMimeData *QConcatenateTablesProxyModel::mimeData(const QModelIndexList
//      &indexes) const
extern "C" Q_DECL_EXPORT
QMimeData *ritual_ZNK28QConcatenateTablesProxyModel8mimeDataERK5QListI11QModelIndexE(
    const QConcatenateTablesProxyModel *self,
    const QList<QModelIndex> *indexes) {
  return self->mimeData(*indexes);
}

//  bool QConcatenateTablesProxyModel::canDropMimeData(const QMimeData *data,
//      Qt::DropAction action, int row, int column, const QModelIndex
//      &parent) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK28QConcatenateTablesProxyModel15canDropMimeDataEPK9QMimeDataN2Qt10DropActionEiiRK11QModelIndex(
    const QConcatenateTablesProxyModel *self,
    const QMimeData *data,
    Qt::DropAction action,
    int row,
    int column,
    const QModelIndex *parent) {
  return self->canDropMimeData(data, action, row, column, *parent);
}

//  bool QConcatenateTablesProxyModel::dropMimeData(const QMimeData *data,
//      Qt::DropAction action, int row, int column, const QModelIndex
//      &parent)
extern "C" Q_DECL_EXPORT
bool ritual_ZN28QConcatenateTablesProxyModel12dropMimeDataEPK9QMimeDataN2Qt10DropActionEiiRK11QModelIndex(
    QConcatenateTablesProxyModel *self,
    const QMimeData *data,
    Qt::DropAction action,
    int row,
    int column,
    const QModelIndex *parent) {
  return self->dropMimeData(data, action, row, column, *parent);
}

//  QSize QConcatenateTablesProxyModel::span(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK28QConcatenateTablesProxyModel4spanERK11QModelIndex(
    const QConcatenateTablesProxyModel *self,
    const QModelIndex *index) {
  return new QSize(self->span(*index));
}

//  QHash<int, QByteArray> QConcatenateTablesProxyModel::roleNames() const
extern "C" Q_DECL_EXPORT
QHash<int, QByteArray> *ritual_ZNK28QConcatenateTablesProxyModel9roleNamesEv(
    const QConcatenateTablesProxyModel *self) {
  return new QHash<int, QByteArray>(self->roleNames());
}

//  Whether some rows are all there, and of one source; see 'isOfOneSource'.
extern "C" Q_DECL_EXPORT
bool ritual_cute_joined_one_source(
    const QConcatenateTablesProxyModel *self,
    const QList<QModelIndex> *indexes) {
  return cuteJoined(self)->isOfOneSource(*indexes);
}

//  a Python function taken by a CuteQConcatenateTablesProxyModel, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QConcatenateTablesProxyModel(
    QConcatenateTablesProxyModel *self,
    const char *key,
    void *call) {
  return static_cast<CuteQConcatenateTablesProxyModel *>(self)->take(key, call);
}

//  the method list moc wrote for QConcatenateTablesProxyModel, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QConcatenateTablesProxyModel() {
  return &QConcatenateTablesProxyModel::staticMetaObject;
}

//  QVariant QConcatenateTablesProxyModel::data(const QModelIndex &index, int
//      role) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZNK28QConcatenateTablesProxyModel4dataERK11QModelIndexi(
    const QConcatenateTablesProxyModel *self,
    const QModelIndex *index,
    int role) {
  return new QVariant(
      cuteJoined(self)->CuteJoinedTables::data(
          *index,
          role));
}

//  bool QConcatenateTablesProxyModel::setData(const QModelIndex &index,
//      const QVariant &value, int role)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN28QConcatenateTablesProxyModel7setDataERK11QModelIndexRK8QVarianti(
    QConcatenateTablesProxyModel *self,
    const QModelIndex *index,
    const QVariant *value,
    int role) {
  return cuteJoined(self)->CuteJoinedTables::setData(*index, *value, role);
}

//  QMap<int, QVariant> QConcatenateTablesProxyModel::itemData(const
//      QModelIndex &proxyIndex) const
extern "C" Q_DECL_EXPORT
QMap<int, QVariant> *ritual_own_ZNK28QConcatenateTablesProxyModel8itemDataERK11QModelIndex(
    const QConcatenateTablesProxyModel *self,
    const QModelIndex *proxyIndex) {
  return new QMap<int, QVariant>(
      cuteJoined(self)->CuteJoinedTables::itemData(
          *proxyIndex));
}

//  bool QConcatenateTablesProxyModel::setItemData(const QModelIndex &index,
//      const QMap<int, QVariant> &roles)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN28QConcatenateTablesProxyModel11setItemDataERK11QModelIndexRK4QMapIi8QVariantE(
    QConcatenateTablesProxyModel *self,
    const QModelIndex *index,
    const QMap<int, QVariant> *roles) {
  return cuteJoined(self)->CuteJoinedTables::setItemData(*index, *roles);
}

//  Qt::ItemFlags QConcatenateTablesProxyModel::flags(const QModelIndex
//      &index) const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK28QConcatenateTablesProxyModel5flagsERK11QModelIndex(
    const QConcatenateTablesProxyModel *self,
    const QModelIndex *index) {
  return static_cast<int>(
      cuteJoined(self)->CuteJoinedTables::flags(
          *index).toInt());
}

//  QModelIndex QConcatenateTablesProxyModel::index(int row, int column,
//      const QModelIndex &parent) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_own_ZNK28QConcatenateTablesProxyModel5indexEiiRK11QModelIndex(
    const QConcatenateTablesProxyModel *self,
    int row,
    int column,
    const QModelIndex *parent) {
  return new QModelIndex(
      cuteJoined(self)->CuteJoinedTables::index(
          row,
          column,
          *parent));
}

//  QModelIndex QConcatenateTablesProxyModel::parent(const QModelIndex
//      &index) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_own_ZNK28QConcatenateTablesProxyModel6parentERK11QModelIndex(
    const QConcatenateTablesProxyModel *self,
    const QModelIndex *index) {
  return new QModelIndex(self->QConcatenateTablesProxyModel::parent(*index));
}

//  int QConcatenateTablesProxyModel::rowCount(const QModelIndex &parent)
//      const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK28QConcatenateTablesProxyModel8rowCountERK11QModelIndex(
    const QConcatenateTablesProxyModel *self,
    const QModelIndex *parent) {
  return self->QConcatenateTablesProxyModel::rowCount(*parent);
}

//  QVariant QConcatenateTablesProxyModel::headerData(int section,
//      Qt::Orientation orientation, int role) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZNK28QConcatenateTablesProxyModel10headerDataEiN2Qt11OrientationEi(
    const QConcatenateTablesProxyModel *self,
    int section,
    Qt::Orientation orientation,
    int role) {
  return new QVariant(
      cuteJoined(self)->CuteJoinedTables::headerData(
          section,
          orientation,
          role));
}

//  int QConcatenateTablesProxyModel::columnCount(const QModelIndex &parent)
//      const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK28QConcatenateTablesProxyModel11columnCountERK11QModelIndex(
    const QConcatenateTablesProxyModel *self,
    const QModelIndex *parent) {
  return self->QConcatenateTablesProxyModel::columnCount(*parent);
}

//  QStringList QConcatenateTablesProxyModel::mimeTypes() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_own_ZNK28QConcatenateTablesProxyModel9mimeTypesEv(
    const QConcatenateTablesProxyModel *self) {
  return new QList<QString>(cuteJoined(self)->CuteJoinedTables::mimeTypes());
}

//  QMimeData *QConcatenateTablesProxyModel::mimeData(const QModelIndexList
//      &indexes) const
extern "C" Q_DECL_EXPORT
QMimeData *ritual_own_ZNK28QConcatenateTablesProxyModel8mimeDataERK5QListI11QModelIndexE(
    const QConcatenateTablesProxyModel *self,
    const QList<QModelIndex> *indexes) {
  return cuteJoined(self)->CuteJoinedTables::mimeData(*indexes);
}

//  bool QConcatenateTablesProxyModel::canDropMimeData(const QMimeData *data,
//      Qt::DropAction action, int row, int column, const QModelIndex
//      &parent) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK28QConcatenateTablesProxyModel15canDropMimeDataEPK9QMimeDataN2Qt10DropActionEiiRK11QModelIndex(
    const QConcatenateTablesProxyModel *self,
    const QMimeData *data,
    Qt::DropAction action,
    int row,
    int column,
    const QModelIndex *parent) {
  return cuteJoined(self)->CuteJoinedTables::canDropMimeData(
      data,
      action,
      row,
      column,
      *parent);
}

//  bool QConcatenateTablesProxyModel::dropMimeData(const QMimeData *data,
//      Qt::DropAction action, int row, int column, const QModelIndex
//      &parent)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN28QConcatenateTablesProxyModel12dropMimeDataEPK9QMimeDataN2Qt10DropActionEiiRK11QModelIndex(
    QConcatenateTablesProxyModel *self,
    const QMimeData *data,
    Qt::DropAction action,
    int row,
    int column,
    const QModelIndex *parent) {
  return cuteJoined(self)->CuteJoinedTables::dropMimeData(
      data,
      action,
      row,
      column,
      *parent);
}

//  QSize QConcatenateTablesProxyModel::span(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
QSize *ritual_own_ZNK28QConcatenateTablesProxyModel4spanERK11QModelIndex(
    const QConcatenateTablesProxyModel *self,
    const QModelIndex *index) {
  return new QSize(cuteJoined(self)->CuteJoinedTables::span(*index));
}

//  QHash<int, QByteArray> QConcatenateTablesProxyModel::roleNames() const
extern "C" Q_DECL_EXPORT
QHash<int, QByteArray> *ritual_own_ZNK28QConcatenateTablesProxyModel9roleNamesEv(
    const QConcatenateTablesProxyModel *self) {
  return new QHash<int, QByteArray>(
      cuteJoined(self)->CuteJoinedTables::roleNames());
}

#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(concatenatetablesproxymodel) && QT_CONFIG(proxymodel)
