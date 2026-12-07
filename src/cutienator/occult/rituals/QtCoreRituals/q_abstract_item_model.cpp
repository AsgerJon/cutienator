//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qabstractitemmodel.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#include <QtCore/qabstractitemmodel.h>
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>
#include <QtCore/qsize.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qcompare.h>
#include <QtCore/qcollator.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>
#include <cstring>

//  Only a class built on QAbstractItemModel may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQAbstractItemModel : QAbstractItemModel {
  using QAbstractItemModel::resetInternalData;
};

//  A QAbstractItemModel that Python can take functions over in. Every QAbstractItemModel
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(itemmodel)
typedef const QModelIndex * (*CuteQAbstractItemModelCall0)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QModelIndex * (*CuteQAbstractItemModelCall1)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QModelIndex * (*CuteQAbstractItemModelCall2)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef int (*CuteQAbstractItemModelCall3)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef int (*CuteQAbstractItemModelCall4)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQAbstractItemModelCall5)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QVariant * (*CuteQAbstractItemModelCall6)(const void *, const QModelIndex *, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQAbstractItemModelCall7)(const void *, const QModelIndex *, const QVariant *, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QVariant * (*CuteQAbstractItemModelCall8)(const void *, int, int, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQAbstractItemModelCall9)(const void *, int, int, const QVariant *, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QMap<int, QVariant> * (*CuteQAbstractItemModelCall10)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQAbstractItemModelCall11)(const void *, const QModelIndex *, const QMap<int, QVariant> *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQAbstractItemModelCall12)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QList<QString> * (*CuteQAbstractItemModelCall13)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void * (*CuteQAbstractItemModelCall14)(const void *, const QList<QModelIndex> *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQAbstractItemModelCall15)(const void *, const QMimeData *, int, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQAbstractItemModelCall16)(const void *, const QMimeData *, int, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef int (*CuteQAbstractItemModelCall17)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef int (*CuteQAbstractItemModelCall18)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQAbstractItemModelCall19)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQAbstractItemModelCall20)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQAbstractItemModelCall21)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQAbstractItemModelCall22)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQAbstractItemModelCall23)(const void *, const QModelIndex *, int, int, const QModelIndex *, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQAbstractItemModelCall24)(const void *, const QModelIndex *, int, int, const QModelIndex *, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQAbstractItemModelCall25)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQAbstractItemModelCall26)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef int (*CuteQAbstractItemModelCall27)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQAbstractItemModelCall28)(const void *, int, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QModelIndex * (*CuteQAbstractItemModelCall29)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QList<QModelIndex> * (*CuteQAbstractItemModelCall30)(const void *, const QModelIndex *, int, const QVariant *, int, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QSize * (*CuteQAbstractItemModelCall31)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QHash<int, QByteArray> * (*CuteQAbstractItemModelCall32)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQAbstractItemModelCall33)(const void *, const QModelIndex *, const QModelRoleDataSpan *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQAbstractItemModelCall34)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQAbstractItemModelCall35)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQAbstractItemModelCall36)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQAbstractItemModelCall37)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQAbstractItemModelCall38)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractItemModelCall39)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractItemModelCall40)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractItemModelCall41)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractItemModelCall42)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractItemModelCall43)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQAbstractItemModel : public QAbstractItemModel {
public:
  using QAbstractItemModel::QAbstractItemModel;
  void *taken[44] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel5indexEiiRK11QModelIndex")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel6parentERK11QModelIndex")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel7siblingEiiRK11QModelIndex")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel8rowCountERK11QModelIndex")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel11columnCountERK11QModelIndex")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel11hasChildrenERK11QModelIndex")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel4dataERK11QModelIndexi")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel7setDataERK11QModelIndexRK8QVarianti")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel10headerDataEiN2Qt11OrientationEi")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel13setHeaderDataEiN2Qt11OrientationERK8QVarianti")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel8itemDataERK11QModelIndex")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel11setItemDataERK11QModelIndexRK4QMapIi8QVariantE")) {
      taken[11] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel13clearItemDataERK11QModelIndex")) {
      taken[12] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel9mimeTypesEv")) {
      taken[13] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel8mimeDataERK5QListI11QModelIndexE")) {
      taken[14] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel15canDropMimeDataEPK9QMimeDataN2Qt10DropActionEiiRK11QModelIndex")) {
      taken[15] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel12dropMimeDataEPK9QMimeDataN2Qt10DropActionEiiRK11QModelIndex")) {
      taken[16] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel20supportedDropActionsEv")) {
      taken[17] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel20supportedDragActionsEv")) {
      taken[18] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel10insertRowsEiiRK11QModelIndex")) {
      taken[19] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel13insertColumnsEiiRK11QModelIndex")) {
      taken[20] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel10removeRowsEiiRK11QModelIndex")) {
      taken[21] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel13removeColumnsEiiRK11QModelIndex")) {
      taken[22] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel8moveRowsERK11QModelIndexiiS2_i")) {
      taken[23] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel11moveColumnsERK11QModelIndexiiS2_i")) {
      taken[24] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel9fetchMoreERK11QModelIndex")) {
      taken[25] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel12canFetchMoreERK11QModelIndex")) {
      taken[26] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel5flagsERK11QModelIndex")) {
      taken[27] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel4sortEiN2Qt9SortOrderE")) {
      taken[28] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel5buddyERK11QModelIndex")) {
      taken[29] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel5matchERK11QModelIndexiRK8QVarianti6QFlagsIN2Qt9MatchFlagEE")) {
      taken[30] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel4spanERK11QModelIndex")) {
      taken[31] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel9roleNamesEv")) {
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
  //  QModelIndex QAbstractItemModel::index(int row, int column, const
  //      QModelIndex &parent) const
  QModelIndex index(
      int row,
      int column,
      const QModelIndex &parent) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQAbstractItemModelCall0 cuteCall = reinterpret_cast<CuteQAbstractItemModelCall0>(taken[0]);
      const QModelIndex * cuteGiven = cuteCall(this, row, column, &parent, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QModelIndex();
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QModelIndex QAbstractItemModel::parent(const QModelIndex &child)
  //      const
  QModelIndex parent(const QModelIndex &child) const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQAbstractItemModelCall1 cuteCall = reinterpret_cast<CuteQAbstractItemModelCall1>(taken[1]);
      const QModelIndex * cuteGiven = cuteCall(this, &child, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QModelIndex();
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QModelIndex QAbstractItemModel::sibling(int row, int column, const
  //      QModelIndex &idx) const
  QModelIndex sibling(
      int row,
      int column,
      const QModelIndex &idx) const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQAbstractItemModelCall2 cuteCall = reinterpret_cast<CuteQAbstractItemModelCall2>(taken[2]);
      const QModelIndex * cuteGiven = cuteCall(this, row, column, &idx, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractItemModel::sibling(row, column, idx);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  int QAbstractItemModel::rowCount(const QModelIndex &parent) const
  int rowCount(const QModelIndex &parent) const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQAbstractItemModelCall3 cuteCall = reinterpret_cast<CuteQAbstractItemModelCall3>(taken[3]);
      int cuteGiven = cuteCall(this, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return int();
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  int QAbstractItemModel::columnCount(const QModelIndex &parent) const
  int columnCount(const QModelIndex &parent) const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQAbstractItemModelCall4 cuteCall = reinterpret_cast<CuteQAbstractItemModelCall4>(taken[4]);
      int cuteGiven = cuteCall(this, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return int();
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  bool QAbstractItemModel::hasChildren(const QModelIndex &parent) const
  bool hasChildren(const QModelIndex &parent) const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQAbstractItemModelCall5 cuteCall = reinterpret_cast<CuteQAbstractItemModelCall5>(taken[5]);
      bool cuteGiven = cuteCall(this, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::hasChildren(parent);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QVariant QAbstractItemModel::data(const QModelIndex &index, int role)
  //      const
  QVariant data(const QModelIndex &index, int role) const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQAbstractItemModelCall6 cuteCall = reinterpret_cast<CuteQAbstractItemModelCall6>(taken[6]);
      const QVariant * cuteGiven = cuteCall(this, &index, role, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QVariant();
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  bool QAbstractItemModel::setData(const QModelIndex &index, const
  //      QVariant &value, int role)
  bool setData(
      const QModelIndex &index,
      const QVariant &value,
      int role) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQAbstractItemModelCall7 cuteCall = reinterpret_cast<CuteQAbstractItemModelCall7>(taken[7]);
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
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQAbstractItemModelCall8 cuteCall = reinterpret_cast<CuteQAbstractItemModelCall8>(taken[8]);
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
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQAbstractItemModelCall9 cuteCall = reinterpret_cast<CuteQAbstractItemModelCall9>(taken[9]);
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
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQAbstractItemModelCall10 cuteCall = reinterpret_cast<CuteQAbstractItemModelCall10>(taken[10]);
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
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQAbstractItemModelCall11 cuteCall = reinterpret_cast<CuteQAbstractItemModelCall11>(taken[11]);
      bool cuteGiven = cuteCall(this, &index, &roles, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::setItemData(index, roles);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  bool QAbstractItemModel::clearItemData(const QModelIndex &index)
  bool clearItemData(const QModelIndex &index) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQAbstractItemModelCall12 cuteCall = reinterpret_cast<CuteQAbstractItemModelCall12>(taken[12]);
      bool cuteGiven = cuteCall(this, &index, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::clearItemData(index);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QStringList QAbstractItemModel::mimeTypes() const
  QStringList mimeTypes() const override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQAbstractItemModelCall13 cuteCall = reinterpret_cast<CuteQAbstractItemModelCall13>(taken[13]);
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
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQAbstractItemModelCall14 cuteCall = reinterpret_cast<CuteQAbstractItemModelCall14>(taken[14]);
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
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQAbstractItemModelCall15 cuteCall = reinterpret_cast<CuteQAbstractItemModelCall15>(taken[15]);
      bool cuteGiven = cuteCall(this, data, static_cast<int>(action), row, column, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::canDropMimeData(data, action, row, column, parent);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  bool QAbstractItemModel::dropMimeData(const QMimeData *data,
  //      Qt::DropAction action, int row, int column, const QModelIndex
  //      &parent)
  bool dropMimeData(
      const QMimeData *data,
      Qt::DropAction action,
      int row,
      int column,
      const QModelIndex &parent) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQAbstractItemModelCall16 cuteCall = reinterpret_cast<CuteQAbstractItemModelCall16>(taken[16]);
      bool cuteGiven = cuteCall(this, data, static_cast<int>(action), row, column, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::dropMimeData(data, action, row, column, parent);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  Qt::DropActions QAbstractItemModel::supportedDropActions() const
  Qt::DropActions supportedDropActions() const override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQAbstractItemModelCall17 cuteCall = reinterpret_cast<CuteQAbstractItemModelCall17>(taken[17]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return QFlags<Qt::DropAction>::fromInt(cuteGiven);
    }
    return QAbstractItemModel::supportedDropActions();
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  Qt::DropActions QAbstractItemModel::supportedDragActions() const
  Qt::DropActions supportedDragActions() const override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQAbstractItemModelCall18 cuteCall = reinterpret_cast<CuteQAbstractItemModelCall18>(taken[18]);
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
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQAbstractItemModelCall19 cuteCall = reinterpret_cast<CuteQAbstractItemModelCall19>(taken[19]);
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
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQAbstractItemModelCall20 cuteCall = reinterpret_cast<CuteQAbstractItemModelCall20>(taken[20]);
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
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQAbstractItemModelCall21 cuteCall = reinterpret_cast<CuteQAbstractItemModelCall21>(taken[21]);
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
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQAbstractItemModelCall22 cuteCall = reinterpret_cast<CuteQAbstractItemModelCall22>(taken[22]);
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
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQAbstractItemModelCall23 cuteCall = reinterpret_cast<CuteQAbstractItemModelCall23>(taken[23]);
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
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQAbstractItemModelCall24 cuteCall = reinterpret_cast<CuteQAbstractItemModelCall24>(taken[24]);
      bool cuteGiven = cuteCall(this, &sourceParent, sourceColumn, count, &destinationParent, destinationChild, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::moveColumns(sourceParent, sourceColumn, count, destinationParent, destinationChild);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  void QAbstractItemModel::fetchMore(const QModelIndex &parent)
  void fetchMore(const QModelIndex &parent) override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQAbstractItemModelCall25 cuteCall = reinterpret_cast<CuteQAbstractItemModelCall25>(taken[25]);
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
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQAbstractItemModelCall26 cuteCall = reinterpret_cast<CuteQAbstractItemModelCall26>(taken[26]);
      bool cuteGiven = cuteCall(this, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::canFetchMore(parent);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  Qt::ItemFlags QAbstractItemModel::flags(const QModelIndex &index)
  //      const
  Qt::ItemFlags flags(const QModelIndex &index) const override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQAbstractItemModelCall27 cuteCall = reinterpret_cast<CuteQAbstractItemModelCall27>(taken[27]);
      int cuteGiven = cuteCall(this, &index, &cuteHandled);
      if (cuteHandled) return QFlags<Qt::ItemFlag>::fromInt(cuteGiven);
    }
    return QAbstractItemModel::flags(index);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  void QAbstractItemModel::sort(int column, Qt::SortOrder order)
  void sort(int column, Qt::SortOrder order) override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQAbstractItemModelCall28 cuteCall = reinterpret_cast<CuteQAbstractItemModelCall28>(taken[28]);
      cuteCall(this, column, static_cast<int>(order), &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemModel::sort(column, order);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QModelIndex QAbstractItemModel::buddy(const QModelIndex &index) const
  QModelIndex buddy(const QModelIndex &index) const override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQAbstractItemModelCall29 cuteCall = reinterpret_cast<CuteQAbstractItemModelCall29>(taken[29]);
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
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQAbstractItemModelCall30 cuteCall = reinterpret_cast<CuteQAbstractItemModelCall30>(taken[30]);
      const QList<QModelIndex> * cuteGiven = cuteCall(this, &start, role, &value, hits, static_cast<int>(flags.toInt()), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractItemModel::match(start, role, value, hits, flags);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QSize QAbstractItemModel::span(const QModelIndex &index) const
  QSize span(const QModelIndex &index) const override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQAbstractItemModelCall31 cuteCall = reinterpret_cast<CuteQAbstractItemModelCall31>(taken[31]);
      const QSize * cuteGiven = cuteCall(this, &index, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractItemModel::span(index);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QHash<int, QByteArray> QAbstractItemModel::roleNames() const
  QHash<int, QByteArray> roleNames() const override {
    if (taken[32]) {
      int cuteHandled = 0;
      CuteQAbstractItemModelCall32 cuteCall = reinterpret_cast<CuteQAbstractItemModelCall32>(taken[32]);
      const QHash<int, QByteArray> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractItemModel::roleNames();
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
      CuteQAbstractItemModelCall33 cuteCall = reinterpret_cast<CuteQAbstractItemModelCall33>(taken[33]);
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
      CuteQAbstractItemModelCall34 cuteCall = reinterpret_cast<CuteQAbstractItemModelCall34>(taken[34]);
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
      CuteQAbstractItemModelCall35 cuteCall = reinterpret_cast<CuteQAbstractItemModelCall35>(taken[35]);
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
      CuteQAbstractItemModelCall36 cuteCall = reinterpret_cast<CuteQAbstractItemModelCall36>(taken[36]);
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
      CuteQAbstractItemModelCall37 cuteCall = reinterpret_cast<CuteQAbstractItemModelCall37>(taken[37]);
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
      CuteQAbstractItemModelCall38 cuteCall = reinterpret_cast<CuteQAbstractItemModelCall38>(taken[38]);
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
      CuteQAbstractItemModelCall39 cuteCall = reinterpret_cast<CuteQAbstractItemModelCall39>(taken[39]);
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
      CuteQAbstractItemModelCall40 cuteCall = reinterpret_cast<CuteQAbstractItemModelCall40>(taken[40]);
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
      CuteQAbstractItemModelCall41 cuteCall = reinterpret_cast<CuteQAbstractItemModelCall41>(taken[41]);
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
      CuteQAbstractItemModelCall42 cuteCall = reinterpret_cast<CuteQAbstractItemModelCall42>(taken[42]);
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
      CuteQAbstractItemModelCall43 cuteCall = reinterpret_cast<CuteQAbstractItemModelCall43>(taken[43]);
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
    return cuteClassMeta ? cuteClassMeta : QAbstractItemModel::metaObject();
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
    return QAbstractItemModel::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QAbstractItemModel::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK18QAbstractItemModel10metaObjectEv(
    const QAbstractItemModel *self) {
  return self->metaObject();
}

//  void *QAbstractItemModel::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN18QAbstractItemModel11qt_metacastEPKc(
    QAbstractItemModel *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QAbstractItemModel::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN18QAbstractItemModel11qt_metacallEN11QMetaObject4CallEiPPv(
    QAbstractItemModel *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QAbstractItemModel::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN18QAbstractItemModel2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QAbstractItemModel::tr(s, c, n));
}

//  QAbstractItemModel::QAbstractItemModel(QObject *parent)
extern "C" Q_DECL_EXPORT
QAbstractItemModel *ritual_ZN18QAbstractItemModelC1EP7QObject(
    QObject *parent) {
  return new CuteQAbstractItemModel(parent);
}

//  QAbstractItemModel::~QAbstractItemModel()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractItemModelD1Ev(QAbstractItemModel *self) {
  delete self;
}

//  bool QAbstractItemModel::hasIndex(int row, int column, const QModelIndex
//      &parent) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QAbstractItemModel8hasIndexEiiRK11QModelIndex(
    const QAbstractItemModel *self,
    int row,
    int column,
    const QModelIndex *parent) {
  return self->hasIndex(row, column, *parent);
}

//  QModelIndex QAbstractItemModel::index(int row, int column, const
//      QModelIndex &parent) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZNK18QAbstractItemModel5indexEiiRK11QModelIndex(
    const QAbstractItemModel *self,
    int row,
    int column,
    const QModelIndex *parent) {
  return new QModelIndex(self->index(row, column, *parent));
}

//  QModelIndex QAbstractItemModel::parent(const QModelIndex &child) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZNK18QAbstractItemModel6parentERK11QModelIndex(
    const QAbstractItemModel *self,
    const QModelIndex *child) {
  return new QModelIndex(self->parent(*child));
}

//  QModelIndex QAbstractItemModel::sibling(int row, int column, const
//      QModelIndex &idx) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZNK18QAbstractItemModel7siblingEiiRK11QModelIndex(
    const QAbstractItemModel *self,
    int row,
    int column,
    const QModelIndex *idx) {
  return new QModelIndex(self->sibling(row, column, *idx));
}

//  int QAbstractItemModel::rowCount(const QModelIndex &parent) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK18QAbstractItemModel8rowCountERK11QModelIndex(
    const QAbstractItemModel *self,
    const QModelIndex *parent) {
  return self->rowCount(*parent);
}

//  int QAbstractItemModel::columnCount(const QModelIndex &parent) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK18QAbstractItemModel11columnCountERK11QModelIndex(
    const QAbstractItemModel *self,
    const QModelIndex *parent) {
  return self->columnCount(*parent);
}

//  bool QAbstractItemModel::hasChildren(const QModelIndex &parent) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QAbstractItemModel11hasChildrenERK11QModelIndex(
    const QAbstractItemModel *self,
    const QModelIndex *parent) {
  return self->hasChildren(*parent);
}

//  QVariant QAbstractItemModel::data(const QModelIndex &index, int role)
//      const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK18QAbstractItemModel4dataERK11QModelIndexi(
    const QAbstractItemModel *self,
    const QModelIndex *index,
    int role) {
  return new QVariant(self->data(*index, role));
}

//  bool QAbstractItemModel::setData(const QModelIndex &index, const QVariant
//      &value, int role)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QAbstractItemModel7setDataERK11QModelIndexRK8QVarianti(
    QAbstractItemModel *self,
    const QModelIndex *index,
    const QVariant *value,
    int role) {
  return self->setData(*index, *value, role);
}

//  QVariant QAbstractItemModel::headerData(int section, Qt::Orientation
//      orientation, int role) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK18QAbstractItemModel10headerDataEiN2Qt11OrientationEi(
    const QAbstractItemModel *self,
    int section,
    Qt::Orientation orientation,
    int role) {
  return new QVariant(self->headerData(section, orientation, role));
}

//  bool QAbstractItemModel::setHeaderData(int section, Qt::Orientation
//      orientation, const QVariant &value, int role)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QAbstractItemModel13setHeaderDataEiN2Qt11OrientationERK8QVarianti(
    QAbstractItemModel *self,
    int section,
    Qt::Orientation orientation,
    const QVariant *value,
    int role) {
  return self->setHeaderData(section, orientation, *value, role);
}

//  QMap<int, QVariant> QAbstractItemModel::itemData(const QModelIndex
//      &index) const
extern "C" Q_DECL_EXPORT
QMap<int, QVariant> *ritual_ZNK18QAbstractItemModel8itemDataERK11QModelIndex(
    const QAbstractItemModel *self,
    const QModelIndex *index) {
  return new QMap<int, QVariant>(self->itemData(*index));
}

//  bool QAbstractItemModel::setItemData(const QModelIndex &index, const
//      QMap<int, QVariant> &roles)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QAbstractItemModel11setItemDataERK11QModelIndexRK4QMapIi8QVariantE(
    QAbstractItemModel *self,
    const QModelIndex *index,
    const QMap<int, QVariant> *roles) {
  return self->setItemData(*index, *roles);
}

//  bool QAbstractItemModel::clearItemData(const QModelIndex &index)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QAbstractItemModel13clearItemDataERK11QModelIndex(
    QAbstractItemModel *self,
    const QModelIndex *index) {
  return self->clearItemData(*index);
}

//  QStringList QAbstractItemModel::mimeTypes() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK18QAbstractItemModel9mimeTypesEv(
    const QAbstractItemModel *self) {
  return new QList<QString>(self->mimeTypes());
}

//  QMimeData *QAbstractItemModel::mimeData(const QModelIndexList &indexes)
//      const
extern "C" Q_DECL_EXPORT
QMimeData *ritual_ZNK18QAbstractItemModel8mimeDataERK5QListI11QModelIndexE(
    const QAbstractItemModel *self,
    const QList<QModelIndex> *indexes) {
  return self->mimeData(*indexes);
}

//  bool QAbstractItemModel::canDropMimeData(const QMimeData *data,
//      Qt::DropAction action, int row, int column, const QModelIndex
//      &parent) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QAbstractItemModel15canDropMimeDataEPK9QMimeDataN2Qt10DropActionEiiRK11QModelIndex(
    const QAbstractItemModel *self,
    const QMimeData *data,
    Qt::DropAction action,
    int row,
    int column,
    const QModelIndex *parent) {
  return self->canDropMimeData(data, action, row, column, *parent);
}

//  bool QAbstractItemModel::dropMimeData(const QMimeData *data,
//      Qt::DropAction action, int row, int column, const QModelIndex
//      &parent)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QAbstractItemModel12dropMimeDataEPK9QMimeDataN2Qt10DropActionEiiRK11QModelIndex(
    QAbstractItemModel *self,
    const QMimeData *data,
    Qt::DropAction action,
    int row,
    int column,
    const QModelIndex *parent) {
  return self->dropMimeData(data, action, row, column, *parent);
}

//  Qt::DropActions QAbstractItemModel::supportedDropActions() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK18QAbstractItemModel20supportedDropActionsEv(
    const QAbstractItemModel *self) {
  return static_cast<int>(self->supportedDropActions().toInt());
}

//  Qt::DropActions QAbstractItemModel::supportedDragActions() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK18QAbstractItemModel20supportedDragActionsEv(
    const QAbstractItemModel *self) {
  return static_cast<int>(self->supportedDragActions().toInt());
}

//  bool QAbstractItemModel::insertRows(int row, int count, const QModelIndex
//      &parent)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QAbstractItemModel10insertRowsEiiRK11QModelIndex(
    QAbstractItemModel *self,
    int row,
    int count,
    const QModelIndex *parent) {
  return self->insertRows(row, count, *parent);
}

//  bool QAbstractItemModel::insertColumns(int column, int count, const
//      QModelIndex &parent)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QAbstractItemModel13insertColumnsEiiRK11QModelIndex(
    QAbstractItemModel *self,
    int column,
    int count,
    const QModelIndex *parent) {
  return self->insertColumns(column, count, *parent);
}

//  bool QAbstractItemModel::removeRows(int row, int count, const QModelIndex
//      &parent)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QAbstractItemModel10removeRowsEiiRK11QModelIndex(
    QAbstractItemModel *self,
    int row,
    int count,
    const QModelIndex *parent) {
  return self->removeRows(row, count, *parent);
}

//  bool QAbstractItemModel::removeColumns(int column, int count, const
//      QModelIndex &parent)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QAbstractItemModel13removeColumnsEiiRK11QModelIndex(
    QAbstractItemModel *self,
    int column,
    int count,
    const QModelIndex *parent) {
  return self->removeColumns(column, count, *parent);
}

//  bool QAbstractItemModel::moveRows(const QModelIndex &sourceParent, int
//      sourceRow, int count, const QModelIndex &destinationParent, int
//      destinationChild)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QAbstractItemModel8moveRowsERK11QModelIndexiiS2_i(
    QAbstractItemModel *self,
    const QModelIndex *sourceParent,
    int sourceRow,
    int count,
    const QModelIndex *destinationParent,
    int destinationChild) {
  return self->moveRows(
      *sourceParent,
      sourceRow,
      count,
      *destinationParent,
      destinationChild);
}

//  bool QAbstractItemModel::moveColumns(const QModelIndex &sourceParent, int
//      sourceColumn, int count, const QModelIndex &destinationParent, int
//      destinationChild)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QAbstractItemModel11moveColumnsERK11QModelIndexiiS2_i(
    QAbstractItemModel *self,
    const QModelIndex *sourceParent,
    int sourceColumn,
    int count,
    const QModelIndex *destinationParent,
    int destinationChild) {
  return self->moveColumns(
      *sourceParent,
      sourceColumn,
      count,
      *destinationParent,
      destinationChild);
}

//  bool QAbstractItemModel::insertRow(int row, const QModelIndex &parent)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QAbstractItemModel9insertRowEiRK11QModelIndex(
    QAbstractItemModel *self,
    int row,
    const QModelIndex *parent) {
  return self->insertRow(row, *parent);
}

//  bool QAbstractItemModel::insertColumn(int column, const QModelIndex
//      &parent)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QAbstractItemModel12insertColumnEiRK11QModelIndex(
    QAbstractItemModel *self,
    int column,
    const QModelIndex *parent) {
  return self->insertColumn(column, *parent);
}

//  bool QAbstractItemModel::removeRow(int row, const QModelIndex &parent)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QAbstractItemModel9removeRowEiRK11QModelIndex(
    QAbstractItemModel *self,
    int row,
    const QModelIndex *parent) {
  return self->removeRow(row, *parent);
}

//  bool QAbstractItemModel::removeColumn(int column, const QModelIndex
//      &parent)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QAbstractItemModel12removeColumnEiRK11QModelIndex(
    QAbstractItemModel *self,
    int column,
    const QModelIndex *parent) {
  return self->removeColumn(column, *parent);
}

//  bool QAbstractItemModel::moveRow(const QModelIndex &sourceParent, int
//      sourceRow, const QModelIndex &destinationParent, int
//      destinationChild)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QAbstractItemModel7moveRowERK11QModelIndexiS2_i(
    QAbstractItemModel *self,
    const QModelIndex *sourceParent,
    int sourceRow,
    const QModelIndex *destinationParent,
    int destinationChild) {
  return self->moveRow(
      *sourceParent,
      sourceRow,
      *destinationParent,
      destinationChild);
}

//  bool QAbstractItemModel::moveColumn(const QModelIndex &sourceParent, int
//      sourceColumn, const QModelIndex &destinationParent, int
//      destinationChild)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QAbstractItemModel10moveColumnERK11QModelIndexiS2_i(
    QAbstractItemModel *self,
    const QModelIndex *sourceParent,
    int sourceColumn,
    const QModelIndex *destinationParent,
    int destinationChild) {
  return self->moveColumn(
      *sourceParent,
      sourceColumn,
      *destinationParent,
      destinationChild);
}

//  void QAbstractItemModel::fetchMore(const QModelIndex &parent)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractItemModel9fetchMoreERK11QModelIndex(
    QAbstractItemModel *self,
    const QModelIndex *parent) {
  self->fetchMore(*parent);
}

//  bool QAbstractItemModel::canFetchMore(const QModelIndex &parent) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QAbstractItemModel12canFetchMoreERK11QModelIndex(
    const QAbstractItemModel *self,
    const QModelIndex *parent) {
  return self->canFetchMore(*parent);
}

//  Qt::ItemFlags QAbstractItemModel::flags(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK18QAbstractItemModel5flagsERK11QModelIndex(
    const QAbstractItemModel *self,
    const QModelIndex *index) {
  return static_cast<int>(self->flags(*index).toInt());
}

//  void QAbstractItemModel::sort(int column, Qt::SortOrder order)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractItemModel4sortEiN2Qt9SortOrderE(
    QAbstractItemModel *self,
    int column,
    Qt::SortOrder order) {
  self->sort(column, order);
}

//  QModelIndex QAbstractItemModel::buddy(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZNK18QAbstractItemModel5buddyERK11QModelIndex(
    const QAbstractItemModel *self,
    const QModelIndex *index) {
  return new QModelIndex(self->buddy(*index));
}

//  QModelIndexList QAbstractItemModel::match(const QModelIndex &start, int
//      role, const QVariant &value, int hits, Qt::MatchFlags flags) const
extern "C" Q_DECL_EXPORT
QList<QModelIndex> *ritual_ZNK18QAbstractItemModel5matchERK11QModelIndexiRK8QVarianti6QFlagsIN2Qt9MatchFlagEE(
    const QAbstractItemModel *self,
    const QModelIndex *start,
    int role,
    const QVariant *value,
    int hits,
    int flags) {
  return new QList<QModelIndex>(
      self->match(
          *start,
          role,
          *value,
          hits,
          QFlags<Qt::MatchFlag>::fromInt(flags)));
}

//  QSize QAbstractItemModel::span(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK18QAbstractItemModel4spanERK11QModelIndex(
    const QAbstractItemModel *self,
    const QModelIndex *index) {
  return new QSize(self->span(*index));
}

//  QHash<int, QByteArray> QAbstractItemModel::roleNames() const
extern "C" Q_DECL_EXPORT
QHash<int, QByteArray> *ritual_ZNK18QAbstractItemModel9roleNamesEv(
    const QAbstractItemModel *self) {
  return new QHash<int, QByteArray>(self->roleNames());
}

//  bool QAbstractItemModel::checkIndex(const QModelIndex &index,
//      CheckIndexOptions options) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QAbstractItemModel10checkIndexERK11QModelIndex6QFlagsINS_16CheckIndexOptionEE(
    const QAbstractItemModel *self,
    const QModelIndex *index,
    int options) {
  return self->checkIndex(
      *index,
      QFlags<QAbstractItemModel::CheckIndexOption>::fromInt(options));
}

//  void QAbstractItemModel::multiData(const QModelIndex &index,
//      QModelRoleDataSpan roleDataSpan) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK18QAbstractItemModel9multiDataERK11QModelIndex18QModelRoleDataSpan(
    const QAbstractItemModel *self,
    const QModelIndex *index,
    const QModelRoleDataSpan *roleDataSpan) {
  self->multiData(*index, *roleDataSpan);
}

//  void QAbstractItemModel::dataChanged(const QModelIndex &topLeft, const
//      QModelIndex &bottomRight, const QList<int> &roles)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractItemModel11dataChangedERK11QModelIndexS2_RK5QListIiE(
    QAbstractItemModel *self,
    const QModelIndex *topLeft,
    const QModelIndex *bottomRight,
    const QList<int> *roles) {
  self->dataChanged(*topLeft, *bottomRight, *roles);
}

//  void QAbstractItemModel::headerDataChanged(Qt::Orientation orientation,
//      int first, int last)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractItemModel17headerDataChangedEN2Qt11OrientationEii(
    QAbstractItemModel *self,
    Qt::Orientation orientation,
    int first,
    int last) {
  self->headerDataChanged(orientation, first, last);
}

//  void QAbstractItemModel::layoutChanged(const QList<QPersistentModelIndex>
//      &parents, QAbstractItemModel::LayoutChangeHint hint)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractItemModel13layoutChangedERK5QListI21QPersistentModelIndexENS_16LayoutChangeHintE(
    QAbstractItemModel *self,
    const QList<QPersistentModelIndex> *parents,
    QAbstractItemModel::LayoutChangeHint hint) {
  self->layoutChanged(*parents, hint);
}

//  void QAbstractItemModel::layoutAboutToBeChanged(const
//      QList<QPersistentModelIndex> &parents,
//      QAbstractItemModel::LayoutChangeHint hint)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractItemModel22layoutAboutToBeChangedERK5QListI21QPersistentModelIndexENS_16LayoutChangeHintE(
    QAbstractItemModel *self,
    const QList<QPersistentModelIndex> *parents,
    QAbstractItemModel::LayoutChangeHint hint) {
  self->layoutAboutToBeChanged(*parents, hint);
}

//  void QAbstractItemModel::rowsAboutToBeInserted(const QModelIndex &parent,
//      int first, int last, QPrivateSignal a3)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractItemModel21rowsAboutToBeInsertedERK11QModelIndexiiNS_14QPrivateSignalE(
    QAbstractItemModel *self,
    const QModelIndex *parent,
    int first,
    int last) {
  self->rowsAboutToBeInserted(
      *parent,
      first,
      last,
      QAbstractItemModel::QPrivateSignal());
}

//  void QAbstractItemModel::rowsInserted(const QModelIndex &parent, int
//      first, int last, QPrivateSignal a3)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractItemModel12rowsInsertedERK11QModelIndexiiNS_14QPrivateSignalE(
    QAbstractItemModel *self,
    const QModelIndex *parent,
    int first,
    int last) {
  self->rowsInserted(
      *parent,
      first,
      last,
      QAbstractItemModel::QPrivateSignal());
}

//  void QAbstractItemModel::rowsAboutToBeRemoved(const QModelIndex &parent,
//      int first, int last, QPrivateSignal a3)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractItemModel20rowsAboutToBeRemovedERK11QModelIndexiiNS_14QPrivateSignalE(
    QAbstractItemModel *self,
    const QModelIndex *parent,
    int first,
    int last) {
  self->rowsAboutToBeRemoved(
      *parent,
      first,
      last,
      QAbstractItemModel::QPrivateSignal());
}

//  void QAbstractItemModel::rowsRemoved(const QModelIndex &parent, int
//      first, int last, QPrivateSignal a3)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractItemModel11rowsRemovedERK11QModelIndexiiNS_14QPrivateSignalE(
    QAbstractItemModel *self,
    const QModelIndex *parent,
    int first,
    int last) {
  self->rowsRemoved(
      *parent,
      first,
      last,
      QAbstractItemModel::QPrivateSignal());
}

//  void QAbstractItemModel::columnsAboutToBeInserted(const QModelIndex
//      &parent, int first, int last, QPrivateSignal a3)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractItemModel24columnsAboutToBeInsertedERK11QModelIndexiiNS_14QPrivateSignalE(
    QAbstractItemModel *self,
    const QModelIndex *parent,
    int first,
    int last) {
  self->columnsAboutToBeInserted(
      *parent,
      first,
      last,
      QAbstractItemModel::QPrivateSignal());
}

//  void QAbstractItemModel::columnsInserted(const QModelIndex &parent, int
//      first, int last, QPrivateSignal a3)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractItemModel15columnsInsertedERK11QModelIndexiiNS_14QPrivateSignalE(
    QAbstractItemModel *self,
    const QModelIndex *parent,
    int first,
    int last) {
  self->columnsInserted(
      *parent,
      first,
      last,
      QAbstractItemModel::QPrivateSignal());
}

//  void QAbstractItemModel::columnsAboutToBeRemoved(const QModelIndex
//      &parent, int first, int last, QPrivateSignal a3)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractItemModel23columnsAboutToBeRemovedERK11QModelIndexiiNS_14QPrivateSignalE(
    QAbstractItemModel *self,
    const QModelIndex *parent,
    int first,
    int last) {
  self->columnsAboutToBeRemoved(
      *parent,
      first,
      last,
      QAbstractItemModel::QPrivateSignal());
}

//  void QAbstractItemModel::columnsRemoved(const QModelIndex &parent, int
//      first, int last, QPrivateSignal a3)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractItemModel14columnsRemovedERK11QModelIndexiiNS_14QPrivateSignalE(
    QAbstractItemModel *self,
    const QModelIndex *parent,
    int first,
    int last) {
  self->columnsRemoved(
      *parent,
      first,
      last,
      QAbstractItemModel::QPrivateSignal());
}

//  void QAbstractItemModel::modelAboutToBeReset(QPrivateSignal a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractItemModel19modelAboutToBeResetENS_14QPrivateSignalE(
    QAbstractItemModel *self) {
  self->modelAboutToBeReset(QAbstractItemModel::QPrivateSignal());
}

//  void QAbstractItemModel::modelReset(QPrivateSignal a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractItemModel10modelResetENS_14QPrivateSignalE(
    QAbstractItemModel *self) {
  self->modelReset(QAbstractItemModel::QPrivateSignal());
}

//  void QAbstractItemModel::rowsAboutToBeMoved(const QModelIndex
//      &sourceParent, int sourceStart, int sourceEnd, const QModelIndex
//      &destinationParent, int destinationRow, QPrivateSignal a5)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractItemModel18rowsAboutToBeMovedERK11QModelIndexiiS2_iNS_14QPrivateSignalE(
    QAbstractItemModel *self,
    const QModelIndex *sourceParent,
    int sourceStart,
    int sourceEnd,
    const QModelIndex *destinationParent,
    int destinationRow) {
  self->rowsAboutToBeMoved(
      *sourceParent,
      sourceStart,
      sourceEnd,
      *destinationParent,
      destinationRow,
      QAbstractItemModel::QPrivateSignal());
}

//  void QAbstractItemModel::rowsMoved(const QModelIndex &sourceParent, int
//      sourceStart, int sourceEnd, const QModelIndex &destinationParent, int
//      destinationRow, QPrivateSignal a5)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractItemModel9rowsMovedERK11QModelIndexiiS2_iNS_14QPrivateSignalE(
    QAbstractItemModel *self,
    const QModelIndex *sourceParent,
    int sourceStart,
    int sourceEnd,
    const QModelIndex *destinationParent,
    int destinationRow) {
  self->rowsMoved(
      *sourceParent,
      sourceStart,
      sourceEnd,
      *destinationParent,
      destinationRow,
      QAbstractItemModel::QPrivateSignal());
}

//  void QAbstractItemModel::columnsAboutToBeMoved(const QModelIndex
//      &sourceParent, int sourceStart, int sourceEnd, const QModelIndex
//      &destinationParent, int destinationColumn, QPrivateSignal a5)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractItemModel21columnsAboutToBeMovedERK11QModelIndexiiS2_iNS_14QPrivateSignalE(
    QAbstractItemModel *self,
    const QModelIndex *sourceParent,
    int sourceStart,
    int sourceEnd,
    const QModelIndex *destinationParent,
    int destinationColumn) {
  self->columnsAboutToBeMoved(
      *sourceParent,
      sourceStart,
      sourceEnd,
      *destinationParent,
      destinationColumn,
      QAbstractItemModel::QPrivateSignal());
}

//  void QAbstractItemModel::columnsMoved(const QModelIndex &sourceParent,
//      int sourceStart, int sourceEnd, const QModelIndex &destinationParent,
//      int destinationColumn, QPrivateSignal a5)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractItemModel12columnsMovedERK11QModelIndexiiS2_iNS_14QPrivateSignalE(
    QAbstractItemModel *self,
    const QModelIndex *sourceParent,
    int sourceStart,
    int sourceEnd,
    const QModelIndex *destinationParent,
    int destinationColumn) {
  self->columnsMoved(
      *sourceParent,
      sourceStart,
      sourceEnd,
      *destinationParent,
      destinationColumn,
      QAbstractItemModel::QPrivateSignal());
}

//  bool QAbstractItemModel::submit()
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QAbstractItemModel6submitEv(QAbstractItemModel *self) {
  return self->submit();
}

//  void QAbstractItemModel::revert()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractItemModel6revertEv(QAbstractItemModel *self) {
  self->revert();
}

//  void QAbstractItemModel::resetInternalData()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractItemModel17resetInternalDataEv(
    QAbstractItemModel *self) {
  self->resetInternalData();
}

//  QAbstractItemModel::QAbstractItemModel(QAbstractItemModelPrivate &dd,
//      QObject *parent)
extern "C" Q_DECL_EXPORT
QAbstractItemModel *ritual_ZN18QAbstractItemModelC1ER25QAbstractItemModelPrivateP7QObject(
    QAbstractItemModelPrivate *dd,
    QObject *parent) {
  return new CuteQAbstractItemModel(*dd, parent);
}

//  QModelIndex QAbstractItemModel::createIndex(int row, int column, const
//      void *data) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZNK18QAbstractItemModel11createIndexEiiPKv(
    const QAbstractItemModel *self,
    int row,
    int column,
    const void *data) {
  return new QModelIndex(self->createIndex(row, column, data));
}

//  QModelIndex QAbstractItemModel::createIndex(int row, int column, quintptr
//      id) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZNK18QAbstractItemModel11createIndexEiiy(
    const QAbstractItemModel *self,
    int row,
    int column,
    quintptr id) {
  return new QModelIndex(self->createIndex(row, column, id));
}

//  void QAbstractItemModel::encodeData(const QModelIndexList &indexes,
//      QDataStream &stream) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK18QAbstractItemModel10encodeDataERK5QListI11QModelIndexER11QDataStream(
    const QAbstractItemModel *self,
    const QList<QModelIndex> *indexes,
    QDataStream *stream) {
  self->encodeData(*indexes, *stream);
}

//  bool QAbstractItemModel::decodeData(int row, int column, const
//      QModelIndex &parent, QDataStream &stream)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QAbstractItemModel10decodeDataEiiRK11QModelIndexR11QDataStream(
    QAbstractItemModel *self,
    int row,
    int column,
    const QModelIndex *parent,
    QDataStream *stream) {
  return self->decodeData(row, column, *parent, *stream);
}

//  void QAbstractItemModel::beginInsertRows(const QModelIndex &parent, int
//      first, int last)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractItemModel15beginInsertRowsERK11QModelIndexii(
    QAbstractItemModel *self,
    const QModelIndex *parent,
    int first,
    int last) {
  self->beginInsertRows(*parent, first, last);
}

//  void QAbstractItemModel::endInsertRows()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractItemModel13endInsertRowsEv(
    QAbstractItemModel *self) {
  self->endInsertRows();
}

//  void QAbstractItemModel::beginRemoveRows(const QModelIndex &parent, int
//      first, int last)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractItemModel15beginRemoveRowsERK11QModelIndexii(
    QAbstractItemModel *self,
    const QModelIndex *parent,
    int first,
    int last) {
  self->beginRemoveRows(*parent, first, last);
}

//  void QAbstractItemModel::endRemoveRows()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractItemModel13endRemoveRowsEv(
    QAbstractItemModel *self) {
  self->endRemoveRows();
}

//  bool QAbstractItemModel::beginMoveRows(const QModelIndex &sourceParent,
//      int sourceFirst, int sourceLast, const QModelIndex
//      &destinationParent, int destinationRow)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QAbstractItemModel13beginMoveRowsERK11QModelIndexiiS2_i(
    QAbstractItemModel *self,
    const QModelIndex *sourceParent,
    int sourceFirst,
    int sourceLast,
    const QModelIndex *destinationParent,
    int destinationRow) {
  return self->beginMoveRows(
      *sourceParent,
      sourceFirst,
      sourceLast,
      *destinationParent,
      destinationRow);
}

//  void QAbstractItemModel::endMoveRows()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractItemModel11endMoveRowsEv(QAbstractItemModel *self) {
  self->endMoveRows();
}

//  void QAbstractItemModel::beginInsertColumns(const QModelIndex &parent,
//      int first, int last)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractItemModel18beginInsertColumnsERK11QModelIndexii(
    QAbstractItemModel *self,
    const QModelIndex *parent,
    int first,
    int last) {
  self->beginInsertColumns(*parent, first, last);
}

//  void QAbstractItemModel::endInsertColumns()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractItemModel16endInsertColumnsEv(
    QAbstractItemModel *self) {
  self->endInsertColumns();
}

//  void QAbstractItemModel::beginRemoveColumns(const QModelIndex &parent,
//      int first, int last)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractItemModel18beginRemoveColumnsERK11QModelIndexii(
    QAbstractItemModel *self,
    const QModelIndex *parent,
    int first,
    int last) {
  self->beginRemoveColumns(*parent, first, last);
}

//  void QAbstractItemModel::endRemoveColumns()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractItemModel16endRemoveColumnsEv(
    QAbstractItemModel *self) {
  self->endRemoveColumns();
}

//  bool QAbstractItemModel::beginMoveColumns(const QModelIndex
//      &sourceParent, int sourceFirst, int sourceLast, const QModelIndex
//      &destinationParent, int destinationColumn)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QAbstractItemModel16beginMoveColumnsERK11QModelIndexiiS2_i(
    QAbstractItemModel *self,
    const QModelIndex *sourceParent,
    int sourceFirst,
    int sourceLast,
    const QModelIndex *destinationParent,
    int destinationColumn) {
  return self->beginMoveColumns(
      *sourceParent,
      sourceFirst,
      sourceLast,
      *destinationParent,
      destinationColumn);
}

//  void QAbstractItemModel::endMoveColumns()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractItemModel14endMoveColumnsEv(
    QAbstractItemModel *self) {
  self->endMoveColumns();
}

//  void QAbstractItemModel::beginResetModel()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractItemModel15beginResetModelEv(
    QAbstractItemModel *self) {
  self->beginResetModel();
}

//  void QAbstractItemModel::endResetModel()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractItemModel13endResetModelEv(
    QAbstractItemModel *self) {
  self->endResetModel();
}

//  void QAbstractItemModel::changePersistentIndex(const QModelIndex &from,
//      const QModelIndex &to)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractItemModel21changePersistentIndexERK11QModelIndexS2_(
    QAbstractItemModel *self,
    const QModelIndex *from,
    const QModelIndex *to) {
  self->changePersistentIndex(*from, *to);
}

//  void QAbstractItemModel::changePersistentIndexList(const QModelIndexList
//      &from, const QModelIndexList &to)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QAbstractItemModel25changePersistentIndexListERK5QListI11QModelIndexES4_(
    QAbstractItemModel *self,
    const QList<QModelIndex> *from,
    const QList<QModelIndex> *to) {
  self->changePersistentIndexList(*from, *to);
}

//  QModelIndexList QAbstractItemModel::persistentIndexList() const
extern "C" Q_DECL_EXPORT
QList<QModelIndex> *ritual_ZNK18QAbstractItemModel19persistentIndexListEv(
    const QAbstractItemModel *self) {
  return new QList<QModelIndex>(self->persistentIndexList());
}

//  Qt::weak_ordering QAbstractItemModel::compareData(const QVariant &left,
//      const QVariant &right)
extern "C" Q_DECL_EXPORT
Qt::weak_ordering *ritual_ZN18QAbstractItemModel11compareDataERK8QVariantS2_(
    const QVariant *left,
    const QVariant *right) {
  return new Qt::weak_ordering(
      QAbstractItemModel::compareData(
          *left,
          *right));
}

//  Qt::weak_ordering QAbstractItemModel::compareData(const QVariant &left,
//      const QVariant &right, const QCollator &collator)
extern "C" Q_DECL_EXPORT
Qt::weak_ordering *ritual_ZN18QAbstractItemModel11compareDataERK8QVariantS2_RK9QCollator(
    const QVariant *left,
    const QVariant *right,
    const QCollator *collator) {
  return new Qt::weak_ordering(
      QAbstractItemModel::compareData(
          *left,
          *right,
          *collator));
}

//  QAbstractItemModelPrivate *QAbstractItemModel::d_func()
extern "C" Q_DECL_EXPORT
QAbstractItemModelPrivate *ritual_ZN18QAbstractItemModel6d_funcEv(
    QAbstractItemModel *self) {
  return self->d_func();
}

//  const QAbstractItemModelPrivate *QAbstractItemModel::d_func() const
extern "C" Q_DECL_EXPORT
const QAbstractItemModelPrivate *ritual_ZNK18QAbstractItemModel6d_funcEv(
    const QAbstractItemModel *self) {
  return self->d_func();
}

//  Qt::weak_ordering QAbstractItemModel::compareDataImpl(const QVariant
//      &left, const QVariant &right, const QCollator *collator)
extern "C" Q_DECL_EXPORT
Qt::weak_ordering *ritual_ZN18QAbstractItemModel15compareDataImplERK8QVariantS2_PK9QCollator(
    const QVariant *left,
    const QVariant *right,
    const QCollator *collator) {
  return new Qt::weak_ordering(
      QAbstractItemModel::compareDataImpl(
          *left,
          *right,
          collator));
}

//  a Python function taken by a CuteQAbstractItemModel, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAbstractItemModel(
    QAbstractItemModel *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAbstractItemModel *>(self)->take(key, call);
}

//  the method list moc wrote for QAbstractItemModel, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QAbstractItemModel() {
  return &QAbstractItemModel::staticMetaObject;
}

//  QModelIndex QAbstractItemModel::sibling(int row, int column, const
//      QModelIndex &idx) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_own_ZNK18QAbstractItemModel7siblingEiiRK11QModelIndex(
    const QAbstractItemModel *self,
    int row,
    int column,
    const QModelIndex *idx) {
  return new QModelIndex(
      self->QAbstractItemModel::sibling(
          row,
          column,
          *idx));
}

//  bool QAbstractItemModel::hasChildren(const QModelIndex &parent) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK18QAbstractItemModel11hasChildrenERK11QModelIndex(
    const QAbstractItemModel *self,
    const QModelIndex *parent) {
  return self->QAbstractItemModel::hasChildren(*parent);
}

//  bool QAbstractItemModel::setData(const QModelIndex &index, const QVariant
//      &value, int role)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN18QAbstractItemModel7setDataERK11QModelIndexRK8QVarianti(
    QAbstractItemModel *self,
    const QModelIndex *index,
    const QVariant *value,
    int role) {
  return self->QAbstractItemModel::setData(*index, *value, role);
}

//  QVariant QAbstractItemModel::headerData(int section, Qt::Orientation
//      orientation, int role) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZNK18QAbstractItemModel10headerDataEiN2Qt11OrientationEi(
    const QAbstractItemModel *self,
    int section,
    Qt::Orientation orientation,
    int role) {
  return new QVariant(
      self->QAbstractItemModel::headerData(
          section,
          orientation,
          role));
}

//  bool QAbstractItemModel::setHeaderData(int section, Qt::Orientation
//      orientation, const QVariant &value, int role)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN18QAbstractItemModel13setHeaderDataEiN2Qt11OrientationERK8QVarianti(
    QAbstractItemModel *self,
    int section,
    Qt::Orientation orientation,
    const QVariant *value,
    int role) {
  return self->QAbstractItemModel::setHeaderData(
      section,
      orientation,
      *value,
      role);
}

//  bool QAbstractItemModel::clearItemData(const QModelIndex &index)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN18QAbstractItemModel13clearItemDataERK11QModelIndex(
    QAbstractItemModel *self,
    const QModelIndex *index) {
  return self->QAbstractItemModel::clearItemData(*index);
}

//  bool QAbstractItemModel::canDropMimeData(const QMimeData *data,
//      Qt::DropAction action, int row, int column, const QModelIndex
//      &parent) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK18QAbstractItemModel15canDropMimeDataEPK9QMimeDataN2Qt10DropActionEiiRK11QModelIndex(
    const QAbstractItemModel *self,
    const QMimeData *data,
    Qt::DropAction action,
    int row,
    int column,
    const QModelIndex *parent) {
  return self->QAbstractItemModel::canDropMimeData(
      data,
      action,
      row,
      column,
      *parent);
}

//  bool QAbstractItemModel::dropMimeData(const QMimeData *data,
//      Qt::DropAction action, int row, int column, const QModelIndex
//      &parent)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN18QAbstractItemModel12dropMimeDataEPK9QMimeDataN2Qt10DropActionEiiRK11QModelIndex(
    QAbstractItemModel *self,
    const QMimeData *data,
    Qt::DropAction action,
    int row,
    int column,
    const QModelIndex *parent) {
  return self->QAbstractItemModel::dropMimeData(
      data,
      action,
      row,
      column,
      *parent);
}

//  Qt::DropActions QAbstractItemModel::supportedDropActions() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK18QAbstractItemModel20supportedDropActionsEv(
    const QAbstractItemModel *self) {
  return static_cast<int>(
      self->QAbstractItemModel::supportedDropActions().toInt());
}

//  Qt::DropActions QAbstractItemModel::supportedDragActions() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK18QAbstractItemModel20supportedDragActionsEv(
    const QAbstractItemModel *self) {
  return static_cast<int>(
      self->QAbstractItemModel::supportedDragActions().toInt());
}

//  bool QAbstractItemModel::insertRows(int row, int count, const QModelIndex
//      &parent)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN18QAbstractItemModel10insertRowsEiiRK11QModelIndex(
    QAbstractItemModel *self,
    int row,
    int count,
    const QModelIndex *parent) {
  return self->QAbstractItemModel::insertRows(row, count, *parent);
}

//  bool QAbstractItemModel::insertColumns(int column, int count, const
//      QModelIndex &parent)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN18QAbstractItemModel13insertColumnsEiiRK11QModelIndex(
    QAbstractItemModel *self,
    int column,
    int count,
    const QModelIndex *parent) {
  return self->QAbstractItemModel::insertColumns(column, count, *parent);
}

//  bool QAbstractItemModel::removeRows(int row, int count, const QModelIndex
//      &parent)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN18QAbstractItemModel10removeRowsEiiRK11QModelIndex(
    QAbstractItemModel *self,
    int row,
    int count,
    const QModelIndex *parent) {
  return self->QAbstractItemModel::removeRows(row, count, *parent);
}

//  bool QAbstractItemModel::removeColumns(int column, int count, const
//      QModelIndex &parent)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN18QAbstractItemModel13removeColumnsEiiRK11QModelIndex(
    QAbstractItemModel *self,
    int column,
    int count,
    const QModelIndex *parent) {
  return self->QAbstractItemModel::removeColumns(column, count, *parent);
}

//  bool QAbstractItemModel::moveRows(const QModelIndex &sourceParent, int
//      sourceRow, int count, const QModelIndex &destinationParent, int
//      destinationChild)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN18QAbstractItemModel8moveRowsERK11QModelIndexiiS2_i(
    QAbstractItemModel *self,
    const QModelIndex *sourceParent,
    int sourceRow,
    int count,
    const QModelIndex *destinationParent,
    int destinationChild) {
  return self->QAbstractItemModel::moveRows(
      *sourceParent,
      sourceRow,
      count,
      *destinationParent,
      destinationChild);
}

//  bool QAbstractItemModel::moveColumns(const QModelIndex &sourceParent, int
//      sourceColumn, int count, const QModelIndex &destinationParent, int
//      destinationChild)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN18QAbstractItemModel11moveColumnsERK11QModelIndexiiS2_i(
    QAbstractItemModel *self,
    const QModelIndex *sourceParent,
    int sourceColumn,
    int count,
    const QModelIndex *destinationParent,
    int destinationChild) {
  return self->QAbstractItemModel::moveColumns(
      *sourceParent,
      sourceColumn,
      count,
      *destinationParent,
      destinationChild);
}

//  void QAbstractItemModel::fetchMore(const QModelIndex &parent)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18QAbstractItemModel9fetchMoreERK11QModelIndex(
    QAbstractItemModel *self,
    const QModelIndex *parent) {
  self->QAbstractItemModel::fetchMore(*parent);
}

//  bool QAbstractItemModel::canFetchMore(const QModelIndex &parent) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK18QAbstractItemModel12canFetchMoreERK11QModelIndex(
    const QAbstractItemModel *self,
    const QModelIndex *parent) {
  return self->QAbstractItemModel::canFetchMore(*parent);
}

//  Qt::ItemFlags QAbstractItemModel::flags(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK18QAbstractItemModel5flagsERK11QModelIndex(
    const QAbstractItemModel *self,
    const QModelIndex *index) {
  return static_cast<int>(self->QAbstractItemModel::flags(*index).toInt());
}

//  void QAbstractItemModel::sort(int column, Qt::SortOrder order)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18QAbstractItemModel4sortEiN2Qt9SortOrderE(
    QAbstractItemModel *self,
    int column,
    Qt::SortOrder order) {
  self->QAbstractItemModel::sort(column, order);
}

//  QModelIndex QAbstractItemModel::buddy(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_own_ZNK18QAbstractItemModel5buddyERK11QModelIndex(
    const QAbstractItemModel *self,
    const QModelIndex *index) {
  return new QModelIndex(self->QAbstractItemModel::buddy(*index));
}

//  QSize QAbstractItemModel::span(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
QSize *ritual_own_ZNK18QAbstractItemModel4spanERK11QModelIndex(
    const QAbstractItemModel *self,
    const QModelIndex *index) {
  return new QSize(self->QAbstractItemModel::span(*index));
}

//  void QAbstractItemModel::multiData(const QModelIndex &index,
//      QModelRoleDataSpan roleDataSpan) const
extern "C" Q_DECL_EXPORT
void ritual_own_ZNK18QAbstractItemModel9multiDataERK11QModelIndex18QModelRoleDataSpan(
    const QAbstractItemModel *self,
    const QModelIndex *index,
    const QModelRoleDataSpan *roleDataSpan) {
  self->QAbstractItemModel::multiData(*index, *roleDataSpan);
}

//  bool QAbstractItemModel::submit()
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN18QAbstractItemModel6submitEv(QAbstractItemModel *self) {
  return self->QAbstractItemModel::submit();
}

//  void QAbstractItemModel::revert()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18QAbstractItemModel6revertEv(QAbstractItemModel *self) {
  self->QAbstractItemModel::revert();
}

//  void QAbstractItemModel::resetInternalData()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18QAbstractItemModel17resetInternalDataEv(
    QAbstractItemModel *self) {
  static_cast<OwnQAbstractItemModel *>(self)->OwnQAbstractItemModel::resetInternalData();
}

//  QList<QAbstractItemModel *>::QList()
extern "C" Q_DECL_EXPORT
QList<QAbstractItemModel *> *ritual_list_make_QAbstractItemModel_ptr() {
  return new QList<QAbstractItemModel *>();
}

//  void QList<QAbstractItemModel *>::append(const QAbstractItemModel *
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QAbstractItemModel_ptr(
    QList<QAbstractItemModel *> *self,
    QAbstractItemModel *element) {
  self->append(element);
}

//  qsizetype QList<QAbstractItemModel *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QAbstractItemModel_ptr(
    const QList<QAbstractItemModel *> *self) {
  return self->size();
}

//  const QAbstractItemModel * &QList<QAbstractItemModel *>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QAbstractItemModel *ritual_list_at_QAbstractItemModel_ptr(
    const QList<QAbstractItemModel *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QAbstractItemModel *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QAbstractItemModel_ptr(
    QList<QAbstractItemModel *> *self) {
  delete self;
}

#endif  // QT_CONFIG(itemmodel)
#endif  // QT_CONFIG(itemmodel)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)

//  QMap<int, QVariant> QAbstractItemModel::itemData(const QModelIndex
//      &index) const
extern "C" Q_DECL_EXPORT
QMap<int, QVariant> *ritual_own_ZNK18QAbstractItemModel8itemDataERK11QModelIndex(
    const QAbstractItemModel *self,
    const QModelIndex *index) {
  return new QMap<int, QVariant>(self->QAbstractItemModel::itemData(*index));
}

//  bool QAbstractItemModel::setItemData(const QModelIndex &index, const
//      QMap<int, QVariant> &roles)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN18QAbstractItemModel11setItemDataERK11QModelIndexRK4QMapIi8QVariantE(
    QAbstractItemModel *self,
    const QModelIndex *index,
    const QMap<int, QVariant> *roles) {
  return self->QAbstractItemModel::setItemData(*index, *roles);
}

//  QStringList QAbstractItemModel::mimeTypes() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_own_ZNK18QAbstractItemModel9mimeTypesEv(
    const QAbstractItemModel *self) {
  return new QList<QString>(self->QAbstractItemModel::mimeTypes());
}

//  QMimeData *QAbstractItemModel::mimeData(const QModelIndexList &indexes)
//      const
extern "C" Q_DECL_EXPORT
QMimeData *ritual_own_ZNK18QAbstractItemModel8mimeDataERK5QListI11QModelIndexE(
    const QAbstractItemModel *self,
    const QList<QModelIndex> *indexes) {
  return self->QAbstractItemModel::mimeData(*indexes);
}

//  QModelIndexList QAbstractItemModel::match(const QModelIndex &start, int
//      role, const QVariant &value, int hits, Qt::MatchFlags flags) const
extern "C" Q_DECL_EXPORT
QList<QModelIndex> *ritual_own_ZNK18QAbstractItemModel5matchERK11QModelIndexiRK8QVarianti6QFlagsIN2Qt9MatchFlagEE(
    const QAbstractItemModel *self,
    const QModelIndex *start,
    int role,
    const QVariant *value,
    int hits,
    int flags) {
  return new QList<QModelIndex>(
      self->QAbstractItemModel::match(
          *start,
          role,
          *value,
          hits,
          QFlags<Qt::MatchFlag>::fromInt(flags)));
}

//  QHash<int, QByteArray> QAbstractItemModel::roleNames() const
extern "C" Q_DECL_EXPORT
QHash<int, QByteArray> *ritual_own_ZNK18QAbstractItemModel9roleNamesEv(
    const QAbstractItemModel *self) {
  return new QHash<int, QByteArray>(self->QAbstractItemModel::roleNames());
}

#endif  // QT_CONFIG(itemmodel)
#endif  // QT_CONFIG(itemmodel)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)

//  the QMetaType of QList<QAbstractItemModel *>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QAbstractItemModel_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QAbstractItemModel *>>());
}

//  the QMetaSequence of QList<QAbstractItemModel *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QAbstractItemModel_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QAbstractItemModel *>>());
}

#endif  // QT_CONFIG(itemmodel)
#endif  // QT_CONFIG(itemmodel)
