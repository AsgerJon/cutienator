//  Written by dev_tooling.RitualGenerator from the records of QtLocation/6.1
//  2.0/QtLocation/private/qdeclarativesupportedcategoriesmodel_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#include <QtLocation/6.12.0/QtLocation/private/qlocationglobal_p.h>
#include <QtLocation/QtLocation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/6.12.0/QtLocation/private/qdeclarativesupportedcategoriesmodel_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#if QT_CONFIG(itemmodel)
#include <QtCore/qabstractitemmodel.h>
#endif
#include <QtCore/qvariant.h>
#include <QtCore/qbytearray.h>
#include <QtLocation/qplacecategory.h>
#include <QtCore/qsize.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>
#include <cstring>

//  A QDeclarativeSupportedCategoriesModel that Python can take functions over in. Every QDeclarativeSupportedCategoriesModel
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQDeclarativeSupportedCategoriesModelCall0)(const void *, int *);
typedef void (*CuteQDeclarativeSupportedCategoriesModelCall1)(const void *, int *);
#if QT_CONFIG(itemmodel)
typedef int (*CuteQDeclarativeSupportedCategoriesModelCall2)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef int (*CuteQDeclarativeSupportedCategoriesModelCall3)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QModelIndex * (*CuteQDeclarativeSupportedCategoriesModelCall4)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QModelIndex * (*CuteQDeclarativeSupportedCategoriesModelCall5)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QVariant * (*CuteQDeclarativeSupportedCategoriesModelCall6)(const void *, const QModelIndex *, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QHash<int, QByteArray> * (*CuteQDeclarativeSupportedCategoriesModelCall7)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QModelIndex * (*CuteQDeclarativeSupportedCategoriesModelCall8)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQDeclarativeSupportedCategoriesModelCall9)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQDeclarativeSupportedCategoriesModelCall10)(const void *, const QModelIndex *, const QVariant *, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QVariant * (*CuteQDeclarativeSupportedCategoriesModelCall11)(const void *, int, int, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQDeclarativeSupportedCategoriesModelCall12)(const void *, int, int, const QVariant *, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QMap<int, QVariant> * (*CuteQDeclarativeSupportedCategoriesModelCall13)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQDeclarativeSupportedCategoriesModelCall14)(const void *, const QModelIndex *, const QMap<int, QVariant> *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQDeclarativeSupportedCategoriesModelCall15)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QList<QString> * (*CuteQDeclarativeSupportedCategoriesModelCall16)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void * (*CuteQDeclarativeSupportedCategoriesModelCall17)(const void *, const QList<QModelIndex> *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQDeclarativeSupportedCategoriesModelCall18)(const void *, const QMimeData *, int, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQDeclarativeSupportedCategoriesModelCall19)(const void *, const QMimeData *, int, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef int (*CuteQDeclarativeSupportedCategoriesModelCall20)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef int (*CuteQDeclarativeSupportedCategoriesModelCall21)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQDeclarativeSupportedCategoriesModelCall22)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQDeclarativeSupportedCategoriesModelCall23)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQDeclarativeSupportedCategoriesModelCall24)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQDeclarativeSupportedCategoriesModelCall25)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQDeclarativeSupportedCategoriesModelCall26)(const void *, const QModelIndex *, int, int, const QModelIndex *, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQDeclarativeSupportedCategoriesModelCall27)(const void *, const QModelIndex *, int, int, const QModelIndex *, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQDeclarativeSupportedCategoriesModelCall28)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQDeclarativeSupportedCategoriesModelCall29)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef int (*CuteQDeclarativeSupportedCategoriesModelCall30)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQDeclarativeSupportedCategoriesModelCall31)(const void *, int, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QModelIndex * (*CuteQDeclarativeSupportedCategoriesModelCall32)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QList<QModelIndex> * (*CuteQDeclarativeSupportedCategoriesModelCall33)(const void *, const QModelIndex *, int, const QVariant *, int, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QSize * (*CuteQDeclarativeSupportedCategoriesModelCall34)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQDeclarativeSupportedCategoriesModelCall35)(const void *, const QModelIndex *, const QModelRoleDataSpan *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQDeclarativeSupportedCategoriesModelCall36)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQDeclarativeSupportedCategoriesModelCall37)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQDeclarativeSupportedCategoriesModelCall38)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQDeclarativeSupportedCategoriesModelCall39)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQDeclarativeSupportedCategoriesModelCall40)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDeclarativeSupportedCategoriesModelCall41)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDeclarativeSupportedCategoriesModelCall42)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDeclarativeSupportedCategoriesModelCall43)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDeclarativeSupportedCategoriesModelCall44)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDeclarativeSupportedCategoriesModelCall45)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQDeclarativeSupportedCategoriesModel : public QDeclarativeSupportedCategoriesModel {
public:
  using QDeclarativeSupportedCategoriesModel::QDeclarativeSupportedCategoriesModel;
  void *taken[46] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN16QQmlParserStatus10classBeginEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQmlParserStatus17componentCompleteEv")) {
      taken[1] = call;
      return true;
    }
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel8rowCountERK11QModelIndex")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel11columnCountERK11QModelIndex")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel5indexEiiRK11QModelIndex")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel6parentERK11QModelIndex")) {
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
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel9roleNamesEv")) {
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
    if (!std::strcmp(key, "_ZN18QAbstractItemModel12dropMimeDataEPK9QMimeDataN2Qt10DropActionEiiRK11QModelIndex")) {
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
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel5flagsERK11QModelIndex")) {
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

  //  void QDeclarativeSupportedCategoriesModel::classBegin()
  void classBegin() override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQDeclarativeSupportedCategoriesModelCall0 cuteCall = reinterpret_cast<CuteQDeclarativeSupportedCategoriesModelCall0>(taken[0]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QDeclarativeSupportedCategoriesModel::classBegin();
  }

  //  void QDeclarativeSupportedCategoriesModel::componentComplete()
  void componentComplete() override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQDeclarativeSupportedCategoriesModelCall1 cuteCall = reinterpret_cast<CuteQDeclarativeSupportedCategoriesModelCall1>(taken[1]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QDeclarativeSupportedCategoriesModel::componentComplete();
  }

#if QT_CONFIG(itemmodel)
  //  int QDeclarativeSupportedCategoriesModel::rowCount(const QModelIndex
  //      &parent) const
  int rowCount(const QModelIndex &parent) const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQDeclarativeSupportedCategoriesModelCall2 cuteCall = reinterpret_cast<CuteQDeclarativeSupportedCategoriesModelCall2>(taken[2]);
      int cuteGiven = cuteCall(this, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QDeclarativeSupportedCategoriesModel::rowCount(parent);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  int QDeclarativeSupportedCategoriesModel::columnCount(const
  //      QModelIndex &parent) const
  int columnCount(const QModelIndex &parent) const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQDeclarativeSupportedCategoriesModelCall3 cuteCall = reinterpret_cast<CuteQDeclarativeSupportedCategoriesModelCall3>(taken[3]);
      int cuteGiven = cuteCall(this, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QDeclarativeSupportedCategoriesModel::columnCount(parent);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QModelIndex QDeclarativeSupportedCategoriesModel::index(int row, int
  //      column, const QModelIndex &parent) const
  QModelIndex index(
      int row,
      int column,
      const QModelIndex &parent) const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQDeclarativeSupportedCategoriesModelCall4 cuteCall = reinterpret_cast<CuteQDeclarativeSupportedCategoriesModelCall4>(taken[4]);
      const QModelIndex * cuteGiven = cuteCall(this, row, column, &parent, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QDeclarativeSupportedCategoriesModel::index(row, column, parent);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QModelIndex QDeclarativeSupportedCategoriesModel::parent(const
  //      QModelIndex &child) const
  QModelIndex parent(const QModelIndex &child) const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQDeclarativeSupportedCategoriesModelCall5 cuteCall = reinterpret_cast<CuteQDeclarativeSupportedCategoriesModelCall5>(taken[5]);
      const QModelIndex * cuteGiven = cuteCall(this, &child, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QDeclarativeSupportedCategoriesModel::parent(child);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QVariant QDeclarativeSupportedCategoriesModel::data(const QModelIndex
  //      &index, int role) const
  QVariant data(const QModelIndex &index, int role) const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQDeclarativeSupportedCategoriesModelCall6 cuteCall = reinterpret_cast<CuteQDeclarativeSupportedCategoriesModelCall6>(taken[6]);
      const QVariant * cuteGiven = cuteCall(this, &index, role, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QDeclarativeSupportedCategoriesModel::data(index, role);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QHash<int, QByteArray>
  //      QDeclarativeSupportedCategoriesModel::roleNames() const
  QHash<int, QByteArray> roleNames() const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQDeclarativeSupportedCategoriesModelCall7 cuteCall = reinterpret_cast<CuteQDeclarativeSupportedCategoriesModelCall7>(taken[7]);
      const QHash<int, QByteArray> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QDeclarativeSupportedCategoriesModel::roleNames();
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QModelIndex QAbstractItemModel::sibling(int row, int column, const
  //      QModelIndex &idx) const
  QModelIndex sibling(
      int row,
      int column,
      const QModelIndex &idx) const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQDeclarativeSupportedCategoriesModelCall8 cuteCall = reinterpret_cast<CuteQDeclarativeSupportedCategoriesModelCall8>(taken[8]);
      const QModelIndex * cuteGiven = cuteCall(this, row, column, &idx, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractItemModel::sibling(row, column, idx);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  bool QAbstractItemModel::hasChildren(const QModelIndex &parent) const
  bool hasChildren(const QModelIndex &parent) const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQDeclarativeSupportedCategoriesModelCall9 cuteCall = reinterpret_cast<CuteQDeclarativeSupportedCategoriesModelCall9>(taken[9]);
      bool cuteGiven = cuteCall(this, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::hasChildren(parent);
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
      CuteQDeclarativeSupportedCategoriesModelCall10 cuteCall = reinterpret_cast<CuteQDeclarativeSupportedCategoriesModelCall10>(taken[10]);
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
      CuteQDeclarativeSupportedCategoriesModelCall11 cuteCall = reinterpret_cast<CuteQDeclarativeSupportedCategoriesModelCall11>(taken[11]);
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
      CuteQDeclarativeSupportedCategoriesModelCall12 cuteCall = reinterpret_cast<CuteQDeclarativeSupportedCategoriesModelCall12>(taken[12]);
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
      CuteQDeclarativeSupportedCategoriesModelCall13 cuteCall = reinterpret_cast<CuteQDeclarativeSupportedCategoriesModelCall13>(taken[13]);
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
      CuteQDeclarativeSupportedCategoriesModelCall14 cuteCall = reinterpret_cast<CuteQDeclarativeSupportedCategoriesModelCall14>(taken[14]);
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
      CuteQDeclarativeSupportedCategoriesModelCall15 cuteCall = reinterpret_cast<CuteQDeclarativeSupportedCategoriesModelCall15>(taken[15]);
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
      CuteQDeclarativeSupportedCategoriesModelCall16 cuteCall = reinterpret_cast<CuteQDeclarativeSupportedCategoriesModelCall16>(taken[16]);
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
      CuteQDeclarativeSupportedCategoriesModelCall17 cuteCall = reinterpret_cast<CuteQDeclarativeSupportedCategoriesModelCall17>(taken[17]);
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
      CuteQDeclarativeSupportedCategoriesModelCall18 cuteCall = reinterpret_cast<CuteQDeclarativeSupportedCategoriesModelCall18>(taken[18]);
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
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQDeclarativeSupportedCategoriesModelCall19 cuteCall = reinterpret_cast<CuteQDeclarativeSupportedCategoriesModelCall19>(taken[19]);
      bool cuteGiven = cuteCall(this, data, static_cast<int>(action), row, column, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::dropMimeData(data, action, row, column, parent);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  Qt::DropActions QAbstractItemModel::supportedDropActions() const
  Qt::DropActions supportedDropActions() const override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQDeclarativeSupportedCategoriesModelCall20 cuteCall = reinterpret_cast<CuteQDeclarativeSupportedCategoriesModelCall20>(taken[20]);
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
      CuteQDeclarativeSupportedCategoriesModelCall21 cuteCall = reinterpret_cast<CuteQDeclarativeSupportedCategoriesModelCall21>(taken[21]);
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
      CuteQDeclarativeSupportedCategoriesModelCall22 cuteCall = reinterpret_cast<CuteQDeclarativeSupportedCategoriesModelCall22>(taken[22]);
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
      CuteQDeclarativeSupportedCategoriesModelCall23 cuteCall = reinterpret_cast<CuteQDeclarativeSupportedCategoriesModelCall23>(taken[23]);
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
      CuteQDeclarativeSupportedCategoriesModelCall24 cuteCall = reinterpret_cast<CuteQDeclarativeSupportedCategoriesModelCall24>(taken[24]);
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
      CuteQDeclarativeSupportedCategoriesModelCall25 cuteCall = reinterpret_cast<CuteQDeclarativeSupportedCategoriesModelCall25>(taken[25]);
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
      CuteQDeclarativeSupportedCategoriesModelCall26 cuteCall = reinterpret_cast<CuteQDeclarativeSupportedCategoriesModelCall26>(taken[26]);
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
      CuteQDeclarativeSupportedCategoriesModelCall27 cuteCall = reinterpret_cast<CuteQDeclarativeSupportedCategoriesModelCall27>(taken[27]);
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
      CuteQDeclarativeSupportedCategoriesModelCall28 cuteCall = reinterpret_cast<CuteQDeclarativeSupportedCategoriesModelCall28>(taken[28]);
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
      CuteQDeclarativeSupportedCategoriesModelCall29 cuteCall = reinterpret_cast<CuteQDeclarativeSupportedCategoriesModelCall29>(taken[29]);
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
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQDeclarativeSupportedCategoriesModelCall30 cuteCall = reinterpret_cast<CuteQDeclarativeSupportedCategoriesModelCall30>(taken[30]);
      int cuteGiven = cuteCall(this, &index, &cuteHandled);
      if (cuteHandled) return QFlags<Qt::ItemFlag>::fromInt(cuteGiven);
    }
    return QAbstractItemModel::flags(index);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  void QAbstractItemModel::sort(int column, Qt::SortOrder order)
  void sort(int column, Qt::SortOrder order) override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQDeclarativeSupportedCategoriesModelCall31 cuteCall = reinterpret_cast<CuteQDeclarativeSupportedCategoriesModelCall31>(taken[31]);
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
      CuteQDeclarativeSupportedCategoriesModelCall32 cuteCall = reinterpret_cast<CuteQDeclarativeSupportedCategoriesModelCall32>(taken[32]);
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
      CuteQDeclarativeSupportedCategoriesModelCall33 cuteCall = reinterpret_cast<CuteQDeclarativeSupportedCategoriesModelCall33>(taken[33]);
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
      CuteQDeclarativeSupportedCategoriesModelCall34 cuteCall = reinterpret_cast<CuteQDeclarativeSupportedCategoriesModelCall34>(taken[34]);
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
      CuteQDeclarativeSupportedCategoriesModelCall35 cuteCall = reinterpret_cast<CuteQDeclarativeSupportedCategoriesModelCall35>(taken[35]);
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
      CuteQDeclarativeSupportedCategoriesModelCall36 cuteCall = reinterpret_cast<CuteQDeclarativeSupportedCategoriesModelCall36>(taken[36]);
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
      CuteQDeclarativeSupportedCategoriesModelCall37 cuteCall = reinterpret_cast<CuteQDeclarativeSupportedCategoriesModelCall37>(taken[37]);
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
      CuteQDeclarativeSupportedCategoriesModelCall38 cuteCall = reinterpret_cast<CuteQDeclarativeSupportedCategoriesModelCall38>(taken[38]);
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
      CuteQDeclarativeSupportedCategoriesModelCall39 cuteCall = reinterpret_cast<CuteQDeclarativeSupportedCategoriesModelCall39>(taken[39]);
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
      CuteQDeclarativeSupportedCategoriesModelCall40 cuteCall = reinterpret_cast<CuteQDeclarativeSupportedCategoriesModelCall40>(taken[40]);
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
      CuteQDeclarativeSupportedCategoriesModelCall41 cuteCall = reinterpret_cast<CuteQDeclarativeSupportedCategoriesModelCall41>(taken[41]);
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
      CuteQDeclarativeSupportedCategoriesModelCall42 cuteCall = reinterpret_cast<CuteQDeclarativeSupportedCategoriesModelCall42>(taken[42]);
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
      CuteQDeclarativeSupportedCategoriesModelCall43 cuteCall = reinterpret_cast<CuteQDeclarativeSupportedCategoriesModelCall43>(taken[43]);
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
      CuteQDeclarativeSupportedCategoriesModelCall44 cuteCall = reinterpret_cast<CuteQDeclarativeSupportedCategoriesModelCall44>(taken[44]);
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
      CuteQDeclarativeSupportedCategoriesModelCall45 cuteCall = reinterpret_cast<CuteQDeclarativeSupportedCategoriesModelCall45>(taken[45]);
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
    return cuteClassMeta ? cuteClassMeta : QDeclarativeSupportedCategoriesModel::metaObject();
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
    return QDeclarativeSupportedCategoriesModel::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QDeclarativeSupportedCategoriesModel::metaObject()
//      const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK36QDeclarativeSupportedCategoriesModel10metaObjectEv(
    const QDeclarativeSupportedCategoriesModel *self) {
  return self->metaObject();
}

//  void *QDeclarativeSupportedCategoriesModel::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN36QDeclarativeSupportedCategoriesModel11qt_metacastEPKc(
    QDeclarativeSupportedCategoriesModel *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QDeclarativeSupportedCategoriesModel::qt_metacall(QMetaObject::Call
//      a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN36QDeclarativeSupportedCategoriesModel11qt_metacallEN11QMetaObject4CallEiPPv(
    QDeclarativeSupportedCategoriesModel *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QDeclarativeSupportedCategoriesModel::tr(const char *s, const
//      char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN36QDeclarativeSupportedCategoriesModel2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QDeclarativeSupportedCategoriesModel::tr(s, c, n));
}

//  QDeclarativeSupportedCategoriesModel::QDeclarativeSupportedCategoriesMode
//      l(QObject *parent)
extern "C" Q_DECL_EXPORT
QDeclarativeSupportedCategoriesModel *ritual_ZN36QDeclarativeSupportedCategoriesModelC1EP7QObject(
    QObject *parent) {
  return new CuteQDeclarativeSupportedCategoriesModel(parent);
}

//  QDeclarativeSupportedCategoriesModel::~QDeclarativeSupportedCategoriesMod
//      el()
extern "C" Q_DECL_EXPORT
void ritual_ZN36QDeclarativeSupportedCategoriesModelD1Ev(
    QDeclarativeSupportedCategoriesModel *self) {
  delete self;
}

//  void QDeclarativeSupportedCategoriesModel::classBegin()
extern "C" Q_DECL_EXPORT
void ritual_ZN36QDeclarativeSupportedCategoriesModel10classBeginEv(
    QDeclarativeSupportedCategoriesModel *self) {
  self->classBegin();
}

//  void QDeclarativeSupportedCategoriesModel::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_ZN36QDeclarativeSupportedCategoriesModel17componentCompleteEv(
    QDeclarativeSupportedCategoriesModel *self) {
  self->componentComplete();
}

//  int QDeclarativeSupportedCategoriesModel::rowCount(const QModelIndex
//      &parent) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK36QDeclarativeSupportedCategoriesModel8rowCountERK11QModelIndex(
    const QDeclarativeSupportedCategoriesModel *self,
    const QModelIndex *parent) {
  return self->rowCount(*parent);
}

//  int QDeclarativeSupportedCategoriesModel::columnCount(const QModelIndex
//      &parent) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK36QDeclarativeSupportedCategoriesModel11columnCountERK11QModelIndex(
    const QDeclarativeSupportedCategoriesModel *self,
    const QModelIndex *parent) {
  return self->columnCount(*parent);
}

//  QModelIndex QDeclarativeSupportedCategoriesModel::index(int row, int
//      column, const QModelIndex &parent) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZNK36QDeclarativeSupportedCategoriesModel5indexEiiRK11QModelIndex(
    const QDeclarativeSupportedCategoriesModel *self,
    int row,
    int column,
    const QModelIndex *parent) {
  return new QModelIndex(self->index(row, column, *parent));
}

//  QModelIndex QDeclarativeSupportedCategoriesModel::parent(const
//      QModelIndex &child) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZNK36QDeclarativeSupportedCategoriesModel6parentERK11QModelIndex(
    const QDeclarativeSupportedCategoriesModel *self,
    const QModelIndex *child) {
  return new QModelIndex(self->parent(*child));
}

//  QVariant QDeclarativeSupportedCategoriesModel::data(const QModelIndex
//      &index, int role) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK36QDeclarativeSupportedCategoriesModel4dataERK11QModelIndexi(
    const QDeclarativeSupportedCategoriesModel *self,
    const QModelIndex *index,
    int role) {
  return new QVariant(self->data(*index, role));
}

//  QHash<int, QByteArray> QDeclarativeSupportedCategoriesModel::roleNames()
//      const
extern "C" Q_DECL_EXPORT
QHash<int, QByteArray> *ritual_ZNK36QDeclarativeSupportedCategoriesModel9roleNamesEv(
    const QDeclarativeSupportedCategoriesModel *self) {
  return new QHash<int, QByteArray>(self->roleNames());
}

//  void QDeclarativeSupportedCategoriesModel::setPlugin(QDeclarativeGeoServi
//      ceProvider *plugin)
extern "C" Q_DECL_EXPORT
void ritual_ZN36QDeclarativeSupportedCategoriesModel9setPluginEP30QDeclarativeGeoServiceProvider(
    QDeclarativeSupportedCategoriesModel *self,
    QDeclarativeGeoServiceProvider *plugin) {
  self->setPlugin(plugin);
}

//  QDeclarativeGeoServiceProvider
//      *QDeclarativeSupportedCategoriesModel::plugin() const
extern "C" Q_DECL_EXPORT
QDeclarativeGeoServiceProvider *ritual_ZNK36QDeclarativeSupportedCategoriesModel6pluginEv(
    const QDeclarativeSupportedCategoriesModel *self) {
  return self->plugin();
}

//  void QDeclarativeSupportedCategoriesModel::setHierarchical(bool
//      hierarchical)
extern "C" Q_DECL_EXPORT
void ritual_ZN36QDeclarativeSupportedCategoriesModel15setHierarchicalEb(
    QDeclarativeSupportedCategoriesModel *self,
    bool hierarchical) {
  self->setHierarchical(hierarchical);
}

//  bool QDeclarativeSupportedCategoriesModel::hierarchical() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK36QDeclarativeSupportedCategoriesModel12hierarchicalEv(
    const QDeclarativeSupportedCategoriesModel *self) {
  return self->hierarchical();
}

//  QString QDeclarativeSupportedCategoriesModel::errorString() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK36QDeclarativeSupportedCategoriesModel11errorStringEv(
    const QDeclarativeSupportedCategoriesModel *self) {
  return new QString(self->errorString());
}

//  Status QDeclarativeSupportedCategoriesModel::status() const
extern "C" Q_DECL_EXPORT
QDeclarativeSupportedCategoriesModel::Status ritual_ZNK36QDeclarativeSupportedCategoriesModel6statusEv(
    const QDeclarativeSupportedCategoriesModel *self) {
  return self->status();
}

//  void QDeclarativeSupportedCategoriesModel::setStatus(Status status, const
//      QString &errorString)
extern "C" Q_DECL_EXPORT
void ritual_ZN36QDeclarativeSupportedCategoriesModel9setStatusENS_6StatusERK7QString(
    QDeclarativeSupportedCategoriesModel *self,
    QDeclarativeSupportedCategoriesModel::Status status,
    const QString *errorString) {
  self->setStatus(status, *errorString);
}

//  void QDeclarativeSupportedCategoriesModel::pluginChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN36QDeclarativeSupportedCategoriesModel13pluginChangedEv(
    QDeclarativeSupportedCategoriesModel *self) {
  self->pluginChanged();
}

//  void QDeclarativeSupportedCategoriesModel::hierarchicalChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN36QDeclarativeSupportedCategoriesModel19hierarchicalChangedEv(
    QDeclarativeSupportedCategoriesModel *self) {
  self->hierarchicalChanged();
}

//  void QDeclarativeSupportedCategoriesModel::statusChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN36QDeclarativeSupportedCategoriesModel13statusChangedEv(
    QDeclarativeSupportedCategoriesModel *self) {
  self->statusChanged();
}

//  void QDeclarativeSupportedCategoriesModel::dataChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN36QDeclarativeSupportedCategoriesModel11dataChangedEv(
    QDeclarativeSupportedCategoriesModel *self) {
  self->dataChanged();
}

//  void QDeclarativeSupportedCategoriesModel::update()
extern "C" Q_DECL_EXPORT
void ritual_ZN36QDeclarativeSupportedCategoriesModel6updateEv(
    QDeclarativeSupportedCategoriesModel *self) {
  self->update();
}

//  void QDeclarativeSupportedCategoriesModel::replyFinished()
extern "C" Q_DECL_EXPORT
void ritual_ZN36QDeclarativeSupportedCategoriesModel13replyFinishedEv(
    QDeclarativeSupportedCategoriesModel *self) {
  self->replyFinished();
}

//  void QDeclarativeSupportedCategoriesModel::addedCategory(const
//      QPlaceCategory &category, const QString &parentId)
extern "C" Q_DECL_EXPORT
void ritual_ZN36QDeclarativeSupportedCategoriesModel13addedCategoryERK14QPlaceCategoryRK7QString(
    QDeclarativeSupportedCategoriesModel *self,
    const QPlaceCategory *category,
    const QString *parentId) {
  self->addedCategory(*category, *parentId);
}

//  void QDeclarativeSupportedCategoriesModel::updatedCategory(const
//      QPlaceCategory &category, const QString &parentId)
extern "C" Q_DECL_EXPORT
void ritual_ZN36QDeclarativeSupportedCategoriesModel15updatedCategoryERK14QPlaceCategoryRK7QString(
    QDeclarativeSupportedCategoriesModel *self,
    const QPlaceCategory *category,
    const QString *parentId) {
  self->updatedCategory(*category, *parentId);
}

//  void QDeclarativeSupportedCategoriesModel::removedCategory(const QString
//      &categoryId, const QString &parentId)
extern "C" Q_DECL_EXPORT
void ritual_ZN36QDeclarativeSupportedCategoriesModel15removedCategoryERK7QStringS2_(
    QDeclarativeSupportedCategoriesModel *self,
    const QString *categoryId,
    const QString *parentId) {
  self->removedCategory(*categoryId, *parentId);
}

//  void QDeclarativeSupportedCategoriesModel::connectNotificationSignals()
extern "C" Q_DECL_EXPORT
void ritual_ZN36QDeclarativeSupportedCategoriesModel26connectNotificationSignalsEv(
    QDeclarativeSupportedCategoriesModel *self) {
  self->connectNotificationSignals();
}

//  QStringList
//      QDeclarativeSupportedCategoriesModel::populateCategories(QPlaceManage
//      r *a0, const QPlaceCategory &parent)
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZN36QDeclarativeSupportedCategoriesModel18populateCategoriesEP13QPlaceManagerRK14QPlaceCategory(
    QDeclarativeSupportedCategoriesModel *self,
    QPlaceManager *a0,
    const QPlaceCategory *parent) {
  return new QList<QString>(self->populateCategories(a0, *parent));
}

//  QModelIndex QDeclarativeSupportedCategoriesModel::index(const QString
//      &categoryId) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZNK36QDeclarativeSupportedCategoriesModel5indexERK7QString(
    const QDeclarativeSupportedCategoriesModel *self,
    const QString *categoryId) {
  return new QModelIndex(self->index(*categoryId));
}

//  int QDeclarativeSupportedCategoriesModel::rowToAddChild(PlaceCategoryNode
//      *a0, const QPlaceCategory &category)
extern "C" Q_DECL_EXPORT
int ritual_ZN36QDeclarativeSupportedCategoriesModel13rowToAddChildEPNS_17PlaceCategoryNodeERK14QPlaceCategory(
    QDeclarativeSupportedCategoriesModel *self,
    QDeclarativeSupportedCategoriesModel::PlaceCategoryNode *a0,
    const QPlaceCategory *category) {
  return self->rowToAddChild(a0, *category);
}

//  void QDeclarativeSupportedCategoriesModel::updateLayout()
extern "C" Q_DECL_EXPORT
void ritual_ZN36QDeclarativeSupportedCategoriesModel12updateLayoutEv(
    QDeclarativeSupportedCategoriesModel *self) {
  self->updateLayout();
}

//  void QDeclarativeSupportedCategoriesModel::emitDataChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN36QDeclarativeSupportedCategoriesModel15emitDataChangedEv(
    QDeclarativeSupportedCategoriesModel *self) {
  self->emitDataChanged();
}

//  QDeclarativeSupportedCategoriesModel as the QQmlParserStatus it is built
//      on
extern "C" Q_DECL_EXPORT
QQmlParserStatus *ritual_cast_QDeclarativeSupportedCategoriesModel_QQmlParserStatus(
    QDeclarativeSupportedCategoriesModel *self) {
  return static_cast<QQmlParserStatus *>(self);
}

//  a Python function taken by a CuteQDeclarativeSupportedCategoriesModel,
//      for the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QDeclarativeSupportedCategoriesModel(
    QDeclarativeSupportedCategoriesModel *self,
    const char *key,
    void *call) {
  return static_cast<CuteQDeclarativeSupportedCategoriesModel *>(self)->take(key, call);
}

//  the method list moc wrote for QDeclarativeSupportedCategoriesModel, for
//      the extra method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QDeclarativeSupportedCategoriesModel() {
  return &QDeclarativeSupportedCategoriesModel::staticMetaObject;
}

//  void QDeclarativeSupportedCategoriesModel::classBegin()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN36QDeclarativeSupportedCategoriesModel10classBeginEv(
    QDeclarativeSupportedCategoriesModel *self) {
  self->QDeclarativeSupportedCategoriesModel::classBegin();
}

//  void QDeclarativeSupportedCategoriesModel::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN36QDeclarativeSupportedCategoriesModel17componentCompleteEv(
    QDeclarativeSupportedCategoriesModel *self) {
  self->QDeclarativeSupportedCategoriesModel::componentComplete();
}

//  int QDeclarativeSupportedCategoriesModel::rowCount(const QModelIndex
//      &parent) const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK36QDeclarativeSupportedCategoriesModel8rowCountERK11QModelIndex(
    const QDeclarativeSupportedCategoriesModel *self,
    const QModelIndex *parent) {
  return self->QDeclarativeSupportedCategoriesModel::rowCount(*parent);
}

//  int QDeclarativeSupportedCategoriesModel::columnCount(const QModelIndex
//      &parent) const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK36QDeclarativeSupportedCategoriesModel11columnCountERK11QModelIndex(
    const QDeclarativeSupportedCategoriesModel *self,
    const QModelIndex *parent) {
  return self->QDeclarativeSupportedCategoriesModel::columnCount(*parent);
}

//  QModelIndex QDeclarativeSupportedCategoriesModel::index(int row, int
//      column, const QModelIndex &parent) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_own_ZNK36QDeclarativeSupportedCategoriesModel5indexEiiRK11QModelIndex(
    const QDeclarativeSupportedCategoriesModel *self,
    int row,
    int column,
    const QModelIndex *parent) {
  return new QModelIndex(
      self->QDeclarativeSupportedCategoriesModel::index(
          row,
          column,
          *parent));
}

//  QModelIndex QDeclarativeSupportedCategoriesModel::parent(const
//      QModelIndex &child) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_own_ZNK36QDeclarativeSupportedCategoriesModel6parentERK11QModelIndex(
    const QDeclarativeSupportedCategoriesModel *self,
    const QModelIndex *child) {
  return new QModelIndex(
      self->QDeclarativeSupportedCategoriesModel::parent(
          *child));
}

//  QVariant QDeclarativeSupportedCategoriesModel::data(const QModelIndex
//      &index, int role) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZNK36QDeclarativeSupportedCategoriesModel4dataERK11QModelIndexi(
    const QDeclarativeSupportedCategoriesModel *self,
    const QModelIndex *index,
    int role) {
  return new QVariant(
      self->QDeclarativeSupportedCategoriesModel::data(
          *index,
          role));
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QPlaceReply *
//      QDeclarativeSupportedCategoriesModel::m_response
extern "C" Q_DECL_EXPORT
QPlaceReply *ritual_get_36QDeclarativeSupportedCategoriesModel10m_response(
    QDeclarativeSupportedCategoriesModel *self) {
  return self->m_response;
}

//  writes the data member QPlaceReply *
//      QDeclarativeSupportedCategoriesModel::m_response
extern "C" Q_DECL_EXPORT
void ritual_set_36QDeclarativeSupportedCategoriesModel10m_response(
    QDeclarativeSupportedCategoriesModel *self,
    QPlaceReply *value) {
  self->m_response = value;
}

//  reads the data member QDeclarativeGeoServiceProvider *
//      QDeclarativeSupportedCategoriesModel::m_plugin
extern "C" Q_DECL_EXPORT
QDeclarativeGeoServiceProvider *ritual_get_36QDeclarativeSupportedCategoriesModel8m_plugin(
    QDeclarativeSupportedCategoriesModel *self) {
  return self->m_plugin;
}

//  writes the data member QDeclarativeGeoServiceProvider *
//      QDeclarativeSupportedCategoriesModel::m_plugin
extern "C" Q_DECL_EXPORT
void ritual_set_36QDeclarativeSupportedCategoriesModel8m_plugin(
    QDeclarativeSupportedCategoriesModel *self,
    QDeclarativeGeoServiceProvider *value) {
  self->m_plugin = value;
}

//  reads the data member bool
//      QDeclarativeSupportedCategoriesModel::m_hierarchical
extern "C" Q_DECL_EXPORT
bool ritual_get_36QDeclarativeSupportedCategoriesModel14m_hierarchical(
    QDeclarativeSupportedCategoriesModel *self) {
  return self->m_hierarchical;
}

//  writes the data member bool
//      QDeclarativeSupportedCategoriesModel::m_hierarchical
extern "C" Q_DECL_EXPORT
void ritual_set_36QDeclarativeSupportedCategoriesModel14m_hierarchical(
    QDeclarativeSupportedCategoriesModel *self,
    bool value) {
  self->m_hierarchical = value;
}

//  reads the data member bool
//      QDeclarativeSupportedCategoriesModel::m_complete
extern "C" Q_DECL_EXPORT
bool ritual_get_36QDeclarativeSupportedCategoriesModel10m_complete(
    QDeclarativeSupportedCategoriesModel *self) {
  return self->m_complete;
}

//  writes the data member bool
//      QDeclarativeSupportedCategoriesModel::m_complete
extern "C" Q_DECL_EXPORT
void ritual_set_36QDeclarativeSupportedCategoriesModel10m_complete(
    QDeclarativeSupportedCategoriesModel *self,
    bool value) {
  self->m_complete = value;
}

//  reads the data member Status
//      QDeclarativeSupportedCategoriesModel::m_status
extern "C" Q_DECL_EXPORT
QDeclarativeSupportedCategoriesModel::Status ritual_get_36QDeclarativeSupportedCategoriesModel8m_status(
    QDeclarativeSupportedCategoriesModel *self) {
  return self->m_status;
}

//  writes the data member Status
//      QDeclarativeSupportedCategoriesModel::m_status
extern "C" Q_DECL_EXPORT
void ritual_set_36QDeclarativeSupportedCategoriesModel8m_status(
    QDeclarativeSupportedCategoriesModel *self,
    QDeclarativeSupportedCategoriesModel::Status value) {
  self->m_status = value;
}

//  reads the data member QString
//      QDeclarativeSupportedCategoriesModel::m_errorString
extern "C" Q_DECL_EXPORT
QString *ritual_get_36QDeclarativeSupportedCategoriesModel13m_errorString(
    QDeclarativeSupportedCategoriesModel *self) {
  return new QString(self->m_errorString);
}

//  writes the data member QString
//      QDeclarativeSupportedCategoriesModel::m_errorString
extern "C" Q_DECL_EXPORT
void ritual_set_36QDeclarativeSupportedCategoriesModel13m_errorString(
    QDeclarativeSupportedCategoriesModel *self,
    const QString *value) {
  self->m_errorString = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QHash<int, QByteArray> QDeclarativeSupportedCategoriesModel::roleNames()
//      const
extern "C" Q_DECL_EXPORT
QHash<int, QByteArray> *ritual_own_ZNK36QDeclarativeSupportedCategoriesModel9roleNamesEv(
    const QDeclarativeSupportedCategoriesModel *self) {
  return new QHash<int, QByteArray>(
      self->QDeclarativeSupportedCategoriesModel::roleNames());
}
