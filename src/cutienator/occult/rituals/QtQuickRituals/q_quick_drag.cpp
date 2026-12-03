//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickdrag_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQuick/qtquickglobal.h>
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#if QT_CONFIG(quick_draganddrop)
#if QT_CONFIG(quick_draganddrop)
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/6.12.0/QtQuick/private/qquickdrag_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QQuickDrag that Python can take functions over in. Every QQuickDrag
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickDragCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickDragCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickDragCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickDragCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickDragCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickDragCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickDragCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQuickDrag : public QQuickDrag {
public:
  using QQuickDrag::QQuickDrag;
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
      CuteQQuickDragCall0 call = reinterpret_cast<CuteQQuickDragCall0>(taken[0]);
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
      CuteQQuickDragCall1 call = reinterpret_cast<CuteQQuickDragCall1>(taken[1]);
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
      CuteQQuickDragCall2 call = reinterpret_cast<CuteQQuickDragCall2>(taken[2]);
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
      CuteQQuickDragCall3 call = reinterpret_cast<CuteQQuickDragCall3>(taken[3]);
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
      CuteQQuickDragCall4 call = reinterpret_cast<CuteQQuickDragCall4>(taken[4]);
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
      CuteQQuickDragCall5 call = reinterpret_cast<CuteQQuickDragCall5>(taken[5]);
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
      CuteQQuickDragCall6 call = reinterpret_cast<CuteQQuickDragCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QQuickDrag::metaObject();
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
    return QQuickDrag::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QQuickDrag::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK10QQuickDrag10metaObjectEv(
    const QQuickDrag *self) {
  return self->metaObject();
}

//  void *QQuickDrag::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN10QQuickDrag11qt_metacastEPKc(
    QQuickDrag *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickDrag::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN10QQuickDrag11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickDrag *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuickDrag::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN10QQuickDrag2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuickDrag::tr(s, c, n));
}

//  void QQuickDrag::qt_qmlMarker_uncreatable()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QQuickDrag24qt_qmlMarker_uncreatableEv(QQuickDrag *self) {
  self->qt_qmlMarker_uncreatable();
}

//  void QQuickDrag::qt_qmlMarker_attached()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QQuickDrag21qt_qmlMarker_attachedEv(QQuickDrag *self) {
  self->qt_qmlMarker_attached();
}

//  QQuickDrag::QQuickDrag(QObject *parent)
extern "C" Q_DECL_EXPORT
QQuickDrag *ritual_ZN10QQuickDragC1EP7QObject(QObject *parent) {
  return new CuteQQuickDrag(parent);
}

//  QQuickDrag::~QQuickDrag()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QQuickDragD1Ev(QQuickDrag *self) {
  delete self;
}

//  QQuickItem *QQuickDrag::target() const
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_ZNK10QQuickDrag6targetEv(const QQuickDrag *self) {
  return self->target();
}

//  void QQuickDrag::setTarget(QQuickItem *target)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QQuickDrag9setTargetEP10QQuickItem(
    QQuickDrag *self,
    QQuickItem *target) {
  self->setTarget(target);
}

//  void QQuickDrag::resetTarget()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QQuickDrag11resetTargetEv(QQuickDrag *self) {
  self->resetTarget();
}

//  Axis QQuickDrag::axis() const
extern "C" Q_DECL_EXPORT
QQuickDrag::Axis ritual_ZNK10QQuickDrag4axisEv(const QQuickDrag *self) {
  return self->axis();
}

//  void QQuickDrag::setAxis(Axis a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QQuickDrag7setAxisENS_4AxisE(
    QQuickDrag *self,
    QQuickDrag::Axis a0) {
  self->setAxis(a0);
}

//  qreal QQuickDrag::xmin() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK10QQuickDrag4xminEv(const QQuickDrag *self) {
  return self->xmin();
}

//  void QQuickDrag::setXmin(qreal a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QQuickDrag7setXminEd(QQuickDrag *self, qreal a0) {
  self->setXmin(a0);
}

//  qreal QQuickDrag::xmax() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK10QQuickDrag4xmaxEv(const QQuickDrag *self) {
  return self->xmax();
}

//  void QQuickDrag::setXmax(qreal a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QQuickDrag7setXmaxEd(QQuickDrag *self, qreal a0) {
  self->setXmax(a0);
}

//  qreal QQuickDrag::ymin() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK10QQuickDrag4yminEv(const QQuickDrag *self) {
  return self->ymin();
}

//  void QQuickDrag::setYmin(qreal a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QQuickDrag7setYminEd(QQuickDrag *self, qreal a0) {
  self->setYmin(a0);
}

//  qreal QQuickDrag::ymax() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK10QQuickDrag4ymaxEv(const QQuickDrag *self) {
  return self->ymax();
}

//  void QQuickDrag::setYmax(qreal a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QQuickDrag7setYmaxEd(QQuickDrag *self, qreal a0) {
  self->setYmax(a0);
}

//  bool QQuickDrag::smoothed() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QQuickDrag8smoothedEv(const QQuickDrag *self) {
  return self->smoothed();
}

//  void QQuickDrag::setSmoothed(bool smooth)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QQuickDrag11setSmoothedEb(QQuickDrag *self, bool smooth) {
  self->setSmoothed(smooth);
}

//  qreal QQuickDrag::threshold() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK10QQuickDrag9thresholdEv(const QQuickDrag *self) {
  return self->threshold();
}

//  void QQuickDrag::setThreshold(qreal a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QQuickDrag12setThresholdEd(QQuickDrag *self, qreal a0) {
  self->setThreshold(a0);
}

//  void QQuickDrag::resetThreshold()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QQuickDrag14resetThresholdEv(QQuickDrag *self) {
  self->resetThreshold();
}

//  bool QQuickDrag::active() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QQuickDrag6activeEv(const QQuickDrag *self) {
  return self->active();
}

//  void QQuickDrag::setActive(bool a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QQuickDrag9setActiveEb(QQuickDrag *self, bool a0) {
  self->setActive(a0);
}

//  bool QQuickDrag::filterChildren() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QQuickDrag14filterChildrenEv(const QQuickDrag *self) {
  return self->filterChildren();
}

//  void QQuickDrag::setFilterChildren(bool a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QQuickDrag17setFilterChildrenEb(QQuickDrag *self, bool a0) {
  self->setFilterChildren(a0);
}

//  QQuickDragAttached *QQuickDrag::qmlAttachedProperties(QObject *obj)
extern "C" Q_DECL_EXPORT
QQuickDragAttached *ritual_ZN10QQuickDrag21qmlAttachedPropertiesEP7QObject(
    QObject *obj) {
  return QQuickDrag::qmlAttachedProperties(obj);
}

//  void QQuickDrag::targetChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QQuickDrag13targetChangedEv(QQuickDrag *self) {
  self->targetChanged();
}

//  void QQuickDrag::axisChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QQuickDrag11axisChangedEv(QQuickDrag *self) {
  self->axisChanged();
}

//  void QQuickDrag::minimumXChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QQuickDrag15minimumXChangedEv(QQuickDrag *self) {
  self->minimumXChanged();
}

//  void QQuickDrag::maximumXChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QQuickDrag15maximumXChangedEv(QQuickDrag *self) {
  self->maximumXChanged();
}

//  void QQuickDrag::minimumYChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QQuickDrag15minimumYChangedEv(QQuickDrag *self) {
  self->minimumYChanged();
}

//  void QQuickDrag::maximumYChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QQuickDrag15maximumYChangedEv(QQuickDrag *self) {
  self->maximumYChanged();
}

//  void QQuickDrag::activeChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QQuickDrag13activeChangedEv(QQuickDrag *self) {
  self->activeChanged();
}

//  void QQuickDrag::filterChildrenChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QQuickDrag21filterChildrenChangedEv(QQuickDrag *self) {
  self->filterChildrenChanged();
}

//  void QQuickDrag::smoothedChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QQuickDrag15smoothedChangedEv(QQuickDrag *self) {
  self->smoothedChanged();
}

//  void QQuickDrag::thresholdChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QQuickDrag16thresholdChangedEv(QQuickDrag *self) {
  self->thresholdChanged();
}

//  a Python function taken by a CuteQQuickDrag, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickDrag(QQuickDrag *self, const char *key, void *call) {
  return static_cast<CuteQQuickDrag *>(self)->take(key, call);
}

//  the method list moc wrote for QQuickDrag, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQuickDrag() {
  return &QQuickDrag::staticMetaObject;
}

#endif  // QT_CONFIG(quick_draganddrop)
#endif  // QT_CONFIG(quick_draganddrop)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(quick_draganddrop)
#if QT_CONFIG(quick_draganddrop)

//  reads the data member QQuickItem * QQuickDrag::_target
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_get_10QQuickDrag7_target(QQuickDrag *self) {
  return self->_target;
}

//  writes the data member QQuickItem * QQuickDrag::_target
extern "C" Q_DECL_EXPORT
void ritual_set_10QQuickDrag7_target(QQuickDrag *self, QQuickItem *value) {
  self->_target = value;
}

//  reads the data member Axis QQuickDrag::_axis
extern "C" Q_DECL_EXPORT
QQuickDrag::Axis ritual_get_10QQuickDrag5_axis(QQuickDrag *self) {
  return self->_axis;
}

//  writes the data member Axis QQuickDrag::_axis
extern "C" Q_DECL_EXPORT
void ritual_set_10QQuickDrag5_axis(
    QQuickDrag *self,
    QQuickDrag::Axis value) {
  self->_axis = value;
}

//  reads the data member qreal QQuickDrag::_xmin
extern "C" Q_DECL_EXPORT
qreal ritual_get_10QQuickDrag5_xmin(QQuickDrag *self) {
  return self->_xmin;
}

//  writes the data member qreal QQuickDrag::_xmin
extern "C" Q_DECL_EXPORT
void ritual_set_10QQuickDrag5_xmin(QQuickDrag *self, qreal value) {
  self->_xmin = value;
}

//  reads the data member qreal QQuickDrag::_xmax
extern "C" Q_DECL_EXPORT
qreal ritual_get_10QQuickDrag5_xmax(QQuickDrag *self) {
  return self->_xmax;
}

//  writes the data member qreal QQuickDrag::_xmax
extern "C" Q_DECL_EXPORT
void ritual_set_10QQuickDrag5_xmax(QQuickDrag *self, qreal value) {
  self->_xmax = value;
}

//  reads the data member qreal QQuickDrag::_ymin
extern "C" Q_DECL_EXPORT
qreal ritual_get_10QQuickDrag5_ymin(QQuickDrag *self) {
  return self->_ymin;
}

//  writes the data member qreal QQuickDrag::_ymin
extern "C" Q_DECL_EXPORT
void ritual_set_10QQuickDrag5_ymin(QQuickDrag *self, qreal value) {
  self->_ymin = value;
}

//  reads the data member qreal QQuickDrag::_ymax
extern "C" Q_DECL_EXPORT
qreal ritual_get_10QQuickDrag5_ymax(QQuickDrag *self) {
  return self->_ymax;
}

//  writes the data member qreal QQuickDrag::_ymax
extern "C" Q_DECL_EXPORT
void ritual_set_10QQuickDrag5_ymax(QQuickDrag *self, qreal value) {
  self->_ymax = value;
}

//  reads the data member bool QQuickDrag::_active
extern "C" Q_DECL_EXPORT
bool ritual_get_10QQuickDrag7_active(QQuickDrag *self) {
  return self->_active;
}

//  writes the data member bool QQuickDrag::_active
extern "C" Q_DECL_EXPORT
void ritual_set_10QQuickDrag7_active(QQuickDrag *self, bool value) {
  self->_active = value;
}

//  reads the data member bool QQuickDrag::_filterChildren
extern "C" Q_DECL_EXPORT
bool ritual_get_10QQuickDrag15_filterChildren(QQuickDrag *self) {
  return self->_filterChildren;
}

//  writes the data member bool QQuickDrag::_filterChildren
extern "C" Q_DECL_EXPORT
void ritual_set_10QQuickDrag15_filterChildren(QQuickDrag *self, bool value) {
  self->_filterChildren = value;
}

//  reads the data member bool QQuickDrag::_smoothed
extern "C" Q_DECL_EXPORT
bool ritual_get_10QQuickDrag9_smoothed(QQuickDrag *self) {
  return self->_smoothed;
}

//  writes the data member bool QQuickDrag::_smoothed
extern "C" Q_DECL_EXPORT
void ritual_set_10QQuickDrag9_smoothed(QQuickDrag *self, bool value) {
  self->_smoothed = value;
}

//  reads the data member qreal QQuickDrag::_threshold
extern "C" Q_DECL_EXPORT
qreal ritual_get_10QQuickDrag10_threshold(QQuickDrag *self) {
  return self->_threshold;
}

//  writes the data member qreal QQuickDrag::_threshold
extern "C" Q_DECL_EXPORT
void ritual_set_10QQuickDrag10_threshold(QQuickDrag *self, qreal value) {
  self->_threshold = value;
}

#endif  // QT_CONFIG(quick_draganddrop)
#endif  // QT_CONFIG(quick_draganddrop)
