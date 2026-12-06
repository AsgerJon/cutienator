//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphs/6.12.0/QtGraphs/private/abstractitemmodelhandler_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtGraphs/qgraphsglobal.h>
#include <QtGraphs/6.12.0/QtGraphs/private/qgraphsglobal_p.h>
#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))
#include <QtGraphs/6.12.0/QtGraphs/private/qgraphsglobal_p.h>
#include <QtGraphs/QtGraphs>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGraphs/6.12.0/QtGraphs/private/abstractitemmodelhandler_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qabstractitemmodel.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGraphs/private/abstractitemmodelhandler_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtgraphs/src/graphs3d/data/abstractitemmodelhandler.cpp, line 24, as _ZN24AbstractItemModelHandler12setItemModelEP18QAbstractItemModel
inline void AbstractItemModelHandler::setItemModel(QAbstractItemModel *itemModel)
{
    if (itemModel != m_itemModel.data()) {
        if (!m_itemModel.isNull())
            QObject::disconnect(m_itemModel, 0, this, 0);

        m_itemModel = itemModel;

        if (!m_itemModel.isNull()) {
            QObject::connect(m_itemModel.data(),
                             &QAbstractItemModel::columnsInserted,
                             this,
                             &AbstractItemModelHandler::handleColumnsInserted);
            QObject::connect(m_itemModel.data(),
                             &QAbstractItemModel::columnsMoved,
                             this,
                             &AbstractItemModelHandler::handleColumnsMoved);
            QObject::connect(m_itemModel.data(),
                             &QAbstractItemModel::columnsRemoved,
                             this,
                             &AbstractItemModelHandler::handleColumnsRemoved);
            QObject::connect(m_itemModel.data(),
                             &QAbstractItemModel::dataChanged,
                             this,
                             &AbstractItemModelHandler::handleDataChanged);
            QObject::connect(m_itemModel.data(),
                             &QAbstractItemModel::layoutChanged,
                             this,
                             &AbstractItemModelHandler::handleLayoutChanged);
            QObject::connect(m_itemModel.data(),
                             &QAbstractItemModel::modelReset,
                             this,
                             &AbstractItemModelHandler::handleModelReset);
            QObject::connect(m_itemModel.data(),
                             &QAbstractItemModel::rowsInserted,
                             this,
                             &AbstractItemModelHandler::handleRowsInserted);
            QObject::connect(m_itemModel.data(),
                             &QAbstractItemModel::rowsMoved,
                             this,
                             &AbstractItemModelHandler::handleRowsMoved);
            QObject::connect(m_itemModel.data(),
                             &QAbstractItemModel::rowsRemoved,
                             this,
                             &AbstractItemModelHandler::handleRowsRemoved);
        }
        if (!m_resolveTimer.isActive())
            m_resolveTimer.start(0);

        emit itemModelChanged(itemModel);
    }
}

//  from ../qtgraphs/src/graphs3d/data/abstractitemmodelhandler.cpp, line 77, as _ZNK24AbstractItemModelHandler9itemModelEv
inline QAbstractItemModel *AbstractItemModelHandler::itemModel() const
{
    return m_itemModel.data();
}

//  from ../qtgraphs/src/graphs3d/data/abstractitemmodelhandler.cpp, line 82, as _ZN24AbstractItemModelHandler21handleColumnsInsertedERK11QModelIndexii
inline void AbstractItemModelHandler::handleColumnsInserted(const QModelIndex &parent, int start, int end)
{
    Q_UNUSED(parent);
    Q_UNUSED(start);
    Q_UNUSED(end);

    // Manipulating columns changes all rows in proxies that map rows/columns
    // directly, and its effects are not clearly defined in others -> always do
    // full reset.
    if (!m_resolveTimer.isActive()) {
        m_fullReset = true;
        m_resolveTimer.start(0);
    }
}

//  from ../qtgraphs/src/graphs3d/data/abstractitemmodelhandler.cpp, line 97, as _ZN24AbstractItemModelHandler18handleColumnsMovedERK11QModelIndexiiS2_i
inline void AbstractItemModelHandler::handleColumnsMoved(const QModelIndex &sourceParent,
                                                  int sourceStart,
                                                  int sourceEnd,
                                                  const QModelIndex &destinationParent,
                                                  int destinationColumn)
{
    Q_UNUSED(sourceParent);
    Q_UNUSED(sourceStart);
    Q_UNUSED(sourceEnd);
    Q_UNUSED(destinationParent);
    Q_UNUSED(destinationColumn);

    // Manipulating columns changes all rows in proxies that map rows/columns
    // directly, and its effects are not clearly defined in others -> always do
    // full reset.
    if (!m_resolveTimer.isActive()) {
        m_fullReset = true;
        m_resolveTimer.start(0);
    }
}

//  from ../qtgraphs/src/graphs3d/data/abstractitemmodelhandler.cpp, line 118, as _ZN24AbstractItemModelHandler20handleColumnsRemovedERK11QModelIndexii
inline void AbstractItemModelHandler::handleColumnsRemoved(const QModelIndex &parent, int start, int end)
{
    Q_UNUSED(parent);
    Q_UNUSED(start);
    Q_UNUSED(end);

    // Manipulating columns changes all rows in proxies that map rows/columns
    // directly, and its effects are not clearly defined in others -> always do
    // full reset.
    if (!m_resolveTimer.isActive()) {
        m_fullReset = true;
        m_resolveTimer.start(0);
    }
}

//  from ../qtgraphs/src/graphs3d/data/abstractitemmodelhandler.cpp, line 163, as _ZN24AbstractItemModelHandler16handleModelResetEv
inline void AbstractItemModelHandler::handleModelReset()
{
    // Data cleared, reset array
    if (!m_resolveTimer.isActive()) {
        m_fullReset = true;
        m_resolveTimer.start(0);
    }
}

//  from ../qtgraphs/src/graphs3d/data/abstractitemmodelhandler.cpp, line 172, as _ZN24AbstractItemModelHandler18handleRowsInsertedERK11QModelIndexii
inline void AbstractItemModelHandler::handleRowsInserted(const QModelIndex &parent, int start, int end)
{
    Q_UNUSED(parent);
    Q_UNUSED(start);
    Q_UNUSED(end);

    // Default handling for rowsInserted is to do full reset, as it cannot be
    // optimized in a general case, where we do not know which row/column/index
    // the item model item actually ended up to in the proxy.
    if (!m_resolveTimer.isActive()) {
        m_fullReset = true;
        m_resolveTimer.start(0);
    }
}

//  from ../qtgraphs/src/graphs3d/data/abstractitemmodelhandler.cpp, line 187, as _ZN24AbstractItemModelHandler15handleRowsMovedERK11QModelIndexiiS2_i
inline void AbstractItemModelHandler::handleRowsMoved(const QModelIndex &sourceParent,
                                               int sourceStart,
                                               int sourceEnd,
                                               const QModelIndex &destinationParent,
                                               int destinationRow)
{
    Q_UNUSED(sourceParent);
    Q_UNUSED(sourceStart);
    Q_UNUSED(sourceEnd);
    Q_UNUSED(destinationParent);
    Q_UNUSED(destinationRow);

    // Default handling for rowsMoved is to do full reset, as it cannot be
    // optimized in a general case, where we do not know which row/column/index
    // the item model item actually ended up to in the proxy.
    if (!m_resolveTimer.isActive()) {
        m_fullReset = true;
        m_resolveTimer.start(0);
    }
}

//  from ../qtgraphs/src/graphs3d/data/abstractitemmodelhandler.cpp, line 208, as _ZN24AbstractItemModelHandler17handleRowsRemovedERK11QModelIndexii
inline void AbstractItemModelHandler::handleRowsRemoved(const QModelIndex &parent, int start, int end)
{
    Q_UNUSED(parent);
    Q_UNUSED(start);
    Q_UNUSED(end);

    // Default handling for rowsRemoved is to do full reset, as it cannot be
    // optimized in a general case, where we do not know which row/column/index
    // the item model item actually ended up to in the proxy.
    if (!m_resolveTimer.isActive()) {
        m_fullReset = true;
        m_resolveTimer.start(0);
    }
}

//  from ../qtgraphs/src/graphs3d/data/abstractitemmodelhandler.cpp, line 223, as _ZN24AbstractItemModelHandler20handleMappingChangedEv
inline void AbstractItemModelHandler::handleMappingChanged()
{
    if (!m_resolveTimer.isActive())
        m_resolveTimer.start(0);
}

//  from ../qtgraphs/src/graphs3d/data/abstractitemmodelhandler.cpp, line 229, as _ZN24AbstractItemModelHandler20handlePendingResolveEv
inline void AbstractItemModelHandler::handlePendingResolve()
{
    resolveModel();
    m_fullReset = false;
}

//  from ../qtgraphs/src/graphs3d/data/abstractitemmodelhandler.cpp, line 133, as _ZN24AbstractItemModelHandler17handleDataChangedERK11QModelIndexS2_RK5QListIiE
inline void AbstractItemModelHandler::handleDataChanged(const QModelIndex &topLeft,
                                                 const QModelIndex &bottomRight,
                                                 const QList<int> &roles)
{
    Q_UNUSED(topLeft);
    Q_UNUSED(bottomRight);
    Q_UNUSED(roles);

    // Default handling for dataChanged is to do full reset, as it cannot be
    // optimized in a general case, where we do not know which row/column/index
    // the item model item actually ended up to in the proxy.
    if (!m_resolveTimer.isActive()) {
        m_fullReset = true;
        m_resolveTimer.start(0);
    }
}

//  from ../qtgraphs/src/graphs3d/data/abstractitemmodelhandler.cpp, line 150, as _ZN24AbstractItemModelHandler19handleLayoutChangedERK5QListI21QPersistentModelIndexEN18QAbstractItemModel16LayoutChangeHintE
inline void AbstractItemModelHandler::handleLayoutChanged(const QList<QPersistentModelIndex> &parents,
                                                   QAbstractItemModel::LayoutChangeHint hint)
{
    Q_UNUSED(parents);
    Q_UNUSED(hint);

    // Resolve entire model if layout changes
    if (!m_resolveTimer.isActive()) {
        m_fullReset = true;
        m_resolveTimer.start(0);
    }
}
//  -----------------------------------------------------------------------

//  A AbstractItemModelHandler that Python can take functions over in. Every AbstractItemModelHandler
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteAbstractItemModelHandlerCall0)(const void *, QAbstractItemModel *, int *);
typedef void * (*CuteAbstractItemModelHandlerCall1)(const void *, int *);
typedef void (*CuteAbstractItemModelHandlerCall2)(const void *, const QModelIndex *, int, int, int *);
typedef void (*CuteAbstractItemModelHandlerCall3)(const void *, const QModelIndex *, int, int, const QModelIndex *, int, int *);
typedef void (*CuteAbstractItemModelHandlerCall4)(const void *, const QModelIndex *, int, int, int *);
typedef void (*CuteAbstractItemModelHandlerCall5)(const void *, const QModelIndex *, const QModelIndex *, const QList<int> *, int *);
typedef void (*CuteAbstractItemModelHandlerCall6)(const void *, const QList<QPersistentModelIndex> *, int, int *);
typedef void (*CuteAbstractItemModelHandlerCall7)(const void *, int *);
typedef void (*CuteAbstractItemModelHandlerCall8)(const void *, const QModelIndex *, int, int, int *);
typedef void (*CuteAbstractItemModelHandlerCall9)(const void *, const QModelIndex *, int, int, const QModelIndex *, int, int *);
typedef void (*CuteAbstractItemModelHandlerCall10)(const void *, const QModelIndex *, int, int, int *);
typedef void (*CuteAbstractItemModelHandlerCall11)(const void *, int *);
typedef void (*CuteAbstractItemModelHandlerCall12)(const void *, int *);
typedef void (*CuteAbstractItemModelHandlerCall13)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteAbstractItemModelHandlerCall14)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteAbstractItemModelHandlerCall15)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteAbstractItemModelHandlerCall16)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteAbstractItemModelHandlerCall17)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteAbstractItemModelHandlerCall18)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteAbstractItemModelHandlerCall19)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteAbstractItemModelHandlerCall20)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteAbstractItemModelHandler : public AbstractItemModelHandler {
public:
  using AbstractItemModelHandler::AbstractItemModelHandler;
  void *taken[21] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN24AbstractItemModelHandler12setItemModelEP18QAbstractItemModel")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK24AbstractItemModelHandler9itemModelEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN24AbstractItemModelHandler21handleColumnsInsertedERK11QModelIndexii")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN24AbstractItemModelHandler18handleColumnsMovedERK11QModelIndexiiS2_i")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN24AbstractItemModelHandler20handleColumnsRemovedERK11QModelIndexii")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN24AbstractItemModelHandler17handleDataChangedERK11QModelIndexS2_RK5QListIiE")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN24AbstractItemModelHandler19handleLayoutChangedERK5QListI21QPersistentModelIndexEN18QAbstractItemModel16LayoutChangeHintE")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN24AbstractItemModelHandler16handleModelResetEv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN24AbstractItemModelHandler18handleRowsInsertedERK11QModelIndexii")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN24AbstractItemModelHandler15handleRowsMovedERK11QModelIndexiiS2_i")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN24AbstractItemModelHandler17handleRowsRemovedERK11QModelIndexii")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN24AbstractItemModelHandler20handleMappingChangedEv")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN24AbstractItemModelHandler20handlePendingResolveEv")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN24AbstractItemModelHandler12resolveModelEv")) {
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

  //  void AbstractItemModelHandler::setItemModel(QAbstractItemModel
  //      *itemModel)
  void setItemModel(QAbstractItemModel *itemModel) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteAbstractItemModelHandlerCall0 cuteCall = reinterpret_cast<CuteAbstractItemModelHandlerCall0>(taken[0]);
      cuteCall(this, itemModel, &cuteHandled);
      if (cuteHandled) return;
    }
    AbstractItemModelHandler::setItemModel(itemModel);
  }

  //  QAbstractItemModel *AbstractItemModelHandler::itemModel() const
  QAbstractItemModel *itemModel() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteAbstractItemModelHandlerCall1 cuteCall = reinterpret_cast<CuteAbstractItemModelHandlerCall1>(taken[1]);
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
    if (taken[2]) {
      int cuteHandled = 0;
      CuteAbstractItemModelHandlerCall2 cuteCall = reinterpret_cast<CuteAbstractItemModelHandlerCall2>(taken[2]);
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
    if (taken[3]) {
      int cuteHandled = 0;
      CuteAbstractItemModelHandlerCall3 cuteCall = reinterpret_cast<CuteAbstractItemModelHandlerCall3>(taken[3]);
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
    if (taken[4]) {
      int cuteHandled = 0;
      CuteAbstractItemModelHandlerCall4 cuteCall = reinterpret_cast<CuteAbstractItemModelHandlerCall4>(taken[4]);
      cuteCall(this, &parent, start, end, &cuteHandled);
      if (cuteHandled) return;
    }
    AbstractItemModelHandler::handleColumnsRemoved(parent, start, end);
  }

  //  void AbstractItemModelHandler::handleDataChanged(const QModelIndex
  //      &topLeft, const QModelIndex &bottomRight, const QList<int>
  //      &roles)
  void handleDataChanged(
      const QModelIndex &topLeft,
      const QModelIndex &bottomRight,
      const QList<int> &roles) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteAbstractItemModelHandlerCall5 cuteCall = reinterpret_cast<CuteAbstractItemModelHandlerCall5>(taken[5]);
      cuteCall(this, &topLeft, &bottomRight, &roles, &cuteHandled);
      if (cuteHandled) return;
    }
    AbstractItemModelHandler::handleDataChanged(topLeft, bottomRight, roles);
  }

  //  void AbstractItemModelHandler::handleLayoutChanged(const
  //      QList<QPersistentModelIndex> &parents,
  //      QAbstractItemModel::LayoutChangeHint hint)
  void handleLayoutChanged(
      const QList<QPersistentModelIndex> &parents,
      QAbstractItemModel::LayoutChangeHint hint) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteAbstractItemModelHandlerCall6 cuteCall = reinterpret_cast<CuteAbstractItemModelHandlerCall6>(taken[6]);
      cuteCall(this, &parents, static_cast<int>(hint), &cuteHandled);
      if (cuteHandled) return;
    }
    AbstractItemModelHandler::handleLayoutChanged(parents, hint);
  }

  //  void AbstractItemModelHandler::handleModelReset()
  void handleModelReset() override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteAbstractItemModelHandlerCall7 cuteCall = reinterpret_cast<CuteAbstractItemModelHandlerCall7>(taken[7]);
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
    if (taken[8]) {
      int cuteHandled = 0;
      CuteAbstractItemModelHandlerCall8 cuteCall = reinterpret_cast<CuteAbstractItemModelHandlerCall8>(taken[8]);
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
    if (taken[9]) {
      int cuteHandled = 0;
      CuteAbstractItemModelHandlerCall9 cuteCall = reinterpret_cast<CuteAbstractItemModelHandlerCall9>(taken[9]);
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
    if (taken[10]) {
      int cuteHandled = 0;
      CuteAbstractItemModelHandlerCall10 cuteCall = reinterpret_cast<CuteAbstractItemModelHandlerCall10>(taken[10]);
      cuteCall(this, &parent, start, end, &cuteHandled);
      if (cuteHandled) return;
    }
    AbstractItemModelHandler::handleRowsRemoved(parent, start, end);
  }

  //  void AbstractItemModelHandler::handleMappingChanged()
  void handleMappingChanged() override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteAbstractItemModelHandlerCall11 cuteCall = reinterpret_cast<CuteAbstractItemModelHandlerCall11>(taken[11]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    AbstractItemModelHandler::handleMappingChanged();
  }

  //  void AbstractItemModelHandler::handlePendingResolve()
  void handlePendingResolve() override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteAbstractItemModelHandlerCall12 cuteCall = reinterpret_cast<CuteAbstractItemModelHandlerCall12>(taken[12]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    AbstractItemModelHandler::handlePendingResolve();
  }

  //  void AbstractItemModelHandler::resolveModel()
  void resolveModel() override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteAbstractItemModelHandlerCall13 cuteCall = reinterpret_cast<CuteAbstractItemModelHandlerCall13>(taken[13]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteAbstractItemModelHandlerCall14 cuteCall = reinterpret_cast<CuteAbstractItemModelHandlerCall14>(taken[14]);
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
      CuteAbstractItemModelHandlerCall15 cuteCall = reinterpret_cast<CuteAbstractItemModelHandlerCall15>(taken[15]);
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
      CuteAbstractItemModelHandlerCall16 cuteCall = reinterpret_cast<CuteAbstractItemModelHandlerCall16>(taken[16]);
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
      CuteAbstractItemModelHandlerCall17 cuteCall = reinterpret_cast<CuteAbstractItemModelHandlerCall17>(taken[17]);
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
      CuteAbstractItemModelHandlerCall18 cuteCall = reinterpret_cast<CuteAbstractItemModelHandlerCall18>(taken[18]);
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
      CuteAbstractItemModelHandlerCall19 cuteCall = reinterpret_cast<CuteAbstractItemModelHandlerCall19>(taken[19]);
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
      CuteAbstractItemModelHandlerCall20 cuteCall = reinterpret_cast<CuteAbstractItemModelHandlerCall20>(taken[20]);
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
    return cuteClassMeta ? cuteClassMeta : AbstractItemModelHandler::metaObject();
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
    return AbstractItemModelHandler::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *AbstractItemModelHandler::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK24AbstractItemModelHandler10metaObjectEv(
    const AbstractItemModelHandler *self) {
  return self->metaObject();
}

//  void *AbstractItemModelHandler::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN24AbstractItemModelHandler11qt_metacastEPKc(
    AbstractItemModelHandler *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int AbstractItemModelHandler::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN24AbstractItemModelHandler11qt_metacallEN11QMetaObject4CallEiPPv(
    AbstractItemModelHandler *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  AbstractItemModelHandler::~AbstractItemModelHandler()
extern "C" Q_DECL_EXPORT
void ritual_ZN24AbstractItemModelHandlerD1Ev(
    AbstractItemModelHandler *self) {
  delete self;
}

//  void AbstractItemModelHandler::setItemModel(QAbstractItemModel
//      *itemModel)
extern "C" Q_DECL_EXPORT
void ritual_ZN24AbstractItemModelHandler12setItemModelEP18QAbstractItemModel(
    AbstractItemModelHandler *self,
    QAbstractItemModel *itemModel) {
  self->setItemModel(itemModel);
}

//  QAbstractItemModel *AbstractItemModelHandler::itemModel() const
extern "C" Q_DECL_EXPORT
QAbstractItemModel *ritual_ZNK24AbstractItemModelHandler9itemModelEv(
    const AbstractItemModelHandler *self) {
  return self->itemModel();
}

//  void AbstractItemModelHandler::handleColumnsInserted(const QModelIndex
//      &parent, int start, int end)
extern "C" Q_DECL_EXPORT
void ritual_ZN24AbstractItemModelHandler21handleColumnsInsertedERK11QModelIndexii(
    AbstractItemModelHandler *self,
    const QModelIndex *parent,
    int start,
    int end) {
  self->handleColumnsInserted(*parent, start, end);
}

//  void AbstractItemModelHandler::handleColumnsMoved(const QModelIndex
//      &sourceParent, int sourceStart, int sourceEnd, const QModelIndex
//      &destinationParent, int destinationColumn)
extern "C" Q_DECL_EXPORT
void ritual_ZN24AbstractItemModelHandler18handleColumnsMovedERK11QModelIndexiiS2_i(
    AbstractItemModelHandler *self,
    const QModelIndex *sourceParent,
    int sourceStart,
    int sourceEnd,
    const QModelIndex *destinationParent,
    int destinationColumn) {
  self->handleColumnsMoved(
      *sourceParent,
      sourceStart,
      sourceEnd,
      *destinationParent,
      destinationColumn);
}

//  void AbstractItemModelHandler::handleColumnsRemoved(const QModelIndex
//      &parent, int start, int end)
extern "C" Q_DECL_EXPORT
void ritual_ZN24AbstractItemModelHandler20handleColumnsRemovedERK11QModelIndexii(
    AbstractItemModelHandler *self,
    const QModelIndex *parent,
    int start,
    int end) {
  self->handleColumnsRemoved(*parent, start, end);
}

//  void AbstractItemModelHandler::handleDataChanged(const QModelIndex
//      &topLeft, const QModelIndex &bottomRight, const QList<int> &roles)
extern "C" Q_DECL_EXPORT
void ritual_ZN24AbstractItemModelHandler17handleDataChangedERK11QModelIndexS2_RK5QListIiE(
    AbstractItemModelHandler *self,
    const QModelIndex *topLeft,
    const QModelIndex *bottomRight,
    const QList<int> *roles) {
  self->handleDataChanged(*topLeft, *bottomRight, *roles);
}

//  void AbstractItemModelHandler::handleLayoutChanged(const
//      QList<QPersistentModelIndex> &parents,
//      QAbstractItemModel::LayoutChangeHint hint)
extern "C" Q_DECL_EXPORT
void ritual_ZN24AbstractItemModelHandler19handleLayoutChangedERK5QListI21QPersistentModelIndexEN18QAbstractItemModel16LayoutChangeHintE(
    AbstractItemModelHandler *self,
    const QList<QPersistentModelIndex> *parents,
    QAbstractItemModel::LayoutChangeHint hint) {
  self->handleLayoutChanged(*parents, hint);
}

//  void AbstractItemModelHandler::handleModelReset()
extern "C" Q_DECL_EXPORT
void ritual_ZN24AbstractItemModelHandler16handleModelResetEv(
    AbstractItemModelHandler *self) {
  self->handleModelReset();
}

//  void AbstractItemModelHandler::handleRowsInserted(const QModelIndex
//      &parent, int start, int end)
extern "C" Q_DECL_EXPORT
void ritual_ZN24AbstractItemModelHandler18handleRowsInsertedERK11QModelIndexii(
    AbstractItemModelHandler *self,
    const QModelIndex *parent,
    int start,
    int end) {
  self->handleRowsInserted(*parent, start, end);
}

//  void AbstractItemModelHandler::handleRowsMoved(const QModelIndex
//      &sourceParent, int sourceStart, int sourceEnd, const QModelIndex
//      &destinationParent, int destinationRow)
extern "C" Q_DECL_EXPORT
void ritual_ZN24AbstractItemModelHandler15handleRowsMovedERK11QModelIndexiiS2_i(
    AbstractItemModelHandler *self,
    const QModelIndex *sourceParent,
    int sourceStart,
    int sourceEnd,
    const QModelIndex *destinationParent,
    int destinationRow) {
  self->handleRowsMoved(
      *sourceParent,
      sourceStart,
      sourceEnd,
      *destinationParent,
      destinationRow);
}

//  void AbstractItemModelHandler::handleRowsRemoved(const QModelIndex
//      &parent, int start, int end)
extern "C" Q_DECL_EXPORT
void ritual_ZN24AbstractItemModelHandler17handleRowsRemovedERK11QModelIndexii(
    AbstractItemModelHandler *self,
    const QModelIndex *parent,
    int start,
    int end) {
  self->handleRowsRemoved(*parent, start, end);
}

//  void AbstractItemModelHandler::handleMappingChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN24AbstractItemModelHandler20handleMappingChangedEv(
    AbstractItemModelHandler *self) {
  self->handleMappingChanged();
}

//  void AbstractItemModelHandler::handlePendingResolve()
extern "C" Q_DECL_EXPORT
void ritual_ZN24AbstractItemModelHandler20handlePendingResolveEv(
    AbstractItemModelHandler *self) {
  self->handlePendingResolve();
}

//  void AbstractItemModelHandler::itemModelChanged(const QAbstractItemModel
//      *itemModel)
extern "C" Q_DECL_EXPORT
void ritual_ZN24AbstractItemModelHandler16itemModelChangedEPK18QAbstractItemModel(
    AbstractItemModelHandler *self,
    const QAbstractItemModel *itemModel) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "AbstractItemModelHandler")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "itemModelChanged(const QAbstractItemModel *)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "itemModelChanged(const QAbstractItemModel *)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(&itemModel)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void AbstractItemModelHandler::resolveModel()
extern "C" Q_DECL_EXPORT
void ritual_ZN24AbstractItemModelHandler12resolveModelEv(
    AbstractItemModelHandler *self) {
  self->resolveModel();
}

//  a Python function taken by a CuteAbstractItemModelHandler, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_AbstractItemModelHandler(
    AbstractItemModelHandler *self,
    const char *key,
    void *call) {
  return static_cast<CuteAbstractItemModelHandler *>(self)->take(key, call);
}

//  the method list moc wrote for AbstractItemModelHandler, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_AbstractItemModelHandler() {
  return &AbstractItemModelHandler::staticMetaObject;
}

//  QAbstractItemModel *AbstractItemModelHandler::itemModel() const
extern "C" Q_DECL_EXPORT
QAbstractItemModel *ritual_own_ZNK24AbstractItemModelHandler9itemModelEv(
    const AbstractItemModelHandler *self) {
  return self->AbstractItemModelHandler::itemModel();
}

//  void AbstractItemModelHandler::handleColumnsInserted(const QModelIndex
//      &parent, int start, int end)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN24AbstractItemModelHandler21handleColumnsInsertedERK11QModelIndexii(
    AbstractItemModelHandler *self,
    const QModelIndex *parent,
    int start,
    int end) {
  self->AbstractItemModelHandler::handleColumnsInserted(*parent, start, end);
}

//  void AbstractItemModelHandler::handleColumnsMoved(const QModelIndex
//      &sourceParent, int sourceStart, int sourceEnd, const QModelIndex
//      &destinationParent, int destinationColumn)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN24AbstractItemModelHandler18handleColumnsMovedERK11QModelIndexiiS2_i(
    AbstractItemModelHandler *self,
    const QModelIndex *sourceParent,
    int sourceStart,
    int sourceEnd,
    const QModelIndex *destinationParent,
    int destinationColumn) {
  self->AbstractItemModelHandler::handleColumnsMoved(
      *sourceParent,
      sourceStart,
      sourceEnd,
      *destinationParent,
      destinationColumn);
}

//  void AbstractItemModelHandler::handleColumnsRemoved(const QModelIndex
//      &parent, int start, int end)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN24AbstractItemModelHandler20handleColumnsRemovedERK11QModelIndexii(
    AbstractItemModelHandler *self,
    const QModelIndex *parent,
    int start,
    int end) {
  self->AbstractItemModelHandler::handleColumnsRemoved(*parent, start, end);
}

//  void AbstractItemModelHandler::handleModelReset()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN24AbstractItemModelHandler16handleModelResetEv(
    AbstractItemModelHandler *self) {
  self->AbstractItemModelHandler::handleModelReset();
}

//  void AbstractItemModelHandler::handleRowsInserted(const QModelIndex
//      &parent, int start, int end)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN24AbstractItemModelHandler18handleRowsInsertedERK11QModelIndexii(
    AbstractItemModelHandler *self,
    const QModelIndex *parent,
    int start,
    int end) {
  self->AbstractItemModelHandler::handleRowsInserted(*parent, start, end);
}

//  void AbstractItemModelHandler::handleRowsMoved(const QModelIndex
//      &sourceParent, int sourceStart, int sourceEnd, const QModelIndex
//      &destinationParent, int destinationRow)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN24AbstractItemModelHandler15handleRowsMovedERK11QModelIndexiiS2_i(
    AbstractItemModelHandler *self,
    const QModelIndex *sourceParent,
    int sourceStart,
    int sourceEnd,
    const QModelIndex *destinationParent,
    int destinationRow) {
  self->AbstractItemModelHandler::handleRowsMoved(
      *sourceParent,
      sourceStart,
      sourceEnd,
      *destinationParent,
      destinationRow);
}

//  void AbstractItemModelHandler::handleRowsRemoved(const QModelIndex
//      &parent, int start, int end)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN24AbstractItemModelHandler17handleRowsRemovedERK11QModelIndexii(
    AbstractItemModelHandler *self,
    const QModelIndex *parent,
    int start,
    int end) {
  self->AbstractItemModelHandler::handleRowsRemoved(*parent, start, end);
}

//  void AbstractItemModelHandler::handleMappingChanged()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN24AbstractItemModelHandler20handleMappingChangedEv(
    AbstractItemModelHandler *self) {
  self->AbstractItemModelHandler::handleMappingChanged();
}

//  void AbstractItemModelHandler::handlePendingResolve()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN24AbstractItemModelHandler20handlePendingResolveEv(
    AbstractItemModelHandler *self) {
  self->AbstractItemModelHandler::handlePendingResolve();
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))

//  reads the data member bool AbstractItemModelHandler::resolvePending
extern "C" Q_DECL_EXPORT
bool ritual_get_24AbstractItemModelHandler14resolvePending(
    AbstractItemModelHandler *self) {
  return self->resolvePending;
}

//  writes the data member bool AbstractItemModelHandler::resolvePending
extern "C" Q_DECL_EXPORT
void ritual_set_24AbstractItemModelHandler14resolvePending(
    AbstractItemModelHandler *self,
    bool value) {
  self->resolvePending = value;
}

//  reads the data member bool AbstractItemModelHandler::m_fullReset
extern "C" Q_DECL_EXPORT
bool ritual_get_24AbstractItemModelHandler11m_fullReset(
    AbstractItemModelHandler *self) {
  return self->m_fullReset;
}

//  writes the data member bool AbstractItemModelHandler::m_fullReset
extern "C" Q_DECL_EXPORT
void ritual_set_24AbstractItemModelHandler11m_fullReset(
    AbstractItemModelHandler *self,
    bool value) {
  self->m_fullReset = value;
}

//  reads the data member const int AbstractItemModelHandler::noRoleIndex
extern "C" Q_DECL_EXPORT
int ritual_get_24AbstractItemModelHandler11noRoleIndex(
    AbstractItemModelHandler *self) {
  return self->noRoleIndex;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))

//  void AbstractItemModelHandler::handleDataChanged(const QModelIndex
//      &topLeft, const QModelIndex &bottomRight, const QList<int> &roles)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN24AbstractItemModelHandler17handleDataChangedERK11QModelIndexS2_RK5QListIiE(
    AbstractItemModelHandler *self,
    const QModelIndex *topLeft,
    const QModelIndex *bottomRight,
    const QList<int> *roles) {
  self->AbstractItemModelHandler::handleDataChanged(
      *topLeft,
      *bottomRight,
      *roles);
}

//  void AbstractItemModelHandler::handleLayoutChanged(const
//      QList<QPersistentModelIndex> &parents,
//      QAbstractItemModel::LayoutChangeHint hint)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN24AbstractItemModelHandler19handleLayoutChangedERK5QListI21QPersistentModelIndexEN18QAbstractItemModel16LayoutChangeHintE(
    AbstractItemModelHandler *self,
    const QList<QPersistentModelIndex> *parents,
    QAbstractItemModel::LayoutChangeHint hint) {
  self->AbstractItemModelHandler::handleLayoutChanged(*parents, hint);
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))

//  reads the data member QPointer<QAbstractItemModel>
//      AbstractItemModelHandler::m_itemModel
extern "C" Q_DECL_EXPORT
QAbstractItemModel *ritual_get_24AbstractItemModelHandler11m_itemModel(
    AbstractItemModelHandler *self) {
  return (self->m_itemModel).data();
}

//  writes the data member QPointer<QAbstractItemModel>
//      AbstractItemModelHandler::m_itemModel
extern "C" Q_DECL_EXPORT
void ritual_set_24AbstractItemModelHandler11m_itemModel(
    AbstractItemModelHandler *self,
    QAbstractItemModel *value) {
  self->m_itemModel = QPointer<QAbstractItemModel>(value);
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d)))
