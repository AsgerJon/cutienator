//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphs/qbardataproxy.h, Qt 6.12.0. Changes made here are lost.
#include <QtGraphs/qgraphsglobal.h>
#if (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_bars3d))
#include <QtGraphs/QtGraphs>
#include <QtGraphs/qbardataproxy.h>
#include <QtCore/qstring.h>
#include <QtGraphs/qbardataitem.h>
#include <QtCore/qpoint.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A QBarDataProxy that Python can take functions over in. Every QBarDataProxy
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQBarDataProxyCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQBarDataProxyCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBarDataProxyCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBarDataProxyCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBarDataProxyCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBarDataProxyCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBarDataProxyCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQBarDataProxy : public QBarDataProxy {
public:
  using QBarDataProxy::QBarDataProxy;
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
      CuteQBarDataProxyCall0 call = reinterpret_cast<CuteQBarDataProxyCall0>(taken[0]);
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
      CuteQBarDataProxyCall1 call = reinterpret_cast<CuteQBarDataProxyCall1>(taken[1]);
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
      CuteQBarDataProxyCall2 call = reinterpret_cast<CuteQBarDataProxyCall2>(taken[2]);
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
      CuteQBarDataProxyCall3 call = reinterpret_cast<CuteQBarDataProxyCall3>(taken[3]);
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
      CuteQBarDataProxyCall4 call = reinterpret_cast<CuteQBarDataProxyCall4>(taken[4]);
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
      CuteQBarDataProxyCall5 call = reinterpret_cast<CuteQBarDataProxyCall5>(taken[5]);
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
      CuteQBarDataProxyCall6 call = reinterpret_cast<CuteQBarDataProxyCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QBarDataProxy::metaObject();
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
    return QBarDataProxy::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QBarDataProxy::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK13QBarDataProxy10metaObjectEv(
    const QBarDataProxy *self) {
  return self->metaObject();
}

//  void *QBarDataProxy::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN13QBarDataProxy11qt_metacastEPKc(
    QBarDataProxy *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  QString QBarDataProxy::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN13QBarDataProxy2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QBarDataProxy::tr(s, c, n));
}

//  QBarDataProxyPrivate *QBarDataProxy::d_func()
extern "C" Q_DECL_EXPORT
QBarDataProxyPrivate *ritual_ZN13QBarDataProxy6d_funcEv(
    QBarDataProxy *self) {
  return self->d_func();
}

//  const QBarDataProxyPrivate *QBarDataProxy::d_func() const
extern "C" Q_DECL_EXPORT
const QBarDataProxyPrivate *ritual_ZNK13QBarDataProxy6d_funcEv(
    const QBarDataProxy *self) {
  return self->d_func();
}

//  void QBarDataProxy::qt_qmlMarker_uncreatable()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QBarDataProxy24qt_qmlMarker_uncreatableEv(
    QBarDataProxy *self) {
  self->qt_qmlMarker_uncreatable();
}

//  QBarDataProxy::QBarDataProxy(QObject *parent)
extern "C" Q_DECL_EXPORT
QBarDataProxy *ritual_ZN13QBarDataProxyC1EP7QObject(QObject *parent) {
  return new CuteQBarDataProxy(parent);
}

//  QBarDataProxy::~QBarDataProxy()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QBarDataProxyD1Ev(QBarDataProxy *self) {
  delete self;
}

//  QBar3DSeries *QBarDataProxy::series() const
extern "C" Q_DECL_EXPORT
QBar3DSeries *ritual_ZNK13QBarDataProxy6seriesEv(const QBarDataProxy *self) {
  return self->series();
}

//  qsizetype QBarDataProxy::rowCount() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK13QBarDataProxy8rowCountEv(const QBarDataProxy *self) {
  return self->rowCount();
}

//  qsizetype QBarDataProxy::colCount() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK13QBarDataProxy8colCountEv(const QBarDataProxy *self) {
  return self->colCount();
}

//  const QBarDataRow &QBarDataProxy::rowAt(qsizetype rowIndex) const
extern "C" Q_DECL_EXPORT
QList<QBarDataItem> *ritual_ZNK13QBarDataProxy5rowAtEx(
    const QBarDataProxy *self,
    qsizetype rowIndex) {
  return new QList<QBarDataItem>(self->rowAt(rowIndex));
}

//  const QBarDataItem &QBarDataProxy::itemAt(qsizetype rowIndex, qsizetype
//      columnIndex) const
extern "C" Q_DECL_EXPORT
QBarDataItem *ritual_ZNK13QBarDataProxy6itemAtExx(
    const QBarDataProxy *self,
    qsizetype rowIndex,
    qsizetype columnIndex) {
  return new QBarDataItem(self->itemAt(rowIndex, columnIndex));
}

//  const QBarDataItem &QBarDataProxy::itemAt(QPoint position) const
extern "C" Q_DECL_EXPORT
QBarDataItem *ritual_ZNK13QBarDataProxy6itemAtE6QPoint(
    const QBarDataProxy *self,
    const QPoint *position) {
  return new QBarDataItem(self->itemAt(*position));
}

//  void QBarDataProxy::resetArray()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QBarDataProxy10resetArrayEv(QBarDataProxy *self) {
  self->resetArray();
}

//  void QBarDataProxy::setRow(qsizetype rowIndex, QBarDataRow row)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QBarDataProxy6setRowEx5QListI12QBarDataItemE(
    QBarDataProxy *self,
    qsizetype rowIndex,
    const QList<QBarDataItem> *row) {
  self->setRow(rowIndex, *row);
}

//  void QBarDataProxy::setRow(qsizetype rowIndex, QBarDataRow row, QString
//      label)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QBarDataProxy6setRowEx5QListI12QBarDataItemE7QString(
    QBarDataProxy *self,
    qsizetype rowIndex,
    const QList<QBarDataItem> *row,
    const QString *label) {
  self->setRow(rowIndex, *row, *label);
}

//  void QBarDataProxy::setItem(qsizetype rowIndex, qsizetype columnIndex,
//      QBarDataItem item)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QBarDataProxy7setItemExx12QBarDataItem(
    QBarDataProxy *self,
    qsizetype rowIndex,
    qsizetype columnIndex,
    const QBarDataItem *item) {
  self->setItem(rowIndex, columnIndex, *item);
}

//  void QBarDataProxy::setItem(QPoint position, QBarDataItem item)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QBarDataProxy7setItemE6QPoint12QBarDataItem(
    QBarDataProxy *self,
    const QPoint *position,
    const QBarDataItem *item) {
  self->setItem(*position, *item);
}

//  qsizetype QBarDataProxy::addRow(QBarDataRow row)
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZN13QBarDataProxy6addRowE5QListI12QBarDataItemE(
    QBarDataProxy *self,
    const QList<QBarDataItem> *row) {
  return self->addRow(*row);
}

//  qsizetype QBarDataProxy::addRow(QBarDataRow row, QString label)
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZN13QBarDataProxy6addRowE5QListI12QBarDataItemE7QString(
    QBarDataProxy *self,
    const QList<QBarDataItem> *row,
    const QString *label) {
  return self->addRow(*row, *label);
}

//  void QBarDataProxy::insertRow(qsizetype rowIndex, QBarDataRow row)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QBarDataProxy9insertRowEx5QListI12QBarDataItemE(
    QBarDataProxy *self,
    qsizetype rowIndex,
    const QList<QBarDataItem> *row) {
  self->insertRow(rowIndex, *row);
}

//  void QBarDataProxy::insertRow(qsizetype rowIndex, QBarDataRow row,
//      QString label)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QBarDataProxy9insertRowEx5QListI12QBarDataItemE7QString(
    QBarDataProxy *self,
    qsizetype rowIndex,
    const QList<QBarDataItem> *row,
    const QString *label) {
  self->insertRow(rowIndex, *row, *label);
}

//  void QBarDataProxy::removeRows(qsizetype rowIndex, qsizetype removeCount,
//      RemoveLabels removeLabels)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QBarDataProxy10removeRowsExxNS_12RemoveLabelsE(
    QBarDataProxy *self,
    qsizetype rowIndex,
    qsizetype removeCount,
    QBarDataProxy::RemoveLabels removeLabels) {
  self->removeRows(rowIndex, removeCount, removeLabels);
}

//  void QBarDataProxy::arrayReset()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QBarDataProxy10arrayResetEv(QBarDataProxy *self) {
  self->arrayReset();
}

//  void QBarDataProxy::rowsAdded(qsizetype startIndex, qsizetype count)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QBarDataProxy9rowsAddedExx(
    QBarDataProxy *self,
    qsizetype startIndex,
    qsizetype count) {
  self->rowsAdded(startIndex, count);
}

//  void QBarDataProxy::rowsChanged(qsizetype startIndex, qsizetype count)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QBarDataProxy11rowsChangedExx(
    QBarDataProxy *self,
    qsizetype startIndex,
    qsizetype count) {
  self->rowsChanged(startIndex, count);
}

//  void QBarDataProxy::rowsRemoved(qsizetype startIndex, qsizetype count)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QBarDataProxy11rowsRemovedExx(
    QBarDataProxy *self,
    qsizetype startIndex,
    qsizetype count) {
  self->rowsRemoved(startIndex, count);
}

//  void QBarDataProxy::rowsInserted(qsizetype startIndex, qsizetype count)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QBarDataProxy12rowsInsertedExx(
    QBarDataProxy *self,
    qsizetype startIndex,
    qsizetype count) {
  self->rowsInserted(startIndex, count);
}

//  void QBarDataProxy::itemChanged(qsizetype rowIndex, qsizetype
//      columnIndex)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QBarDataProxy11itemChangedExx(
    QBarDataProxy *self,
    qsizetype rowIndex,
    qsizetype columnIndex) {
  self->itemChanged(rowIndex, columnIndex);
}

//  QBarDataProxy::QBarDataProxy(QBarDataProxyPrivate &d, QObject *parent)
extern "C" Q_DECL_EXPORT
QBarDataProxy *ritual_ZN13QBarDataProxyC1ER20QBarDataProxyPrivateP7QObject(
    QBarDataProxyPrivate *d,
    QObject *parent) {
  return new CuteQBarDataProxy(*d, parent);
}

//  a Python function taken by a CuteQBarDataProxy, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QBarDataProxy(
    QBarDataProxy *self,
    const char *key,
    void *call) {
  return static_cast<CuteQBarDataProxy *>(self)->take(key, call);
}

//  the method list moc wrote for QBarDataProxy, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QBarDataProxy() {
  return &QBarDataProxy::staticMetaObject;
}

#endif  // (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_bars3d))

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_bars3d))

//  void QBarDataProxy::rowCountChanged(qsizetype count)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QBarDataProxy15rowCountChangedEx(
    QBarDataProxy *self,
    qsizetype count) {
  self->rowCountChanged(count);
}

//  void QBarDataProxy::colCountChanged(qsizetype count)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QBarDataProxy15colCountChangedEx(
    QBarDataProxy *self,
    qsizetype count) {
  self->colCountChanged(count);
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_bars3d))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_bars3d))

//  int QBarDataProxy::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN13QBarDataProxy11qt_metacallEN11QMetaObject4CallEiPPv(
    QBarDataProxy *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  void QBarDataProxy::resetArray(QBarDataArray newArray)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QBarDataProxy10resetArrayE5QListIS0_I12QBarDataItemEE(
    QBarDataProxy *self,
    const QList<QList<QBarDataItem>> *newArray) {
  self->resetArray(*newArray);
}

//  void QBarDataProxy::resetArray(QBarDataArray newArray, QStringList
//      rowLabels, QStringList columnLabels)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QBarDataProxy10resetArrayE5QListIS0_I12QBarDataItemEES0_I7QStringES5_(
    QBarDataProxy *self,
    const QList<QList<QBarDataItem>> *newArray,
    const QList<QString> *rowLabels,
    const QList<QString> *columnLabels) {
  self->resetArray(*newArray, *rowLabels, *columnLabels);
}

//  void QBarDataProxy::setRows(qsizetype rowIndex, QBarDataArray rows)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QBarDataProxy7setRowsEx5QListIS0_I12QBarDataItemEE(
    QBarDataProxy *self,
    qsizetype rowIndex,
    const QList<QList<QBarDataItem>> *rows) {
  self->setRows(rowIndex, *rows);
}

//  void QBarDataProxy::setRows(qsizetype rowIndex, QBarDataArray rows,
//      QStringList labels)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QBarDataProxy7setRowsEx5QListIS0_I12QBarDataItemEES0_I7QStringE(
    QBarDataProxy *self,
    qsizetype rowIndex,
    const QList<QList<QBarDataItem>> *rows,
    const QList<QString> *labels) {
  self->setRows(rowIndex, *rows, *labels);
}

//  qsizetype QBarDataProxy::addRows(QBarDataArray rows)
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZN13QBarDataProxy7addRowsE5QListIS0_I12QBarDataItemEE(
    QBarDataProxy *self,
    const QList<QList<QBarDataItem>> *rows) {
  return self->addRows(*rows);
}

//  qsizetype QBarDataProxy::addRows(QBarDataArray rows, QStringList labels)
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZN13QBarDataProxy7addRowsE5QListIS0_I12QBarDataItemEES0_I7QStringE(
    QBarDataProxy *self,
    const QList<QList<QBarDataItem>> *rows,
    const QList<QString> *labels) {
  return self->addRows(*rows, *labels);
}

//  void QBarDataProxy::insertRows(qsizetype rowIndex, QBarDataArray rows)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QBarDataProxy10insertRowsEx5QListIS0_I12QBarDataItemEE(
    QBarDataProxy *self,
    qsizetype rowIndex,
    const QList<QList<QBarDataItem>> *rows) {
  self->insertRows(rowIndex, *rows);
}

//  void QBarDataProxy::insertRows(qsizetype rowIndex, QBarDataArray rows,
//      QStringList labels)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QBarDataProxy10insertRowsEx5QListIS0_I12QBarDataItemEES0_I7QStringE(
    QBarDataProxy *self,
    qsizetype rowIndex,
    const QList<QList<QBarDataItem>> *rows,
    const QList<QString> *labels) {
  self->insertRows(rowIndex, *rows, *labels);
}

//  void QBarDataProxy::seriesChanged(QBar3DSeries *series)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QBarDataProxy13seriesChangedEP12QBar3DSeries(
    QBarDataProxy *self,
    QBar3DSeries *series) {
  self->seriesChanged(series);
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_bars3d))
