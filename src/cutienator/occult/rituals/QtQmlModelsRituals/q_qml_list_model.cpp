//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlModels/6.12.0/QtQmlModels/private/qqmllistmodel_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/qglobal.h>
#include <QtQmlModels/qtqmlmodelsglobal.h>
#include <QtQmlModels/6.12.0/QtQmlModels/private/qtqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_list_model)
#if QT_CONFIG(qml_list_model)
#include <QtQmlModels/6.12.0/QtQmlModels/private/qtqmlmodelsglobal_p.h>
#include <QtQmlModels/QtQmlModels>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/6.12.0/QtQmlModels/private/qqmllistmodel_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#if QT_CONFIG(itemmodel)
#include <QtCore/qabstractitemmodel.h>
#endif
#include <QtCore/qvariant.h>
#include <QtCore/qbytearray.h>
#include <QtQml/QtQml>
#include <QtQml/qjsvalue.h>
#include <QtCore/qsize.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>
#include <cstring>

//  A QQmlListModel that Python can take functions over in. Every QQmlListModel
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(qml_list_model)
typedef const QModelIndex * (*CuteQQmlListModelCall0)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(qml_list_model)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(qml_list_model)
typedef int (*CuteQQmlListModelCall1)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(qml_list_model)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(qml_list_model)
typedef const QVariant * (*CuteQQmlListModelCall2)(const void *, const QModelIndex *, int, int *);
#endif  // QT_CONFIG(qml_list_model)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(qml_list_model)
typedef bool (*CuteQQmlListModelCall3)(const void *, const QModelIndex *, const QVariant *, int, int *);
#endif  // QT_CONFIG(qml_list_model)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(qml_list_model)
typedef const QHash<int, QByteArray> * (*CuteQQmlListModelCall4)(const void *, int *);
#endif  // QT_CONFIG(qml_list_model)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QModelIndex * (*CuteQQmlListModelCall5)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQQmlListModelCall6)(const void *, const QMimeData *, int, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef int (*CuteQQmlListModelCall7)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QModelIndex * (*CuteQQmlListModelCall8)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef int (*CuteQQmlListModelCall9)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQQmlListModelCall10)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QVariant * (*CuteQQmlListModelCall11)(const void *, int, int, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQQmlListModelCall12)(const void *, int, int, const QVariant *, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QMap<int, QVariant> * (*CuteQQmlListModelCall13)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQQmlListModelCall14)(const void *, const QModelIndex *, const QMap<int, QVariant> *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQQmlListModelCall15)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QList<QString> * (*CuteQQmlListModelCall16)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void * (*CuteQQmlListModelCall17)(const void *, const QList<QModelIndex> *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQQmlListModelCall18)(const void *, const QMimeData *, int, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef int (*CuteQQmlListModelCall19)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef int (*CuteQQmlListModelCall20)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQQmlListModelCall21)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQQmlListModelCall22)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQQmlListModelCall23)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQQmlListModelCall24)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQQmlListModelCall25)(const void *, const QModelIndex *, int, int, const QModelIndex *, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQQmlListModelCall26)(const void *, const QModelIndex *, int, int, const QModelIndex *, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQQmlListModelCall27)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQQmlListModelCall28)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQQmlListModelCall29)(const void *, int, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QModelIndex * (*CuteQQmlListModelCall30)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QList<QModelIndex> * (*CuteQQmlListModelCall31)(const void *, const QModelIndex *, int, const QVariant *, int, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QSize * (*CuteQQmlListModelCall32)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQQmlListModelCall33)(const void *, const QModelIndex *, const QModelRoleDataSpan *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQQmlListModelCall34)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQQmlListModelCall35)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQQmlListModelCall36)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQmlListModelCall37)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQmlListModelCall38)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlListModelCall39)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlListModelCall40)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlListModelCall41)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlListModelCall42)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlListModelCall43)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQmlListModel : public QQmlListModel {
public:
  using QQmlListModel::QQmlListModel;
  void *taken[44] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(qml_list_model)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel5indexEiiRK11QModelIndex")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_list_model)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(qml_list_model)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel8rowCountERK11QModelIndex")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_list_model)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(qml_list_model)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel4dataERK11QModelIndexi")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_list_model)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(qml_list_model)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel7setDataERK11QModelIndexRK8QVarianti")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_list_model)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(qml_list_model)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel9roleNamesEv")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(qml_list_model)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel7siblingEiiRK11QModelIndex")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel12dropMimeDataEPK9QMimeDataN2Qt10DropActionEiiRK11QModelIndex")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel5flagsERK11QModelIndex")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel6parentERK11QModelIndex")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel11columnCountERK11QModelIndex")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel11hasChildrenERK11QModelIndex")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel10headerDataEiN2Qt11OrientationEi")) {
      taken[11] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel13setHeaderDataEiN2Qt11OrientationERK8QVarianti")) {
      taken[12] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel8itemDataERK11QModelIndex")) {
      taken[13] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel11setItemDataERK11QModelIndexRK4QMapIi8QVariantE")) {
      taken[14] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel13clearItemDataERK11QModelIndex")) {
      taken[15] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel9mimeTypesEv")) {
      taken[16] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel8mimeDataERK5QListI11QModelIndexE")) {
      taken[17] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel15canDropMimeDataEPK9QMimeDataN2Qt10DropActionEiiRK11QModelIndex")) {
      taken[18] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel20supportedDropActionsEv")) {
      taken[19] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel20supportedDragActionsEv")) {
      taken[20] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel10insertRowsEiiRK11QModelIndex")) {
      taken[21] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel13insertColumnsEiiRK11QModelIndex")) {
      taken[22] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel10removeRowsEiiRK11QModelIndex")) {
      taken[23] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel13removeColumnsEiiRK11QModelIndex")) {
      taken[24] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel8moveRowsERK11QModelIndexiiS2_i")) {
      taken[25] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel11moveColumnsERK11QModelIndexiiS2_i")) {
      taken[26] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel9fetchMoreERK11QModelIndex")) {
      taken[27] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel12canFetchMoreERK11QModelIndex")) {
      taken[28] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel4sortEiN2Qt9SortOrderE")) {
      taken[29] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel5buddyERK11QModelIndex")) {
      taken[30] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel5matchERK11QModelIndexiRK8QVarianti6QFlagsIN2Qt9MatchFlagEE")) {
      taken[31] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel4spanERK11QModelIndex")) {
      taken[32] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel9multiDataERK11QModelIndex18QModelRoleDataSpan")) {
      taken[33] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel6submitEv")) {
      taken[34] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel6revertEv")) {
      taken[35] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel17resetInternalDataEv")) {
      taken[36] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[37] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[38] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[39] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[40] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[41] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[42] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[43] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(qml_list_model)
  //  QModelIndex QQmlListModel::index(int row, int column, const
  //      QModelIndex &parent) const
  QModelIndex index(
      int row,
      int column,
      const QModelIndex &parent) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQQmlListModelCall0 cuteCall = reinterpret_cast<CuteQQmlListModelCall0>(taken[0]);
      const QModelIndex * cuteGiven = cuteCall(this, row, column, &parent, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QQmlListModel::index(row, column, parent);
  }
#endif  // QT_CONFIG(qml_list_model)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(qml_list_model)
  //  int QQmlListModel::rowCount(const QModelIndex &parent) const
  int rowCount(const QModelIndex &parent) const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQQmlListModelCall1 cuteCall = reinterpret_cast<CuteQQmlListModelCall1>(taken[1]);
      int cuteGiven = cuteCall(this, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQmlListModel::rowCount(parent);
  }
#endif  // QT_CONFIG(qml_list_model)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(qml_list_model)
  //  QVariant QQmlListModel::data(const QModelIndex &index, int role)
  //      const
  QVariant data(const QModelIndex &index, int role) const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQQmlListModelCall2 cuteCall = reinterpret_cast<CuteQQmlListModelCall2>(taken[2]);
      const QVariant * cuteGiven = cuteCall(this, &index, role, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QQmlListModel::data(index, role);
  }
#endif  // QT_CONFIG(qml_list_model)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(qml_list_model)
  //  bool QQmlListModel::setData(const QModelIndex &index, const QVariant
  //      &value, int role)
  bool setData(
      const QModelIndex &index,
      const QVariant &value,
      int role) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQQmlListModelCall3 cuteCall = reinterpret_cast<CuteQQmlListModelCall3>(taken[3]);
      bool cuteGiven = cuteCall(this, &index, &value, role, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQmlListModel::setData(index, value, role);
  }
#endif  // QT_CONFIG(qml_list_model)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(qml_list_model)
  //  QHash<int, QByteArray> QQmlListModel::roleNames() const
  QHash<int, QByteArray> roleNames() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQQmlListModelCall4 cuteCall = reinterpret_cast<CuteQQmlListModelCall4>(taken[4]);
      const QHash<int, QByteArray> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QQmlListModel::roleNames();
  }
#endif  // QT_CONFIG(qml_list_model)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QModelIndex QAbstractListModel::sibling(int row, int column, const
  //      QModelIndex &idx) const
  QModelIndex sibling(
      int row,
      int column,
      const QModelIndex &idx) const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQQmlListModelCall5 cuteCall = reinterpret_cast<CuteQQmlListModelCall5>(taken[5]);
      const QModelIndex * cuteGiven = cuteCall(this, row, column, &idx, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractListModel::sibling(row, column, idx);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  bool QAbstractListModel::dropMimeData(const QMimeData *data,
  //      Qt::DropAction action, int row, int column, const QModelIndex
  //      &parent)
  bool dropMimeData(
      const QMimeData *data,
      Qt::DropAction action,
      int row,
      int column,
      const QModelIndex &parent) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQQmlListModelCall6 cuteCall = reinterpret_cast<CuteQQmlListModelCall6>(taken[6]);
      bool cuteGiven = cuteCall(this, data, static_cast<int>(action), row, column, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractListModel::dropMimeData(data, action, row, column, parent);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  Qt::ItemFlags QAbstractListModel::flags(const QModelIndex &index)
  //      const
  Qt::ItemFlags flags(const QModelIndex &index) const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQQmlListModelCall7 cuteCall = reinterpret_cast<CuteQQmlListModelCall7>(taken[7]);
      int cuteGiven = cuteCall(this, &index, &cuteHandled);
      if (cuteHandled) return QFlags<Qt::ItemFlag>::fromInt(cuteGiven);
    }
    return QAbstractListModel::flags(index);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QModelIndex QAbstractListModel::parent(const QModelIndex &child)
  //      const
  QModelIndex parent(const QModelIndex &child) const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQQmlListModelCall8 cuteCall = reinterpret_cast<CuteQQmlListModelCall8>(taken[8]);
      const QModelIndex * cuteGiven = cuteCall(this, &child, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractListModel::parent(child);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  int QAbstractListModel::columnCount(const QModelIndex &parent) const
  int columnCount(const QModelIndex &parent) const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQQmlListModelCall9 cuteCall = reinterpret_cast<CuteQQmlListModelCall9>(taken[9]);
      int cuteGiven = cuteCall(this, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractListModel::columnCount(parent);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  bool QAbstractListModel::hasChildren(const QModelIndex &parent) const
  bool hasChildren(const QModelIndex &parent) const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQQmlListModelCall10 cuteCall = reinterpret_cast<CuteQQmlListModelCall10>(taken[10]);
      bool cuteGiven = cuteCall(this, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractListModel::hasChildren(parent);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QVariant QAbstractItemModel::headerData(int section, Qt::Orientation
  //      orientation, int role) const
  QVariant headerData(
      int section,
      Qt::Orientation orientation,
      int role) const override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQQmlListModelCall11 cuteCall = reinterpret_cast<CuteQQmlListModelCall11>(taken[11]);
      const QVariant * cuteGiven = cuteCall(this, section, static_cast<int>(orientation), role, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractItemModel::headerData(section, orientation, role);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  bool QAbstractItemModel::setHeaderData(int section, Qt::Orientation
  //      orientation, const QVariant &value, int role)
  bool setHeaderData(
      int section,
      Qt::Orientation orientation,
      const QVariant &value,
      int role) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQQmlListModelCall12 cuteCall = reinterpret_cast<CuteQQmlListModelCall12>(taken[12]);
      bool cuteGiven = cuteCall(this, section, static_cast<int>(orientation), &value, role, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::setHeaderData(section, orientation, value, role);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QMap<int, QVariant> QAbstractItemModel::itemData(const QModelIndex
  //      &index) const
  QMap<int, QVariant> itemData(const QModelIndex &index) const override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQQmlListModelCall13 cuteCall = reinterpret_cast<CuteQQmlListModelCall13>(taken[13]);
      const QMap<int, QVariant> * cuteGiven = cuteCall(this, &index, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractItemModel::itemData(index);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  bool QAbstractItemModel::setItemData(const QModelIndex &index, const
  //      QMap<int, QVariant> &roles)
  bool setItemData(
      const QModelIndex &index,
      const QMap<int, QVariant> &roles) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQQmlListModelCall14 cuteCall = reinterpret_cast<CuteQQmlListModelCall14>(taken[14]);
      bool cuteGiven = cuteCall(this, &index, &roles, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::setItemData(index, roles);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  bool QAbstractItemModel::clearItemData(const QModelIndex &index)
  bool clearItemData(const QModelIndex &index) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQQmlListModelCall15 cuteCall = reinterpret_cast<CuteQQmlListModelCall15>(taken[15]);
      bool cuteGiven = cuteCall(this, &index, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::clearItemData(index);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QStringList QAbstractItemModel::mimeTypes() const
  QStringList mimeTypes() const override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQQmlListModelCall16 cuteCall = reinterpret_cast<CuteQQmlListModelCall16>(taken[16]);
      const QList<QString> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractItemModel::mimeTypes();
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QMimeData *QAbstractItemModel::mimeData(const QModelIndexList
  //      &indexes) const
  QMimeData *mimeData(const QModelIndexList &indexes) const override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQQmlListModelCall17 cuteCall = reinterpret_cast<CuteQQmlListModelCall17>(taken[17]);
      void * cuteGiven = cuteCall(this, &indexes, &cuteHandled);
      if (cuteHandled) return static_cast<QMimeData *>(cuteGiven);
    }
    return QAbstractItemModel::mimeData(indexes);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  bool QAbstractItemModel::canDropMimeData(const QMimeData *data,
  //      Qt::DropAction action, int row, int column, const QModelIndex
  //      &parent) const
  bool canDropMimeData(
      const QMimeData *data,
      Qt::DropAction action,
      int row,
      int column,
      const QModelIndex &parent) const override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQQmlListModelCall18 cuteCall = reinterpret_cast<CuteQQmlListModelCall18>(taken[18]);
      bool cuteGiven = cuteCall(this, data, static_cast<int>(action), row, column, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::canDropMimeData(data, action, row, column, parent);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  Qt::DropActions QAbstractItemModel::supportedDropActions() const
  Qt::DropActions supportedDropActions() const override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQQmlListModelCall19 cuteCall = reinterpret_cast<CuteQQmlListModelCall19>(taken[19]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return QFlags<Qt::DropAction>::fromInt(cuteGiven);
    }
    return QAbstractItemModel::supportedDropActions();
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  Qt::DropActions QAbstractItemModel::supportedDragActions() const
  Qt::DropActions supportedDragActions() const override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQQmlListModelCall20 cuteCall = reinterpret_cast<CuteQQmlListModelCall20>(taken[20]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return QFlags<Qt::DropAction>::fromInt(cuteGiven);
    }
    return QAbstractItemModel::supportedDragActions();
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  bool QAbstractItemModel::insertRows(int row, int count, const
  //      QModelIndex &parent)
  bool insertRows(int row, int count, const QModelIndex &parent) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQQmlListModelCall21 cuteCall = reinterpret_cast<CuteQQmlListModelCall21>(taken[21]);
      bool cuteGiven = cuteCall(this, row, count, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::insertRows(row, count, parent);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  bool QAbstractItemModel::insertColumns(int column, int count, const
  //      QModelIndex &parent)
  bool insertColumns(
      int column,
      int count,
      const QModelIndex &parent) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQQmlListModelCall22 cuteCall = reinterpret_cast<CuteQQmlListModelCall22>(taken[22]);
      bool cuteGiven = cuteCall(this, column, count, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::insertColumns(column, count, parent);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  bool QAbstractItemModel::removeRows(int row, int count, const
  //      QModelIndex &parent)
  bool removeRows(int row, int count, const QModelIndex &parent) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQQmlListModelCall23 cuteCall = reinterpret_cast<CuteQQmlListModelCall23>(taken[23]);
      bool cuteGiven = cuteCall(this, row, count, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::removeRows(row, count, parent);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  bool QAbstractItemModel::removeColumns(int column, int count, const
  //      QModelIndex &parent)
  bool removeColumns(
      int column,
      int count,
      const QModelIndex &parent) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQQmlListModelCall24 cuteCall = reinterpret_cast<CuteQQmlListModelCall24>(taken[24]);
      bool cuteGiven = cuteCall(this, column, count, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::removeColumns(column, count, parent);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  bool QAbstractItemModel::moveRows(const QModelIndex &sourceParent,
  //      int sourceRow, int count, const QModelIndex &destinationParent,
  //      int destinationChild)
  bool moveRows(
      const QModelIndex &sourceParent,
      int sourceRow,
      int count,
      const QModelIndex &destinationParent,
      int destinationChild) override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQQmlListModelCall25 cuteCall = reinterpret_cast<CuteQQmlListModelCall25>(taken[25]);
      bool cuteGiven = cuteCall(this, &sourceParent, sourceRow, count, &destinationParent, destinationChild, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::moveRows(sourceParent, sourceRow, count, destinationParent, destinationChild);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  bool QAbstractItemModel::moveColumns(const QModelIndex &sourceParent,
  //      int sourceColumn, int count, const QModelIndex
  //      &destinationParent, int destinationChild)
  bool moveColumns(
      const QModelIndex &sourceParent,
      int sourceColumn,
      int count,
      const QModelIndex &destinationParent,
      int destinationChild) override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQQmlListModelCall26 cuteCall = reinterpret_cast<CuteQQmlListModelCall26>(taken[26]);
      bool cuteGiven = cuteCall(this, &sourceParent, sourceColumn, count, &destinationParent, destinationChild, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::moveColumns(sourceParent, sourceColumn, count, destinationParent, destinationChild);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  void QAbstractItemModel::fetchMore(const QModelIndex &parent)
  void fetchMore(const QModelIndex &parent) override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQQmlListModelCall27 cuteCall = reinterpret_cast<CuteQQmlListModelCall27>(taken[27]);
      cuteCall(this, &parent, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemModel::fetchMore(parent);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  bool QAbstractItemModel::canFetchMore(const QModelIndex &parent)
  //      const
  bool canFetchMore(const QModelIndex &parent) const override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQQmlListModelCall28 cuteCall = reinterpret_cast<CuteQQmlListModelCall28>(taken[28]);
      bool cuteGiven = cuteCall(this, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::canFetchMore(parent);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  void QAbstractItemModel::sort(int column, Qt::SortOrder order)
  void sort(int column, Qt::SortOrder order) override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQQmlListModelCall29 cuteCall = reinterpret_cast<CuteQQmlListModelCall29>(taken[29]);
      cuteCall(this, column, static_cast<int>(order), &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemModel::sort(column, order);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QModelIndex QAbstractItemModel::buddy(const QModelIndex &index) const
  QModelIndex buddy(const QModelIndex &index) const override {
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQQmlListModelCall30 cuteCall = reinterpret_cast<CuteQQmlListModelCall30>(taken[30]);
      const QModelIndex * cuteGiven = cuteCall(this, &index, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractItemModel::buddy(index);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QModelIndexList QAbstractItemModel::match(const QModelIndex &start,
  //      int role, const QVariant &value, int hits, Qt::MatchFlags flags)
  //      const
  QModelIndexList match(
      const QModelIndex &start,
      int role,
      const QVariant &value,
      int hits,
      Qt::MatchFlags flags) const override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQQmlListModelCall31 cuteCall = reinterpret_cast<CuteQQmlListModelCall31>(taken[31]);
      const QList<QModelIndex> * cuteGiven = cuteCall(this, &start, role, &value, hits, static_cast<int>(flags.toInt()), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractItemModel::match(start, role, value, hits, flags);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QSize QAbstractItemModel::span(const QModelIndex &index) const
  QSize span(const QModelIndex &index) const override {
    if (taken[32]) {
      int cuteHandled = 0;
      CuteQQmlListModelCall32 cuteCall = reinterpret_cast<CuteQQmlListModelCall32>(taken[32]);
      const QSize * cuteGiven = cuteCall(this, &index, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractItemModel::span(index);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  void QAbstractItemModel::multiData(const QModelIndex &index,
  //      QModelRoleDataSpan roleDataSpan) const
  void multiData(
      const QModelIndex &index,
      QModelRoleDataSpan roleDataSpan) const override {
    if (taken[33]) {
      int cuteHandled = 0;
      CuteQQmlListModelCall33 cuteCall = reinterpret_cast<CuteQQmlListModelCall33>(taken[33]);
      cuteCall(this, &index, &roleDataSpan, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemModel::multiData(index, roleDataSpan);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  bool QAbstractItemModel::submit()
  bool submit() override {
    if (taken[34]) {
      int cuteHandled = 0;
      CuteQQmlListModelCall34 cuteCall = reinterpret_cast<CuteQQmlListModelCall34>(taken[34]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::submit();
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  void QAbstractItemModel::revert()
  void revert() override {
    if (taken[35]) {
      int cuteHandled = 0;
      CuteQQmlListModelCall35 cuteCall = reinterpret_cast<CuteQQmlListModelCall35>(taken[35]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemModel::revert();
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  void QAbstractItemModel::resetInternalData()
  void resetInternalData() override {
    if (taken[36]) {
      int cuteHandled = 0;
      CuteQQmlListModelCall36 cuteCall = reinterpret_cast<CuteQQmlListModelCall36>(taken[36]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemModel::resetInternalData();
  }
#endif  // QT_CONFIG(itemmodel)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[37]) {
      int cuteHandled = 0;
      CuteQQmlListModelCall37 cuteCall = reinterpret_cast<CuteQQmlListModelCall37>(taken[37]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[38]) {
      int cuteHandled = 0;
      CuteQQmlListModelCall38 cuteCall = reinterpret_cast<CuteQQmlListModelCall38>(taken[38]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[39]) {
      int cuteHandled = 0;
      CuteQQmlListModelCall39 cuteCall = reinterpret_cast<CuteQQmlListModelCall39>(taken[39]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[40]) {
      int cuteHandled = 0;
      CuteQQmlListModelCall40 cuteCall = reinterpret_cast<CuteQQmlListModelCall40>(taken[40]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[41]) {
      int cuteHandled = 0;
      CuteQQmlListModelCall41 cuteCall = reinterpret_cast<CuteQQmlListModelCall41>(taken[41]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[42]) {
      int cuteHandled = 0;
      CuteQQmlListModelCall42 cuteCall = reinterpret_cast<CuteQQmlListModelCall42>(taken[42]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[43]) {
      int cuteHandled = 0;
      CuteQQmlListModelCall43 cuteCall = reinterpret_cast<CuteQQmlListModelCall43>(taken[43]);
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
    return cuteClassMeta ? cuteClassMeta : QQmlListModel::metaObject();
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
    return QQmlListModel::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QQmlListModel::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK13QQmlListModel10metaObjectEv(
    const QQmlListModel *self) {
  return self->metaObject();
}

//  void *QQmlListModel::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN13QQmlListModel11qt_metacastEPKc(
    QQmlListModel *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQmlListModel::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN13QQmlListModel11qt_metacallEN11QMetaObject4CallEiPPv(
    QQmlListModel *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQmlListModel::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN13QQmlListModel2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQmlListModel::tr(s, c, n));
}

//  QQmlListModel::QQmlListModel(QObject *parent)
extern "C" Q_DECL_EXPORT
QQmlListModel *ritual_ZN13QQmlListModelC1EP7QObject(QObject *parent) {
  return new CuteQQmlListModel(parent);
}

//  QQmlListModel::~QQmlListModel()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QQmlListModelD1Ev(QQmlListModel *self) {
  delete self;
}

//  QModelIndex QQmlListModel::index(int row, int column, const QModelIndex
//      &parent) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZNK13QQmlListModel5indexEiiRK11QModelIndex(
    const QQmlListModel *self,
    int row,
    int column,
    const QModelIndex *parent) {
  return new QModelIndex(self->index(row, column, *parent));
}

//  int QQmlListModel::rowCount(const QModelIndex &parent) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13QQmlListModel8rowCountERK11QModelIndex(
    const QQmlListModel *self,
    const QModelIndex *parent) {
  return self->rowCount(*parent);
}

//  QVariant QQmlListModel::data(const QModelIndex &index, int role) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK13QQmlListModel4dataERK11QModelIndexi(
    const QQmlListModel *self,
    const QModelIndex *index,
    int role) {
  return new QVariant(self->data(*index, role));
}

//  bool QQmlListModel::setData(const QModelIndex &index, const QVariant
//      &value, int role)
extern "C" Q_DECL_EXPORT
bool ritual_ZN13QQmlListModel7setDataERK11QModelIndexRK8QVarianti(
    QQmlListModel *self,
    const QModelIndex *index,
    const QVariant *value,
    int role) {
  return self->setData(*index, *value, role);
}

//  QHash<int, QByteArray> QQmlListModel::roleNames() const
extern "C" Q_DECL_EXPORT
QHash<int, QByteArray> *ritual_ZNK13QQmlListModel9roleNamesEv(
    const QQmlListModel *self) {
  return new QHash<int, QByteArray>(self->roleNames());
}

//  QVariant QQmlListModel::data(int index, int role) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK13QQmlListModel4dataEii(
    const QQmlListModel *self,
    int index,
    int role) {
  return new QVariant(self->data(index, role));
}

//  int QQmlListModel::count() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13QQmlListModel5countEv(const QQmlListModel *self) {
  return self->count();
}

//  void QQmlListModel::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QQmlListModel5clearEv(QQmlListModel *self) {
  self->clear();
}

//  void QQmlListModel::remove(QQmlV4FunctionPtr args)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QQmlListModel6removeEP14QQmlV4Function(
    QQmlListModel *self,
    QQmlV4FunctionPtr args) {
  self->remove(args);
}

//  void QQmlListModel::append(QQmlV4FunctionPtr args)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QQmlListModel6appendEP14QQmlV4Function(
    QQmlListModel *self,
    QQmlV4FunctionPtr args) {
  self->append(args);
}

//  void QQmlListModel::insert(QQmlV4FunctionPtr args)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QQmlListModel6insertEP14QQmlV4Function(
    QQmlListModel *self,
    QQmlV4FunctionPtr args) {
  self->insert(args);
}

//  QJSValue QQmlListModel::get(int index) const
extern "C" Q_DECL_EXPORT
QJSValue *ritual_ZNK13QQmlListModel3getEi(
    const QQmlListModel *self,
    int index) {
  return new QJSValue(self->get(index));
}

//  void QQmlListModel::set(int index, const QJSValue &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QQmlListModel3setEiRK8QJSValue(
    QQmlListModel *self,
    int index,
    const QJSValue *value) {
  self->set(index, *value);
}

//  void QQmlListModel::setProperty(int index, const QString &property, const
//      QVariant &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QQmlListModel11setPropertyEiRK7QStringRK8QVariant(
    QQmlListModel *self,
    int index,
    const QString *property,
    const QVariant *value) {
  self->setProperty(index, *property, *value);
}

//  void QQmlListModel::move(int from, int to, int count)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QQmlListModel4moveEiii(
    QQmlListModel *self,
    int from,
    int to,
    int count) {
  self->move(from, to, count);
}

//  void QQmlListModel::sync()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QQmlListModel4syncEv(QQmlListModel *self) {
  self->sync();
}

//  QQmlListModelWorkerAgent *QQmlListModel::agent()
extern "C" Q_DECL_EXPORT
QQmlListModelWorkerAgent *ritual_ZN13QQmlListModel5agentEv(
    QQmlListModel *self) {
  return self->agent();
}

//  bool QQmlListModel::dynamicRoles() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QQmlListModel12dynamicRolesEv(const QQmlListModel *self) {
  return self->dynamicRoles();
}

//  void QQmlListModel::setDynamicRoles(bool enableDynamicRoles)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QQmlListModel15setDynamicRolesEb(
    QQmlListModel *self,
    bool enableDynamicRoles) {
  self->setDynamicRoles(enableDynamicRoles);
}

//  ListModel *QQmlListModel::listModel() const
extern "C" Q_DECL_EXPORT
ListModel *ritual_ZNK13QQmlListModel9listModelEv(const QQmlListModel *self) {
  return self->listModel();
}

//  void QQmlListModel::countChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QQmlListModel12countChangedEv(QQmlListModel *self) {
  self->countChanged();
}

//  QQmlListModel::QQmlListModel(QQmlListModel *orig,
//      QQmlListModelWorkerAgent *agent)
extern "C" Q_DECL_EXPORT
QQmlListModel *ritual_ZN13QQmlListModelC1EPS_P24QQmlListModelWorkerAgent(
    QQmlListModel *orig,
    QQmlListModelWorkerAgent *agent) {
  return new CuteQQmlListModel(orig, agent);
}

//  QQmlListModel::QQmlListModel(const QQmlListModel *owner, ListModel *data,
//      QV4::ExecutionEngine *engine, QObject *parent)
extern "C" Q_DECL_EXPORT
QQmlListModel *ritual_ZN13QQmlListModelC1EPKS_P9ListModelPN3QV415ExecutionEngineEP7QObject(
    const QQmlListModel *owner,
    ListModel *data,
    QV4::ExecutionEngine *engine,
    QObject *parent) {
  return new CuteQQmlListModel(owner, data, engine, parent);
}

//  QV4::ExecutionEngine *QQmlListModel::engine() const
extern "C" Q_DECL_EXPORT
QV4::ExecutionEngine *ritual_ZNK13QQmlListModel6engineEv(
    const QQmlListModel *self) {
  return self->engine();
}

//  bool QQmlListModel::canMove(int from, int to, int n) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QQmlListModel7canMoveEiii(
    const QQmlListModel *self,
    int from,
    int to,
    int n) {
  return self->canMove(from, to, n);
}

//  bool QQmlListModel::sync(QQmlListModel *src, QQmlListModel *target)
extern "C" Q_DECL_EXPORT
bool ritual_ZN13QQmlListModel4syncEPS_S0_(
    QQmlListModel *src,
    QQmlListModel *target) {
  return QQmlListModel::sync(src, target);
}

//  QQmlListModel *QQmlListModel::createWithOwner(QQmlListModel *newOwner)
extern "C" Q_DECL_EXPORT
QQmlListModel *ritual_ZN13QQmlListModel15createWithOwnerEPS_(
    QQmlListModel *newOwner) {
  return QQmlListModel::createWithOwner(newOwner);
}

//  void QQmlListModel::emitItemsChanged(int index, int count, const
//      QList<int> &roles)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QQmlListModel16emitItemsChangedEiiRK5QListIiE(
    QQmlListModel *self,
    int index,
    int count,
    const QList<int> *roles) {
  self->emitItemsChanged(index, count, *roles);
}

//  void QQmlListModel::emitItemsAboutToBeInserted(int index, int count)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QQmlListModel26emitItemsAboutToBeInsertedEii(
    QQmlListModel *self,
    int index,
    int count) {
  self->emitItemsAboutToBeInserted(index, count);
}

//  void QQmlListModel::emitItemsInserted()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QQmlListModel17emitItemsInsertedEv(QQmlListModel *self) {
  self->emitItemsInserted();
}

//  void QQmlListModel::removeElements(int index, int removeCount)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QQmlListModel14removeElementsEii(
    QQmlListModel *self,
    int index,
    int removeCount) {
  self->removeElements(index, removeCount);
}

//  void QQmlListModel::updateTranslations()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QQmlListModel18updateTranslationsEv(QQmlListModel *self) {
  self->updateTranslations();
}

//  a Python function taken by a CuteQQmlListModel, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlListModel(
    QQmlListModel *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlListModel *>(self)->take(key, call);
}

//  the method list moc wrote for QQmlListModel, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQmlListModel() {
  return &QQmlListModel::staticMetaObject;
}

//  QModelIndex QQmlListModel::index(int row, int column, const QModelIndex
//      &parent) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_own_ZNK13QQmlListModel5indexEiiRK11QModelIndex(
    const QQmlListModel *self,
    int row,
    int column,
    const QModelIndex *parent) {
  return new QModelIndex(self->QQmlListModel::index(row, column, *parent));
}

//  int QQmlListModel::rowCount(const QModelIndex &parent) const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK13QQmlListModel8rowCountERK11QModelIndex(
    const QQmlListModel *self,
    const QModelIndex *parent) {
  return self->QQmlListModel::rowCount(*parent);
}

//  QVariant QQmlListModel::data(const QModelIndex &index, int role) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZNK13QQmlListModel4dataERK11QModelIndexi(
    const QQmlListModel *self,
    const QModelIndex *index,
    int role) {
  return new QVariant(self->QQmlListModel::data(*index, role));
}

//  bool QQmlListModel::setData(const QModelIndex &index, const QVariant
//      &value, int role)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN13QQmlListModel7setDataERK11QModelIndexRK8QVarianti(
    QQmlListModel *self,
    const QModelIndex *index,
    const QVariant *value,
    int role) {
  return self->QQmlListModel::setData(*index, *value, role);
}

#endif  // QT_CONFIG(qml_list_model)
#endif  // QT_CONFIG(qml_list_model)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(qml_list_model)
#if QT_CONFIG(qml_list_model)
#include <QtCore/qlist.h>

//  reads the data member QQmlListModelWorkerAgent * QQmlListModel::m_agent
extern "C" Q_DECL_EXPORT
QQmlListModelWorkerAgent *ritual_get_13QQmlListModel7m_agent(
    QQmlListModel *self) {
  return self->m_agent;
}

//  writes the data member QQmlListModelWorkerAgent * QQmlListModel::m_agent
extern "C" Q_DECL_EXPORT
void ritual_set_13QQmlListModel7m_agent(
    QQmlListModel *self,
    QQmlListModelWorkerAgent *value) {
  self->m_agent = value;
}

//  reads the data member QV4::ExecutionEngine * QQmlListModel::m_engine
extern "C" Q_DECL_EXPORT
QV4::ExecutionEngine *ritual_get_13QQmlListModel8m_engine(
    QQmlListModel *self) {
  return self->m_engine;
}

//  writes the data member QV4::ExecutionEngine * QQmlListModel::m_engine
extern "C" Q_DECL_EXPORT
void ritual_set_13QQmlListModel8m_engine(
    QQmlListModel *self,
    QV4::ExecutionEngine *value) {
  self->m_engine = value;
}

//  reads the data member bool QQmlListModel::m_mainThread
extern "C" Q_DECL_EXPORT
bool ritual_get_13QQmlListModel12m_mainThread(QQmlListModel *self) {
  return self->m_mainThread;
}

//  writes the data member bool QQmlListModel::m_mainThread
extern "C" Q_DECL_EXPORT
void ritual_set_13QQmlListModel12m_mainThread(
    QQmlListModel *self,
    bool value) {
  self->m_mainThread = value;
}

//  reads the data member bool QQmlListModel::m_primary
extern "C" Q_DECL_EXPORT
bool ritual_get_13QQmlListModel9m_primary(QQmlListModel *self) {
  return self->m_primary;
}

//  writes the data member bool QQmlListModel::m_primary
extern "C" Q_DECL_EXPORT
void ritual_set_13QQmlListModel9m_primary(QQmlListModel *self, bool value) {
  self->m_primary = value;
}

//  reads the data member bool QQmlListModel::m_ownAgent
extern "C" Q_DECL_EXPORT
bool ritual_get_13QQmlListModel10m_ownAgent(QQmlListModel *self) {
  return self->m_ownAgent;
}

//  writes the data member bool QQmlListModel::m_ownAgent
extern "C" Q_DECL_EXPORT
void ritual_set_13QQmlListModel10m_ownAgent(
    QQmlListModel *self,
    bool value) {
  self->m_ownAgent = value;
}

//  reads the data member bool QQmlListModel::m_dynamicRoles
extern "C" Q_DECL_EXPORT
bool ritual_get_13QQmlListModel14m_dynamicRoles(QQmlListModel *self) {
  return self->m_dynamicRoles;
}

//  writes the data member bool QQmlListModel::m_dynamicRoles
extern "C" Q_DECL_EXPORT
void ritual_set_13QQmlListModel14m_dynamicRoles(
    QQmlListModel *self,
    bool value) {
  self->m_dynamicRoles = value;
}

//  reads the data member ListLayout * QQmlListModel::m_layout
extern "C" Q_DECL_EXPORT
ListLayout *ritual_get_13QQmlListModel8m_layout(QQmlListModel *self) {
  return self->m_layout;
}

//  writes the data member ListLayout * QQmlListModel::m_layout
extern "C" Q_DECL_EXPORT
void ritual_set_13QQmlListModel8m_layout(
    QQmlListModel *self,
    ListLayout *value) {
  self->m_layout = value;
}

//  reads the data member ListModel * QQmlListModel::m_listModel
extern "C" Q_DECL_EXPORT
ListModel *ritual_get_13QQmlListModel11m_listModel(QQmlListModel *self) {
  return self->m_listModel;
}

//  writes the data member ListModel * QQmlListModel::m_listModel
extern "C" Q_DECL_EXPORT
void ritual_set_13QQmlListModel11m_listModel(
    QQmlListModel *self,
    ListModel *value) {
  self->m_listModel = value;
}

//  reads the data member QList<QString> QQmlListModel::m_roles
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_13QQmlListModel7m_roles(QQmlListModel *self) {
  return &self->m_roles;
}

//  writes the data member QList<QString> QQmlListModel::m_roles
extern "C" Q_DECL_EXPORT
void ritual_set_13QQmlListModel7m_roles(
    QQmlListModel *self,
    const QList<QString> *value) {
  self->m_roles = *value;
}

#endif  // QT_CONFIG(qml_list_model)
#endif  // QT_CONFIG(qml_list_model)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(qml_list_model)
#if QT_CONFIG(qml_list_model)

//  QHash<int, QByteArray> QQmlListModel::roleNames() const
extern "C" Q_DECL_EXPORT
QHash<int, QByteArray> *ritual_own_ZNK13QQmlListModel9roleNamesEv(
    const QQmlListModel *self) {
  return new QHash<int, QByteArray>(self->QQmlListModel::roleNames());
}

#endif  // QT_CONFIG(qml_list_model)
#endif  // QT_CONFIG(qml_list_model)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(qml_list_model)
#if QT_CONFIG(qml_list_model)

//  reads the data member QList<class DynamicRoleModelNode *>
//      QQmlListModel::m_modelObjects
extern "C" Q_DECL_EXPORT
QList<DynamicRoleModelNode *> *ritual_get_13QQmlListModel14m_modelObjects(
    QQmlListModel *self) {
  return &self->m_modelObjects;
}

//  writes the data member QList<class DynamicRoleModelNode *>
//      QQmlListModel::m_modelObjects
extern "C" Q_DECL_EXPORT
void ritual_set_13QQmlListModel14m_modelObjects(
    QQmlListModel *self,
    const QList<DynamicRoleModelNode *> *value) {
  self->m_modelObjects = *value;
}

#endif  // QT_CONFIG(qml_list_model)
#endif  // QT_CONFIG(qml_list_model)
