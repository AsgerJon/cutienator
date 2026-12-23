//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphs/qxymodelmapper.h, Qt 6.12.0. Changes made here are lost, save
//  the functions 'cute...' at the top and the rituals that call them,
//  written by hand on 2026-12-16 (the ledger's P122), and the look at some
//  properties ('cuteChecked'), written by hand on 2026-12-23, and kept by
//  hand; see bin/dev_tooling/by_hand.txt.
#include <QtGraphs/qgraphsglobal.h>
#if (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_area) || QT_CONFIG(graphs_2d_line) || QT_CONFIG(graphs_2d_scatter) || QT_CONFIG(graphs_2d_spline))
#include <QtGraphs/QtGraphs>
#include <QtGraphs/qxymodelmapper.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <QtCore/qabstractitemmodel.h>
#include <QtGraphs/qxyseries.h>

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
static void cutePart(QXYModelMapper *mapper) {
  QXYSeries *series = mapper->series();
  if (!series)
    return;
  QObject::disconnect(series, &QXYSeries::pointAdded, mapper, nullptr);
  QObject::disconnect(series, &QXYSeries::pointRemoved, mapper, nullptr);
  QObject::disconnect(series, &QXYSeries::pointReplaced, mapper, nullptr);
  QObject::disconnect(series, &QXYSeries::pointsRemoved, mapper, nullptr);
}

static void cuteLetModelGo(QObject *user, QObject *gone) {
  QXYModelMapper *mapper = static_cast<QXYModelMapper *>(user);
  if (!mapper->model() || static_cast<QObject *>(mapper->model()) == gone)
    cutePart(mapper);
}

//  A QXYModelMapper that Python can take functions over in. Every QXYModelMapper
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQXYModelMapperCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQXYModelMapperCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQXYModelMapperCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQXYModelMapperCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQXYModelMapperCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQXYModelMapperCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQXYModelMapperCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQXYModelMapper : public QXYModelMapper {
public:
  using QXYModelMapper::QXYModelMapper;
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
      CuteQXYModelMapperCall0 cuteCall = reinterpret_cast<CuteQXYModelMapperCall0>(taken[0]);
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
      CuteQXYModelMapperCall1 cuteCall = reinterpret_cast<CuteQXYModelMapperCall1>(taken[1]);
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
      CuteQXYModelMapperCall2 cuteCall = reinterpret_cast<CuteQXYModelMapperCall2>(taken[2]);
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
      CuteQXYModelMapperCall3 cuteCall = reinterpret_cast<CuteQXYModelMapperCall3>(taken[3]);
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
      CuteQXYModelMapperCall4 cuteCall = reinterpret_cast<CuteQXYModelMapperCall4>(taken[4]);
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
      CuteQXYModelMapperCall5 cuteCall = reinterpret_cast<CuteQXYModelMapperCall5>(taken[5]);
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
      CuteQXYModelMapperCall6 cuteCall = reinterpret_cast<CuteQXYModelMapperCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QXYModelMapper::metaObject();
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
    return QXYModelMapper::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QXYModelMapper::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK14QXYModelMapper10metaObjectEv(
    const QXYModelMapper *self) {
  return self->metaObject();
}

//  void *QXYModelMapper::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN14QXYModelMapper11qt_metacastEPKc(
    QXYModelMapper *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QXYModelMapper::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN14QXYModelMapper11qt_metacallEN11QMetaObject4CallEiPPv(
    QXYModelMapper *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QXYModelMapper::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN14QXYModelMapper2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QXYModelMapper::tr(s, c, n));
}

//  QXYModelMapper::QXYModelMapper(QObject *parent)
extern "C" Q_DECL_EXPORT
QXYModelMapper *ritual_ZN14QXYModelMapperC1EP7QObject(QObject *parent) {
  return new CuteQXYModelMapper(parent);
}

//  QXYModelMapper::~QXYModelMapper()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QXYModelMapperD1Ev(QXYModelMapper *self) {
  delete self;
}

//  QAbstractItemModel *QXYModelMapper::model() const
extern "C" Q_DECL_EXPORT
QAbstractItemModel *ritual_ZNK14QXYModelMapper5modelEv(
    QXYModelMapper *self) {
  QAbstractItemModel *held = self->model();
  cuteNoteHeld(self, held, cuteLetModelGo);
  return held;
}

//  void QXYModelMapper::setModel(QAbstractItemModel *model)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QXYModelMapper8setModelEP18QAbstractItemModel(
    QXYModelMapper *self,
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

//  QXYSeries *QXYModelMapper::series() const
extern "C" Q_DECL_EXPORT
QXYSeries *ritual_ZNK14QXYModelMapper6seriesEv(const QXYModelMapper *self) {
  return self->series();
}

//  void QXYModelMapper::setSeries(QXYSeries *series)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QXYModelMapper9setSeriesEP9QXYSeries(
    QXYModelMapper *self,
    QXYSeries *series) {
  if (!series && self->series()) {
    //  Qt takes a series from this class only as the series goes: handed
    //  none, it has the old one still, and is not told of its end any more.
    //  So it is handed one that goes at once.
    cutePart(self);
    {
      const QSignalBlocker quiet(self);
#if QT_CONFIG(graphs_2d_scatter)
      QScatterSeries passing;
#elif QT_CONFIG(graphs_2d_spline)
      QSplineSeries passing;
#else
      QLineSeries passing;
#endif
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

//  qsizetype QXYModelMapper::first() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK14QXYModelMapper5firstEv(const QXYModelMapper *self) {
  return self->first();
}

//  void QXYModelMapper::setFirst(qsizetype first)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QXYModelMapper8setFirstEx(
    QXYModelMapper *self,
    qsizetype first) {
  self->setFirst(first);
}

//  qsizetype QXYModelMapper::count() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK14QXYModelMapper5countEv(const QXYModelMapper *self) {
  return self->count();
}

//  void QXYModelMapper::setCount(qsizetype count)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QXYModelMapper8setCountEx(
    QXYModelMapper *self,
    qsizetype count) {
  self->setCount(count);
}

//  Qt::Orientation QXYModelMapper::orientation() const
extern "C" Q_DECL_EXPORT
Qt::Orientation ritual_ZNK14QXYModelMapper11orientationEv(
    const QXYModelMapper *self) {
  return self->orientation();
}

//  void QXYModelMapper::setOrientation(Qt::Orientation orientation)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QXYModelMapper14setOrientationEN2Qt11OrientationE(
    QXYModelMapper *self,
    Qt::Orientation orientation) {
  self->setOrientation(orientation);
}

//  qsizetype QXYModelMapper::xSection() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK14QXYModelMapper8xSectionEv(const QXYModelMapper *self) {
  return self->xSection();
}

//  void QXYModelMapper::setXSection(qsizetype xSection)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QXYModelMapper11setXSectionEx(
    QXYModelMapper *self,
    qsizetype xSection) {
  self->setXSection(xSection);
}

//  qsizetype QXYModelMapper::ySection() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK14QXYModelMapper8ySectionEv(const QXYModelMapper *self) {
  return self->ySection();
}

//  void QXYModelMapper::setYSection(qsizetype ySection)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QXYModelMapper11setYSectionEx(
    QXYModelMapper *self,
    qsizetype ySection) {
  self->setYSection(ySection);
}

//  void QXYModelMapper::seriesChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QXYModelMapper13seriesChangedEv(QXYModelMapper *self) {
  self->seriesChanged();
}

//  void QXYModelMapper::modelChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QXYModelMapper12modelChangedEv(QXYModelMapper *self) {
  self->modelChanged();
}

//  void QXYModelMapper::xSectionChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QXYModelMapper15xSectionChangedEv(QXYModelMapper *self) {
  self->xSectionChanged();
}

//  void QXYModelMapper::ySectionChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QXYModelMapper15ySectionChangedEv(QXYModelMapper *self) {
  self->ySectionChanged();
}

//  void QXYModelMapper::firstChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QXYModelMapper12firstChangedEv(QXYModelMapper *self) {
  self->firstChanged();
}

//  void QXYModelMapper::countChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QXYModelMapper12countChangedEv(QXYModelMapper *self) {
  self->countChanged();
}

//  void QXYModelMapper::orientationChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QXYModelMapper18orientationChangedEv(QXYModelMapper *self) {
  self->orientationChanged();
}

//  a Python function taken by a CuteQXYModelMapper, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QXYModelMapper(
    QXYModelMapper *self,
    const char *key,
    void *call) {
  return static_cast<CuteQXYModelMapper *>(self)->take(key, call);
}

//  the method list moc wrote for QXYModelMapper, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QXYModelMapper() {
  return &QXYModelMapper::staticMetaObject;
}

#endif  // (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_area) || QT_CONFIG(graphs_2d_line) || QT_CONFIG(graphs_2d_scatter) || QT_CONFIG(graphs_2d_spline))
