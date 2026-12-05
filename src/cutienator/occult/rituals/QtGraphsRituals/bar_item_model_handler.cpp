//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphs/6.12.0/QtGraphs/private/baritemmodelhandler_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtGraphs/qgraphsglobal.h>
#include <QtGraphs/6.12.0/QtGraphs/private/qgraphsglobal_p.h>
#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_bars3d))
#include <QtGraphs/6.12.0/QtGraphs/private/qgraphsglobal_p.h>
#include <QtGraphs/QtGraphs>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGraphs/6.12.0/QtGraphs/private/baritemmodelhandler_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qabstractitemmodel.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A BarItemModelHandler that Python can take functions over in. Every BarItemModelHandler
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteBarItemModelHandlerCall0)(const void *, const QModelIndex *, const QModelIndex *, const QList<int> *, int *);
typedef void (*CuteBarItemModelHandlerCall1)(const void *, int *);
typedef void (*CuteBarItemModelHandlerCall2)(const void *, QAbstractItemModel *, int *);
typedef void * (*CuteBarItemModelHandlerCall3)(const void *, int *);
typedef void (*CuteBarItemModelHandlerCall4)(const void *, const QModelIndex *, int, int, int *);
typedef void (*CuteBarItemModelHandlerCall5)(const void *, const QModelIndex *, int, int, const QModelIndex *, int, int *);
typedef void (*CuteBarItemModelHandlerCall6)(const void *, const QModelIndex *, int, int, int *);
typedef void (*CuteBarItemModelHandlerCall7)(const void *, const QList<QPersistentModelIndex> *, int, int *);
typedef void (*CuteBarItemModelHandlerCall8)(const void *, int *);
typedef void (*CuteBarItemModelHandlerCall9)(const void *, const QModelIndex *, int, int, int *);
typedef void (*CuteBarItemModelHandlerCall10)(const void *, const QModelIndex *, int, int, const QModelIndex *, int, int *);
typedef void (*CuteBarItemModelHandlerCall11)(const void *, const QModelIndex *, int, int, int *);
typedef void (*CuteBarItemModelHandlerCall12)(const void *, int *);
typedef void (*CuteBarItemModelHandlerCall13)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteBarItemModelHandlerCall14)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteBarItemModelHandlerCall15)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteBarItemModelHandlerCall16)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteBarItemModelHandlerCall17)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteBarItemModelHandlerCall18)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteBarItemModelHandlerCall19)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteBarItemModelHandlerCall20)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteBarItemModelHandler : public BarItemModelHandler {
public:
  using BarItemModelHandler::BarItemModelHandler;
  void *taken[21] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN24AbstractItemModelHandler17handleDataChangedERK11QModelIndexS2_RK5QListIiE")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN24AbstractItemModelHandler12resolveModelEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN24AbstractItemModelHandler12setItemModelEP18QAbstractItemModel")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK24AbstractItemModelHandler9itemModelEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN24AbstractItemModelHandler21handleColumnsInsertedERK11QModelIndexii")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN24AbstractItemModelHandler18handleColumnsMovedERK11QModelIndexiiS2_i")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN24AbstractItemModelHandler20handleColumnsRemovedERK11QModelIndexii")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN24AbstractItemModelHandler19handleLayoutChangedERK5QListI21QPersistentModelIndexEN18QAbstractItemModel16LayoutChangeHintE")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN24AbstractItemModelHandler16handleModelResetEv")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN24AbstractItemModelHandler18handleRowsInsertedERK11QModelIndexii")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN24AbstractItemModelHandler15handleRowsMovedERK11QModelIndexiiS2_i")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN24AbstractItemModelHandler17handleRowsRemovedERK11QModelIndexii")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN24AbstractItemModelHandler20handleMappingChangedEv")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN24AbstractItemModelHandler20handlePendingResolveEv")) {
      taken[13] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[14] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[15] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[16] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[17] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[18] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[19] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[20] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  void BarItemModelHandler::handleDataChanged(const QModelIndex
  //      &topLeft, const QModelIndex &bottomRight, const QList<int>
  //      &roles)
  void handleDataChanged(
      const QModelIndex &topLeft,
      const QModelIndex &bottomRight,
      const QList<int> &roles) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteBarItemModelHandlerCall0 cuteCall = reinterpret_cast<CuteBarItemModelHandlerCall0>(taken[0]);
      cuteCall(this, &topLeft, &bottomRight, &roles, &cuteHandled);
      if (cuteHandled) return;
    }
    BarItemModelHandler::handleDataChanged(topLeft, bottomRight, roles);
  }

  //  void BarItemModelHandler::resolveModel()
  void resolveModel() override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteBarItemModelHandlerCall1 cuteCall = reinterpret_cast<CuteBarItemModelHandlerCall1>(taken[1]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    BarItemModelHandler::resolveModel();
  }

  //  void AbstractItemModelHandler::setItemModel(QAbstractItemModel
  //      *itemModel)
  void setItemModel(QAbstractItemModel *itemModel) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteBarItemModelHandlerCall2 cuteCall = reinterpret_cast<CuteBarItemModelHandlerCall2>(taken[2]);
      cuteCall(this, itemModel, &cuteHandled);
      if (cuteHandled) return;
    }
    AbstractItemModelHandler::setItemModel(itemModel);
  }

  //  QAbstractItemModel *AbstractItemModelHandler::itemModel() const
  QAbstractItemModel *itemModel() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteBarItemModelHandlerCall3 cuteCall = reinterpret_cast<CuteBarItemModelHandlerCall3>(taken[3]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAbstractItemModel *>(cuteGiven);
    }
    return AbstractItemModelHandler::itemModel();
  }

  //  void AbstractItemModelHandler::handleColumnsInserted(const
  //      QModelIndex &parent, int start, int end)
  void handleColumnsInserted(
      const QModelIndex &parent,
      int start,
      int end) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteBarItemModelHandlerCall4 cuteCall = reinterpret_cast<CuteBarItemModelHandlerCall4>(taken[4]);
      cuteCall(this, &parent, start, end, &cuteHandled);
      if (cuteHandled) return;
    }
    AbstractItemModelHandler::handleColumnsInserted(parent, start, end);
  }

  //  void AbstractItemModelHandler::handleColumnsMoved(const QModelIndex
  //      &sourceParent, int sourceStart, int sourceEnd, const QModelIndex
  //      &destinationParent, int destinationColumn)
  void handleColumnsMoved(
      const QModelIndex &sourceParent,
      int sourceStart,
      int sourceEnd,
      const QModelIndex &destinationParent,
      int destinationColumn) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteBarItemModelHandlerCall5 cuteCall = reinterpret_cast<CuteBarItemModelHandlerCall5>(taken[5]);
      cuteCall(this, &sourceParent, sourceStart, sourceEnd, &destinationParent, destinationColumn, &cuteHandled);
      if (cuteHandled) return;
    }
    AbstractItemModelHandler::handleColumnsMoved(sourceParent, sourceStart, sourceEnd, destinationParent, destinationColumn);
  }

  //  void AbstractItemModelHandler::handleColumnsRemoved(const QModelIndex
  //      &parent, int start, int end)
  void handleColumnsRemoved(
      const QModelIndex &parent,
      int start,
      int end) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteBarItemModelHandlerCall6 cuteCall = reinterpret_cast<CuteBarItemModelHandlerCall6>(taken[6]);
      cuteCall(this, &parent, start, end, &cuteHandled);
      if (cuteHandled) return;
    }
    AbstractItemModelHandler::handleColumnsRemoved(parent, start, end);
  }

  //  void AbstractItemModelHandler::handleLayoutChanged(const
  //      QList<QPersistentModelIndex> &parents,
  //      QAbstractItemModel::LayoutChangeHint hint)
  void handleLayoutChanged(
      const QList<QPersistentModelIndex> &parents,
      QAbstractItemModel::LayoutChangeHint hint) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteBarItemModelHandlerCall7 cuteCall = reinterpret_cast<CuteBarItemModelHandlerCall7>(taken[7]);
      cuteCall(this, &parents, static_cast<int>(hint), &cuteHandled);
      if (cuteHandled) return;
    }
    AbstractItemModelHandler::handleLayoutChanged(parents, hint);
  }

  //  void AbstractItemModelHandler::handleModelReset()
  void handleModelReset() override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteBarItemModelHandlerCall8 cuteCall = reinterpret_cast<CuteBarItemModelHandlerCall8>(taken[8]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    AbstractItemModelHandler::handleModelReset();
  }

  //  void AbstractItemModelHandler::handleRowsInserted(const QModelIndex
  //      &parent, int start, int end)
  void handleRowsInserted(
      const QModelIndex &parent,
      int start,
      int end) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteBarItemModelHandlerCall9 cuteCall = reinterpret_cast<CuteBarItemModelHandlerCall9>(taken[9]);
      cuteCall(this, &parent, start, end, &cuteHandled);
      if (cuteHandled) return;
    }
    AbstractItemModelHandler::handleRowsInserted(parent, start, end);
  }

  //  void AbstractItemModelHandler::handleRowsMoved(const QModelIndex
  //      &sourceParent, int sourceStart, int sourceEnd, const QModelIndex
  //      &destinationParent, int destinationRow)
  void handleRowsMoved(
      const QModelIndex &sourceParent,
      int sourceStart,
      int sourceEnd,
      const QModelIndex &destinationParent,
      int destinationRow) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteBarItemModelHandlerCall10 cuteCall = reinterpret_cast<CuteBarItemModelHandlerCall10>(taken[10]);
      cuteCall(this, &sourceParent, sourceStart, sourceEnd, &destinationParent, destinationRow, &cuteHandled);
      if (cuteHandled) return;
    }
    AbstractItemModelHandler::handleRowsMoved(sourceParent, sourceStart, sourceEnd, destinationParent, destinationRow);
  }

  //  void AbstractItemModelHandler::handleRowsRemoved(const QModelIndex
  //      &parent, int start, int end)
  void handleRowsRemoved(
      const QModelIndex &parent,
      int start,
      int end) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteBarItemModelHandlerCall11 cuteCall = reinterpret_cast<CuteBarItemModelHandlerCall11>(taken[11]);
      cuteCall(this, &parent, start, end, &cuteHandled);
      if (cuteHandled) return;
    }
    AbstractItemModelHandler::handleRowsRemoved(parent, start, end);
  }

  //  void AbstractItemModelHandler::handleMappingChanged()
  void handleMappingChanged() override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteBarItemModelHandlerCall12 cuteCall = reinterpret_cast<CuteBarItemModelHandlerCall12>(taken[12]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    AbstractItemModelHandler::handleMappingChanged();
  }

  //  void AbstractItemModelHandler::handlePendingResolve()
  void handlePendingResolve() override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteBarItemModelHandlerCall13 cuteCall = reinterpret_cast<CuteBarItemModelHandlerCall13>(taken[13]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    AbstractItemModelHandler::handlePendingResolve();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteBarItemModelHandlerCall14 cuteCall = reinterpret_cast<CuteBarItemModelHandlerCall14>(taken[14]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteBarItemModelHandlerCall15 cuteCall = reinterpret_cast<CuteBarItemModelHandlerCall15>(taken[15]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteBarItemModelHandlerCall16 cuteCall = reinterpret_cast<CuteBarItemModelHandlerCall16>(taken[16]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteBarItemModelHandlerCall17 cuteCall = reinterpret_cast<CuteBarItemModelHandlerCall17>(taken[17]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteBarItemModelHandlerCall18 cuteCall = reinterpret_cast<CuteBarItemModelHandlerCall18>(taken[18]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteBarItemModelHandlerCall19 cuteCall = reinterpret_cast<CuteBarItemModelHandlerCall19>(taken[19]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteBarItemModelHandlerCall20 cuteCall = reinterpret_cast<CuteBarItemModelHandlerCall20>(taken[20]);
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

  const QMetaObject *metaObject() const override {
    return cuteClassMeta ? cuteClassMeta : BarItemModelHandler::metaObject();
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
    return BarItemModelHandler::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *BarItemModelHandler::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK19BarItemModelHandler10metaObjectEv(
    const BarItemModelHandler *self) {
  return self->metaObject();
}

//  void *BarItemModelHandler::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN19BarItemModelHandler11qt_metacastEPKc(
    BarItemModelHandler *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int BarItemModelHandler::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN19BarItemModelHandler11qt_metacallEN11QMetaObject4CallEiPPv(
    BarItemModelHandler *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  BarItemModelHandler::~BarItemModelHandler()
extern "C" Q_DECL_EXPORT
void ritual_ZN19BarItemModelHandlerD1Ev(BarItemModelHandler *self) {
  delete self;
}

//  void BarItemModelHandler::handleDataChanged(const QModelIndex &topLeft,
//      const QModelIndex &bottomRight, const QList<int> &roles)
extern "C" Q_DECL_EXPORT
void ritual_ZN19BarItemModelHandler17handleDataChangedERK11QModelIndexS2_RK5QListIiE(
    BarItemModelHandler *self,
    const QModelIndex *topLeft,
    const QModelIndex *bottomRight,
    const QList<int> *roles) {
  self->handleDataChanged(*topLeft, *bottomRight, *roles);
}

//  void BarItemModelHandler::resolveModel()
extern "C" Q_DECL_EXPORT
void ritual_ZN19BarItemModelHandler12resolveModelEv(
    BarItemModelHandler *self) {
  self->resolveModel();
}

//  a Python function taken by a CuteBarItemModelHandler, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_BarItemModelHandler(
    BarItemModelHandler *self,
    const char *key,
    void *call) {
  return static_cast<CuteBarItemModelHandler *>(self)->take(key, call);
}

//  the method list moc wrote for BarItemModelHandler, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_BarItemModelHandler() {
  return &BarItemModelHandler::staticMetaObject;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_bars3d))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_bars3d))
#include <QtCore/qregularexpression.h>
#include <QtCore/qstring.h>

//  reads the data member QItemModelBarDataProxy *
//      BarItemModelHandler::m_proxy
extern "C" Q_DECL_EXPORT
QItemModelBarDataProxy *ritual_get_19BarItemModelHandler7m_proxy(
    BarItemModelHandler *self) {
  return self->m_proxy;
}

//  writes the data member QItemModelBarDataProxy *
//      BarItemModelHandler::m_proxy
extern "C" Q_DECL_EXPORT
void ritual_set_19BarItemModelHandler7m_proxy(
    BarItemModelHandler *self,
    QItemModelBarDataProxy *value) {
  self->m_proxy = value;
}

//  reads the data member qsizetype BarItemModelHandler::m_columnCount
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_19BarItemModelHandler13m_columnCount(
    BarItemModelHandler *self) {
  return self->m_columnCount;
}

//  writes the data member qsizetype BarItemModelHandler::m_columnCount
extern "C" Q_DECL_EXPORT
void ritual_set_19BarItemModelHandler13m_columnCount(
    BarItemModelHandler *self,
    qsizetype value) {
  self->m_columnCount = value;
}

//  reads the data member int BarItemModelHandler::m_valueRole
extern "C" Q_DECL_EXPORT
int ritual_get_19BarItemModelHandler11m_valueRole(
    BarItemModelHandler *self) {
  return self->m_valueRole;
}

//  writes the data member int BarItemModelHandler::m_valueRole
extern "C" Q_DECL_EXPORT
void ritual_set_19BarItemModelHandler11m_valueRole(
    BarItemModelHandler *self,
    int value) {
  self->m_valueRole = value;
}

//  reads the data member int BarItemModelHandler::m_rotationRole
extern "C" Q_DECL_EXPORT
int ritual_get_19BarItemModelHandler14m_rotationRole(
    BarItemModelHandler *self) {
  return self->m_rotationRole;
}

//  writes the data member int BarItemModelHandler::m_rotationRole
extern "C" Q_DECL_EXPORT
void ritual_set_19BarItemModelHandler14m_rotationRole(
    BarItemModelHandler *self,
    int value) {
  self->m_rotationRole = value;
}

//  reads the data member QRegularExpression
//      BarItemModelHandler::m_valuePattern
extern "C" Q_DECL_EXPORT
QRegularExpression *ritual_get_19BarItemModelHandler14m_valuePattern(
    BarItemModelHandler *self) {
  return &self->m_valuePattern;
}

//  writes the data member QRegularExpression
//      BarItemModelHandler::m_valuePattern
extern "C" Q_DECL_EXPORT
void ritual_set_19BarItemModelHandler14m_valuePattern(
    BarItemModelHandler *self,
    const QRegularExpression *value) {
  self->m_valuePattern = *value;
}

//  reads the data member QRegularExpression
//      BarItemModelHandler::m_rotationPattern
extern "C" Q_DECL_EXPORT
QRegularExpression *ritual_get_19BarItemModelHandler17m_rotationPattern(
    BarItemModelHandler *self) {
  return &self->m_rotationPattern;
}

//  writes the data member QRegularExpression
//      BarItemModelHandler::m_rotationPattern
extern "C" Q_DECL_EXPORT
void ritual_set_19BarItemModelHandler17m_rotationPattern(
    BarItemModelHandler *self,
    const QRegularExpression *value) {
  self->m_rotationPattern = *value;
}

//  reads the data member QString BarItemModelHandler::m_valueReplace
extern "C" Q_DECL_EXPORT
QString *ritual_get_19BarItemModelHandler14m_valueReplace(
    BarItemModelHandler *self) {
  return new QString(self->m_valueReplace);
}

//  writes the data member QString BarItemModelHandler::m_valueReplace
extern "C" Q_DECL_EXPORT
void ritual_set_19BarItemModelHandler14m_valueReplace(
    BarItemModelHandler *self,
    const QString *value) {
  self->m_valueReplace = *value;
}

//  reads the data member QString BarItemModelHandler::m_rotationReplace
extern "C" Q_DECL_EXPORT
QString *ritual_get_19BarItemModelHandler17m_rotationReplace(
    BarItemModelHandler *self) {
  return new QString(self->m_rotationReplace);
}

//  writes the data member QString BarItemModelHandler::m_rotationReplace
extern "C" Q_DECL_EXPORT
void ritual_set_19BarItemModelHandler17m_rotationReplace(
    BarItemModelHandler *self,
    const QString *value) {
  self->m_rotationReplace = *value;
}

//  reads the data member bool BarItemModelHandler::m_haveValuePattern
extern "C" Q_DECL_EXPORT
bool ritual_get_19BarItemModelHandler18m_haveValuePattern(
    BarItemModelHandler *self) {
  return self->m_haveValuePattern;
}

//  writes the data member bool BarItemModelHandler::m_haveValuePattern
extern "C" Q_DECL_EXPORT
void ritual_set_19BarItemModelHandler18m_haveValuePattern(
    BarItemModelHandler *self,
    bool value) {
  self->m_haveValuePattern = value;
}

//  reads the data member bool BarItemModelHandler::m_haveRotationPattern
extern "C" Q_DECL_EXPORT
bool ritual_get_19BarItemModelHandler21m_haveRotationPattern(
    BarItemModelHandler *self) {
  return self->m_haveRotationPattern;
}

//  writes the data member bool BarItemModelHandler::m_haveRotationPattern
extern "C" Q_DECL_EXPORT
void ritual_set_19BarItemModelHandler21m_haveRotationPattern(
    BarItemModelHandler *self,
    bool value) {
  self->m_haveRotationPattern = value;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_bars3d))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qlist.h>

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_bars3d))

//  reads the data member QBarDataArray BarItemModelHandler::m_proxyArray
extern "C" Q_DECL_EXPORT
QList<QList<QBarDataItem>> *ritual_get_19BarItemModelHandler12m_proxyArray(
    BarItemModelHandler *self) {
  return &self->m_proxyArray;
}

//  writes the data member QBarDataArray BarItemModelHandler::m_proxyArray
extern "C" Q_DECL_EXPORT
void ritual_set_19BarItemModelHandler12m_proxyArray(
    BarItemModelHandler *self,
    const QList<QList<QBarDataItem>> *value) {
  self->m_proxyArray = *value;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_bars3d))
