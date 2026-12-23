//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qrangemodel.h, Qt 6.12.0. Edited by hand on 2026-12-14: added by
//  hand, the 16 rituals 'ritual_cute_range_model_of_<name>', for the
//  constructor of QRangeModel, a function template over the type of the
//  range; and on 2026-12-23: the places looked at in the rituals of
//  'insertRows', 'removeRows', 'insertColumns', 'removeColumns' and
//  'moveColumns' and, by 'cuteHasPlace', in 'dropMimeData', and an index of
//  nothing in 'match'. Kept as it is when the generator runs again.
#include <QtCore/qglobal.h>
#if QT_CONFIG(rangemodel)
#include <QtCore/qrangemodel.h>
#include <QtCore/qstring.h>
#include <QtCore/qabstractitemmodel.h>
#include <QtCore/qvariant.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qcollator.h>
#include <QtCore/qsize.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>
#include <cstring>

//  Only a class built on QRangeModel may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQRangeModel : QRangeModel {
  using QRangeModel::resetInternalData;
  using QRangeModel::event;
  using QRangeModel::eventFilter;
};

//  A QRangeModel that Python can take functions over in. Every QRangeModel
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(itemmodel)
typedef int (*CuteQRangeModelCall0)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QVariant * (*CuteQRangeModelCall1)(const void *, int, int, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQRangeModelCall2)(const void *, int, int, const QVariant *, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QVariant * (*CuteQRangeModelCall3)(const void *, const QModelIndex *, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQRangeModelCall4)(const void *, const QModelIndex *, const QVariant *, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QMap<int, QVariant> * (*CuteQRangeModelCall5)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQRangeModelCall6)(const void *, const QModelIndex *, const QMap<int, QVariant> *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQRangeModelCall7)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QHash<int, QByteArray> * (*CuteQRangeModelCall8)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQRangeModelCall9)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQRangeModelCall10)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QModelIndex * (*CuteQRangeModelCall11)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQRangeModelCall12)(const void *, const QMimeData *, int, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQRangeModelCall13)(const void *, const QMimeData *, int, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void * (*CuteQRangeModelCall14)(const void *, const QList<QModelIndex> *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QList<QString> * (*CuteQRangeModelCall15)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QList<QModelIndex> * (*CuteQRangeModelCall16)(const void *, const QModelIndex *, int, const QVariant *, int, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQRangeModelCall17)(const void *, const QModelIndex *, const QModelRoleDataSpan *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQRangeModelCall18)(const void *, int, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QSize * (*CuteQRangeModelCall19)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef int (*CuteQRangeModelCall20)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef int (*CuteQRangeModelCall21)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQRangeModelCall22)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQRangeModelCall23)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQRangeModelCall24)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQRangeModelCall25)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQRangeModelCall26)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRangeModelCall27)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRangeModelCall28)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRangeModelCall29)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRangeModelCall30)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQRangeModelCall31)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
//  By hand (the ledger's P247): whether data can be dropped at a place. Qt
//  puts in rows wherever it is told, past the end too. -1 is the end.
static bool cuteHasPlace(
    const QRangeModel *self,
    int row,
    int column,
    const QModelIndex &parent) {
  return row >= -1 && row <= self->QRangeModel::rowCount(parent) &&
      column >= -1 && column <= self->QRangeModel::columnCount(parent);
}

class CuteQRangeModel : public QRangeModel {
public:
  using QRangeModel::QRangeModel;
  void *taken[32] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel5flagsERK11QModelIndex")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel10headerDataEiN2Qt11OrientationEi")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel13setHeaderDataEiN2Qt11OrientationERK8QVarianti")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel4dataERK11QModelIndexi")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel7setDataERK11QModelIndexRK8QVarianti")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel8itemDataERK11QModelIndex")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel11setItemDataERK11QModelIndexRK4QMapIi8QVariantE")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel13clearItemDataERK11QModelIndex")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel9roleNamesEv")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel12canFetchMoreERK11QModelIndex")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel9fetchMoreERK11QModelIndex")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel5buddyERK11QModelIndex")) {
      taken[11] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel15canDropMimeDataEPK9QMimeDataN2Qt10DropActionEiiRK11QModelIndex")) {
      taken[12] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel12dropMimeDataEPK9QMimeDataN2Qt10DropActionEiiRK11QModelIndex")) {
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
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel9mimeTypesEv")) {
      taken[15] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel5matchERK11QModelIndexiRK8QVarianti6QFlagsIN2Qt9MatchFlagEE")) {
      taken[16] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel9multiDataERK11QModelIndex18QModelRoleDataSpan")) {
      taken[17] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel4sortEiN2Qt9SortOrderE")) {
      taken[18] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel4spanERK11QModelIndex")) {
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
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel20supportedDropActionsEv")) {
      taken[21] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel17resetInternalDataEv")) {
      taken[22] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[23] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[24] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel6submitEv")) {
      taken[25] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel6revertEv")) {
      taken[26] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[27] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[28] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[29] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[30] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[31] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if QT_CONFIG(itemmodel)
  //  Qt::ItemFlags QRangeModel::flags(const QModelIndex &index) const
  Qt::ItemFlags flags(const QModelIndex &index) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQRangeModelCall0 cuteCall = reinterpret_cast<CuteQRangeModelCall0>(taken[0]);
      int cuteGiven = cuteCall(this, &index, &cuteHandled);
      if (cuteHandled) return QFlags<Qt::ItemFlag>::fromInt(cuteGiven);
    }
    return QRangeModel::flags(index);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QVariant QRangeModel::headerData(int section, Qt::Orientation
  //      orientation, int role) const
  QVariant headerData(
      int section,
      Qt::Orientation orientation,
      int role) const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQRangeModelCall1 cuteCall = reinterpret_cast<CuteQRangeModelCall1>(taken[1]);
      const QVariant * cuteGiven = cuteCall(this, section, static_cast<int>(orientation), role, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QRangeModel::headerData(section, orientation, role);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  bool QRangeModel::setHeaderData(int section, Qt::Orientation
  //      orientation, const QVariant &data, int role)
  bool setHeaderData(
      int section,
      Qt::Orientation orientation,
      const QVariant &data,
      int role) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQRangeModelCall2 cuteCall = reinterpret_cast<CuteQRangeModelCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, section, static_cast<int>(orientation), &data, role, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QRangeModel::setHeaderData(section, orientation, data, role);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QVariant QRangeModel::data(const QModelIndex &index, int role) const
  QVariant data(const QModelIndex &index, int role) const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQRangeModelCall3 cuteCall = reinterpret_cast<CuteQRangeModelCall3>(taken[3]);
      const QVariant * cuteGiven = cuteCall(this, &index, role, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QRangeModel::data(index, role);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  bool QRangeModel::setData(const QModelIndex &index, const QVariant
  //      &data, int role)
  bool setData(
      const QModelIndex &index,
      const QVariant &data,
      int role) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQRangeModelCall4 cuteCall = reinterpret_cast<CuteQRangeModelCall4>(taken[4]);
      bool cuteGiven = cuteCall(this, &index, &data, role, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QRangeModel::setData(index, data, role);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QMap<int, QVariant> QRangeModel::itemData(const QModelIndex &index)
  //      const
  QMap<int, QVariant> itemData(const QModelIndex &index) const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQRangeModelCall5 cuteCall = reinterpret_cast<CuteQRangeModelCall5>(taken[5]);
      const QMap<int, QVariant> * cuteGiven = cuteCall(this, &index, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QRangeModel::itemData(index);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  bool QRangeModel::setItemData(const QModelIndex &index, const
  //      QMap<int, QVariant> &data)
  bool setItemData(
      const QModelIndex &index,
      const QMap<int, QVariant> &data) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQRangeModelCall6 cuteCall = reinterpret_cast<CuteQRangeModelCall6>(taken[6]);
      bool cuteGiven = cuteCall(this, &index, &data, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QRangeModel::setItemData(index, data);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  bool QRangeModel::clearItemData(const QModelIndex &index)
  bool clearItemData(const QModelIndex &index) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQRangeModelCall7 cuteCall = reinterpret_cast<CuteQRangeModelCall7>(taken[7]);
      bool cuteGiven = cuteCall(this, &index, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QRangeModel::clearItemData(index);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QHash<int, QByteArray> QRangeModel::roleNames() const
  QHash<int, QByteArray> roleNames() const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQRangeModelCall8 cuteCall = reinterpret_cast<CuteQRangeModelCall8>(taken[8]);
      const QHash<int, QByteArray> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QRangeModel::roleNames();
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  bool QRangeModel::canFetchMore(const QModelIndex &parent) const
  bool canFetchMore(const QModelIndex &parent) const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQRangeModelCall9 cuteCall = reinterpret_cast<CuteQRangeModelCall9>(taken[9]);
      bool cuteGiven = cuteCall(this, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QRangeModel::canFetchMore(parent);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  void QRangeModel::fetchMore(const QModelIndex &parent)
  void fetchMore(const QModelIndex &parent) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQRangeModelCall10 cuteCall = reinterpret_cast<CuteQRangeModelCall10>(taken[10]);
      cuteCall(this, &parent, &cuteHandled);
      if (cuteHandled) return;
    }
    QRangeModel::fetchMore(parent);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QModelIndex QRangeModel::buddy(const QModelIndex &index) const
  QModelIndex buddy(const QModelIndex &index) const override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQRangeModelCall11 cuteCall = reinterpret_cast<CuteQRangeModelCall11>(taken[11]);
      const QModelIndex * cuteGiven = cuteCall(this, &index, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QRangeModel::buddy(index);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  bool QRangeModel::canDropMimeData(const QMimeData *data,
  //      Qt::DropAction action, int row, int column, const QModelIndex
  //      &parent) const
  bool canDropMimeData(
      const QMimeData *data,
      Qt::DropAction action,
      int row,
      int column,
      const QModelIndex &parent) const override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQRangeModelCall12 cuteCall = reinterpret_cast<CuteQRangeModelCall12>(taken[12]);
      bool cuteGiven = cuteCall(this, data, static_cast<int>(action), row, column, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QRangeModel::canDropMimeData(data, action, row, column, parent);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  bool QRangeModel::dropMimeData(const QMimeData *data, Qt::DropAction
  //      action, int row, int column, const QModelIndex &parent)
  bool dropMimeData(
      const QMimeData *data,
      Qt::DropAction action,
      int row,
      int column,
      const QModelIndex &parent) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQRangeModelCall13 cuteCall = reinterpret_cast<CuteQRangeModelCall13>(taken[13]);
      bool cuteGiven = cuteCall(this, data, static_cast<int>(action), row, column, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    if (!cuteHasPlace(this, row, column, parent)) return false;
    return QRangeModel::dropMimeData(data, action, row, column, parent);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QMimeData *QRangeModel::mimeData(const QModelIndexList &indexes)
  //      const
  QMimeData *mimeData(const QModelIndexList &indexes) const override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQRangeModelCall14 cuteCall = reinterpret_cast<CuteQRangeModelCall14>(taken[14]);
      void * cuteGiven = cuteCall(this, &indexes, &cuteHandled);
      if (cuteHandled) return static_cast<QMimeData *>(cuteGiven);
    }
    return QRangeModel::mimeData(indexes);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QStringList QRangeModel::mimeTypes() const
  QStringList mimeTypes() const override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQRangeModelCall15 cuteCall = reinterpret_cast<CuteQRangeModelCall15>(taken[15]);
      const QList<QString> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QRangeModel::mimeTypes();
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QModelIndexList QRangeModel::match(const QModelIndex &start, int
  //      role, const QVariant &value, int hits, Qt::MatchFlags flags)
  //      const
  QModelIndexList match(
      const QModelIndex &start,
      int role,
      const QVariant &value,
      int hits,
      Qt::MatchFlags flags) const override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQRangeModelCall16 cuteCall = reinterpret_cast<CuteQRangeModelCall16>(taken[16]);
      const QList<QModelIndex> * cuteGiven = cuteCall(this, &start, role, &value, hits, static_cast<int>(flags.toInt()), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    //  From an index of nothing Qt reads the row before the first, as a
    //  QComboBox asks an empty model; its other models find nothing. By hand
    //  on 2026-12-23 (the ledger's P247), and in the two rituals.
    if (!start.isValid()) return {};
    return QRangeModel::match(start, role, value, hits, flags);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  void QRangeModel::multiData(const QModelIndex &index,
  //      QModelRoleDataSpan roleDataSpan) const
  void multiData(
      const QModelIndex &index,
      QModelRoleDataSpan roleDataSpan) const override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQRangeModelCall17 cuteCall = reinterpret_cast<CuteQRangeModelCall17>(taken[17]);
      cuteCall(this, &index, &roleDataSpan, &cuteHandled);
      if (cuteHandled) return;
    }
    QRangeModel::multiData(index, roleDataSpan);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  void QRangeModel::sort(int column, Qt::SortOrder order)
  void sort(int column, Qt::SortOrder order) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQRangeModelCall18 cuteCall = reinterpret_cast<CuteQRangeModelCall18>(taken[18]);
      cuteCall(this, column, static_cast<int>(order), &cuteHandled);
      if (cuteHandled) return;
    }
    QRangeModel::sort(column, order);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QSize QRangeModel::span(const QModelIndex &index) const
  QSize span(const QModelIndex &index) const override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQRangeModelCall19 cuteCall = reinterpret_cast<CuteQRangeModelCall19>(taken[19]);
      const QSize * cuteGiven = cuteCall(this, &index, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QRangeModel::span(index);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  Qt::DropActions QRangeModel::supportedDragActions() const
  Qt::DropActions supportedDragActions() const override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQRangeModelCall20 cuteCall = reinterpret_cast<CuteQRangeModelCall20>(taken[20]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return QFlags<Qt::DropAction>::fromInt(cuteGiven);
    }
    return QRangeModel::supportedDragActions();
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  Qt::DropActions QRangeModel::supportedDropActions() const
  Qt::DropActions supportedDropActions() const override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQRangeModelCall21 cuteCall = reinterpret_cast<CuteQRangeModelCall21>(taken[21]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return QFlags<Qt::DropAction>::fromInt(cuteGiven);
    }
    return QRangeModel::supportedDropActions();
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  void QRangeModel::resetInternalData()
  void resetInternalData() override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQRangeModelCall22 cuteCall = reinterpret_cast<CuteQRangeModelCall22>(taken[22]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QRangeModel::resetInternalData();
  }
#endif  // QT_CONFIG(itemmodel)

#if !defined(QT_NO_QOBJECT)
  //  bool QRangeModel::event(QEvent *a0)
  bool event(QEvent *a0) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQRangeModelCall23 cuteCall = reinterpret_cast<CuteQRangeModelCall23>(taken[23]);
      bool cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QRangeModel::event(a0);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QRangeModel::eventFilter(QObject *a0, QEvent *a1)
  bool eventFilter(QObject *a0, QEvent *a1) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQRangeModelCall24 cuteCall = reinterpret_cast<CuteQRangeModelCall24>(taken[24]);
      bool cuteGiven = cuteCall(this, a0, a1, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QRangeModel::eventFilter(a0, a1);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if QT_CONFIG(itemmodel)
  //  bool QAbstractItemModel::submit()
  bool submit() override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQRangeModelCall25 cuteCall = reinterpret_cast<CuteQRangeModelCall25>(taken[25]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::submit();
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  void QAbstractItemModel::revert()
  void revert() override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQRangeModelCall26 cuteCall = reinterpret_cast<CuteQRangeModelCall26>(taken[26]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemModel::revert();
  }
#endif  // QT_CONFIG(itemmodel)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQRangeModelCall27 cuteCall = reinterpret_cast<CuteQRangeModelCall27>(taken[27]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQRangeModelCall28 cuteCall = reinterpret_cast<CuteQRangeModelCall28>(taken[28]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQRangeModelCall29 cuteCall = reinterpret_cast<CuteQRangeModelCall29>(taken[29]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQRangeModelCall30 cuteCall = reinterpret_cast<CuteQRangeModelCall30>(taken[30]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQRangeModelCall31 cuteCall = reinterpret_cast<CuteQRangeModelCall31>(taken[31]);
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
    return cuteClassMeta ? cuteClassMeta : QRangeModel::metaObject();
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
    return QRangeModel::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QRangeModel::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK11QRangeModel10metaObjectEv(
    const QRangeModel *self) {
  return self->metaObject();
}

//  void *QRangeModel::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN11QRangeModel11qt_metacastEPKc(
    QRangeModel *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QRangeModel::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN11QRangeModel11qt_metacallEN11QMetaObject4CallEiPPv(
    QRangeModel *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QRangeModel::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN11QRangeModel2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QRangeModel::tr(s, c, n));
}

//  QRangeModel::~QRangeModel()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QRangeModelD1Ev(QRangeModel *self) {
  delete self;
}

//  QModelIndex QRangeModel::index(int row, int column, const QModelIndex
//      &parent) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZNK11QRangeModel5indexEiiRK11QModelIndex(
    const QRangeModel *self,
    int row,
    int column,
    const QModelIndex *parent) {
  return new QModelIndex(self->index(row, column, *parent));
}

//  QModelIndex QRangeModel::parent(const QModelIndex &child) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZNK11QRangeModel6parentERK11QModelIndex(
    const QRangeModel *self,
    const QModelIndex *child) {
  return new QModelIndex(self->parent(*child));
}

//  QModelIndex QRangeModel::sibling(int row, int column, const QModelIndex
//      &index) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZNK11QRangeModel7siblingEiiRK11QModelIndex(
    const QRangeModel *self,
    int row,
    int column,
    const QModelIndex *index) {
  return new QModelIndex(self->sibling(row, column, *index));
}

//  int QRangeModel::rowCount(const QModelIndex &parent) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QRangeModel8rowCountERK11QModelIndex(
    const QRangeModel *self,
    const QModelIndex *parent) {
  return self->rowCount(*parent);
}

//  int QRangeModel::columnCount(const QModelIndex &parent) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QRangeModel11columnCountERK11QModelIndex(
    const QRangeModel *self,
    const QModelIndex *parent) {
  return self->columnCount(*parent);
}

//  Qt::ItemFlags QRangeModel::flags(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QRangeModel5flagsERK11QModelIndex(
    const QRangeModel *self,
    const QModelIndex *index) {
  return static_cast<int>(self->flags(*index).toInt());
}

//  QVariant QRangeModel::headerData(int section, Qt::Orientation
//      orientation, int role) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK11QRangeModel10headerDataEiN2Qt11OrientationEi(
    const QRangeModel *self,
    int section,
    Qt::Orientation orientation,
    int role) {
  return new QVariant(self->headerData(section, orientation, role));
}

//  bool QRangeModel::setHeaderData(int section, Qt::Orientation orientation,
//      const QVariant &data, int role)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QRangeModel13setHeaderDataEiN2Qt11OrientationERK8QVarianti(
    QRangeModel *self,
    int section,
    Qt::Orientation orientation,
    const QVariant *data,
    int role) {
  return self->setHeaderData(section, orientation, *data, role);
}

//  QVariant QRangeModel::data(const QModelIndex &index, int role) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK11QRangeModel4dataERK11QModelIndexi(
    const QRangeModel *self,
    const QModelIndex *index,
    int role) {
  return new QVariant(self->data(*index, role));
}

//  bool QRangeModel::setData(const QModelIndex &index, const QVariant &data,
//      int role)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QRangeModel7setDataERK11QModelIndexRK8QVarianti(
    QRangeModel *self,
    const QModelIndex *index,
    const QVariant *data,
    int role) {
  return self->setData(*index, *data, role);
}

//  QMap<int, QVariant> QRangeModel::itemData(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
QMap<int, QVariant> *ritual_ZNK11QRangeModel8itemDataERK11QModelIndex(
    const QRangeModel *self,
    const QModelIndex *index) {
  return new QMap<int, QVariant>(self->itemData(*index));
}

//  bool QRangeModel::setItemData(const QModelIndex &index, const QMap<int,
//      QVariant> &data)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QRangeModel11setItemDataERK11QModelIndexRK4QMapIi8QVariantE(
    QRangeModel *self,
    const QModelIndex *index,
    const QMap<int, QVariant> *data) {
  return self->setItemData(*index, *data);
}

//  bool QRangeModel::clearItemData(const QModelIndex &index)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QRangeModel13clearItemDataERK11QModelIndex(
    QRangeModel *self,
    const QModelIndex *index) {
  return self->clearItemData(*index);
}

//  bool QRangeModel::insertColumns(int column, int count, const QModelIndex
//      &parent)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QRangeModel13insertColumnsEiiRK11QModelIndex(
    QRangeModel *self,
    int column,
    int count,
    const QModelIndex *parent) {
  if (count < 1 || column < 0 || column > self->columnCount(*parent))
    return false;
  return self->insertColumns(column, count, *parent);
}

//  bool QRangeModel::removeColumns(int column, int count, const QModelIndex
//      &parent)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QRangeModel13removeColumnsEiiRK11QModelIndex(
    QRangeModel *self,
    int column,
    int count,
    const QModelIndex *parent) {
  if (count < 1) return false;
  return self->removeColumns(column, count, *parent);
}

//  bool QRangeModel::moveColumns(const QModelIndex &sourceParent, int
//      sourceColumn, int count, const QModelIndex &destParent, int
//      destColumn)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QRangeModel11moveColumnsERK11QModelIndexiiS2_i(
    QRangeModel *self,
    const QModelIndex *sourceParent,
    int sourceColumn,
    int count,
    const QModelIndex *destParent,
    int destColumn) {
  const int most = self->columnCount(*sourceParent);
  if (count < 1 || sourceColumn < 0 || count > most - sourceColumn ||
      destColumn < 0 || destColumn > most) return false;
  return self->moveColumns(
      *sourceParent,
      sourceColumn,
      count,
      *destParent,
      destColumn);
}

//  bool QRangeModel::insertRows(int row, int count, const QModelIndex
//      &parent)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QRangeModel10insertRowsEiiRK11QModelIndex(
    QRangeModel *self,
    int row,
    int count,
    const QModelIndex *parent) {
  if (count < 1 || row < 0 || row > self->rowCount(*parent)) return false;
  return self->insertRows(row, count, *parent);
}

//  bool QRangeModel::removeRows(int row, int count, const QModelIndex
//      &parent)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QRangeModel10removeRowsEiiRK11QModelIndex(
    QRangeModel *self,
    int row,
    int count,
    const QModelIndex *parent) {
  if (count < 1) return false;
  return self->removeRows(row, count, *parent);
}

//  bool QRangeModel::moveRows(const QModelIndex &sourceParent, int
//      sourceRow, int count, const QModelIndex &destParent, int destRow)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QRangeModel8moveRowsERK11QModelIndexiiS2_i(
    QRangeModel *self,
    const QModelIndex *sourceParent,
    int sourceRow,
    int count,
    const QModelIndex *destParent,
    int destRow) {
  return self->moveRows(
      *sourceParent,
      sourceRow,
      count,
      *destParent,
      destRow);
}

//  QHash<int, QByteArray> QRangeModel::roleNames() const
extern "C" Q_DECL_EXPORT
QHash<int, QByteArray> *ritual_ZNK11QRangeModel9roleNamesEv(
    const QRangeModel *self) {
  return new QHash<int, QByteArray>(self->roleNames());
}

//  void QRangeModel::setRoleNames(const QHash<int, QByteArray> &names)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QRangeModel12setRoleNamesERK5QHashIi10QByteArrayE(
    QRangeModel *self,
    const QHash<int, QByteArray> *names) {
  self->setRoleNames(*names);
}

//  void QRangeModel::resetRoleNames()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QRangeModel14resetRoleNamesEv(QRangeModel *self) {
  self->resetRoleNames();
}

//  bool QRangeModel::canFetchMore(const QModelIndex &parent) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QRangeModel12canFetchMoreERK11QModelIndex(
    const QRangeModel *self,
    const QModelIndex *parent) {
  return self->canFetchMore(*parent);
}

//  void QRangeModel::fetchMore(const QModelIndex &parent)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QRangeModel9fetchMoreERK11QModelIndex(
    QRangeModel *self,
    const QModelIndex *parent) {
  self->fetchMore(*parent);
}

//  bool QRangeModel::hasChildren(const QModelIndex &parent) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QRangeModel11hasChildrenERK11QModelIndex(
    const QRangeModel *self,
    const QModelIndex *parent) {
  return self->hasChildren(*parent);
}

//  QModelIndex QRangeModel::buddy(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZNK11QRangeModel5buddyERK11QModelIndex(
    const QRangeModel *self,
    const QModelIndex *index) {
  return new QModelIndex(self->buddy(*index));
}

//  bool QRangeModel::canDropMimeData(const QMimeData *data, Qt::DropAction
//      action, int row, int column, const QModelIndex &parent) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QRangeModel15canDropMimeDataEPK9QMimeDataN2Qt10DropActionEiiRK11QModelIndex(
    const QRangeModel *self,
    const QMimeData *data,
    Qt::DropAction action,
    int row,
    int column,
    const QModelIndex *parent) {
  return self->canDropMimeData(data, action, row, column, *parent);
}

//  bool QRangeModel::dropMimeData(const QMimeData *data, Qt::DropAction
//      action, int row, int column, const QModelIndex &parent)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QRangeModel12dropMimeDataEPK9QMimeDataN2Qt10DropActionEiiRK11QModelIndex(
    QRangeModel *self,
    const QMimeData *data,
    Qt::DropAction action,
    int row,
    int column,
    const QModelIndex *parent) {
  return self->dropMimeData(data, action, row, column, *parent);
}

//  QMimeData *QRangeModel::mimeData(const QModelIndexList &indexes) const
extern "C" Q_DECL_EXPORT
QMimeData *ritual_ZNK11QRangeModel8mimeDataERK5QListI11QModelIndexE(
    const QRangeModel *self,
    const QList<QModelIndex> *indexes) {
  return self->mimeData(*indexes);
}

//  QStringList QRangeModel::mimeTypes() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK11QRangeModel9mimeTypesEv(
    const QRangeModel *self) {
  return new QList<QString>(self->mimeTypes());
}

//  QModelIndexList QRangeModel::match(const QModelIndex &start, int role,
//      const QVariant &value, int hits, Qt::MatchFlags flags) const
extern "C" Q_DECL_EXPORT
QList<QModelIndex> *ritual_ZNK11QRangeModel5matchERK11QModelIndexiRK8QVarianti6QFlagsIN2Qt9MatchFlagEE(
    const QRangeModel *self,
    const QModelIndex *start,
    int role,
    const QVariant *value,
    int hits,
    int flags) {
  if (!start->isValid()) return new QList<QModelIndex>();
  return new QList<QModelIndex>(
      self->match(
          *start,
          role,
          *value,
          hits,
          QFlags<Qt::MatchFlag>::fromInt(flags)));
}

//  void QRangeModel::multiData(const QModelIndex &index, QModelRoleDataSpan
//      roleDataSpan) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK11QRangeModel9multiDataERK11QModelIndex18QModelRoleDataSpan(
    const QRangeModel *self,
    const QModelIndex *index,
    const QModelRoleDataSpan *roleDataSpan) {
  self->multiData(*index, *roleDataSpan);
}

//  void QRangeModel::sort(int column, Qt::SortOrder order)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QRangeModel4sortEiN2Qt9SortOrderE(
    QRangeModel *self,
    int column,
    Qt::SortOrder order) {
  self->sort(column, order);
}

//  QCollator QRangeModel::sortCollator() const
extern "C" Q_DECL_EXPORT
QCollator *ritual_ZNK11QRangeModel12sortCollatorEv(const QRangeModel *self) {
  return new QCollator(self->sortCollator());
}

//  void QRangeModel::setSortCollator(const QCollator &collator)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QRangeModel15setSortCollatorERK9QCollator(
    QRangeModel *self,
    const QCollator *collator) {
  self->setSortCollator(*collator);
}

//  void QRangeModel::resetSortCollator()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QRangeModel17resetSortCollatorEv(QRangeModel *self) {
  self->resetSortCollator();
}

//  int QRangeModel::sortRole() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QRangeModel8sortRoleEv(const QRangeModel *self) {
  return self->sortRole();
}

//  void QRangeModel::setSortRole(int role)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QRangeModel11setSortRoleEi(QRangeModel *self, int role) {
  self->setSortRole(role);
}

//  void QRangeModel::resetSortRole()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QRangeModel13resetSortRoleEv(QRangeModel *self) {
  self->resetSortRole();
}

//  QSize QRangeModel::span(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK11QRangeModel4spanERK11QModelIndex(
    const QRangeModel *self,
    const QModelIndex *index) {
  return new QSize(self->span(*index));
}

//  Qt::DropActions QRangeModel::supportedDragActions() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QRangeModel20supportedDragActionsEv(
    const QRangeModel *self) {
  return static_cast<int>(self->supportedDragActions().toInt());
}

//  void QRangeModel::setSupportedDragActions(Qt::DropActions actions)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QRangeModel23setSupportedDragActionsE6QFlagsIN2Qt10DropActionEE(
    QRangeModel *self,
    int actions) {
  self->setSupportedDragActions(QFlags<Qt::DropAction>::fromInt(actions));
}

//  void QRangeModel::resetSupportedDragActions()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QRangeModel25resetSupportedDragActionsEv(QRangeModel *self) {
  self->resetSupportedDragActions();
}

//  Qt::DropActions QRangeModel::supportedDropActions() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QRangeModel20supportedDropActionsEv(
    const QRangeModel *self) {
  return static_cast<int>(self->supportedDropActions().toInt());
}

//  void QRangeModel::setSupportedDropActions(Qt::DropActions actions)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QRangeModel23setSupportedDropActionsE6QFlagsIN2Qt10DropActionEE(
    QRangeModel *self,
    int actions) {
  self->setSupportedDropActions(QFlags<Qt::DropAction>::fromInt(actions));
}

//  void QRangeModel::resetSupportedDropActions()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QRangeModel25resetSupportedDropActionsEv(QRangeModel *self) {
  self->resetSupportedDropActions();
}

//  AutoConnectPolicy QRangeModel::autoConnectPolicy() const
extern "C" Q_DECL_EXPORT
QRangeModel::AutoConnectPolicy ritual_ZNK11QRangeModel17autoConnectPolicyEv(
    const QRangeModel *self) {
  return self->autoConnectPolicy();
}

//  void QRangeModel::setAutoConnectPolicy(AutoConnectPolicy policy)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QRangeModel20setAutoConnectPolicyENS_17AutoConnectPolicyE(
    QRangeModel *self,
    QRangeModel::AutoConnectPolicy policy) {
  self->setAutoConnectPolicy(policy);
}

//  void QRangeModel::roleNamesChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QRangeModel16roleNamesChangedEv(QRangeModel *self) {
  self->roleNamesChanged();
}

//  void QRangeModel::autoConnectPolicyChanged(AutoConnectPolicy policy)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QRangeModel24autoConnectPolicyChangedENS_17AutoConnectPolicyE(
    QRangeModel *self,
    QRangeModel::AutoConnectPolicy policy) {
  self->autoConnectPolicyChanged(policy);
}

//  void QRangeModel::sortRoleChanged(int role)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QRangeModel15sortRoleChangedEi(QRangeModel *self, int role) {
  self->sortRoleChanged(role);
}

//  void QRangeModel::sortCollatorChanged(const QCollator &collator)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QRangeModel19sortCollatorChangedERK9QCollator(
    QRangeModel *self,
    const QCollator *collator) {
  self->sortCollatorChanged(*collator);
}

//  void QRangeModel::supportedDragActionsChanged(Qt::DropActions actions)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QRangeModel27supportedDragActionsChangedE6QFlagsIN2Qt10DropActionEE(
    QRangeModel *self,
    int actions) {
  self->supportedDragActionsChanged(
      QFlags<Qt::DropAction>::fromInt(actions));
}

//  void QRangeModel::supportedDropActionsChanged(Qt::DropActions actions)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QRangeModel27supportedDropActionsChangedE6QFlagsIN2Qt10DropActionEE(
    QRangeModel *self,
    int actions) {
  self->supportedDropActionsChanged(
      QFlags<Qt::DropAction>::fromInt(actions));
}

//  void QRangeModel::resetInternalData()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QRangeModel17resetInternalDataEv(QRangeModel *self) {
  self->resetInternalData();
}

//  bool QRangeModel::event(QEvent *a0)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QRangeModel5eventEP6QEvent(QRangeModel *self, QEvent *a0) {
  return self->event(a0);
}

//  bool QRangeModel::eventFilter(QObject *a0, QEvent *a1)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QRangeModel11eventFilterEP7QObjectP6QEvent(
    QRangeModel *self,
    QObject *a0,
    QEvent *a1) {
  return self->eventFilter(a0, a1);
}

//  a Python function taken by a CuteQRangeModel, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QRangeModel(
    QRangeModel *self,
    const char *key,
    void *call) {
  return static_cast<CuteQRangeModel *>(self)->take(key, call);
}

//  the method list moc wrote for QRangeModel, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QRangeModel() {
  return &QRangeModel::staticMetaObject;
}

//  Qt::ItemFlags QRangeModel::flags(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK11QRangeModel5flagsERK11QModelIndex(
    const QRangeModel *self,
    const QModelIndex *index) {
  return static_cast<int>(self->QRangeModel::flags(*index).toInt());
}

//  QVariant QRangeModel::headerData(int section, Qt::Orientation
//      orientation, int role) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZNK11QRangeModel10headerDataEiN2Qt11OrientationEi(
    const QRangeModel *self,
    int section,
    Qt::Orientation orientation,
    int role) {
  return new QVariant(
      self->QRangeModel::headerData(
          section,
          orientation,
          role));
}

//  bool QRangeModel::setHeaderData(int section, Qt::Orientation orientation,
//      const QVariant &data, int role)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN11QRangeModel13setHeaderDataEiN2Qt11OrientationERK8QVarianti(
    QRangeModel *self,
    int section,
    Qt::Orientation orientation,
    const QVariant *data,
    int role) {
  return self->QRangeModel::setHeaderData(section, orientation, *data, role);
}

//  QVariant QRangeModel::data(const QModelIndex &index, int role) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZNK11QRangeModel4dataERK11QModelIndexi(
    const QRangeModel *self,
    const QModelIndex *index,
    int role) {
  return new QVariant(self->QRangeModel::data(*index, role));
}

//  bool QRangeModel::setData(const QModelIndex &index, const QVariant &data,
//      int role)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN11QRangeModel7setDataERK11QModelIndexRK8QVarianti(
    QRangeModel *self,
    const QModelIndex *index,
    const QVariant *data,
    int role) {
  return self->QRangeModel::setData(*index, *data, role);
}

//  QMap<int, QVariant> QRangeModel::itemData(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
QMap<int, QVariant> *ritual_own_ZNK11QRangeModel8itemDataERK11QModelIndex(
    const QRangeModel *self,
    const QModelIndex *index) {
  return new QMap<int, QVariant>(self->QRangeModel::itemData(*index));
}

//  bool QRangeModel::setItemData(const QModelIndex &index, const QMap<int,
//      QVariant> &data)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN11QRangeModel11setItemDataERK11QModelIndexRK4QMapIi8QVariantE(
    QRangeModel *self,
    const QModelIndex *index,
    const QMap<int, QVariant> *data) {
  return self->QRangeModel::setItemData(*index, *data);
}

//  bool QRangeModel::clearItemData(const QModelIndex &index)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN11QRangeModel13clearItemDataERK11QModelIndex(
    QRangeModel *self,
    const QModelIndex *index) {
  return self->QRangeModel::clearItemData(*index);
}

//  QHash<int, QByteArray> QRangeModel::roleNames() const
extern "C" Q_DECL_EXPORT
QHash<int, QByteArray> *ritual_own_ZNK11QRangeModel9roleNamesEv(
    const QRangeModel *self) {
  return new QHash<int, QByteArray>(self->QRangeModel::roleNames());
}

//  bool QRangeModel::canFetchMore(const QModelIndex &parent) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK11QRangeModel12canFetchMoreERK11QModelIndex(
    const QRangeModel *self,
    const QModelIndex *parent) {
  return self->QRangeModel::canFetchMore(*parent);
}

//  void QRangeModel::fetchMore(const QModelIndex &parent)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN11QRangeModel9fetchMoreERK11QModelIndex(
    QRangeModel *self,
    const QModelIndex *parent) {
  self->QRangeModel::fetchMore(*parent);
}

//  QModelIndex QRangeModel::buddy(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_own_ZNK11QRangeModel5buddyERK11QModelIndex(
    const QRangeModel *self,
    const QModelIndex *index) {
  return new QModelIndex(self->QRangeModel::buddy(*index));
}

//  bool QRangeModel::canDropMimeData(const QMimeData *data, Qt::DropAction
//      action, int row, int column, const QModelIndex &parent) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK11QRangeModel15canDropMimeDataEPK9QMimeDataN2Qt10DropActionEiiRK11QModelIndex(
    const QRangeModel *self,
    const QMimeData *data,
    Qt::DropAction action,
    int row,
    int column,
    const QModelIndex *parent) {
  return self->QRangeModel::canDropMimeData(
      data,
      action,
      row,
      column,
      *parent);
}

//  bool QRangeModel::dropMimeData(const QMimeData *data, Qt::DropAction
//      action, int row, int column, const QModelIndex &parent)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN11QRangeModel12dropMimeDataEPK9QMimeDataN2Qt10DropActionEiiRK11QModelIndex(
    QRangeModel *self,
    const QMimeData *data,
    Qt::DropAction action,
    int row,
    int column,
    const QModelIndex *parent) {
  if (!cuteHasPlace(self, row, column, *parent)) return false;
  return self->QRangeModel::dropMimeData(data, action, row, column, *parent);
}

//  QMimeData *QRangeModel::mimeData(const QModelIndexList &indexes) const
extern "C" Q_DECL_EXPORT
QMimeData *ritual_own_ZNK11QRangeModel8mimeDataERK5QListI11QModelIndexE(
    const QRangeModel *self,
    const QList<QModelIndex> *indexes) {
  return self->QRangeModel::mimeData(*indexes);
}

//  QStringList QRangeModel::mimeTypes() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_own_ZNK11QRangeModel9mimeTypesEv(
    const QRangeModel *self) {
  return new QList<QString>(self->QRangeModel::mimeTypes());
}

//  QModelIndexList QRangeModel::match(const QModelIndex &start, int role,
//      const QVariant &value, int hits, Qt::MatchFlags flags) const
extern "C" Q_DECL_EXPORT
QList<QModelIndex> *ritual_own_ZNK11QRangeModel5matchERK11QModelIndexiRK8QVarianti6QFlagsIN2Qt9MatchFlagEE(
    const QRangeModel *self,
    const QModelIndex *start,
    int role,
    const QVariant *value,
    int hits,
    int flags) {
  if (!start->isValid()) return new QList<QModelIndex>();
  return new QList<QModelIndex>(
      self->QRangeModel::match(
          *start,
          role,
          *value,
          hits,
          QFlags<Qt::MatchFlag>::fromInt(flags)));
}

//  void QRangeModel::multiData(const QModelIndex &index, QModelRoleDataSpan
//      roleDataSpan) const
extern "C" Q_DECL_EXPORT
void ritual_own_ZNK11QRangeModel9multiDataERK11QModelIndex18QModelRoleDataSpan(
    const QRangeModel *self,
    const QModelIndex *index,
    const QModelRoleDataSpan *roleDataSpan) {
  self->QRangeModel::multiData(*index, *roleDataSpan);
}

//  void QRangeModel::sort(int column, Qt::SortOrder order)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN11QRangeModel4sortEiN2Qt9SortOrderE(
    QRangeModel *self,
    int column,
    Qt::SortOrder order) {
  self->QRangeModel::sort(column, order);
}

//  QSize QRangeModel::span(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
QSize *ritual_own_ZNK11QRangeModel4spanERK11QModelIndex(
    const QRangeModel *self,
    const QModelIndex *index) {
  return new QSize(self->QRangeModel::span(*index));
}

//  Qt::DropActions QRangeModel::supportedDragActions() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK11QRangeModel20supportedDragActionsEv(
    const QRangeModel *self) {
  return static_cast<int>(self->QRangeModel::supportedDragActions().toInt());
}

//  Qt::DropActions QRangeModel::supportedDropActions() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK11QRangeModel20supportedDropActionsEv(
    const QRangeModel *self) {
  return static_cast<int>(self->QRangeModel::supportedDropActions().toInt());
}

//  void QRangeModel::resetInternalData()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN11QRangeModel17resetInternalDataEv(QRangeModel *self) {
  static_cast<OwnQRangeModel *>(self)->OwnQRangeModel::resetInternalData();
}

//  bool QRangeModel::event(QEvent *a0)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN11QRangeModel5eventEP6QEvent(
    QRangeModel *self,
    QEvent *a0) {
  return static_cast<OwnQRangeModel *>(self)->OwnQRangeModel::event(a0);
}

//  bool QRangeModel::eventFilter(QObject *a0, QEvent *a1)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN11QRangeModel11eventFilterEP7QObjectP6QEvent(
    QRangeModel *self,
    QObject *a0,
    QEvent *a1) {
  return static_cast<OwnQRangeModel *>(self)->OwnQRangeModel::eventFilter(
      a0,
      a1);
}

//  Added by hand on 2026-12-14, for the constructor of QRangeModel. Qt's
//  'template <typename Range> explicit QRangeModel(Range &&range, QObject
//  *parent)' is a function template over the type of the range, so there
//  is one ritual for each specialization of QList the cute QRangeModel
//  takes, named as the rituals of that list are ('ritual_list_make_<name>').
//  Each hands Qt a copy of the list, as C++ given a value does: the model
//  owns its range, and the list of Python stays Python's own.

//  QRangeModel::QRangeModel<QList<QString>>(QList<QString> &&range,
//      QObject *parent)
extern "C" Q_DECL_EXPORT
QRangeModel *ritual_cute_range_model_of_QString(
    const QList<QString> *range,
    QObject *parent) {
  return new CuteQRangeModel(QList<QString>(*range), parent);
}

//  QRangeModel::QRangeModel<QList<int>>(QList<int> &&range,
//      QObject *parent)
extern "C" Q_DECL_EXPORT
QRangeModel *ritual_cute_range_model_of_int(
    const QList<int> *range,
    QObject *parent) {
  return new CuteQRangeModel(QList<int>(*range), parent);
}

//  QRangeModel::QRangeModel<QList<qreal>>(QList<qreal> &&range,
//      QObject *parent)
extern "C" Q_DECL_EXPORT
QRangeModel *ritual_cute_range_model_of_qreal(
    const QList<qreal> *range,
    QObject *parent) {
  return new CuteQRangeModel(QList<qreal>(*range), parent);
}

//  QRangeModel::QRangeModel<QList<float>>(QList<float> &&range,
//      QObject *parent)
extern "C" Q_DECL_EXPORT
QRangeModel *ritual_cute_range_model_of_float(
    const QList<float> *range,
    QObject *parent) {
  return new CuteQRangeModel(QList<float>(*range), parent);
}

//  QRangeModel::QRangeModel<QList<quint32>>(QList<quint32> &&range,
//      QObject *parent)
extern "C" Q_DECL_EXPORT
QRangeModel *ritual_cute_range_model_of_quint32(
    const QList<quint32> *range,
    QObject *parent) {
  return new CuteQRangeModel(QList<quint32>(*range), parent);
}

//  QRangeModel::QRangeModel<QList<qint64>>(QList<qint64> &&range,
//      QObject *parent)
extern "C" Q_DECL_EXPORT
QRangeModel *ritual_cute_range_model_of_qint64(
    const QList<qint64> *range,
    QObject *parent) {
  return new CuteQRangeModel(QList<qint64>(*range), parent);
}

//  QRangeModel::QRangeModel<QList<quint64>>(QList<quint64> &&range,
//      QObject *parent)
extern "C" Q_DECL_EXPORT
QRangeModel *ritual_cute_range_model_of_quint64(
    const QList<quint64> *range,
    QObject *parent) {
  return new CuteQRangeModel(QList<quint64>(*range), parent);
}

//  QRangeModel::QRangeModel<QList<qsizetype>>(QList<qsizetype> &&range,
//      QObject *parent)
extern "C" Q_DECL_EXPORT
QRangeModel *ritual_cute_range_model_of_qsizetype(
    const QList<qsizetype> *range,
    QObject *parent) {
  return new CuteQRangeModel(QList<qsizetype>(*range), parent);
}

//  QRangeModel::QRangeModel<QList<qint16>>(QList<qint16> &&range,
//      QObject *parent)
extern "C" Q_DECL_EXPORT
QRangeModel *ritual_cute_range_model_of_qint16(
    const QList<qint16> *range,
    QObject *parent) {
  return new CuteQRangeModel(QList<qint16>(*range), parent);
}

//  QRangeModel::QRangeModel<QList<quint16>>(QList<quint16> &&range,
//      QObject *parent)
extern "C" Q_DECL_EXPORT
QRangeModel *ritual_cute_range_model_of_quint16(
    const QList<quint16> *range,
    QObject *parent) {
  return new CuteQRangeModel(QList<quint16>(*range), parent);
}

//  QRangeModel::QRangeModel<QList<quint8>>(QList<quint8> &&range,
//      QObject *parent)
extern "C" Q_DECL_EXPORT
QRangeModel *ritual_cute_range_model_of_quint8(
    const QList<quint8> *range,
    QObject *parent) {
  return new CuteQRangeModel(QList<quint8>(*range), parent);
}

//  QRangeModel::QRangeModel<QList<qint8>>(QList<qint8> &&range,
//      QObject *parent)
extern "C" Q_DECL_EXPORT
QRangeModel *ritual_cute_range_model_of_qint8(
    const QList<qint8> *range,
    QObject *parent) {
  return new CuteQRangeModel(QList<qint8>(*range), parent);
}

//  QRangeModel::QRangeModel<QList<bool>>(QList<bool> &&range,
//      QObject *parent)
extern "C" Q_DECL_EXPORT
QRangeModel *ritual_cute_range_model_of_bool(
    const QList<bool> *range,
    QObject *parent) {
  return new CuteQRangeModel(QList<bool>(*range), parent);
}

//  QRangeModel::QRangeModel<QList<QVariant>>(QList<QVariant> &&range,
//      QObject *parent)
extern "C" Q_DECL_EXPORT
QRangeModel *ritual_cute_range_model_of_QVariant(
    const QList<QVariant> *range,
    QObject *parent) {
  return new CuteQRangeModel(QList<QVariant>(*range), parent);
}

//  QRangeModel::QRangeModel<QList<QList<QString>>>(
//      QList<QList<QString>> &&range, QObject *parent)
extern "C" Q_DECL_EXPORT
QRangeModel *ritual_cute_range_model_of_QList_QString(
    const QList<QList<QString>> *range,
    QObject *parent) {
  return new CuteQRangeModel(QList<QList<QString>>(*range), parent);
}

//  QRangeModel::QRangeModel<QList<QList<QVariant>>>(
//      QList<QList<QVariant>> &&range, QObject *parent)
extern "C" Q_DECL_EXPORT
QRangeModel *ritual_cute_range_model_of_QList_QVariant(
    const QList<QList<QVariant>> *range,
    QObject *parent) {
  return new CuteQRangeModel(QList<QList<QVariant>>(*range), parent);
}

//  Written by hand on 2026-12-23 (the ledger's P247), for
//  QRangeModel._ownIndex: whether an index is one of this model, or of none.
//  Qt reads the range at its place without a look.
extern "C" Q_DECL_EXPORT
bool ritual_cute_range_has_index(
    const QRangeModel *self,
    const QModelIndex *index) {
  return !index->isValid() || index->model() == self;
}

#endif  // QT_CONFIG(rangemodel)
