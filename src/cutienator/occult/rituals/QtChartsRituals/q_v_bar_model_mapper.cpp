//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/qvbarmodelmapper.h, Qt 6.12.0. Changes made here are lost.
#include <QtCharts/qchartglobal.h>
#if QT_CONFIG(charts_bar_chart)
#include <QtCharts/qvbarmodelmapper.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QVBarModelMapper that Python can take functions over in. Every QVBarModelMapper
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQVBarModelMapperCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQVBarModelMapperCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQVBarModelMapperCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQVBarModelMapperCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQVBarModelMapperCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQVBarModelMapperCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQVBarModelMapperCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQVBarModelMapper : public QVBarModelMapper {
public:
  using QVBarModelMapper::QVBarModelMapper;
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
      CuteQVBarModelMapperCall0 cuteCall = reinterpret_cast<CuteQVBarModelMapperCall0>(taken[0]);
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
      CuteQVBarModelMapperCall1 cuteCall = reinterpret_cast<CuteQVBarModelMapperCall1>(taken[1]);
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
      CuteQVBarModelMapperCall2 cuteCall = reinterpret_cast<CuteQVBarModelMapperCall2>(taken[2]);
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
      CuteQVBarModelMapperCall3 cuteCall = reinterpret_cast<CuteQVBarModelMapperCall3>(taken[3]);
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
      CuteQVBarModelMapperCall4 cuteCall = reinterpret_cast<CuteQVBarModelMapperCall4>(taken[4]);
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
      CuteQVBarModelMapperCall5 cuteCall = reinterpret_cast<CuteQVBarModelMapperCall5>(taken[5]);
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
      CuteQVBarModelMapperCall6 cuteCall = reinterpret_cast<CuteQVBarModelMapperCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QVBarModelMapper::metaObject();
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
    return QVBarModelMapper::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QVBarModelMapper::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK16QVBarModelMapper10metaObjectEv(
    const QVBarModelMapper *self) {
  return self->metaObject();
}

//  void *QVBarModelMapper::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN16QVBarModelMapper11qt_metacastEPKc(
    QVBarModelMapper *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QVBarModelMapper::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN16QVBarModelMapper11qt_metacallEN11QMetaObject4CallEiPPv(
    QVBarModelMapper *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QVBarModelMapper::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN16QVBarModelMapper2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QVBarModelMapper::tr(s, c, n));
}

//  QVBarModelMapper::QVBarModelMapper(QObject *parent)
extern "C" Q_DECL_EXPORT
QVBarModelMapper *ritual_ZN16QVBarModelMapperC1EP7QObject(QObject *parent) {
  return new CuteQVBarModelMapper(parent);
}

//  QAbstractItemModel *QVBarModelMapper::model() const
extern "C" Q_DECL_EXPORT
QAbstractItemModel *ritual_ZNK16QVBarModelMapper5modelEv(
    const QVBarModelMapper *self) {
  return self->model();
}

//  void QVBarModelMapper::setModel(QAbstractItemModel *model)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QVBarModelMapper8setModelEP18QAbstractItemModel(
    QVBarModelMapper *self,
    QAbstractItemModel *model) {
  self->setModel(model);
}

//  QAbstractBarSeries *QVBarModelMapper::series() const
extern "C" Q_DECL_EXPORT
QAbstractBarSeries *ritual_ZNK16QVBarModelMapper6seriesEv(
    const QVBarModelMapper *self) {
  return self->series();
}

//  void QVBarModelMapper::setSeries(QAbstractBarSeries *series)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QVBarModelMapper9setSeriesEP18QAbstractBarSeries(
    QVBarModelMapper *self,
    QAbstractBarSeries *series) {
  self->setSeries(series);
}

//  int QVBarModelMapper::firstBarSetColumn() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QVBarModelMapper17firstBarSetColumnEv(
    const QVBarModelMapper *self) {
  return self->firstBarSetColumn();
}

//  void QVBarModelMapper::setFirstBarSetColumn(int firstBarSetColumn)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QVBarModelMapper20setFirstBarSetColumnEi(
    QVBarModelMapper *self,
    int firstBarSetColumn) {
  self->setFirstBarSetColumn(firstBarSetColumn);
}

//  int QVBarModelMapper::lastBarSetColumn() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QVBarModelMapper16lastBarSetColumnEv(
    const QVBarModelMapper *self) {
  return self->lastBarSetColumn();
}

//  void QVBarModelMapper::setLastBarSetColumn(int lastBarSetColumn)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QVBarModelMapper19setLastBarSetColumnEi(
    QVBarModelMapper *self,
    int lastBarSetColumn) {
  self->setLastBarSetColumn(lastBarSetColumn);
}

//  int QVBarModelMapper::firstRow() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QVBarModelMapper8firstRowEv(const QVBarModelMapper *self) {
  return self->firstRow();
}

//  void QVBarModelMapper::setFirstRow(int firstRow)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QVBarModelMapper11setFirstRowEi(
    QVBarModelMapper *self,
    int firstRow) {
  self->setFirstRow(firstRow);
}

//  int QVBarModelMapper::rowCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QVBarModelMapper8rowCountEv(const QVBarModelMapper *self) {
  return self->rowCount();
}

//  void QVBarModelMapper::setRowCount(int rowCount)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QVBarModelMapper11setRowCountEi(
    QVBarModelMapper *self,
    int rowCount) {
  self->setRowCount(rowCount);
}

//  void QVBarModelMapper::seriesReplaced()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QVBarModelMapper14seriesReplacedEv(QVBarModelMapper *self) {
  self->seriesReplaced();
}

//  void QVBarModelMapper::modelReplaced()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QVBarModelMapper13modelReplacedEv(QVBarModelMapper *self) {
  self->modelReplaced();
}

//  void QVBarModelMapper::firstBarSetColumnChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QVBarModelMapper24firstBarSetColumnChangedEv(
    QVBarModelMapper *self) {
  self->firstBarSetColumnChanged();
}

//  void QVBarModelMapper::lastBarSetColumnChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QVBarModelMapper23lastBarSetColumnChangedEv(
    QVBarModelMapper *self) {
  self->lastBarSetColumnChanged();
}

//  void QVBarModelMapper::firstRowChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QVBarModelMapper15firstRowChangedEv(QVBarModelMapper *self) {
  self->firstRowChanged();
}

//  void QVBarModelMapper::rowCountChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QVBarModelMapper15rowCountChangedEv(QVBarModelMapper *self) {
  self->rowCountChanged();
}

//  a Python function taken by a CuteQVBarModelMapper, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QVBarModelMapper(
    QVBarModelMapper *self,
    const char *key,
    void *call) {
  return static_cast<CuteQVBarModelMapper *>(self)->take(key, call);
}

//  the method list moc wrote for QVBarModelMapper, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QVBarModelMapper() {
  return &QVBarModelMapper::staticMetaObject;
}

#endif  // QT_CONFIG(charts_bar_chart)
