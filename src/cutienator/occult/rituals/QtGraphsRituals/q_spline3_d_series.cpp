//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphs/qspline3dseries.h, Qt 6.12.0. Changes made here are lost.
#include <QtGraphs/qgraphsglobal.h>
#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_scatter3d))
#include <QtGraphs/QtGraphs>
#include <QtGraphs/qspline3dseries.h>
#include <QtCore/qstring.h>
#include <QtGui/qcolor.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QSpline3DSeries that Python can take functions over in. Every QSpline3DSeries
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQSpline3DSeriesCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQSpline3DSeriesCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSpline3DSeriesCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSpline3DSeriesCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSpline3DSeriesCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSpline3DSeriesCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSpline3DSeriesCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQSpline3DSeries : public QSpline3DSeries {
public:
  using QSpline3DSeries::QSpline3DSeries;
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
      int handled = 0;
      CuteQSpline3DSeriesCall0 call = reinterpret_cast<CuteQSpline3DSeriesCall0>(taken[0]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteQSpline3DSeriesCall1 call = reinterpret_cast<CuteQSpline3DSeriesCall1>(taken[1]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQSpline3DSeriesCall2 call = reinterpret_cast<CuteQSpline3DSeriesCall2>(taken[2]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQSpline3DSeriesCall3 call = reinterpret_cast<CuteQSpline3DSeriesCall3>(taken[3]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQSpline3DSeriesCall4 call = reinterpret_cast<CuteQSpline3DSeriesCall4>(taken[4]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[5]) {
      int handled = 0;
      CuteQSpline3DSeriesCall5 call = reinterpret_cast<CuteQSpline3DSeriesCall5>(taken[5]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int handled = 0;
      CuteQSpline3DSeriesCall6 call = reinterpret_cast<CuteQSpline3DSeriesCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QSpline3DSeries::metaObject();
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
    return QSpline3DSeries::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QSpline3DSeries::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK15QSpline3DSeries10metaObjectEv(
    const QSpline3DSeries *self) {
  return self->metaObject();
}

//  void *QSpline3DSeries::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN15QSpline3DSeries11qt_metacastEPKc(
    QSpline3DSeries *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QSpline3DSeries::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN15QSpline3DSeries11qt_metacallEN11QMetaObject4CallEiPPv(
    QSpline3DSeries *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QSpline3DSeries::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN15QSpline3DSeries2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QSpline3DSeries::tr(s, c, n));
}

//  QSpline3DSeriesPrivate *QSpline3DSeries::d_func()
extern "C" Q_DECL_EXPORT
QSpline3DSeriesPrivate *ritual_ZN15QSpline3DSeries6d_funcEv(
    QSpline3DSeries *self) {
  return self->d_func();
}

//  const QSpline3DSeriesPrivate *QSpline3DSeries::d_func() const
extern "C" Q_DECL_EXPORT
const QSpline3DSeriesPrivate *ritual_ZNK15QSpline3DSeries6d_funcEv(
    const QSpline3DSeries *self) {
  return self->d_func();
}

//  void QSpline3DSeries::qt_qmlMarker_uncreatable()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSpline3DSeries24qt_qmlMarker_uncreatableEv(
    QSpline3DSeries *self) {
  self->qt_qmlMarker_uncreatable();
}

//  QSpline3DSeries::QSpline3DSeries(QObject *parent)
extern "C" Q_DECL_EXPORT
QSpline3DSeries *ritual_ZN15QSpline3DSeriesC1EP7QObject(QObject *parent) {
  return new CuteQSpline3DSeries(parent);
}

//  QSpline3DSeries::QSpline3DSeries(QScatterDataProxy *dataProxy, QObject
//      *parent)
extern "C" Q_DECL_EXPORT
QSpline3DSeries *ritual_ZN15QSpline3DSeriesC1EP17QScatterDataProxyP7QObject(
    QScatterDataProxy *dataProxy,
    QObject *parent) {
  return new CuteQSpline3DSeries(dataProxy, parent);
}

//  QSpline3DSeries::~QSpline3DSeries()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSpline3DSeriesD1Ev(QSpline3DSeries *self) {
  delete self;
}

//  void QSpline3DSeries::setSplineVisible(bool draw)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSpline3DSeries16setSplineVisibleEb(
    QSpline3DSeries *self,
    bool draw) {
  self->setSplineVisible(draw);
}

//  bool QSpline3DSeries::isSplineVisible() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QSpline3DSeries15isSplineVisibleEv(
    const QSpline3DSeries *self) {
  return self->isSplineVisible();
}

//  void QSpline3DSeries::setSplineTension(qreal tension)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSpline3DSeries16setSplineTensionEd(
    QSpline3DSeries *self,
    qreal tension) {
  self->setSplineTension(tension);
}

//  qreal QSpline3DSeries::splineTension() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK15QSpline3DSeries13splineTensionEv(
    const QSpline3DSeries *self) {
  return self->splineTension();
}

//  void QSpline3DSeries::setSplineKnotting(qreal knotting)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSpline3DSeries17setSplineKnottingEd(
    QSpline3DSeries *self,
    qreal knotting) {
  self->setSplineKnotting(knotting);
}

//  qreal QSpline3DSeries::splineKnotting() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK15QSpline3DSeries14splineKnottingEv(
    const QSpline3DSeries *self) {
  return self->splineKnotting();
}

//  void QSpline3DSeries::setSplineLooping(bool looping)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSpline3DSeries16setSplineLoopingEb(
    QSpline3DSeries *self,
    bool looping) {
  self->setSplineLooping(looping);
}

//  bool QSpline3DSeries::isSplineLooping() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QSpline3DSeries15isSplineLoopingEv(
    const QSpline3DSeries *self) {
  return self->isSplineLooping();
}

//  void QSpline3DSeries::setSplineColor(QColor color)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSpline3DSeries14setSplineColorE6QColor(
    QSpline3DSeries *self,
    const QColor *color) {
  self->setSplineColor(*color);
}

//  QColor QSpline3DSeries::splineColor() const
extern "C" Q_DECL_EXPORT
QColor *ritual_ZNK15QSpline3DSeries11splineColorEv(
    const QSpline3DSeries *self) {
  return new QColor(self->splineColor());
}

//  void QSpline3DSeries::setSplineResolution(int resolution)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSpline3DSeries19setSplineResolutionEi(
    QSpline3DSeries *self,
    int resolution) {
  self->setSplineResolution(resolution);
}

//  int QSpline3DSeries::splineResolution() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK15QSpline3DSeries16splineResolutionEv(
    const QSpline3DSeries *self) {
  return self->splineResolution();
}

//  void QSpline3DSeries::splineVisibilityChanged(bool visible)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSpline3DSeries23splineVisibilityChangedEb(
    QSpline3DSeries *self,
    bool visible) {
  self->splineVisibilityChanged(visible);
}

//  void QSpline3DSeries::splineTensionChanged(qreal tension)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSpline3DSeries20splineTensionChangedEd(
    QSpline3DSeries *self,
    qreal tension) {
  self->splineTensionChanged(tension);
}

//  void QSpline3DSeries::splineKnottingChanged(qreal knotting)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSpline3DSeries21splineKnottingChangedEd(
    QSpline3DSeries *self,
    qreal knotting) {
  self->splineKnottingChanged(knotting);
}

//  void QSpline3DSeries::splineLoopingChanged(bool looping)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSpline3DSeries20splineLoopingChangedEb(
    QSpline3DSeries *self,
    bool looping) {
  self->splineLoopingChanged(looping);
}

//  void QSpline3DSeries::splineColorChanged(QColor color)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSpline3DSeries18splineColorChangedE6QColor(
    QSpline3DSeries *self,
    const QColor *color) {
  self->splineColorChanged(*color);
}

//  void QSpline3DSeries::splineResolutionChanged(int resolution)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSpline3DSeries23splineResolutionChangedEi(
    QSpline3DSeries *self,
    int resolution) {
  self->splineResolutionChanged(resolution);
}

//  QSpline3DSeries::QSpline3DSeries(QSpline3DSeriesPrivate &d, QObject
//      *parent)
extern "C" Q_DECL_EXPORT
QSpline3DSeries *ritual_ZN15QSpline3DSeriesC1ER22QSpline3DSeriesPrivateP7QObject(
    QSpline3DSeriesPrivate *d,
    QObject *parent) {
  return new CuteQSpline3DSeries(*d, parent);
}

//  a Python function taken by a CuteQSpline3DSeries, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSpline3DSeries(
    QSpline3DSeries *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSpline3DSeries *>(self)->take(key, call);
}

//  the method list moc wrote for QSpline3DSeries, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QSpline3DSeries() {
  return &QSpline3DSeries::staticMetaObject;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_scatter3d))
