//  Written by dev_tooling.RitualGenerator from the records of
//  QtLocation/6.12.0/QtLocation/private/qdeclarativeplacecontentmodel_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#include <QtLocation/6.12.0/QtLocation/private/qlocationglobal_p.h>
#include <QtLocation/QtLocation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/6.12.0/QtLocation/private/qdeclarativeplacecontentmodel_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtLocation/qplacecontent.h>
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

//  A QDeclarativePlaceContentModel that Python can take functions over in. Every QDeclarativePlaceContentModel
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(itemmodel)
typedef int (*CuteQDeclarativePlaceContentModelCall0)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QVariant * (*CuteQDeclarativePlaceContentModelCall1)(const void *, const QModelIndex *, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QHash<int, QByteArray> * (*CuteQDeclarativePlaceContentModelCall2)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQDeclarativePlaceContentModelCall3)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQDeclarativePlaceContentModelCall4)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
typedef void (*CuteQDeclarativePlaceContentModelCall5)(const void *, int *);
typedef void (*CuteQDeclarativePlaceContentModelCall6)(const void *, int *);
#if QT_CONFIG(itemmodel)
typedef const QModelIndex * (*CuteQDeclarativePlaceContentModelCall7)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QModelIndex * (*CuteQDeclarativePlaceContentModelCall8)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQDeclarativePlaceContentModelCall9)(const void *, const QMimeData *, int, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef int (*CuteQDeclarativePlaceContentModelCall10)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QModelIndex * (*CuteQDeclarativePlaceContentModelCall11)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef int (*CuteQDeclarativePlaceContentModelCall12)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQDeclarativePlaceContentModelCall13)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQDeclarativePlaceContentModelCall14)(const void *, const QModelIndex *, const QVariant *, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QVariant * (*CuteQDeclarativePlaceContentModelCall15)(const void *, int, int, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQDeclarativePlaceContentModelCall16)(const void *, int, int, const QVariant *, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QMap<int, QVariant> * (*CuteQDeclarativePlaceContentModelCall17)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQDeclarativePlaceContentModelCall18)(const void *, const QModelIndex *, const QMap<int, QVariant> *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQDeclarativePlaceContentModelCall19)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QList<QString> * (*CuteQDeclarativePlaceContentModelCall20)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void * (*CuteQDeclarativePlaceContentModelCall21)(const void *, const QList<QModelIndex> *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQDeclarativePlaceContentModelCall22)(const void *, const QMimeData *, int, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef int (*CuteQDeclarativePlaceContentModelCall23)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef int (*CuteQDeclarativePlaceContentModelCall24)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQDeclarativePlaceContentModelCall25)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQDeclarativePlaceContentModelCall26)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQDeclarativePlaceContentModelCall27)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQDeclarativePlaceContentModelCall28)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQDeclarativePlaceContentModelCall29)(const void *, const QModelIndex *, int, int, const QModelIndex *, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQDeclarativePlaceContentModelCall30)(const void *, const QModelIndex *, int, int, const QModelIndex *, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQDeclarativePlaceContentModelCall31)(const void *, int, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QModelIndex * (*CuteQDeclarativePlaceContentModelCall32)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QList<QModelIndex> * (*CuteQDeclarativePlaceContentModelCall33)(const void *, const QModelIndex *, int, const QVariant *, int, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QSize * (*CuteQDeclarativePlaceContentModelCall34)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQDeclarativePlaceContentModelCall35)(const void *, const QModelIndex *, const QModelRoleDataSpan *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQDeclarativePlaceContentModelCall36)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQDeclarativePlaceContentModelCall37)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQDeclarativePlaceContentModelCall38)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQDeclarativePlaceContentModelCall39)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQDeclarativePlaceContentModelCall40)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDeclarativePlaceContentModelCall41)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDeclarativePlaceContentModelCall42)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDeclarativePlaceContentModelCall43)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDeclarativePlaceContentModelCall44)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDeclarativePlaceContentModelCall45)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQDeclarativePlaceContentModel : public QDeclarativePlaceContentModel {
public:
  using QDeclarativePlaceContentModel::QDeclarativePlaceContentModel;
  void *taken[46] = {};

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
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel12canFetchMoreERK11QModelIndex")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel9fetchMoreERK11QModelIndex")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN16QQmlParserStatus10classBeginEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQmlParserStatus17componentCompleteEv")) {
      taken[6] = call;
      return true;
    }
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel5indexEiiRK11QModelIndex")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel7siblingEiiRK11QModelIndex")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel12dropMimeDataEPK9QMimeDataN2Qt10DropActionEiiRK11QModelIndex")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel5flagsERK11QModelIndex")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel6parentERK11QModelIndex")) {
      taken[11] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel11columnCountERK11QModelIndex")) {
      taken[12] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel11hasChildrenERK11QModelIndex")) {
      taken[13] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel7setDataERK11QModelIndexRK8QVarianti")) {
      taken[14] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel10headerDataEiN2Qt11OrientationEi")) {
      taken[15] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel13setHeaderDataEiN2Qt11OrientationERK8QVarianti")) {
      taken[16] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel8itemDataERK11QModelIndex")) {
      taken[17] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel11setItemDataERK11QModelIndexRK4QMapIi8QVariantE")) {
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
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel9mimeTypesEv")) {
      taken[20] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel8mimeDataERK5QListI11QModelIndexE")) {
      taken[21] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel15canDropMimeDataEPK9QMimeDataN2Qt10DropActionEiiRK11QModelIndex")) {
      taken[22] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel20supportedDropActionsEv")) {
      taken[23] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel20supportedDragActionsEv")) {
      taken[24] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel10insertRowsEiiRK11QModelIndex")) {
      taken[25] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel13insertColumnsEiiRK11QModelIndex")) {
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
    if (!std::strcmp(key, "_ZN18QAbstractItemModel13removeColumnsEiiRK11QModelIndex")) {
      taken[28] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel8moveRowsERK11QModelIndexiiS2_i")) {
      taken[29] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel11moveColumnsERK11QModelIndexiiS2_i")) {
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
  //  int QDeclarativePlaceContentModel::rowCount(const QModelIndex
  //      &parent) const
  int rowCount(const QModelIndex &parent) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQDeclarativePlaceContentModelCall0 cuteCall = reinterpret_cast<CuteQDeclarativePlaceContentModelCall0>(taken[0]);
      int cuteGiven = cuteCall(this, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QDeclarativePlaceContentModel::rowCount(parent);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QVariant QDeclarativePlaceContentModel::data(const QModelIndex
  //      &index, int role) const
  QVariant data(const QModelIndex &index, int role) const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQDeclarativePlaceContentModelCall1 cuteCall = reinterpret_cast<CuteQDeclarativePlaceContentModelCall1>(taken[1]);
      const QVariant * cuteGiven = cuteCall(this, &index, role, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QDeclarativePlaceContentModel::data(index, role);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QHash<int, QByteArray> QDeclarativePlaceContentModel::roleNames()
  //      const
  QHash<int, QByteArray> roleNames() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQDeclarativePlaceContentModelCall2 cuteCall = reinterpret_cast<CuteQDeclarativePlaceContentModelCall2>(taken[2]);
      const QHash<int, QByteArray> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QDeclarativePlaceContentModel::roleNames();
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  bool QDeclarativePlaceContentModel::canFetchMore(const QModelIndex
  //      &parent) const
  bool canFetchMore(const QModelIndex &parent) const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQDeclarativePlaceContentModelCall3 cuteCall = reinterpret_cast<CuteQDeclarativePlaceContentModelCall3>(taken[3]);
      bool cuteGiven = cuteCall(this, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QDeclarativePlaceContentModel::canFetchMore(parent);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  void QDeclarativePlaceContentModel::fetchMore(const QModelIndex
  //      &parent)
  void fetchMore(const QModelIndex &parent) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQDeclarativePlaceContentModelCall4 cuteCall = reinterpret_cast<CuteQDeclarativePlaceContentModelCall4>(taken[4]);
      cuteCall(this, &parent, &cuteHandled);
      if (cuteHandled) return;
    }
    QDeclarativePlaceContentModel::fetchMore(parent);
  }
#endif  // QT_CONFIG(itemmodel)

  //  void QDeclarativePlaceContentModel::classBegin()
  void classBegin() override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQDeclarativePlaceContentModelCall5 cuteCall = reinterpret_cast<CuteQDeclarativePlaceContentModelCall5>(taken[5]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QDeclarativePlaceContentModel::classBegin();
  }

  //  void QDeclarativePlaceContentModel::componentComplete()
  void componentComplete() override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQDeclarativePlaceContentModelCall6 cuteCall = reinterpret_cast<CuteQDeclarativePlaceContentModelCall6>(taken[6]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QDeclarativePlaceContentModel::componentComplete();
  }

#if QT_CONFIG(itemmodel)
  //  QModelIndex QAbstractListModel::index(int row, int column, const
  //      QModelIndex &parent) const
  QModelIndex index(
      int row,
      int column,
      const QModelIndex &parent) const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQDeclarativePlaceContentModelCall7 cuteCall = reinterpret_cast<CuteQDeclarativePlaceContentModelCall7>(taken[7]);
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
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQDeclarativePlaceContentModelCall8 cuteCall = reinterpret_cast<CuteQDeclarativePlaceContentModelCall8>(taken[8]);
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
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQDeclarativePlaceContentModelCall9 cuteCall = reinterpret_cast<CuteQDeclarativePlaceContentModelCall9>(taken[9]);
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
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQDeclarativePlaceContentModelCall10 cuteCall = reinterpret_cast<CuteQDeclarativePlaceContentModelCall10>(taken[10]);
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
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQDeclarativePlaceContentModelCall11 cuteCall = reinterpret_cast<CuteQDeclarativePlaceContentModelCall11>(taken[11]);
      const QModelIndex * cuteGiven = cuteCall(this, &child, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractListModel::parent(child);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  int QAbstractListModel::columnCount(const QModelIndex &parent) const
  int columnCount(const QModelIndex &parent) const override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQDeclarativePlaceContentModelCall12 cuteCall = reinterpret_cast<CuteQDeclarativePlaceContentModelCall12>(taken[12]);
      int cuteGiven = cuteCall(this, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractListModel::columnCount(parent);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  bool QAbstractListModel::hasChildren(const QModelIndex &parent) const
  bool hasChildren(const QModelIndex &parent) const override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQDeclarativePlaceContentModelCall13 cuteCall = reinterpret_cast<CuteQDeclarativePlaceContentModelCall13>(taken[13]);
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
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQDeclarativePlaceContentModelCall14 cuteCall = reinterpret_cast<CuteQDeclarativePlaceContentModelCall14>(taken[14]);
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
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQDeclarativePlaceContentModelCall15 cuteCall = reinterpret_cast<CuteQDeclarativePlaceContentModelCall15>(taken[15]);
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
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQDeclarativePlaceContentModelCall16 cuteCall = reinterpret_cast<CuteQDeclarativePlaceContentModelCall16>(taken[16]);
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
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQDeclarativePlaceContentModelCall17 cuteCall = reinterpret_cast<CuteQDeclarativePlaceContentModelCall17>(taken[17]);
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
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQDeclarativePlaceContentModelCall18 cuteCall = reinterpret_cast<CuteQDeclarativePlaceContentModelCall18>(taken[18]);
      bool cuteGiven = cuteCall(this, &index, &roles, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::setItemData(index, roles);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  bool QAbstractItemModel::clearItemData(const QModelIndex &index)
  bool clearItemData(const QModelIndex &index) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQDeclarativePlaceContentModelCall19 cuteCall = reinterpret_cast<CuteQDeclarativePlaceContentModelCall19>(taken[19]);
      bool cuteGiven = cuteCall(this, &index, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::clearItemData(index);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QStringList QAbstractItemModel::mimeTypes() const
  QStringList mimeTypes() const override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQDeclarativePlaceContentModelCall20 cuteCall = reinterpret_cast<CuteQDeclarativePlaceContentModelCall20>(taken[20]);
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
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQDeclarativePlaceContentModelCall21 cuteCall = reinterpret_cast<CuteQDeclarativePlaceContentModelCall21>(taken[21]);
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
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQDeclarativePlaceContentModelCall22 cuteCall = reinterpret_cast<CuteQDeclarativePlaceContentModelCall22>(taken[22]);
      bool cuteGiven = cuteCall(this, data, static_cast<int>(action), row, column, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::canDropMimeData(data, action, row, column, parent);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  Qt::DropActions QAbstractItemModel::supportedDropActions() const
  Qt::DropActions supportedDropActions() const override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQDeclarativePlaceContentModelCall23 cuteCall = reinterpret_cast<CuteQDeclarativePlaceContentModelCall23>(taken[23]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return QFlags<Qt::DropAction>::fromInt(cuteGiven);
    }
    return QAbstractItemModel::supportedDropActions();
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  Qt::DropActions QAbstractItemModel::supportedDragActions() const
  Qt::DropActions supportedDragActions() const override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQDeclarativePlaceContentModelCall24 cuteCall = reinterpret_cast<CuteQDeclarativePlaceContentModelCall24>(taken[24]);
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
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQDeclarativePlaceContentModelCall25 cuteCall = reinterpret_cast<CuteQDeclarativePlaceContentModelCall25>(taken[25]);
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
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQDeclarativePlaceContentModelCall26 cuteCall = reinterpret_cast<CuteQDeclarativePlaceContentModelCall26>(taken[26]);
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
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQDeclarativePlaceContentModelCall27 cuteCall = reinterpret_cast<CuteQDeclarativePlaceContentModelCall27>(taken[27]);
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
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQDeclarativePlaceContentModelCall28 cuteCall = reinterpret_cast<CuteQDeclarativePlaceContentModelCall28>(taken[28]);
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
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQDeclarativePlaceContentModelCall29 cuteCall = reinterpret_cast<CuteQDeclarativePlaceContentModelCall29>(taken[29]);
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
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQDeclarativePlaceContentModelCall30 cuteCall = reinterpret_cast<CuteQDeclarativePlaceContentModelCall30>(taken[30]);
      bool cuteGiven = cuteCall(this, &sourceParent, sourceColumn, count, &destinationParent, destinationChild, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::moveColumns(sourceParent, sourceColumn, count, destinationParent, destinationChild);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  void QAbstractItemModel::sort(int column, Qt::SortOrder order)
  void sort(int column, Qt::SortOrder order) override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQDeclarativePlaceContentModelCall31 cuteCall = reinterpret_cast<CuteQDeclarativePlaceContentModelCall31>(taken[31]);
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
      CuteQDeclarativePlaceContentModelCall32 cuteCall = reinterpret_cast<CuteQDeclarativePlaceContentModelCall32>(taken[32]);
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
      CuteQDeclarativePlaceContentModelCall33 cuteCall = reinterpret_cast<CuteQDeclarativePlaceContentModelCall33>(taken[33]);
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
      CuteQDeclarativePlaceContentModelCall34 cuteCall = reinterpret_cast<CuteQDeclarativePlaceContentModelCall34>(taken[34]);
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
      CuteQDeclarativePlaceContentModelCall35 cuteCall = reinterpret_cast<CuteQDeclarativePlaceContentModelCall35>(taken[35]);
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
      CuteQDeclarativePlaceContentModelCall36 cuteCall = reinterpret_cast<CuteQDeclarativePlaceContentModelCall36>(taken[36]);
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
      CuteQDeclarativePlaceContentModelCall37 cuteCall = reinterpret_cast<CuteQDeclarativePlaceContentModelCall37>(taken[37]);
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
      CuteQDeclarativePlaceContentModelCall38 cuteCall = reinterpret_cast<CuteQDeclarativePlaceContentModelCall38>(taken[38]);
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
      CuteQDeclarativePlaceContentModelCall39 cuteCall = reinterpret_cast<CuteQDeclarativePlaceContentModelCall39>(taken[39]);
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
      CuteQDeclarativePlaceContentModelCall40 cuteCall = reinterpret_cast<CuteQDeclarativePlaceContentModelCall40>(taken[40]);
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
      CuteQDeclarativePlaceContentModelCall41 cuteCall = reinterpret_cast<CuteQDeclarativePlaceContentModelCall41>(taken[41]);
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
      CuteQDeclarativePlaceContentModelCall42 cuteCall = reinterpret_cast<CuteQDeclarativePlaceContentModelCall42>(taken[42]);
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
      CuteQDeclarativePlaceContentModelCall43 cuteCall = reinterpret_cast<CuteQDeclarativePlaceContentModelCall43>(taken[43]);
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
      CuteQDeclarativePlaceContentModelCall44 cuteCall = reinterpret_cast<CuteQDeclarativePlaceContentModelCall44>(taken[44]);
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
      CuteQDeclarativePlaceContentModelCall45 cuteCall = reinterpret_cast<CuteQDeclarativePlaceContentModelCall45>(taken[45]);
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
    return cuteClassMeta ? cuteClassMeta : QDeclarativePlaceContentModel::metaObject();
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
    return QDeclarativePlaceContentModel::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QDeclarativePlaceContentModel::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK29QDeclarativePlaceContentModel10metaObjectEv(
    const QDeclarativePlaceContentModel *self) {
  return self->metaObject();
}

//  void *QDeclarativePlaceContentModel::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN29QDeclarativePlaceContentModel11qt_metacastEPKc(
    QDeclarativePlaceContentModel *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QDeclarativePlaceContentModel::qt_metacall(QMetaObject::Call a0, int
//      a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN29QDeclarativePlaceContentModel11qt_metacallEN11QMetaObject4CallEiPPv(
    QDeclarativePlaceContentModel *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QDeclarativePlaceContentModel::tr(const char *s, const char *c,
//      int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN29QDeclarativePlaceContentModel2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QDeclarativePlaceContentModel::tr(s, c, n));
}

//  QDeclarativePlaceContentModel::QDeclarativePlaceContentModel(QPlaceConten
//      t::Type type, QObject *parent)
extern "C" Q_DECL_EXPORT
QDeclarativePlaceContentModel *ritual_ZN29QDeclarativePlaceContentModelC1EN13QPlaceContent4TypeEP7QObject(
    QPlaceContent::Type type,
    QObject *parent) {
  return new CuteQDeclarativePlaceContentModel(type, parent);
}

//  QDeclarativePlaceContentModel::~QDeclarativePlaceContentModel()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QDeclarativePlaceContentModelD1Ev(
    QDeclarativePlaceContentModel *self) {
  delete self;
}

//  QDeclarativePlace *QDeclarativePlaceContentModel::place() const
extern "C" Q_DECL_EXPORT
QDeclarativePlace *ritual_ZNK29QDeclarativePlaceContentModel5placeEv(
    const QDeclarativePlaceContentModel *self) {
  return self->place();
}

//  void QDeclarativePlaceContentModel::setPlace(QDeclarativePlace *place)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QDeclarativePlaceContentModel8setPlaceEP17QDeclarativePlace(
    QDeclarativePlaceContentModel *self,
    QDeclarativePlace *place) {
  self->setPlace(place);
}

//  int QDeclarativePlaceContentModel::batchSize() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK29QDeclarativePlaceContentModel9batchSizeEv(
    const QDeclarativePlaceContentModel *self) {
  return self->batchSize();
}

//  void QDeclarativePlaceContentModel::setBatchSize(int batchSize)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QDeclarativePlaceContentModel12setBatchSizeEi(
    QDeclarativePlaceContentModel *self,
    int batchSize) {
  self->setBatchSize(batchSize);
}

//  int QDeclarativePlaceContentModel::totalCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK29QDeclarativePlaceContentModel10totalCountEv(
    const QDeclarativePlaceContentModel *self) {
  return self->totalCount();
}

//  void QDeclarativePlaceContentModel::clearData()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QDeclarativePlaceContentModel9clearDataEv(
    QDeclarativePlaceContentModel *self) {
  self->clearData();
}

//  void QDeclarativePlaceContentModel::initializeCollection(int totalCount,
//      const QPlaceContent::Collection &collection)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QDeclarativePlaceContentModel20initializeCollectionEiRK4QMapIi13QPlaceContentE(
    QDeclarativePlaceContentModel *self,
    int totalCount,
    const QMap<int, QPlaceContent> *collection) {
  self->initializeCollection(totalCount, *collection);
}

//  int QDeclarativePlaceContentModel::rowCount(const QModelIndex &parent)
//      const
extern "C" Q_DECL_EXPORT
int ritual_ZNK29QDeclarativePlaceContentModel8rowCountERK11QModelIndex(
    const QDeclarativePlaceContentModel *self,
    const QModelIndex *parent) {
  return self->rowCount(*parent);
}

//  QVariant QDeclarativePlaceContentModel::data(const QModelIndex &index,
//      int role) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK29QDeclarativePlaceContentModel4dataERK11QModelIndexi(
    const QDeclarativePlaceContentModel *self,
    const QModelIndex *index,
    int role) {
  return new QVariant(self->data(*index, role));
}

//  QHash<int, QByteArray> QDeclarativePlaceContentModel::roleNames() const
extern "C" Q_DECL_EXPORT
QHash<int, QByteArray> *ritual_ZNK29QDeclarativePlaceContentModel9roleNamesEv(
    const QDeclarativePlaceContentModel *self) {
  return new QHash<int, QByteArray>(self->roleNames());
}

//  bool QDeclarativePlaceContentModel::canFetchMore(const QModelIndex
//      &parent) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK29QDeclarativePlaceContentModel12canFetchMoreERK11QModelIndex(
    const QDeclarativePlaceContentModel *self,
    const QModelIndex *parent) {
  return self->canFetchMore(*parent);
}

//  void QDeclarativePlaceContentModel::fetchMore(const QModelIndex &parent)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QDeclarativePlaceContentModel9fetchMoreERK11QModelIndex(
    QDeclarativePlaceContentModel *self,
    const QModelIndex *parent) {
  self->fetchMore(*parent);
}

//  void QDeclarativePlaceContentModel::classBegin()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QDeclarativePlaceContentModel10classBeginEv(
    QDeclarativePlaceContentModel *self) {
  self->classBegin();
}

//  void QDeclarativePlaceContentModel::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QDeclarativePlaceContentModel17componentCompleteEv(
    QDeclarativePlaceContentModel *self) {
  self->componentComplete();
}

//  void QDeclarativePlaceContentModel::placeChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QDeclarativePlaceContentModel12placeChangedEv(
    QDeclarativePlaceContentModel *self) {
  self->placeChanged();
}

//  void QDeclarativePlaceContentModel::batchSizeChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QDeclarativePlaceContentModel16batchSizeChangedEv(
    QDeclarativePlaceContentModel *self) {
  self->batchSizeChanged();
}

//  void QDeclarativePlaceContentModel::totalCountChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QDeclarativePlaceContentModel17totalCountChangedEv(
    QDeclarativePlaceContentModel *self) {
  self->totalCountChanged();
}

//  void QDeclarativePlaceContentModel::fetchFinished()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QDeclarativePlaceContentModel13fetchFinishedEv(
    QDeclarativePlaceContentModel *self) {
  self->fetchFinished();
}

//  QDeclarativePlaceContentModel as the QQmlParserStatus it is built on
extern "C" Q_DECL_EXPORT
QQmlParserStatus *ritual_cast_QDeclarativePlaceContentModel_QQmlParserStatus(
    QDeclarativePlaceContentModel *self) {
  return static_cast<QQmlParserStatus *>(self);
}

//  a Python function taken by a CuteQDeclarativePlaceContentModel, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QDeclarativePlaceContentModel(
    QDeclarativePlaceContentModel *self,
    const char *key,
    void *call) {
  return static_cast<CuteQDeclarativePlaceContentModel *>(self)->take(key, call);
}

//  the method list moc wrote for QDeclarativePlaceContentModel, for the
//      extra method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QDeclarativePlaceContentModel() {
  return &QDeclarativePlaceContentModel::staticMetaObject;
}

//  int QDeclarativePlaceContentModel::rowCount(const QModelIndex &parent)
//      const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK29QDeclarativePlaceContentModel8rowCountERK11QModelIndex(
    const QDeclarativePlaceContentModel *self,
    const QModelIndex *parent) {
  return self->QDeclarativePlaceContentModel::rowCount(*parent);
}

//  QVariant QDeclarativePlaceContentModel::data(const QModelIndex &index,
//      int role) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZNK29QDeclarativePlaceContentModel4dataERK11QModelIndexi(
    const QDeclarativePlaceContentModel *self,
    const QModelIndex *index,
    int role) {
  return new QVariant(
      self->QDeclarativePlaceContentModel::data(
          *index,
          role));
}

//  bool QDeclarativePlaceContentModel::canFetchMore(const QModelIndex
//      &parent) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK29QDeclarativePlaceContentModel12canFetchMoreERK11QModelIndex(
    const QDeclarativePlaceContentModel *self,
    const QModelIndex *parent) {
  return self->QDeclarativePlaceContentModel::canFetchMore(*parent);
}

//  void QDeclarativePlaceContentModel::fetchMore(const QModelIndex &parent)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN29QDeclarativePlaceContentModel9fetchMoreERK11QModelIndex(
    QDeclarativePlaceContentModel *self,
    const QModelIndex *parent) {
  self->QDeclarativePlaceContentModel::fetchMore(*parent);
}

//  void QDeclarativePlaceContentModel::classBegin()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN29QDeclarativePlaceContentModel10classBeginEv(
    QDeclarativePlaceContentModel *self) {
  self->QDeclarativePlaceContentModel::classBegin();
}

//  void QDeclarativePlaceContentModel::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN29QDeclarativePlaceContentModel17componentCompleteEv(
    QDeclarativePlaceContentModel *self) {
  self->QDeclarativePlaceContentModel::componentComplete();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtLocation/qplacesupplier.h>
#include <QtLocation/qplaceuser.h>
#include <QtLocation/qplacecontentrequest.h>

//  reads the data member QPlaceContent::Collection
//      QDeclarativePlaceContentModel::m_content
extern "C" Q_DECL_EXPORT
QMap<int, QPlaceContent> *ritual_get_29QDeclarativePlaceContentModel9m_content(
    QDeclarativePlaceContentModel *self) {
  return &self->m_content;
}

//  writes the data member QPlaceContent::Collection
//      QDeclarativePlaceContentModel::m_content
extern "C" Q_DECL_EXPORT
void ritual_set_29QDeclarativePlaceContentModel9m_content(
    QDeclarativePlaceContentModel *self,
    const QMap<int, QPlaceContent> *value) {
  self->m_content = *value;
}

//  reads the data member QMap<QString, QPlaceSupplier>
//      QDeclarativePlaceContentModel::m_suppliers
extern "C" Q_DECL_EXPORT
QMap<QString, QPlaceSupplier> *ritual_get_29QDeclarativePlaceContentModel11m_suppliers(
    QDeclarativePlaceContentModel *self) {
  return &self->m_suppliers;
}

//  writes the data member QMap<QString, QPlaceSupplier>
//      QDeclarativePlaceContentModel::m_suppliers
extern "C" Q_DECL_EXPORT
void ritual_set_29QDeclarativePlaceContentModel11m_suppliers(
    QDeclarativePlaceContentModel *self,
    const QMap<QString, QPlaceSupplier> *value) {
  self->m_suppliers = *value;
}

//  reads the data member QMap<QString, QPlaceUser>
//      QDeclarativePlaceContentModel::m_users
extern "C" Q_DECL_EXPORT
QMap<QString, QPlaceUser> *ritual_get_29QDeclarativePlaceContentModel7m_users(
    QDeclarativePlaceContentModel *self) {
  return &self->m_users;
}

//  writes the data member QMap<QString, QPlaceUser>
//      QDeclarativePlaceContentModel::m_users
extern "C" Q_DECL_EXPORT
void ritual_set_29QDeclarativePlaceContentModel7m_users(
    QDeclarativePlaceContentModel *self,
    const QMap<QString, QPlaceUser> *value) {
  self->m_users = *value;
}

//  reads the data member QDeclarativePlace *
//      QDeclarativePlaceContentModel::m_place
extern "C" Q_DECL_EXPORT
QDeclarativePlace *ritual_get_29QDeclarativePlaceContentModel7m_place(
    QDeclarativePlaceContentModel *self) {
  return self->m_place;
}

//  writes the data member QDeclarativePlace *
//      QDeclarativePlaceContentModel::m_place
extern "C" Q_DECL_EXPORT
void ritual_set_29QDeclarativePlaceContentModel7m_place(
    QDeclarativePlaceContentModel *self,
    QDeclarativePlace *value) {
  self->m_place = value;
}

//  reads the data member QPlaceContent::Type
//      QDeclarativePlaceContentModel::m_type
extern "C" Q_DECL_EXPORT
QPlaceContent::Type ritual_get_29QDeclarativePlaceContentModel6m_type(
    QDeclarativePlaceContentModel *self) {
  return self->m_type;
}

//  writes the data member QPlaceContent::Type
//      QDeclarativePlaceContentModel::m_type
extern "C" Q_DECL_EXPORT
void ritual_set_29QDeclarativePlaceContentModel6m_type(
    QDeclarativePlaceContentModel *self,
    QPlaceContent::Type value) {
  self->m_type = value;
}

//  reads the data member int QDeclarativePlaceContentModel::m_batchSize
extern "C" Q_DECL_EXPORT
int ritual_get_29QDeclarativePlaceContentModel11m_batchSize(
    QDeclarativePlaceContentModel *self) {
  return self->m_batchSize;
}

//  writes the data member int QDeclarativePlaceContentModel::m_batchSize
extern "C" Q_DECL_EXPORT
void ritual_set_29QDeclarativePlaceContentModel11m_batchSize(
    QDeclarativePlaceContentModel *self,
    int value) {
  self->m_batchSize = value;
}

//  reads the data member int QDeclarativePlaceContentModel::m_contentCount
extern "C" Q_DECL_EXPORT
int ritual_get_29QDeclarativePlaceContentModel14m_contentCount(
    QDeclarativePlaceContentModel *self) {
  return self->m_contentCount;
}

//  writes the data member int QDeclarativePlaceContentModel::m_contentCount
extern "C" Q_DECL_EXPORT
void ritual_set_29QDeclarativePlaceContentModel14m_contentCount(
    QDeclarativePlaceContentModel *self,
    int value) {
  self->m_contentCount = value;
}

//  reads the data member QPlaceContentReply *
//      QDeclarativePlaceContentModel::m_reply
extern "C" Q_DECL_EXPORT
QPlaceContentReply *ritual_get_29QDeclarativePlaceContentModel7m_reply(
    QDeclarativePlaceContentModel *self) {
  return self->m_reply;
}

//  writes the data member QPlaceContentReply *
//      QDeclarativePlaceContentModel::m_reply
extern "C" Q_DECL_EXPORT
void ritual_set_29QDeclarativePlaceContentModel7m_reply(
    QDeclarativePlaceContentModel *self,
    QPlaceContentReply *value) {
  self->m_reply = value;
}

//  reads the data member QPlaceContentRequest
//      QDeclarativePlaceContentModel::m_nextRequest
extern "C" Q_DECL_EXPORT
QPlaceContentRequest *ritual_get_29QDeclarativePlaceContentModel13m_nextRequest(
    QDeclarativePlaceContentModel *self) {
  return &self->m_nextRequest;
}

//  writes the data member QPlaceContentRequest
//      QDeclarativePlaceContentModel::m_nextRequest
extern "C" Q_DECL_EXPORT
void ritual_set_29QDeclarativePlaceContentModel13m_nextRequest(
    QDeclarativePlaceContentModel *self,
    const QPlaceContentRequest *value) {
  self->m_nextRequest = *value;
}

//  reads the data member bool QDeclarativePlaceContentModel::m_complete
extern "C" Q_DECL_EXPORT
bool ritual_get_29QDeclarativePlaceContentModel10m_complete(
    QDeclarativePlaceContentModel *self) {
  return self->m_complete;
}

//  writes the data member bool QDeclarativePlaceContentModel::m_complete
extern "C" Q_DECL_EXPORT
void ritual_set_29QDeclarativePlaceContentModel10m_complete(
    QDeclarativePlaceContentModel *self,
    bool value) {
  self->m_complete = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QHash<int, QByteArray> QDeclarativePlaceContentModel::roleNames() const
extern "C" Q_DECL_EXPORT
QHash<int, QByteArray> *ritual_own_ZNK29QDeclarativePlaceContentModel9roleNamesEv(
    const QDeclarativePlaceContentModel *self) {
  return new QHash<int, QByteArray>(
      self->QDeclarativePlaceContentModel::roleNames());
}
