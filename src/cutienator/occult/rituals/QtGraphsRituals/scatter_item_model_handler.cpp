//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphs/6.12.0/QtGraphs/private/scatteritemmodelhandler_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtGraphs/qgraphsglobal.h>
#include <QtGraphs/6.12.0/QtGraphs/private/qgraphsglobal_p.h>
#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_scatter3d))
#include <QtGraphs/6.12.0/QtGraphs/private/qgraphsglobal_p.h>
#include <QtGraphs/QtGraphs>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGraphs/6.12.0/QtGraphs/private/scatteritemmodelhandler_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qabstractitemmodel.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGraphs/private/qscatter3dseries_p.h>
#include <QtGraphs/private/scatteritemmodelhandler_p.h>
#include <QtGui/qquaternion.h>
#include <QtGraphs/private/abstractitemmodelhandler_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtgraphs/src/graphs3d/data/scatteritemmodelhandler.cpp, line 106, as local:scatteritemmodelhandler.cpp:toQuaternion
static inline QQuaternion toQuaternion(const QVariant &variant)
{
    if (variant.canConvert<QQuaternion>()) {
        return variant.value<QQuaternion>();
    } else if (variant.canConvert<QString>()) {
        QString s = variant.toString();
        if (!s.isEmpty()) {
            bool angleAndAxis = false;
            if (s.startsWith(QLatin1Char('@'))) {
                angleAndAxis = true;
                s = s.mid(1);
            }
            if (s.count(QLatin1Char(',')) == 3) {
                qsizetype index = s.indexOf(QLatin1Char(','));
                qsizetype index2 = s.indexOf(QLatin1Char(','), index + 1);
                qsizetype index3 = s.indexOf(QLatin1Char(','), index2 + 1);

                bool sGood, xGood, yGood, zGood;
                float sCoord = s.left(index).toFloat(&sGood);
                float xCoord = s.mid(index + 1, index2 - index - 1).toFloat(&xGood);
                float yCoord = s.mid(index2 + 1, index3 - index2 - 1).toFloat(&yGood);
                float zCoord = s.mid(index3 + 1).toFloat(&zGood);

                if (sGood && xGood && yGood && zGood) {
                    if (angleAndAxis)
                        return QQuaternion::fromAxisAndAngle(xCoord, yCoord, zCoord, sCoord);
                    else
                        return QQuaternion(sCoord, xCoord, yCoord, zCoord);
                }
            }
        }
    }
    return QQuaternion();
}

//  from ../qtgraphs/src/graphs3d/data/scatteritemmodelhandler.cpp, line 141, as local:scatteritemmodelhandler.cpp:toVector3D
static inline QVector3D toVector3D(const QVariant &variant)
{
    if (variant.canConvert<QVector3D>()) {
        return variant.value<QVector3D>();
    } else if (variant.canConvert<QString>()) {
        QString s = variant.toString();
        if (!s.isEmpty()) {
            if (s.count(QLatin1Char(',')) == 2) {
                qsizetype index = s.indexOf(QLatin1Char(','));
                qsizetype index2 = s.indexOf(QLatin1Char(','), index + 1);

                bool xGood, yGood, zGood;
                float xCoord = s.left(index).toFloat(&xGood);
                float yCoord = s.mid(index + 1, index2 - index - 1).toFloat(&yGood);
                float zCoord = s.mid(index2 + 1).toFloat(&zGood);

                if (xGood && yGood && zGood) {
                        return QVector3D(xCoord, yCoord, zCoord);
                }
            }
        }
    }
    return QVector3D();

}

//  from ../qtgraphs/src/graphs3d/data/scatteritemmodelhandler.cpp, line 70, as _ZN23ScatterItemModelHandler18handleRowsInsertedERK11QModelIndexii
inline void ScatterItemModelHandler::handleRowsInserted(const QModelIndex &parent, int start, int end)
{
    // Do nothing if full reset already pending
    if (!m_fullReset) {
        if (!m_proxy->itemCount() || m_itemModel->columnCount() > 1) {
            // If inserting into an empty array, do full asynchronous reset to avoid
            // multiple separate inserts when initializing the model. If the data
            // model is multi-column, do full asynchronous reset to simplify things
            AbstractItemModelHandler::handleRowsInserted(parent, start, end);
        } else {
            QScatterDataArray array(end - start + 1);
            int count = 0;
            for (int i = start; i <= end; i++)
                modelPosToScatterItem(i, 0, array[count++]);

            m_proxy->insertItems(start, array);
        }
    }
}

//  from ../qtgraphs/src/graphs3d/data/scatteritemmodelhandler.cpp, line 90, as _ZN23ScatterItemModelHandler17handleRowsRemovedERK11QModelIndexii
inline void ScatterItemModelHandler::handleRowsRemoved(const QModelIndex &parent, int start, int end)
{
    Q_UNUSED(parent);

    // Do nothing if full reset already pending
    if (!m_fullReset) {
        if (m_itemModel->columnCount() > 1) {
            // If the data model is multi-column, do full asynchronous reset to
            // simplify things
            AbstractItemModelHandler::handleRowsRemoved(parent, start, end);
        } else {
            m_proxy->removeItems(start, end - start + 1);
        }
    }
}

//  from ../qtgraphs/src/graphs3d/data/scatteritemmodelhandler.cpp, line 167, as _ZN23ScatterItemModelHandler21modelPosToScatterItemEiiR16QScatterDataItem
inline void ScatterItemModelHandler::modelPosToScatterItem(int modelRow,
                                                    int modelColumn,
                                                    QScatterDataItem &item)
{
    QModelIndex index = m_itemModel->index(modelRow, modelColumn);
    float xPos;
    float yPos;
    float zPos;
    if (m_xPosRole != noRoleIndex) {
        QVariant xValueVar = index.data(m_xPosRole);
        if (m_haveXPosPattern)
            xPos = xValueVar.toString().replace(m_xPosPattern, m_xPosReplace).toFloat();
        else
            xPos = xValueVar.toFloat();
    } else {
        xPos = 0.0f;
    }
    if (m_yPosRole != noRoleIndex) {
        QVariant yValueVar = index.data(m_yPosRole);
        if (m_haveYPosPattern)
            yPos = yValueVar.toString().replace(m_yPosPattern, m_yPosReplace).toFloat();
        else
            yPos = yValueVar.toFloat();
    } else {
        yPos = 0.0f;
    }
    if (m_zPosRole != noRoleIndex) {
        QVariant zValueVar = index.data(m_zPosRole);
        if (m_haveZPosPattern)
            zPos = zValueVar.toString().replace(m_zPosPattern, m_zPosReplace).toFloat();
        else
            zPos = zValueVar.toFloat();
    } else {
        zPos = 0.0f;
    }
    if (m_rotationRole != noRoleIndex) {
        QVariant rotationVar = index.data(m_rotationRole);
        if (m_haveRotationPattern) {
            item.setRotation(toQuaternion(
                QVariant(rotationVar.toString().replace(m_rotationPattern, m_rotationReplace))));
        } else {
            item.setRotation(toQuaternion(rotationVar));
        }
    }

    item.setPosition(QVector3D(xPos, yPos, zPos));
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

//  from ../qtgraphs/src/graphs3d/data/scatteritemmodelhandler.cpp, line 215, as _ZN23ScatterItemModelHandler16modelDataToScaleEii
inline QVector3D ScatterItemModelHandler::modelDataToScale(int modelRow,
                                                    int modelColumn)
{
    QModelIndex index = m_itemModel->index(modelRow, modelColumn);

    if (m_scaleRole != noRoleIndex) {
        QVariant scaleVar = index.data(m_scaleRole);
        QVector3D scale = QVector3D(1.0, 1.0, 1.0);
        if (m_haveScalePattern) {
            scale = toVector3D(
                    QVariant(scaleVar.toString().replace(m_scalePattern, m_scaleReplace)));
        } else {
            scale = toVector3D(scaleVar);
        }
        return scale;
    }

    return QVector3D(1.0f, 1.0f, 1.0f);
}
//  -----------------------------------------------------------------------

//  A ScatterItemModelHandler that Python can take functions over in. Every ScatterItemModelHandler
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteScatterItemModelHandlerCall0)(const void *, const QModelIndex *, const QModelIndex *, const QList<int> *, int *);
typedef void (*CuteScatterItemModelHandlerCall1)(const void *, const QModelIndex *, int, int, int *);
typedef void (*CuteScatterItemModelHandlerCall2)(const void *, const QModelIndex *, int, int, int *);
typedef void (*CuteScatterItemModelHandlerCall3)(const void *, int *);
typedef void (*CuteScatterItemModelHandlerCall4)(const void *, QAbstractItemModel *, int *);
typedef void * (*CuteScatterItemModelHandlerCall5)(const void *, int *);
typedef void (*CuteScatterItemModelHandlerCall6)(const void *, const QModelIndex *, int, int, int *);
typedef void (*CuteScatterItemModelHandlerCall7)(const void *, const QModelIndex *, int, int, const QModelIndex *, int, int *);
typedef void (*CuteScatterItemModelHandlerCall8)(const void *, const QModelIndex *, int, int, int *);
typedef void (*CuteScatterItemModelHandlerCall9)(const void *, const QList<QPersistentModelIndex> *, int, int *);
typedef void (*CuteScatterItemModelHandlerCall10)(const void *, int *);
typedef void (*CuteScatterItemModelHandlerCall11)(const void *, const QModelIndex *, int, int, const QModelIndex *, int, int *);
typedef void (*CuteScatterItemModelHandlerCall12)(const void *, int *);
typedef void (*CuteScatterItemModelHandlerCall13)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteScatterItemModelHandlerCall14)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteScatterItemModelHandlerCall15)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteScatterItemModelHandlerCall16)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteScatterItemModelHandlerCall17)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteScatterItemModelHandlerCall18)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteScatterItemModelHandlerCall19)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteScatterItemModelHandlerCall20)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteScatterItemModelHandler : public ScatterItemModelHandler {
public:
  using ScatterItemModelHandler::ScatterItemModelHandler;
  void *taken[21] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN24AbstractItemModelHandler17handleDataChangedERK11QModelIndexS2_RK5QListIiE")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN24AbstractItemModelHandler18handleRowsInsertedERK11QModelIndexii")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN24AbstractItemModelHandler17handleRowsRemovedERK11QModelIndexii")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN24AbstractItemModelHandler12resolveModelEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN24AbstractItemModelHandler12setItemModelEP18QAbstractItemModel")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK24AbstractItemModelHandler9itemModelEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN24AbstractItemModelHandler21handleColumnsInsertedERK11QModelIndexii")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN24AbstractItemModelHandler18handleColumnsMovedERK11QModelIndexiiS2_i")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN24AbstractItemModelHandler20handleColumnsRemovedERK11QModelIndexii")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN24AbstractItemModelHandler19handleLayoutChangedERK5QListI21QPersistentModelIndexEN18QAbstractItemModel16LayoutChangeHintE")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN24AbstractItemModelHandler16handleModelResetEv")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN24AbstractItemModelHandler15handleRowsMovedERK11QModelIndexiiS2_i")) {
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

  //  void ScatterItemModelHandler::handleDataChanged(const QModelIndex
  //      &topLeft, const QModelIndex &bottomRight, const QList<int>
  //      &roles)
  void handleDataChanged(
      const QModelIndex &topLeft,
      const QModelIndex &bottomRight,
      const QList<int> &roles) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteScatterItemModelHandlerCall0 cuteCall = reinterpret_cast<CuteScatterItemModelHandlerCall0>(taken[0]);
      cuteCall(this, &topLeft, &bottomRight, &roles, &cuteHandled);
      if (cuteHandled) return;
    }
    ScatterItemModelHandler::handleDataChanged(topLeft, bottomRight, roles);
  }

  //  void ScatterItemModelHandler::handleRowsInserted(const QModelIndex
  //      &parent, int start, int end)
  void handleRowsInserted(
      const QModelIndex &parent,
      int start,
      int end) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteScatterItemModelHandlerCall1 cuteCall = reinterpret_cast<CuteScatterItemModelHandlerCall1>(taken[1]);
      cuteCall(this, &parent, start, end, &cuteHandled);
      if (cuteHandled) return;
    }
    ScatterItemModelHandler::handleRowsInserted(parent, start, end);
  }

  //  void ScatterItemModelHandler::handleRowsRemoved(const QModelIndex
  //      &parent, int start, int end)
  void handleRowsRemoved(
      const QModelIndex &parent,
      int start,
      int end) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteScatterItemModelHandlerCall2 cuteCall = reinterpret_cast<CuteScatterItemModelHandlerCall2>(taken[2]);
      cuteCall(this, &parent, start, end, &cuteHandled);
      if (cuteHandled) return;
    }
    ScatterItemModelHandler::handleRowsRemoved(parent, start, end);
  }

  //  void ScatterItemModelHandler::resolveModel()
  void resolveModel() override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteScatterItemModelHandlerCall3 cuteCall = reinterpret_cast<CuteScatterItemModelHandlerCall3>(taken[3]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    ScatterItemModelHandler::resolveModel();
  }

  //  void AbstractItemModelHandler::setItemModel(QAbstractItemModel
  //      *itemModel)
  void setItemModel(QAbstractItemModel *itemModel) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteScatterItemModelHandlerCall4 cuteCall = reinterpret_cast<CuteScatterItemModelHandlerCall4>(taken[4]);
      cuteCall(this, itemModel, &cuteHandled);
      if (cuteHandled) return;
    }
    AbstractItemModelHandler::setItemModel(itemModel);
  }

  //  QAbstractItemModel *AbstractItemModelHandler::itemModel() const
  QAbstractItemModel *itemModel() const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteScatterItemModelHandlerCall5 cuteCall = reinterpret_cast<CuteScatterItemModelHandlerCall5>(taken[5]);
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
    if (taken[6]) {
      int cuteHandled = 0;
      CuteScatterItemModelHandlerCall6 cuteCall = reinterpret_cast<CuteScatterItemModelHandlerCall6>(taken[6]);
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
    if (taken[7]) {
      int cuteHandled = 0;
      CuteScatterItemModelHandlerCall7 cuteCall = reinterpret_cast<CuteScatterItemModelHandlerCall7>(taken[7]);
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
    if (taken[8]) {
      int cuteHandled = 0;
      CuteScatterItemModelHandlerCall8 cuteCall = reinterpret_cast<CuteScatterItemModelHandlerCall8>(taken[8]);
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
    if (taken[9]) {
      int cuteHandled = 0;
      CuteScatterItemModelHandlerCall9 cuteCall = reinterpret_cast<CuteScatterItemModelHandlerCall9>(taken[9]);
      cuteCall(this, &parents, static_cast<int>(hint), &cuteHandled);
      if (cuteHandled) return;
    }
    AbstractItemModelHandler::handleLayoutChanged(parents, hint);
  }

  //  void AbstractItemModelHandler::handleModelReset()
  void handleModelReset() override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteScatterItemModelHandlerCall10 cuteCall = reinterpret_cast<CuteScatterItemModelHandlerCall10>(taken[10]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    AbstractItemModelHandler::handleModelReset();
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
    if (taken[11]) {
      int cuteHandled = 0;
      CuteScatterItemModelHandlerCall11 cuteCall = reinterpret_cast<CuteScatterItemModelHandlerCall11>(taken[11]);
      cuteCall(this, &sourceParent, sourceStart, sourceEnd, &destinationParent, destinationRow, &cuteHandled);
      if (cuteHandled) return;
    }
    AbstractItemModelHandler::handleRowsMoved(sourceParent, sourceStart, sourceEnd, destinationParent, destinationRow);
  }

  //  void AbstractItemModelHandler::handleMappingChanged()
  void handleMappingChanged() override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteScatterItemModelHandlerCall12 cuteCall = reinterpret_cast<CuteScatterItemModelHandlerCall12>(taken[12]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    AbstractItemModelHandler::handleMappingChanged();
  }

  //  void AbstractItemModelHandler::handlePendingResolve()
  void handlePendingResolve() override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteScatterItemModelHandlerCall13 cuteCall = reinterpret_cast<CuteScatterItemModelHandlerCall13>(taken[13]);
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
      CuteScatterItemModelHandlerCall14 cuteCall = reinterpret_cast<CuteScatterItemModelHandlerCall14>(taken[14]);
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
      CuteScatterItemModelHandlerCall15 cuteCall = reinterpret_cast<CuteScatterItemModelHandlerCall15>(taken[15]);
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
      CuteScatterItemModelHandlerCall16 cuteCall = reinterpret_cast<CuteScatterItemModelHandlerCall16>(taken[16]);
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
      CuteScatterItemModelHandlerCall17 cuteCall = reinterpret_cast<CuteScatterItemModelHandlerCall17>(taken[17]);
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
      CuteScatterItemModelHandlerCall18 cuteCall = reinterpret_cast<CuteScatterItemModelHandlerCall18>(taken[18]);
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
      CuteScatterItemModelHandlerCall19 cuteCall = reinterpret_cast<CuteScatterItemModelHandlerCall19>(taken[19]);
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
      CuteScatterItemModelHandlerCall20 cuteCall = reinterpret_cast<CuteScatterItemModelHandlerCall20>(taken[20]);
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
    return cuteClassMeta ? cuteClassMeta : ScatterItemModelHandler::metaObject();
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
    return ScatterItemModelHandler::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *ScatterItemModelHandler::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK23ScatterItemModelHandler10metaObjectEv(
    const ScatterItemModelHandler *self) {
  return self->metaObject();
}

//  void *ScatterItemModelHandler::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN23ScatterItemModelHandler11qt_metacastEPKc(
    ScatterItemModelHandler *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int ScatterItemModelHandler::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN23ScatterItemModelHandler11qt_metacallEN11QMetaObject4CallEiPPv(
    ScatterItemModelHandler *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  ScatterItemModelHandler::~ScatterItemModelHandler()
extern "C" Q_DECL_EXPORT
void ritual_ZN23ScatterItemModelHandlerD1Ev(ScatterItemModelHandler *self) {
  delete self;
}

//  void ScatterItemModelHandler::handleDataChanged(const QModelIndex
//      &topLeft, const QModelIndex &bottomRight, const QList<int> &roles)
extern "C" Q_DECL_EXPORT
void ritual_ZN23ScatterItemModelHandler17handleDataChangedERK11QModelIndexS2_RK5QListIiE(
    ScatterItemModelHandler *self,
    const QModelIndex *topLeft,
    const QModelIndex *bottomRight,
    const QList<int> *roles) {
  self->handleDataChanged(*topLeft, *bottomRight, *roles);
}

//  void ScatterItemModelHandler::handleRowsInserted(const QModelIndex
//      &parent, int start, int end)
extern "C" Q_DECL_EXPORT
void ritual_ZN23ScatterItemModelHandler18handleRowsInsertedERK11QModelIndexii(
    ScatterItemModelHandler *self,
    const QModelIndex *parent,
    int start,
    int end) {
  self->handleRowsInserted(*parent, start, end);
}

//  void ScatterItemModelHandler::handleRowsRemoved(const QModelIndex
//      &parent, int start, int end)
extern "C" Q_DECL_EXPORT
void ritual_ZN23ScatterItemModelHandler17handleRowsRemovedERK11QModelIndexii(
    ScatterItemModelHandler *self,
    const QModelIndex *parent,
    int start,
    int end) {
  self->handleRowsRemoved(*parent, start, end);
}

//  void ScatterItemModelHandler::resolveModel()
extern "C" Q_DECL_EXPORT
void ritual_ZN23ScatterItemModelHandler12resolveModelEv(
    ScatterItemModelHandler *self) {
  self->resolveModel();
}

//  a Python function taken by a CuteScatterItemModelHandler, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_ScatterItemModelHandler(
    ScatterItemModelHandler *self,
    const char *key,
    void *call) {
  return static_cast<CuteScatterItemModelHandler *>(self)->take(key, call);
}

//  the method list moc wrote for ScatterItemModelHandler, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_ScatterItemModelHandler() {
  return &ScatterItemModelHandler::staticMetaObject;
}

//  void ScatterItemModelHandler::handleRowsInserted(const QModelIndex
//      &parent, int start, int end)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN23ScatterItemModelHandler18handleRowsInsertedERK11QModelIndexii(
    ScatterItemModelHandler *self,
    const QModelIndex *parent,
    int start,
    int end) {
  self->ScatterItemModelHandler::handleRowsInserted(*parent, start, end);
}

//  void ScatterItemModelHandler::handleRowsRemoved(const QModelIndex
//      &parent, int start, int end)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN23ScatterItemModelHandler17handleRowsRemovedERK11QModelIndexii(
    ScatterItemModelHandler *self,
    const QModelIndex *parent,
    int start,
    int end) {
  self->ScatterItemModelHandler::handleRowsRemoved(*parent, start, end);
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_scatter3d))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_scatter3d))
#include <QtGraphs/qscatterdataitem.h>
#include <QtGui/qvectornd.h>
#include <QtCore/qregularexpression.h>
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  reads the data member QItemModelScatterDataProxy *
//      ScatterItemModelHandler::m_proxy
extern "C" Q_DECL_EXPORT
QItemModelScatterDataProxy *ritual_get_23ScatterItemModelHandler7m_proxy(
    ScatterItemModelHandler *self) {
  return self->m_proxy;
}

//  writes the data member QItemModelScatterDataProxy *
//      ScatterItemModelHandler::m_proxy
extern "C" Q_DECL_EXPORT
void ritual_set_23ScatterItemModelHandler7m_proxy(
    ScatterItemModelHandler *self,
    QItemModelScatterDataProxy *value) {
  self->m_proxy = value;
}

//  reads the data member QScatterDataArray
//      ScatterItemModelHandler::m_proxyArray
extern "C" Q_DECL_EXPORT
QList<QScatterDataItem> *ritual_get_23ScatterItemModelHandler12m_proxyArray(
    ScatterItemModelHandler *self) {
  return &self->m_proxyArray;
}

//  writes the data member QScatterDataArray
//      ScatterItemModelHandler::m_proxyArray
extern "C" Q_DECL_EXPORT
void ritual_set_23ScatterItemModelHandler12m_proxyArray(
    ScatterItemModelHandler *self,
    const QList<QScatterDataItem> *value) {
  self->m_proxyArray = *value;
}

//  reads the data member int ScatterItemModelHandler::m_xPosRole
extern "C" Q_DECL_EXPORT
int ritual_get_23ScatterItemModelHandler10m_xPosRole(
    ScatterItemModelHandler *self) {
  return self->m_xPosRole;
}

//  writes the data member int ScatterItemModelHandler::m_xPosRole
extern "C" Q_DECL_EXPORT
void ritual_set_23ScatterItemModelHandler10m_xPosRole(
    ScatterItemModelHandler *self,
    int value) {
  self->m_xPosRole = value;
}

//  reads the data member int ScatterItemModelHandler::m_yPosRole
extern "C" Q_DECL_EXPORT
int ritual_get_23ScatterItemModelHandler10m_yPosRole(
    ScatterItemModelHandler *self) {
  return self->m_yPosRole;
}

//  writes the data member int ScatterItemModelHandler::m_yPosRole
extern "C" Q_DECL_EXPORT
void ritual_set_23ScatterItemModelHandler10m_yPosRole(
    ScatterItemModelHandler *self,
    int value) {
  self->m_yPosRole = value;
}

//  reads the data member int ScatterItemModelHandler::m_zPosRole
extern "C" Q_DECL_EXPORT
int ritual_get_23ScatterItemModelHandler10m_zPosRole(
    ScatterItemModelHandler *self) {
  return self->m_zPosRole;
}

//  writes the data member int ScatterItemModelHandler::m_zPosRole
extern "C" Q_DECL_EXPORT
void ritual_set_23ScatterItemModelHandler10m_zPosRole(
    ScatterItemModelHandler *self,
    int value) {
  self->m_zPosRole = value;
}

//  reads the data member int ScatterItemModelHandler::m_rotationRole
extern "C" Q_DECL_EXPORT
int ritual_get_23ScatterItemModelHandler14m_rotationRole(
    ScatterItemModelHandler *self) {
  return self->m_rotationRole;
}

//  writes the data member int ScatterItemModelHandler::m_rotationRole
extern "C" Q_DECL_EXPORT
void ritual_set_23ScatterItemModelHandler14m_rotationRole(
    ScatterItemModelHandler *self,
    int value) {
  self->m_rotationRole = value;
}

//  reads the data member QList<QVector3D>
//      ScatterItemModelHandler::m_scaleArray
extern "C" Q_DECL_EXPORT
QList<QVector3D> *ritual_get_23ScatterItemModelHandler12m_scaleArray(
    ScatterItemModelHandler *self) {
  return &self->m_scaleArray;
}

//  writes the data member QList<QVector3D>
//      ScatterItemModelHandler::m_scaleArray
extern "C" Q_DECL_EXPORT
void ritual_set_23ScatterItemModelHandler12m_scaleArray(
    ScatterItemModelHandler *self,
    const QList<QVector3D> *value) {
  self->m_scaleArray = *value;
}

//  reads the data member int ScatterItemModelHandler::m_scaleRole
extern "C" Q_DECL_EXPORT
int ritual_get_23ScatterItemModelHandler11m_scaleRole(
    ScatterItemModelHandler *self) {
  return self->m_scaleRole;
}

//  writes the data member int ScatterItemModelHandler::m_scaleRole
extern "C" Q_DECL_EXPORT
void ritual_set_23ScatterItemModelHandler11m_scaleRole(
    ScatterItemModelHandler *self,
    int value) {
  self->m_scaleRole = value;
}

//  reads the data member QRegularExpression
//      ScatterItemModelHandler::m_xPosPattern
extern "C" Q_DECL_EXPORT
QRegularExpression *ritual_get_23ScatterItemModelHandler13m_xPosPattern(
    ScatterItemModelHandler *self) {
  return &self->m_xPosPattern;
}

//  writes the data member QRegularExpression
//      ScatterItemModelHandler::m_xPosPattern
extern "C" Q_DECL_EXPORT
void ritual_set_23ScatterItemModelHandler13m_xPosPattern(
    ScatterItemModelHandler *self,
    const QRegularExpression *value) {
  self->m_xPosPattern = *value;
}

//  reads the data member QRegularExpression
//      ScatterItemModelHandler::m_yPosPattern
extern "C" Q_DECL_EXPORT
QRegularExpression *ritual_get_23ScatterItemModelHandler13m_yPosPattern(
    ScatterItemModelHandler *self) {
  return &self->m_yPosPattern;
}

//  writes the data member QRegularExpression
//      ScatterItemModelHandler::m_yPosPattern
extern "C" Q_DECL_EXPORT
void ritual_set_23ScatterItemModelHandler13m_yPosPattern(
    ScatterItemModelHandler *self,
    const QRegularExpression *value) {
  self->m_yPosPattern = *value;
}

//  reads the data member QRegularExpression
//      ScatterItemModelHandler::m_zPosPattern
extern "C" Q_DECL_EXPORT
QRegularExpression *ritual_get_23ScatterItemModelHandler13m_zPosPattern(
    ScatterItemModelHandler *self) {
  return &self->m_zPosPattern;
}

//  writes the data member QRegularExpression
//      ScatterItemModelHandler::m_zPosPattern
extern "C" Q_DECL_EXPORT
void ritual_set_23ScatterItemModelHandler13m_zPosPattern(
    ScatterItemModelHandler *self,
    const QRegularExpression *value) {
  self->m_zPosPattern = *value;
}

//  reads the data member QRegularExpression
//      ScatterItemModelHandler::m_rotationPattern
extern "C" Q_DECL_EXPORT
QRegularExpression *ritual_get_23ScatterItemModelHandler17m_rotationPattern(
    ScatterItemModelHandler *self) {
  return &self->m_rotationPattern;
}

//  writes the data member QRegularExpression
//      ScatterItemModelHandler::m_rotationPattern
extern "C" Q_DECL_EXPORT
void ritual_set_23ScatterItemModelHandler17m_rotationPattern(
    ScatterItemModelHandler *self,
    const QRegularExpression *value) {
  self->m_rotationPattern = *value;
}

//  reads the data member QRegularExpression
//      ScatterItemModelHandler::m_scalePattern
extern "C" Q_DECL_EXPORT
QRegularExpression *ritual_get_23ScatterItemModelHandler14m_scalePattern(
    ScatterItemModelHandler *self) {
  return &self->m_scalePattern;
}

//  writes the data member QRegularExpression
//      ScatterItemModelHandler::m_scalePattern
extern "C" Q_DECL_EXPORT
void ritual_set_23ScatterItemModelHandler14m_scalePattern(
    ScatterItemModelHandler *self,
    const QRegularExpression *value) {
  self->m_scalePattern = *value;
}

//  reads the data member QString ScatterItemModelHandler::m_xPosReplace
extern "C" Q_DECL_EXPORT
QString *ritual_get_23ScatterItemModelHandler13m_xPosReplace(
    ScatterItemModelHandler *self) {
  return new QString(self->m_xPosReplace);
}

//  writes the data member QString ScatterItemModelHandler::m_xPosReplace
extern "C" Q_DECL_EXPORT
void ritual_set_23ScatterItemModelHandler13m_xPosReplace(
    ScatterItemModelHandler *self,
    const QString *value) {
  self->m_xPosReplace = *value;
}

//  reads the data member QString ScatterItemModelHandler::m_yPosReplace
extern "C" Q_DECL_EXPORT
QString *ritual_get_23ScatterItemModelHandler13m_yPosReplace(
    ScatterItemModelHandler *self) {
  return new QString(self->m_yPosReplace);
}

//  writes the data member QString ScatterItemModelHandler::m_yPosReplace
extern "C" Q_DECL_EXPORT
void ritual_set_23ScatterItemModelHandler13m_yPosReplace(
    ScatterItemModelHandler *self,
    const QString *value) {
  self->m_yPosReplace = *value;
}

//  reads the data member QString ScatterItemModelHandler::m_zPosReplace
extern "C" Q_DECL_EXPORT
QString *ritual_get_23ScatterItemModelHandler13m_zPosReplace(
    ScatterItemModelHandler *self) {
  return new QString(self->m_zPosReplace);
}

//  writes the data member QString ScatterItemModelHandler::m_zPosReplace
extern "C" Q_DECL_EXPORT
void ritual_set_23ScatterItemModelHandler13m_zPosReplace(
    ScatterItemModelHandler *self,
    const QString *value) {
  self->m_zPosReplace = *value;
}

//  reads the data member QString ScatterItemModelHandler::m_rotationReplace
extern "C" Q_DECL_EXPORT
QString *ritual_get_23ScatterItemModelHandler17m_rotationReplace(
    ScatterItemModelHandler *self) {
  return new QString(self->m_rotationReplace);
}

//  writes the data member QString ScatterItemModelHandler::m_rotationReplace
extern "C" Q_DECL_EXPORT
void ritual_set_23ScatterItemModelHandler17m_rotationReplace(
    ScatterItemModelHandler *self,
    const QString *value) {
  self->m_rotationReplace = *value;
}

//  reads the data member QString ScatterItemModelHandler::m_scaleReplace
extern "C" Q_DECL_EXPORT
QString *ritual_get_23ScatterItemModelHandler14m_scaleReplace(
    ScatterItemModelHandler *self) {
  return new QString(self->m_scaleReplace);
}

//  writes the data member QString ScatterItemModelHandler::m_scaleReplace
extern "C" Q_DECL_EXPORT
void ritual_set_23ScatterItemModelHandler14m_scaleReplace(
    ScatterItemModelHandler *self,
    const QString *value) {
  self->m_scaleReplace = *value;
}

//  reads the data member bool ScatterItemModelHandler::m_haveXPosPattern
extern "C" Q_DECL_EXPORT
bool ritual_get_23ScatterItemModelHandler17m_haveXPosPattern(
    ScatterItemModelHandler *self) {
  return self->m_haveXPosPattern;
}

//  writes the data member bool ScatterItemModelHandler::m_haveXPosPattern
extern "C" Q_DECL_EXPORT
void ritual_set_23ScatterItemModelHandler17m_haveXPosPattern(
    ScatterItemModelHandler *self,
    bool value) {
  self->m_haveXPosPattern = value;
}

//  reads the data member bool ScatterItemModelHandler::m_haveYPosPattern
extern "C" Q_DECL_EXPORT
bool ritual_get_23ScatterItemModelHandler17m_haveYPosPattern(
    ScatterItemModelHandler *self) {
  return self->m_haveYPosPattern;
}

//  writes the data member bool ScatterItemModelHandler::m_haveYPosPattern
extern "C" Q_DECL_EXPORT
void ritual_set_23ScatterItemModelHandler17m_haveYPosPattern(
    ScatterItemModelHandler *self,
    bool value) {
  self->m_haveYPosPattern = value;
}

//  reads the data member bool ScatterItemModelHandler::m_haveZPosPattern
extern "C" Q_DECL_EXPORT
bool ritual_get_23ScatterItemModelHandler17m_haveZPosPattern(
    ScatterItemModelHandler *self) {
  return self->m_haveZPosPattern;
}

//  writes the data member bool ScatterItemModelHandler::m_haveZPosPattern
extern "C" Q_DECL_EXPORT
void ritual_set_23ScatterItemModelHandler17m_haveZPosPattern(
    ScatterItemModelHandler *self,
    bool value) {
  self->m_haveZPosPattern = value;
}

//  reads the data member bool ScatterItemModelHandler::m_haveRotationPattern
extern "C" Q_DECL_EXPORT
bool ritual_get_23ScatterItemModelHandler21m_haveRotationPattern(
    ScatterItemModelHandler *self) {
  return self->m_haveRotationPattern;
}

//  writes the data member bool
//      ScatterItemModelHandler::m_haveRotationPattern
extern "C" Q_DECL_EXPORT
void ritual_set_23ScatterItemModelHandler21m_haveRotationPattern(
    ScatterItemModelHandler *self,
    bool value) {
  self->m_haveRotationPattern = value;
}

//  reads the data member bool ScatterItemModelHandler::m_haveScalePattern
extern "C" Q_DECL_EXPORT
bool ritual_get_23ScatterItemModelHandler18m_haveScalePattern(
    ScatterItemModelHandler *self) {
  return self->m_haveScalePattern;
}

//  writes the data member bool ScatterItemModelHandler::m_haveScalePattern
extern "C" Q_DECL_EXPORT
void ritual_set_23ScatterItemModelHandler18m_haveScalePattern(
    ScatterItemModelHandler *self,
    bool value) {
  self->m_haveScalePattern = value;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_scatter3d))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_scatter3d))

//  void ScatterItemModelHandler::modelPosToScatterItem(int modelRow, int
//      modelColumn, QScatterDataItem &item)
extern "C" Q_DECL_EXPORT
void ritual_ZN23ScatterItemModelHandler21modelPosToScatterItemEiiR16QScatterDataItem(
    ScatterItemModelHandler *self,
    int modelRow,
    int modelColumn,
    QScatterDataItem *item) {
  self->modelPosToScatterItem(modelRow, modelColumn, *item);
}

//  QVector3D ScatterItemModelHandler::modelDataToScale(int modelRow, int
//      modelColumn)
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZN23ScatterItemModelHandler16modelDataToScaleEii(
    ScatterItemModelHandler *self,
    int modelRow,
    int modelColumn) {
  return new QVector3D(self->modelDataToScale(modelRow, modelColumn));
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_scatter3d))
