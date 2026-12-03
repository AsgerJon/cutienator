//  Written by dev_tooling.RitualGenerator from the records of
//  QtChartsQml/6.12.0/QtChartsQml/private/declarativebarseries_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCharts/qchartglobal.h>
#include <QtChartsQml/qtchartsqmlexports.h>
#include <QtChartsQml/6.12.0/QtChartsQml/private/declarativechartglobal_p.h>
#if QT_CONFIG(charts_bar_chart)
#include <QtChartsQml/6.12.0/QtChartsQml/private/declarativechartglobal_p.h>
#include <QtChartsQml/QtChartsQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtChartsQml/6.12.0/QtChartsQml/private/declarativebarseries_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>
#include <QtQml/QQmlListProperty>
#include <QtCore/QObject>

//  A DeclarativeHorizontalPercentBarSeries that Python can take functions over in. Every DeclarativeHorizontalPercentBarSeries
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteDeclarativeHorizontalPercentBarSeriesCall0)(const void *, int *);
typedef void (*CuteDeclarativeHorizontalPercentBarSeriesCall1)(const void *, int *);
typedef int (*CuteDeclarativeHorizontalPercentBarSeriesCall2)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteDeclarativeHorizontalPercentBarSeriesCall3)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteDeclarativeHorizontalPercentBarSeriesCall4)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteDeclarativeHorizontalPercentBarSeriesCall5)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteDeclarativeHorizontalPercentBarSeriesCall6)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteDeclarativeHorizontalPercentBarSeriesCall7)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteDeclarativeHorizontalPercentBarSeriesCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteDeclarativeHorizontalPercentBarSeriesCall9)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteDeclarativeHorizontalPercentBarSeries : public DeclarativeHorizontalPercentBarSeries {
public:
  using DeclarativeHorizontalPercentBarSeries::DeclarativeHorizontalPercentBarSeries;
  void *taken[10] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN16QQmlParserStatus10classBeginEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQmlParserStatus17componentCompleteEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK15QAbstractSeries4typeEv")) {
      taken[2] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  void DeclarativeHorizontalPercentBarSeries::classBegin()
  void classBegin() override {
    if (taken[0]) {
      int handled = 0;
      CuteDeclarativeHorizontalPercentBarSeriesCall0 call = reinterpret_cast<CuteDeclarativeHorizontalPercentBarSeriesCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    DeclarativeHorizontalPercentBarSeries::classBegin();
  }

  //  void DeclarativeHorizontalPercentBarSeries::componentComplete()
  void componentComplete() override {
    if (taken[1]) {
      int handled = 0;
      CuteDeclarativeHorizontalPercentBarSeriesCall1 call = reinterpret_cast<CuteDeclarativeHorizontalPercentBarSeriesCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
    DeclarativeHorizontalPercentBarSeries::componentComplete();
  }

  //  QAbstractSeries::SeriesType QHorizontalPercentBarSeries::type() const
  QAbstractSeries::SeriesType type() const override {
    if (taken[2]) {
      int handled = 0;
      CuteDeclarativeHorizontalPercentBarSeriesCall2 call = reinterpret_cast<CuteDeclarativeHorizontalPercentBarSeriesCall2>(taken[2]);
      int given = call(this, &handled);
      if (handled) return static_cast<QAbstractSeries::SeriesType>(given);
    }
    return QHorizontalPercentBarSeries::type();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteDeclarativeHorizontalPercentBarSeriesCall3 call = reinterpret_cast<CuteDeclarativeHorizontalPercentBarSeriesCall3>(taken[3]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteDeclarativeHorizontalPercentBarSeriesCall4 call = reinterpret_cast<CuteDeclarativeHorizontalPercentBarSeriesCall4>(taken[4]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[5]) {
      int handled = 0;
      CuteDeclarativeHorizontalPercentBarSeriesCall5 call = reinterpret_cast<CuteDeclarativeHorizontalPercentBarSeriesCall5>(taken[5]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[6]) {
      int handled = 0;
      CuteDeclarativeHorizontalPercentBarSeriesCall6 call = reinterpret_cast<CuteDeclarativeHorizontalPercentBarSeriesCall6>(taken[6]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[7]) {
      int handled = 0;
      CuteDeclarativeHorizontalPercentBarSeriesCall7 call = reinterpret_cast<CuteDeclarativeHorizontalPercentBarSeriesCall7>(taken[7]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[8]) {
      int handled = 0;
      CuteDeclarativeHorizontalPercentBarSeriesCall8 call = reinterpret_cast<CuteDeclarativeHorizontalPercentBarSeriesCall8>(taken[8]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[9]) {
      int handled = 0;
      CuteDeclarativeHorizontalPercentBarSeriesCall9 call = reinterpret_cast<CuteDeclarativeHorizontalPercentBarSeriesCall9>(taken[9]);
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
    return cuteClassMeta ? cuteClassMeta : DeclarativeHorizontalPercentBarSeries::metaObject();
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
    return DeclarativeHorizontalPercentBarSeries::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *DeclarativeHorizontalPercentBarSeries::metaObject()
//      const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK37DeclarativeHorizontalPercentBarSeries10metaObjectEv(
    const DeclarativeHorizontalPercentBarSeries *self) {
  return self->metaObject();
}

//  void *DeclarativeHorizontalPercentBarSeries::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN37DeclarativeHorizontalPercentBarSeries11qt_metacastEPKc(
    DeclarativeHorizontalPercentBarSeries *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int DeclarativeHorizontalPercentBarSeries::qt_metacall(QMetaObject::Call
//      a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN37DeclarativeHorizontalPercentBarSeries11qt_metacallEN11QMetaObject4CallEiPPv(
    DeclarativeHorizontalPercentBarSeries *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString DeclarativeHorizontalPercentBarSeries::tr(const char *s, const
//      char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN37DeclarativeHorizontalPercentBarSeries2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(DeclarativeHorizontalPercentBarSeries::tr(s, c, n));
}

//  DeclarativeHorizontalPercentBarSeries::DeclarativeHorizontalPercentBarSer
//      ies(QQuickItem *parent)
extern "C" Q_DECL_EXPORT
DeclarativeHorizontalPercentBarSeries *ritual_ZN37DeclarativeHorizontalPercentBarSeriesC1EP10QQuickItem(
    QQuickItem *parent) {
  return new CuteDeclarativeHorizontalPercentBarSeries(parent);
}

//  QAbstractAxis *DeclarativeHorizontalPercentBarSeries::axisX()
extern "C" Q_DECL_EXPORT
QAbstractAxis *ritual_ZN37DeclarativeHorizontalPercentBarSeries5axisXEv(
    DeclarativeHorizontalPercentBarSeries *self) {
  return self->axisX();
}

//  void DeclarativeHorizontalPercentBarSeries::setAxisX(QAbstractAxis *axis)
extern "C" Q_DECL_EXPORT
void ritual_ZN37DeclarativeHorizontalPercentBarSeries8setAxisXEP13QAbstractAxis(
    DeclarativeHorizontalPercentBarSeries *self,
    QAbstractAxis *axis) {
  self->setAxisX(axis);
}

//  QAbstractAxis *DeclarativeHorizontalPercentBarSeries::axisY()
extern "C" Q_DECL_EXPORT
QAbstractAxis *ritual_ZN37DeclarativeHorizontalPercentBarSeries5axisYEv(
    DeclarativeHorizontalPercentBarSeries *self) {
  return self->axisY();
}

//  void DeclarativeHorizontalPercentBarSeries::setAxisY(QAbstractAxis *axis)
extern "C" Q_DECL_EXPORT
void ritual_ZN37DeclarativeHorizontalPercentBarSeries8setAxisYEP13QAbstractAxis(
    DeclarativeHorizontalPercentBarSeries *self,
    QAbstractAxis *axis) {
  self->setAxisY(axis);
}

//  QAbstractAxis *DeclarativeHorizontalPercentBarSeries::axisXTop()
extern "C" Q_DECL_EXPORT
QAbstractAxis *ritual_ZN37DeclarativeHorizontalPercentBarSeries8axisXTopEv(
    DeclarativeHorizontalPercentBarSeries *self) {
  return self->axisXTop();
}

//  void DeclarativeHorizontalPercentBarSeries::setAxisXTop(QAbstractAxis
//      *axis)
extern "C" Q_DECL_EXPORT
void ritual_ZN37DeclarativeHorizontalPercentBarSeries11setAxisXTopEP13QAbstractAxis(
    DeclarativeHorizontalPercentBarSeries *self,
    QAbstractAxis *axis) {
  self->setAxisXTop(axis);
}

//  QAbstractAxis *DeclarativeHorizontalPercentBarSeries::axisYRight()
extern "C" Q_DECL_EXPORT
QAbstractAxis *ritual_ZN37DeclarativeHorizontalPercentBarSeries10axisYRightEv(
    DeclarativeHorizontalPercentBarSeries *self) {
  return self->axisYRight();
}

//  void DeclarativeHorizontalPercentBarSeries::setAxisYRight(QAbstractAxis
//      *axis)
extern "C" Q_DECL_EXPORT
void ritual_ZN37DeclarativeHorizontalPercentBarSeries13setAxisYRightEP13QAbstractAxis(
    DeclarativeHorizontalPercentBarSeries *self,
    QAbstractAxis *axis) {
  self->setAxisYRight(axis);
}

//  QQmlListProperty<QObject>
//      DeclarativeHorizontalPercentBarSeries::seriesChildren()
extern "C" Q_DECL_EXPORT
QQmlListProperty<QObject> *ritual_ZN37DeclarativeHorizontalPercentBarSeries14seriesChildrenEv(
    DeclarativeHorizontalPercentBarSeries *self) {
  return new QQmlListProperty<QObject>(self->seriesChildren());
}

//  DeclarativeBarSet *DeclarativeHorizontalPercentBarSeries::at(int index)
extern "C" Q_DECL_EXPORT
DeclarativeBarSet *ritual_ZN37DeclarativeHorizontalPercentBarSeries2atEi(
    DeclarativeHorizontalPercentBarSeries *self,
    int index) {
  return self->at(index);
}

//  DeclarativeBarSet *DeclarativeHorizontalPercentBarSeries::append(QString
//      label, QVariantList values)
extern "C" Q_DECL_EXPORT
DeclarativeBarSet *ritual_ZN37DeclarativeHorizontalPercentBarSeries6appendE7QString5QListI8QVariantE(
    DeclarativeHorizontalPercentBarSeries *self,
    const QString *label,
    const QList<QVariant> *values) {
  return self->append(*label, *values);
}

//  DeclarativeBarSet *DeclarativeHorizontalPercentBarSeries::insert(int
//      index, QString label, QVariantList values)
extern "C" Q_DECL_EXPORT
DeclarativeBarSet *ritual_ZN37DeclarativeHorizontalPercentBarSeries6insertEi7QString5QListI8QVariantE(
    DeclarativeHorizontalPercentBarSeries *self,
    int index,
    const QString *label,
    const QList<QVariant> *values) {
  return self->insert(index, *label, *values);
}

//  bool DeclarativeHorizontalPercentBarSeries::remove(QBarSet *barset)
extern "C" Q_DECL_EXPORT
bool ritual_ZN37DeclarativeHorizontalPercentBarSeries6removeEP7QBarSet(
    DeclarativeHorizontalPercentBarSeries *self,
    QBarSet *barset) {
  return self->remove(barset);
}

//  void DeclarativeHorizontalPercentBarSeries::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN37DeclarativeHorizontalPercentBarSeries5clearEv(
    DeclarativeHorizontalPercentBarSeries *self) {
  self->clear();
}

//  void DeclarativeHorizontalPercentBarSeries::classBegin()
extern "C" Q_DECL_EXPORT
void ritual_ZN37DeclarativeHorizontalPercentBarSeries10classBeginEv(
    DeclarativeHorizontalPercentBarSeries *self) {
  self->classBegin();
}

//  void DeclarativeHorizontalPercentBarSeries::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_ZN37DeclarativeHorizontalPercentBarSeries17componentCompleteEv(
    DeclarativeHorizontalPercentBarSeries *self) {
  self->componentComplete();
}

//  void DeclarativeHorizontalPercentBarSeries::axisXChanged(QAbstractAxis
//      *axis)
extern "C" Q_DECL_EXPORT
void ritual_ZN37DeclarativeHorizontalPercentBarSeries12axisXChangedEP13QAbstractAxis(
    DeclarativeHorizontalPercentBarSeries *self,
    QAbstractAxis *axis) {
  self->axisXChanged(axis);
}

//  void DeclarativeHorizontalPercentBarSeries::axisYChanged(QAbstractAxis
//      *axis)
extern "C" Q_DECL_EXPORT
void ritual_ZN37DeclarativeHorizontalPercentBarSeries12axisYChangedEP13QAbstractAxis(
    DeclarativeHorizontalPercentBarSeries *self,
    QAbstractAxis *axis) {
  self->axisYChanged(axis);
}

//  void DeclarativeHorizontalPercentBarSeries::axisXTopChanged(QAbstractAxis
//      *axis)
extern "C" Q_DECL_EXPORT
void ritual_ZN37DeclarativeHorizontalPercentBarSeries15axisXTopChangedEP13QAbstractAxis(
    DeclarativeHorizontalPercentBarSeries *self,
    QAbstractAxis *axis) {
  self->axisXTopChanged(axis);
}

//  void
//      DeclarativeHorizontalPercentBarSeries::axisYRightChanged(QAbstractAxi
//      s *axis)
extern "C" Q_DECL_EXPORT
void ritual_ZN37DeclarativeHorizontalPercentBarSeries17axisYRightChangedEP13QAbstractAxis(
    DeclarativeHorizontalPercentBarSeries *self,
    QAbstractAxis *axis) {
  self->axisYRightChanged(axis);
}

//  void DeclarativeHorizontalPercentBarSeries::appendSeriesChildren(QQmlList
//      Property<QObject> *list, QObject *element)
extern "C" Q_DECL_EXPORT
void ritual_ZN37DeclarativeHorizontalPercentBarSeries20appendSeriesChildrenEP16QQmlListPropertyI7QObjectEPS1_(
    QQmlListProperty<QObject> *list,
    QObject *element) {
  DeclarativeHorizontalPercentBarSeries::appendSeriesChildren(list, element);
}

//  DeclarativeHorizontalPercentBarSeries as the QQmlParserStatus it is built
//      on
extern "C" Q_DECL_EXPORT
QQmlParserStatus *ritual_cast_DeclarativeHorizontalPercentBarSeries_QQmlParserStatus(
    DeclarativeHorizontalPercentBarSeries *self) {
  return static_cast<QQmlParserStatus *>(self);
}

//  a Python function taken by a CuteDeclarativeHorizontalPercentBarSeries,
//      for the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_DeclarativeHorizontalPercentBarSeries(
    DeclarativeHorizontalPercentBarSeries *self,
    const char *key,
    void *call) {
  return static_cast<CuteDeclarativeHorizontalPercentBarSeries *>(self)->take(key, call);
}

//  the method list moc wrote for DeclarativeHorizontalPercentBarSeries, for
//      the extra method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_DeclarativeHorizontalPercentBarSeries() {
  return &DeclarativeHorizontalPercentBarSeries::staticMetaObject;
}

//  void DeclarativeHorizontalPercentBarSeries::classBegin()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN37DeclarativeHorizontalPercentBarSeries10classBeginEv(
    DeclarativeHorizontalPercentBarSeries *self) {
  self->DeclarativeHorizontalPercentBarSeries::classBegin();
}

//  void DeclarativeHorizontalPercentBarSeries::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN37DeclarativeHorizontalPercentBarSeries17componentCompleteEv(
    DeclarativeHorizontalPercentBarSeries *self) {
  self->DeclarativeHorizontalPercentBarSeries::componentComplete();
}

//  a QQmlListProperty<QObject> a ritual of
//      DeclarativeHorizontalPercentBarSeries gave
extern "C" Q_DECL_EXPORT
void ritual_drop_DeclarativeHorizontalPercentBarSeries__QQmlListProperty_QObject(
    QQmlListProperty<QObject> *self) {
  delete self;
}

#endif  // QT_CONFIG(charts_bar_chart)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(charts_bar_chart)

//  reads the data member DeclarativeAxes *
//      DeclarativeHorizontalPercentBarSeries::m_axes
extern "C" Q_DECL_EXPORT
DeclarativeAxes *ritual_get_37DeclarativeHorizontalPercentBarSeries6m_axes(
    DeclarativeHorizontalPercentBarSeries *self) {
  return self->m_axes;
}

//  writes the data member DeclarativeAxes *
//      DeclarativeHorizontalPercentBarSeries::m_axes
extern "C" Q_DECL_EXPORT
void ritual_set_37DeclarativeHorizontalPercentBarSeries6m_axes(
    DeclarativeHorizontalPercentBarSeries *self,
    DeclarativeAxes *value) {
  self->m_axes = value;
}

#endif  // QT_CONFIG(charts_bar_chart)
