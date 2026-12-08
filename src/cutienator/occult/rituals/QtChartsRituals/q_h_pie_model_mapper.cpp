//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/qhpiemodelmapper.h, Qt 6.12.0. Changes made here are lost.
#include <QtCharts/qchartglobal.h>
#if QT_CONFIG(charts_pie_chart)
#include <QtCharts/qhpiemodelmapper.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QHPieModelMapper that Python can take functions over in. Every QHPieModelMapper
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQHPieModelMapperCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQHPieModelMapperCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQHPieModelMapperCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQHPieModelMapperCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQHPieModelMapperCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQHPieModelMapperCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQHPieModelMapperCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQHPieModelMapper : public QHPieModelMapper {
public:
  using QHPieModelMapper::QHPieModelMapper;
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
      CuteQHPieModelMapperCall0 cuteCall = reinterpret_cast<CuteQHPieModelMapperCall0>(taken[0]);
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
      CuteQHPieModelMapperCall1 cuteCall = reinterpret_cast<CuteQHPieModelMapperCall1>(taken[1]);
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
      CuteQHPieModelMapperCall2 cuteCall = reinterpret_cast<CuteQHPieModelMapperCall2>(taken[2]);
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
      CuteQHPieModelMapperCall3 cuteCall = reinterpret_cast<CuteQHPieModelMapperCall3>(taken[3]);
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
      CuteQHPieModelMapperCall4 cuteCall = reinterpret_cast<CuteQHPieModelMapperCall4>(taken[4]);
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
      CuteQHPieModelMapperCall5 cuteCall = reinterpret_cast<CuteQHPieModelMapperCall5>(taken[5]);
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
      CuteQHPieModelMapperCall6 cuteCall = reinterpret_cast<CuteQHPieModelMapperCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QHPieModelMapper::metaObject();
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
    return QHPieModelMapper::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QHPieModelMapper::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK16QHPieModelMapper10metaObjectEv(
    const QHPieModelMapper *self) {
  return self->metaObject();
}

//  void *QHPieModelMapper::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN16QHPieModelMapper11qt_metacastEPKc(
    QHPieModelMapper *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QHPieModelMapper::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN16QHPieModelMapper11qt_metacallEN11QMetaObject4CallEiPPv(
    QHPieModelMapper *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QHPieModelMapper::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN16QHPieModelMapper2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QHPieModelMapper::tr(s, c, n));
}

//  QHPieModelMapper::QHPieModelMapper(QObject *parent)
extern "C" Q_DECL_EXPORT
QHPieModelMapper *ritual_ZN16QHPieModelMapperC1EP7QObject(QObject *parent) {
  return new CuteQHPieModelMapper(parent);
}

//  QAbstractItemModel *QHPieModelMapper::model() const
extern "C" Q_DECL_EXPORT
QAbstractItemModel *ritual_ZNK16QHPieModelMapper5modelEv(
    const QHPieModelMapper *self) {
  return self->model();
}

//  void QHPieModelMapper::setModel(QAbstractItemModel *model)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QHPieModelMapper8setModelEP18QAbstractItemModel(
    QHPieModelMapper *self,
    QAbstractItemModel *model) {
  self->setModel(model);
}

//  QPieSeries *QHPieModelMapper::series() const
extern "C" Q_DECL_EXPORT
QPieSeries *ritual_ZNK16QHPieModelMapper6seriesEv(
    const QHPieModelMapper *self) {
  return self->series();
}

//  void QHPieModelMapper::setSeries(QPieSeries *series)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QHPieModelMapper9setSeriesEP10QPieSeries(
    QHPieModelMapper *self,
    QPieSeries *series) {
  self->setSeries(series);
}

//  int QHPieModelMapper::valuesRow() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QHPieModelMapper9valuesRowEv(const QHPieModelMapper *self) {
  return self->valuesRow();
}

//  void QHPieModelMapper::setValuesRow(int valuesRow)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QHPieModelMapper12setValuesRowEi(
    QHPieModelMapper *self,
    int valuesRow) {
  self->setValuesRow(valuesRow);
}

//  int QHPieModelMapper::labelsRow() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QHPieModelMapper9labelsRowEv(const QHPieModelMapper *self) {
  return self->labelsRow();
}

//  void QHPieModelMapper::setLabelsRow(int labelsRow)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QHPieModelMapper12setLabelsRowEi(
    QHPieModelMapper *self,
    int labelsRow) {
  self->setLabelsRow(labelsRow);
}

//  int QHPieModelMapper::firstColumn() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QHPieModelMapper11firstColumnEv(
    const QHPieModelMapper *self) {
  return self->firstColumn();
}

//  void QHPieModelMapper::setFirstColumn(int firstColumn)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QHPieModelMapper14setFirstColumnEi(
    QHPieModelMapper *self,
    int firstColumn) {
  self->setFirstColumn(firstColumn);
}

//  int QHPieModelMapper::columnCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QHPieModelMapper11columnCountEv(
    const QHPieModelMapper *self) {
  return self->columnCount();
}

//  void QHPieModelMapper::setColumnCount(int columnCount)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QHPieModelMapper14setColumnCountEi(
    QHPieModelMapper *self,
    int columnCount) {
  self->setColumnCount(columnCount);
}

//  void QHPieModelMapper::seriesReplaced()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QHPieModelMapper14seriesReplacedEv(QHPieModelMapper *self) {
  self->seriesReplaced();
}

//  void QHPieModelMapper::modelReplaced()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QHPieModelMapper13modelReplacedEv(QHPieModelMapper *self) {
  self->modelReplaced();
}

//  void QHPieModelMapper::valuesRowChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QHPieModelMapper16valuesRowChangedEv(
    QHPieModelMapper *self) {
  self->valuesRowChanged();
}

//  void QHPieModelMapper::labelsRowChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QHPieModelMapper16labelsRowChangedEv(
    QHPieModelMapper *self) {
  self->labelsRowChanged();
}

//  void QHPieModelMapper::firstColumnChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QHPieModelMapper18firstColumnChangedEv(
    QHPieModelMapper *self) {
  self->firstColumnChanged();
}

//  void QHPieModelMapper::columnCountChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QHPieModelMapper18columnCountChangedEv(
    QHPieModelMapper *self) {
  self->columnCountChanged();
}

//  a Python function taken by a CuteQHPieModelMapper, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QHPieModelMapper(
    QHPieModelMapper *self,
    const char *key,
    void *call) {
  return static_cast<CuteQHPieModelMapper *>(self)->take(key, call);
}

//  the method list moc wrote for QHPieModelMapper, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QHPieModelMapper() {
  return &QHPieModelMapper::staticMetaObject;
}

#endif  // QT_CONFIG(charts_pie_chart)
