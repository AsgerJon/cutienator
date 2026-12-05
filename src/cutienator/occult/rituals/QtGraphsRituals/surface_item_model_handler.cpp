//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphs/6.12.0/QtGraphs/private/surfaceitemmodelhandler_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtGraphs/qgraphsglobal.h>
#include <QtGraphs/6.12.0/QtGraphs/private/qgraphsglobal_p.h>
#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_surface3d))
#include <QtGraphs/6.12.0/QtGraphs/private/qgraphsglobal_p.h>
#include <QtGraphs/QtGraphs>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGraphs/6.12.0/QtGraphs/private/surfaceitemmodelhandler_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qabstractitemmodel.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A SurfaceItemModelHandler that Python can take functions over in. Every SurfaceItemModelHandler
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteSurfaceItemModelHandlerCall0)(const void *, const QModelIndex *, const QModelIndex *, const QList<int> *, int *);
typedef void (*CuteSurfaceItemModelHandlerCall1)(const void *, int *);
typedef void (*CuteSurfaceItemModelHandlerCall2)(const void *, QAbstractItemModel *, int *);
typedef void * (*CuteSurfaceItemModelHandlerCall3)(const void *, int *);
typedef void (*CuteSurfaceItemModelHandlerCall4)(const void *, const QModelIndex *, int, int, int *);
typedef void (*CuteSurfaceItemModelHandlerCall5)(const void *, const QModelIndex *, int, int, const QModelIndex *, int, int *);
typedef void (*CuteSurfaceItemModelHandlerCall6)(const void *, const QModelIndex *, int, int, int *);
typedef void (*CuteSurfaceItemModelHandlerCall7)(const void *, const QList<QPersistentModelIndex> *, int, int *);
typedef void (*CuteSurfaceItemModelHandlerCall8)(const void *, int *);
typedef void (*CuteSurfaceItemModelHandlerCall9)(const void *, const QModelIndex *, int, int, int *);
typedef void (*CuteSurfaceItemModelHandlerCall10)(const void *, const QModelIndex *, int, int, const QModelIndex *, int, int *);
typedef void (*CuteSurfaceItemModelHandlerCall11)(const void *, const QModelIndex *, int, int, int *);
typedef void (*CuteSurfaceItemModelHandlerCall12)(const void *, int *);
typedef void (*CuteSurfaceItemModelHandlerCall13)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteSurfaceItemModelHandlerCall14)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteSurfaceItemModelHandlerCall15)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteSurfaceItemModelHandlerCall16)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteSurfaceItemModelHandlerCall17)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteSurfaceItemModelHandlerCall18)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteSurfaceItemModelHandlerCall19)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteSurfaceItemModelHandlerCall20)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteSurfaceItemModelHandler : public SurfaceItemModelHandler {
public:
  using SurfaceItemModelHandler::SurfaceItemModelHandler;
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

  //  void SurfaceItemModelHandler::handleDataChanged(const QModelIndex
  //      &topLeft, const QModelIndex &bottomRight, const QList<int>
  //      &roles)
  void handleDataChanged(
      const QModelIndex &topLeft,
      const QModelIndex &bottomRight,
      const QList<int> &roles) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteSurfaceItemModelHandlerCall0 cuteCall = reinterpret_cast<CuteSurfaceItemModelHandlerCall0>(taken[0]);
      cuteCall(this, &topLeft, &bottomRight, &roles, &cuteHandled);
      if (cuteHandled) return;
    }
    SurfaceItemModelHandler::handleDataChanged(topLeft, bottomRight, roles);
  }

  //  void SurfaceItemModelHandler::resolveModel()
  void resolveModel() override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteSurfaceItemModelHandlerCall1 cuteCall = reinterpret_cast<CuteSurfaceItemModelHandlerCall1>(taken[1]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    SurfaceItemModelHandler::resolveModel();
  }

  //  void AbstractItemModelHandler::setItemModel(QAbstractItemModel
  //      *itemModel)
  void setItemModel(QAbstractItemModel *itemModel) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteSurfaceItemModelHandlerCall2 cuteCall = reinterpret_cast<CuteSurfaceItemModelHandlerCall2>(taken[2]);
      cuteCall(this, itemModel, &cuteHandled);
      if (cuteHandled) return;
    }
    AbstractItemModelHandler::setItemModel(itemModel);
  }

  //  QAbstractItemModel *AbstractItemModelHandler::itemModel() const
  QAbstractItemModel *itemModel() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteSurfaceItemModelHandlerCall3 cuteCall = reinterpret_cast<CuteSurfaceItemModelHandlerCall3>(taken[3]);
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
      CuteSurfaceItemModelHandlerCall4 cuteCall = reinterpret_cast<CuteSurfaceItemModelHandlerCall4>(taken[4]);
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
      CuteSurfaceItemModelHandlerCall5 cuteCall = reinterpret_cast<CuteSurfaceItemModelHandlerCall5>(taken[5]);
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
      CuteSurfaceItemModelHandlerCall6 cuteCall = reinterpret_cast<CuteSurfaceItemModelHandlerCall6>(taken[6]);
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
      CuteSurfaceItemModelHandlerCall7 cuteCall = reinterpret_cast<CuteSurfaceItemModelHandlerCall7>(taken[7]);
      cuteCall(this, &parents, static_cast<int>(hint), &cuteHandled);
      if (cuteHandled) return;
    }
    AbstractItemModelHandler::handleLayoutChanged(parents, hint);
  }

  //  void AbstractItemModelHandler::handleModelReset()
  void handleModelReset() override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteSurfaceItemModelHandlerCall8 cuteCall = reinterpret_cast<CuteSurfaceItemModelHandlerCall8>(taken[8]);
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
      CuteSurfaceItemModelHandlerCall9 cuteCall = reinterpret_cast<CuteSurfaceItemModelHandlerCall9>(taken[9]);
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
      CuteSurfaceItemModelHandlerCall10 cuteCall = reinterpret_cast<CuteSurfaceItemModelHandlerCall10>(taken[10]);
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
      CuteSurfaceItemModelHandlerCall11 cuteCall = reinterpret_cast<CuteSurfaceItemModelHandlerCall11>(taken[11]);
      cuteCall(this, &parent, start, end, &cuteHandled);
      if (cuteHandled) return;
    }
    AbstractItemModelHandler::handleRowsRemoved(parent, start, end);
  }

  //  void AbstractItemModelHandler::handleMappingChanged()
  void handleMappingChanged() override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteSurfaceItemModelHandlerCall12 cuteCall = reinterpret_cast<CuteSurfaceItemModelHandlerCall12>(taken[12]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    AbstractItemModelHandler::handleMappingChanged();
  }

  //  void AbstractItemModelHandler::handlePendingResolve()
  void handlePendingResolve() override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteSurfaceItemModelHandlerCall13 cuteCall = reinterpret_cast<CuteSurfaceItemModelHandlerCall13>(taken[13]);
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
      CuteSurfaceItemModelHandlerCall14 cuteCall = reinterpret_cast<CuteSurfaceItemModelHandlerCall14>(taken[14]);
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
      CuteSurfaceItemModelHandlerCall15 cuteCall = reinterpret_cast<CuteSurfaceItemModelHandlerCall15>(taken[15]);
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
      CuteSurfaceItemModelHandlerCall16 cuteCall = reinterpret_cast<CuteSurfaceItemModelHandlerCall16>(taken[16]);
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
      CuteSurfaceItemModelHandlerCall17 cuteCall = reinterpret_cast<CuteSurfaceItemModelHandlerCall17>(taken[17]);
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
      CuteSurfaceItemModelHandlerCall18 cuteCall = reinterpret_cast<CuteSurfaceItemModelHandlerCall18>(taken[18]);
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
      CuteSurfaceItemModelHandlerCall19 cuteCall = reinterpret_cast<CuteSurfaceItemModelHandlerCall19>(taken[19]);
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
      CuteSurfaceItemModelHandlerCall20 cuteCall = reinterpret_cast<CuteSurfaceItemModelHandlerCall20>(taken[20]);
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
    return cuteClassMeta ? cuteClassMeta : SurfaceItemModelHandler::metaObject();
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
    return SurfaceItemModelHandler::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *SurfaceItemModelHandler::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK23SurfaceItemModelHandler10metaObjectEv(
    const SurfaceItemModelHandler *self) {
  return self->metaObject();
}

//  void *SurfaceItemModelHandler::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN23SurfaceItemModelHandler11qt_metacastEPKc(
    SurfaceItemModelHandler *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int SurfaceItemModelHandler::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN23SurfaceItemModelHandler11qt_metacallEN11QMetaObject4CallEiPPv(
    SurfaceItemModelHandler *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  SurfaceItemModelHandler::~SurfaceItemModelHandler()
extern "C" Q_DECL_EXPORT
void ritual_ZN23SurfaceItemModelHandlerD1Ev(SurfaceItemModelHandler *self) {
  delete self;
}

//  void SurfaceItemModelHandler::handleDataChanged(const QModelIndex
//      &topLeft, const QModelIndex &bottomRight, const QList<int> &roles)
extern "C" Q_DECL_EXPORT
void ritual_ZN23SurfaceItemModelHandler17handleDataChangedERK11QModelIndexS2_RK5QListIiE(
    SurfaceItemModelHandler *self,
    const QModelIndex *topLeft,
    const QModelIndex *bottomRight,
    const QList<int> *roles) {
  self->handleDataChanged(*topLeft, *bottomRight, *roles);
}

//  void SurfaceItemModelHandler::resolveModel()
extern "C" Q_DECL_EXPORT
void ritual_ZN23SurfaceItemModelHandler12resolveModelEv(
    SurfaceItemModelHandler *self) {
  self->resolveModel();
}

//  a Python function taken by a CuteSurfaceItemModelHandler, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_SurfaceItemModelHandler(
    SurfaceItemModelHandler *self,
    const char *key,
    void *call) {
  return static_cast<CuteSurfaceItemModelHandler *>(self)->take(key, call);
}

//  the method list moc wrote for SurfaceItemModelHandler, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_SurfaceItemModelHandler() {
  return &SurfaceItemModelHandler::staticMetaObject;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_surface3d))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_surface3d))
#include <QtCore/qregularexpression.h>
#include <QtCore/qstring.h>

//  reads the data member QItemModelSurfaceDataProxy *
//      SurfaceItemModelHandler::m_proxy
extern "C" Q_DECL_EXPORT
QItemModelSurfaceDataProxy *ritual_get_23SurfaceItemModelHandler7m_proxy(
    SurfaceItemModelHandler *self) {
  return self->m_proxy;
}

//  writes the data member QItemModelSurfaceDataProxy *
//      SurfaceItemModelHandler::m_proxy
extern "C" Q_DECL_EXPORT
void ritual_set_23SurfaceItemModelHandler7m_proxy(
    SurfaceItemModelHandler *self,
    QItemModelSurfaceDataProxy *value) {
  self->m_proxy = value;
}

//  reads the data member int SurfaceItemModelHandler::m_xPosRole
extern "C" Q_DECL_EXPORT
int ritual_get_23SurfaceItemModelHandler10m_xPosRole(
    SurfaceItemModelHandler *self) {
  return self->m_xPosRole;
}

//  writes the data member int SurfaceItemModelHandler::m_xPosRole
extern "C" Q_DECL_EXPORT
void ritual_set_23SurfaceItemModelHandler10m_xPosRole(
    SurfaceItemModelHandler *self,
    int value) {
  self->m_xPosRole = value;
}

//  reads the data member int SurfaceItemModelHandler::m_yPosRole
extern "C" Q_DECL_EXPORT
int ritual_get_23SurfaceItemModelHandler10m_yPosRole(
    SurfaceItemModelHandler *self) {
  return self->m_yPosRole;
}

//  writes the data member int SurfaceItemModelHandler::m_yPosRole
extern "C" Q_DECL_EXPORT
void ritual_set_23SurfaceItemModelHandler10m_yPosRole(
    SurfaceItemModelHandler *self,
    int value) {
  self->m_yPosRole = value;
}

//  reads the data member int SurfaceItemModelHandler::m_zPosRole
extern "C" Q_DECL_EXPORT
int ritual_get_23SurfaceItemModelHandler10m_zPosRole(
    SurfaceItemModelHandler *self) {
  return self->m_zPosRole;
}

//  writes the data member int SurfaceItemModelHandler::m_zPosRole
extern "C" Q_DECL_EXPORT
void ritual_set_23SurfaceItemModelHandler10m_zPosRole(
    SurfaceItemModelHandler *self,
    int value) {
  self->m_zPosRole = value;
}

//  reads the data member QRegularExpression
//      SurfaceItemModelHandler::m_xPosPattern
extern "C" Q_DECL_EXPORT
QRegularExpression *ritual_get_23SurfaceItemModelHandler13m_xPosPattern(
    SurfaceItemModelHandler *self) {
  return &self->m_xPosPattern;
}

//  writes the data member QRegularExpression
//      SurfaceItemModelHandler::m_xPosPattern
extern "C" Q_DECL_EXPORT
void ritual_set_23SurfaceItemModelHandler13m_xPosPattern(
    SurfaceItemModelHandler *self,
    const QRegularExpression *value) {
  self->m_xPosPattern = *value;
}

//  reads the data member QRegularExpression
//      SurfaceItemModelHandler::m_yPosPattern
extern "C" Q_DECL_EXPORT
QRegularExpression *ritual_get_23SurfaceItemModelHandler13m_yPosPattern(
    SurfaceItemModelHandler *self) {
  return &self->m_yPosPattern;
}

//  writes the data member QRegularExpression
//      SurfaceItemModelHandler::m_yPosPattern
extern "C" Q_DECL_EXPORT
void ritual_set_23SurfaceItemModelHandler13m_yPosPattern(
    SurfaceItemModelHandler *self,
    const QRegularExpression *value) {
  self->m_yPosPattern = *value;
}

//  reads the data member QRegularExpression
//      SurfaceItemModelHandler::m_zPosPattern
extern "C" Q_DECL_EXPORT
QRegularExpression *ritual_get_23SurfaceItemModelHandler13m_zPosPattern(
    SurfaceItemModelHandler *self) {
  return &self->m_zPosPattern;
}

//  writes the data member QRegularExpression
//      SurfaceItemModelHandler::m_zPosPattern
extern "C" Q_DECL_EXPORT
void ritual_set_23SurfaceItemModelHandler13m_zPosPattern(
    SurfaceItemModelHandler *self,
    const QRegularExpression *value) {
  self->m_zPosPattern = *value;
}

//  reads the data member QString SurfaceItemModelHandler::m_xPosReplace
extern "C" Q_DECL_EXPORT
QString *ritual_get_23SurfaceItemModelHandler13m_xPosReplace(
    SurfaceItemModelHandler *self) {
  return new QString(self->m_xPosReplace);
}

//  writes the data member QString SurfaceItemModelHandler::m_xPosReplace
extern "C" Q_DECL_EXPORT
void ritual_set_23SurfaceItemModelHandler13m_xPosReplace(
    SurfaceItemModelHandler *self,
    const QString *value) {
  self->m_xPosReplace = *value;
}

//  reads the data member QString SurfaceItemModelHandler::m_yPosReplace
extern "C" Q_DECL_EXPORT
QString *ritual_get_23SurfaceItemModelHandler13m_yPosReplace(
    SurfaceItemModelHandler *self) {
  return new QString(self->m_yPosReplace);
}

//  writes the data member QString SurfaceItemModelHandler::m_yPosReplace
extern "C" Q_DECL_EXPORT
void ritual_set_23SurfaceItemModelHandler13m_yPosReplace(
    SurfaceItemModelHandler *self,
    const QString *value) {
  self->m_yPosReplace = *value;
}

//  reads the data member QString SurfaceItemModelHandler::m_zPosReplace
extern "C" Q_DECL_EXPORT
QString *ritual_get_23SurfaceItemModelHandler13m_zPosReplace(
    SurfaceItemModelHandler *self) {
  return new QString(self->m_zPosReplace);
}

//  writes the data member QString SurfaceItemModelHandler::m_zPosReplace
extern "C" Q_DECL_EXPORT
void ritual_set_23SurfaceItemModelHandler13m_zPosReplace(
    SurfaceItemModelHandler *self,
    const QString *value) {
  self->m_zPosReplace = *value;
}

//  reads the data member bool SurfaceItemModelHandler::m_haveXPosPattern
extern "C" Q_DECL_EXPORT
bool ritual_get_23SurfaceItemModelHandler17m_haveXPosPattern(
    SurfaceItemModelHandler *self) {
  return self->m_haveXPosPattern;
}

//  writes the data member bool SurfaceItemModelHandler::m_haveXPosPattern
extern "C" Q_DECL_EXPORT
void ritual_set_23SurfaceItemModelHandler17m_haveXPosPattern(
    SurfaceItemModelHandler *self,
    bool value) {
  self->m_haveXPosPattern = value;
}

//  reads the data member bool SurfaceItemModelHandler::m_haveYPosPattern
extern "C" Q_DECL_EXPORT
bool ritual_get_23SurfaceItemModelHandler17m_haveYPosPattern(
    SurfaceItemModelHandler *self) {
  return self->m_haveYPosPattern;
}

//  writes the data member bool SurfaceItemModelHandler::m_haveYPosPattern
extern "C" Q_DECL_EXPORT
void ritual_set_23SurfaceItemModelHandler17m_haveYPosPattern(
    SurfaceItemModelHandler *self,
    bool value) {
  self->m_haveYPosPattern = value;
}

//  reads the data member bool SurfaceItemModelHandler::m_haveZPosPattern
extern "C" Q_DECL_EXPORT
bool ritual_get_23SurfaceItemModelHandler17m_haveZPosPattern(
    SurfaceItemModelHandler *self) {
  return self->m_haveZPosPattern;
}

//  writes the data member bool SurfaceItemModelHandler::m_haveZPosPattern
extern "C" Q_DECL_EXPORT
void ritual_set_23SurfaceItemModelHandler17m_haveZPosPattern(
    SurfaceItemModelHandler *self,
    bool value) {
  self->m_haveZPosPattern = value;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_surface3d))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qlist.h>

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_surface3d))

//  reads the data member QSurfaceDataArray
//      SurfaceItemModelHandler::m_proxyArray
extern "C" Q_DECL_EXPORT
QList<QList<QSurfaceDataItem>> *ritual_get_23SurfaceItemModelHandler12m_proxyArray(
    SurfaceItemModelHandler *self) {
  return &self->m_proxyArray;
}

//  writes the data member QSurfaceDataArray
//      SurfaceItemModelHandler::m_proxyArray
extern "C" Q_DECL_EXPORT
void ritual_set_23SurfaceItemModelHandler12m_proxyArray(
    SurfaceItemModelHandler *self,
    const QList<QList<QSurfaceDataItem>> *value) {
  self->m_proxyArray = *value;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_surface3d))
