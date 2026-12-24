//  Written by dev_tooling.RitualGenerator from the records of
//  QtSql/qsqlquerymodel.h, Qt 6.12.0. Changes made here are lost, save
//  'CuteQSqlQueryModel', 'CutePlacedQSqlQueryModel',
//  'ritual_cute_placed_size_QSqlQueryModel',
//  'ritual_cute_place_QSqlQueryModel', written by hand on 2026-12-24, and
//  kept by hand; see bin/dev_tooling/by_hand.txt.
#include <new>
#include <QtCore/qglobal.h>
#include <QtSql/qtsqlglobal.h>
#if QT_CONFIG(sqlmodel)
#if QT_CONFIG(sqlmodel)
#include <QtSql/qsqlquerymodel.h>
#include <QtCore/qstring.h>
#include <QtCore/qabstractitemmodel.h>
#include <QtSql/qsqlrecord.h>
#include <QtCore/qvariant.h>
#include <QtSql/qsqlquery.h>
#include <QtSql/qsqldatabase.h>
#include <QtCore/qnamespace.h>
#include <QtSql/qsqlerror.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qsize.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>
#include <cstring>

//  Only a class built on QSqlQueryModel may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQSqlQueryModel : QSqlQueryModel {
  using QSqlQueryModel::queryChange;
  using QSqlQueryModel::indexInQuery;
};

//  A QSqlQueryModel that Python can take functions over in. Every QSqlQueryModel
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(sqlmodel)
typedef int (*CuteQSqlQueryModelCall0)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(sqlmodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(sqlmodel)
typedef int (*CuteQSqlQueryModelCall1)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(sqlmodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(sqlmodel)
typedef const QVariant * (*CuteQSqlQueryModelCall2)(const void *, const QModelIndex *, int, int *);
#endif  // QT_CONFIG(sqlmodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(sqlmodel)
typedef const QVariant * (*CuteQSqlQueryModelCall3)(const void *, int, int, int, int *);
#endif  // QT_CONFIG(sqlmodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(sqlmodel)
typedef bool (*CuteQSqlQueryModelCall4)(const void *, int, int, const QVariant *, int, int *);
#endif  // QT_CONFIG(sqlmodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(sqlmodel)
typedef bool (*CuteQSqlQueryModelCall5)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(sqlmodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(sqlmodel)
typedef bool (*CuteQSqlQueryModelCall6)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(sqlmodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(sqlmodel)
typedef void (*CuteQSqlQueryModelCall7)(const void *, int *);
#endif  // QT_CONFIG(sqlmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(sqlmodel)
typedef void (*CuteQSqlQueryModelCall8)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(sqlmodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(sqlmodel)
typedef bool (*CuteQSqlQueryModelCall9)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(sqlmodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(sqlmodel)
typedef const QHash<int, QByteArray> * (*CuteQSqlQueryModelCall10)(const void *, int *);
#endif  // QT_CONFIG(sqlmodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(sqlmodel)
typedef void (*CuteQSqlQueryModelCall11)(const void *, int *);
#endif  // QT_CONFIG(sqlmodel)
#if QT_CONFIG(sqlmodel)
typedef const QModelIndex * (*CuteQSqlQueryModelCall12)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(sqlmodel)
#if QT_CONFIG(itemmodel)
typedef const QModelIndex * (*CuteQSqlQueryModelCall13)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QModelIndex * (*CuteQSqlQueryModelCall14)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQSqlQueryModelCall15)(const void *, const QMimeData *, int, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef int (*CuteQSqlQueryModelCall16)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQSqlQueryModelCall17)(const void *, const QModelIndex *, const QVariant *, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QMap<int, QVariant> * (*CuteQSqlQueryModelCall18)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQSqlQueryModelCall19)(const void *, const QModelIndex *, const QMap<int, QVariant> *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQSqlQueryModelCall20)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QList<QString> * (*CuteQSqlQueryModelCall21)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void * (*CuteQSqlQueryModelCall22)(const void *, const QList<QModelIndex> *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQSqlQueryModelCall23)(const void *, const QMimeData *, int, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef int (*CuteQSqlQueryModelCall24)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef int (*CuteQSqlQueryModelCall25)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQSqlQueryModelCall26)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQSqlQueryModelCall27)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQSqlQueryModelCall28)(const void *, const QModelIndex *, int, int, const QModelIndex *, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQSqlQueryModelCall29)(const void *, const QModelIndex *, int, int, const QModelIndex *, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQSqlQueryModelCall30)(const void *, int, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QModelIndex * (*CuteQSqlQueryModelCall31)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QList<QModelIndex> * (*CuteQSqlQueryModelCall32)(const void *, const QModelIndex *, int, const QVariant *, int, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QSize * (*CuteQSqlQueryModelCall33)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQSqlQueryModelCall34)(const void *, const QModelIndex *, const QModelRoleDataSpan *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQSqlQueryModelCall35)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQSqlQueryModelCall36)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQSqlQueryModelCall37)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQSqlQueryModelCall38)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQSqlQueryModelCall39)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSqlQueryModelCall40)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSqlQueryModelCall41)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSqlQueryModelCall42)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSqlQueryModelCall43)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSqlQueryModelCall44)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQSqlQueryModel : public QSqlQueryModel {
public:
  using QSqlQueryModel::QSqlQueryModel;
  void *taken[45] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(sqlmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel8rowCountERK11QModelIndex")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(sqlmodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(sqlmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel11columnCountERK11QModelIndex")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(sqlmodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(sqlmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel4dataERK11QModelIndexi")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(sqlmodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(sqlmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel10headerDataEiN2Qt11OrientationEi")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(sqlmodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(sqlmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel13setHeaderDataEiN2Qt11OrientationERK8QVarianti")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(sqlmodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(sqlmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel13insertColumnsEiiRK11QModelIndex")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(sqlmodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(sqlmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel13removeColumnsEiiRK11QModelIndex")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(sqlmodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(sqlmodel)
    if (!std::strcmp(key, "_ZN14QSqlQueryModel5clearEv")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(sqlmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(sqlmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel9fetchMoreERK11QModelIndex")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(sqlmodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(sqlmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel12canFetchMoreERK11QModelIndex")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(sqlmodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(sqlmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel9roleNamesEv")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(sqlmodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(sqlmodel)
    if (!std::strcmp(key, "_ZN14QSqlQueryModel11queryChangeEv")) {
      taken[11] = call;
      return true;
    }
#endif  // QT_CONFIG(sqlmodel)
#if QT_CONFIG(sqlmodel)
    if (!std::strcmp(key, "_ZNK14QSqlQueryModel12indexInQueryERK11QModelIndex")) {
      taken[12] = call;
      return true;
    }
#endif  // QT_CONFIG(sqlmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel5indexEiiRK11QModelIndex")) {
      taken[13] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel7siblingEiiRK11QModelIndex")) {
      taken[14] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel12dropMimeDataEPK9QMimeDataN2Qt10DropActionEiiRK11QModelIndex")) {
      taken[15] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel5flagsERK11QModelIndex")) {
      taken[16] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel7setDataERK11QModelIndexRK8QVarianti")) {
      taken[17] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel8itemDataERK11QModelIndex")) {
      taken[18] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel11setItemDataERK11QModelIndexRK4QMapIi8QVariantE")) {
      taken[19] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel13clearItemDataERK11QModelIndex")) {
      taken[20] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel9mimeTypesEv")) {
      taken[21] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel8mimeDataERK5QListI11QModelIndexE")) {
      taken[22] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel15canDropMimeDataEPK9QMimeDataN2Qt10DropActionEiiRK11QModelIndex")) {
      taken[23] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel20supportedDropActionsEv")) {
      taken[24] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel20supportedDragActionsEv")) {
      taken[25] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel10insertRowsEiiRK11QModelIndex")) {
      taken[26] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel10removeRowsEiiRK11QModelIndex")) {
      taken[27] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel8moveRowsERK11QModelIndexiiS2_i")) {
      taken[28] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel11moveColumnsERK11QModelIndexiiS2_i")) {
      taken[29] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel4sortEiN2Qt9SortOrderE")) {
      taken[30] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel5buddyERK11QModelIndex")) {
      taken[31] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel5matchERK11QModelIndexiRK8QVarianti6QFlagsIN2Qt9MatchFlagEE")) {
      taken[32] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel4spanERK11QModelIndex")) {
      taken[33] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel9multiDataERK11QModelIndex18QModelRoleDataSpan")) {
      taken[34] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel6submitEv")) {
      taken[35] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel6revertEv")) {
      taken[36] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel17resetInternalDataEv")) {
      taken[37] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[38] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[39] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[40] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[41] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[42] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[43] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[44] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(sqlmodel)
  //  int QSqlQueryModel::rowCount(const QModelIndex &parent) const
  int rowCount(const QModelIndex &parent) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQSqlQueryModelCall0 cuteCall = reinterpret_cast<CuteQSqlQueryModelCall0>(taken[0]);
      int cuteGiven = cuteCall(this, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSqlQueryModel::rowCount(parent);
  }
#endif  // QT_CONFIG(sqlmodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(sqlmodel)
  //  int QSqlQueryModel::columnCount(const QModelIndex &parent) const
  int columnCount(const QModelIndex &parent) const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQSqlQueryModelCall1 cuteCall = reinterpret_cast<CuteQSqlQueryModelCall1>(taken[1]);
      int cuteGiven = cuteCall(this, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSqlQueryModel::columnCount(parent);
  }
#endif  // QT_CONFIG(sqlmodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(sqlmodel)
  //  QVariant QSqlQueryModel::data(const QModelIndex &item, int role)
  //      const
  QVariant data(const QModelIndex &item, int role) const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQSqlQueryModelCall2 cuteCall = reinterpret_cast<CuteQSqlQueryModelCall2>(taken[2]);
      const QVariant * cuteGiven = cuteCall(this, &item, role, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QSqlQueryModel::data(item, role);
  }
#endif  // QT_CONFIG(sqlmodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(sqlmodel)
  //  QVariant QSqlQueryModel::headerData(int section, Qt::Orientation
  //      orientation, int role) const
  QVariant headerData(
      int section,
      Qt::Orientation orientation,
      int role) const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQSqlQueryModelCall3 cuteCall = reinterpret_cast<CuteQSqlQueryModelCall3>(taken[3]);
      const QVariant * cuteGiven = cuteCall(this, section, static_cast<int>(orientation), role, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QSqlQueryModel::headerData(section, orientation, role);
  }
#endif  // QT_CONFIG(sqlmodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(sqlmodel)
  //  bool QSqlQueryModel::setHeaderData(int section, Qt::Orientation
  //      orientation, const QVariant &value, int role)
  bool setHeaderData(
      int section,
      Qt::Orientation orientation,
      const QVariant &value,
      int role) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQSqlQueryModelCall4 cuteCall = reinterpret_cast<CuteQSqlQueryModelCall4>(taken[4]);
      bool cuteGiven = cuteCall(this, section, static_cast<int>(orientation), &value, role, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSqlQueryModel::setHeaderData(section, orientation, value, role);
  }
#endif  // QT_CONFIG(sqlmodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(sqlmodel)
  //  bool QSqlQueryModel::insertColumns(int column, int count, const
  //      QModelIndex &parent)
  bool insertColumns(
      int column,
      int count,
      const QModelIndex &parent) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQSqlQueryModelCall5 cuteCall = reinterpret_cast<CuteQSqlQueryModelCall5>(taken[5]);
      bool cuteGiven = cuteCall(this, column, count, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSqlQueryModel::insertColumns(column, count, parent);
  }
#endif  // QT_CONFIG(sqlmodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(sqlmodel)
  //  bool QSqlQueryModel::removeColumns(int column, int count, const
  //      QModelIndex &parent)
  bool removeColumns(
      int column,
      int count,
      const QModelIndex &parent) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQSqlQueryModelCall6 cuteCall = reinterpret_cast<CuteQSqlQueryModelCall6>(taken[6]);
      bool cuteGiven = cuteCall(this, column, count, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSqlQueryModel::removeColumns(column, count, parent);
  }
#endif  // QT_CONFIG(sqlmodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(sqlmodel)
  //  void QSqlQueryModel::clear()
  void clear() override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQSqlQueryModelCall7 cuteCall = reinterpret_cast<CuteQSqlQueryModelCall7>(taken[7]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QSqlQueryModel::clear();
  }
#endif  // QT_CONFIG(sqlmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(sqlmodel)
  //  void QSqlQueryModel::fetchMore(const QModelIndex &parent)
  void fetchMore(const QModelIndex &parent) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQSqlQueryModelCall8 cuteCall = reinterpret_cast<CuteQSqlQueryModelCall8>(taken[8]);
      cuteCall(this, &parent, &cuteHandled);
      if (cuteHandled) return;
    }
    QSqlQueryModel::fetchMore(parent);
  }
#endif  // QT_CONFIG(sqlmodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(sqlmodel)
  //  bool QSqlQueryModel::canFetchMore(const QModelIndex &parent) const
  bool canFetchMore(const QModelIndex &parent) const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQSqlQueryModelCall9 cuteCall = reinterpret_cast<CuteQSqlQueryModelCall9>(taken[9]);
      bool cuteGiven = cuteCall(this, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSqlQueryModel::canFetchMore(parent);
  }
#endif  // QT_CONFIG(sqlmodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(sqlmodel)
  //  QHash<int, QByteArray> QSqlQueryModel::roleNames() const
  QHash<int, QByteArray> roleNames() const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQSqlQueryModelCall10 cuteCall = reinterpret_cast<CuteQSqlQueryModelCall10>(taken[10]);
      const QHash<int, QByteArray> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QSqlQueryModel::roleNames();
  }
#endif  // QT_CONFIG(sqlmodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(sqlmodel)
  //  void QSqlQueryModel::queryChange()
  void queryChange() override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQSqlQueryModelCall11 cuteCall = reinterpret_cast<CuteQSqlQueryModelCall11>(taken[11]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QSqlQueryModel::queryChange();
  }
#endif  // QT_CONFIG(sqlmodel)

#if QT_CONFIG(sqlmodel)
  //  QModelIndex QSqlQueryModel::indexInQuery(const QModelIndex &item)
  //      const
  QModelIndex indexInQuery(const QModelIndex &item) const override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQSqlQueryModelCall12 cuteCall = reinterpret_cast<CuteQSqlQueryModelCall12>(taken[12]);
      const QModelIndex * cuteGiven = cuteCall(this, &item, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QSqlQueryModel::indexInQuery(item);
  }
#endif  // QT_CONFIG(sqlmodel)

#if QT_CONFIG(itemmodel)
  //  QModelIndex QAbstractTableModel::index(int row, int column, const
  //      QModelIndex &parent) const
  QModelIndex index(
      int row,
      int column,
      const QModelIndex &parent) const override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQSqlQueryModelCall13 cuteCall = reinterpret_cast<CuteQSqlQueryModelCall13>(taken[13]);
      const QModelIndex * cuteGiven = cuteCall(this, row, column, &parent, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractTableModel::index(row, column, parent);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QModelIndex QAbstractTableModel::sibling(int row, int column, const
  //      QModelIndex &idx) const
  QModelIndex sibling(
      int row,
      int column,
      const QModelIndex &idx) const override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQSqlQueryModelCall14 cuteCall = reinterpret_cast<CuteQSqlQueryModelCall14>(taken[14]);
      const QModelIndex * cuteGiven = cuteCall(this, row, column, &idx, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractTableModel::sibling(row, column, idx);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  bool QAbstractTableModel::dropMimeData(const QMimeData *data,
  //      Qt::DropAction action, int row, int column, const QModelIndex
  //      &parent)
  bool dropMimeData(
      const QMimeData *data,
      Qt::DropAction action,
      int row,
      int column,
      const QModelIndex &parent) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQSqlQueryModelCall15 cuteCall = reinterpret_cast<CuteQSqlQueryModelCall15>(taken[15]);
      bool cuteGiven = cuteCall(this, data, static_cast<int>(action), row, column, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractTableModel::dropMimeData(data, action, row, column, parent);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  Qt::ItemFlags QAbstractTableModel::flags(const QModelIndex &index)
  //      const
  Qt::ItemFlags flags(const QModelIndex &index) const override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQSqlQueryModelCall16 cuteCall = reinterpret_cast<CuteQSqlQueryModelCall16>(taken[16]);
      int cuteGiven = cuteCall(this, &index, &cuteHandled);
      if (cuteHandled) return QFlags<Qt::ItemFlag>::fromInt(cuteGiven);
    }
    return QAbstractTableModel::flags(index);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  bool QAbstractItemModel::setData(const QModelIndex &index, const
  //      QVariant &value, int role)
  bool setData(
      const QModelIndex &index,
      const QVariant &value,
      int role) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQSqlQueryModelCall17 cuteCall = reinterpret_cast<CuteQSqlQueryModelCall17>(taken[17]);
      bool cuteGiven = cuteCall(this, &index, &value, role, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::setData(index, value, role);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QMap<int, QVariant> QAbstractItemModel::itemData(const QModelIndex
  //      &index) const
  QMap<int, QVariant> itemData(const QModelIndex &index) const override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQSqlQueryModelCall18 cuteCall = reinterpret_cast<CuteQSqlQueryModelCall18>(taken[18]);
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
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQSqlQueryModelCall19 cuteCall = reinterpret_cast<CuteQSqlQueryModelCall19>(taken[19]);
      bool cuteGiven = cuteCall(this, &index, &roles, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::setItemData(index, roles);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  bool QAbstractItemModel::clearItemData(const QModelIndex &index)
  bool clearItemData(const QModelIndex &index) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQSqlQueryModelCall20 cuteCall = reinterpret_cast<CuteQSqlQueryModelCall20>(taken[20]);
      bool cuteGiven = cuteCall(this, &index, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::clearItemData(index);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QStringList QAbstractItemModel::mimeTypes() const
  QStringList mimeTypes() const override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQSqlQueryModelCall21 cuteCall = reinterpret_cast<CuteQSqlQueryModelCall21>(taken[21]);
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
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQSqlQueryModelCall22 cuteCall = reinterpret_cast<CuteQSqlQueryModelCall22>(taken[22]);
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
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQSqlQueryModelCall23 cuteCall = reinterpret_cast<CuteQSqlQueryModelCall23>(taken[23]);
      bool cuteGiven = cuteCall(this, data, static_cast<int>(action), row, column, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::canDropMimeData(data, action, row, column, parent);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  Qt::DropActions QAbstractItemModel::supportedDropActions() const
  Qt::DropActions supportedDropActions() const override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQSqlQueryModelCall24 cuteCall = reinterpret_cast<CuteQSqlQueryModelCall24>(taken[24]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return QFlags<Qt::DropAction>::fromInt(cuteGiven);
    }
    return QAbstractItemModel::supportedDropActions();
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  Qt::DropActions QAbstractItemModel::supportedDragActions() const
  Qt::DropActions supportedDragActions() const override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQSqlQueryModelCall25 cuteCall = reinterpret_cast<CuteQSqlQueryModelCall25>(taken[25]);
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
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQSqlQueryModelCall26 cuteCall = reinterpret_cast<CuteQSqlQueryModelCall26>(taken[26]);
      bool cuteGiven = cuteCall(this, row, count, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::insertRows(row, count, parent);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  bool QAbstractItemModel::removeRows(int row, int count, const
  //      QModelIndex &parent)
  bool removeRows(int row, int count, const QModelIndex &parent) override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQSqlQueryModelCall27 cuteCall = reinterpret_cast<CuteQSqlQueryModelCall27>(taken[27]);
      bool cuteGiven = cuteCall(this, row, count, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::removeRows(row, count, parent);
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
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQSqlQueryModelCall28 cuteCall = reinterpret_cast<CuteQSqlQueryModelCall28>(taken[28]);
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
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQSqlQueryModelCall29 cuteCall = reinterpret_cast<CuteQSqlQueryModelCall29>(taken[29]);
      bool cuteGiven = cuteCall(this, &sourceParent, sourceColumn, count, &destinationParent, destinationChild, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::moveColumns(sourceParent, sourceColumn, count, destinationParent, destinationChild);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  void QAbstractItemModel::sort(int column, Qt::SortOrder order)
  void sort(int column, Qt::SortOrder order) override {
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQSqlQueryModelCall30 cuteCall = reinterpret_cast<CuteQSqlQueryModelCall30>(taken[30]);
      cuteCall(this, column, static_cast<int>(order), &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemModel::sort(column, order);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QModelIndex QAbstractItemModel::buddy(const QModelIndex &index) const
  QModelIndex buddy(const QModelIndex &index) const override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQSqlQueryModelCall31 cuteCall = reinterpret_cast<CuteQSqlQueryModelCall31>(taken[31]);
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
    if (taken[32]) {
      int cuteHandled = 0;
      CuteQSqlQueryModelCall32 cuteCall = reinterpret_cast<CuteQSqlQueryModelCall32>(taken[32]);
      const QList<QModelIndex> * cuteGiven = cuteCall(this, &start, role, &value, hits, static_cast<int>(flags.toInt()), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractItemModel::match(start, role, value, hits, flags);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QSize QAbstractItemModel::span(const QModelIndex &index) const
  QSize span(const QModelIndex &index) const override {
    if (taken[33]) {
      int cuteHandled = 0;
      CuteQSqlQueryModelCall33 cuteCall = reinterpret_cast<CuteQSqlQueryModelCall33>(taken[33]);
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
    if (taken[34]) {
      int cuteHandled = 0;
      CuteQSqlQueryModelCall34 cuteCall = reinterpret_cast<CuteQSqlQueryModelCall34>(taken[34]);
      cuteCall(this, &index, &roleDataSpan, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemModel::multiData(index, roleDataSpan);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  bool QAbstractItemModel::submit()
  bool submit() override {
    if (taken[35]) {
      int cuteHandled = 0;
      CuteQSqlQueryModelCall35 cuteCall = reinterpret_cast<CuteQSqlQueryModelCall35>(taken[35]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::submit();
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  void QAbstractItemModel::revert()
  void revert() override {
    if (taken[36]) {
      int cuteHandled = 0;
      CuteQSqlQueryModelCall36 cuteCall = reinterpret_cast<CuteQSqlQueryModelCall36>(taken[36]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemModel::revert();
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  void QAbstractItemModel::resetInternalData()
  void resetInternalData() override {
    if (taken[37]) {
      int cuteHandled = 0;
      CuteQSqlQueryModelCall37 cuteCall = reinterpret_cast<CuteQSqlQueryModelCall37>(taken[37]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemModel::resetInternalData();
  }
#endif  // QT_CONFIG(itemmodel)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[38]) {
      int cuteHandled = 0;
      CuteQSqlQueryModelCall38 cuteCall = reinterpret_cast<CuteQSqlQueryModelCall38>(taken[38]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[39]) {
      int cuteHandled = 0;
      CuteQSqlQueryModelCall39 cuteCall = reinterpret_cast<CuteQSqlQueryModelCall39>(taken[39]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[40]) {
      int cuteHandled = 0;
      CuteQSqlQueryModelCall40 cuteCall = reinterpret_cast<CuteQSqlQueryModelCall40>(taken[40]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[41]) {
      int cuteHandled = 0;
      CuteQSqlQueryModelCall41 cuteCall = reinterpret_cast<CuteQSqlQueryModelCall41>(taken[41]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[42]) {
      int cuteHandled = 0;
      CuteQSqlQueryModelCall42 cuteCall = reinterpret_cast<CuteQSqlQueryModelCall42>(taken[42]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[43]) {
      int cuteHandled = 0;
      CuteQSqlQueryModelCall43 cuteCall = reinterpret_cast<CuteQSqlQueryModelCall43>(taken[43]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[44]) {
      int cuteHandled = 0;
      CuteQSqlQueryModelCall44 cuteCall = reinterpret_cast<CuteQSqlQueryModelCall44>(taken[44]);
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

  //  By hand on 2026-12-24 (the ledger's P288): the function reading and
  //  writing the properties of the list (cuteMetaProperty of
  //  cute_slot_object), handed over by ritual_cute_set_class_properties.
  bool (*cuteMetaProperty)(QObject *, const QMetaObject *,
                           QMetaObject::Call, int, void **) = nullptr;

  //  The list QML makes for one object that adds something to it, as a
  //  property of 'Page { property int extra }', stands in front of
  //  the list of its class, as for every class moc wrote.
  const QMetaObject *metaObject() const override {
    if (cuteClassMeta && !QObject::d_ptr->metaObject)
      return cuteClassMeta;
    return QSqlQueryModel::metaObject();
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
    //  By hand on 2026-12-24: the function of the properties, and each
    //  read and write of one handed to it.
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757466) {
      cuteMetaProperty = reinterpret_cast<bool (*)(
          QObject *, const QMetaObject *, QMetaObject::Call, int,
          void **)>(cuteArguments[0]);
      return 1;
    }
    if (cuteClassMeta && cuteMetaProperty
        && cuteMetaProperty(this, cuteClassMeta, cuteKind, cuteIndex,
                            cuteArguments))
      return -1;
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
    return QSqlQueryModel::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QSqlQueryModel::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK14QSqlQueryModel10metaObjectEv(
    const QSqlQueryModel *self) {
  return self->metaObject();
}

//  void *QSqlQueryModel::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN14QSqlQueryModel11qt_metacastEPKc(
    QSqlQueryModel *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QSqlQueryModel::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN14QSqlQueryModel11qt_metacallEN11QMetaObject4CallEiPPv(
    QSqlQueryModel *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QSqlQueryModel::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN14QSqlQueryModel2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QSqlQueryModel::tr(s, c, n));
}

//  QSqlQueryModel::QSqlQueryModel(QObject *parent)
extern "C" Q_DECL_EXPORT
QSqlQueryModel *ritual_ZN14QSqlQueryModelC1EP7QObject(QObject *parent) {
  return new CuteQSqlQueryModel(parent);
}

//  By hand on 2026-12-24 (the ledger's P288): an object of a class of
//  Python made in memory QML reserved for it, for a class of Python that
//  is a type of QML. It is to QML what Qt's own 'QQmlPrivate::
//  QQmlElement' is: as it goes, QML lets go of it first, by the function
//  'end' a ritual of QtQml hands over, and its memory is given back
//  without its size, as QML keeps more behind it.
class CutePlacedQSqlQueryModel final : public CuteQSqlQueryModel {
public:
  typedef void (*CuteEnd)(QObject *);
  explicit CutePlacedQSqlQueryModel(CuteEnd end)
      : CuteQSqlQueryModel(static_cast<QObject *>(nullptr)),
        cuteEnd(end) {}
  ~CutePlacedQSqlQueryModel() override { cuteEnd(this); }
  static void operator delete(void *memory) { ::operator delete(memory); }
  static void operator delete(void *, void *) {}

private:
  CuteEnd cuteEnd;
};

//  How many bytes such an object takes. Where its QQmlParserStatus
//  begins is written to 'status': -1, as it has none.
extern "C" Q_DECL_EXPORT
int ritual_cute_placed_size_QSqlQueryModel(int *status) {
  *status = -1;
  return static_cast<int>(sizeof(CutePlacedQSqlQueryModel));
}

//  Makes one at 'memory' and gives its address.
extern "C" Q_DECL_EXPORT
QSqlQueryModel *ritual_cute_place_QSqlQueryModel(
    void *memory,
    void *end) {
  return new (memory) CutePlacedQSqlQueryModel(
      reinterpret_cast<CutePlacedQSqlQueryModel::CuteEnd>(end));
}

//  QSqlQueryModel::~QSqlQueryModel()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QSqlQueryModelD1Ev(QSqlQueryModel *self) {
  delete self;
}

//  int QSqlQueryModel::rowCount(const QModelIndex &parent) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK14QSqlQueryModel8rowCountERK11QModelIndex(
    const QSqlQueryModel *self,
    const QModelIndex *parent) {
  return self->rowCount(*parent);
}

//  int QSqlQueryModel::columnCount(const QModelIndex &parent) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK14QSqlQueryModel11columnCountERK11QModelIndex(
    const QSqlQueryModel *self,
    const QModelIndex *parent) {
  return self->columnCount(*parent);
}

//  QSqlRecord QSqlQueryModel::record(int row) const
extern "C" Q_DECL_EXPORT
QSqlRecord *ritual_ZNK14QSqlQueryModel6recordEi(
    const QSqlQueryModel *self,
    int row) {
  return new QSqlRecord(self->record(row));
}

//  QSqlRecord QSqlQueryModel::record() const
extern "C" Q_DECL_EXPORT
QSqlRecord *ritual_ZNK14QSqlQueryModel6recordEv(const QSqlQueryModel *self) {
  return new QSqlRecord(self->record());
}

//  QVariant QSqlQueryModel::data(const QModelIndex &item, int role) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK14QSqlQueryModel4dataERK11QModelIndexi(
    const QSqlQueryModel *self,
    const QModelIndex *item,
    int role) {
  return new QVariant(self->data(*item, role));
}

//  QVariant QSqlQueryModel::headerData(int section, Qt::Orientation
//      orientation, int role) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK14QSqlQueryModel10headerDataEiN2Qt11OrientationEi(
    const QSqlQueryModel *self,
    int section,
    Qt::Orientation orientation,
    int role) {
  return new QVariant(self->headerData(section, orientation, role));
}

//  bool QSqlQueryModel::setHeaderData(int section, Qt::Orientation
//      orientation, const QVariant &value, int role)
extern "C" Q_DECL_EXPORT
bool ritual_ZN14QSqlQueryModel13setHeaderDataEiN2Qt11OrientationERK8QVarianti(
    QSqlQueryModel *self,
    int section,
    Qt::Orientation orientation,
    const QVariant *value,
    int role) {
  return self->setHeaderData(section, orientation, *value, role);
}

//  bool QSqlQueryModel::insertColumns(int column, int count, const
//      QModelIndex &parent)
extern "C" Q_DECL_EXPORT
bool ritual_ZN14QSqlQueryModel13insertColumnsEiiRK11QModelIndex(
    QSqlQueryModel *self,
    int column,
    int count,
    const QModelIndex *parent) {
  return self->insertColumns(column, count, *parent);
}

//  bool QSqlQueryModel::removeColumns(int column, int count, const
//      QModelIndex &parent)
extern "C" Q_DECL_EXPORT
bool ritual_ZN14QSqlQueryModel13removeColumnsEiiRK11QModelIndex(
    QSqlQueryModel *self,
    int column,
    int count,
    const QModelIndex *parent) {
  return self->removeColumns(column, count, *parent);
}

#if QT_REMOVAL_QT7_DEPRECATED_SINCE(6, 2)
//  void QSqlQueryModel::setQuery(const QSqlQuery &query)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QSqlQueryModel8setQueryERK9QSqlQuery(
    QSqlQueryModel *self,
    const QSqlQuery *query) {
  self->setQuery(*query);
}
#endif  // QT_REMOVAL_QT7_DEPRECATED_SINCE(6, 2)

//  void QSqlQueryModel::setQuery(QSqlQuery &&query)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QSqlQueryModel8setQueryEO9QSqlQuery(
    QSqlQueryModel *self,
    QSqlQuery *query) {
  self->setQuery(std::move(*query));
}

//  void QSqlQueryModel::setQuery(const QString &query, const QSqlDatabase
//      &db)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QSqlQueryModel8setQueryERK7QStringRK12QSqlDatabase(
    QSqlQueryModel *self,
    const QString *query,
    const QSqlDatabase *db) {
  self->setQuery(*query, *db);
}

//  void QSqlQueryModel::refresh()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QSqlQueryModel7refreshEv(QSqlQueryModel *self) {
  self->refresh();
}

//  const QSqlQuery &QSqlQueryModel::query(Qt::Disambiguated_t a0) const
extern "C" Q_DECL_EXPORT
QSqlQuery *ritual_ZNK14QSqlQueryModel5queryEN2Qt15Disambiguated_tE(
    const QSqlQueryModel *self,
    const Qt::Disambiguated_t *a0) {
  return new QSqlQuery(self->query(*a0));
}

//  void QSqlQueryModel::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QSqlQueryModel5clearEv(QSqlQueryModel *self) {
  self->clear();
}

//  QSqlError QSqlQueryModel::lastError() const
extern "C" Q_DECL_EXPORT
QSqlError *ritual_ZNK14QSqlQueryModel9lastErrorEv(
    const QSqlQueryModel *self) {
  return new QSqlError(self->lastError());
}

//  void QSqlQueryModel::fetchMore(const QModelIndex &parent)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QSqlQueryModel9fetchMoreERK11QModelIndex(
    QSqlQueryModel *self,
    const QModelIndex *parent) {
  self->fetchMore(*parent);
}

//  bool QSqlQueryModel::canFetchMore(const QModelIndex &parent) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14QSqlQueryModel12canFetchMoreERK11QModelIndex(
    const QSqlQueryModel *self,
    const QModelIndex *parent) {
  return self->canFetchMore(*parent);
}

//  QHash<int, QByteArray> QSqlQueryModel::roleNames() const
extern "C" Q_DECL_EXPORT
QHash<int, QByteArray> *ritual_ZNK14QSqlQueryModel9roleNamesEv(
    const QSqlQueryModel *self) {
  return new QHash<int, QByteArray>(self->roleNames());
}

//  void QSqlQueryModel::beginInsertRows(const QModelIndex &parent, int
//      first, int last)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QSqlQueryModel15beginInsertRowsERK11QModelIndexii(
    QSqlQueryModel *self,
    const QModelIndex *parent,
    int first,
    int last) {
  self->beginInsertRows(*parent, first, last);
}

//  void QSqlQueryModel::endInsertRows()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QSqlQueryModel13endInsertRowsEv(QSqlQueryModel *self) {
  self->endInsertRows();
}

//  void QSqlQueryModel::beginRemoveRows(const QModelIndex &parent, int
//      first, int last)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QSqlQueryModel15beginRemoveRowsERK11QModelIndexii(
    QSqlQueryModel *self,
    const QModelIndex *parent,
    int first,
    int last) {
  self->beginRemoveRows(*parent, first, last);
}

//  void QSqlQueryModel::endRemoveRows()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QSqlQueryModel13endRemoveRowsEv(QSqlQueryModel *self) {
  self->endRemoveRows();
}

//  void QSqlQueryModel::beginInsertColumns(const QModelIndex &parent, int
//      first, int last)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QSqlQueryModel18beginInsertColumnsERK11QModelIndexii(
    QSqlQueryModel *self,
    const QModelIndex *parent,
    int first,
    int last) {
  self->beginInsertColumns(*parent, first, last);
}

//  void QSqlQueryModel::endInsertColumns()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QSqlQueryModel16endInsertColumnsEv(QSqlQueryModel *self) {
  self->endInsertColumns();
}

//  void QSqlQueryModel::beginRemoveColumns(const QModelIndex &parent, int
//      first, int last)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QSqlQueryModel18beginRemoveColumnsERK11QModelIndexii(
    QSqlQueryModel *self,
    const QModelIndex *parent,
    int first,
    int last) {
  self->beginRemoveColumns(*parent, first, last);
}

//  void QSqlQueryModel::endRemoveColumns()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QSqlQueryModel16endRemoveColumnsEv(QSqlQueryModel *self) {
  self->endRemoveColumns();
}

//  void QSqlQueryModel::beginResetModel()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QSqlQueryModel15beginResetModelEv(QSqlQueryModel *self) {
  self->beginResetModel();
}

//  void QSqlQueryModel::endResetModel()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QSqlQueryModel13endResetModelEv(QSqlQueryModel *self) {
  self->endResetModel();
}

//  void QSqlQueryModel::queryChange()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QSqlQueryModel11queryChangeEv(QSqlQueryModel *self) {
  self->queryChange();
}

//  QModelIndex QSqlQueryModel::indexInQuery(const QModelIndex &item) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZNK14QSqlQueryModel12indexInQueryERK11QModelIndex(
    const QSqlQueryModel *self,
    const QModelIndex *item) {
  return new QModelIndex(self->indexInQuery(*item));
}

//  void QSqlQueryModel::setLastError(const QSqlError &error)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QSqlQueryModel12setLastErrorERK9QSqlError(
    QSqlQueryModel *self,
    const QSqlError *error) {
  self->setLastError(*error);
}

//  a Python function taken by a CuteQSqlQueryModel, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSqlQueryModel(
    QSqlQueryModel *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSqlQueryModel *>(self)->take(key, call);
}

//  the method list moc wrote for QSqlQueryModel, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QSqlQueryModel() {
  return &QSqlQueryModel::staticMetaObject;
}

//  int QSqlQueryModel::rowCount(const QModelIndex &parent) const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK14QSqlQueryModel8rowCountERK11QModelIndex(
    const QSqlQueryModel *self,
    const QModelIndex *parent) {
  return self->QSqlQueryModel::rowCount(*parent);
}

//  int QSqlQueryModel::columnCount(const QModelIndex &parent) const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK14QSqlQueryModel11columnCountERK11QModelIndex(
    const QSqlQueryModel *self,
    const QModelIndex *parent) {
  return self->QSqlQueryModel::columnCount(*parent);
}

//  QVariant QSqlQueryModel::data(const QModelIndex &item, int role) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZNK14QSqlQueryModel4dataERK11QModelIndexi(
    const QSqlQueryModel *self,
    const QModelIndex *item,
    int role) {
  return new QVariant(self->QSqlQueryModel::data(*item, role));
}

//  QVariant QSqlQueryModel::headerData(int section, Qt::Orientation
//      orientation, int role) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZNK14QSqlQueryModel10headerDataEiN2Qt11OrientationEi(
    const QSqlQueryModel *self,
    int section,
    Qt::Orientation orientation,
    int role) {
  return new QVariant(
      self->QSqlQueryModel::headerData(
          section,
          orientation,
          role));
}

//  bool QSqlQueryModel::setHeaderData(int section, Qt::Orientation
//      orientation, const QVariant &value, int role)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN14QSqlQueryModel13setHeaderDataEiN2Qt11OrientationERK8QVarianti(
    QSqlQueryModel *self,
    int section,
    Qt::Orientation orientation,
    const QVariant *value,
    int role) {
  return self->QSqlQueryModel::setHeaderData(
      section,
      orientation,
      *value,
      role);
}

//  bool QSqlQueryModel::insertColumns(int column, int count, const
//      QModelIndex &parent)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN14QSqlQueryModel13insertColumnsEiiRK11QModelIndex(
    QSqlQueryModel *self,
    int column,
    int count,
    const QModelIndex *parent) {
  return self->QSqlQueryModel::insertColumns(column, count, *parent);
}

//  bool QSqlQueryModel::removeColumns(int column, int count, const
//      QModelIndex &parent)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN14QSqlQueryModel13removeColumnsEiiRK11QModelIndex(
    QSqlQueryModel *self,
    int column,
    int count,
    const QModelIndex *parent) {
  return self->QSqlQueryModel::removeColumns(column, count, *parent);
}

//  void QSqlQueryModel::clear()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN14QSqlQueryModel5clearEv(QSqlQueryModel *self) {
  self->QSqlQueryModel::clear();
}

//  void QSqlQueryModel::fetchMore(const QModelIndex &parent)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN14QSqlQueryModel9fetchMoreERK11QModelIndex(
    QSqlQueryModel *self,
    const QModelIndex *parent) {
  self->QSqlQueryModel::fetchMore(*parent);
}

//  bool QSqlQueryModel::canFetchMore(const QModelIndex &parent) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK14QSqlQueryModel12canFetchMoreERK11QModelIndex(
    const QSqlQueryModel *self,
    const QModelIndex *parent) {
  return self->QSqlQueryModel::canFetchMore(*parent);
}

//  QHash<int, QByteArray> QSqlQueryModel::roleNames() const
extern "C" Q_DECL_EXPORT
QHash<int, QByteArray> *ritual_own_ZNK14QSqlQueryModel9roleNamesEv(
    const QSqlQueryModel *self) {
  return new QHash<int, QByteArray>(self->QSqlQueryModel::roleNames());
}

//  void QSqlQueryModel::queryChange()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN14QSqlQueryModel11queryChangeEv(QSqlQueryModel *self) {
  static_cast<OwnQSqlQueryModel *>(self)->OwnQSqlQueryModel::queryChange();
}

//  QModelIndex QSqlQueryModel::indexInQuery(const QModelIndex &item) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_own_ZNK14QSqlQueryModel12indexInQueryERK11QModelIndex(
    const QSqlQueryModel *self,
    const QModelIndex *item) {
  return new QModelIndex(
      static_cast<const OwnQSqlQueryModel *>(self)->OwnQSqlQueryModel::indexInQuery(
          *item));
}

#endif  // QT_CONFIG(sqlmodel)
#endif  // QT_CONFIG(sqlmodel)
