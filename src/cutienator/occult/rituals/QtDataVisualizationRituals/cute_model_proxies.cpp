//  Written by hand on 2026-12-23, whole, and kept by hand (the ledger's
//  P247): the proxies of QtDataVisualization that read a model.
//
//  'QItemModelBarDataProxy' and its two like have a timer inside, and read
//  the model as it fires. What changes in the model afterwards is written
//  into the rows read before, which Qt takes for as many as the model has.
//  They are not where the proxy was just given another model, where the
//  program changed the rows of the proxy itself, or where the change is in
//  rows below an item, and Qt wrote past their end, which ended the program.
//  The model is then read anew. See the file of this name of QtGraphs, whose
//  proxies have the same fault and two more.
//
//  Nothing of Qt gives the timer, nor what hears the model. They are the
//  first QTimer made while the proxy is made and the object made before it,
//  and Qt has a hook every new QObject passes.
#include <QtCore/qabstractitemmodel.h>
#include <QtCore/qcoreevent.h>
#include <QtCore/qlist.h>
#include <QtCore/qobject.h>
#include <QtCore/qpointer.h>
#include <QtCore/qtimer.h>
#include <QtCore/private/qhooks_p.h>
#include <QtDataVisualization/QtDataVisualization>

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

//  How many columns a row of a proxy has, or -1 for no such row.
template <typename Proxy>
static qsizetype cuteColumnsAt(const Proxy *proxy, int row) {
  const auto *const array = proxy->array();
  if (!array || row < 0 || row >= array->size() || !array->at(row))
    return -1;
  return array->at(row)->size();
}

static qsizetype cuteColumnsAt(const QScatterDataProxy *proxy, int row) {
  return row < 0 || row >= proxy->itemCount() ? -1 : 1;
}

//  Hears the model of one proxy in the place of Qt's own object, 'handler',
//  which it asks only for what fits the rows the proxy has. It goes as the
//  proxy goes.
template <typename Proxy, typename Own>
class CuteHearing final : public QObject {
public:
  CuteHearing(Own *own, const CuteFound &found)
      : own(own), proxy(own), timer(found.timer), handler(found.handler) {
    timer->installEventFilter(this);
    connect(own, &Own::itemModelChanged, this, [this] { hear(); });
    connect(own, &QObject::destroyed, this, [this] { delete this; });
    hear();
  }

  bool eventFilter(QObject *, QEvent *event) override {
    if (event->type() == QEvent::Timer) {
      isAnew = false;
      hear();
    }
    return false;
  }

private:
  //  Has the whole model read at the next turn of the loop, and what changes
  //  until then left to that.
  void readAnew() {
    if (isAnew && timer->isActive())
      return;
    timer->stop();
    isAnew = true;
    QMetaObject::invokeMethod(
        handler, "handleModelReset", Qt::DirectConnection);
  }

  void hear() {
    using Model = QAbstractItemModel;
    Model *const model = own->itemModel();
    if (model == heard || !handler)
      return;
    if (heard)
      heard->disconnect(this);
    heard = model;
    if (!model)
      return;
    disconnect(model, &Model::dataChanged, handler, nullptr);
    disconnect(model, &Model::rowsInserted, handler, nullptr);
    disconnect(model, &Model::rowsRemoved, handler, nullptr);
    connect(model, &Model::dataChanged, this, &CuteHearing::hearCells);
    connect(
        model, &Model::rowsInserted, this,
        [this](const QModelIndex &parent, int first, int last) {
          hearRows("handleRowsInserted", parent, first, last, 1);
        });
    connect(
        model, &Model::rowsRemoved, this,
        [this](const QModelIndex &parent, int first, int last) {
          hearRows("handleRowsRemoved", parent, first, last, -1);
        });
  }

  void hearCells(const QModelIndex &first, const QModelIndex &last,
                 const QList<int> &roles) {
    bool fits = !timer->isActive() && first.isValid() && last.isValid()
        && !first.parent().isValid() && !last.parent().isValid()
        && first.row() <= last.row() && first.column() <= last.column();
    for (int row = first.row(); fits && row <= last.row(); ++row)
      fits = last.column() < cuteColumnsAt(proxy, row);
    if (!fits)
      readAnew();
    else
      QMetaObject::invokeMethod(
          handler, "handleDataChanged", Qt::DirectConnection,
          Q_ARG(QModelIndex, first), Q_ARG(QModelIndex, last),
          Q_ARG(QList<int>, roles));
  }

  //  Only a proxy of scattered items takes single rows in, or out.
  void hearRows(const char *name, const QModelIndex &parent, int first,
                int last, int sign) {
    const int count = heard->rowCount() - sign * (last - first + 1);
    const bool isAsLong = !timer->isActive()
        && cuteColumnsAt(proxy, count) == -1
        && (count == 0 || cuteColumnsAt(proxy, count - 1) != -1);
    if (!isAsLong || parent.isValid())
      readAnew();
    else
      QMetaObject::invokeMethod(
          handler, name, Qt::DirectConnection, Q_ARG(QModelIndex, parent),
          Q_ARG(int, first), Q_ARG(int, last));
  }

  Own *const own;
  Proxy *const proxy;
  const QPointer<QTimer> timer;
  const QPointer<QObject> handler;
  QPointer<QAbstractItemModel> heard;
  bool isAnew = false;
};

template <typename Proxy, typename Own>
static void cuteHear(CuteSought *sought, Own *own) {
  const CuteFound found(sought);
  if (found.timer && found.handler)
    new CuteHearing<Proxy, Own>(own, found);
}

void cuteHoldBack(CuteSought *sought, QItemModelBarDataProxy *proxy) {
  cuteHear<QBarDataProxy>(sought, proxy);
}

void cuteHoldBack(CuteSought *sought, QItemModelScatterDataProxy *proxy) {
  cuteHear<QScatterDataProxy>(sought, proxy);
}

void cuteHoldBack(CuteSought *sought, QItemModelSurfaceDataProxy *proxy) {
  cuteHear<QSurfaceDataProxy>(sought, proxy);
}
