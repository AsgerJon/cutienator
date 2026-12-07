//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphs/qbar3dseries.h, Qt 6.12.0. Changes made here are lost.
#include <QtGraphs/qgraphsglobal.h>
#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_bars3d))
#include <QtGraphs/QtGraphs>
#include <QtGraphs/qbar3dseries.h>
#include <QtCore/qstring.h>
#include <QtCore/qpoint.h>
#include <QtGui/qcolor.h>
#include <QtGui/qquaternion.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A QBar3DSeries that Python can take functions over in. Every QBar3DSeries
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQBar3DSeriesCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQBar3DSeriesCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBar3DSeriesCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBar3DSeriesCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBar3DSeriesCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBar3DSeriesCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBar3DSeriesCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQBar3DSeries : public QBar3DSeries {
public:
  using QBar3DSeries::QBar3DSeries;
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
      CuteQBar3DSeriesCall0 call = reinterpret_cast<CuteQBar3DSeriesCall0>(taken[0]);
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
      CuteQBar3DSeriesCall1 call = reinterpret_cast<CuteQBar3DSeriesCall1>(taken[1]);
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
      CuteQBar3DSeriesCall2 call = reinterpret_cast<CuteQBar3DSeriesCall2>(taken[2]);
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
      CuteQBar3DSeriesCall3 call = reinterpret_cast<CuteQBar3DSeriesCall3>(taken[3]);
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
      CuteQBar3DSeriesCall4 call = reinterpret_cast<CuteQBar3DSeriesCall4>(taken[4]);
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
      CuteQBar3DSeriesCall5 call = reinterpret_cast<CuteQBar3DSeriesCall5>(taken[5]);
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
      CuteQBar3DSeriesCall6 call = reinterpret_cast<CuteQBar3DSeriesCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QBar3DSeries::metaObject();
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
    return QBar3DSeries::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QBar3DSeries::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK12QBar3DSeries10metaObjectEv(
    const QBar3DSeries *self) {
  return self->metaObject();
}

//  void *QBar3DSeries::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN12QBar3DSeries11qt_metacastEPKc(
    QBar3DSeries *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QBar3DSeries::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN12QBar3DSeries11qt_metacallEN11QMetaObject4CallEiPPv(
    QBar3DSeries *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QBar3DSeries::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN12QBar3DSeries2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QBar3DSeries::tr(s, c, n));
}

//  QBar3DSeriesPrivate *QBar3DSeries::d_func()
extern "C" Q_DECL_EXPORT
QBar3DSeriesPrivate *ritual_ZN12QBar3DSeries6d_funcEv(QBar3DSeries *self) {
  return self->d_func();
}

//  const QBar3DSeriesPrivate *QBar3DSeries::d_func() const
extern "C" Q_DECL_EXPORT
const QBar3DSeriesPrivate *ritual_ZNK12QBar3DSeries6d_funcEv(
    const QBar3DSeries *self) {
  return self->d_func();
}

//  void QBar3DSeries::qt_qmlMarker_uncreatable()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QBar3DSeries24qt_qmlMarker_uncreatableEv(
    QBar3DSeries *self) {
  self->qt_qmlMarker_uncreatable();
}

//  QBar3DSeries::QBar3DSeries(QObject *parent)
extern "C" Q_DECL_EXPORT
QBar3DSeries *ritual_ZN12QBar3DSeriesC1EP7QObject(QObject *parent) {
  return new CuteQBar3DSeries(parent);
}

//  QBar3DSeries::QBar3DSeries(QBarDataProxy *dataProxy, QObject *parent)
extern "C" Q_DECL_EXPORT
QBar3DSeries *ritual_ZN12QBar3DSeriesC1EP13QBarDataProxyP7QObject(
    QBarDataProxy *dataProxy,
    QObject *parent) {
  return new CuteQBar3DSeries(dataProxy, parent);
}

//  QBar3DSeries::~QBar3DSeries()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QBar3DSeriesD1Ev(QBar3DSeries *self) {
  delete self;
}

//  void QBar3DSeries::setDataProxy(QBarDataProxy *proxy)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QBar3DSeries12setDataProxyEP13QBarDataProxy(
    QBar3DSeries *self,
    QBarDataProxy *proxy) {
  self->setDataProxy(proxy);
}

//  QBarDataProxy *QBar3DSeries::dataProxy() const
extern "C" Q_DECL_EXPORT
QBarDataProxy *ritual_ZNK12QBar3DSeries9dataProxyEv(
    const QBar3DSeries *self) {
  return self->dataProxy();
}

//  void QBar3DSeries::setSelectedBar(QPoint position)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QBar3DSeries14setSelectedBarE6QPoint(
    QBar3DSeries *self,
    const QPoint *position) {
  self->setSelectedBar(*position);
}

//  QPoint QBar3DSeries::selectedBar() const
extern "C" Q_DECL_EXPORT
QPoint *ritual_ZNK12QBar3DSeries11selectedBarEv(const QBar3DSeries *self) {
  return new QPoint(self->selectedBar());
}

//  QPoint QBar3DSeries::invalidSelectionPosition()
extern "C" Q_DECL_EXPORT
QPoint *ritual_ZN12QBar3DSeries24invalidSelectionPositionEv() {
  return new QPoint(QBar3DSeries::invalidSelectionPosition());
}

//  void QBar3DSeries::setMeshAngle(float angle)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QBar3DSeries12setMeshAngleEf(
    QBar3DSeries *self,
    float angle) {
  self->setMeshAngle(angle);
}

//  float QBar3DSeries::meshAngle() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK12QBar3DSeries9meshAngleEv(const QBar3DSeries *self) {
  return self->meshAngle();
}

//  QList<QColor> QBar3DSeries::rowColors() const
extern "C" Q_DECL_EXPORT
QList<QColor> *ritual_ZNK12QBar3DSeries9rowColorsEv(
    const QBar3DSeries *self) {
  return new QList<QColor>(self->rowColors());
}

//  void QBar3DSeries::setRowColors(const QList<QColor> &colors)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QBar3DSeries12setRowColorsERK5QListI6QColorE(
    QBar3DSeries *self,
    const QList<QColor> *colors) {
  self->setRowColors(*colors);
}

//  bool QBar3DSeries::isValueColoringEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QBar3DSeries22isValueColoringEnabledEv(
    const QBar3DSeries *self) {
  return self->isValueColoringEnabled();
}

//  void QBar3DSeries::setValueColoringEnabled(bool enabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QBar3DSeries23setValueColoringEnabledEb(
    QBar3DSeries *self,
    bool enabled) {
  self->setValueColoringEnabled(enabled);
}

//  void QBar3DSeries::setDataArray(const QBarDataArray &newDataArray)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QBar3DSeries12setDataArrayERK5QListIS0_I12QBarDataItemEE(
    QBar3DSeries *self,
    const QBarDataArray *newDataArray) {
  self->setDataArray(*newDataArray);
}

//  void QBar3DSeries::clearRow(qsizetype rowIndex)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QBar3DSeries8clearRowEx(
    QBar3DSeries *self,
    qsizetype rowIndex) {
  self->clearRow(rowIndex);
}

//  void QBar3DSeries::clearArray()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QBar3DSeries10clearArrayEv(QBar3DSeries *self) {
  self->clearArray();
}

//  const QBarDataArray &QBar3DSeries::dataArray() const
extern "C" Q_DECL_EXPORT
const QBarDataArray *ritual_ZNKR12QBar3DSeries9dataArrayEv(
    const QBar3DSeries *self) {
  return &(self->dataArray());
}

//  QStringList QBar3DSeries::rowLabels() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK12QBar3DSeries9rowLabelsEv(
    const QBar3DSeries *self) {
  return new QList<QString>(self->rowLabels());
}

//  void QBar3DSeries::setRowLabels(const QStringList &labels)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QBar3DSeries12setRowLabelsERK5QListI7QStringE(
    QBar3DSeries *self,
    const QList<QString> *labels) {
  self->setRowLabels(*labels);
}

//  QStringList QBar3DSeries::columnLabels() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK12QBar3DSeries12columnLabelsEv(
    const QBar3DSeries *self) {
  return new QList<QString>(self->columnLabels());
}

//  void QBar3DSeries::setColumnLabels(const QStringList &labels)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QBar3DSeries15setColumnLabelsERK5QListI7QStringE(
    QBar3DSeries *self,
    const QList<QString> *labels) {
  self->setColumnLabels(*labels);
}

//  QStringList QBar3DSeries::customRowLabels() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK12QBar3DSeries15customRowLabelsEv(
    const QBar3DSeries *self) {
  return new QList<QString>(self->customRowLabels());
}

//  void QBar3DSeries::setCustomRowLabels(const QStringList &labels)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QBar3DSeries18setCustomRowLabelsERK5QListI7QStringE(
    QBar3DSeries *self,
    const QList<QString> *labels) {
  self->setCustomRowLabels(*labels);
}

//  QStringList QBar3DSeries::customColumnLabels() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK12QBar3DSeries18customColumnLabelsEv(
    const QBar3DSeries *self) {
  return new QList<QString>(self->customColumnLabels());
}

//  void QBar3DSeries::setCustomColumnLabels(const QStringList &labels)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QBar3DSeries21setCustomColumnLabelsERK5QListI7QStringE(
    QBar3DSeries *self,
    const QList<QString> *labels) {
  self->setCustomColumnLabels(*labels);
}

//  void QBar3DSeries::setRowAxis(QCategory3DAxis *axis)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QBar3DSeries10setRowAxisEP15QCategory3DAxis(
    QBar3DSeries *self,
    QCategory3DAxis *axis) {
  self->setRowAxis(axis);
}

//  void QBar3DSeries::setValueAxis(QValue3DAxis *axis)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QBar3DSeries12setValueAxisEP12QValue3DAxis(
    QBar3DSeries *self,
    QValue3DAxis *axis) {
  self->setValueAxis(axis);
}

//  void QBar3DSeries::setColumnAxis(QCategory3DAxis *axis)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QBar3DSeries13setColumnAxisEP15QCategory3DAxis(
    QBar3DSeries *self,
    QCategory3DAxis *axis) {
  self->setColumnAxis(axis);
}

//  QCategory3DAxis *QBar3DSeries::rowAxis() const
extern "C" Q_DECL_EXPORT
QCategory3DAxis *ritual_ZNK12QBar3DSeries7rowAxisEv(
    const QBar3DSeries *self) {
  return self->rowAxis();
}

//  QValue3DAxis *QBar3DSeries::valueAxis() const
extern "C" Q_DECL_EXPORT
QValue3DAxis *ritual_ZNK12QBar3DSeries9valueAxisEv(
    const QBar3DSeries *self) {
  return self->valueAxis();
}

//  QCategory3DAxis *QBar3DSeries::columnAxis() const
extern "C" Q_DECL_EXPORT
QCategory3DAxis *ritual_ZNK12QBar3DSeries10columnAxisEv(
    const QBar3DSeries *self) {
  return self->columnAxis();
}

//  void QBar3DSeries::resetRowAxis()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QBar3DSeries12resetRowAxisEv(QBar3DSeries *self) {
  self->resetRowAxis();
}

//  void QBar3DSeries::resetValueAxis()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QBar3DSeries14resetValueAxisEv(QBar3DSeries *self) {
  self->resetValueAxis();
}

//  void QBar3DSeries::resetColumnAxis()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QBar3DSeries15resetColumnAxisEv(QBar3DSeries *self) {
  self->resetColumnAxis();
}

//  void QBar3DSeries::dataProxyChanged(QBarDataProxy *proxy)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QBar3DSeries16dataProxyChangedEP13QBarDataProxy(
    QBar3DSeries *self,
    QBarDataProxy *proxy) {
  self->dataProxyChanged(proxy);
}

//  void QBar3DSeries::selectedBarChanged(QPoint position)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QBar3DSeries18selectedBarChangedE6QPoint(
    QBar3DSeries *self,
    const QPoint *position) {
  self->selectedBarChanged(*position);
}

//  void QBar3DSeries::meshAngleChanged(float angle)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QBar3DSeries16meshAngleChangedEf(
    QBar3DSeries *self,
    float angle) {
  self->meshAngleChanged(angle);
}

//  void QBar3DSeries::rowColorsChanged(const QList<QColor> &rowcolors)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QBar3DSeries16rowColorsChangedERK5QListI6QColorE(
    QBar3DSeries *self,
    const QList<QColor> *rowcolors) {
  self->rowColorsChanged(*rowcolors);
}

//  void QBar3DSeries::rowLabelsChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QBar3DSeries16rowLabelsChangedEv(QBar3DSeries *self) {
  self->rowLabelsChanged();
}

//  void QBar3DSeries::columnLabelsChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QBar3DSeries19columnLabelsChangedEv(QBar3DSeries *self) {
  self->columnLabelsChanged();
}

//  void QBar3DSeries::dataArrayChanged(const QBarDataArray &array)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QBar3DSeries16dataArrayChangedERK5QListIS0_I12QBarDataItemEE(
    QBar3DSeries *self,
    const QBarDataArray *array) {
  self->dataArrayChanged(*array);
}

//  void QBar3DSeries::valueColoringEnabledChanged(bool enabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QBar3DSeries27valueColoringEnabledChangedEb(
    QBar3DSeries *self,
    bool enabled) {
  self->valueColoringEnabledChanged(enabled);
}

//  void QBar3DSeries::customRowLabelsChanged(const QStringList
//      &newCustomRowLabels)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QBar3DSeries22customRowLabelsChangedERK5QListI7QStringE(
    QBar3DSeries *self,
    const QList<QString> *newCustomRowLabels) {
  self->customRowLabelsChanged(*newCustomRowLabels);
}

//  void QBar3DSeries::customColumnLabelsChanged(const QStringList
//      &newCustomColumnLabels)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QBar3DSeries25customColumnLabelsChangedERK5QListI7QStringE(
    QBar3DSeries *self,
    const QList<QString> *newCustomColumnLabels) {
  self->customColumnLabelsChanged(*newCustomColumnLabels);
}

//  void QBar3DSeries::rowAxisChanged(QCategory3DAxis *axis)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QBar3DSeries14rowAxisChangedEP15QCategory3DAxis(
    QBar3DSeries *self,
    QCategory3DAxis *axis) {
  self->rowAxisChanged(axis);
}

//  void QBar3DSeries::valueAxisChanged(QValue3DAxis *axis)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QBar3DSeries16valueAxisChangedEP12QValue3DAxis(
    QBar3DSeries *self,
    QValue3DAxis *axis) {
  self->valueAxisChanged(axis);
}

//  void QBar3DSeries::columnAxisChanged(QCategory3DAxis *axis)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QBar3DSeries17columnAxisChangedEP15QCategory3DAxis(
    QBar3DSeries *self,
    QCategory3DAxis *axis) {
  self->columnAxisChanged(axis);
}

//  void QBar3DSeries::connectSignals()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QBar3DSeries14connectSignalsEv(QBar3DSeries *self) {
  self->connectSignals();
}

//  void QBar3DSeries::handleMeshRotationChanged(const QQuaternion &rotation)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QBar3DSeries25handleMeshRotationChangedERK11QQuaternion(
    QBar3DSeries *self,
    const QQuaternion *rotation) {
  self->handleMeshRotationChanged(*rotation);
}

//  a Python function taken by a CuteQBar3DSeries, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QBar3DSeries(
    QBar3DSeries *self,
    const char *key,
    void *call) {
  return static_cast<CuteQBar3DSeries *>(self)->take(key, call);
}

//  the method list moc wrote for QBar3DSeries, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QBar3DSeries() {
  return &QBar3DSeries::staticMetaObject;
}

//  QList<QBar3DSeries *>::QList()
extern "C" Q_DECL_EXPORT
QList<QBar3DSeries *> *ritual_list_make_QBar3DSeries_ptr() {
  return new QList<QBar3DSeries *>();
}

//  void QList<QBar3DSeries *>::append(const QBar3DSeries * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QBar3DSeries_ptr(
    QList<QBar3DSeries *> *self,
    QBar3DSeries *element) {
  self->append(element);
}

//  qsizetype QList<QBar3DSeries *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QBar3DSeries_ptr(
    const QList<QBar3DSeries *> *self) {
  return self->size();
}

//  const QBar3DSeries * &QList<QBar3DSeries *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QBar3DSeries *ritual_list_at_QBar3DSeries_ptr(
    const QList<QBar3DSeries *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QBar3DSeries *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QBar3DSeries_ptr(QList<QBar3DSeries *> *self) {
  delete self;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_bars3d))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_bars3d))

//  the QMetaType of QList<QBar3DSeries *>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QBar3DSeries_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QBar3DSeries *>>());
}

//  the QMetaSequence of QList<QBar3DSeries *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QBar3DSeries_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QBar3DSeries *>>());
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_bars3d))
