//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/qvpiemodelmapper.h, Qt 6.12.0. Changes made here are lost.
#include <QtCharts/qchartglobal.h>
#if QT_CONFIG(charts_pie_chart)
#include <QtCharts/qvpiemodelmapper.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QVPieModelMapper that Python can take functions over in. Every QVPieModelMapper
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQVPieModelMapperCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQVPieModelMapperCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQVPieModelMapperCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQVPieModelMapperCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQVPieModelMapperCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQVPieModelMapperCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQVPieModelMapperCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQVPieModelMapper : public QVPieModelMapper {
public:
  using QVPieModelMapper::QVPieModelMapper;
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
      CuteQVPieModelMapperCall0 cuteCall = reinterpret_cast<CuteQVPieModelMapperCall0>(taken[0]);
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
      CuteQVPieModelMapperCall1 cuteCall = reinterpret_cast<CuteQVPieModelMapperCall1>(taken[1]);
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
      CuteQVPieModelMapperCall2 cuteCall = reinterpret_cast<CuteQVPieModelMapperCall2>(taken[2]);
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
      CuteQVPieModelMapperCall3 cuteCall = reinterpret_cast<CuteQVPieModelMapperCall3>(taken[3]);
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
      CuteQVPieModelMapperCall4 cuteCall = reinterpret_cast<CuteQVPieModelMapperCall4>(taken[4]);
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
      CuteQVPieModelMapperCall5 cuteCall = reinterpret_cast<CuteQVPieModelMapperCall5>(taken[5]);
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
      CuteQVPieModelMapperCall6 cuteCall = reinterpret_cast<CuteQVPieModelMapperCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QVPieModelMapper::metaObject();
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
    return QVPieModelMapper::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QVPieModelMapper::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK16QVPieModelMapper10metaObjectEv(
    const QVPieModelMapper *self) {
  return self->metaObject();
}

//  void *QVPieModelMapper::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN16QVPieModelMapper11qt_metacastEPKc(
    QVPieModelMapper *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QVPieModelMapper::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN16QVPieModelMapper11qt_metacallEN11QMetaObject4CallEiPPv(
    QVPieModelMapper *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QVPieModelMapper::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN16QVPieModelMapper2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QVPieModelMapper::tr(s, c, n));
}

//  QVPieModelMapper::QVPieModelMapper(QObject *parent)
extern "C" Q_DECL_EXPORT
QVPieModelMapper *ritual_ZN16QVPieModelMapperC1EP7QObject(QObject *parent) {
  return new CuteQVPieModelMapper(parent);
}

//  QAbstractItemModel *QVPieModelMapper::model() const
extern "C" Q_DECL_EXPORT
QAbstractItemModel *ritual_ZNK16QVPieModelMapper5modelEv(
    const QVPieModelMapper *self) {
  return self->model();
}

//  void QVPieModelMapper::setModel(QAbstractItemModel *model)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QVPieModelMapper8setModelEP18QAbstractItemModel(
    QVPieModelMapper *self,
    QAbstractItemModel *model) {
  self->setModel(model);
}

//  QPieSeries *QVPieModelMapper::series() const
extern "C" Q_DECL_EXPORT
QPieSeries *ritual_ZNK16QVPieModelMapper6seriesEv(
    const QVPieModelMapper *self) {
  return self->series();
}

//  void QVPieModelMapper::setSeries(QPieSeries *series)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QVPieModelMapper9setSeriesEP10QPieSeries(
    QVPieModelMapper *self,
    QPieSeries *series) {
  self->setSeries(series);
}

//  int QVPieModelMapper::valuesColumn() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QVPieModelMapper12valuesColumnEv(
    const QVPieModelMapper *self) {
  return self->valuesColumn();
}

//  void QVPieModelMapper::setValuesColumn(int valuesColumn)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QVPieModelMapper15setValuesColumnEi(
    QVPieModelMapper *self,
    int valuesColumn) {
  self->setValuesColumn(valuesColumn);
}

//  int QVPieModelMapper::labelsColumn() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QVPieModelMapper12labelsColumnEv(
    const QVPieModelMapper *self) {
  return self->labelsColumn();
}

//  void QVPieModelMapper::setLabelsColumn(int labelsColumn)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QVPieModelMapper15setLabelsColumnEi(
    QVPieModelMapper *self,
    int labelsColumn) {
  self->setLabelsColumn(labelsColumn);
}

//  int QVPieModelMapper::firstRow() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QVPieModelMapper8firstRowEv(const QVPieModelMapper *self) {
  return self->firstRow();
}

//  void QVPieModelMapper::setFirstRow(int firstRow)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QVPieModelMapper11setFirstRowEi(
    QVPieModelMapper *self,
    int firstRow) {
  self->setFirstRow(firstRow);
}

//  int QVPieModelMapper::rowCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QVPieModelMapper8rowCountEv(const QVPieModelMapper *self) {
  return self->rowCount();
}

//  void QVPieModelMapper::setRowCount(int rowCount)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QVPieModelMapper11setRowCountEi(
    QVPieModelMapper *self,
    int rowCount) {
  self->setRowCount(rowCount);
}

//  void QVPieModelMapper::seriesReplaced()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QVPieModelMapper14seriesReplacedEv(QVPieModelMapper *self) {
  self->seriesReplaced();
}

//  void QVPieModelMapper::modelReplaced()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QVPieModelMapper13modelReplacedEv(QVPieModelMapper *self) {
  self->modelReplaced();
}

//  void QVPieModelMapper::valuesColumnChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QVPieModelMapper19valuesColumnChangedEv(
    QVPieModelMapper *self) {
  self->valuesColumnChanged();
}

//  void QVPieModelMapper::labelsColumnChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QVPieModelMapper19labelsColumnChangedEv(
    QVPieModelMapper *self) {
  self->labelsColumnChanged();
}

//  void QVPieModelMapper::firstRowChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QVPieModelMapper15firstRowChangedEv(QVPieModelMapper *self) {
  self->firstRowChanged();
}

//  void QVPieModelMapper::rowCountChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QVPieModelMapper15rowCountChangedEv(QVPieModelMapper *self) {
  self->rowCountChanged();
}

//  a Python function taken by a CuteQVPieModelMapper, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QVPieModelMapper(
    QVPieModelMapper *self,
    const char *key,
    void *call) {
  return static_cast<CuteQVPieModelMapper *>(self)->take(key, call);
}

//  the method list moc wrote for QVPieModelMapper, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QVPieModelMapper() {
  return &QVPieModelMapper::staticMetaObject;
}

#endif  // QT_CONFIG(charts_pie_chart)
