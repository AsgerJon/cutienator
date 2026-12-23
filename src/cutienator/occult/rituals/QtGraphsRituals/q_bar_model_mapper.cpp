//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphs/qbarmodelmapper.h, Qt 6.12.0. Changes made here are lost, save
//  the functions 'cute...' at the top and the rituals that call them,
//  written by hand on 2026-12-16 (the ledger's P122), and the look at some
//  properties ('cuteChecked'), written by hand on 2026-12-23, and kept by
//  hand; see bin/dev_tooling/by_hand.txt.
#include <QtGraphs/qgraphsglobal.h>
#if (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_bar))
#include <QtGraphs/QtGraphs>
#include <QtGraphs/qbarmodelmapper.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <QtCore/qabstractitemmodel.h>
#include <QtCore/qhash.h>
#include <QtCore/qlist.h>
#include <QtGraphs/qbarseries.h>
#include <QtGraphs/qbarset.h>

//  Has an object let go of one that goes; written by hand in
//  q_abstract_series.cpp.
void cuteNoteHeld(
    QObject *user,
    QObject *held,
    void (*letGo)(QObject *user, QObject *gone));

//  Written by hand on 2026-12-16 (the ledger's P122): Qt writes what
//  changes in the series into the model without looking whether there is
//  one. So a mapper with no model is told of no such change; 'setModel' has
//  it told again.
static void cutePart(QBarModelMapper *mapper) {
  QBarSeries *series = mapper->series();
  if (!series)
    return;
  QObject::disconnect(series, &QBarSeries::barsetsAdded, mapper, nullptr);
  QObject::disconnect(series, &QBarSeries::barsetsRemoved, mapper, nullptr);
  const QList<QBarSet *> sets = series->barSets();
  for (QBarSet *set : sets)
    QObject::disconnect(set, nullptr, mapper, nullptr);
}

static void cuteLetModelGo(QObject *user, QObject *gone) {
  QBarModelMapper *mapper = static_cast<QBarModelMapper *>(user);
  if (!mapper->model() || static_cast<QObject *>(mapper->model()) == gone)
    cutePart(mapper);
}

//  With every change of one bar set Qt makes all of them anew, and goes on
//  being told by the old ones, which it finds in its list no more: the next
//  change of one of those ended the program. So a set that leaves the series
//  tells the mapper nothing.
static void cuteWatchSets(QBarModelMapper *mapper) {
  static QHash<QBarModelMapper *, QMetaObject::Connection> watched;
  QObject::disconnect(watched.take(mapper));
  if (!mapper->series())
    return;
  watched.insert(mapper, QObject::connect(
      mapper->series(), &QBarSeries::barsetsRemoved, mapper,
      [mapper](const QList<QBarSet *> &gone) {
        for (QBarSet *set : gone)
          QObject::disconnect(set, nullptr, mapper, nullptr);
      }));
}

//  A QBarModelMapper that Python can take functions over in. Every QBarModelMapper
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQBarModelMapperCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQBarModelMapperCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBarModelMapperCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBarModelMapperCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBarModelMapperCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBarModelMapperCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBarModelMapperCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQBarModelMapper : public QBarModelMapper {
public:
  using QBarModelMapper::QBarModelMapper;
  void *taken[7] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQBarModelMapperCall0 cuteCall = reinterpret_cast<CuteQBarModelMapperCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQBarModelMapperCall1 cuteCall = reinterpret_cast<CuteQBarModelMapperCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQBarModelMapperCall2 cuteCall = reinterpret_cast<CuteQBarModelMapperCall2>(taken[2]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQBarModelMapperCall3 cuteCall = reinterpret_cast<CuteQBarModelMapperCall3>(taken[3]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQBarModelMapperCall4 cuteCall = reinterpret_cast<CuteQBarModelMapperCall4>(taken[4]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQBarModelMapperCall5 cuteCall = reinterpret_cast<CuteQBarModelMapperCall5>(taken[5]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQBarModelMapperCall6 cuteCall = reinterpret_cast<CuteQBarModelMapperCall6>(taken[6]);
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
  //  By hand on 2026-12-23 (the ledger's P250): what asks the cute class
  //  before Qt reads or writes some properties, and the list of these; see
  //  'cuteCheckedProperty' of cute_slot_object.
  bool (*cuteChecked)(QObject *, const void *, QMetaObject::Call, int,
                      void **) = nullptr;
  const void *cuteCheckedList = nullptr;

  const QMetaObject *metaObject() const override {
    return cuteClassMeta ? cuteClassMeta : QBarModelMapper::metaObject();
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
    //  By hand on 2026-12-23: that function and its list, and each read
    //  and write of a property handed to it.
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757467) {
      cuteChecked = reinterpret_cast<bool (*)(
          QObject *, const void *, QMetaObject::Call, int, void **)>(
          cuteArguments[0]);
      cuteCheckedList = cuteArguments[1];
      return 1;
    }
    if (cuteChecked
        && cuteChecked(this, cuteCheckedList, cuteKind, cuteIndex,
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
    return QBarModelMapper::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QBarModelMapper::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK15QBarModelMapper10metaObjectEv(
    const QBarModelMapper *self) {
  return self->metaObject();
}

//  void *QBarModelMapper::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN15QBarModelMapper11qt_metacastEPKc(
    QBarModelMapper *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QBarModelMapper::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN15QBarModelMapper11qt_metacallEN11QMetaObject4CallEiPPv(
    QBarModelMapper *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QBarModelMapper::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN15QBarModelMapper2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QBarModelMapper::tr(s, c, n));
}

//  QBarModelMapper::QBarModelMapper(QObject *parent)
extern "C" Q_DECL_EXPORT
QBarModelMapper *ritual_ZN15QBarModelMapperC1EP7QObject(QObject *parent) {
  return new CuteQBarModelMapper(parent);
}

//  QBarModelMapper::~QBarModelMapper()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QBarModelMapperD1Ev(QBarModelMapper *self) {
  delete self;
}

//  QAbstractItemModel *QBarModelMapper::model() const
extern "C" Q_DECL_EXPORT
QAbstractItemModel *ritual_ZNK15QBarModelMapper5modelEv(
    QBarModelMapper *self) {
  QAbstractItemModel *held = self->model();
  cuteNoteHeld(self, held, cuteLetModelGo);
  return held;
}

//  void QBarModelMapper::setModel(QAbstractItemModel *model)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QBarModelMapper8setModelEP18QAbstractItemModel(
    QBarModelMapper *self,
    QAbstractItemModel *model) {
  if (model && !self->model() && self->series()) {
    const QSignalBlocker quiet(self);
    self->setSeries(self->series());
    cuteWatchSets(self);
  }
  cuteNoteHeld(self, model, cuteLetModelGo);
  self->setModel(model);
  if (!self->model())
    cutePart(self);
}

//  QBarSeries *QBarModelMapper::series() const
extern "C" Q_DECL_EXPORT
QBarSeries *ritual_ZNK15QBarModelMapper6seriesEv(
    const QBarModelMapper *self) {
  return self->series();
}

//  void QBarModelMapper::setSeries(QBarSeries *series)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QBarModelMapper9setSeriesEP10QBarSeries(
    QBarModelMapper *self,
    QBarSeries *series) {
  if (self->series() != series)
    cutePart(self);
  self->setSeries(series);
  cuteWatchSets(self);
  if (!self->model())
    cutePart(self);
}

//  qsizetype QBarModelMapper::firstBarSetSection() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK15QBarModelMapper18firstBarSetSectionEv(
    const QBarModelMapper *self) {
  return self->firstBarSetSection();
}

//  void QBarModelMapper::setFirstBarSetSection(qsizetype
//      newFirstBarSetSection)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QBarModelMapper21setFirstBarSetSectionEx(
    QBarModelMapper *self,
    qsizetype newFirstBarSetSection) {
  self->setFirstBarSetSection(newFirstBarSetSection);
}

//  qsizetype QBarModelMapper::lastBarSetSection() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK15QBarModelMapper17lastBarSetSectionEv(
    const QBarModelMapper *self) {
  return self->lastBarSetSection();
}

//  void QBarModelMapper::setLastBarSetSection(qsizetype
//      newLastBarSetSection)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QBarModelMapper20setLastBarSetSectionEx(
    QBarModelMapper *self,
    qsizetype newLastBarSetSection) {
  self->setLastBarSetSection(newLastBarSetSection);
}

//  qsizetype QBarModelMapper::count() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK15QBarModelMapper5countEv(const QBarModelMapper *self) {
  return self->count();
}

//  void QBarModelMapper::setCount(qsizetype newCount)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QBarModelMapper8setCountEx(
    QBarModelMapper *self,
    qsizetype newCount) {
  self->setCount(newCount);
}

//  qsizetype QBarModelMapper::first() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK15QBarModelMapper5firstEv(const QBarModelMapper *self) {
  return self->first();
}

//  void QBarModelMapper::setFirst(qsizetype newFirst)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QBarModelMapper8setFirstEx(
    QBarModelMapper *self,
    qsizetype newFirst) {
  self->setFirst(newFirst);
}

//  Qt::Orientation QBarModelMapper::orientation() const
extern "C" Q_DECL_EXPORT
Qt::Orientation ritual_ZNK15QBarModelMapper11orientationEv(
    const QBarModelMapper *self) {
  return self->orientation();
}

//  void QBarModelMapper::setOrientation(Qt::Orientation orientation)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QBarModelMapper14setOrientationEN2Qt11OrientationE(
    QBarModelMapper *self,
    Qt::Orientation orientation) {
  self->setOrientation(orientation);
}

//  void QBarModelMapper::seriesChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QBarModelMapper13seriesChangedEv(QBarModelMapper *self) {
  self->seriesChanged();
}

//  void QBarModelMapper::modelChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QBarModelMapper12modelChangedEv(QBarModelMapper *self) {
  self->modelChanged();
}

//  void QBarModelMapper::firstBarSetSectionChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QBarModelMapper25firstBarSetSectionChangedEv(
    QBarModelMapper *self) {
  self->firstBarSetSectionChanged();
}

//  void QBarModelMapper::lastBarSetSectionChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QBarModelMapper24lastBarSetSectionChangedEv(
    QBarModelMapper *self) {
  self->lastBarSetSectionChanged();
}

//  void QBarModelMapper::firstChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QBarModelMapper12firstChangedEv(QBarModelMapper *self) {
  self->firstChanged();
}

//  void QBarModelMapper::countChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QBarModelMapper12countChangedEv(QBarModelMapper *self) {
  self->countChanged();
}

//  void QBarModelMapper::orientationChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QBarModelMapper18orientationChangedEv(
    QBarModelMapper *self) {
  self->orientationChanged();
}

//  a Python function taken by a CuteQBarModelMapper, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QBarModelMapper(
    QBarModelMapper *self,
    const char *key,
    void *call) {
  return static_cast<CuteQBarModelMapper *>(self)->take(key, call);
}

//  the method list moc wrote for QBarModelMapper, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QBarModelMapper() {
  return &QBarModelMapper::staticMetaObject;
}

#endif  // (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_bar))
