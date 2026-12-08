//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/qvboxplotmodelmapper.h, Qt 6.12.0. Changes made here are lost.
#include <QtCharts/qchartglobal.h>
#if QT_CONFIG(charts_boxplot_chart)
#include <QtCharts/qvboxplotmodelmapper.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QVBoxPlotModelMapper that Python can take functions over in. Every QVBoxPlotModelMapper
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQVBoxPlotModelMapperCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQVBoxPlotModelMapperCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQVBoxPlotModelMapperCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQVBoxPlotModelMapperCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQVBoxPlotModelMapperCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQVBoxPlotModelMapperCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQVBoxPlotModelMapperCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQVBoxPlotModelMapper : public QVBoxPlotModelMapper {
public:
  using QVBoxPlotModelMapper::QVBoxPlotModelMapper;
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
      CuteQVBoxPlotModelMapperCall0 cuteCall = reinterpret_cast<CuteQVBoxPlotModelMapperCall0>(taken[0]);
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
      CuteQVBoxPlotModelMapperCall1 cuteCall = reinterpret_cast<CuteQVBoxPlotModelMapperCall1>(taken[1]);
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
      CuteQVBoxPlotModelMapperCall2 cuteCall = reinterpret_cast<CuteQVBoxPlotModelMapperCall2>(taken[2]);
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
      CuteQVBoxPlotModelMapperCall3 cuteCall = reinterpret_cast<CuteQVBoxPlotModelMapperCall3>(taken[3]);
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
      CuteQVBoxPlotModelMapperCall4 cuteCall = reinterpret_cast<CuteQVBoxPlotModelMapperCall4>(taken[4]);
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
      CuteQVBoxPlotModelMapperCall5 cuteCall = reinterpret_cast<CuteQVBoxPlotModelMapperCall5>(taken[5]);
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
      CuteQVBoxPlotModelMapperCall6 cuteCall = reinterpret_cast<CuteQVBoxPlotModelMapperCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QVBoxPlotModelMapper::metaObject();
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
    return QVBoxPlotModelMapper::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QVBoxPlotModelMapper::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK20QVBoxPlotModelMapper10metaObjectEv(
    const QVBoxPlotModelMapper *self) {
  return self->metaObject();
}

//  void *QVBoxPlotModelMapper::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN20QVBoxPlotModelMapper11qt_metacastEPKc(
    QVBoxPlotModelMapper *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QVBoxPlotModelMapper::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN20QVBoxPlotModelMapper11qt_metacallEN11QMetaObject4CallEiPPv(
    QVBoxPlotModelMapper *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QVBoxPlotModelMapper::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN20QVBoxPlotModelMapper2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QVBoxPlotModelMapper::tr(s, c, n));
}

//  QVBoxPlotModelMapper::QVBoxPlotModelMapper(QObject *parent)
extern "C" Q_DECL_EXPORT
QVBoxPlotModelMapper *ritual_ZN20QVBoxPlotModelMapperC1EP7QObject(
    QObject *parent) {
  return new CuteQVBoxPlotModelMapper(parent);
}

//  QAbstractItemModel *QVBoxPlotModelMapper::model() const
extern "C" Q_DECL_EXPORT
QAbstractItemModel *ritual_ZNK20QVBoxPlotModelMapper5modelEv(
    const QVBoxPlotModelMapper *self) {
  return self->model();
}

//  void QVBoxPlotModelMapper::setModel(QAbstractItemModel *model)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QVBoxPlotModelMapper8setModelEP18QAbstractItemModel(
    QVBoxPlotModelMapper *self,
    QAbstractItemModel *model) {
  self->setModel(model);
}

//  QBoxPlotSeries *QVBoxPlotModelMapper::series() const
extern "C" Q_DECL_EXPORT
QBoxPlotSeries *ritual_ZNK20QVBoxPlotModelMapper6seriesEv(
    const QVBoxPlotModelMapper *self) {
  return self->series();
}

//  void QVBoxPlotModelMapper::setSeries(QBoxPlotSeries *series)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QVBoxPlotModelMapper9setSeriesEP14QBoxPlotSeries(
    QVBoxPlotModelMapper *self,
    QBoxPlotSeries *series) {
  self->setSeries(series);
}

//  int QVBoxPlotModelMapper::firstBoxSetColumn() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK20QVBoxPlotModelMapper17firstBoxSetColumnEv(
    const QVBoxPlotModelMapper *self) {
  return self->firstBoxSetColumn();
}

//  void QVBoxPlotModelMapper::setFirstBoxSetColumn(int firstBoxSetColumn)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QVBoxPlotModelMapper20setFirstBoxSetColumnEi(
    QVBoxPlotModelMapper *self,
    int firstBoxSetColumn) {
  self->setFirstBoxSetColumn(firstBoxSetColumn);
}

//  int QVBoxPlotModelMapper::lastBoxSetColumn() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK20QVBoxPlotModelMapper16lastBoxSetColumnEv(
    const QVBoxPlotModelMapper *self) {
  return self->lastBoxSetColumn();
}

//  void QVBoxPlotModelMapper::setLastBoxSetColumn(int lastBoxSetColumn)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QVBoxPlotModelMapper19setLastBoxSetColumnEi(
    QVBoxPlotModelMapper *self,
    int lastBoxSetColumn) {
  self->setLastBoxSetColumn(lastBoxSetColumn);
}

//  int QVBoxPlotModelMapper::firstRow() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK20QVBoxPlotModelMapper8firstRowEv(
    const QVBoxPlotModelMapper *self) {
  return self->firstRow();
}

//  void QVBoxPlotModelMapper::setFirstRow(int firstRow)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QVBoxPlotModelMapper11setFirstRowEi(
    QVBoxPlotModelMapper *self,
    int firstRow) {
  self->setFirstRow(firstRow);
}

//  int QVBoxPlotModelMapper::rowCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK20QVBoxPlotModelMapper8rowCountEv(
    const QVBoxPlotModelMapper *self) {
  return self->rowCount();
}

//  void QVBoxPlotModelMapper::setRowCount(int rowCount)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QVBoxPlotModelMapper11setRowCountEi(
    QVBoxPlotModelMapper *self,
    int rowCount) {
  self->setRowCount(rowCount);
}

//  void QVBoxPlotModelMapper::seriesReplaced()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QVBoxPlotModelMapper14seriesReplacedEv(
    QVBoxPlotModelMapper *self) {
  self->seriesReplaced();
}

//  void QVBoxPlotModelMapper::modelReplaced()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QVBoxPlotModelMapper13modelReplacedEv(
    QVBoxPlotModelMapper *self) {
  self->modelReplaced();
}

//  void QVBoxPlotModelMapper::firstBoxSetColumnChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QVBoxPlotModelMapper24firstBoxSetColumnChangedEv(
    QVBoxPlotModelMapper *self) {
  self->firstBoxSetColumnChanged();
}

//  void QVBoxPlotModelMapper::lastBoxSetColumnChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QVBoxPlotModelMapper23lastBoxSetColumnChangedEv(
    QVBoxPlotModelMapper *self) {
  self->lastBoxSetColumnChanged();
}

//  void QVBoxPlotModelMapper::firstRowChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QVBoxPlotModelMapper15firstRowChangedEv(
    QVBoxPlotModelMapper *self) {
  self->firstRowChanged();
}

//  void QVBoxPlotModelMapper::rowCountChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QVBoxPlotModelMapper15rowCountChangedEv(
    QVBoxPlotModelMapper *self) {
  self->rowCountChanged();
}

//  a Python function taken by a CuteQVBoxPlotModelMapper, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QVBoxPlotModelMapper(
    QVBoxPlotModelMapper *self,
    const char *key,
    void *call) {
  return static_cast<CuteQVBoxPlotModelMapper *>(self)->take(key, call);
}

//  the method list moc wrote for QVBoxPlotModelMapper, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QVBoxPlotModelMapper() {
  return &QVBoxPlotModelMapper::staticMetaObject;
}

#endif  // QT_CONFIG(charts_boxplot_chart)
