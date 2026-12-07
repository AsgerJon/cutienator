//  Written by dev_tooling.RitualGenerator from the records of
//  QtVirtualKeyboard/qvirtualkeyboardselectionlistmodel.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/qglobal.h>
#include <QtVirtualKeyboard/QtVirtualKeyboard>
#include <QtVirtualKeyboard/qvirtualkeyboardselectionlistmodel.h>
#include <QtCore/qstring.h>
#if QT_CONFIG(itemmodel)
#include <QtCore/qabstractitemmodel.h>
#endif
#include <QtCore/qvariant.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qsize.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>
#include <cstring>

//  A QVirtualKeyboardSelectionListModel that Python can take functions over in. Every QVirtualKeyboardSelectionListModel
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(itemmodel)
typedef int (*CuteQVirtualKeyboardSelectionListModelCall0)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QVariant * (*CuteQVirtualKeyboardSelectionListModelCall1)(const void *, const QModelIndex *, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QHash<int, QByteArray> * (*CuteQVirtualKeyboardSelectionListModelCall2)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QModelIndex * (*CuteQVirtualKeyboardSelectionListModelCall3)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QModelIndex * (*CuteQVirtualKeyboardSelectionListModelCall4)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQVirtualKeyboardSelectionListModelCall5)(const void *, const QMimeData *, int, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef int (*CuteQVirtualKeyboardSelectionListModelCall6)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QModelIndex * (*CuteQVirtualKeyboardSelectionListModelCall7)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef int (*CuteQVirtualKeyboardSelectionListModelCall8)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQVirtualKeyboardSelectionListModelCall9)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQVirtualKeyboardSelectionListModelCall10)(const void *, const QModelIndex *, const QVariant *, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QVariant * (*CuteQVirtualKeyboardSelectionListModelCall11)(const void *, int, int, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQVirtualKeyboardSelectionListModelCall12)(const void *, int, int, const QVariant *, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QMap<int, QVariant> * (*CuteQVirtualKeyboardSelectionListModelCall13)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQVirtualKeyboardSelectionListModelCall14)(const void *, const QModelIndex *, const QMap<int, QVariant> *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQVirtualKeyboardSelectionListModelCall15)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QList<QString> * (*CuteQVirtualKeyboardSelectionListModelCall16)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void * (*CuteQVirtualKeyboardSelectionListModelCall17)(const void *, const QList<QModelIndex> *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQVirtualKeyboardSelectionListModelCall18)(const void *, const QMimeData *, int, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef int (*CuteQVirtualKeyboardSelectionListModelCall19)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef int (*CuteQVirtualKeyboardSelectionListModelCall20)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQVirtualKeyboardSelectionListModelCall21)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQVirtualKeyboardSelectionListModelCall22)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQVirtualKeyboardSelectionListModelCall23)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQVirtualKeyboardSelectionListModelCall24)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQVirtualKeyboardSelectionListModelCall25)(const void *, const QModelIndex *, int, int, const QModelIndex *, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQVirtualKeyboardSelectionListModelCall26)(const void *, const QModelIndex *, int, int, const QModelIndex *, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQVirtualKeyboardSelectionListModelCall27)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQVirtualKeyboardSelectionListModelCall28)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQVirtualKeyboardSelectionListModelCall29)(const void *, int, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QModelIndex * (*CuteQVirtualKeyboardSelectionListModelCall30)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QList<QModelIndex> * (*CuteQVirtualKeyboardSelectionListModelCall31)(const void *, const QModelIndex *, int, const QVariant *, int, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QSize * (*CuteQVirtualKeyboardSelectionListModelCall32)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQVirtualKeyboardSelectionListModelCall33)(const void *, const QModelIndex *, const QModelRoleDataSpan *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQVirtualKeyboardSelectionListModelCall34)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQVirtualKeyboardSelectionListModelCall35)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQVirtualKeyboardSelectionListModelCall36)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQVirtualKeyboardSelectionListModelCall37)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQVirtualKeyboardSelectionListModelCall38)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQVirtualKeyboardSelectionListModelCall39)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQVirtualKeyboardSelectionListModelCall40)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQVirtualKeyboardSelectionListModelCall41)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQVirtualKeyboardSelectionListModelCall42)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQVirtualKeyboardSelectionListModelCall43)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQVirtualKeyboardSelectionListModel : public QVirtualKeyboardSelectionListModel {
public:
  using QVirtualKeyboardSelectionListModel::QVirtualKeyboardSelectionListModel;
  void *taken[44] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel8rowCountERK11QModelIndex")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel4dataERK11QModelIndexi")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel9roleNamesEv")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel5indexEiiRK11QModelIndex")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel7siblingEiiRK11QModelIndex")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel12dropMimeDataEPK9QMimeDataN2Qt10DropActionEiiRK11QModelIndex")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel5flagsERK11QModelIndex")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel6parentERK11QModelIndex")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel11columnCountERK11QModelIndex")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel11hasChildrenERK11QModelIndex")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel7setDataERK11QModelIndexRK8QVarianti")) {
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
  //  int QVirtualKeyboardSelectionListModel::rowCount(const QModelIndex
  //      &parent) const
  int rowCount(const QModelIndex &parent) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQVirtualKeyboardSelectionListModelCall0 cuteCall = reinterpret_cast<CuteQVirtualKeyboardSelectionListModelCall0>(taken[0]);
      int cuteGiven = cuteCall(this, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QVirtualKeyboardSelectionListModel::rowCount(parent);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QVariant QVirtualKeyboardSelectionListModel::data(const QModelIndex
  //      &index, int role) const
  QVariant data(const QModelIndex &index, int role) const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQVirtualKeyboardSelectionListModelCall1 cuteCall = reinterpret_cast<CuteQVirtualKeyboardSelectionListModelCall1>(taken[1]);
      const QVariant * cuteGiven = cuteCall(this, &index, role, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QVirtualKeyboardSelectionListModel::data(index, role);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QHash<int, QByteArray>
  //      QVirtualKeyboardSelectionListModel::roleNames() const
  QHash<int, QByteArray> roleNames() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQVirtualKeyboardSelectionListModelCall2 cuteCall = reinterpret_cast<CuteQVirtualKeyboardSelectionListModelCall2>(taken[2]);
      const QHash<int, QByteArray> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QVirtualKeyboardSelectionListModel::roleNames();
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QModelIndex QAbstractListModel::index(int row, int column, const
  //      QModelIndex &parent) const
  QModelIndex index(
      int row,
      int column,
      const QModelIndex &parent) const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQVirtualKeyboardSelectionListModelCall3 cuteCall = reinterpret_cast<CuteQVirtualKeyboardSelectionListModelCall3>(taken[3]);
      const QModelIndex * cuteGiven = cuteCall(this, row, column, &parent, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractListModel::index(row, column, parent);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QModelIndex QAbstractListModel::sibling(int row, int column, const
  //      QModelIndex &idx) const
  QModelIndex sibling(
      int row,
      int column,
      const QModelIndex &idx) const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQVirtualKeyboardSelectionListModelCall4 cuteCall = reinterpret_cast<CuteQVirtualKeyboardSelectionListModelCall4>(taken[4]);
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
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQVirtualKeyboardSelectionListModelCall5 cuteCall = reinterpret_cast<CuteQVirtualKeyboardSelectionListModelCall5>(taken[5]);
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
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQVirtualKeyboardSelectionListModelCall6 cuteCall = reinterpret_cast<CuteQVirtualKeyboardSelectionListModelCall6>(taken[6]);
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
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQVirtualKeyboardSelectionListModelCall7 cuteCall = reinterpret_cast<CuteQVirtualKeyboardSelectionListModelCall7>(taken[7]);
      const QModelIndex * cuteGiven = cuteCall(this, &child, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractListModel::parent(child);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  int QAbstractListModel::columnCount(const QModelIndex &parent) const
  int columnCount(const QModelIndex &parent) const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQVirtualKeyboardSelectionListModelCall8 cuteCall = reinterpret_cast<CuteQVirtualKeyboardSelectionListModelCall8>(taken[8]);
      int cuteGiven = cuteCall(this, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractListModel::columnCount(parent);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  bool QAbstractListModel::hasChildren(const QModelIndex &parent) const
  bool hasChildren(const QModelIndex &parent) const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQVirtualKeyboardSelectionListModelCall9 cuteCall = reinterpret_cast<CuteQVirtualKeyboardSelectionListModelCall9>(taken[9]);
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
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQVirtualKeyboardSelectionListModelCall10 cuteCall = reinterpret_cast<CuteQVirtualKeyboardSelectionListModelCall10>(taken[10]);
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
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQVirtualKeyboardSelectionListModelCall11 cuteCall = reinterpret_cast<CuteQVirtualKeyboardSelectionListModelCall11>(taken[11]);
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
      CuteQVirtualKeyboardSelectionListModelCall12 cuteCall = reinterpret_cast<CuteQVirtualKeyboardSelectionListModelCall12>(taken[12]);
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
      CuteQVirtualKeyboardSelectionListModelCall13 cuteCall = reinterpret_cast<CuteQVirtualKeyboardSelectionListModelCall13>(taken[13]);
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
      CuteQVirtualKeyboardSelectionListModelCall14 cuteCall = reinterpret_cast<CuteQVirtualKeyboardSelectionListModelCall14>(taken[14]);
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
      CuteQVirtualKeyboardSelectionListModelCall15 cuteCall = reinterpret_cast<CuteQVirtualKeyboardSelectionListModelCall15>(taken[15]);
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
      CuteQVirtualKeyboardSelectionListModelCall16 cuteCall = reinterpret_cast<CuteQVirtualKeyboardSelectionListModelCall16>(taken[16]);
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
      CuteQVirtualKeyboardSelectionListModelCall17 cuteCall = reinterpret_cast<CuteQVirtualKeyboardSelectionListModelCall17>(taken[17]);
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
      CuteQVirtualKeyboardSelectionListModelCall18 cuteCall = reinterpret_cast<CuteQVirtualKeyboardSelectionListModelCall18>(taken[18]);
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
      CuteQVirtualKeyboardSelectionListModelCall19 cuteCall = reinterpret_cast<CuteQVirtualKeyboardSelectionListModelCall19>(taken[19]);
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
      CuteQVirtualKeyboardSelectionListModelCall20 cuteCall = reinterpret_cast<CuteQVirtualKeyboardSelectionListModelCall20>(taken[20]);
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
      CuteQVirtualKeyboardSelectionListModelCall21 cuteCall = reinterpret_cast<CuteQVirtualKeyboardSelectionListModelCall21>(taken[21]);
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
      CuteQVirtualKeyboardSelectionListModelCall22 cuteCall = reinterpret_cast<CuteQVirtualKeyboardSelectionListModelCall22>(taken[22]);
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
      CuteQVirtualKeyboardSelectionListModelCall23 cuteCall = reinterpret_cast<CuteQVirtualKeyboardSelectionListModelCall23>(taken[23]);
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
      CuteQVirtualKeyboardSelectionListModelCall24 cuteCall = reinterpret_cast<CuteQVirtualKeyboardSelectionListModelCall24>(taken[24]);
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
      CuteQVirtualKeyboardSelectionListModelCall25 cuteCall = reinterpret_cast<CuteQVirtualKeyboardSelectionListModelCall25>(taken[25]);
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
      CuteQVirtualKeyboardSelectionListModelCall26 cuteCall = reinterpret_cast<CuteQVirtualKeyboardSelectionListModelCall26>(taken[26]);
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
      CuteQVirtualKeyboardSelectionListModelCall27 cuteCall = reinterpret_cast<CuteQVirtualKeyboardSelectionListModelCall27>(taken[27]);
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
      CuteQVirtualKeyboardSelectionListModelCall28 cuteCall = reinterpret_cast<CuteQVirtualKeyboardSelectionListModelCall28>(taken[28]);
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
      CuteQVirtualKeyboardSelectionListModelCall29 cuteCall = reinterpret_cast<CuteQVirtualKeyboardSelectionListModelCall29>(taken[29]);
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
      CuteQVirtualKeyboardSelectionListModelCall30 cuteCall = reinterpret_cast<CuteQVirtualKeyboardSelectionListModelCall30>(taken[30]);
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
      CuteQVirtualKeyboardSelectionListModelCall31 cuteCall = reinterpret_cast<CuteQVirtualKeyboardSelectionListModelCall31>(taken[31]);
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
      CuteQVirtualKeyboardSelectionListModelCall32 cuteCall = reinterpret_cast<CuteQVirtualKeyboardSelectionListModelCall32>(taken[32]);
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
      CuteQVirtualKeyboardSelectionListModelCall33 cuteCall = reinterpret_cast<CuteQVirtualKeyboardSelectionListModelCall33>(taken[33]);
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
      CuteQVirtualKeyboardSelectionListModelCall34 cuteCall = reinterpret_cast<CuteQVirtualKeyboardSelectionListModelCall34>(taken[34]);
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
      CuteQVirtualKeyboardSelectionListModelCall35 cuteCall = reinterpret_cast<CuteQVirtualKeyboardSelectionListModelCall35>(taken[35]);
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
      CuteQVirtualKeyboardSelectionListModelCall36 cuteCall = reinterpret_cast<CuteQVirtualKeyboardSelectionListModelCall36>(taken[36]);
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
      CuteQVirtualKeyboardSelectionListModelCall37 cuteCall = reinterpret_cast<CuteQVirtualKeyboardSelectionListModelCall37>(taken[37]);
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
      CuteQVirtualKeyboardSelectionListModelCall38 cuteCall = reinterpret_cast<CuteQVirtualKeyboardSelectionListModelCall38>(taken[38]);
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
      CuteQVirtualKeyboardSelectionListModelCall39 cuteCall = reinterpret_cast<CuteQVirtualKeyboardSelectionListModelCall39>(taken[39]);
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
      CuteQVirtualKeyboardSelectionListModelCall40 cuteCall = reinterpret_cast<CuteQVirtualKeyboardSelectionListModelCall40>(taken[40]);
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
      CuteQVirtualKeyboardSelectionListModelCall41 cuteCall = reinterpret_cast<CuteQVirtualKeyboardSelectionListModelCall41>(taken[41]);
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
      CuteQVirtualKeyboardSelectionListModelCall42 cuteCall = reinterpret_cast<CuteQVirtualKeyboardSelectionListModelCall42>(taken[42]);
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
      CuteQVirtualKeyboardSelectionListModelCall43 cuteCall = reinterpret_cast<CuteQVirtualKeyboardSelectionListModelCall43>(taken[43]);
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
    return cuteClassMeta ? cuteClassMeta : QVirtualKeyboardSelectionListModel::metaObject();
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
    return QVirtualKeyboardSelectionListModel::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QVirtualKeyboardSelectionListModel::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK34QVirtualKeyboardSelectionListModel10metaObjectEv(
    const QVirtualKeyboardSelectionListModel *self) {
  return self->metaObject();
}

//  void *QVirtualKeyboardSelectionListModel::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN34QVirtualKeyboardSelectionListModel11qt_metacastEPKc(
    QVirtualKeyboardSelectionListModel *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QVirtualKeyboardSelectionListModel::qt_metacall(QMetaObject::Call a0,
//      int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN34QVirtualKeyboardSelectionListModel11qt_metacallEN11QMetaObject4CallEiPPv(
    QVirtualKeyboardSelectionListModel *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QVirtualKeyboardSelectionListModel::tr(const char *s, const char
//      *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN34QVirtualKeyboardSelectionListModel2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QVirtualKeyboardSelectionListModel::tr(s, c, n));
}

//  QVirtualKeyboardSelectionListModelPrivate
//      *QVirtualKeyboardSelectionListModel::d_func()
extern "C" Q_DECL_EXPORT
QVirtualKeyboardSelectionListModelPrivate *ritual_ZN34QVirtualKeyboardSelectionListModel6d_funcEv(
    QVirtualKeyboardSelectionListModel *self) {
  return self->d_func();
}

//  const QVirtualKeyboardSelectionListModelPrivate
//      *QVirtualKeyboardSelectionListModel::d_func() const
extern "C" Q_DECL_EXPORT
const QVirtualKeyboardSelectionListModelPrivate *ritual_ZNK34QVirtualKeyboardSelectionListModel6d_funcEv(
    const QVirtualKeyboardSelectionListModel *self) {
  return self->d_func();
}

//  void QVirtualKeyboardSelectionListModel::qt_qmlMarker_uncreatable()
extern "C" Q_DECL_EXPORT
void ritual_ZN34QVirtualKeyboardSelectionListModel24qt_qmlMarker_uncreatableEv(
    QVirtualKeyboardSelectionListModel *self) {
  self->qt_qmlMarker_uncreatable();
}

//  QVirtualKeyboardSelectionListModel::QVirtualKeyboardSelectionListModel(QO
//      bject *parent)
extern "C" Q_DECL_EXPORT
QVirtualKeyboardSelectionListModel *ritual_ZN34QVirtualKeyboardSelectionListModelC1EP7QObject(
    QObject *parent) {
  return new CuteQVirtualKeyboardSelectionListModel(parent);
}

//  QVirtualKeyboardSelectionListModel::~QVirtualKeyboardSelectionListModel()
extern "C" Q_DECL_EXPORT
void ritual_ZN34QVirtualKeyboardSelectionListModelD1Ev(
    QVirtualKeyboardSelectionListModel *self) {
  delete self;
}

//  void QVirtualKeyboardSelectionListModel::setDataSource(QVirtualKeyboardAb
//      stractInputMethod *dataSource, Type type)
extern "C" Q_DECL_EXPORT
void ritual_ZN34QVirtualKeyboardSelectionListModel13setDataSourceEP35QVirtualKeyboardAbstractInputMethodNS_4TypeE(
    QVirtualKeyboardSelectionListModel *self,
    QVirtualKeyboardAbstractInputMethod *dataSource,
    QVirtualKeyboardSelectionListModel::Type type) {
  self->setDataSource(dataSource, type);
}

//  QVirtualKeyboardAbstractInputMethod
//      *QVirtualKeyboardSelectionListModel::dataSource() const
extern "C" Q_DECL_EXPORT
QVirtualKeyboardAbstractInputMethod *ritual_ZNK34QVirtualKeyboardSelectionListModel10dataSourceEv(
    const QVirtualKeyboardSelectionListModel *self) {
  return self->dataSource();
}

//  int QVirtualKeyboardSelectionListModel::rowCount(const QModelIndex
//      &parent) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK34QVirtualKeyboardSelectionListModel8rowCountERK11QModelIndex(
    const QVirtualKeyboardSelectionListModel *self,
    const QModelIndex *parent) {
  return self->rowCount(*parent);
}

//  QVariant QVirtualKeyboardSelectionListModel::data(const QModelIndex
//      &index, int role) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK34QVirtualKeyboardSelectionListModel4dataERK11QModelIndexi(
    const QVirtualKeyboardSelectionListModel *self,
    const QModelIndex *index,
    int role) {
  return new QVariant(self->data(*index, role));
}

//  QHash<int, QByteArray> QVirtualKeyboardSelectionListModel::roleNames()
//      const
extern "C" Q_DECL_EXPORT
QHash<int, QByteArray> *ritual_ZNK34QVirtualKeyboardSelectionListModel9roleNamesEv(
    const QVirtualKeyboardSelectionListModel *self) {
  return new QHash<int, QByteArray>(self->roleNames());
}

//  int QVirtualKeyboardSelectionListModel::count() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK34QVirtualKeyboardSelectionListModel5countEv(
    const QVirtualKeyboardSelectionListModel *self) {
  return self->count();
}

//  void QVirtualKeyboardSelectionListModel::selectItem(int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN34QVirtualKeyboardSelectionListModel10selectItemEi(
    QVirtualKeyboardSelectionListModel *self,
    int index) {
  self->selectItem(index);
}

//  void QVirtualKeyboardSelectionListModel::removeItem(int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN34QVirtualKeyboardSelectionListModel10removeItemEi(
    QVirtualKeyboardSelectionListModel *self,
    int index) {
  self->removeItem(index);
}

//  QVariant QVirtualKeyboardSelectionListModel::dataAt(int index, Role role)
//      const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK34QVirtualKeyboardSelectionListModel6dataAtEiNS_4RoleE(
    const QVirtualKeyboardSelectionListModel *self,
    int index,
    QVirtualKeyboardSelectionListModel::Role role) {
  return new QVariant(self->dataAt(index, role));
}

//  void QVirtualKeyboardSelectionListModel::countChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN34QVirtualKeyboardSelectionListModel12countChangedEv(
    QVirtualKeyboardSelectionListModel *self) {
  self->countChanged();
}

//  void QVirtualKeyboardSelectionListModel::activeItemChanged(int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN34QVirtualKeyboardSelectionListModel17activeItemChangedEi(
    QVirtualKeyboardSelectionListModel *self,
    int index) {
  self->activeItemChanged(index);
}

//  void QVirtualKeyboardSelectionListModel::itemSelected(int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN34QVirtualKeyboardSelectionListModel12itemSelectedEi(
    QVirtualKeyboardSelectionListModel *self,
    int index) {
  self->itemSelected(index);
}

//  void QVirtualKeyboardSelectionListModel::selectionListChanged(Type type)
extern "C" Q_DECL_EXPORT
void ritual_ZN34QVirtualKeyboardSelectionListModel20selectionListChangedENS_4TypeE(
    QVirtualKeyboardSelectionListModel *self,
    QVirtualKeyboardSelectionListModel::Type type) {
  self->selectionListChanged(type);
}

//  void
//      QVirtualKeyboardSelectionListModel::selectionListActiveItemChanged(Ty
//      pe type, int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN34QVirtualKeyboardSelectionListModel30selectionListActiveItemChangedENS_4TypeEi(
    QVirtualKeyboardSelectionListModel *self,
    QVirtualKeyboardSelectionListModel::Type type,
    int index) {
  self->selectionListActiveItemChanged(type, index);
}

//  void QVirtualKeyboardSelectionListModel::dataSourceDestroyed()
extern "C" Q_DECL_EXPORT
void ritual_ZN34QVirtualKeyboardSelectionListModel19dataSourceDestroyedEv(
    QVirtualKeyboardSelectionListModel *self) {
  self->dataSourceDestroyed();
}

//  a Python function taken by a CuteQVirtualKeyboardSelectionListModel, for
//      the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QVirtualKeyboardSelectionListModel(
    QVirtualKeyboardSelectionListModel *self,
    const char *key,
    void *call) {
  return static_cast<CuteQVirtualKeyboardSelectionListModel *>(self)->take(key, call);
}

//  the method list moc wrote for QVirtualKeyboardSelectionListModel, for the
//      extra method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QVirtualKeyboardSelectionListModel() {
  return &QVirtualKeyboardSelectionListModel::staticMetaObject;
}

//  int QVirtualKeyboardSelectionListModel::rowCount(const QModelIndex
//      &parent) const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK34QVirtualKeyboardSelectionListModel8rowCountERK11QModelIndex(
    const QVirtualKeyboardSelectionListModel *self,
    const QModelIndex *parent) {
  return self->QVirtualKeyboardSelectionListModel::rowCount(*parent);
}

//  QVariant QVirtualKeyboardSelectionListModel::data(const QModelIndex
//      &index, int role) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZNK34QVirtualKeyboardSelectionListModel4dataERK11QModelIndexi(
    const QVirtualKeyboardSelectionListModel *self,
    const QModelIndex *index,
    int role) {
  return new QVariant(
      self->QVirtualKeyboardSelectionListModel::data(
          *index,
          role));
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QList<QVirtualKeyboardSelectionListModel::Type>::QList()
extern "C" Q_DECL_EXPORT
QList<QVirtualKeyboardSelectionListModel::Type> *ritual_list_make_QVirtualKeyboardSelectionListModel__Type() {
  return new QList<QVirtualKeyboardSelectionListModel::Type>();
}

//  void QList<QVirtualKeyboardSelectionListModel::Type>::append(const
//      QVirtualKeyboardSelectionListModel::Type &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QVirtualKeyboardSelectionListModel__Type(
    QList<QVirtualKeyboardSelectionListModel::Type> *self,
    QVirtualKeyboardSelectionListModel::Type element) {
  self->append(element);
}

//  qsizetype QList<QVirtualKeyboardSelectionListModel::Type>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QVirtualKeyboardSelectionListModel__Type(
    const QList<QVirtualKeyboardSelectionListModel::Type> *self) {
  return self->size();
}

//  const QVirtualKeyboardSelectionListModel::Type
//      &QList<QVirtualKeyboardSelectionListModel::Type>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QVirtualKeyboardSelectionListModel::Type ritual_list_at_QVirtualKeyboardSelectionListModel__Type(
    const QList<QVirtualKeyboardSelectionListModel::Type> *self,
    long long index) {
  return self->at(index);
}

//  QList<QVirtualKeyboardSelectionListModel::Type>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QVirtualKeyboardSelectionListModel__Type(
    QList<QVirtualKeyboardSelectionListModel::Type> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QHash<int, QByteArray> QVirtualKeyboardSelectionListModel::roleNames()
//      const
extern "C" Q_DECL_EXPORT
QHash<int, QByteArray> *ritual_own_ZNK34QVirtualKeyboardSelectionListModel9roleNamesEv(
    const QVirtualKeyboardSelectionListModel *self) {
  return new QHash<int, QByteArray>(
      self->QVirtualKeyboardSelectionListModel::roleNames());
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QList<QVirtualKeyboardSelectionListModel::Type>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QVirtualKeyboardSelectionListModel__Type() {
  return new QMetaType(QMetaType::fromType<QList<QVirtualKeyboardSelectionListModel::Type>>());
}

//  the QMetaSequence of QList<QVirtualKeyboardSelectionListModel::Type>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QVirtualKeyboardSelectionListModel__Type() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QVirtualKeyboardSelectionListModel::Type>>());
}
