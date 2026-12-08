//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/qhboxplotmodelmapper.h, Qt 6.12.0. Changes made here are lost.
#include <QtCharts/qchartglobal.h>
#if QT_CONFIG(charts_boxplot_chart)
#include <QtCharts/qhboxplotmodelmapper.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QHBoxPlotModelMapper that Python can take functions over in. Every QHBoxPlotModelMapper
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQHBoxPlotModelMapperCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQHBoxPlotModelMapperCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQHBoxPlotModelMapperCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQHBoxPlotModelMapperCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQHBoxPlotModelMapperCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQHBoxPlotModelMapperCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQHBoxPlotModelMapperCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQHBoxPlotModelMapper : public QHBoxPlotModelMapper {
public:
  using QHBoxPlotModelMapper::QHBoxPlotModelMapper;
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
      CuteQHBoxPlotModelMapperCall0 cuteCall = reinterpret_cast<CuteQHBoxPlotModelMapperCall0>(taken[0]);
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
      CuteQHBoxPlotModelMapperCall1 cuteCall = reinterpret_cast<CuteQHBoxPlotModelMapperCall1>(taken[1]);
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
      CuteQHBoxPlotModelMapperCall2 cuteCall = reinterpret_cast<CuteQHBoxPlotModelMapperCall2>(taken[2]);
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
      CuteQHBoxPlotModelMapperCall3 cuteCall = reinterpret_cast<CuteQHBoxPlotModelMapperCall3>(taken[3]);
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
      CuteQHBoxPlotModelMapperCall4 cuteCall = reinterpret_cast<CuteQHBoxPlotModelMapperCall4>(taken[4]);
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
      CuteQHBoxPlotModelMapperCall5 cuteCall = reinterpret_cast<CuteQHBoxPlotModelMapperCall5>(taken[5]);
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
      CuteQHBoxPlotModelMapperCall6 cuteCall = reinterpret_cast<CuteQHBoxPlotModelMapperCall6>(taken[6]);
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

  const QMetaObject *metaObject() const override {
    return cuteClassMeta ? cuteClassMeta : QHBoxPlotModelMapper::metaObject();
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
    return QHBoxPlotModelMapper::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QHBoxPlotModelMapper::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK20QHBoxPlotModelMapper10metaObjectEv(
    const QHBoxPlotModelMapper *self) {
  return self->metaObject();
}

//  void *QHBoxPlotModelMapper::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN20QHBoxPlotModelMapper11qt_metacastEPKc(
    QHBoxPlotModelMapper *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QHBoxPlotModelMapper::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN20QHBoxPlotModelMapper11qt_metacallEN11QMetaObject4CallEiPPv(
    QHBoxPlotModelMapper *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QHBoxPlotModelMapper::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN20QHBoxPlotModelMapper2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QHBoxPlotModelMapper::tr(s, c, n));
}

//  QHBoxPlotModelMapper::QHBoxPlotModelMapper(QObject *parent)
extern "C" Q_DECL_EXPORT
QHBoxPlotModelMapper *ritual_ZN20QHBoxPlotModelMapperC1EP7QObject(
    QObject *parent) {
  return new CuteQHBoxPlotModelMapper(parent);
}

//  QAbstractItemModel *QHBoxPlotModelMapper::model() const
extern "C" Q_DECL_EXPORT
QAbstractItemModel *ritual_ZNK20QHBoxPlotModelMapper5modelEv(
    const QHBoxPlotModelMapper *self) {
  return self->model();
}

//  void QHBoxPlotModelMapper::setModel(QAbstractItemModel *model)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QHBoxPlotModelMapper8setModelEP18QAbstractItemModel(
    QHBoxPlotModelMapper *self,
    QAbstractItemModel *model) {
  self->setModel(model);
}

//  QBoxPlotSeries *QHBoxPlotModelMapper::series() const
extern "C" Q_DECL_EXPORT
QBoxPlotSeries *ritual_ZNK20QHBoxPlotModelMapper6seriesEv(
    const QHBoxPlotModelMapper *self) {
  return self->series();
}

//  void QHBoxPlotModelMapper::setSeries(QBoxPlotSeries *series)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QHBoxPlotModelMapper9setSeriesEP14QBoxPlotSeries(
    QHBoxPlotModelMapper *self,
    QBoxPlotSeries *series) {
  self->setSeries(series);
}

//  int QHBoxPlotModelMapper::firstBoxSetRow() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK20QHBoxPlotModelMapper14firstBoxSetRowEv(
    const QHBoxPlotModelMapper *self) {
  return self->firstBoxSetRow();
}

//  void QHBoxPlotModelMapper::setFirstBoxSetRow(int firstBoxSetRow)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QHBoxPlotModelMapper17setFirstBoxSetRowEi(
    QHBoxPlotModelMapper *self,
    int firstBoxSetRow) {
  self->setFirstBoxSetRow(firstBoxSetRow);
}

//  int QHBoxPlotModelMapper::lastBoxSetRow() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK20QHBoxPlotModelMapper13lastBoxSetRowEv(
    const QHBoxPlotModelMapper *self) {
  return self->lastBoxSetRow();
}

//  void QHBoxPlotModelMapper::setLastBoxSetRow(int lastBoxSetRow)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QHBoxPlotModelMapper16setLastBoxSetRowEi(
    QHBoxPlotModelMapper *self,
    int lastBoxSetRow) {
  self->setLastBoxSetRow(lastBoxSetRow);
}

//  int QHBoxPlotModelMapper::firstColumn() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK20QHBoxPlotModelMapper11firstColumnEv(
    const QHBoxPlotModelMapper *self) {
  return self->firstColumn();
}

//  void QHBoxPlotModelMapper::setFirstColumn(int firstColumn)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QHBoxPlotModelMapper14setFirstColumnEi(
    QHBoxPlotModelMapper *self,
    int firstColumn) {
  self->setFirstColumn(firstColumn);
}

//  int QHBoxPlotModelMapper::columnCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK20QHBoxPlotModelMapper11columnCountEv(
    const QHBoxPlotModelMapper *self) {
  return self->columnCount();
}

//  void QHBoxPlotModelMapper::setColumnCount(int rowCount)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QHBoxPlotModelMapper14setColumnCountEi(
    QHBoxPlotModelMapper *self,
    int rowCount) {
  self->setColumnCount(rowCount);
}

//  void QHBoxPlotModelMapper::seriesReplaced()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QHBoxPlotModelMapper14seriesReplacedEv(
    QHBoxPlotModelMapper *self) {
  self->seriesReplaced();
}

//  void QHBoxPlotModelMapper::modelReplaced()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QHBoxPlotModelMapper13modelReplacedEv(
    QHBoxPlotModelMapper *self) {
  self->modelReplaced();
}

//  void QHBoxPlotModelMapper::firstBoxSetRowChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QHBoxPlotModelMapper21firstBoxSetRowChangedEv(
    QHBoxPlotModelMapper *self) {
  self->firstBoxSetRowChanged();
}

//  void QHBoxPlotModelMapper::lastBoxSetRowChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QHBoxPlotModelMapper20lastBoxSetRowChangedEv(
    QHBoxPlotModelMapper *self) {
  self->lastBoxSetRowChanged();
}

//  void QHBoxPlotModelMapper::firstColumnChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QHBoxPlotModelMapper18firstColumnChangedEv(
    QHBoxPlotModelMapper *self) {
  self->firstColumnChanged();
}

//  void QHBoxPlotModelMapper::columnCountChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QHBoxPlotModelMapper18columnCountChangedEv(
    QHBoxPlotModelMapper *self) {
  self->columnCountChanged();
}

//  a Python function taken by a CuteQHBoxPlotModelMapper, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QHBoxPlotModelMapper(
    QHBoxPlotModelMapper *self,
    const char *key,
    void *call) {
  return static_cast<CuteQHBoxPlotModelMapper *>(self)->take(key, call);
}

//  the method list moc wrote for QHBoxPlotModelMapper, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QHBoxPlotModelMapper() {
  return &QHBoxPlotModelMapper::staticMetaObject;
}

#endif  // QT_CONFIG(charts_boxplot_chart)
