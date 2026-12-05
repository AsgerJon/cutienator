//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphs/qsurfacedataproxy.h, Qt 6.12.0. Changes made here are lost.
#include <QtGraphs/qgraphsglobal.h>
#if (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_surface3d))
#include <QtGraphs/QtGraphs>
#include <QtGraphs/qsurfacedataproxy.h>
#include <QtCore/qstring.h>
#include <QtGraphs/qsurfacedataitem.h>
#include <QtCore/qpoint.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A QSurfaceDataProxy that Python can take functions over in. Every QSurfaceDataProxy
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQSurfaceDataProxyCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQSurfaceDataProxyCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSurfaceDataProxyCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSurfaceDataProxyCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSurfaceDataProxyCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSurfaceDataProxyCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSurfaceDataProxyCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQSurfaceDataProxy : public QSurfaceDataProxy {
public:
  using QSurfaceDataProxy::QSurfaceDataProxy;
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
      CuteQSurfaceDataProxyCall0 call = reinterpret_cast<CuteQSurfaceDataProxyCall0>(taken[0]);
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
      CuteQSurfaceDataProxyCall1 call = reinterpret_cast<CuteQSurfaceDataProxyCall1>(taken[1]);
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
      CuteQSurfaceDataProxyCall2 call = reinterpret_cast<CuteQSurfaceDataProxyCall2>(taken[2]);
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
      CuteQSurfaceDataProxyCall3 call = reinterpret_cast<CuteQSurfaceDataProxyCall3>(taken[3]);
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
      CuteQSurfaceDataProxyCall4 call = reinterpret_cast<CuteQSurfaceDataProxyCall4>(taken[4]);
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
      CuteQSurfaceDataProxyCall5 call = reinterpret_cast<CuteQSurfaceDataProxyCall5>(taken[5]);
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
      CuteQSurfaceDataProxyCall6 call = reinterpret_cast<CuteQSurfaceDataProxyCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QSurfaceDataProxy::metaObject();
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
    return QSurfaceDataProxy::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QSurfaceDataProxy::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK17QSurfaceDataProxy10metaObjectEv(
    const QSurfaceDataProxy *self) {
  return self->metaObject();
}

//  void *QSurfaceDataProxy::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN17QSurfaceDataProxy11qt_metacastEPKc(
    QSurfaceDataProxy *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  QString QSurfaceDataProxy::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN17QSurfaceDataProxy2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QSurfaceDataProxy::tr(s, c, n));
}

//  QSurfaceDataProxyPrivate *QSurfaceDataProxy::d_func()
extern "C" Q_DECL_EXPORT
QSurfaceDataProxyPrivate *ritual_ZN17QSurfaceDataProxy6d_funcEv(
    QSurfaceDataProxy *self) {
  return self->d_func();
}

//  const QSurfaceDataProxyPrivate *QSurfaceDataProxy::d_func() const
extern "C" Q_DECL_EXPORT
const QSurfaceDataProxyPrivate *ritual_ZNK17QSurfaceDataProxy6d_funcEv(
    const QSurfaceDataProxy *self) {
  return self->d_func();
}

//  void QSurfaceDataProxy::qt_qmlMarker_uncreatable()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSurfaceDataProxy24qt_qmlMarker_uncreatableEv(
    QSurfaceDataProxy *self) {
  self->qt_qmlMarker_uncreatable();
}

//  QSurfaceDataProxy::QSurfaceDataProxy(QObject *parent)
extern "C" Q_DECL_EXPORT
QSurfaceDataProxy *ritual_ZN17QSurfaceDataProxyC1EP7QObject(
    QObject *parent) {
  return new CuteQSurfaceDataProxy(parent);
}

//  QSurfaceDataProxy::~QSurfaceDataProxy()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSurfaceDataProxyD1Ev(QSurfaceDataProxy *self) {
  delete self;
}

//  QSurface3DSeries *QSurfaceDataProxy::series() const
extern "C" Q_DECL_EXPORT
QSurface3DSeries *ritual_ZNK17QSurfaceDataProxy6seriesEv(
    const QSurfaceDataProxy *self) {
  return self->series();
}

//  qsizetype QSurfaceDataProxy::rowCount() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK17QSurfaceDataProxy8rowCountEv(
    const QSurfaceDataProxy *self) {
  return self->rowCount();
}

//  qsizetype QSurfaceDataProxy::columnCount() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK17QSurfaceDataProxy11columnCountEv(
    const QSurfaceDataProxy *self) {
  return self->columnCount();
}

//  const QSurfaceDataItem &QSurfaceDataProxy::itemAt(qsizetype rowIndex,
//      qsizetype columnIndex) const
extern "C" Q_DECL_EXPORT
QSurfaceDataItem *ritual_ZNK17QSurfaceDataProxy6itemAtExx(
    const QSurfaceDataProxy *self,
    qsizetype rowIndex,
    qsizetype columnIndex) {
  return new QSurfaceDataItem(self->itemAt(rowIndex, columnIndex));
}

//  const QSurfaceDataItem &QSurfaceDataProxy::itemAt(QPoint position) const
extern "C" Q_DECL_EXPORT
QSurfaceDataItem *ritual_ZNK17QSurfaceDataProxy6itemAtE6QPoint(
    const QSurfaceDataProxy *self,
    const QPoint *position) {
  return new QSurfaceDataItem(self->itemAt(*position));
}

//  void QSurfaceDataProxy::resetArray()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSurfaceDataProxy10resetArrayEv(QSurfaceDataProxy *self) {
  self->resetArray();
}

//  void QSurfaceDataProxy::setRow(qsizetype rowIndex, QSurfaceDataRow row)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSurfaceDataProxy6setRowEx5QListI16QSurfaceDataItemE(
    QSurfaceDataProxy *self,
    qsizetype rowIndex,
    const QList<QSurfaceDataItem> *row) {
  self->setRow(rowIndex, *row);
}

//  void QSurfaceDataProxy::setItem(qsizetype rowIndex, qsizetype
//      columnIndex, QSurfaceDataItem item)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSurfaceDataProxy7setItemExx16QSurfaceDataItem(
    QSurfaceDataProxy *self,
    qsizetype rowIndex,
    qsizetype columnIndex,
    const QSurfaceDataItem *item) {
  self->setItem(rowIndex, columnIndex, *item);
}

//  void QSurfaceDataProxy::setItem(QPoint position, QSurfaceDataItem item)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSurfaceDataProxy7setItemE6QPoint16QSurfaceDataItem(
    QSurfaceDataProxy *self,
    const QPoint *position,
    const QSurfaceDataItem *item) {
  self->setItem(*position, *item);
}

//  qsizetype QSurfaceDataProxy::addRow(QSurfaceDataRow row)
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZN17QSurfaceDataProxy6addRowE5QListI16QSurfaceDataItemE(
    QSurfaceDataProxy *self,
    const QList<QSurfaceDataItem> *row) {
  return self->addRow(*row);
}

//  void QSurfaceDataProxy::insertRow(qsizetype rowIndex, QSurfaceDataRow
//      row)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSurfaceDataProxy9insertRowEx5QListI16QSurfaceDataItemE(
    QSurfaceDataProxy *self,
    qsizetype rowIndex,
    const QList<QSurfaceDataItem> *row) {
  self->insertRow(rowIndex, *row);
}

//  void QSurfaceDataProxy::removeRows(qsizetype rowIndex, qsizetype
//      removeCount)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSurfaceDataProxy10removeRowsExx(
    QSurfaceDataProxy *self,
    qsizetype rowIndex,
    qsizetype removeCount) {
  self->removeRows(rowIndex, removeCount);
}

//  void QSurfaceDataProxy::arrayReset()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSurfaceDataProxy10arrayResetEv(QSurfaceDataProxy *self) {
  self->arrayReset();
}

//  void QSurfaceDataProxy::rowsAdded(qsizetype startIndex, qsizetype count)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSurfaceDataProxy9rowsAddedExx(
    QSurfaceDataProxy *self,
    qsizetype startIndex,
    qsizetype count) {
  self->rowsAdded(startIndex, count);
}

//  void QSurfaceDataProxy::rowsChanged(qsizetype startIndex, qsizetype
//      count)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSurfaceDataProxy11rowsChangedExx(
    QSurfaceDataProxy *self,
    qsizetype startIndex,
    qsizetype count) {
  self->rowsChanged(startIndex, count);
}

//  void QSurfaceDataProxy::rowsRemoved(qsizetype startIndex, qsizetype
//      count)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSurfaceDataProxy11rowsRemovedExx(
    QSurfaceDataProxy *self,
    qsizetype startIndex,
    qsizetype count) {
  self->rowsRemoved(startIndex, count);
}

//  void QSurfaceDataProxy::rowsInserted(qsizetype startIndex, qsizetype
//      count)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSurfaceDataProxy12rowsInsertedExx(
    QSurfaceDataProxy *self,
    qsizetype startIndex,
    qsizetype count) {
  self->rowsInserted(startIndex, count);
}

//  void QSurfaceDataProxy::itemChanged(qsizetype rowIndex, qsizetype
//      columnIndex)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSurfaceDataProxy11itemChangedExx(
    QSurfaceDataProxy *self,
    qsizetype rowIndex,
    qsizetype columnIndex) {
  self->itemChanged(rowIndex, columnIndex);
}

//  QSurfaceDataProxy::QSurfaceDataProxy(QSurfaceDataProxyPrivate &d, QObject
//      *parent)
extern "C" Q_DECL_EXPORT
QSurfaceDataProxy *ritual_ZN17QSurfaceDataProxyC1ER24QSurfaceDataProxyPrivateP7QObject(
    QSurfaceDataProxyPrivate *d,
    QObject *parent) {
  return new CuteQSurfaceDataProxy(*d, parent);
}

//  a Python function taken by a CuteQSurfaceDataProxy, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSurfaceDataProxy(
    QSurfaceDataProxy *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSurfaceDataProxy *>(self)->take(key, call);
}

//  the method list moc wrote for QSurfaceDataProxy, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QSurfaceDataProxy() {
  return &QSurfaceDataProxy::staticMetaObject;
}

#endif  // (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_surface3d))

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_surface3d))

//  void QSurfaceDataProxy::rowCountChanged(qsizetype count)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSurfaceDataProxy15rowCountChangedEx(
    QSurfaceDataProxy *self,
    qsizetype count) {
  self->rowCountChanged(count);
}

//  void QSurfaceDataProxy::columnCountChanged(qsizetype count)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSurfaceDataProxy18columnCountChangedEx(
    QSurfaceDataProxy *self,
    qsizetype count) {
  self->columnCountChanged(count);
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_surface3d))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_surface3d))

//  int QSurfaceDataProxy::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN17QSurfaceDataProxy11qt_metacallEN11QMetaObject4CallEiPPv(
    QSurfaceDataProxy *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  void QSurfaceDataProxy::resetArray(QSurfaceDataArray newArray)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSurfaceDataProxy10resetArrayE5QListIS0_I16QSurfaceDataItemEE(
    QSurfaceDataProxy *self,
    const QList<QList<QSurfaceDataItem>> *newArray) {
  self->resetArray(*newArray);
}

//  void QSurfaceDataProxy::setRows(qsizetype rowIndex, QSurfaceDataArray
//      rows)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSurfaceDataProxy7setRowsEx5QListIS0_I16QSurfaceDataItemEE(
    QSurfaceDataProxy *self,
    qsizetype rowIndex,
    const QList<QList<QSurfaceDataItem>> *rows) {
  self->setRows(rowIndex, *rows);
}

//  qsizetype QSurfaceDataProxy::addRows(QSurfaceDataArray rows)
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZN17QSurfaceDataProxy7addRowsE5QListIS0_I16QSurfaceDataItemEE(
    QSurfaceDataProxy *self,
    const QList<QList<QSurfaceDataItem>> *rows) {
  return self->addRows(*rows);
}

//  void QSurfaceDataProxy::insertRows(qsizetype rowIndex, QSurfaceDataArray
//      rows)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSurfaceDataProxy10insertRowsEx5QListIS0_I16QSurfaceDataItemEE(
    QSurfaceDataProxy *self,
    qsizetype rowIndex,
    const QList<QList<QSurfaceDataItem>> *rows) {
  self->insertRows(rowIndex, *rows);
}

//  void QSurfaceDataProxy::seriesChanged(QSurface3DSeries *series)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QSurfaceDataProxy13seriesChangedEP16QSurface3DSeries(
    QSurfaceDataProxy *self,
    QSurface3DSeries *series) {
  self->seriesChanged(series);
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_surface3d))
