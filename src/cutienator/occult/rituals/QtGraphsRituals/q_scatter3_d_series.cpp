//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphs/qscatter3dseries.h, Qt 6.12.0. Changes made here are lost, save
//  the look at some properties ('cuteChecked'), written by hand on
//  2026-12-23, and what the constructors and 'setDataProxy' do beside Qt's
//  own, written by hand on 2026-12-23, and kept by hand; see
//  bin/dev_tooling/by_hand.txt.
#include <QtGraphs/qgraphsglobal.h>
#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_scatter3d))
#include <QtGraphs/QtGraphs>
#include <QtGraphs/qscatter3dseries.h>
#include <QtCore/qstring.h>
#include <QtGraphs/qscatterdataitem.h>
#include <QtGui/qvectornd.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>
#include <functional>
#include <QtCore/qcoreevent.h>
#include <QtCore/qpointer.h>
#include <QtGraphs/qscatterdataproxy.h>

//  By hand on 2026-12-23 (the ledger's P251): runs 'work' in the place of a
//  removal a program asked for by 'deleteLater', where Qt removes the object
//  itself as it is given another, and would remove one again that is gone.
//  'work' has it removed.
namespace {
struct CuteInPlaceOfRemoval final : QObject {
  std::function<bool()> work;

  CuteInPlaceOfRemoval(QObject *watched, std::function<bool()> given)
      : work(std::move(given)) {
    //  Qt takes a filter of the same thread alone.
    if (watched->thread() == thread())
      watched->installEventFilter(this);
    QObject::connect(watched, &QObject::destroyed, this,
                     &QObject::deleteLater, Qt::DirectConnection);
  }

  bool eventFilter(QObject *, QEvent *event) override {
    return event->type() == QEvent::DeferredDelete && work();
  }
};
}  // namespace

//  Has a series be given another proxy before one it holds goes; for the
//  ritual file of QSpline3DSeries too.
QScatter3DSeries *cuteFollowProxy(QScatter3DSeries *self,
                                  QScatterDataProxy *proxy) {
  if (proxy)
    new CuteInPlaceOfRemoval(proxy, [series = QPointer(self), proxy] {
      if (!series || series->dataProxy() != proxy)
        return false;
      series->setDataProxy(new QScatterDataProxy);
      return true;
    });
  return self;
}
#include <QtCore/qmetatype.h>

//  A QScatter3DSeries that Python can take functions over in. Every QScatter3DSeries
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQScatter3DSeriesCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQScatter3DSeriesCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQScatter3DSeriesCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQScatter3DSeriesCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQScatter3DSeriesCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQScatter3DSeriesCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQScatter3DSeriesCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQScatter3DSeries : public QScatter3DSeries {
public:
  using QScatter3DSeries::QScatter3DSeries;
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
      CuteQScatter3DSeriesCall0 cuteCall = reinterpret_cast<CuteQScatter3DSeriesCall0>(taken[0]);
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
      CuteQScatter3DSeriesCall1 cuteCall = reinterpret_cast<CuteQScatter3DSeriesCall1>(taken[1]);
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
      CuteQScatter3DSeriesCall2 cuteCall = reinterpret_cast<CuteQScatter3DSeriesCall2>(taken[2]);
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
      CuteQScatter3DSeriesCall3 cuteCall = reinterpret_cast<CuteQScatter3DSeriesCall3>(taken[3]);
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
      CuteQScatter3DSeriesCall4 cuteCall = reinterpret_cast<CuteQScatter3DSeriesCall4>(taken[4]);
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
      CuteQScatter3DSeriesCall5 cuteCall = reinterpret_cast<CuteQScatter3DSeriesCall5>(taken[5]);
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
      CuteQScatter3DSeriesCall6 cuteCall = reinterpret_cast<CuteQScatter3DSeriesCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QScatter3DSeries::metaObject();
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
    return QScatter3DSeries::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QScatter3DSeries::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK16QScatter3DSeries10metaObjectEv(
    const QScatter3DSeries *self) {
  return self->metaObject();
}

//  void *QScatter3DSeries::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN16QScatter3DSeries11qt_metacastEPKc(
    QScatter3DSeries *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QScatter3DSeries::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN16QScatter3DSeries11qt_metacallEN11QMetaObject4CallEiPPv(
    QScatter3DSeries *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QScatter3DSeries::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN16QScatter3DSeries2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QScatter3DSeries::tr(s, c, n));
}

//  QScatter3DSeries::QScatter3DSeries(QObject *parent)
extern "C" Q_DECL_EXPORT
QScatter3DSeries *ritual_ZN16QScatter3DSeriesC1EP7QObject(QObject *parent) {
  auto *const made = new CuteQScatter3DSeries(parent);
  return cuteFollowProxy(made, made->dataProxy());
}

//  QScatter3DSeries::QScatter3DSeries(QScatterDataProxy *dataProxy, QObject
//      *parent)
extern "C" Q_DECL_EXPORT
QScatter3DSeries *ritual_ZN16QScatter3DSeriesC1EP17QScatterDataProxyP7QObject(
    QScatterDataProxy *dataProxy,
    QObject *parent) {
  return cuteFollowProxy(new CuteQScatter3DSeries(dataProxy, parent), dataProxy);
}

//  QScatter3DSeries::~QScatter3DSeries()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QScatter3DSeriesD1Ev(QScatter3DSeries *self) {
  delete self;
}

//  void QScatter3DSeries::setDataProxy(QScatterDataProxy *proxy)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QScatter3DSeries12setDataProxyEP17QScatterDataProxy(
    QScatter3DSeries *self,
    QScatterDataProxy *proxy) {
  self->setDataProxy(proxy);
  cuteFollowProxy(self, proxy);
}

//  QScatterDataProxy *QScatter3DSeries::dataProxy() const
extern "C" Q_DECL_EXPORT
QScatterDataProxy *ritual_ZNK16QScatter3DSeries9dataProxyEv(
    const QScatter3DSeries *self) {
  return self->dataProxy();
}

//  void QScatter3DSeries::setSelectedItem(qsizetype index)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QScatter3DSeries15setSelectedItemEx(
    QScatter3DSeries *self,
    qsizetype index) {
  self->setSelectedItem(index);
}

//  qsizetype QScatter3DSeries::selectedItem() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK16QScatter3DSeries12selectedItemEv(
    const QScatter3DSeries *self) {
  return self->selectedItem();
}

//  qsizetype QScatter3DSeries::invalidSelectionIndex()
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZN16QScatter3DSeries21invalidSelectionIndexEv() {
  return QScatter3DSeries::invalidSelectionIndex();
}

//  void QScatter3DSeries::setItemSize(float size)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QScatter3DSeries11setItemSizeEf(
    QScatter3DSeries *self,
    float size) {
  self->setItemSize(size);
}

//  float QScatter3DSeries::itemSize() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK16QScatter3DSeries8itemSizeEv(const QScatter3DSeries *self) {
  return self->itemSize();
}

//  void QScatter3DSeries::setDataArray(const QScatterDataArray
//      &newDataArray)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QScatter3DSeries12setDataArrayERK5QListI16QScatterDataItemE(
    QScatter3DSeries *self,
    const QList<QScatterDataItem> *newDataArray) {
  self->setDataArray(*newDataArray);
}

//  void QScatter3DSeries::clearArray()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QScatter3DSeries10clearArrayEv(QScatter3DSeries *self) {
  self->clearArray();
}

//  const QScatterDataArray &QScatter3DSeries::dataArray() const
extern "C" Q_DECL_EXPORT
QList<QScatterDataItem> *ritual_ZNKR16QScatter3DSeries9dataArrayEv(
    const QScatter3DSeries *self) {
  return new QList<QScatterDataItem>(self->dataArray());
}

//  void QScatter3DSeries::setScaleArray(const QList<QVector3D>
//      &newScaleArray)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QScatter3DSeries13setScaleArrayERK5QListI9QVector3DE(
    QScatter3DSeries *self,
    const QList<QVector3D> *newScaleArray) {
  self->setScaleArray(*newScaleArray);
}

//  void QScatter3DSeries::clearScaleArray()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QScatter3DSeries15clearScaleArrayEv(QScatter3DSeries *self) {
  self->clearScaleArray();
}

//  const QList<QVector3D> &QScatter3DSeries::scaleArray() const
extern "C" Q_DECL_EXPORT
QList<QVector3D> *ritual_ZNKR16QScatter3DSeries10scaleArrayEv(
    const QScatter3DSeries *self) {
  return new QList<QVector3D>(self->scaleArray());
}

//  void QScatter3DSeries::setAxisX(QValue3DAxis *axis)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QScatter3DSeries8setAxisXEP12QValue3DAxis(
    QScatter3DSeries *self,
    QValue3DAxis *axis) {
  self->setAxisX(axis);
}

//  void QScatter3DSeries::setAxisY(QValue3DAxis *axis)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QScatter3DSeries8setAxisYEP12QValue3DAxis(
    QScatter3DSeries *self,
    QValue3DAxis *axis) {
  self->setAxisY(axis);
}

//  void QScatter3DSeries::setAxisZ(QValue3DAxis *axis)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QScatter3DSeries8setAxisZEP12QValue3DAxis(
    QScatter3DSeries *self,
    QValue3DAxis *axis) {
  self->setAxisZ(axis);
}

//  QValue3DAxis *QScatter3DSeries::axisX() const
extern "C" Q_DECL_EXPORT
QValue3DAxis *ritual_ZNK16QScatter3DSeries5axisXEv(
    const QScatter3DSeries *self) {
  return self->axisX();
}

//  QValue3DAxis *QScatter3DSeries::axisY() const
extern "C" Q_DECL_EXPORT
QValue3DAxis *ritual_ZNK16QScatter3DSeries5axisYEv(
    const QScatter3DSeries *self) {
  return self->axisY();
}

//  QValue3DAxis *QScatter3DSeries::axisZ() const
extern "C" Q_DECL_EXPORT
QValue3DAxis *ritual_ZNK16QScatter3DSeries5axisZEv(
    const QScatter3DSeries *self) {
  return self->axisZ();
}

//  void QScatter3DSeries::resetAxisX()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QScatter3DSeries10resetAxisXEv(QScatter3DSeries *self) {
  self->resetAxisX();
}

//  void QScatter3DSeries::resetAxisY()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QScatter3DSeries10resetAxisYEv(QScatter3DSeries *self) {
  self->resetAxisY();
}

//  void QScatter3DSeries::resetAxisZ()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QScatter3DSeries10resetAxisZEv(QScatter3DSeries *self) {
  self->resetAxisZ();
}

//  void QScatter3DSeries::dataProxyChanged(QScatterDataProxy *proxy)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QScatter3DSeries16dataProxyChangedEP17QScatterDataProxy(
    QScatter3DSeries *self,
    QScatterDataProxy *proxy) {
  self->dataProxyChanged(proxy);
}

//  void QScatter3DSeries::selectedItemChanged(qsizetype index)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QScatter3DSeries19selectedItemChangedEx(
    QScatter3DSeries *self,
    qsizetype index) {
  self->selectedItemChanged(index);
}

//  void QScatter3DSeries::itemSizeChanged(float size)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QScatter3DSeries15itemSizeChangedEf(
    QScatter3DSeries *self,
    float size) {
  self->itemSizeChanged(size);
}

//  void QScatter3DSeries::dataArrayChanged(const QScatterDataArray &array)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QScatter3DSeries16dataArrayChangedERK5QListI16QScatterDataItemE(
    QScatter3DSeries *self,
    const QList<QScatterDataItem> *array) {
  self->dataArrayChanged(*array);
}

//  void QScatter3DSeries::scaleArrayChanged(const QList<QVector3D>
//      &scaleArray)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QScatter3DSeries17scaleArrayChangedERK5QListI9QVector3DE(
    QScatter3DSeries *self,
    const QList<QVector3D> *scaleArray) {
  self->scaleArrayChanged(*scaleArray);
}

//  void QScatter3DSeries::axisXChanged(QValue3DAxis *axis)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QScatter3DSeries12axisXChangedEP12QValue3DAxis(
    QScatter3DSeries *self,
    QValue3DAxis *axis) {
  self->axisXChanged(axis);
}

//  void QScatter3DSeries::axisYChanged(QValue3DAxis *axis)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QScatter3DSeries12axisYChangedEP12QValue3DAxis(
    QScatter3DSeries *self,
    QValue3DAxis *axis) {
  self->axisYChanged(axis);
}

//  void QScatter3DSeries::axisZChanged(QValue3DAxis *axis)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QScatter3DSeries12axisZChangedEP12QValue3DAxis(
    QScatter3DSeries *self,
    QValue3DAxis *axis) {
  self->axisZChanged(axis);
}

//  a Python function taken by a CuteQScatter3DSeries, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QScatter3DSeries(
    QScatter3DSeries *self,
    const char *key,
    void *call) {
  return static_cast<CuteQScatter3DSeries *>(self)->take(key, call);
}

//  the method list moc wrote for QScatter3DSeries, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QScatter3DSeries() {
  return &QScatter3DSeries::staticMetaObject;
}

//  QList<QScatter3DSeries *>::QList()
extern "C" Q_DECL_EXPORT
QList<QScatter3DSeries *> *ritual_list_make_QScatter3DSeries_ptr() {
  return new QList<QScatter3DSeries *>();
}

//  void QList<QScatter3DSeries *>::append(const QScatter3DSeries * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QScatter3DSeries_ptr(
    QList<QScatter3DSeries *> *self,
    QScatter3DSeries *element) {
  self->append(element);
}

//  qsizetype QList<QScatter3DSeries *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QScatter3DSeries_ptr(
    const QList<QScatter3DSeries *> *self) {
  return self->size();
}

//  const QScatter3DSeries * &QList<QScatter3DSeries *>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QScatter3DSeries *ritual_list_at_QScatter3DSeries_ptr(
    const QList<QScatter3DSeries *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QScatter3DSeries *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QScatter3DSeries_ptr(QList<QScatter3DSeries *> *self) {
  delete self;
}

//  the QMetaType of QList<QScatter3DSeries *>, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QScatter3DSeries_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QScatter3DSeries *>>());
}

//  the QMetaSequence of QList<QScatter3DSeries *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QScatter3DSeries_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QScatter3DSeries *>>());
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_scatter3d))
