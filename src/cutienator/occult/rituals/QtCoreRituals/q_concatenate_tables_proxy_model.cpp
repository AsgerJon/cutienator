//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qconcatenatetablesproxymodel.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtCore/qglobal.h>
#if QT_CONFIG(concatenatetablesproxymodel) && QT_CONFIG(proxymodel)
#if QT_CONFIG(concatenatetablesproxymodel)
#include <QtCore/qconcatenatetablesproxymodel.h>
#include <QtCore/qstring.h>
#if QT_CONFIG(itemmodel)
#include <QtCore/qabstractitemmodel.h>
#endif
#include <QtCore/qvariant.h>
#include <QtCore/qsize.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>
#include <cstring>

//  A QConcatenateTablesProxyModel that Python can take functions over in. Every QConcatenateTablesProxyModel
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
typedef const QVariant * (*CuteQConcatenateTablesProxyModelCall0)(const void *, const QModelIndex *, int, int *);
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
typedef bool (*CuteQConcatenateTablesProxyModelCall1)(const void *, const QModelIndex *, const QVariant *, int, int *);
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
typedef const QMap<int, QVariant> * (*CuteQConcatenateTablesProxyModelCall2)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
typedef bool (*CuteQConcatenateTablesProxyModelCall3)(const void *, const QModelIndex *, const QMap<int, QVariant> *, int *);
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
typedef int (*CuteQConcatenateTablesProxyModelCall4)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
typedef const QModelIndex * (*CuteQConcatenateTablesProxyModelCall5)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
typedef const QModelIndex * (*CuteQConcatenateTablesProxyModelCall6)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
typedef int (*CuteQConcatenateTablesProxyModelCall7)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
typedef const QVariant * (*CuteQConcatenateTablesProxyModelCall8)(const void *, int, int, int, int *);
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
typedef int (*CuteQConcatenateTablesProxyModelCall9)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
typedef const QList<QString> * (*CuteQConcatenateTablesProxyModelCall10)(const void *, int *);
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
typedef void * (*CuteQConcatenateTablesProxyModelCall11)(const void *, const QList<QModelIndex> *, int *);
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
typedef bool (*CuteQConcatenateTablesProxyModelCall12)(const void *, const QMimeData *, int, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
typedef bool (*CuteQConcatenateTablesProxyModelCall13)(const void *, const QMimeData *, int, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
typedef const QSize * (*CuteQConcatenateTablesProxyModelCall14)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
typedef const QHash<int, QByteArray> * (*CuteQConcatenateTablesProxyModelCall15)(const void *, int *);
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QModelIndex * (*CuteQConcatenateTablesProxyModelCall16)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQConcatenateTablesProxyModelCall17)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQConcatenateTablesProxyModelCall18)(const void *, int, int, const QVariant *, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQConcatenateTablesProxyModelCall19)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef int (*CuteQConcatenateTablesProxyModelCall20)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef int (*CuteQConcatenateTablesProxyModelCall21)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQConcatenateTablesProxyModelCall22)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQConcatenateTablesProxyModelCall23)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQConcatenateTablesProxyModelCall24)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQConcatenateTablesProxyModelCall25)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQConcatenateTablesProxyModelCall26)(const void *, const QModelIndex *, int, int, const QModelIndex *, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQConcatenateTablesProxyModelCall27)(const void *, const QModelIndex *, int, int, const QModelIndex *, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQConcatenateTablesProxyModelCall28)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQConcatenateTablesProxyModelCall29)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQConcatenateTablesProxyModelCall30)(const void *, int, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QModelIndex * (*CuteQConcatenateTablesProxyModelCall31)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QList<QModelIndex> * (*CuteQConcatenateTablesProxyModelCall32)(const void *, const QModelIndex *, int, const QVariant *, int, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQConcatenateTablesProxyModelCall33)(const void *, const QModelIndex *, const QModelRoleDataSpan *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQConcatenateTablesProxyModelCall34)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQConcatenateTablesProxyModelCall35)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQConcatenateTablesProxyModelCall36)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQConcatenateTablesProxyModelCall37)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQConcatenateTablesProxyModelCall38)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQConcatenateTablesProxyModelCall39)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQConcatenateTablesProxyModelCall40)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQConcatenateTablesProxyModelCall41)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQConcatenateTablesProxyModelCall42)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQConcatenateTablesProxyModelCall43)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQConcatenateTablesProxyModel : public QConcatenateTablesProxyModel {
public:
  using QConcatenateTablesProxyModel::QConcatenateTablesProxyModel;
  void *taken[44] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel4dataERK11QModelIndexi")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel7setDataERK11QModelIndexRK8QVarianti")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel8itemDataERK11QModelIndex")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel11setItemDataERK11QModelIndexRK4QMapIi8QVariantE")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel5flagsERK11QModelIndex")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel5indexEiiRK11QModelIndex")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel6parentERK11QModelIndex")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel8rowCountERK11QModelIndex")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel10headerDataEiN2Qt11OrientationEi")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel11columnCountERK11QModelIndex")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel9mimeTypesEv")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel8mimeDataERK5QListI11QModelIndexE")) {
      taken[11] = call;
      return true;
    }
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel15canDropMimeDataEPK9QMimeDataN2Qt10DropActionEiiRK11QModelIndex")) {
      taken[12] = call;
      return true;
    }
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel12dropMimeDataEPK9QMimeDataN2Qt10DropActionEiiRK11QModelIndex")) {
      taken[13] = call;
      return true;
    }
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel4spanERK11QModelIndex")) {
      taken[14] = call;
      return true;
    }
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel9roleNamesEv")) {
      taken[15] = call;
      return true;
    }
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel7siblingEiiRK11QModelIndex")) {
      taken[16] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel11hasChildrenERK11QModelIndex")) {
      taken[17] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel13setHeaderDataEiN2Qt11OrientationERK8QVarianti")) {
      taken[18] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel13clearItemDataERK11QModelIndex")) {
      taken[19] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel20supportedDropActionsEv")) {
      taken[20] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel20supportedDragActionsEv")) {
      taken[21] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel10insertRowsEiiRK11QModelIndex")) {
      taken[22] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel13insertColumnsEiiRK11QModelIndex")) {
      taken[23] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel10removeRowsEiiRK11QModelIndex")) {
      taken[24] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel13removeColumnsEiiRK11QModelIndex")) {
      taken[25] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel8moveRowsERK11QModelIndexiiS2_i")) {
      taken[26] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel11moveColumnsERK11QModelIndexiiS2_i")) {
      taken[27] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel9fetchMoreERK11QModelIndex")) {
      taken[28] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel12canFetchMoreERK11QModelIndex")) {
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
#if QT_CONFIG(concatenatetablesproxymodel)
  //  QVariant QConcatenateTablesProxyModel::data(const QModelIndex &index,
  //      int role) const
  QVariant data(const QModelIndex &index, int role) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall0 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall0>(taken[0]);
      const QVariant * cuteGiven = cuteCall(this, &index, role, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QConcatenateTablesProxyModel::data(index, role);
  }
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
  //  bool QConcatenateTablesProxyModel::setData(const QModelIndex &index,
  //      const QVariant &value, int role)
  bool setData(
      const QModelIndex &index,
      const QVariant &value,
      int role) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall1 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, &index, &value, role, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QConcatenateTablesProxyModel::setData(index, value, role);
  }
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
  //  QMap<int, QVariant> QConcatenateTablesProxyModel::itemData(const
  //      QModelIndex &proxyIndex) const
  QMap<int, QVariant> itemData(
      const QModelIndex &proxyIndex) const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall2 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall2>(taken[2]);
      const QMap<int, QVariant> * cuteGiven = cuteCall(this, &proxyIndex, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QConcatenateTablesProxyModel::itemData(proxyIndex);
  }
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
  //  bool QConcatenateTablesProxyModel::setItemData(const QModelIndex
  //      &index, const QMap<int, QVariant> &roles)
  bool setItemData(
      const QModelIndex &index,
      const QMap<int, QVariant> &roles) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall3 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall3>(taken[3]);
      bool cuteGiven = cuteCall(this, &index, &roles, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QConcatenateTablesProxyModel::setItemData(index, roles);
  }
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
  //  Qt::ItemFlags QConcatenateTablesProxyModel::flags(const QModelIndex
  //      &index) const
  Qt::ItemFlags flags(const QModelIndex &index) const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall4 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall4>(taken[4]);
      int cuteGiven = cuteCall(this, &index, &cuteHandled);
      if (cuteHandled) return QFlags<Qt::ItemFlag>::fromInt(cuteGiven);
    }
    return QConcatenateTablesProxyModel::flags(index);
  }
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
  //  QModelIndex QConcatenateTablesProxyModel::index(int row, int column,
  //      const QModelIndex &parent) const
  QModelIndex index(
      int row,
      int column,
      const QModelIndex &parent) const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall5 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall5>(taken[5]);
      const QModelIndex * cuteGiven = cuteCall(this, row, column, &parent, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QConcatenateTablesProxyModel::index(row, column, parent);
  }
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
  //  QModelIndex QConcatenateTablesProxyModel::parent(const QModelIndex
  //      &index) const
  QModelIndex parent(const QModelIndex &index) const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall6 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall6>(taken[6]);
      const QModelIndex * cuteGiven = cuteCall(this, &index, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QConcatenateTablesProxyModel::parent(index);
  }
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
  //  int QConcatenateTablesProxyModel::rowCount(const QModelIndex &parent)
  //      const
  int rowCount(const QModelIndex &parent) const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall7 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall7>(taken[7]);
      int cuteGiven = cuteCall(this, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QConcatenateTablesProxyModel::rowCount(parent);
  }
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
  //  QVariant QConcatenateTablesProxyModel::headerData(int section,
  //      Qt::Orientation orientation, int role) const
  QVariant headerData(
      int section,
      Qt::Orientation orientation,
      int role) const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall8 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall8>(taken[8]);
      const QVariant * cuteGiven = cuteCall(this, section, static_cast<int>(orientation), role, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QConcatenateTablesProxyModel::headerData(section, orientation, role);
  }
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
  //  int QConcatenateTablesProxyModel::columnCount(const QModelIndex
  //      &parent) const
  int columnCount(const QModelIndex &parent) const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall9 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall9>(taken[9]);
      int cuteGiven = cuteCall(this, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QConcatenateTablesProxyModel::columnCount(parent);
  }
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
  //  QStringList QConcatenateTablesProxyModel::mimeTypes() const
  QStringList mimeTypes() const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall10 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall10>(taken[10]);
      const QList<QString> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QConcatenateTablesProxyModel::mimeTypes();
  }
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
  //  QMimeData *QConcatenateTablesProxyModel::mimeData(const
  //      QModelIndexList &indexes) const
  QMimeData *mimeData(const QModelIndexList &indexes) const override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall11 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall11>(taken[11]);
      void * cuteGiven = cuteCall(this, &indexes, &cuteHandled);
      if (cuteHandled) return static_cast<QMimeData *>(cuteGiven);
    }
    return QConcatenateTablesProxyModel::mimeData(indexes);
  }
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
  //  bool QConcatenateTablesProxyModel::canDropMimeData(const QMimeData
  //      *data, Qt::DropAction action, int row, int column, const
  //      QModelIndex &parent) const
  bool canDropMimeData(
      const QMimeData *data,
      Qt::DropAction action,
      int row,
      int column,
      const QModelIndex &parent) const override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall12 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall12>(taken[12]);
      bool cuteGiven = cuteCall(this, data, static_cast<int>(action), row, column, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QConcatenateTablesProxyModel::canDropMimeData(data, action, row, column, parent);
  }
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
  //  bool QConcatenateTablesProxyModel::dropMimeData(const QMimeData
  //      *data, Qt::DropAction action, int row, int column, const
  //      QModelIndex &parent)
  bool dropMimeData(
      const QMimeData *data,
      Qt::DropAction action,
      int row,
      int column,
      const QModelIndex &parent) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall13 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall13>(taken[13]);
      bool cuteGiven = cuteCall(this, data, static_cast<int>(action), row, column, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QConcatenateTablesProxyModel::dropMimeData(data, action, row, column, parent);
  }
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
  //  QSize QConcatenateTablesProxyModel::span(const QModelIndex &index)
  //      const
  QSize span(const QModelIndex &index) const override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall14 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall14>(taken[14]);
      const QSize * cuteGiven = cuteCall(this, &index, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QConcatenateTablesProxyModel::span(index);
  }
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(concatenatetablesproxymodel)
  //  QHash<int, QByteArray> QConcatenateTablesProxyModel::roleNames()
  //      const
  QHash<int, QByteArray> roleNames() const override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall15 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall15>(taken[15]);
      const QHash<int, QByteArray> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QConcatenateTablesProxyModel::roleNames();
  }
#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QModelIndex QAbstractItemModel::sibling(int row, int column, const
  //      QModelIndex &idx) const
  QModelIndex sibling(
      int row,
      int column,
      const QModelIndex &idx) const override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall16 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall16>(taken[16]);
      const QModelIndex * cuteGiven = cuteCall(this, row, column, &idx, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractItemModel::sibling(row, column, idx);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  bool QAbstractItemModel::hasChildren(const QModelIndex &parent) const
  bool hasChildren(const QModelIndex &parent) const override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall17 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall17>(taken[17]);
      bool cuteGiven = cuteCall(this, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::hasChildren(parent);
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
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall18 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall18>(taken[18]);
      bool cuteGiven = cuteCall(this, section, static_cast<int>(orientation), &value, role, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::setHeaderData(section, orientation, value, role);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  bool QAbstractItemModel::clearItemData(const QModelIndex &index)
  bool clearItemData(const QModelIndex &index) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall19 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall19>(taken[19]);
      bool cuteGiven = cuteCall(this, &index, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::clearItemData(index);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  Qt::DropActions QAbstractItemModel::supportedDropActions() const
  Qt::DropActions supportedDropActions() const override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall20 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall20>(taken[20]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return QFlags<Qt::DropAction>::fromInt(cuteGiven);
    }
    return QAbstractItemModel::supportedDropActions();
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  Qt::DropActions QAbstractItemModel::supportedDragActions() const
  Qt::DropActions supportedDragActions() const override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall21 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall21>(taken[21]);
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
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall22 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall22>(taken[22]);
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
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall23 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall23>(taken[23]);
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
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall24 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall24>(taken[24]);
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
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall25 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall25>(taken[25]);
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
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall26 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall26>(taken[26]);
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
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall27 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall27>(taken[27]);
      bool cuteGiven = cuteCall(this, &sourceParent, sourceColumn, count, &destinationParent, destinationChild, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::moveColumns(sourceParent, sourceColumn, count, destinationParent, destinationChild);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  void QAbstractItemModel::fetchMore(const QModelIndex &parent)
  void fetchMore(const QModelIndex &parent) override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall28 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall28>(taken[28]);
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
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall29 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall29>(taken[29]);
      bool cuteGiven = cuteCall(this, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::canFetchMore(parent);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  void QAbstractItemModel::sort(int column, Qt::SortOrder order)
  void sort(int column, Qt::SortOrder order) override {
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQConcatenateTablesProxyModelCall30 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall30>(taken[30]);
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
      CuteQConcatenateTablesProxyModelCall31 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall31>(taken[31]);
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
      CuteQConcatenateTablesProxyModelCall32 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall32>(taken[32]);
      const QList<QModelIndex> * cuteGiven = cuteCall(this, &start, role, &value, hits, static_cast<int>(flags.toInt()), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractItemModel::match(start, role, value, hits, flags);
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
      CuteQConcatenateTablesProxyModelCall33 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall33>(taken[33]);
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
      CuteQConcatenateTablesProxyModelCall34 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall34>(taken[34]);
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
      CuteQConcatenateTablesProxyModelCall35 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall35>(taken[35]);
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
      CuteQConcatenateTablesProxyModelCall36 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall36>(taken[36]);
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
      CuteQConcatenateTablesProxyModelCall37 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall37>(taken[37]);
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
      CuteQConcatenateTablesProxyModelCall38 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall38>(taken[38]);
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
      CuteQConcatenateTablesProxyModelCall39 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall39>(taken[39]);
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
      CuteQConcatenateTablesProxyModelCall40 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall40>(taken[40]);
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
      CuteQConcatenateTablesProxyModelCall41 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall41>(taken[41]);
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
      CuteQConcatenateTablesProxyModelCall42 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall42>(taken[42]);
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
      CuteQConcatenateTablesProxyModelCall43 cuteCall = reinterpret_cast<CuteQConcatenateTablesProxyModelCall43>(taken[43]);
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
    return cuteClassMeta ? cuteClassMeta : QConcatenateTablesProxyModel::metaObject();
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
    return QConcatenateTablesProxyModel::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QConcatenateTablesProxyModel::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK28QConcatenateTablesProxyModel10metaObjectEv(
    const QConcatenateTablesProxyModel *self) {
  return self->metaObject();
}

//  void *QConcatenateTablesProxyModel::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN28QConcatenateTablesProxyModel11qt_metacastEPKc(
    QConcatenateTablesProxyModel *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QConcatenateTablesProxyModel::qt_metacall(QMetaObject::Call a0, int
//      a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN28QConcatenateTablesProxyModel11qt_metacallEN11QMetaObject4CallEiPPv(
    QConcatenateTablesProxyModel *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QConcatenateTablesProxyModel::tr(const char *s, const char *c,
//      int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN28QConcatenateTablesProxyModel2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QConcatenateTablesProxyModel::tr(s, c, n));
}

//  QConcatenateTablesProxyModel::QConcatenateTablesProxyModel(QObject
//      *parent)
extern "C" Q_DECL_EXPORT
QConcatenateTablesProxyModel *ritual_ZN28QConcatenateTablesProxyModelC1EP7QObject(
    QObject *parent) {
  return new CuteQConcatenateTablesProxyModel(parent);
}

//  QConcatenateTablesProxyModel::~QConcatenateTablesProxyModel()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QConcatenateTablesProxyModelD1Ev(
    QConcatenateTablesProxyModel *self) {
  delete self;
}

//  QList<QAbstractItemModel *> QConcatenateTablesProxyModel::sourceModels()
//      const
extern "C" Q_DECL_EXPORT
QList<QAbstractItemModel *> *ritual_ZNK28QConcatenateTablesProxyModel12sourceModelsEv(
    const QConcatenateTablesProxyModel *self) {
  return new QList<QAbstractItemModel *>(self->sourceModels());
}

//  void QConcatenateTablesProxyModel::addSourceModel(QAbstractItemModel
//      *sourceModel)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QConcatenateTablesProxyModel14addSourceModelEP18QAbstractItemModel(
    QConcatenateTablesProxyModel *self,
    QAbstractItemModel *sourceModel) {
  self->addSourceModel(sourceModel);
}

//  void QConcatenateTablesProxyModel::removeSourceModel(QAbstractItemModel
//      *sourceModel)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QConcatenateTablesProxyModel17removeSourceModelEP18QAbstractItemModel(
    QConcatenateTablesProxyModel *self,
    QAbstractItemModel *sourceModel) {
  self->removeSourceModel(sourceModel);
}

//  QModelIndex QConcatenateTablesProxyModel::mapFromSource(const QModelIndex
//      &sourceIndex) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZNK28QConcatenateTablesProxyModel13mapFromSourceERK11QModelIndex(
    const QConcatenateTablesProxyModel *self,
    const QModelIndex *sourceIndex) {
  return new QModelIndex(self->mapFromSource(*sourceIndex));
}

//  QModelIndex QConcatenateTablesProxyModel::mapToSource(const QModelIndex
//      &proxyIndex) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZNK28QConcatenateTablesProxyModel11mapToSourceERK11QModelIndex(
    const QConcatenateTablesProxyModel *self,
    const QModelIndex *proxyIndex) {
  return new QModelIndex(self->mapToSource(*proxyIndex));
}

//  QVariant QConcatenateTablesProxyModel::data(const QModelIndex &index, int
//      role) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK28QConcatenateTablesProxyModel4dataERK11QModelIndexi(
    const QConcatenateTablesProxyModel *self,
    const QModelIndex *index,
    int role) {
  return new QVariant(self->data(*index, role));
}

//  bool QConcatenateTablesProxyModel::setData(const QModelIndex &index,
//      const QVariant &value, int role)
extern "C" Q_DECL_EXPORT
bool ritual_ZN28QConcatenateTablesProxyModel7setDataERK11QModelIndexRK8QVarianti(
    QConcatenateTablesProxyModel *self,
    const QModelIndex *index,
    const QVariant *value,
    int role) {
  return self->setData(*index, *value, role);
}

//  QMap<int, QVariant> QConcatenateTablesProxyModel::itemData(const
//      QModelIndex &proxyIndex) const
extern "C" Q_DECL_EXPORT
QMap<int, QVariant> *ritual_ZNK28QConcatenateTablesProxyModel8itemDataERK11QModelIndex(
    const QConcatenateTablesProxyModel *self,
    const QModelIndex *proxyIndex) {
  return new QMap<int, QVariant>(self->itemData(*proxyIndex));
}

//  bool QConcatenateTablesProxyModel::setItemData(const QModelIndex &index,
//      const QMap<int, QVariant> &roles)
extern "C" Q_DECL_EXPORT
bool ritual_ZN28QConcatenateTablesProxyModel11setItemDataERK11QModelIndexRK4QMapIi8QVariantE(
    QConcatenateTablesProxyModel *self,
    const QModelIndex *index,
    const QMap<int, QVariant> *roles) {
  return self->setItemData(*index, *roles);
}

//  Qt::ItemFlags QConcatenateTablesProxyModel::flags(const QModelIndex
//      &index) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK28QConcatenateTablesProxyModel5flagsERK11QModelIndex(
    const QConcatenateTablesProxyModel *self,
    const QModelIndex *index) {
  return static_cast<int>(self->flags(*index).toInt());
}

//  QModelIndex QConcatenateTablesProxyModel::index(int row, int column,
//      const QModelIndex &parent) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZNK28QConcatenateTablesProxyModel5indexEiiRK11QModelIndex(
    const QConcatenateTablesProxyModel *self,
    int row,
    int column,
    const QModelIndex *parent) {
  return new QModelIndex(self->index(row, column, *parent));
}

//  QModelIndex QConcatenateTablesProxyModel::parent(const QModelIndex
//      &index) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZNK28QConcatenateTablesProxyModel6parentERK11QModelIndex(
    const QConcatenateTablesProxyModel *self,
    const QModelIndex *index) {
  return new QModelIndex(self->parent(*index));
}

//  int QConcatenateTablesProxyModel::rowCount(const QModelIndex &parent)
//      const
extern "C" Q_DECL_EXPORT
int ritual_ZNK28QConcatenateTablesProxyModel8rowCountERK11QModelIndex(
    const QConcatenateTablesProxyModel *self,
    const QModelIndex *parent) {
  return self->rowCount(*parent);
}

//  QVariant QConcatenateTablesProxyModel::headerData(int section,
//      Qt::Orientation orientation, int role) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK28QConcatenateTablesProxyModel10headerDataEiN2Qt11OrientationEi(
    const QConcatenateTablesProxyModel *self,
    int section,
    Qt::Orientation orientation,
    int role) {
  return new QVariant(self->headerData(section, orientation, role));
}

//  int QConcatenateTablesProxyModel::columnCount(const QModelIndex &parent)
//      const
extern "C" Q_DECL_EXPORT
int ritual_ZNK28QConcatenateTablesProxyModel11columnCountERK11QModelIndex(
    const QConcatenateTablesProxyModel *self,
    const QModelIndex *parent) {
  return self->columnCount(*parent);
}

//  QStringList QConcatenateTablesProxyModel::mimeTypes() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK28QConcatenateTablesProxyModel9mimeTypesEv(
    const QConcatenateTablesProxyModel *self) {
  return new QList<QString>(self->mimeTypes());
}

//  QMimeData *QConcatenateTablesProxyModel::mimeData(const QModelIndexList
//      &indexes) const
extern "C" Q_DECL_EXPORT
QMimeData *ritual_ZNK28QConcatenateTablesProxyModel8mimeDataERK5QListI11QModelIndexE(
    const QConcatenateTablesProxyModel *self,
    const QList<QModelIndex> *indexes) {
  return self->mimeData(*indexes);
}

//  bool QConcatenateTablesProxyModel::canDropMimeData(const QMimeData *data,
//      Qt::DropAction action, int row, int column, const QModelIndex
//      &parent) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK28QConcatenateTablesProxyModel15canDropMimeDataEPK9QMimeDataN2Qt10DropActionEiiRK11QModelIndex(
    const QConcatenateTablesProxyModel *self,
    const QMimeData *data,
    Qt::DropAction action,
    int row,
    int column,
    const QModelIndex *parent) {
  return self->canDropMimeData(data, action, row, column, *parent);
}

//  bool QConcatenateTablesProxyModel::dropMimeData(const QMimeData *data,
//      Qt::DropAction action, int row, int column, const QModelIndex
//      &parent)
extern "C" Q_DECL_EXPORT
bool ritual_ZN28QConcatenateTablesProxyModel12dropMimeDataEPK9QMimeDataN2Qt10DropActionEiiRK11QModelIndex(
    QConcatenateTablesProxyModel *self,
    const QMimeData *data,
    Qt::DropAction action,
    int row,
    int column,
    const QModelIndex *parent) {
  return self->dropMimeData(data, action, row, column, *parent);
}

//  QSize QConcatenateTablesProxyModel::span(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK28QConcatenateTablesProxyModel4spanERK11QModelIndex(
    const QConcatenateTablesProxyModel *self,
    const QModelIndex *index) {
  return new QSize(self->span(*index));
}

//  QHash<int, QByteArray> QConcatenateTablesProxyModel::roleNames() const
extern "C" Q_DECL_EXPORT
QHash<int, QByteArray> *ritual_ZNK28QConcatenateTablesProxyModel9roleNamesEv(
    const QConcatenateTablesProxyModel *self) {
  return new QHash<int, QByteArray>(self->roleNames());
}

//  QConcatenateTablesProxyModelPrivate
//      *QConcatenateTablesProxyModel::d_func()
extern "C" Q_DECL_EXPORT
QConcatenateTablesProxyModelPrivate *ritual_ZN28QConcatenateTablesProxyModel6d_funcEv(
    QConcatenateTablesProxyModel *self) {
  return self->d_func();
}

//  const QConcatenateTablesProxyModelPrivate
//      *QConcatenateTablesProxyModel::d_func() const
extern "C" Q_DECL_EXPORT
const QConcatenateTablesProxyModelPrivate *ritual_ZNK28QConcatenateTablesProxyModel6d_funcEv(
    const QConcatenateTablesProxyModel *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQConcatenateTablesProxyModel, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QConcatenateTablesProxyModel(
    QConcatenateTablesProxyModel *self,
    const char *key,
    void *call) {
  return static_cast<CuteQConcatenateTablesProxyModel *>(self)->take(key, call);
}

//  the method list moc wrote for QConcatenateTablesProxyModel, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QConcatenateTablesProxyModel() {
  return &QConcatenateTablesProxyModel::staticMetaObject;
}

//  QVariant QConcatenateTablesProxyModel::data(const QModelIndex &index, int
//      role) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZNK28QConcatenateTablesProxyModel4dataERK11QModelIndexi(
    const QConcatenateTablesProxyModel *self,
    const QModelIndex *index,
    int role) {
  return new QVariant(
      self->QConcatenateTablesProxyModel::data(
          *index,
          role));
}

//  bool QConcatenateTablesProxyModel::setData(const QModelIndex &index,
//      const QVariant &value, int role)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN28QConcatenateTablesProxyModel7setDataERK11QModelIndexRK8QVarianti(
    QConcatenateTablesProxyModel *self,
    const QModelIndex *index,
    const QVariant *value,
    int role) {
  return self->QConcatenateTablesProxyModel::setData(*index, *value, role);
}

//  Qt::ItemFlags QConcatenateTablesProxyModel::flags(const QModelIndex
//      &index) const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK28QConcatenateTablesProxyModel5flagsERK11QModelIndex(
    const QConcatenateTablesProxyModel *self,
    const QModelIndex *index) {
  return static_cast<int>(
      self->QConcatenateTablesProxyModel::flags(
          *index).toInt());
}

//  QModelIndex QConcatenateTablesProxyModel::index(int row, int column,
//      const QModelIndex &parent) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_own_ZNK28QConcatenateTablesProxyModel5indexEiiRK11QModelIndex(
    const QConcatenateTablesProxyModel *self,
    int row,
    int column,
    const QModelIndex *parent) {
  return new QModelIndex(
      self->QConcatenateTablesProxyModel::index(
          row,
          column,
          *parent));
}

//  QModelIndex QConcatenateTablesProxyModel::parent(const QModelIndex
//      &index) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_own_ZNK28QConcatenateTablesProxyModel6parentERK11QModelIndex(
    const QConcatenateTablesProxyModel *self,
    const QModelIndex *index) {
  return new QModelIndex(self->QConcatenateTablesProxyModel::parent(*index));
}

//  int QConcatenateTablesProxyModel::rowCount(const QModelIndex &parent)
//      const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK28QConcatenateTablesProxyModel8rowCountERK11QModelIndex(
    const QConcatenateTablesProxyModel *self,
    const QModelIndex *parent) {
  return self->QConcatenateTablesProxyModel::rowCount(*parent);
}

//  QVariant QConcatenateTablesProxyModel::headerData(int section,
//      Qt::Orientation orientation, int role) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZNK28QConcatenateTablesProxyModel10headerDataEiN2Qt11OrientationEi(
    const QConcatenateTablesProxyModel *self,
    int section,
    Qt::Orientation orientation,
    int role) {
  return new QVariant(
      self->QConcatenateTablesProxyModel::headerData(
          section,
          orientation,
          role));
}

//  int QConcatenateTablesProxyModel::columnCount(const QModelIndex &parent)
//      const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK28QConcatenateTablesProxyModel11columnCountERK11QModelIndex(
    const QConcatenateTablesProxyModel *self,
    const QModelIndex *parent) {
  return self->QConcatenateTablesProxyModel::columnCount(*parent);
}

//  bool QConcatenateTablesProxyModel::canDropMimeData(const QMimeData *data,
//      Qt::DropAction action, int row, int column, const QModelIndex
//      &parent) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK28QConcatenateTablesProxyModel15canDropMimeDataEPK9QMimeDataN2Qt10DropActionEiiRK11QModelIndex(
    const QConcatenateTablesProxyModel *self,
    const QMimeData *data,
    Qt::DropAction action,
    int row,
    int column,
    const QModelIndex *parent) {
  return self->QConcatenateTablesProxyModel::canDropMimeData(
      data,
      action,
      row,
      column,
      *parent);
}

//  bool QConcatenateTablesProxyModel::dropMimeData(const QMimeData *data,
//      Qt::DropAction action, int row, int column, const QModelIndex
//      &parent)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN28QConcatenateTablesProxyModel12dropMimeDataEPK9QMimeDataN2Qt10DropActionEiiRK11QModelIndex(
    QConcatenateTablesProxyModel *self,
    const QMimeData *data,
    Qt::DropAction action,
    int row,
    int column,
    const QModelIndex *parent) {
  return self->QConcatenateTablesProxyModel::dropMimeData(
      data,
      action,
      row,
      column,
      *parent);
}

//  QSize QConcatenateTablesProxyModel::span(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
QSize *ritual_own_ZNK28QConcatenateTablesProxyModel4spanERK11QModelIndex(
    const QConcatenateTablesProxyModel *self,
    const QModelIndex *index) {
  return new QSize(self->QConcatenateTablesProxyModel::span(*index));
}

#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(concatenatetablesproxymodel) && QT_CONFIG(proxymodel)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(concatenatetablesproxymodel) && QT_CONFIG(proxymodel)
#if QT_CONFIG(concatenatetablesproxymodel)

//  QMap<int, QVariant> QConcatenateTablesProxyModel::itemData(const
//      QModelIndex &proxyIndex) const
extern "C" Q_DECL_EXPORT
QMap<int, QVariant> *ritual_own_ZNK28QConcatenateTablesProxyModel8itemDataERK11QModelIndex(
    const QConcatenateTablesProxyModel *self,
    const QModelIndex *proxyIndex) {
  return new QMap<int, QVariant>(
      self->QConcatenateTablesProxyModel::itemData(
          *proxyIndex));
}

//  bool QConcatenateTablesProxyModel::setItemData(const QModelIndex &index,
//      const QMap<int, QVariant> &roles)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN28QConcatenateTablesProxyModel11setItemDataERK11QModelIndexRK4QMapIi8QVariantE(
    QConcatenateTablesProxyModel *self,
    const QModelIndex *index,
    const QMap<int, QVariant> *roles) {
  return self->QConcatenateTablesProxyModel::setItemData(*index, *roles);
}

//  QStringList QConcatenateTablesProxyModel::mimeTypes() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_own_ZNK28QConcatenateTablesProxyModel9mimeTypesEv(
    const QConcatenateTablesProxyModel *self) {
  return new QList<QString>(self->QConcatenateTablesProxyModel::mimeTypes());
}

//  QMimeData *QConcatenateTablesProxyModel::mimeData(const QModelIndexList
//      &indexes) const
extern "C" Q_DECL_EXPORT
QMimeData *ritual_own_ZNK28QConcatenateTablesProxyModel8mimeDataERK5QListI11QModelIndexE(
    const QConcatenateTablesProxyModel *self,
    const QList<QModelIndex> *indexes) {
  return self->QConcatenateTablesProxyModel::mimeData(*indexes);
}

//  QHash<int, QByteArray> QConcatenateTablesProxyModel::roleNames() const
extern "C" Q_DECL_EXPORT
QHash<int, QByteArray> *ritual_own_ZNK28QConcatenateTablesProxyModel9roleNamesEv(
    const QConcatenateTablesProxyModel *self) {
  return new QHash<int, QByteArray>(
      self->QConcatenateTablesProxyModel::roleNames());
}

#endif  // QT_CONFIG(concatenatetablesproxymodel)
#endif  // QT_CONFIG(concatenatetablesproxymodel) && QT_CONFIG(proxymodel)
