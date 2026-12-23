//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphs/qdatetimeaxis.h, Qt 6.12.0. Changes made here are lost, save the
//  look at some properties ('cuteChecked'), written by hand on 2026-12-23,
//  and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <QtGraphs/qgraphsglobal.h>
#if (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom)))
#include <QtGraphs/QtGraphs>
#include <QtGraphs/qdatetimeaxis.h>
#include <QtCore/qstring.h>
#include <QtCore/qdatetime.h>
#include <QtCore/qtimezone.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QDateTimeAxis that Python can take functions over in. Every QDateTimeAxis
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef int (*CuteQDateTimeAxisCall0)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQDateTimeAxisCall1)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQDateTimeAxisCall2)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDateTimeAxisCall3)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDateTimeAxisCall4)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDateTimeAxisCall5)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDateTimeAxisCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDateTimeAxisCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQDateTimeAxis : public QDateTimeAxis {
public:
  using QDateTimeAxis::QDateTimeAxis;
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

  //  AxisType QDateTimeAxis::type() const
  QAbstractAxis::AxisType type() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQDateTimeAxisCall0 cuteCall = reinterpret_cast<CuteQDateTimeAxisCall0>(taken[0]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAbstractAxis::AxisType>(cuteGiven);
    }
    return QDateTimeAxis::type();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQDateTimeAxisCall1 cuteCall = reinterpret_cast<CuteQDateTimeAxisCall1>(taken[1]);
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
      CuteQDateTimeAxisCall2 cuteCall = reinterpret_cast<CuteQDateTimeAxisCall2>(taken[2]);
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
      CuteQDateTimeAxisCall3 cuteCall = reinterpret_cast<CuteQDateTimeAxisCall3>(taken[3]);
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
      CuteQDateTimeAxisCall4 cuteCall = reinterpret_cast<CuteQDateTimeAxisCall4>(taken[4]);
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
      CuteQDateTimeAxisCall5 cuteCall = reinterpret_cast<CuteQDateTimeAxisCall5>(taken[5]);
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
      CuteQDateTimeAxisCall6 cuteCall = reinterpret_cast<CuteQDateTimeAxisCall6>(taken[6]);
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
      CuteQDateTimeAxisCall7 cuteCall = reinterpret_cast<CuteQDateTimeAxisCall7>(taken[7]);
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
    return cuteClassMeta ? cuteClassMeta : QDateTimeAxis::metaObject();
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
    return QDateTimeAxis::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QDateTimeAxis::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK13QDateTimeAxis10metaObjectEv(
    const QDateTimeAxis *self) {
  return self->metaObject();
}

//  void *QDateTimeAxis::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN13QDateTimeAxis11qt_metacastEPKc(
    QDateTimeAxis *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QDateTimeAxis::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN13QDateTimeAxis11qt_metacallEN11QMetaObject4CallEiPPv(
    QDateTimeAxis *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QDateTimeAxis::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN13QDateTimeAxis2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QDateTimeAxis::tr(s, c, n));
}

//  QDateTimeAxis::QDateTimeAxis(QObject *parent)
extern "C" Q_DECL_EXPORT
QDateTimeAxis *ritual_ZN13QDateTimeAxisC1EP7QObject(QObject *parent) {
  return new CuteQDateTimeAxis(parent);
}

//  QDateTimeAxis::~QDateTimeAxis()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDateTimeAxisD1Ev(QDateTimeAxis *self) {
  delete self;
}

//  AxisType QDateTimeAxis::type() const
extern "C" Q_DECL_EXPORT
QAbstractAxis::AxisType ritual_ZNK13QDateTimeAxis4typeEv(
    const QDateTimeAxis *self) {
  return self->type();
}

//  void QDateTimeAxis::setMin(const QDateTime &min)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDateTimeAxis6setMinERK9QDateTime(
    QDateTimeAxis *self,
    const QDateTime *min) {
  self->setMin(*min);
}

//  QDateTime QDateTimeAxis::min() const
extern "C" Q_DECL_EXPORT
QDateTime *ritual_ZNK13QDateTimeAxis3minEv(const QDateTimeAxis *self) {
  return new QDateTime(self->min());
}

//  void QDateTimeAxis::setMax(const QDateTime &max)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDateTimeAxis6setMaxERK9QDateTime(
    QDateTimeAxis *self,
    const QDateTime *max) {
  self->setMax(*max);
}

//  QDateTime QDateTimeAxis::max() const
extern "C" Q_DECL_EXPORT
QDateTime *ritual_ZNK13QDateTimeAxis3maxEv(const QDateTimeAxis *self) {
  return new QDateTime(self->max());
}

//  void QDateTimeAxis::setLabelFormat(const QString &format)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDateTimeAxis14setLabelFormatERK7QString(
    QDateTimeAxis *self,
    const QString *format) {
  self->setLabelFormat(*format);
}

//  QString QDateTimeAxis::labelFormat() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK13QDateTimeAxis11labelFormatEv(
    const QDateTimeAxis *self) {
  return new QString(self->labelFormat());
}

#if QT_REMOVAL_QT7_DEPRECATED_SINCE(6, 15)
//  qreal QDateTimeAxis::tickInterval() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK13QDateTimeAxis12tickIntervalEv(const QDateTimeAxis *self) {
  return self->tickInterval();
}
#endif  // QT_REMOVAL_QT7_DEPRECATED_SINCE(6, 15)

#if QT_REMOVAL_QT7_DEPRECATED_SINCE(6, 15)
//  void QDateTimeAxis::setTickInterval(qreal newTickInterval)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDateTimeAxis15setTickIntervalEd(
    QDateTimeAxis *self,
    qreal newTickInterval) {
  self->setTickInterval(newTickInterval);
}
#endif  // QT_REMOVAL_QT7_DEPRECATED_SINCE(6, 15)

//  int QDateTimeAxis::subTickCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13QDateTimeAxis12subTickCountEv(const QDateTimeAxis *self) {
  return self->subTickCount();
}

//  void QDateTimeAxis::setSubTickCount(int newSubTickCount)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDateTimeAxis15setSubTickCountEi(
    QDateTimeAxis *self,
    int newSubTickCount) {
  self->setSubTickCount(newSubTickCount);
}

//  QTimeZone QDateTimeAxis::timeZone() const
extern "C" Q_DECL_EXPORT
QTimeZone *ritual_ZNK13QDateTimeAxis8timeZoneEv(const QDateTimeAxis *self) {
  return new QTimeZone(self->timeZone());
}

//  void QDateTimeAxis::setTimeZone(const QTimeZone &zoneId)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDateTimeAxis11setTimeZoneERK9QTimeZone(
    QDateTimeAxis *self,
    const QTimeZone *zoneId) {
  self->setTimeZone(*zoneId);
}

//  void QDateTimeAxis::setZoom(qreal zoom)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDateTimeAxis7setZoomEd(QDateTimeAxis *self, qreal zoom) {
  self->setZoom(zoom);
}

//  qreal QDateTimeAxis::zoom() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK13QDateTimeAxis4zoomEv(const QDateTimeAxis *self) {
  return self->zoom();
}

//  qreal QDateTimeAxis::pan() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK13QDateTimeAxis3panEv(const QDateTimeAxis *self) {
  return self->pan();
}

//  void QDateTimeAxis::setPan(qreal pan)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDateTimeAxis6setPanEd(QDateTimeAxis *self, qreal pan) {
  self->setPan(pan);
}

//  QDateTime QDateTimeAxis::visualMin() const
extern "C" Q_DECL_EXPORT
QDateTime *ritual_ZNK13QDateTimeAxis9visualMinEv(const QDateTimeAxis *self) {
  return new QDateTime(self->visualMin());
}

//  QDateTime QDateTimeAxis::visualMax() const
extern "C" Q_DECL_EXPORT
QDateTime *ritual_ZNK13QDateTimeAxis9visualMaxEv(const QDateTimeAxis *self) {
  return new QDateTime(self->visualMax());
}

//  QTimeZone QDateTimeAxis::timeZoneFromString(const QString &zoneId) const
extern "C" Q_DECL_EXPORT
QTimeZone *ritual_ZNK13QDateTimeAxis18timeZoneFromStringERK7QString(
    const QDateTimeAxis *self,
    const QString *zoneId) {
  return new QTimeZone(self->timeZoneFromString(*zoneId));
}

//  QString QDateTimeAxis::timeZoneAsString() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK13QDateTimeAxis16timeZoneAsStringEv(
    const QDateTimeAxis *self) {
  return new QString(self->timeZoneAsString());
}

//  qsizetype QDateTimeAxis::tickCount() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK13QDateTimeAxis9tickCountEv(const QDateTimeAxis *self) {
  return self->tickCount();
}

//  void QDateTimeAxis::setTickCount(qsizetype count)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDateTimeAxis12setTickCountEx(
    QDateTimeAxis *self,
    qsizetype count) {
  self->setTickCount(count);
}

//  void QDateTimeAxis::minChanged(const QDateTime &min)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDateTimeAxis10minChangedERK9QDateTime(
    QDateTimeAxis *self,
    const QDateTime *min) {
  self->minChanged(*min);
}

//  void QDateTimeAxis::maxChanged(const QDateTime &max)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDateTimeAxis10maxChangedERK9QDateTime(
    QDateTimeAxis *self,
    const QDateTime *max) {
  self->maxChanged(*max);
}

//  void QDateTimeAxis::labelFormatChanged(const QString &format)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDateTimeAxis18labelFormatChangedERK7QString(
    QDateTimeAxis *self,
    const QString *format) {
  self->labelFormatChanged(*format);
}

#if QT_REMOVAL_QT7_DEPRECATED_SINCE(6, 15)
//  void QDateTimeAxis::tickIntervalChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDateTimeAxis19tickIntervalChangedEv(QDateTimeAxis *self) {
  self->tickIntervalChanged();
}
#endif  // QT_REMOVAL_QT7_DEPRECATED_SINCE(6, 15)

//  void QDateTimeAxis::subTickCountChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDateTimeAxis19subTickCountChangedEv(QDateTimeAxis *self) {
  self->subTickCountChanged();
}

//  void QDateTimeAxis::timeZoneChanged(const QTimeZone &newTimeZone)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDateTimeAxis15timeZoneChangedERK9QTimeZone(
    QDateTimeAxis *self,
    const QTimeZone *newTimeZone) {
  self->timeZoneChanged(*newTimeZone);
}

//  void QDateTimeAxis::zoomChanged(qreal newZoom)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDateTimeAxis11zoomChangedEd(
    QDateTimeAxis *self,
    qreal newZoom) {
  self->zoomChanged(newZoom);
}

//  void QDateTimeAxis::panChanged(qreal newPan)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDateTimeAxis10panChangedEd(
    QDateTimeAxis *self,
    qreal newPan) {
  self->panChanged(newPan);
}

//  void QDateTimeAxis::visualMinChanged(const QDateTime &newMin)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDateTimeAxis16visualMinChangedERK9QDateTime(
    QDateTimeAxis *self,
    const QDateTime *newMin) {
  self->visualMinChanged(*newMin);
}

//  void QDateTimeAxis::visualMaxChanged(const QDateTime &newMax)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDateTimeAxis16visualMaxChangedERK9QDateTime(
    QDateTimeAxis *self,
    const QDateTime *newMax) {
  self->visualMaxChanged(*newMax);
}

//  void QDateTimeAxis::tickCountChanged(qsizetype count)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QDateTimeAxis16tickCountChangedEx(
    QDateTimeAxis *self,
    qsizetype count) {
  self->tickCountChanged(count);
}

//  a Python function taken by a CuteQDateTimeAxis, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QDateTimeAxis(
    QDateTimeAxis *self,
    const char *key,
    void *call) {
  return static_cast<CuteQDateTimeAxis *>(self)->take(key, call);
}

//  the method list moc wrote for QDateTimeAxis, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QDateTimeAxis() {
  return &QDateTimeAxis::staticMetaObject;
}

//  AxisType QDateTimeAxis::type() const
extern "C" Q_DECL_EXPORT
QAbstractAxis::AxisType ritual_own_ZNK13QDateTimeAxis4typeEv(
    const QDateTimeAxis *self) {
  return self->QDateTimeAxis::type();
}

#endif  // (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom)))
