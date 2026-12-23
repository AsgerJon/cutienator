//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphs/qlogvalueaxis.h, Qt 6.12.0. Changes made here are lost, save the
//  look at some properties ('cuteChecked'), written by hand on 2026-12-23,
//  and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <QtGraphs/qgraphsglobal.h>
#if (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom)))
#include <QtGraphs/QtGraphs>
#include <QtGraphs/qlogvalueaxis.h>
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  Only a class built on QLogValueAxis may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQLogValueAxis : QLogValueAxis {
  using QLogValueAxis::event;
};

//  A QLogValueAxis that Python can take functions over in. Every QLogValueAxis
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQLogValueAxisCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
typedef int (*CuteQLogValueAxisCall1)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQLogValueAxisCall2)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQLogValueAxisCall3)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQLogValueAxisCall4)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQLogValueAxisCall5)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQLogValueAxisCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQLogValueAxisCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQLogValueAxis : public QLogValueAxis {
public:
  using QLogValueAxis::QLogValueAxis;
  void *taken[8] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZNK13QAbstractAxis4typeEv")) {
      taken[1] = call;
      return true;
    }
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

#if !defined(QT_NO_QOBJECT)
  //  bool QLogValueAxis::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQLogValueAxisCall0 cuteCall = reinterpret_cast<CuteQLogValueAxisCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QLogValueAxis::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  AxisType QLogValueAxis::type() const
  QAbstractAxis::AxisType type() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQLogValueAxisCall1 cuteCall = reinterpret_cast<CuteQLogValueAxisCall1>(taken[1]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAbstractAxis::AxisType>(cuteGiven);
    }
    return QLogValueAxis::type();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQLogValueAxisCall2 cuteCall = reinterpret_cast<CuteQLogValueAxisCall2>(taken[2]);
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
      CuteQLogValueAxisCall3 cuteCall = reinterpret_cast<CuteQLogValueAxisCall3>(taken[3]);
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
      CuteQLogValueAxisCall4 cuteCall = reinterpret_cast<CuteQLogValueAxisCall4>(taken[4]);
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
      CuteQLogValueAxisCall5 cuteCall = reinterpret_cast<CuteQLogValueAxisCall5>(taken[5]);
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
      CuteQLogValueAxisCall6 cuteCall = reinterpret_cast<CuteQLogValueAxisCall6>(taken[6]);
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
      CuteQLogValueAxisCall7 cuteCall = reinterpret_cast<CuteQLogValueAxisCall7>(taken[7]);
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
    return cuteClassMeta ? cuteClassMeta : QLogValueAxis::metaObject();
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
    return QLogValueAxis::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QLogValueAxis::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK13QLogValueAxis10metaObjectEv(
    const QLogValueAxis *self) {
  return self->metaObject();
}

//  void *QLogValueAxis::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN13QLogValueAxis11qt_metacastEPKc(
    QLogValueAxis *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QLogValueAxis::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN13QLogValueAxis11qt_metacallEN11QMetaObject4CallEiPPv(
    QLogValueAxis *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QLogValueAxis::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN13QLogValueAxis2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QLogValueAxis::tr(s, c, n));
}

//  QLogValueAxis::QLogValueAxis(QObject *parent)
extern "C" Q_DECL_EXPORT
QLogValueAxis *ritual_ZN13QLogValueAxisC1EP7QObject(QObject *parent) {
  return new CuteQLogValueAxis(parent);
}

//  QLogValueAxis::~QLogValueAxis()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QLogValueAxisD1Ev(QLogValueAxis *self) {
  delete self;
}

//  bool QLogValueAxis::event(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_ZN13QLogValueAxis5eventEP6QEvent(
    QLogValueAxis *self,
    QEvent *event) {
  return self->event(event);
}

//  AxisType QLogValueAxis::type() const
extern "C" Q_DECL_EXPORT
QAbstractAxis::AxisType ritual_ZNK13QLogValueAxis4typeEv(
    const QLogValueAxis *self) {
  return self->type();
}

//  void QLogValueAxis::setMin(qreal min)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QLogValueAxis6setMinEd(QLogValueAxis *self, qreal min) {
  self->setMin(min);
}

//  qreal QLogValueAxis::min() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK13QLogValueAxis3minEv(const QLogValueAxis *self) {
  return self->min();
}

//  void QLogValueAxis::setMax(qreal max)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QLogValueAxis6setMaxEd(QLogValueAxis *self, qreal max) {
  self->setMax(max);
}

//  qreal QLogValueAxis::max() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK13QLogValueAxis3maxEv(const QLogValueAxis *self) {
  return self->max();
}

//  void QLogValueAxis::setRange(qreal min, qreal max)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QLogValueAxis8setRangeEdd(
    QLogValueAxis *self,
    qreal min,
    qreal max) {
  self->setRange(min, max);
}

//  void QLogValueAxis::setBase(qreal base)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QLogValueAxis7setBaseEd(QLogValueAxis *self, qreal base) {
  self->setBase(base);
}

//  qreal QLogValueAxis::base() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK13QLogValueAxis4baseEv(const QLogValueAxis *self) {
  return self->base();
}

//  void QLogValueAxis::setSubTickCount(qsizetype count)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QLogValueAxis15setSubTickCountEx(
    QLogValueAxis *self,
    qsizetype count) {
  self->setSubTickCount(count);
}

//  qsizetype QLogValueAxis::subTickCount() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK13QLogValueAxis12subTickCountEv(
    const QLogValueAxis *self) {
  return self->subTickCount();
}

//  qsizetype QLogValueAxis::tickCount() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK13QLogValueAxis9tickCountEv(const QLogValueAxis *self) {
  return self->tickCount();
}

//  void QLogValueAxis::setLabelFormat(const QString &format)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QLogValueAxis14setLabelFormatERK7QString(
    QLogValueAxis *self,
    const QString *format) {
  self->setLabelFormat(*format);
}

//  QString QLogValueAxis::labelFormat() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK13QLogValueAxis11labelFormatEv(
    const QLogValueAxis *self) {
  return new QString(self->labelFormat());
}

//  void QLogValueAxis::setLabelPostFormat(const QString &format)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QLogValueAxis18setLabelPostFormatERK7QString(
    QLogValueAxis *self,
    const QString *format) {
  self->setLabelPostFormat(*format);
}

//  QString QLogValueAxis::labelPostFormat() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK13QLogValueAxis15labelPostFormatEv(
    const QLogValueAxis *self) {
  return new QString(self->labelPostFormat());
}

//  void QLogValueAxis::setLabelPrecision(int decimals)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QLogValueAxis17setLabelPrecisionEi(
    QLogValueAxis *self,
    int decimals) {
  self->setLabelPrecision(decimals);
}

//  int QLogValueAxis::labelPrecision() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13QLogValueAxis14labelPrecisionEv(const QLogValueAxis *self) {
  return self->labelPrecision();
}

//  void QLogValueAxis::setZoom(qreal zoom)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QLogValueAxis7setZoomEd(QLogValueAxis *self, qreal zoom) {
  self->setZoom(zoom);
}

//  qreal QLogValueAxis::zoom() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK13QLogValueAxis4zoomEv(const QLogValueAxis *self) {
  return self->zoom();
}

//  void QLogValueAxis::setPan(qreal pan)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QLogValueAxis6setPanEd(QLogValueAxis *self, qreal pan) {
  self->setPan(pan);
}

//  qreal QLogValueAxis::pan() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK13QLogValueAxis3panEv(const QLogValueAxis *self) {
  return self->pan();
}

//  qreal QLogValueAxis::visualMin() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK13QLogValueAxis9visualMinEv(const QLogValueAxis *self) {
  return self->visualMin();
}

//  qreal QLogValueAxis::visualMax() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK13QLogValueAxis9visualMaxEv(const QLogValueAxis *self) {
  return self->visualMax();
}

//  void QLogValueAxis::minChanged(qreal min)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QLogValueAxis10minChangedEd(QLogValueAxis *self, qreal min) {
  self->minChanged(min);
}

//  void QLogValueAxis::maxChanged(qreal max)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QLogValueAxis10maxChangedEd(QLogValueAxis *self, qreal max) {
  self->maxChanged(max);
}

//  void QLogValueAxis::baseChanged(qreal base)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QLogValueAxis11baseChangedEd(
    QLogValueAxis *self,
    qreal base) {
  self->baseChanged(base);
}

//  void QLogValueAxis::rangeChanged(qreal min, qreal max)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QLogValueAxis12rangeChangedEdd(
    QLogValueAxis *self,
    qreal min,
    qreal max) {
  self->rangeChanged(min, max);
}

//  void QLogValueAxis::subTickCountChanged(qsizetype subTickCount)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QLogValueAxis19subTickCountChangedEx(
    QLogValueAxis *self,
    qsizetype subTickCount) {
  self->subTickCountChanged(subTickCount);
}

//  void QLogValueAxis::labelFormatChanged(const QString &format)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QLogValueAxis18labelFormatChangedERK7QString(
    QLogValueAxis *self,
    const QString *format) {
  self->labelFormatChanged(*format);
}

//  void QLogValueAxis::labelPostFormatChanged(const QString &format)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QLogValueAxis22labelPostFormatChangedERK7QString(
    QLogValueAxis *self,
    const QString *format) {
  self->labelPostFormatChanged(*format);
}

//  void QLogValueAxis::labelPrecisionChanged(int precision)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QLogValueAxis21labelPrecisionChangedEi(
    QLogValueAxis *self,
    int precision) {
  self->labelPrecisionChanged(precision);
}

//  void QLogValueAxis::tickCountChanged(qsizetype tickCount)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QLogValueAxis16tickCountChangedEx(
    QLogValueAxis *self,
    qsizetype tickCount) {
  self->tickCountChanged(tickCount);
}

//  void QLogValueAxis::zoomChanged(qreal zoom)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QLogValueAxis11zoomChangedEd(
    QLogValueAxis *self,
    qreal zoom) {
  self->zoomChanged(zoom);
}

//  void QLogValueAxis::panChanged(qreal pan)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QLogValueAxis10panChangedEd(QLogValueAxis *self, qreal pan) {
  self->panChanged(pan);
}

//  void QLogValueAxis::visualMinChanged(qreal visualMin)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QLogValueAxis16visualMinChangedEd(
    QLogValueAxis *self,
    qreal visualMin) {
  self->visualMinChanged(visualMin);
}

//  void QLogValueAxis::visualMaxChanged(qreal visualMax)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QLogValueAxis16visualMaxChangedEd(
    QLogValueAxis *self,
    qreal visualMax) {
  self->visualMaxChanged(visualMax);
}

//  a Python function taken by a CuteQLogValueAxis, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QLogValueAxis(
    QLogValueAxis *self,
    const char *key,
    void *call) {
  return static_cast<CuteQLogValueAxis *>(self)->take(key, call);
}

//  the method list moc wrote for QLogValueAxis, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QLogValueAxis() {
  return &QLogValueAxis::staticMetaObject;
}

//  bool QLogValueAxis::event(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN13QLogValueAxis5eventEP6QEvent(
    QLogValueAxis *self,
    QEvent *event) {
  return static_cast<OwnQLogValueAxis *>(self)->OwnQLogValueAxis::event(
      event);
}

//  AxisType QLogValueAxis::type() const
extern "C" Q_DECL_EXPORT
QAbstractAxis::AxisType ritual_own_ZNK13QLogValueAxis4typeEv(
    const QLogValueAxis *self) {
  return self->QLogValueAxis::type();
}

#endif  // (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom)))
