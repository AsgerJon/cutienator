//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphs/qpiemodelmapper.h, Qt 6.12.0. Changes made here are lost, save
//  the functions 'cute...' at the top and the rituals that call them,
//  written by hand on 2026-12-16 (the ledger's P122), and the look at some
//  properties ('cuteChecked'), written by hand on 2026-12-23, and kept by
//  hand; see bin/dev_tooling/by_hand.txt.
#include <QtGraphs/qgraphsglobal.h>
#if (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_donut_pie))
#include <QtGraphs/QtGraphs>
#include <QtGraphs/qpiemodelmapper.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <QtCore/qabstractitemmodel.h>
#include <QtGraphs/qpieseries.h>
#include <QtGraphs/qpieslice.h>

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
static void cutePart(QPieModelMapper *mapper) {
  QPieSeries *series = mapper->series();
  if (!series)
    return;
  QObject::disconnect(series, &QPieSeries::added, mapper, nullptr);
  QObject::disconnect(series, &QPieSeries::removed, mapper, nullptr);
  const QList<QPieSlice *> slices = series->slices();
  for (QPieSlice *slice : slices)
    QObject::disconnect(slice, nullptr, mapper, nullptr);
}

static void cuteLetModelGo(QObject *user, QObject *gone) {
  QPieModelMapper *mapper = static_cast<QPieModelMapper *>(user);
  if (!mapper->model() || static_cast<QObject *>(mapper->model()) == gone)
    cutePart(mapper);
}

//  A QPieModelMapper that Python can take functions over in. Every QPieModelMapper
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQPieModelMapperCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQPieModelMapperCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPieModelMapperCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPieModelMapperCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPieModelMapperCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPieModelMapperCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPieModelMapperCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQPieModelMapper : public QPieModelMapper {
public:
  using QPieModelMapper::QPieModelMapper;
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
      CuteQPieModelMapperCall0 cuteCall = reinterpret_cast<CuteQPieModelMapperCall0>(taken[0]);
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
      CuteQPieModelMapperCall1 cuteCall = reinterpret_cast<CuteQPieModelMapperCall1>(taken[1]);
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
      CuteQPieModelMapperCall2 cuteCall = reinterpret_cast<CuteQPieModelMapperCall2>(taken[2]);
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
      CuteQPieModelMapperCall3 cuteCall = reinterpret_cast<CuteQPieModelMapperCall3>(taken[3]);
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
      CuteQPieModelMapperCall4 cuteCall = reinterpret_cast<CuteQPieModelMapperCall4>(taken[4]);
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
      CuteQPieModelMapperCall5 cuteCall = reinterpret_cast<CuteQPieModelMapperCall5>(taken[5]);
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
      CuteQPieModelMapperCall6 cuteCall = reinterpret_cast<CuteQPieModelMapperCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QPieModelMapper::metaObject();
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
    return QPieModelMapper::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QPieModelMapper::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK15QPieModelMapper10metaObjectEv(
    const QPieModelMapper *self) {
  return self->metaObject();
}

//  void *QPieModelMapper::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN15QPieModelMapper11qt_metacastEPKc(
    QPieModelMapper *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QPieModelMapper::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN15QPieModelMapper11qt_metacallEN11QMetaObject4CallEiPPv(
    QPieModelMapper *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QPieModelMapper::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN15QPieModelMapper2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QPieModelMapper::tr(s, c, n));
}

//  QPieModelMapper::QPieModelMapper(QObject *parent)
extern "C" Q_DECL_EXPORT
QPieModelMapper *ritual_ZN15QPieModelMapperC1EP7QObject(QObject *parent) {
  return new CuteQPieModelMapper(parent);
}

//  QPieModelMapper::~QPieModelMapper()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QPieModelMapperD1Ev(QPieModelMapper *self) {
  delete self;
}

//  QPieSeries *QPieModelMapper::series() const
extern "C" Q_DECL_EXPORT
QPieSeries *ritual_ZNK15QPieModelMapper6seriesEv(
    const QPieModelMapper *self) {
  return self->series();
}

//  void QPieModelMapper::setSeries(QPieSeries *series)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QPieModelMapper9setSeriesEP10QPieSeries(
    QPieModelMapper *self,
    QPieSeries *series) {
  if (!series && self->series()) {
    //  Qt takes a series from this class only as the series goes: handed
    //  none, it has the old one still, and is not told of its end any more.
    //  So it is handed one that goes at once.
    cutePart(self);
    {
      const QSignalBlocker quiet(self);
      QPieSeries passing;
      self->setSeries(&passing);
    }
    emit self->seriesChanged();
    return;
  }
  if (self->series() != series)
    cutePart(self);
  self->setSeries(series);
  if (!self->model())
    cutePart(self);
}

//  qsizetype QPieModelMapper::first() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK15QPieModelMapper5firstEv(const QPieModelMapper *self) {
  return self->first();
}

//  void QPieModelMapper::setFirst(qsizetype first)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QPieModelMapper8setFirstEx(
    QPieModelMapper *self,
    qsizetype first) {
  self->setFirst(first);
}

//  qsizetype QPieModelMapper::count() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK15QPieModelMapper5countEv(const QPieModelMapper *self) {
  return self->count();
}

//  void QPieModelMapper::setCount(qsizetype count)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QPieModelMapper8setCountEx(
    QPieModelMapper *self,
    qsizetype count) {
  self->setCount(count);
}

//  qsizetype QPieModelMapper::valuesSection() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK15QPieModelMapper13valuesSectionEv(
    const QPieModelMapper *self) {
  return self->valuesSection();
}

//  void QPieModelMapper::setValuesSection(qsizetype valuesSection)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QPieModelMapper16setValuesSectionEx(
    QPieModelMapper *self,
    qsizetype valuesSection) {
  self->setValuesSection(valuesSection);
}

//  qsizetype QPieModelMapper::labelsSection() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK15QPieModelMapper13labelsSectionEv(
    const QPieModelMapper *self) {
  return self->labelsSection();
}

//  void QPieModelMapper::setLabelsSection(qsizetype labelsSection)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QPieModelMapper16setLabelsSectionEx(
    QPieModelMapper *self,
    qsizetype labelsSection) {
  self->setLabelsSection(labelsSection);
}

//  Qt::Orientation QPieModelMapper::orientation() const
extern "C" Q_DECL_EXPORT
Qt::Orientation ritual_ZNK15QPieModelMapper11orientationEv(
    const QPieModelMapper *self) {
  return self->orientation();
}

//  void QPieModelMapper::setOrientation(Qt::Orientation orientation)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QPieModelMapper14setOrientationEN2Qt11OrientationE(
    QPieModelMapper *self,
    Qt::Orientation orientation) {
  self->setOrientation(orientation);
}

//  QAbstractItemModel *QPieModelMapper::model() const
extern "C" Q_DECL_EXPORT
QAbstractItemModel *ritual_ZNK15QPieModelMapper5modelEv(
    QPieModelMapper *self) {
  QAbstractItemModel *held = self->model();
  cuteNoteHeld(self, held, cuteLetModelGo);
  return held;
}

//  void QPieModelMapper::setModel(QAbstractItemModel *model)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QPieModelMapper8setModelEP18QAbstractItemModel(
    QPieModelMapper *self,
    QAbstractItemModel *model) {
  if (model && !self->model() && self->series()) {
    const QSignalBlocker quiet(self);
    self->setSeries(self->series());
  }
  cuteNoteHeld(self, model, cuteLetModelGo);
  self->setModel(model);
  if (!self->model())
    cutePart(self);
}

//  void QPieModelMapper::seriesChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QPieModelMapper13seriesChangedEv(QPieModelMapper *self) {
  self->seriesChanged();
}

//  void QPieModelMapper::modelChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QPieModelMapper12modelChangedEv(QPieModelMapper *self) {
  self->modelChanged();
}

//  void QPieModelMapper::valuesSectionChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QPieModelMapper20valuesSectionChangedEv(
    QPieModelMapper *self) {
  self->valuesSectionChanged();
}

//  void QPieModelMapper::labelsSectionChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QPieModelMapper20labelsSectionChangedEv(
    QPieModelMapper *self) {
  self->labelsSectionChanged();
}

//  void QPieModelMapper::firstChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QPieModelMapper12firstChangedEv(QPieModelMapper *self) {
  self->firstChanged();
}

//  void QPieModelMapper::countChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QPieModelMapper12countChangedEv(QPieModelMapper *self) {
  self->countChanged();
}

//  void QPieModelMapper::orientationChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QPieModelMapper18orientationChangedEv(
    QPieModelMapper *self) {
  self->orientationChanged();
}

//  void QPieModelMapper::onSliceLabelChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QPieModelMapper19onSliceLabelChangedEv(
    QPieModelMapper *self) {
  self->onSliceLabelChanged();
}

//  void QPieModelMapper::onSliceValueChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QPieModelMapper19onSliceValueChangedEv(
    QPieModelMapper *self) {
  self->onSliceValueChanged();
}

//  a Python function taken by a CuteQPieModelMapper, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QPieModelMapper(
    QPieModelMapper *self,
    const char *key,
    void *call) {
  return static_cast<CuteQPieModelMapper *>(self)->take(key, call);
}

//  the method list moc wrote for QPieModelMapper, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QPieModelMapper() {
  return &QPieModelMapper::staticMetaObject;
}

#endif  // (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_donut_pie))
