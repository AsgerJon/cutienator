//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphsWidgets/q3dsurfacewidgetitem.h, Qt 6.12.0. Changes made here are
//  lost, save 'ritual_cute_surface_slice_is_there' with 'CuteSurfaceLook' at
//  the end, written by hand on 2026-12-23, and the look at some properties
//  ('cuteChecked'), written by hand on 2026-12-23, and
//  'cuteBeforeRemovalOnce', 'cuteOutFirst', 'cuteHeard', 'addSeries',
//  'removeSeries', 'axisX', 'axisY', 'axisZ', 'addAxis', 'axes', 'setAxisX',
//  'setAxisY', 'setAxisZ', written by hand on 2026-12-24, and kept by hand;
//  see bin/dev_tooling/by_hand.txt.
#include <QtGraphs/qgraphsglobal.h>
#include <QtGraphsWidgets/qgraphswidgetsglobal.h>
#if QT_CONFIG(graphs_3d_surface3d)
#include <QtGraphsWidgets/q3dsurfacewidgetitem.h>
#include <QtCore/qstring.h>
#include <QtGraphs/QtGraphs>
#include <QtGraphs/qsurface3dseries.h>
#include <QtGraphs/qvalue3daxis.h>
#include <QtGui/qimage.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>
#include <QtCore/private/qobject_p.h>
#include <QtGraphs/private/qquickgraphssurface_p.h>
#include <QtGraphsWidgets/private/q3dgraphswidgetitem_p.h>

//  Only a class built on Q3DSurfaceWidgetItem may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQ3DSurfaceWidgetItem : Q3DSurfaceWidgetItem {
  using Q3DSurfaceWidgetItem::event;
};

//  A Q3DSurfaceWidgetItem that Python can take functions over in. Every Q3DSurfaceWidgetItem
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQ3DSurfaceWidgetItemCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQ3DSurfaceWidgetItemCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQ3DSurfaceWidgetItemCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQ3DSurfaceWidgetItemCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQ3DSurfaceWidgetItemCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQ3DSurfaceWidgetItemCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQ3DSurfaceWidgetItemCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQ3DSurfaceWidgetItem : public Q3DSurfaceWidgetItem {
public:
  using Q3DSurfaceWidgetItem::Q3DSurfaceWidgetItem;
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
  //  bool Q3DSurfaceWidgetItem::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQ3DSurfaceWidgetItemCall0 cuteCall = reinterpret_cast<CuteQ3DSurfaceWidgetItemCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return Q3DSurfaceWidgetItem::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool Q3DGraphsWidgetItem::eventFilter(QObject *obj, QEvent *event)
  bool eventFilter(QObject *obj, QEvent *event) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQ3DSurfaceWidgetItemCall1 cuteCall = reinterpret_cast<CuteQ3DSurfaceWidgetItemCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, obj, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return Q3DGraphsWidgetItem::eventFilter(obj, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQ3DSurfaceWidgetItemCall2 cuteCall = reinterpret_cast<CuteQ3DSurfaceWidgetItemCall2>(taken[2]);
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
      CuteQ3DSurfaceWidgetItemCall3 cuteCall = reinterpret_cast<CuteQ3DSurfaceWidgetItemCall3>(taken[3]);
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
      CuteQ3DSurfaceWidgetItemCall4 cuteCall = reinterpret_cast<CuteQ3DSurfaceWidgetItemCall4>(taken[4]);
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
      CuteQ3DSurfaceWidgetItemCall5 cuteCall = reinterpret_cast<CuteQ3DSurfaceWidgetItemCall5>(taken[5]);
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
      CuteQ3DSurfaceWidgetItemCall6 cuteCall = reinterpret_cast<CuteQ3DSurfaceWidgetItemCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : Q3DSurfaceWidgetItem::metaObject();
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
    return Q3DSurfaceWidgetItem::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *Q3DSurfaceWidgetItem::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK20Q3DSurfaceWidgetItem10metaObjectEv(
    const Q3DSurfaceWidgetItem *self) {
  return self->metaObject();
}

//  void *Q3DSurfaceWidgetItem::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN20Q3DSurfaceWidgetItem11qt_metacastEPKc(
    Q3DSurfaceWidgetItem *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int Q3DSurfaceWidgetItem::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN20Q3DSurfaceWidgetItem11qt_metacallEN11QMetaObject4CallEiPPv(
    Q3DSurfaceWidgetItem *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString Q3DSurfaceWidgetItem::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN20Q3DSurfaceWidgetItem2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(Q3DSurfaceWidgetItem::tr(s, c, n));
}

//  Q3DSurfaceWidgetItem::Q3DSurfaceWidgetItem(QObject *parent)
extern "C" Q_DECL_EXPORT
Q3DSurfaceWidgetItem *ritual_ZN20Q3DSurfaceWidgetItemC1EP7QObject(
    QObject *parent) {
  return new CuteQ3DSurfaceWidgetItem(parent);
}

//  Q3DSurfaceWidgetItem::~Q3DSurfaceWidgetItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN20Q3DSurfaceWidgetItemD1Ev(Q3DSurfaceWidgetItem *self) {
  delete self;
}

//  By hand on 2026-12-24 (the ledger's P272): a series or an axis is taken
//  out of the graph before it goes, be it one the program made or one of the
//  graph's own, which makes another in its place then; see
//  cute_before_removal.cpp.
#include <functional>
void cuteBeforeRemovalOnce(
    QObject *object, QObject *user, std::function<bool()> call);

static void cuteOutFirst(
    Q3DSurfaceWidgetItem *self, QSurface3DSeries *series) {
  cuteBeforeRemovalOnce(series, self, [self, series] {
    self->removeSeries(series);
    return false;
  });
}

static void cuteOutFirst(Q3DSurfaceWidgetItem *self, QValue3DAxis *axis) {
  cuteBeforeRemovalOnce(axis, self, [self, axis] {
    self->releaseAxis(axis);
    return false;
  });
}

template <typename T>
static T *cuteHeard(const Q3DSurfaceWidgetItem *self, T *thing) {
  cuteOutFirst(const_cast<Q3DSurfaceWidgetItem *>(self), thing);
  return thing;
}

template <typename T>
static QList<T *> *cuteHeard(
    const Q3DSurfaceWidgetItem *self, const QList<T *> &things) {
  for (T *thing : things)
    cuteOutFirst(const_cast<Q3DSurfaceWidgetItem *>(self), thing);
  return new QList<T *>(things);
}

//  void Q3DSurfaceWidgetItem::addSeries(QSurface3DSeries *series)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Q3DSurfaceWidgetItem9addSeriesEP16QSurface3DSeries(
    Q3DSurfaceWidgetItem *self,
    QSurface3DSeries *series) {
  self->addSeries(series);
  cuteOutFirst(self, series);
}

//  void Q3DSurfaceWidgetItem::removeSeries(QSurface3DSeries *series)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Q3DSurfaceWidgetItem12removeSeriesEP16QSurface3DSeries(
    Q3DSurfaceWidgetItem *self,
    QSurface3DSeries *series) {
  //  By hand on 2026-12-24 (the ledger's P272): Qt makes what it is given a
  //  child of this graph, be it in it or not, and it goes with that. One
  //  that was taken out is the program's own again.
  if (!series || !self->seriesList().contains(series))
    return;
  self->removeSeries(series);
  series->setParent(nullptr);
}

//  QList<QSurface3DSeries *> Q3DSurfaceWidgetItem::seriesList() const
extern "C" Q_DECL_EXPORT
QList<QSurface3DSeries *> *ritual_ZNK20Q3DSurfaceWidgetItem10seriesListEv(
    const Q3DSurfaceWidgetItem *self) {
  return new QList<QSurface3DSeries *>(self->seriesList());
}

//  QValue3DAxis *Q3DSurfaceWidgetItem::axisX() const
extern "C" Q_DECL_EXPORT
QValue3DAxis *ritual_ZNK20Q3DSurfaceWidgetItem5axisXEv(
    const Q3DSurfaceWidgetItem *self) {
  return cuteHeard(self, self->axisX());
}

//  QValue3DAxis *Q3DSurfaceWidgetItem::axisY() const
extern "C" Q_DECL_EXPORT
QValue3DAxis *ritual_ZNK20Q3DSurfaceWidgetItem5axisYEv(
    const Q3DSurfaceWidgetItem *self) {
  return cuteHeard(self, self->axisY());
}

//  QValue3DAxis *Q3DSurfaceWidgetItem::axisZ() const
extern "C" Q_DECL_EXPORT
QValue3DAxis *ritual_ZNK20Q3DSurfaceWidgetItem5axisZEv(
    const Q3DSurfaceWidgetItem *self) {
  return cuteHeard(self, self->axisZ());
}

//  void Q3DSurfaceWidgetItem::addAxis(QValue3DAxis *axis)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Q3DSurfaceWidgetItem7addAxisEP12QValue3DAxis(
    Q3DSurfaceWidgetItem *self,
    QValue3DAxis *axis) {
  self->addAxis(axis);
  cuteOutFirst(self, axis);
}

//  void Q3DSurfaceWidgetItem::releaseAxis(QValue3DAxis *axis)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Q3DSurfaceWidgetItem11releaseAxisEP12QValue3DAxis(
    Q3DSurfaceWidgetItem *self,
    QValue3DAxis *axis) {
  self->releaseAxis(axis);
}

//  QList<QValue3DAxis *> Q3DSurfaceWidgetItem::axes() const
extern "C" Q_DECL_EXPORT
QList<QValue3DAxis *> *ritual_ZNK20Q3DSurfaceWidgetItem4axesEv(
    const Q3DSurfaceWidgetItem *self) {
  return cuteHeard(self, self->axes());
}

//  QSurface3DSeries *Q3DSurfaceWidgetItem::selectedSeries() const
extern "C" Q_DECL_EXPORT
QSurface3DSeries *ritual_ZNK20Q3DSurfaceWidgetItem14selectedSeriesEv(
    const Q3DSurfaceWidgetItem *self) {
  return self->selectedSeries();
}

//  bool Q3DSurfaceWidgetItem::flipHorizontalGrid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK20Q3DSurfaceWidgetItem18flipHorizontalGridEv(
    const Q3DSurfaceWidgetItem *self) {
  return self->flipHorizontalGrid();
}

//  void Q3DSurfaceWidgetItem::renderSliceToImage(int index, int
//      requestedIndex, QtGraphs3D::SliceCaptureType sliceType)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Q3DSurfaceWidgetItem18renderSliceToImageEiiN10QtGraphs3D16SliceCaptureTypeE(
    Q3DSurfaceWidgetItem *self,
    int index,
    int requestedIndex,
    QtGraphs3D::SliceCaptureType sliceType) {
  self->renderSliceToImage(index, requestedIndex, sliceType);
}

//  void Q3DSurfaceWidgetItem::setAxisX(QValue3DAxis *axis)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Q3DSurfaceWidgetItem8setAxisXEP12QValue3DAxis(
    Q3DSurfaceWidgetItem *self,
    QValue3DAxis *axis) {
  self->setAxisX(axis);
  cuteOutFirst(self, axis);
}

//  void Q3DSurfaceWidgetItem::setAxisY(QValue3DAxis *axis)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Q3DSurfaceWidgetItem8setAxisYEP12QValue3DAxis(
    Q3DSurfaceWidgetItem *self,
    QValue3DAxis *axis) {
  self->setAxisY(axis);
  cuteOutFirst(self, axis);
}

//  void Q3DSurfaceWidgetItem::setAxisZ(QValue3DAxis *axis)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Q3DSurfaceWidgetItem8setAxisZEP12QValue3DAxis(
    Q3DSurfaceWidgetItem *self,
    QValue3DAxis *axis) {
  self->setAxisZ(axis);
  cuteOutFirst(self, axis);
}

//  void Q3DSurfaceWidgetItem::setFlipHorizontalGrid(bool flip)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Q3DSurfaceWidgetItem21setFlipHorizontalGridEb(
    Q3DSurfaceWidgetItem *self,
    bool flip) {
  self->setFlipHorizontalGrid(flip);
}

//  bool Q3DSurfaceWidgetItem::event(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_ZN20Q3DSurfaceWidgetItem5eventEP6QEvent(
    Q3DSurfaceWidgetItem *self,
    QEvent *event) {
  return self->event(event);
}

//  void Q3DSurfaceWidgetItem::axisXChanged(QValue3DAxis *axis)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Q3DSurfaceWidgetItem12axisXChangedEP12QValue3DAxis(
    Q3DSurfaceWidgetItem *self,
    QValue3DAxis *axis) {
  self->axisXChanged(axis);
}

//  void Q3DSurfaceWidgetItem::axisYChanged(QValue3DAxis *axis)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Q3DSurfaceWidgetItem12axisYChangedEP12QValue3DAxis(
    Q3DSurfaceWidgetItem *self,
    QValue3DAxis *axis) {
  self->axisYChanged(axis);
}

//  void Q3DSurfaceWidgetItem::axisZChanged(QValue3DAxis *axis)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Q3DSurfaceWidgetItem12axisZChangedEP12QValue3DAxis(
    Q3DSurfaceWidgetItem *self,
    QValue3DAxis *axis) {
  self->axisZChanged(axis);
}

//  void Q3DSurfaceWidgetItem::selectedSeriesChanged(QSurface3DSeries
//      *series)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Q3DSurfaceWidgetItem21selectedSeriesChangedEP16QSurface3DSeries(
    Q3DSurfaceWidgetItem *self,
    QSurface3DSeries *series) {
  self->selectedSeriesChanged(series);
}

//  void Q3DSurfaceWidgetItem::flipHorizontalGridChanged(bool flip)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Q3DSurfaceWidgetItem25flipHorizontalGridChangedEb(
    Q3DSurfaceWidgetItem *self,
    bool flip) {
  self->flipHorizontalGridChanged(flip);
}

//  void Q3DSurfaceWidgetItem::sliceImageChanged(const QImage &image)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Q3DSurfaceWidgetItem17sliceImageChangedERK6QImage(
    Q3DSurfaceWidgetItem *self,
    const QImage *image) {
  self->sliceImageChanged(*image);
}

//  a Python function taken by a CuteQ3DSurfaceWidgetItem, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Q3DSurfaceWidgetItem(
    Q3DSurfaceWidgetItem *self,
    const char *key,
    void *call) {
  return static_cast<CuteQ3DSurfaceWidgetItem *>(self)->take(key, call);
}

//  the method list moc wrote for Q3DSurfaceWidgetItem, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_Q3DSurfaceWidgetItem() {
  return &Q3DSurfaceWidgetItem::staticMetaObject;
}

//  bool Q3DSurfaceWidgetItem::event(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN20Q3DSurfaceWidgetItem5eventEP6QEvent(
    Q3DSurfaceWidgetItem *self,
    QEvent *event) {
  return static_cast<OwnQ3DSurfaceWidgetItem *>(self)->OwnQ3DSurfaceWidgetItem::event(
      event);
}

//  Whether the graph has drawn what 'renderSliceToImage' takes a slice of
//  (P247). Qt reads the rows of each series as many and as long as it drew
//  them last, and the first of a series that has none. The template gives
//  what is private in the graph: C++ asks for no access where one is made
//  so.
namespace {
bool cuteHasSlice(QQuickGraphsSurface *graph, int index, int asked,
                  QtGraphs3D::SliceCaptureType type);

template <auto Models>
struct CuteSurfaceLook {
  friend bool cuteHasSlice(QQuickGraphsSurface *graph, int index, int asked,
                           QtGraphs3D::SliceCaptureType type) {
    using Type = QtGraphs3D::SliceCaptureType;
    int place = 0;
    for (const auto *model : graph->*Models) {
      if (index > 0 && place++ != index)
        continue;
      const QSurfaceDataArray &array = model->series->dataArray();
      if (array.isEmpty() || array.first().isEmpty()
          || array.last().isEmpty())
        return false;
      if (asked < 0 || asked >= array.size() - 1
          || asked >= array.first().size() - 1)
        return true;
      const QRect drawn = model->sampleSpace;
      if (type == Type::RowImage
          && (drawn.left() < 0 || drawn.right() >= array.at(asked).size()))
        return false;
      if (type != Type::ColumnImage)
        continue;
      if (drawn.top() < 0 || drawn.bottom() >= array.size())
        return false;
      for (int row = drawn.top(); row <= drawn.bottom(); ++row) {
        if (asked >= array.at(row).size())
          return false;
      }
    }
    return true;
  }
};

template struct CuteSurfaceLook<&QQuickGraphsSurface::m_model>;
}  // namespace

extern "C" Q_DECL_EXPORT
bool ritual_cute_surface_slice_is_there(
    Q3DSurfaceWidgetItem *self,
    int index,
    int requestedIndex,
    int sliceType) {
  auto *const graph = static_cast<QQuickGraphsSurface *>(
      static_cast<Q3DGraphsWidgetItemPrivate *>(
          QObjectPrivate::get(self))->m_graphsItem.get());
  return !graph || cuteHasSlice(
      graph, index, requestedIndex,
      static_cast<QtGraphs3D::SliceCaptureType>(sliceType));
}

#endif  // QT_CONFIG(graphs_3d_surface3d)
