//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/qhbarmodelmapper.h, Qt 6.12.0. Changes made here are lost.
#include <QtCharts/qchartglobal.h>
#if QT_CONFIG(charts_bar_chart)
#include <QtCharts/qhbarmodelmapper.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QHBarModelMapper that Python can take functions over in. Every QHBarModelMapper
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQHBarModelMapperCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQHBarModelMapperCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQHBarModelMapperCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQHBarModelMapperCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQHBarModelMapperCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQHBarModelMapperCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQHBarModelMapperCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQHBarModelMapper : public QHBarModelMapper {
public:
  using QHBarModelMapper::QHBarModelMapper;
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
      CuteQHBarModelMapperCall0 cuteCall = reinterpret_cast<CuteQHBarModelMapperCall0>(taken[0]);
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
      CuteQHBarModelMapperCall1 cuteCall = reinterpret_cast<CuteQHBarModelMapperCall1>(taken[1]);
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
      CuteQHBarModelMapperCall2 cuteCall = reinterpret_cast<CuteQHBarModelMapperCall2>(taken[2]);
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
      CuteQHBarModelMapperCall3 cuteCall = reinterpret_cast<CuteQHBarModelMapperCall3>(taken[3]);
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
      CuteQHBarModelMapperCall4 cuteCall = reinterpret_cast<CuteQHBarModelMapperCall4>(taken[4]);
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
      CuteQHBarModelMapperCall5 cuteCall = reinterpret_cast<CuteQHBarModelMapperCall5>(taken[5]);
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
      CuteQHBarModelMapperCall6 cuteCall = reinterpret_cast<CuteQHBarModelMapperCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QHBarModelMapper::metaObject();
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
    return QHBarModelMapper::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QHBarModelMapper::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK16QHBarModelMapper10metaObjectEv(
    const QHBarModelMapper *self) {
  return self->metaObject();
}

//  void *QHBarModelMapper::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN16QHBarModelMapper11qt_metacastEPKc(
    QHBarModelMapper *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QHBarModelMapper::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN16QHBarModelMapper11qt_metacallEN11QMetaObject4CallEiPPv(
    QHBarModelMapper *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QHBarModelMapper::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN16QHBarModelMapper2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QHBarModelMapper::tr(s, c, n));
}

//  QHBarModelMapper::QHBarModelMapper(QObject *parent)
extern "C" Q_DECL_EXPORT
QHBarModelMapper *ritual_ZN16QHBarModelMapperC1EP7QObject(QObject *parent) {
  return new CuteQHBarModelMapper(parent);
}

//  QAbstractItemModel *QHBarModelMapper::model() const
extern "C" Q_DECL_EXPORT
QAbstractItemModel *ritual_ZNK16QHBarModelMapper5modelEv(
    const QHBarModelMapper *self) {
  return self->model();
}

//  void QHBarModelMapper::setModel(QAbstractItemModel *model)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QHBarModelMapper8setModelEP18QAbstractItemModel(
    QHBarModelMapper *self,
    QAbstractItemModel *model) {
  self->setModel(model);
}

//  QAbstractBarSeries *QHBarModelMapper::series() const
extern "C" Q_DECL_EXPORT
QAbstractBarSeries *ritual_ZNK16QHBarModelMapper6seriesEv(
    const QHBarModelMapper *self) {
  return self->series();
}

//  void QHBarModelMapper::setSeries(QAbstractBarSeries *series)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QHBarModelMapper9setSeriesEP18QAbstractBarSeries(
    QHBarModelMapper *self,
    QAbstractBarSeries *series) {
  self->setSeries(series);
}

//  int QHBarModelMapper::firstBarSetRow() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QHBarModelMapper14firstBarSetRowEv(
    const QHBarModelMapper *self) {
  return self->firstBarSetRow();
}

//  void QHBarModelMapper::setFirstBarSetRow(int firstBarSetRow)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QHBarModelMapper17setFirstBarSetRowEi(
    QHBarModelMapper *self,
    int firstBarSetRow) {
  self->setFirstBarSetRow(firstBarSetRow);
}

//  int QHBarModelMapper::lastBarSetRow() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QHBarModelMapper13lastBarSetRowEv(
    const QHBarModelMapper *self) {
  return self->lastBarSetRow();
}

//  void QHBarModelMapper::setLastBarSetRow(int lastBarSetRow)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QHBarModelMapper16setLastBarSetRowEi(
    QHBarModelMapper *self,
    int lastBarSetRow) {
  self->setLastBarSetRow(lastBarSetRow);
}

//  int QHBarModelMapper::firstColumn() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QHBarModelMapper11firstColumnEv(
    const QHBarModelMapper *self) {
  return self->firstColumn();
}

//  void QHBarModelMapper::setFirstColumn(int firstColumn)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QHBarModelMapper14setFirstColumnEi(
    QHBarModelMapper *self,
    int firstColumn) {
  self->setFirstColumn(firstColumn);
}

//  int QHBarModelMapper::columnCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QHBarModelMapper11columnCountEv(
    const QHBarModelMapper *self) {
  return self->columnCount();
}

//  void QHBarModelMapper::setColumnCount(int columnCount)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QHBarModelMapper14setColumnCountEi(
    QHBarModelMapper *self,
    int columnCount) {
  self->setColumnCount(columnCount);
}

//  void QHBarModelMapper::seriesReplaced()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QHBarModelMapper14seriesReplacedEv(QHBarModelMapper *self) {
  self->seriesReplaced();
}

//  void QHBarModelMapper::modelReplaced()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QHBarModelMapper13modelReplacedEv(QHBarModelMapper *self) {
  self->modelReplaced();
}

//  void QHBarModelMapper::firstBarSetRowChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QHBarModelMapper21firstBarSetRowChangedEv(
    QHBarModelMapper *self) {
  self->firstBarSetRowChanged();
}

//  void QHBarModelMapper::lastBarSetRowChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QHBarModelMapper20lastBarSetRowChangedEv(
    QHBarModelMapper *self) {
  self->lastBarSetRowChanged();
}

//  void QHBarModelMapper::firstColumnChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QHBarModelMapper18firstColumnChangedEv(
    QHBarModelMapper *self) {
  self->firstColumnChanged();
}

//  void QHBarModelMapper::columnCountChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QHBarModelMapper18columnCountChangedEv(
    QHBarModelMapper *self) {
  self->columnCountChanged();
}

//  a Python function taken by a CuteQHBarModelMapper, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QHBarModelMapper(
    QHBarModelMapper *self,
    const char *key,
    void *call) {
  return static_cast<CuteQHBarModelMapper *>(self)->take(key, call);
}

//  the method list moc wrote for QHBarModelMapper, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QHBarModelMapper() {
  return &QHBarModelMapper::staticMetaObject;
}

#endif  // QT_CONFIG(charts_bar_chart)
