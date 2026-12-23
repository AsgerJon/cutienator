//  Written by hand on 2026-12-23, whole, and kept by hand (the ledger's
//  P247): the proxies of QtGraphs that read a model, or a height map, a turn
//  of the loop after they were given it.
//
//  'QItemModelBarDataProxy' and its two like, and
//  'QHeightMapSurfaceDataProxy', have a timer inside, and read as it fires.
//  Three things of it ended the program:
//
//  - What they read goes into their series, which Qt takes for there. A
//    proxy set up first and given to a series later, as Qt's own words of
//    it show, had none where the loop had a turn in between. The timer is
//    held back until there is one.
//  - What changes in the model afterwards is written into the rows read
//    before, which Qt takes for as many as the model has. They are not where
//    the proxy was just given another model, where the program changed the
//    rows of the proxy itself, or where the change is in rows below an item.
//    The model is then read anew.
//  - 'QItemModelBarDataProxy', where it uses the rows and columns of the
//    model as they are, adds the rows anew behind those of the time before,
//    and writes the first of them, which are as long as they were: a column
//    put into the model was written past their end, and a row more gave the
//    graph as many again. The model is read here in its place.
//
//  Nothing of Qt gives the timer, nor what hears the model. They are the
//  first QTimer made while the proxy is made and the object made before it,
//  and Qt has a hook every new QObject passes.
#include <QtGraphs/qgraphsglobal.h>
#if QT_CONFIG(graphs_3d) && (QT_CONFIG(graphs_3d_bars3d) \
    || QT_CONFIG(graphs_3d_scatter3d) || QT_CONFIG(graphs_3d_surface3d))
#include <QtCore/qabstractitemmodel.h>
#include <QtCore/qcoreevent.h>
#include <QtCore/qlist.h>
#include <QtCore/qobject.h>
#include <QtCore/qpointer.h>
#include <QtCore/qregularexpression.h>
#include <QtCore/qstringlist.h>
#include <QtCore/qtimer.h>
#include <QtCore/private/qhooks_p.h>
#include <QtGraphs/QtGraphs>

//  What is made while a proxy is made, in this thread. One that is made
//  inside of the other, as by a program told of a new child, has its own.
struct CuteSought {
  CuteSought *before = nullptr;
  QList<QPointer<QObject>> made;
};

static thread_local CuteSought *cuteSoughtNow = nullptr;

//  What was hooked in before, as by cute_loops.cpp.
static quintptr cuteMadeBefore = 0;

static void cuteMade(QObject *object) {
  if (cuteSoughtNow)
    cuteSoughtNow->made.append(object);
  if (cuteMadeBefore)
    reinterpret_cast<QHooks::AddQObjectCallback>(cuteMadeBefore)(object);
}

static const bool cuteMadeHooked = [] {
  cuteMadeBefore = qtHookData[QHooks::AddQObject];
  qtHookData[QHooks::AddQObject] = reinterpret_cast<quintptr>(&cuteMade);
  return true;
}();

//  Begins to note what is made. Each needs one 'cuteHoldBack'.
CuteSought *cuteSeekTimer() {
  auto *sought = new CuteSought;
  sought->before = cuteSoughtNow;
  cuteSoughtNow = sought;
  return sought;
}

//  Ends it: the first timer that was made, and the object before it.
struct CuteFound {
  QTimer *timer = nullptr;
  QObject *handler = nullptr;

  explicit CuteFound(CuteSought *sought) {
    cuteSoughtNow = sought->before;
    for (const QPointer<QObject> &object : std::as_const(sought->made)) {
      timer = qobject_cast<QTimer *>(object.data());
      if (timer)
        break;
      handler = object.data();
    }
    if (handler && !handler->inherits("AbstractItemModelHandler"))
      handler = nullptr;
    delete sought;
  }
};

//  Holds the timer of one proxy back while that has no series. It goes as
//  the proxy goes.
template <typename Proxy>
class CuteWaiting : public QObject {
public:
  CuteWaiting(Proxy *proxy, QTimer *timer) : proxy(proxy), timer(timer) {
    timer->installEventFilter(this);
    connect(proxy, &Proxy::seriesChanged, this, [this] {
      if (isWaiting && this->proxy->series() && this->timer) {
        isWaiting = false;
        this->timer->start(0);
      }
    });
    connect(proxy, &QObject::destroyed, this, [this] { delete this; });
  }

  bool eventFilter(QObject *, QEvent *event) override {
    if (event->type() != QEvent::Timer)
      return false;
    if (proxy->series())
      return reads();
    timer->stop();
    isWaiting = true;
    return true;
  }

protected:
  //  Told that the model, or the height map, is read now. True where it was
  //  read here, and Qt has nothing left to do.
  virtual bool reads() { return false; }

  Proxy *const proxy;
  const QPointer<QTimer> timer;

private:
  bool isWaiting = false;
};

//  How many columns a row of a proxy has, or -1 for no such row.
#if QT_CONFIG(graphs_3d_bars3d)
static qsizetype cuteColumnsAt(const QBarDataProxy *proxy, int row) {
  const QBarDataArray &array = proxy->series()->dataArray();
  return row < 0 || row >= array.size() ? -1 : array.at(row).size();
}
#endif  // QT_CONFIG(graphs_3d_bars3d)
#if QT_CONFIG(graphs_3d_scatter3d)
static qsizetype cuteColumnsAt(const QScatterDataProxy *proxy, int row) {
  return row < 0 || row >= proxy->itemCount() ? -1 : 1;
}
#endif  // QT_CONFIG(graphs_3d_scatter3d)
#if QT_CONFIG(graphs_3d_surface3d)
static qsizetype cuteColumnsAt(const QSurfaceDataProxy *proxy, int row) {
  const QSurfaceDataArray &array = proxy->series()->dataArray();
  return row < 0 || row >= array.size() ? -1 : array.at(row).size();
}
#endif  // QT_CONFIG(graphs_3d_surface3d)

//  And hears the model in the place of Qt's own object, 'handler', which it
//  asks only for what fits the rows the proxy has.
template <typename Proxy, typename Own>
class CuteHearing : public CuteWaiting<Proxy> {
public:
  CuteHearing(Proxy *proxy, const CuteFound &found)
      : CuteWaiting<Proxy>(proxy, found.timer), handler(found.handler) {
    QObject::connect(
        own(), &Own::itemModelChanged, this, [this] { hear(); });
    hear();
  }

protected:
  Own *own() const { return static_cast<Own *>(this->proxy); }

  bool reads() override {
    isAnew = false;
    hear();
    return false;
  }

  //  Writes these cells, all there. True where it was done here.
  virtual bool writes(const QModelIndex &, const QModelIndex &) {
    return false;
  }

  //  Whether what the proxy has is what was read of the model last.
  bool isRead() const {
    return this->proxy->series() && !this->timer->isActive();
  }

  //  Has the whole model read at the next turn of the loop, and what changes
  //  until then left to that.
  void readAnew() {
    if (isAnew && this->timer->isActive())
      return;
    this->timer->stop();
    isAnew = true;
    QMetaObject::invokeMethod(
        handler, "handleModelReset", Qt::DirectConnection);
  }

  QPointer<QAbstractItemModel> heard;

private:
  void hear() {
    using Model = QAbstractItemModel;
    Model *const model = own()->itemModel();
    if (model == heard || !handler)
      return;
    if (heard)
      heard->disconnect(this);
    heard = model;
    if (!model)
      return;
    QObject::disconnect(model, &Model::dataChanged, handler, nullptr);
    QObject::disconnect(model, &Model::rowsInserted, handler, nullptr);
    QObject::disconnect(model, &Model::rowsRemoved, handler, nullptr);
    QObject::connect(model, &Model::dataChanged, this,
                     &CuteHearing::hearCells);
    QObject::connect(
        model, &Model::rowsInserted, this,
        [this](const QModelIndex &parent, int first, int last) {
          hearRows("handleRowsInserted", parent, first, last, 1);
        });
    QObject::connect(
        model, &Model::rowsRemoved, this,
        [this](const QModelIndex &parent, int first, int last) {
          hearRows("handleRowsRemoved", parent, first, last, -1);
        });
  }

  void hearCells(const QModelIndex &first, const QModelIndex &last,
                 const QList<int> &roles) {
    bool fits = isRead() && first.isValid() && last.isValid()
        && !first.parent().isValid() && !last.parent().isValid()
        && first.row() <= last.row() && first.column() <= last.column();
    for (int row = first.row(); fits && row <= last.row(); ++row)
      fits = last.column() < cuteColumnsAt(this->proxy, row);
    if (!fits)
      readAnew();
    else if (!writes(first, last))
      QMetaObject::invokeMethod(
          handler, "handleDataChanged", Qt::DirectConnection,
          Q_ARG(QModelIndex, first), Q_ARG(QModelIndex, last),
          Q_ARG(QList<int>, roles));
  }

  //  Only a proxy of scattered items takes single rows in, or out.
  void hearRows(const char *name, const QModelIndex &parent, int first,
                int last, int sign) {
    const int count = heard->rowCount() - sign * (last - first + 1);
    const bool isAsLong = isRead()
        && cuteColumnsAt(this->proxy, count) == -1
        && (count == 0 || cuteColumnsAt(this->proxy, count - 1) != -1);
    if (!isAsLong || parent.isValid())
      readAnew();
    else
      QMetaObject::invokeMethod(
          handler, name, Qt::DirectConnection, Q_ARG(QModelIndex, parent),
          Q_ARG(int, first), Q_ARG(int, last));
  }

  const QPointer<QObject> handler;
  bool isAnew = false;
};

#if QT_CONFIG(graphs_3d_bars3d)
//  And reads the model of a 'QItemModelBarDataProxy' that uses its rows and
//  columns as they are, as 'BarItemModelHandler::resolveModel' means to.
class CuteBarHearing final
    : public CuteHearing<QBarDataProxy, QItemModelBarDataProxy> {
public:
  using CuteHearing<QBarDataProxy, QItemModelBarDataProxy>::CuteHearing;

private:
  //  How a number is read from what the model has: by a role, and where the
  //  proxy has a pattern with a name in it, from what the pattern makes of
  //  the text.
  struct Reader {
    int role = -1;
    bool hasPattern = false;
    QRegularExpression pattern;
    QString replace;

    float read(const QModelIndex &index) const {
      const QVariant value = index.data(role);
      if (!hasPattern)
        return value.toFloat();
      return value.toString().replace(pattern, replace).toFloat();
    }
  };

  static Reader readerOf(int role, const QRegularExpression &pattern,
                         const QString &replace) {
    const bool hasPattern =
        pattern.isValid() && !pattern.namedCaptureGroups().isEmpty();
    return {role, hasPattern, pattern, replace};
  }

  QBarDataItem itemAt(int row, int column) const {
    const QModelIndex index = heard->index(row, column);
    QBarDataItem item;
    item.setValue(value.read(index));
    if (rotation.role != -1)
      item.setRotation(rotation.read(index));
    return item;
  }

  bool reads() override {
    CuteHearing::reads();
    if (!heard || !own()->useModelCategories())
      return false;
    timer->stop();
    const QHash<int, QByteArray> roles = heard->roleNames();
    value = readerOf(
        roles.key(own()->valueRole().toLatin1(), Qt::DisplayRole),
        own()->valueRolePattern(), own()->valueRoleReplace());
    rotation = readerOf(
        roles.key(own()->rotationRole().toLatin1(), -1),
        own()->rotationRolePattern(), own()->rotationRoleReplace());
    const int rows = heard->rowCount();
    const int columns = heard->columnCount();
    QBarDataArray array;
    array.reserve(rows);
    for (int i = 0; i < rows; ++i) {
      QBarDataRow row(columns);
      for (int j = 0; j < columns; ++j)
        row[j] = itemAt(i, j);
      array.append(row);
    }
    QStringList rowLabels, columnLabels;
    for (int i = 0; i < rows; ++i)
      rowLabels << heard->headerData(i, Qt::Vertical).toString();
    for (int j = 0; j < columns; ++j)
      columnLabels << heard->headerData(j, Qt::Horizontal).toString();
    proxy->resetArray(array, rowLabels, columnLabels);
    return true;
  }

  bool writes(const QModelIndex &first, const QModelIndex &last) override {
    if (!own()->useModelCategories())
      return false;
    for (int i = first.row(); i <= last.row(); ++i) {
      for (int j = first.column(); j <= last.column(); ++j)
        proxy->setItem(i, j, itemAt(i, j));
    }
    return true;
  }

  Reader value;
  Reader rotation;
};

void cuteHoldBack(CuteSought *sought, QItemModelBarDataProxy *proxy) {
  const CuteFound found(sought);
  if (found.timer && found.handler)
    new CuteBarHearing(proxy, found);
}
#endif  // QT_CONFIG(graphs_3d_bars3d)

#if QT_CONFIG(graphs_3d_scatter3d)
void cuteHoldBack(CuteSought *sought, QItemModelScatterDataProxy *proxy) {
  const CuteFound found(sought);
  if (found.timer && found.handler)
    new CuteHearing<QScatterDataProxy, QItemModelScatterDataProxy>(
        proxy, found);
}
#endif  // QT_CONFIG(graphs_3d_scatter3d)

#if QT_CONFIG(graphs_3d_surface3d)
void cuteHoldBack(CuteSought *sought, QItemModelSurfaceDataProxy *proxy) {
  const CuteFound found(sought);
  if (found.timer && found.handler)
    new CuteHearing<QSurfaceDataProxy, QItemModelSurfaceDataProxy>(
        proxy, found);
}

void cuteHoldBack(CuteSought *sought, QHeightMapSurfaceDataProxy *proxy) {
  const CuteFound found(sought);
  if (found.timer)
    new CuteWaiting<QSurfaceDataProxy>(proxy, found.timer);
}
#endif  // QT_CONFIG(graphs_3d_surface3d)
#endif  // QT_CONFIG(graphs_3d) and one of its three
