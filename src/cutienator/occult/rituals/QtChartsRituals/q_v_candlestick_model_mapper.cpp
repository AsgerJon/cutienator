//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/qvcandlestickmodelmapper.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtCharts/qchartglobal.h>
#if QT_CONFIG(charts_candlestick_chart)
#include <QtCharts/qvcandlestickmodelmapper.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QVCandlestickModelMapper that Python can take functions over in. Every QVCandlestickModelMapper
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef int (*CuteQVCandlestickModelMapperCall0)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQVCandlestickModelMapperCall1)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQVCandlestickModelMapperCall2)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQVCandlestickModelMapperCall3)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQVCandlestickModelMapperCall4)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQVCandlestickModelMapperCall5)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQVCandlestickModelMapperCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQVCandlestickModelMapperCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQVCandlestickModelMapper : public QVCandlestickModelMapper {
public:
  using QVCandlestickModelMapper::QVCandlestickModelMapper;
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

  //  Qt::Orientation QVCandlestickModelMapper::orientation() const
  Qt::Orientation orientation() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQVCandlestickModelMapperCall0 cuteCall = reinterpret_cast<CuteQVCandlestickModelMapperCall0>(taken[0]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<Qt::Orientation>(cuteGiven);
    }
    return QVCandlestickModelMapper::orientation();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQVCandlestickModelMapperCall1 cuteCall = reinterpret_cast<CuteQVCandlestickModelMapperCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQVCandlestickModelMapperCall2 cuteCall = reinterpret_cast<CuteQVCandlestickModelMapperCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQVCandlestickModelMapperCall3 cuteCall = reinterpret_cast<CuteQVCandlestickModelMapperCall3>(taken[3]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQVCandlestickModelMapperCall4 cuteCall = reinterpret_cast<CuteQVCandlestickModelMapperCall4>(taken[4]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQVCandlestickModelMapperCall5 cuteCall = reinterpret_cast<CuteQVCandlestickModelMapperCall5>(taken[5]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQVCandlestickModelMapperCall6 cuteCall = reinterpret_cast<CuteQVCandlestickModelMapperCall6>(taken[6]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQVCandlestickModelMapperCall7 cuteCall = reinterpret_cast<CuteQVCandlestickModelMapperCall7>(taken[7]);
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
    return cuteClassMeta ? cuteClassMeta : QVCandlestickModelMapper::metaObject();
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
    return QVCandlestickModelMapper::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QVCandlestickModelMapper::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK24QVCandlestickModelMapper10metaObjectEv(
    const QVCandlestickModelMapper *self) {
  return self->metaObject();
}

//  void *QVCandlestickModelMapper::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN24QVCandlestickModelMapper11qt_metacastEPKc(
    QVCandlestickModelMapper *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QVCandlestickModelMapper::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN24QVCandlestickModelMapper11qt_metacallEN11QMetaObject4CallEiPPv(
    QVCandlestickModelMapper *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QVCandlestickModelMapper::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN24QVCandlestickModelMapper2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QVCandlestickModelMapper::tr(s, c, n));
}

//  QVCandlestickModelMapper::QVCandlestickModelMapper(QObject *parent)
extern "C" Q_DECL_EXPORT
QVCandlestickModelMapper *ritual_ZN24QVCandlestickModelMapperC1EP7QObject(
    QObject *parent) {
  return new CuteQVCandlestickModelMapper(parent);
}

//  Qt::Orientation QVCandlestickModelMapper::orientation() const
extern "C" Q_DECL_EXPORT
Qt::Orientation ritual_ZNK24QVCandlestickModelMapper11orientationEv(
    const QVCandlestickModelMapper *self) {
  return self->orientation();
}

//  void QVCandlestickModelMapper::setTimestampRow(int timestampRow)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QVCandlestickModelMapper15setTimestampRowEi(
    QVCandlestickModelMapper *self,
    int timestampRow) {
  self->setTimestampRow(timestampRow);
}

//  int QVCandlestickModelMapper::timestampRow() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK24QVCandlestickModelMapper12timestampRowEv(
    const QVCandlestickModelMapper *self) {
  return self->timestampRow();
}

//  void QVCandlestickModelMapper::setOpenRow(int openRow)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QVCandlestickModelMapper10setOpenRowEi(
    QVCandlestickModelMapper *self,
    int openRow) {
  self->setOpenRow(openRow);
}

//  int QVCandlestickModelMapper::openRow() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK24QVCandlestickModelMapper7openRowEv(
    const QVCandlestickModelMapper *self) {
  return self->openRow();
}

//  void QVCandlestickModelMapper::setHighRow(int highRow)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QVCandlestickModelMapper10setHighRowEi(
    QVCandlestickModelMapper *self,
    int highRow) {
  self->setHighRow(highRow);
}

//  int QVCandlestickModelMapper::highRow() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK24QVCandlestickModelMapper7highRowEv(
    const QVCandlestickModelMapper *self) {
  return self->highRow();
}

//  void QVCandlestickModelMapper::setLowRow(int lowRow)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QVCandlestickModelMapper9setLowRowEi(
    QVCandlestickModelMapper *self,
    int lowRow) {
  self->setLowRow(lowRow);
}

//  int QVCandlestickModelMapper::lowRow() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK24QVCandlestickModelMapper6lowRowEv(
    const QVCandlestickModelMapper *self) {
  return self->lowRow();
}

//  void QVCandlestickModelMapper::setCloseRow(int closeRow)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QVCandlestickModelMapper11setCloseRowEi(
    QVCandlestickModelMapper *self,
    int closeRow) {
  self->setCloseRow(closeRow);
}

//  int QVCandlestickModelMapper::closeRow() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK24QVCandlestickModelMapper8closeRowEv(
    const QVCandlestickModelMapper *self) {
  return self->closeRow();
}

//  void QVCandlestickModelMapper::setFirstSetColumn(int firstSetColumn)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QVCandlestickModelMapper17setFirstSetColumnEi(
    QVCandlestickModelMapper *self,
    int firstSetColumn) {
  self->setFirstSetColumn(firstSetColumn);
}

//  int QVCandlestickModelMapper::firstSetColumn() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK24QVCandlestickModelMapper14firstSetColumnEv(
    const QVCandlestickModelMapper *self) {
  return self->firstSetColumn();
}

//  void QVCandlestickModelMapper::setLastSetColumn(int lastSetColumn)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QVCandlestickModelMapper16setLastSetColumnEi(
    QVCandlestickModelMapper *self,
    int lastSetColumn) {
  self->setLastSetColumn(lastSetColumn);
}

//  int QVCandlestickModelMapper::lastSetColumn() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK24QVCandlestickModelMapper13lastSetColumnEv(
    const QVCandlestickModelMapper *self) {
  return self->lastSetColumn();
}

//  void QVCandlestickModelMapper::timestampRowChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QVCandlestickModelMapper19timestampRowChangedEv(
    QVCandlestickModelMapper *self) {
  self->timestampRowChanged();
}

//  void QVCandlestickModelMapper::openRowChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QVCandlestickModelMapper14openRowChangedEv(
    QVCandlestickModelMapper *self) {
  self->openRowChanged();
}

//  void QVCandlestickModelMapper::highRowChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QVCandlestickModelMapper14highRowChangedEv(
    QVCandlestickModelMapper *self) {
  self->highRowChanged();
}

//  void QVCandlestickModelMapper::lowRowChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QVCandlestickModelMapper13lowRowChangedEv(
    QVCandlestickModelMapper *self) {
  self->lowRowChanged();
}

//  void QVCandlestickModelMapper::closeRowChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QVCandlestickModelMapper15closeRowChangedEv(
    QVCandlestickModelMapper *self) {
  self->closeRowChanged();
}

//  void QVCandlestickModelMapper::firstSetColumnChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QVCandlestickModelMapper21firstSetColumnChangedEv(
    QVCandlestickModelMapper *self) {
  self->firstSetColumnChanged();
}

//  void QVCandlestickModelMapper::lastSetColumnChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QVCandlestickModelMapper20lastSetColumnChangedEv(
    QVCandlestickModelMapper *self) {
  self->lastSetColumnChanged();
}

//  a Python function taken by a CuteQVCandlestickModelMapper, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QVCandlestickModelMapper(
    QVCandlestickModelMapper *self,
    const char *key,
    void *call) {
  return static_cast<CuteQVCandlestickModelMapper *>(self)->take(key, call);
}

//  the method list moc wrote for QVCandlestickModelMapper, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QVCandlestickModelMapper() {
  return &QVCandlestickModelMapper::staticMetaObject;
}

//  Qt::Orientation QVCandlestickModelMapper::orientation() const
extern "C" Q_DECL_EXPORT
Qt::Orientation ritual_own_ZNK24QVCandlestickModelMapper11orientationEv(
    const QVCandlestickModelMapper *self) {
  return self->QVCandlestickModelMapper::orientation();
}

#endif  // QT_CONFIG(charts_candlestick_chart)
