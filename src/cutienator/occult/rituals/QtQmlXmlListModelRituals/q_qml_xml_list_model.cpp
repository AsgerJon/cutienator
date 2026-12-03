//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlXmlListModel/6.12.0/QtQmlXmlListModel/private/qqmlxmllistmodel_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQml/qtqmlglobal.h>
#include <QtCore/qglobal.h>
#include <QtQmlXmlListModel/6.12.0/QtQmlXmlListModel/private/qtqmlxmllistmodelglobal_p.h>
#include <QtQmlXmlListModel/QtQmlXmlListModel>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlXmlListModel/6.12.0/QtQmlXmlListModel/private/qqmlxmllistmodel_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#if QT_CONFIG(itemmodel)
#include <QtCore/qabstractitemmodel.h>
#endif
#include <QtCore/qvariant.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qurl.h>
#include <QtCore/qsize.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>
#include <cstring>
#include <QtQml/QQmlListProperty>

//  A QQmlXmlListModel that Python can take functions over in. Every QQmlXmlListModel
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(itemmodel)
typedef const QModelIndex * (*CuteQQmlXmlListModelCall0)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef int (*CuteQQmlXmlListModelCall1)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QVariant * (*CuteQQmlXmlListModelCall2)(const void *, const QModelIndex *, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QHash<int, QByteArray> * (*CuteQQmlXmlListModelCall3)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
typedef void (*CuteQQmlXmlListModelCall4)(const void *, int *);
typedef void (*CuteQQmlXmlListModelCall5)(const void *, int *);
#if QT_CONFIG(itemmodel)
typedef const QModelIndex * (*CuteQQmlXmlListModelCall6)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQQmlXmlListModelCall7)(const void *, const QMimeData *, int, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef int (*CuteQQmlXmlListModelCall8)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QModelIndex * (*CuteQQmlXmlListModelCall9)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef int (*CuteQQmlXmlListModelCall10)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQQmlXmlListModelCall11)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQQmlXmlListModelCall12)(const void *, const QModelIndex *, const QVariant *, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QVariant * (*CuteQQmlXmlListModelCall13)(const void *, int, int, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQQmlXmlListModelCall14)(const void *, int, int, const QVariant *, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QMap<int, QVariant> * (*CuteQQmlXmlListModelCall15)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQQmlXmlListModelCall16)(const void *, const QModelIndex *, const QMap<int, QVariant> *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQQmlXmlListModelCall17)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QList<QString> * (*CuteQQmlXmlListModelCall18)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void * (*CuteQQmlXmlListModelCall19)(const void *, const QList<QModelIndex> *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQQmlXmlListModelCall20)(const void *, const QMimeData *, int, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef int (*CuteQQmlXmlListModelCall21)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef int (*CuteQQmlXmlListModelCall22)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQQmlXmlListModelCall23)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQQmlXmlListModelCall24)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQQmlXmlListModelCall25)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQQmlXmlListModelCall26)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQQmlXmlListModelCall27)(const void *, const QModelIndex *, int, int, const QModelIndex *, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQQmlXmlListModelCall28)(const void *, const QModelIndex *, int, int, const QModelIndex *, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQQmlXmlListModelCall29)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQQmlXmlListModelCall30)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQQmlXmlListModelCall31)(const void *, int, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QModelIndex * (*CuteQQmlXmlListModelCall32)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QList<QModelIndex> * (*CuteQQmlXmlListModelCall33)(const void *, const QModelIndex *, int, const QVariant *, int, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QSize * (*CuteQQmlXmlListModelCall34)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQQmlXmlListModelCall35)(const void *, const QModelIndex *, const QModelRoleDataSpan *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQQmlXmlListModelCall36)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQQmlXmlListModelCall37)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQQmlXmlListModelCall38)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQmlXmlListModelCall39)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQmlXmlListModelCall40)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlXmlListModelCall41)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlXmlListModelCall42)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlXmlListModelCall43)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlXmlListModelCall44)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlXmlListModelCall45)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQmlXmlListModel : public QQmlXmlListModel {
public:
  using QQmlXmlListModel::QQmlXmlListModel;
  void *taken[46] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel5indexEiiRK11QModelIndex")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel8rowCountERK11QModelIndex")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel4dataERK11QModelIndexi")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel9roleNamesEv")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN16QQmlParserStatus10classBeginEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQmlParserStatus17componentCompleteEv")) {
      taken[5] = call;
      return true;
    }
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel7siblingEiiRK11QModelIndex")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel12dropMimeDataEPK9QMimeDataN2Qt10DropActionEiiRK11QModelIndex")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel5flagsERK11QModelIndex")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel6parentERK11QModelIndex")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel11columnCountERK11QModelIndex")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel11hasChildrenERK11QModelIndex")) {
      taken[11] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel7setDataERK11QModelIndexRK8QVarianti")) {
      taken[12] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel10headerDataEiN2Qt11OrientationEi")) {
      taken[13] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel13setHeaderDataEiN2Qt11OrientationERK8QVarianti")) {
      taken[14] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel8itemDataERK11QModelIndex")) {
      taken[15] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel11setItemDataERK11QModelIndexRK4QMapIi8QVariantE")) {
      taken[16] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel13clearItemDataERK11QModelIndex")) {
      taken[17] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel9mimeTypesEv")) {
      taken[18] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel8mimeDataERK5QListI11QModelIndexE")) {
      taken[19] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel15canDropMimeDataEPK9QMimeDataN2Qt10DropActionEiiRK11QModelIndex")) {
      taken[20] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel20supportedDropActionsEv")) {
      taken[21] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel20supportedDragActionsEv")) {
      taken[22] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel10insertRowsEiiRK11QModelIndex")) {
      taken[23] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel13insertColumnsEiiRK11QModelIndex")) {
      taken[24] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel10removeRowsEiiRK11QModelIndex")) {
      taken[25] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel13removeColumnsEiiRK11QModelIndex")) {
      taken[26] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel8moveRowsERK11QModelIndexiiS2_i")) {
      taken[27] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel11moveColumnsERK11QModelIndexiiS2_i")) {
      taken[28] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel9fetchMoreERK11QModelIndex")) {
      taken[29] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel12canFetchMoreERK11QModelIndex")) {
      taken[30] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel4sortEiN2Qt9SortOrderE")) {
      taken[31] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel5buddyERK11QModelIndex")) {
      taken[32] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel5matchERK11QModelIndexiRK8QVarianti6QFlagsIN2Qt9MatchFlagEE")) {
      taken[33] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel4spanERK11QModelIndex")) {
      taken[34] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel9multiDataERK11QModelIndex18QModelRoleDataSpan")) {
      taken[35] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel6submitEv")) {
      taken[36] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel6revertEv")) {
      taken[37] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel17resetInternalDataEv")) {
      taken[38] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[39] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[40] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[41] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[42] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[43] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[44] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[45] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if QT_CONFIG(itemmodel)
  //  QModelIndex QQmlXmlListModel::index(int row, int column, const
  //      QModelIndex &parent) const
  QModelIndex index(
      int row,
      int column,
      const QModelIndex &parent) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQQmlXmlListModelCall0 cuteCall = reinterpret_cast<CuteQQmlXmlListModelCall0>(taken[0]);
      const QModelIndex * cuteGiven = cuteCall(this, row, column, &parent, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QQmlXmlListModel::index(row, column, parent);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  int QQmlXmlListModel::rowCount(const QModelIndex &parent) const
  int rowCount(const QModelIndex &parent) const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQQmlXmlListModelCall1 cuteCall = reinterpret_cast<CuteQQmlXmlListModelCall1>(taken[1]);
      int cuteGiven = cuteCall(this, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQmlXmlListModel::rowCount(parent);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QVariant QQmlXmlListModel::data(const QModelIndex &index, int role)
  //      const
  QVariant data(const QModelIndex &index, int role) const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQQmlXmlListModelCall2 cuteCall = reinterpret_cast<CuteQQmlXmlListModelCall2>(taken[2]);
      const QVariant * cuteGiven = cuteCall(this, &index, role, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QQmlXmlListModel::data(index, role);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QHash<int, QByteArray> QQmlXmlListModel::roleNames() const
  QHash<int, QByteArray> roleNames() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQQmlXmlListModelCall3 cuteCall = reinterpret_cast<CuteQQmlXmlListModelCall3>(taken[3]);
      const QHash<int, QByteArray> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QQmlXmlListModel::roleNames();
  }
#endif  // QT_CONFIG(itemmodel)

  //  void QQmlXmlListModel::classBegin()
  void classBegin() override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQQmlXmlListModelCall4 cuteCall = reinterpret_cast<CuteQQmlXmlListModelCall4>(taken[4]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQmlXmlListModel::classBegin();
  }

  //  void QQmlXmlListModel::componentComplete()
  void componentComplete() override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQQmlXmlListModelCall5 cuteCall = reinterpret_cast<CuteQQmlXmlListModelCall5>(taken[5]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQmlXmlListModel::componentComplete();
  }

#if QT_CONFIG(itemmodel)
  //  QModelIndex QAbstractListModel::sibling(int row, int column, const
  //      QModelIndex &idx) const
  QModelIndex sibling(
      int row,
      int column,
      const QModelIndex &idx) const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQQmlXmlListModelCall6 cuteCall = reinterpret_cast<CuteQQmlXmlListModelCall6>(taken[6]);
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
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQQmlXmlListModelCall7 cuteCall = reinterpret_cast<CuteQQmlXmlListModelCall7>(taken[7]);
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
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQQmlXmlListModelCall8 cuteCall = reinterpret_cast<CuteQQmlXmlListModelCall8>(taken[8]);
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
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQQmlXmlListModelCall9 cuteCall = reinterpret_cast<CuteQQmlXmlListModelCall9>(taken[9]);
      const QModelIndex * cuteGiven = cuteCall(this, &child, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractListModel::parent(child);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  int QAbstractListModel::columnCount(const QModelIndex &parent) const
  int columnCount(const QModelIndex &parent) const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQQmlXmlListModelCall10 cuteCall = reinterpret_cast<CuteQQmlXmlListModelCall10>(taken[10]);
      int cuteGiven = cuteCall(this, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractListModel::columnCount(parent);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  bool QAbstractListModel::hasChildren(const QModelIndex &parent) const
  bool hasChildren(const QModelIndex &parent) const override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQQmlXmlListModelCall11 cuteCall = reinterpret_cast<CuteQQmlXmlListModelCall11>(taken[11]);
      bool cuteGiven = cuteCall(this, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractListModel::hasChildren(parent);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  bool QAbstractItemModel::setData(const QModelIndex &index, const
  //      QVariant &value, int role)
  bool setData(
      const QModelIndex &index,
      const QVariant &value,
      int role) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQQmlXmlListModelCall12 cuteCall = reinterpret_cast<CuteQQmlXmlListModelCall12>(taken[12]);
      bool cuteGiven = cuteCall(this, &index, &value, role, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::setData(index, value, role);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QVariant QAbstractItemModel::headerData(int section, Qt::Orientation
  //      orientation, int role) const
  QVariant headerData(
      int section,
      Qt::Orientation orientation,
      int role) const override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQQmlXmlListModelCall13 cuteCall = reinterpret_cast<CuteQQmlXmlListModelCall13>(taken[13]);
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
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQQmlXmlListModelCall14 cuteCall = reinterpret_cast<CuteQQmlXmlListModelCall14>(taken[14]);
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
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQQmlXmlListModelCall15 cuteCall = reinterpret_cast<CuteQQmlXmlListModelCall15>(taken[15]);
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
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQQmlXmlListModelCall16 cuteCall = reinterpret_cast<CuteQQmlXmlListModelCall16>(taken[16]);
      bool cuteGiven = cuteCall(this, &index, &roles, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::setItemData(index, roles);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  bool QAbstractItemModel::clearItemData(const QModelIndex &index)
  bool clearItemData(const QModelIndex &index) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQQmlXmlListModelCall17 cuteCall = reinterpret_cast<CuteQQmlXmlListModelCall17>(taken[17]);
      bool cuteGiven = cuteCall(this, &index, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::clearItemData(index);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QStringList QAbstractItemModel::mimeTypes() const
  QStringList mimeTypes() const override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQQmlXmlListModelCall18 cuteCall = reinterpret_cast<CuteQQmlXmlListModelCall18>(taken[18]);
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
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQQmlXmlListModelCall19 cuteCall = reinterpret_cast<CuteQQmlXmlListModelCall19>(taken[19]);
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
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQQmlXmlListModelCall20 cuteCall = reinterpret_cast<CuteQQmlXmlListModelCall20>(taken[20]);
      bool cuteGiven = cuteCall(this, data, static_cast<int>(action), row, column, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::canDropMimeData(data, action, row, column, parent);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  Qt::DropActions QAbstractItemModel::supportedDropActions() const
  Qt::DropActions supportedDropActions() const override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQQmlXmlListModelCall21 cuteCall = reinterpret_cast<CuteQQmlXmlListModelCall21>(taken[21]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return QFlags<Qt::DropAction>::fromInt(cuteGiven);
    }
    return QAbstractItemModel::supportedDropActions();
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  Qt::DropActions QAbstractItemModel::supportedDragActions() const
  Qt::DropActions supportedDragActions() const override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQQmlXmlListModelCall22 cuteCall = reinterpret_cast<CuteQQmlXmlListModelCall22>(taken[22]);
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
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQQmlXmlListModelCall23 cuteCall = reinterpret_cast<CuteQQmlXmlListModelCall23>(taken[23]);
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
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQQmlXmlListModelCall24 cuteCall = reinterpret_cast<CuteQQmlXmlListModelCall24>(taken[24]);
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
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQQmlXmlListModelCall25 cuteCall = reinterpret_cast<CuteQQmlXmlListModelCall25>(taken[25]);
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
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQQmlXmlListModelCall26 cuteCall = reinterpret_cast<CuteQQmlXmlListModelCall26>(taken[26]);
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
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQQmlXmlListModelCall27 cuteCall = reinterpret_cast<CuteQQmlXmlListModelCall27>(taken[27]);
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
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQQmlXmlListModelCall28 cuteCall = reinterpret_cast<CuteQQmlXmlListModelCall28>(taken[28]);
      bool cuteGiven = cuteCall(this, &sourceParent, sourceColumn, count, &destinationParent, destinationChild, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::moveColumns(sourceParent, sourceColumn, count, destinationParent, destinationChild);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  void QAbstractItemModel::fetchMore(const QModelIndex &parent)
  void fetchMore(const QModelIndex &parent) override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQQmlXmlListModelCall29 cuteCall = reinterpret_cast<CuteQQmlXmlListModelCall29>(taken[29]);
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
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQQmlXmlListModelCall30 cuteCall = reinterpret_cast<CuteQQmlXmlListModelCall30>(taken[30]);
      bool cuteGiven = cuteCall(this, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::canFetchMore(parent);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  void QAbstractItemModel::sort(int column, Qt::SortOrder order)
  void sort(int column, Qt::SortOrder order) override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQQmlXmlListModelCall31 cuteCall = reinterpret_cast<CuteQQmlXmlListModelCall31>(taken[31]);
      cuteCall(this, column, static_cast<int>(order), &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemModel::sort(column, order);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QModelIndex QAbstractItemModel::buddy(const QModelIndex &index) const
  QModelIndex buddy(const QModelIndex &index) const override {
    if (taken[32]) {
      int cuteHandled = 0;
      CuteQQmlXmlListModelCall32 cuteCall = reinterpret_cast<CuteQQmlXmlListModelCall32>(taken[32]);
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
    if (taken[33]) {
      int cuteHandled = 0;
      CuteQQmlXmlListModelCall33 cuteCall = reinterpret_cast<CuteQQmlXmlListModelCall33>(taken[33]);
      const QList<QModelIndex> * cuteGiven = cuteCall(this, &start, role, &value, hits, static_cast<int>(flags.toInt()), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractItemModel::match(start, role, value, hits, flags);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QSize QAbstractItemModel::span(const QModelIndex &index) const
  QSize span(const QModelIndex &index) const override {
    if (taken[34]) {
      int cuteHandled = 0;
      CuteQQmlXmlListModelCall34 cuteCall = reinterpret_cast<CuteQQmlXmlListModelCall34>(taken[34]);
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
    if (taken[35]) {
      int cuteHandled = 0;
      CuteQQmlXmlListModelCall35 cuteCall = reinterpret_cast<CuteQQmlXmlListModelCall35>(taken[35]);
      cuteCall(this, &index, &roleDataSpan, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemModel::multiData(index, roleDataSpan);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  bool QAbstractItemModel::submit()
  bool submit() override {
    if (taken[36]) {
      int cuteHandled = 0;
      CuteQQmlXmlListModelCall36 cuteCall = reinterpret_cast<CuteQQmlXmlListModelCall36>(taken[36]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::submit();
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  void QAbstractItemModel::revert()
  void revert() override {
    if (taken[37]) {
      int cuteHandled = 0;
      CuteQQmlXmlListModelCall37 cuteCall = reinterpret_cast<CuteQQmlXmlListModelCall37>(taken[37]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemModel::revert();
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  void QAbstractItemModel::resetInternalData()
  void resetInternalData() override {
    if (taken[38]) {
      int cuteHandled = 0;
      CuteQQmlXmlListModelCall38 cuteCall = reinterpret_cast<CuteQQmlXmlListModelCall38>(taken[38]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemModel::resetInternalData();
  }
#endif  // QT_CONFIG(itemmodel)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[39]) {
      int cuteHandled = 0;
      CuteQQmlXmlListModelCall39 cuteCall = reinterpret_cast<CuteQQmlXmlListModelCall39>(taken[39]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[40]) {
      int cuteHandled = 0;
      CuteQQmlXmlListModelCall40 cuteCall = reinterpret_cast<CuteQQmlXmlListModelCall40>(taken[40]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[41]) {
      int cuteHandled = 0;
      CuteQQmlXmlListModelCall41 cuteCall = reinterpret_cast<CuteQQmlXmlListModelCall41>(taken[41]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[42]) {
      int cuteHandled = 0;
      CuteQQmlXmlListModelCall42 cuteCall = reinterpret_cast<CuteQQmlXmlListModelCall42>(taken[42]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[43]) {
      int cuteHandled = 0;
      CuteQQmlXmlListModelCall43 cuteCall = reinterpret_cast<CuteQQmlXmlListModelCall43>(taken[43]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[44]) {
      int cuteHandled = 0;
      CuteQQmlXmlListModelCall44 cuteCall = reinterpret_cast<CuteQQmlXmlListModelCall44>(taken[44]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[45]) {
      int cuteHandled = 0;
      CuteQQmlXmlListModelCall45 cuteCall = reinterpret_cast<CuteQQmlXmlListModelCall45>(taken[45]);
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
    return cuteClassMeta ? cuteClassMeta : QQmlXmlListModel::metaObject();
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
    return QQmlXmlListModel::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QQmlXmlListModel::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK16QQmlXmlListModel10metaObjectEv(
    const QQmlXmlListModel *self) {
  return self->metaObject();
}

//  void *QQmlXmlListModel::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN16QQmlXmlListModel11qt_metacastEPKc(
    QQmlXmlListModel *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQmlXmlListModel::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN16QQmlXmlListModel11qt_metacallEN11QMetaObject4CallEiPPv(
    QQmlXmlListModel *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQmlXmlListModel::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN16QQmlXmlListModel2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQmlXmlListModel::tr(s, c, n));
}

//  QQmlXmlListModel::QQmlXmlListModel(QObject *parent)
extern "C" Q_DECL_EXPORT
QQmlXmlListModel *ritual_ZN16QQmlXmlListModelC1EP7QObject(QObject *parent) {
  return new CuteQQmlXmlListModel(parent);
}

//  QQmlXmlListModel::~QQmlXmlListModel()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlXmlListModelD1Ev(QQmlXmlListModel *self) {
  delete self;
}

//  QModelIndex QQmlXmlListModel::index(int row, int column, const
//      QModelIndex &parent) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZNK16QQmlXmlListModel5indexEiiRK11QModelIndex(
    const QQmlXmlListModel *self,
    int row,
    int column,
    const QModelIndex *parent) {
  return new QModelIndex(self->index(row, column, *parent));
}

//  int QQmlXmlListModel::rowCount(const QModelIndex &parent) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QQmlXmlListModel8rowCountERK11QModelIndex(
    const QQmlXmlListModel *self,
    const QModelIndex *parent) {
  return self->rowCount(*parent);
}

//  QVariant QQmlXmlListModel::data(const QModelIndex &index, int role) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK16QQmlXmlListModel4dataERK11QModelIndexi(
    const QQmlXmlListModel *self,
    const QModelIndex *index,
    int role) {
  return new QVariant(self->data(*index, role));
}

//  QHash<int, QByteArray> QQmlXmlListModel::roleNames() const
extern "C" Q_DECL_EXPORT
QHash<int, QByteArray> *ritual_ZNK16QQmlXmlListModel9roleNamesEv(
    const QQmlXmlListModel *self) {
  return new QHash<int, QByteArray>(self->roleNames());
}

//  int QQmlXmlListModel::count() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QQmlXmlListModel5countEv(const QQmlXmlListModel *self) {
  return self->count();
}

//  QUrl QQmlXmlListModel::source() const
extern "C" Q_DECL_EXPORT
QUrl *ritual_ZNK16QQmlXmlListModel6sourceEv(const QQmlXmlListModel *self) {
  return new QUrl(self->source());
}

//  void QQmlXmlListModel::setSource(const QUrl &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlXmlListModel9setSourceERK4QUrl(
    QQmlXmlListModel *self,
    const QUrl *a0) {
  self->setSource(*a0);
}

//  QString QQmlXmlListModel::query() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK16QQmlXmlListModel5queryEv(const QQmlXmlListModel *self) {
  return new QString(self->query());
}

//  void QQmlXmlListModel::setQuery(const QString &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlXmlListModel8setQueryERK7QString(
    QQmlXmlListModel *self,
    const QString *a0) {
  self->setQuery(*a0);
}

//  QQmlListProperty<QQmlXmlListModelRole> QQmlXmlListModel::roleObjects()
extern "C" Q_DECL_EXPORT
QQmlListProperty<QQmlXmlListModelRole> *ritual_ZN16QQmlXmlListModel11roleObjectsEv(
    QQmlXmlListModel *self) {
  return new QQmlListProperty<QQmlXmlListModelRole>(self->roleObjects());
}

//  void QQmlXmlListModel::appendRole(QQmlXmlListModelRole *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlXmlListModel10appendRoleEP20QQmlXmlListModelRole(
    QQmlXmlListModel *self,
    QQmlXmlListModelRole *a0) {
  self->appendRole(a0);
}

//  void QQmlXmlListModel::clearRole()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlXmlListModel9clearRoleEv(QQmlXmlListModel *self) {
  self->clearRole();
}

//  Status QQmlXmlListModel::status() const
extern "C" Q_DECL_EXPORT
QQmlXmlListModel::Status ritual_ZNK16QQmlXmlListModel6statusEv(
    const QQmlXmlListModel *self) {
  return self->status();
}

//  qreal QQmlXmlListModel::progress() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK16QQmlXmlListModel8progressEv(const QQmlXmlListModel *self) {
  return self->progress();
}

//  QString QQmlXmlListModel::errorString() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK16QQmlXmlListModel11errorStringEv(
    const QQmlXmlListModel *self) {
  return new QString(self->errorString());
}

//  void QQmlXmlListModel::classBegin()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlXmlListModel10classBeginEv(QQmlXmlListModel *self) {
  self->classBegin();
}

//  void QQmlXmlListModel::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlXmlListModel17componentCompleteEv(
    QQmlXmlListModel *self) {
  self->componentComplete();
}

//  void QQmlXmlListModel::statusChanged(QQmlXmlListModel::Status a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlXmlListModel13statusChangedENS_6StatusE(
    QQmlXmlListModel *self,
    QQmlXmlListModel::Status a0) {
  self->statusChanged(a0);
}

//  void QQmlXmlListModel::progressChanged(qreal progress)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlXmlListModel15progressChangedEd(
    QQmlXmlListModel *self,
    qreal progress) {
  self->progressChanged(progress);
}

//  void QQmlXmlListModel::countChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlXmlListModel12countChangedEv(QQmlXmlListModel *self) {
  self->countChanged();
}

//  void QQmlXmlListModel::sourceChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlXmlListModel13sourceChangedEv(QQmlXmlListModel *self) {
  self->sourceChanged();
}

//  void QQmlXmlListModel::queryChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlXmlListModel12queryChangedEv(QQmlXmlListModel *self) {
  self->queryChanged();
}

//  void QQmlXmlListModel::reload()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlXmlListModel6reloadEv(QQmlXmlListModel *self) {
  self->reload();
}

#if QT_CONFIG(qml_network)
//  void QQmlXmlListModel::requestFinished()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlXmlListModel15requestFinishedEv(QQmlXmlListModel *self) {
  self->requestFinished();
}
#endif  // QT_CONFIG(qml_network)

//  void QQmlXmlListModel::requestProgress(qint64 a0, qint64 a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlXmlListModel15requestProgressExx(
    QQmlXmlListModel *self,
    qint64 a0,
    qint64 a1) {
  self->requestProgress(a0, a1);
}

//  void QQmlXmlListModel::dataCleared()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlXmlListModel11dataClearedEv(QQmlXmlListModel *self) {
  self->dataCleared();
}

//  void QQmlXmlListModel::queryCompleted(const QQmlXmlListModelQueryResult
//      &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlXmlListModel14queryCompletedERK27QQmlXmlListModelQueryResult(
    QQmlXmlListModel *self,
    const QQmlXmlListModelQueryResult *a0) {
  self->queryCompleted(*a0);
}

//  void QQmlXmlListModel::queryError(void *object, const QString &error)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlXmlListModel10queryErrorEPvRK7QString(
    QQmlXmlListModel *self,
    void *object,
    const QString *error) {
  self->queryError(object, *error);
}

//  void QQmlXmlListModel::notifyQueryStarted(bool remoteSource)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlXmlListModel18notifyQueryStartedEb(
    QQmlXmlListModel *self,
    bool remoteSource) {
  self->notifyQueryStarted(remoteSource);
}

//  void QQmlXmlListModel::appendRole(QQmlListProperty<QQmlXmlListModelRole>
//      *a0, QQmlXmlListModelRole *a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlXmlListModel10appendRoleEP16QQmlListPropertyI20QQmlXmlListModelRoleEPS1_(
    QQmlListProperty<QQmlXmlListModelRole> *a0,
    QQmlXmlListModelRole *a1) {
  QQmlXmlListModel::appendRole(a0, a1);
}

//  void QQmlXmlListModel::clearRole(QQmlListProperty<QQmlXmlListModelRole>
//      *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlXmlListModel9clearRoleEP16QQmlListPropertyI20QQmlXmlListModelRoleE(
    QQmlListProperty<QQmlXmlListModelRole> *a0) {
  QQmlXmlListModel::clearRole(a0);
}

//  void QQmlXmlListModel::tryExecuteQuery(const QByteArray &data)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlXmlListModel15tryExecuteQueryERK10QByteArray(
    QQmlXmlListModel *self,
    const QByteArray *data) {
  self->tryExecuteQuery(*data);
}

//  QQmlXmlListModelQueryJob QQmlXmlListModel::createJob(const QByteArray
//      &data)
extern "C" Q_DECL_EXPORT
QQmlXmlListModelQueryJob *ritual_ZN16QQmlXmlListModel9createJobERK10QByteArray(
    QQmlXmlListModel *self,
    const QByteArray *data) {
  return new QQmlXmlListModelQueryJob(self->createJob(*data));
}

//  int QQmlXmlListModel::nextQueryId()
extern "C" Q_DECL_EXPORT
int ritual_ZN16QQmlXmlListModel11nextQueryIdEv(QQmlXmlListModel *self) {
  return self->nextQueryId();
}

#if QT_CONFIG(qml_network)
//  void QQmlXmlListModel::deleteReply()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QQmlXmlListModel11deleteReplyEv(QQmlXmlListModel *self) {
  self->deleteReply();
}
#endif  // QT_CONFIG(qml_network)

//  QQmlXmlListModel as the QQmlParserStatus it is built on
extern "C" Q_DECL_EXPORT
QQmlParserStatus *ritual_cast_QQmlXmlListModel_QQmlParserStatus(
    QQmlXmlListModel *self) {
  return static_cast<QQmlParserStatus *>(self);
}

//  a Python function taken by a CuteQQmlXmlListModel, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlXmlListModel(
    QQmlXmlListModel *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlXmlListModel *>(self)->take(key, call);
}

//  the method list moc wrote for QQmlXmlListModel, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQmlXmlListModel() {
  return &QQmlXmlListModel::staticMetaObject;
}

//  QModelIndex QQmlXmlListModel::index(int row, int column, const
//      QModelIndex &parent) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_own_ZNK16QQmlXmlListModel5indexEiiRK11QModelIndex(
    const QQmlXmlListModel *self,
    int row,
    int column,
    const QModelIndex *parent) {
  return new QModelIndex(
      self->QQmlXmlListModel::index(
          row,
          column,
          *parent));
}

//  int QQmlXmlListModel::rowCount(const QModelIndex &parent) const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK16QQmlXmlListModel8rowCountERK11QModelIndex(
    const QQmlXmlListModel *self,
    const QModelIndex *parent) {
  return self->QQmlXmlListModel::rowCount(*parent);
}

//  QVariant QQmlXmlListModel::data(const QModelIndex &index, int role) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZNK16QQmlXmlListModel4dataERK11QModelIndexi(
    const QQmlXmlListModel *self,
    const QModelIndex *index,
    int role) {
  return new QVariant(self->QQmlXmlListModel::data(*index, role));
}

//  void QQmlXmlListModel::classBegin()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN16QQmlXmlListModel10classBeginEv(QQmlXmlListModel *self) {
  self->QQmlXmlListModel::classBegin();
}

//  void QQmlXmlListModel::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN16QQmlXmlListModel17componentCompleteEv(
    QQmlXmlListModel *self) {
  self->QQmlXmlListModel::componentComplete();
}

//  a QQmlListProperty<QQmlXmlListModelRole> a ritual of QQmlXmlListModel
//      gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQmlXmlListModel__QQmlListProperty_QQmlXmlListModelRole(
    QQmlListProperty<QQmlXmlListModelRole> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

#if QT_CONFIG(qml_network)
//  reads the data member QNetworkReply * QQmlXmlListModel::m_reply
extern "C" Q_DECL_EXPORT
QNetworkReply *ritual_get_16QQmlXmlListModel7m_reply(
    QQmlXmlListModel *self) {
  return self->m_reply;
}
#endif  // QT_CONFIG(qml_network)

#if QT_CONFIG(qml_network)
//  writes the data member QNetworkReply * QQmlXmlListModel::m_reply
extern "C" Q_DECL_EXPORT
void ritual_set_16QQmlXmlListModel7m_reply(
    QQmlXmlListModel *self,
    QNetworkReply *value) {
  self->m_reply = value;
}
#endif  // QT_CONFIG(qml_network)

//  reads the data member int QQmlXmlListModel::m_size
extern "C" Q_DECL_EXPORT
int ritual_get_16QQmlXmlListModel6m_size(QQmlXmlListModel *self) {
  return self->m_size;
}

//  writes the data member int QQmlXmlListModel::m_size
extern "C" Q_DECL_EXPORT
void ritual_set_16QQmlXmlListModel6m_size(
    QQmlXmlListModel *self,
    int value) {
  self->m_size = value;
}

//  reads the data member QUrl QQmlXmlListModel::m_source
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_16QQmlXmlListModel8m_source(QQmlXmlListModel *self) {
  return &self->m_source;
}

//  writes the data member QUrl QQmlXmlListModel::m_source
extern "C" Q_DECL_EXPORT
void ritual_set_16QQmlXmlListModel8m_source(
    QQmlXmlListModel *self,
    const QUrl *value) {
  self->m_source = *value;
}

//  reads the data member QString QQmlXmlListModel::m_query
extern "C" Q_DECL_EXPORT
QString *ritual_get_16QQmlXmlListModel7m_query(QQmlXmlListModel *self) {
  return new QString(self->m_query);
}

//  writes the data member QString QQmlXmlListModel::m_query
extern "C" Q_DECL_EXPORT
void ritual_set_16QQmlXmlListModel7m_query(
    QQmlXmlListModel *self,
    const QString *value) {
  self->m_query = *value;
}

//  reads the data member QStringList QQmlXmlListModel::m_roleNames
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_16QQmlXmlListModel11m_roleNames(
    QQmlXmlListModel *self) {
  return &self->m_roleNames;
}

//  writes the data member QStringList QQmlXmlListModel::m_roleNames
extern "C" Q_DECL_EXPORT
void ritual_set_16QQmlXmlListModel11m_roleNames(
    QQmlXmlListModel *self,
    const QList<QString> *value) {
  self->m_roleNames = *value;
}

//  reads the data member QList<int> QQmlXmlListModel::m_roles
extern "C" Q_DECL_EXPORT
QList<int> *ritual_get_16QQmlXmlListModel7m_roles(QQmlXmlListModel *self) {
  return &self->m_roles;
}

//  writes the data member QList<int> QQmlXmlListModel::m_roles
extern "C" Q_DECL_EXPORT
void ritual_set_16QQmlXmlListModel7m_roles(
    QQmlXmlListModel *self,
    const QList<int> *value) {
  self->m_roles = *value;
}

//  reads the data member QList<QQmlXmlListModelRole *>
//      QQmlXmlListModel::m_roleObjects
extern "C" Q_DECL_EXPORT
QList<QQmlXmlListModelRole *> *ritual_get_16QQmlXmlListModel13m_roleObjects(
    QQmlXmlListModel *self) {
  return &self->m_roleObjects;
}

//  writes the data member QList<QQmlXmlListModelRole *>
//      QQmlXmlListModel::m_roleObjects
extern "C" Q_DECL_EXPORT
void ritual_set_16QQmlXmlListModel13m_roleObjects(
    QQmlXmlListModel *self,
    const QList<QQmlXmlListModelRole *> *value) {
  self->m_roleObjects = *value;
}

//  reads the data member bool QQmlXmlListModel::m_isComponentComplete
extern "C" Q_DECL_EXPORT
bool ritual_get_16QQmlXmlListModel21m_isComponentComplete(
    QQmlXmlListModel *self) {
  return self->m_isComponentComplete;
}

//  writes the data member bool QQmlXmlListModel::m_isComponentComplete
extern "C" Q_DECL_EXPORT
void ritual_set_16QQmlXmlListModel21m_isComponentComplete(
    QQmlXmlListModel *self,
    bool value) {
  self->m_isComponentComplete = value;
}

//  reads the data member Status QQmlXmlListModel::m_status
extern "C" Q_DECL_EXPORT
QQmlXmlListModel::Status ritual_get_16QQmlXmlListModel8m_status(
    QQmlXmlListModel *self) {
  return self->m_status;
}

//  writes the data member Status QQmlXmlListModel::m_status
extern "C" Q_DECL_EXPORT
void ritual_set_16QQmlXmlListModel8m_status(
    QQmlXmlListModel *self,
    QQmlXmlListModel::Status value) {
  self->m_status = value;
}

//  reads the data member QString QQmlXmlListModel::m_errorString
extern "C" Q_DECL_EXPORT
QString *ritual_get_16QQmlXmlListModel13m_errorString(
    QQmlXmlListModel *self) {
  return new QString(self->m_errorString);
}

//  writes the data member QString QQmlXmlListModel::m_errorString
extern "C" Q_DECL_EXPORT
void ritual_set_16QQmlXmlListModel13m_errorString(
    QQmlXmlListModel *self,
    const QString *value) {
  self->m_errorString = *value;
}

//  reads the data member qreal QQmlXmlListModel::m_progress
extern "C" Q_DECL_EXPORT
qreal ritual_get_16QQmlXmlListModel10m_progress(QQmlXmlListModel *self) {
  return self->m_progress;
}

//  writes the data member qreal QQmlXmlListModel::m_progress
extern "C" Q_DECL_EXPORT
void ritual_set_16QQmlXmlListModel10m_progress(
    QQmlXmlListModel *self,
    qreal value) {
  self->m_progress = value;
}

//  reads the data member int QQmlXmlListModel::m_queryId
extern "C" Q_DECL_EXPORT
int ritual_get_16QQmlXmlListModel9m_queryId(QQmlXmlListModel *self) {
  return self->m_queryId;
}

//  writes the data member int QQmlXmlListModel::m_queryId
extern "C" Q_DECL_EXPORT
void ritual_set_16QQmlXmlListModel9m_queryId(
    QQmlXmlListModel *self,
    int value) {
  self->m_queryId = value;
}

//  reads the data member int QQmlXmlListModel::m_nextQueryIdGenerator
extern "C" Q_DECL_EXPORT
int ritual_get_16QQmlXmlListModel22m_nextQueryIdGenerator(
    QQmlXmlListModel *self) {
  return self->m_nextQueryIdGenerator;
}

//  writes the data member int QQmlXmlListModel::m_nextQueryIdGenerator
extern "C" Q_DECL_EXPORT
void ritual_set_16QQmlXmlListModel22m_nextQueryIdGenerator(
    QQmlXmlListModel *self,
    int value) {
  self->m_nextQueryIdGenerator = value;
}

//  reads the data member int QQmlXmlListModel::m_highestRole
extern "C" Q_DECL_EXPORT
int ritual_get_16QQmlXmlListModel13m_highestRole(QQmlXmlListModel *self) {
  return self->m_highestRole;
}

//  writes the data member int QQmlXmlListModel::m_highestRole
extern "C" Q_DECL_EXPORT
void ritual_set_16QQmlXmlListModel13m_highestRole(
    QQmlXmlListModel *self,
    int value) {
  self->m_highestRole = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QHash<int, QByteArray> QQmlXmlListModel::roleNames() const
extern "C" Q_DECL_EXPORT
QHash<int, QByteArray> *ritual_own_ZNK16QQmlXmlListModel9roleNamesEv(
    const QQmlXmlListModel *self) {
  return new QHash<int, QByteArray>(self->QQmlXmlListModel::roleNames());
}
