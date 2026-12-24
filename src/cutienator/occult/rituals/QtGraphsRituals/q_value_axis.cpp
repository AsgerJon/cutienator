//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphs/qvalueaxis.h, Qt 6.12.0. Changes made here are lost, save the
//  look at some properties ('cuteChecked'), written by hand on 2026-12-23,
//  and where a function of cute_axis_anchor.cpp is asked, written by hand
//  on 2026-12-24, and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <QtGraphs/qgraphsglobal.h>
#if (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom)))
#include <QtGraphs/QtGraphs>
#include <QtGraphs/qvalueaxis.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  Of cute_axis_anchor.cpp.
void cuteLookAtAnchor(QValueAxis *axis);
void cuteSetPan(QValueAxis *axis, qreal pan);
void cuteSetZoom(QValueAxis *axis, qreal zoom);
void cuteSetTickInterval(QValueAxis *axis, qreal interval);
void cuteSetTickAnchor(QValueAxis *axis, qreal anchor);
qreal cuteOwnAnchor(const QValueAxis *axis);

//  A QValueAxis that Python can take functions over in. Every QValueAxis
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef int (*CuteQValueAxisCall0)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQValueAxisCall1)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQValueAxisCall2)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQValueAxisCall3)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQValueAxisCall4)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQValueAxisCall5)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQValueAxisCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQValueAxisCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQValueAxis : public QValueAxis {
public:
  using QValueAxis::QValueAxis;
  void *taken[8] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK13QAbstractAxis4typeEv")) {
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

  //  AxisType QValueAxis::type() const
  QAbstractAxis::AxisType type() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQValueAxisCall0 cuteCall = reinterpret_cast<CuteQValueAxisCall0>(taken[0]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAbstractAxis::AxisType>(cuteGiven);
    }
    return QValueAxis::type();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQValueAxisCall1 cuteCall = reinterpret_cast<CuteQValueAxisCall1>(taken[1]);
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
      CuteQValueAxisCall2 cuteCall = reinterpret_cast<CuteQValueAxisCall2>(taken[2]);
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
      CuteQValueAxisCall3 cuteCall = reinterpret_cast<CuteQValueAxisCall3>(taken[3]);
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
      CuteQValueAxisCall4 cuteCall = reinterpret_cast<CuteQValueAxisCall4>(taken[4]);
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
      CuteQValueAxisCall5 cuteCall = reinterpret_cast<CuteQValueAxisCall5>(taken[5]);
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
      CuteQValueAxisCall6 cuteCall = reinterpret_cast<CuteQValueAxisCall6>(taken[6]);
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
      CuteQValueAxisCall7 cuteCall = reinterpret_cast<CuteQValueAxisCall7>(taken[7]);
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
    return cuteClassMeta ? cuteClassMeta : QValueAxis::metaObject();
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
    return QValueAxis::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QValueAxis::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK10QValueAxis10metaObjectEv(
    const QValueAxis *self) {
  return self->metaObject();
}

//  void *QValueAxis::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN10QValueAxis11qt_metacastEPKc(
    QValueAxis *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QValueAxis::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN10QValueAxis11qt_metacallEN11QMetaObject4CallEiPPv(
    QValueAxis *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QValueAxis::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN10QValueAxis2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QValueAxis::tr(s, c, n));
}

//  QValueAxis::QValueAxis(QObject *parent)
extern "C" Q_DECL_EXPORT
QValueAxis *ritual_ZN10QValueAxisC1EP7QObject(QObject *parent) {
  QValueAxis *const made = new CuteQValueAxis(parent);
  cuteLookAtAnchor(made);
  return made;
}

//  QValueAxis::~QValueAxis()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QValueAxisD1Ev(QValueAxis *self) {
  delete self;
}

//  AxisType QValueAxis::type() const
extern "C" Q_DECL_EXPORT
QAbstractAxis::AxisType ritual_ZNK10QValueAxis4typeEv(
    const QValueAxis *self) {
  return self->type();
}

//  void QValueAxis::setMin(qreal min)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QValueAxis6setMinEd(QValueAxis *self, qreal min) {
  self->setMin(min);
  cuteLookAtAnchor(self);
}

//  qreal QValueAxis::min() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK10QValueAxis3minEv(const QValueAxis *self) {
  return self->min();
}

//  void QValueAxis::setMax(qreal max)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QValueAxis6setMaxEd(QValueAxis *self, qreal max) {
  self->setMax(max);
  cuteLookAtAnchor(self);
}

//  qreal QValueAxis::max() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK10QValueAxis3maxEv(const QValueAxis *self) {
  return self->max();
}

//  void QValueAxis::setRange(qreal min, qreal max)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QValueAxis8setRangeEdd(
    QValueAxis *self,
    qreal min,
    qreal max) {
  self->setRange(min, max);
  cuteLookAtAnchor(self);
}

//  void QValueAxis::setSubTickCount(qsizetype count)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QValueAxis15setSubTickCountEx(
    QValueAxis *self,
    qsizetype count) {
  self->setSubTickCount(count);
}

//  qsizetype QValueAxis::subTickCount() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK10QValueAxis12subTickCountEv(const QValueAxis *self) {
  return self->subTickCount();
}

//  void QValueAxis::setTickAnchor(qreal anchor)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QValueAxis13setTickAnchorEd(QValueAxis *self, qreal anchor) {
  cuteSetTickAnchor(self, anchor);
}

//  qreal QValueAxis::tickAnchor() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK10QValueAxis10tickAnchorEv(const QValueAxis *self) {
  return cuteOwnAnchor(self);
}

//  void QValueAxis::setTickInterval(qreal interval)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QValueAxis15setTickIntervalEd(
    QValueAxis *self,
    qreal interval) {
  cuteSetTickInterval(self, interval);
}

//  qreal QValueAxis::tickInterval() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK10QValueAxis12tickIntervalEv(const QValueAxis *self) {
  return self->tickInterval();
}

//  void QValueAxis::setLabelFormat(const QString &format)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QValueAxis14setLabelFormatERK7QString(
    QValueAxis *self,
    const QString *format) {
  self->setLabelFormat(*format);
}

//  QString QValueAxis::labelFormat() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK10QValueAxis11labelFormatEv(const QValueAxis *self) {
  return new QString(self->labelFormat());
}

//  void QValueAxis::setLabelPostFormat(const QString &format)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QValueAxis18setLabelPostFormatERK7QString(
    QValueAxis *self,
    const QString *format) {
  self->setLabelPostFormat(*format);
}

//  QString QValueAxis::labelPostFormat() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK10QValueAxis15labelPostFormatEv(const QValueAxis *self) {
  return new QString(self->labelPostFormat());
}

//  void QValueAxis::setLabelDecimals(int decimals)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QValueAxis16setLabelDecimalsEi(
    QValueAxis *self,
    int decimals) {
  self->setLabelDecimals(decimals);
}

//  int QValueAxis::labelDecimals() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10QValueAxis13labelDecimalsEv(const QValueAxis *self) {
  return self->labelDecimals();
}

//  void QValueAxis::setZoom(qreal zoom)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QValueAxis7setZoomEd(QValueAxis *self, qreal zoom) {
  cuteSetZoom(self, zoom);
}

//  qreal QValueAxis::zoom() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK10QValueAxis4zoomEv(const QValueAxis *self) {
  return self->zoom();
}

//  void QValueAxis::setPan(qreal pan)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QValueAxis6setPanEd(QValueAxis *self, qreal pan) {
  cuteSetPan(self, pan);
}

//  qreal QValueAxis::pan() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK10QValueAxis3panEv(const QValueAxis *self) {
  return self->pan();
}

//  qreal QValueAxis::visualMin() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK10QValueAxis9visualMinEv(const QValueAxis *self) {
  return self->visualMin();
}

//  qreal QValueAxis::visualMax() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK10QValueAxis9visualMaxEv(const QValueAxis *self) {
  return self->visualMax();
}

//  void QValueAxis::minChanged(qreal min)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QValueAxis10minChangedEd(QValueAxis *self, qreal min) {
  self->minChanged(min);
}

//  void QValueAxis::maxChanged(qreal max)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QValueAxis10maxChangedEd(QValueAxis *self, qreal max) {
  self->maxChanged(max);
}

//  void QValueAxis::rangeChanged(qreal min, qreal max)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QValueAxis12rangeChangedEdd(
    QValueAxis *self,
    qreal min,
    qreal max) {
  self->rangeChanged(min, max);
}

//  void QValueAxis::subTickCountChanged(qsizetype subTickCount)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QValueAxis19subTickCountChangedEx(
    QValueAxis *self,
    qsizetype subTickCount) {
  self->subTickCountChanged(subTickCount);
}

//  void QValueAxis::labelFormatChanged(const QString &format)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QValueAxis18labelFormatChangedERK7QString(
    QValueAxis *self,
    const QString *format) {
  self->labelFormatChanged(*format);
}

//  void QValueAxis::labelPostFormatChanged(const QString &format)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QValueAxis22labelPostFormatChangedERK7QString(
    QValueAxis *self,
    const QString *format) {
  self->labelPostFormatChanged(*format);
}

//  void QValueAxis::labelDecimalsChanged(int decimals)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QValueAxis20labelDecimalsChangedEi(
    QValueAxis *self,
    int decimals) {
  self->labelDecimalsChanged(decimals);
}

//  void QValueAxis::tickAnchorChanged(qreal tickAnchor)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QValueAxis17tickAnchorChangedEd(
    QValueAxis *self,
    qreal tickAnchor) {
  self->tickAnchorChanged(tickAnchor);
}

//  void QValueAxis::tickIntervalChanged(qreal tickInterval)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QValueAxis19tickIntervalChangedEd(
    QValueAxis *self,
    qreal tickInterval) {
  self->tickIntervalChanged(tickInterval);
}

//  void QValueAxis::zoomChanged(qreal zoom)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QValueAxis11zoomChangedEd(QValueAxis *self, qreal zoom) {
  self->zoomChanged(zoom);
}

//  void QValueAxis::panChanged(qreal pan)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QValueAxis10panChangedEd(QValueAxis *self, qreal pan) {
  self->panChanged(pan);
}

//  void QValueAxis::visualMinChanged(qreal newVisualMin)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QValueAxis16visualMinChangedEd(
    QValueAxis *self,
    qreal newVisualMin) {
  self->visualMinChanged(newVisualMin);
}

//  void QValueAxis::visualMaxChanged(qreal newVisualMax)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QValueAxis16visualMaxChangedEd(
    QValueAxis *self,
    qreal newVisualMax) {
  self->visualMaxChanged(newVisualMax);
}

//  a Python function taken by a CuteQValueAxis, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QValueAxis(QValueAxis *self, const char *key, void *call) {
  return static_cast<CuteQValueAxis *>(self)->take(key, call);
}

//  the method list moc wrote for QValueAxis, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QValueAxis() {
  return &QValueAxis::staticMetaObject;
}

//  AxisType QValueAxis::type() const
extern "C" Q_DECL_EXPORT
QAbstractAxis::AxisType ritual_own_ZNK10QValueAxis4typeEv(
    const QValueAxis *self) {
  return self->QValueAxis::type();
}

#endif  // (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom)))
