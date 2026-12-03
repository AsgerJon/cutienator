//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/qcandlestickmodelmapper.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtCharts/qchartglobal.h>
#if QT_CONFIG(charts_candlestick_chart)
#include <QtCharts/qcandlestickmodelmapper.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QCandlestickModelMapper that Python can take functions over in. Every QCandlestickModelMapper
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef int (*CuteQCandlestickModelMapperCall0)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQCandlestickModelMapperCall1)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQCandlestickModelMapperCall2)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQCandlestickModelMapperCall3)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQCandlestickModelMapperCall4)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQCandlestickModelMapperCall5)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQCandlestickModelMapperCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQCandlestickModelMapperCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQCandlestickModelMapper : public QCandlestickModelMapper {
public:
  using QCandlestickModelMapper::QCandlestickModelMapper;
  void *taken[8] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK23QCandlestickModelMapper11orientationEv")) {
      taken[0] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  Qt::Orientation QCandlestickModelMapper::orientation() const
  Qt::Orientation orientation() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQCandlestickModelMapperCall0 call = reinterpret_cast<CuteQCandlestickModelMapperCall0>(taken[0]);
      int given = call(this, &handled);
      if (handled) return static_cast<Qt::Orientation>(given);
    }
    return {};
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteQCandlestickModelMapperCall1 call = reinterpret_cast<CuteQCandlestickModelMapperCall1>(taken[1]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQCandlestickModelMapperCall2 call = reinterpret_cast<CuteQCandlestickModelMapperCall2>(taken[2]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQCandlestickModelMapperCall3 call = reinterpret_cast<CuteQCandlestickModelMapperCall3>(taken[3]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQCandlestickModelMapperCall4 call = reinterpret_cast<CuteQCandlestickModelMapperCall4>(taken[4]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[5]) {
      int handled = 0;
      CuteQCandlestickModelMapperCall5 call = reinterpret_cast<CuteQCandlestickModelMapperCall5>(taken[5]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int handled = 0;
      CuteQCandlestickModelMapperCall6 call = reinterpret_cast<CuteQCandlestickModelMapperCall6>(taken[6]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[7]) {
      int handled = 0;
      CuteQCandlestickModelMapperCall7 call = reinterpret_cast<CuteQCandlestickModelMapperCall7>(taken[7]);
      call(this, &signal, &handled);
      if (handled) return;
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
    return cuteClassMeta ? cuteClassMeta : QCandlestickModelMapper::metaObject();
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
    return QCandlestickModelMapper::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QCandlestickModelMapper::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK23QCandlestickModelMapper10metaObjectEv(
    const QCandlestickModelMapper *self) {
  return self->metaObject();
}

//  void *QCandlestickModelMapper::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN23QCandlestickModelMapper11qt_metacastEPKc(
    QCandlestickModelMapper *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QCandlestickModelMapper::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN23QCandlestickModelMapper11qt_metacallEN11QMetaObject4CallEiPPv(
    QCandlestickModelMapper *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QCandlestickModelMapper::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN23QCandlestickModelMapper2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QCandlestickModelMapper::tr(s, c, n));
}

//  QCandlestickModelMapper::QCandlestickModelMapper(QObject *parent)
extern "C" Q_DECL_EXPORT
QCandlestickModelMapper *ritual_ZN23QCandlestickModelMapperC1EP7QObject(
    QObject *parent) {
  return new CuteQCandlestickModelMapper(parent);
}

//  void QCandlestickModelMapper::setModel(QAbstractItemModel *model)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QCandlestickModelMapper8setModelEP18QAbstractItemModel(
    QCandlestickModelMapper *self,
    QAbstractItemModel *model) {
  self->setModel(model);
}

//  QAbstractItemModel *QCandlestickModelMapper::model() const
extern "C" Q_DECL_EXPORT
QAbstractItemModel *ritual_ZNK23QCandlestickModelMapper5modelEv(
    const QCandlestickModelMapper *self) {
  return self->model();
}

//  void QCandlestickModelMapper::setSeries(QCandlestickSeries *series)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QCandlestickModelMapper9setSeriesEP18QCandlestickSeries(
    QCandlestickModelMapper *self,
    QCandlestickSeries *series) {
  self->setSeries(series);
}

//  QCandlestickSeries *QCandlestickModelMapper::series() const
extern "C" Q_DECL_EXPORT
QCandlestickSeries *ritual_ZNK23QCandlestickModelMapper6seriesEv(
    const QCandlestickModelMapper *self) {
  return self->series();
}

//  Qt::Orientation QCandlestickModelMapper::orientation() const
extern "C" Q_DECL_EXPORT
Qt::Orientation ritual_ZNK23QCandlestickModelMapper11orientationEv(
    const QCandlestickModelMapper *self) {
  return self->orientation();
}

//  void QCandlestickModelMapper::modelReplaced()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QCandlestickModelMapper13modelReplacedEv(
    QCandlestickModelMapper *self) {
  self->modelReplaced();
}

//  void QCandlestickModelMapper::seriesReplaced()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QCandlestickModelMapper14seriesReplacedEv(
    QCandlestickModelMapper *self) {
  self->seriesReplaced();
}

//  void QCandlestickModelMapper::setTimestamp(int timestamp)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QCandlestickModelMapper12setTimestampEi(
    QCandlestickModelMapper *self,
    int timestamp) {
  self->setTimestamp(timestamp);
}

//  int QCandlestickModelMapper::timestamp() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK23QCandlestickModelMapper9timestampEv(
    const QCandlestickModelMapper *self) {
  return self->timestamp();
}

//  void QCandlestickModelMapper::setOpen(int open)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QCandlestickModelMapper7setOpenEi(
    QCandlestickModelMapper *self,
    int open) {
  self->setOpen(open);
}

//  int QCandlestickModelMapper::open() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK23QCandlestickModelMapper4openEv(
    const QCandlestickModelMapper *self) {
  return self->open();
}

//  void QCandlestickModelMapper::setHigh(int high)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QCandlestickModelMapper7setHighEi(
    QCandlestickModelMapper *self,
    int high) {
  self->setHigh(high);
}

//  int QCandlestickModelMapper::high() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK23QCandlestickModelMapper4highEv(
    const QCandlestickModelMapper *self) {
  return self->high();
}

//  void QCandlestickModelMapper::setLow(int low)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QCandlestickModelMapper6setLowEi(
    QCandlestickModelMapper *self,
    int low) {
  self->setLow(low);
}

//  int QCandlestickModelMapper::low() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK23QCandlestickModelMapper3lowEv(
    const QCandlestickModelMapper *self) {
  return self->low();
}

//  void QCandlestickModelMapper::setClose(int close)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QCandlestickModelMapper8setCloseEi(
    QCandlestickModelMapper *self,
    int close) {
  self->setClose(close);
}

//  int QCandlestickModelMapper::close() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK23QCandlestickModelMapper5closeEv(
    const QCandlestickModelMapper *self) {
  return self->close();
}

//  void QCandlestickModelMapper::setFirstSetSection(int firstSetSection)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QCandlestickModelMapper18setFirstSetSectionEi(
    QCandlestickModelMapper *self,
    int firstSetSection) {
  self->setFirstSetSection(firstSetSection);
}

//  int QCandlestickModelMapper::firstSetSection() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK23QCandlestickModelMapper15firstSetSectionEv(
    const QCandlestickModelMapper *self) {
  return self->firstSetSection();
}

//  void QCandlestickModelMapper::setLastSetSection(int lastSetSection)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QCandlestickModelMapper17setLastSetSectionEi(
    QCandlestickModelMapper *self,
    int lastSetSection) {
  self->setLastSetSection(lastSetSection);
}

//  int QCandlestickModelMapper::lastSetSection() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK23QCandlestickModelMapper14lastSetSectionEv(
    const QCandlestickModelMapper *self) {
  return self->lastSetSection();
}

//  QCandlestickModelMapperPrivate *QCandlestickModelMapper::d_func()
extern "C" Q_DECL_EXPORT
QCandlestickModelMapperPrivate *ritual_ZN23QCandlestickModelMapper6d_funcEv(
    QCandlestickModelMapper *self) {
  return self->d_func();
}

//  const QCandlestickModelMapperPrivate *QCandlestickModelMapper::d_func()
//      const
extern "C" Q_DECL_EXPORT
const QCandlestickModelMapperPrivate *ritual_ZNK23QCandlestickModelMapper6d_funcEv(
    const QCandlestickModelMapper *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQCandlestickModelMapper, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QCandlestickModelMapper(
    QCandlestickModelMapper *self,
    const char *key,
    void *call) {
  return static_cast<CuteQCandlestickModelMapper *>(self)->take(key, call);
}

//  the method list moc wrote for QCandlestickModelMapper, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QCandlestickModelMapper() {
  return &QCandlestickModelMapper::staticMetaObject;
}

#endif  // QT_CONFIG(charts_candlestick_chart)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(charts_candlestick_chart)

//  reads the data member QCandlestickModelMapperPrivate *const
//      QCandlestickModelMapper::d_ptr
extern "C" Q_DECL_EXPORT
QCandlestickModelMapperPrivate *ritual_get_23QCandlestickModelMapper5d_ptr(
    QCandlestickModelMapper *self) {
  return self->d_ptr;
}

#endif  // QT_CONFIG(charts_candlestick_chart)
