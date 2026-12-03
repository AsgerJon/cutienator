//  Written by dev_tooling.RitualGenerator from the records of
//  QtLocation/6.12.0/QtLocation/private/qdeclarativesearchresultmodel_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#include <QtLocation/6.12.0/QtLocation/private/qlocationglobal_p.h>
#include <QtLocation/QtLocation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/6.12.0/QtLocation/private/qdeclarativesearchresultmodel_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>
#include <QtCore/qabstractitemmodel.h>
#include <QtCore/qbytearray.h>
#include <QtLocation/qplacesearchrequest.h>
#include <QtLocation/qplace.h>
#include <QtLocation/qplacesearchresult.h>
#include <QtCore/qsize.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>
#include <cstring>
#include <QtQml/QQmlListProperty>

//  Only a class built on QDeclarativeSearchResultModel may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQDeclarativeSearchResultModel : QDeclarativeSearchResultModel {
  using QDeclarativeSearchResultModel::sendQuery;
  using QDeclarativeSearchResultModel::initializePlugin;
  using QDeclarativeSearchResultModel::queryFinished;
  using QDeclarativeSearchResultModel::onContentUpdated;
};

//  A QDeclarativeSearchResultModel that Python can take functions over in. Every QDeclarativeSearchResultModel
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(itemmodel)
typedef int (*CuteQDeclarativeSearchResultModelCall0)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
typedef void (*CuteQDeclarativeSearchResultModelCall1)(const void *, bool, int *);
#if QT_CONFIG(itemmodel)
typedef const QVariant * (*CuteQDeclarativeSearchResultModelCall2)(const void *, const QModelIndex *, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QHash<int, QByteArray> * (*CuteQDeclarativeSearchResultModelCall3)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
typedef void * (*CuteQDeclarativeSearchResultModelCall4)(const void *, QPlaceManager *, const QPlaceSearchRequest *, int *);
typedef void (*CuteQDeclarativeSearchResultModelCall5)(const void *, QDeclarativeGeoServiceProvider *, int *);
typedef void (*CuteQDeclarativeSearchResultModelCall6)(const void *, int *);
typedef void (*CuteQDeclarativeSearchResultModelCall7)(const void *, int *);
typedef void (*CuteQDeclarativeSearchResultModelCall8)(const void *, int *);
typedef void (*CuteQDeclarativeSearchResultModelCall9)(const void *, int *);
#if QT_CONFIG(itemmodel)
typedef const QModelIndex * (*CuteQDeclarativeSearchResultModelCall10)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QModelIndex * (*CuteQDeclarativeSearchResultModelCall11)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQDeclarativeSearchResultModelCall12)(const void *, const QMimeData *, int, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef int (*CuteQDeclarativeSearchResultModelCall13)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QModelIndex * (*CuteQDeclarativeSearchResultModelCall14)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef int (*CuteQDeclarativeSearchResultModelCall15)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQDeclarativeSearchResultModelCall16)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQDeclarativeSearchResultModelCall17)(const void *, const QModelIndex *, const QVariant *, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QVariant * (*CuteQDeclarativeSearchResultModelCall18)(const void *, int, int, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQDeclarativeSearchResultModelCall19)(const void *, int, int, const QVariant *, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QMap<int, QVariant> * (*CuteQDeclarativeSearchResultModelCall20)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQDeclarativeSearchResultModelCall21)(const void *, const QModelIndex *, const QMap<int, QVariant> *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQDeclarativeSearchResultModelCall22)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QList<QString> * (*CuteQDeclarativeSearchResultModelCall23)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void * (*CuteQDeclarativeSearchResultModelCall24)(const void *, const QList<QModelIndex> *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQDeclarativeSearchResultModelCall25)(const void *, const QMimeData *, int, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef int (*CuteQDeclarativeSearchResultModelCall26)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef int (*CuteQDeclarativeSearchResultModelCall27)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQDeclarativeSearchResultModelCall28)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQDeclarativeSearchResultModelCall29)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQDeclarativeSearchResultModelCall30)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQDeclarativeSearchResultModelCall31)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQDeclarativeSearchResultModelCall32)(const void *, const QModelIndex *, int, int, const QModelIndex *, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQDeclarativeSearchResultModelCall33)(const void *, const QModelIndex *, int, int, const QModelIndex *, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQDeclarativeSearchResultModelCall34)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQDeclarativeSearchResultModelCall35)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQDeclarativeSearchResultModelCall36)(const void *, int, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QModelIndex * (*CuteQDeclarativeSearchResultModelCall37)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QList<QModelIndex> * (*CuteQDeclarativeSearchResultModelCall38)(const void *, const QModelIndex *, int, const QVariant *, int, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QSize * (*CuteQDeclarativeSearchResultModelCall39)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQDeclarativeSearchResultModelCall40)(const void *, const QModelIndex *, const QModelRoleDataSpan *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQDeclarativeSearchResultModelCall41)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQDeclarativeSearchResultModelCall42)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQDeclarativeSearchResultModelCall43)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQDeclarativeSearchResultModelCall44)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQDeclarativeSearchResultModelCall45)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDeclarativeSearchResultModelCall46)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDeclarativeSearchResultModelCall47)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDeclarativeSearchResultModelCall48)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDeclarativeSearchResultModelCall49)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDeclarativeSearchResultModelCall50)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQDeclarativeSearchResultModel : public QDeclarativeSearchResultModel {
public:
  using QDeclarativeSearchResultModel::QDeclarativeSearchResultModel;
  void *taken[51] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel8rowCountERK11QModelIndex")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN27QDeclarativeSearchModelBase9clearDataEb")) {
      taken[1] = call;
      return true;
    }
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
    if (!std::strcmp(key, "_ZN27QDeclarativeSearchModelBase9sendQueryEP13QPlaceManagerRK19QPlaceSearchRequest")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN27QDeclarativeSearchModelBase16initializePluginEP30QDeclarativeGeoServiceProvider")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN27QDeclarativeSearchModelBase13queryFinishedEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN27QDeclarativeSearchModelBase16onContentUpdatedEv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQmlParserStatus10classBeginEv")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQmlParserStatus17componentCompleteEv")) {
      taken[9] = call;
      return true;
    }
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel5indexEiiRK11QModelIndex")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel7siblingEiiRK11QModelIndex")) {
      taken[11] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel12dropMimeDataEPK9QMimeDataN2Qt10DropActionEiiRK11QModelIndex")) {
      taken[12] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel5flagsERK11QModelIndex")) {
      taken[13] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel6parentERK11QModelIndex")) {
      taken[14] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel11columnCountERK11QModelIndex")) {
      taken[15] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel11hasChildrenERK11QModelIndex")) {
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
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel10headerDataEiN2Qt11OrientationEi")) {
      taken[18] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel13setHeaderDataEiN2Qt11OrientationERK8QVarianti")) {
      taken[19] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel8itemDataERK11QModelIndex")) {
      taken[20] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel11setItemDataERK11QModelIndexRK4QMapIi8QVariantE")) {
      taken[21] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel13clearItemDataERK11QModelIndex")) {
      taken[22] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel9mimeTypesEv")) {
      taken[23] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel8mimeDataERK5QListI11QModelIndexE")) {
      taken[24] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel15canDropMimeDataEPK9QMimeDataN2Qt10DropActionEiiRK11QModelIndex")) {
      taken[25] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel20supportedDropActionsEv")) {
      taken[26] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel20supportedDragActionsEv")) {
      taken[27] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel10insertRowsEiiRK11QModelIndex")) {
      taken[28] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel13insertColumnsEiiRK11QModelIndex")) {
      taken[29] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel10removeRowsEiiRK11QModelIndex")) {
      taken[30] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel13removeColumnsEiiRK11QModelIndex")) {
      taken[31] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel8moveRowsERK11QModelIndexiiS2_i")) {
      taken[32] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel11moveColumnsERK11QModelIndexiiS2_i")) {
      taken[33] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel9fetchMoreERK11QModelIndex")) {
      taken[34] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel12canFetchMoreERK11QModelIndex")) {
      taken[35] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel4sortEiN2Qt9SortOrderE")) {
      taken[36] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel5buddyERK11QModelIndex")) {
      taken[37] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel5matchERK11QModelIndexiRK8QVarianti6QFlagsIN2Qt9MatchFlagEE")) {
      taken[38] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel4spanERK11QModelIndex")) {
      taken[39] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel9multiDataERK11QModelIndex18QModelRoleDataSpan")) {
      taken[40] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel6submitEv")) {
      taken[41] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel6revertEv")) {
      taken[42] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel17resetInternalDataEv")) {
      taken[43] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[44] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[45] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[46] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[47] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[48] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[49] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[50] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if QT_CONFIG(itemmodel)
  //  int QDeclarativeSearchResultModel::rowCount(const QModelIndex
  //      &parent) const
  int rowCount(const QModelIndex &parent) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQDeclarativeSearchResultModelCall0 cuteCall = reinterpret_cast<CuteQDeclarativeSearchResultModelCall0>(taken[0]);
      int cuteGiven = cuteCall(this, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QDeclarativeSearchResultModel::rowCount(parent);
  }
#endif  // QT_CONFIG(itemmodel)

  //  void QDeclarativeSearchResultModel::clearData(bool suppressSignal)
  void clearData(bool suppressSignal) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQDeclarativeSearchResultModelCall1 cuteCall = reinterpret_cast<CuteQDeclarativeSearchResultModelCall1>(taken[1]);
      cuteCall(this, suppressSignal, &cuteHandled);
      if (cuteHandled) return;
    }
    QDeclarativeSearchResultModel::clearData(suppressSignal);
  }

#if QT_CONFIG(itemmodel)
  //  QVariant QDeclarativeSearchResultModel::data(const QModelIndex
  //      &index, int role) const
  QVariant data(const QModelIndex &index, int role) const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQDeclarativeSearchResultModelCall2 cuteCall = reinterpret_cast<CuteQDeclarativeSearchResultModelCall2>(taken[2]);
      const QVariant * cuteGiven = cuteCall(this, &index, role, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QDeclarativeSearchResultModel::data(index, role);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QHash<int, QByteArray> QDeclarativeSearchResultModel::roleNames()
  //      const
  QHash<int, QByteArray> roleNames() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQDeclarativeSearchResultModelCall3 cuteCall = reinterpret_cast<CuteQDeclarativeSearchResultModelCall3>(taken[3]);
      const QHash<int, QByteArray> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QDeclarativeSearchResultModel::roleNames();
  }
#endif  // QT_CONFIG(itemmodel)

  //  QPlaceReply *QDeclarativeSearchResultModel::sendQuery(QPlaceManager
  //      *manager, const QPlaceSearchRequest &request)
  QPlaceReply *sendQuery(
      QPlaceManager *manager,
      const QPlaceSearchRequest &request) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQDeclarativeSearchResultModelCall4 cuteCall = reinterpret_cast<CuteQDeclarativeSearchResultModelCall4>(taken[4]);
      void * cuteGiven = cuteCall(this, manager, &request, &cuteHandled);
      if (cuteHandled) return static_cast<QPlaceReply *>(cuteGiven);
    }
    return QDeclarativeSearchResultModel::sendQuery(manager, request);
  }

  //  void QDeclarativeSearchResultModel::initializePlugin(QDeclarativeGeoS
  //      erviceProvider *plugin)
  void initializePlugin(QDeclarativeGeoServiceProvider *plugin) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQDeclarativeSearchResultModelCall5 cuteCall = reinterpret_cast<CuteQDeclarativeSearchResultModelCall5>(taken[5]);
      cuteCall(this, plugin, &cuteHandled);
      if (cuteHandled) return;
    }
    QDeclarativeSearchResultModel::initializePlugin(plugin);
  }

  //  void QDeclarativeSearchResultModel::queryFinished()
  void queryFinished() override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQDeclarativeSearchResultModelCall6 cuteCall = reinterpret_cast<CuteQDeclarativeSearchResultModelCall6>(taken[6]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QDeclarativeSearchResultModel::queryFinished();
  }

  //  void QDeclarativeSearchResultModel::onContentUpdated()
  void onContentUpdated() override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQDeclarativeSearchResultModelCall7 cuteCall = reinterpret_cast<CuteQDeclarativeSearchResultModelCall7>(taken[7]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QDeclarativeSearchResultModel::onContentUpdated();
  }

  //  void QDeclarativeSearchModelBase::classBegin()
  void classBegin() override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQDeclarativeSearchResultModelCall8 cuteCall = reinterpret_cast<CuteQDeclarativeSearchResultModelCall8>(taken[8]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QDeclarativeSearchModelBase::classBegin();
  }

  //  void QDeclarativeSearchModelBase::componentComplete()
  void componentComplete() override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQDeclarativeSearchResultModelCall9 cuteCall = reinterpret_cast<CuteQDeclarativeSearchResultModelCall9>(taken[9]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QDeclarativeSearchModelBase::componentComplete();
  }

#if QT_CONFIG(itemmodel)
  //  QModelIndex QAbstractListModel::index(int row, int column, const
  //      QModelIndex &parent) const
  QModelIndex index(
      int row,
      int column,
      const QModelIndex &parent) const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQDeclarativeSearchResultModelCall10 cuteCall = reinterpret_cast<CuteQDeclarativeSearchResultModelCall10>(taken[10]);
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
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQDeclarativeSearchResultModelCall11 cuteCall = reinterpret_cast<CuteQDeclarativeSearchResultModelCall11>(taken[11]);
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
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQDeclarativeSearchResultModelCall12 cuteCall = reinterpret_cast<CuteQDeclarativeSearchResultModelCall12>(taken[12]);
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
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQDeclarativeSearchResultModelCall13 cuteCall = reinterpret_cast<CuteQDeclarativeSearchResultModelCall13>(taken[13]);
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
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQDeclarativeSearchResultModelCall14 cuteCall = reinterpret_cast<CuteQDeclarativeSearchResultModelCall14>(taken[14]);
      const QModelIndex * cuteGiven = cuteCall(this, &child, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractListModel::parent(child);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  int QAbstractListModel::columnCount(const QModelIndex &parent) const
  int columnCount(const QModelIndex &parent) const override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQDeclarativeSearchResultModelCall15 cuteCall = reinterpret_cast<CuteQDeclarativeSearchResultModelCall15>(taken[15]);
      int cuteGiven = cuteCall(this, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractListModel::columnCount(parent);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  bool QAbstractListModel::hasChildren(const QModelIndex &parent) const
  bool hasChildren(const QModelIndex &parent) const override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQDeclarativeSearchResultModelCall16 cuteCall = reinterpret_cast<CuteQDeclarativeSearchResultModelCall16>(taken[16]);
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
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQDeclarativeSearchResultModelCall17 cuteCall = reinterpret_cast<CuteQDeclarativeSearchResultModelCall17>(taken[17]);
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
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQDeclarativeSearchResultModelCall18 cuteCall = reinterpret_cast<CuteQDeclarativeSearchResultModelCall18>(taken[18]);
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
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQDeclarativeSearchResultModelCall19 cuteCall = reinterpret_cast<CuteQDeclarativeSearchResultModelCall19>(taken[19]);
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
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQDeclarativeSearchResultModelCall20 cuteCall = reinterpret_cast<CuteQDeclarativeSearchResultModelCall20>(taken[20]);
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
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQDeclarativeSearchResultModelCall21 cuteCall = reinterpret_cast<CuteQDeclarativeSearchResultModelCall21>(taken[21]);
      bool cuteGiven = cuteCall(this, &index, &roles, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::setItemData(index, roles);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  bool QAbstractItemModel::clearItemData(const QModelIndex &index)
  bool clearItemData(const QModelIndex &index) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQDeclarativeSearchResultModelCall22 cuteCall = reinterpret_cast<CuteQDeclarativeSearchResultModelCall22>(taken[22]);
      bool cuteGiven = cuteCall(this, &index, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::clearItemData(index);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QStringList QAbstractItemModel::mimeTypes() const
  QStringList mimeTypes() const override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQDeclarativeSearchResultModelCall23 cuteCall = reinterpret_cast<CuteQDeclarativeSearchResultModelCall23>(taken[23]);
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
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQDeclarativeSearchResultModelCall24 cuteCall = reinterpret_cast<CuteQDeclarativeSearchResultModelCall24>(taken[24]);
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
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQDeclarativeSearchResultModelCall25 cuteCall = reinterpret_cast<CuteQDeclarativeSearchResultModelCall25>(taken[25]);
      bool cuteGiven = cuteCall(this, data, static_cast<int>(action), row, column, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::canDropMimeData(data, action, row, column, parent);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  Qt::DropActions QAbstractItemModel::supportedDropActions() const
  Qt::DropActions supportedDropActions() const override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQDeclarativeSearchResultModelCall26 cuteCall = reinterpret_cast<CuteQDeclarativeSearchResultModelCall26>(taken[26]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return QFlags<Qt::DropAction>::fromInt(cuteGiven);
    }
    return QAbstractItemModel::supportedDropActions();
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  Qt::DropActions QAbstractItemModel::supportedDragActions() const
  Qt::DropActions supportedDragActions() const override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQDeclarativeSearchResultModelCall27 cuteCall = reinterpret_cast<CuteQDeclarativeSearchResultModelCall27>(taken[27]);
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
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQDeclarativeSearchResultModelCall28 cuteCall = reinterpret_cast<CuteQDeclarativeSearchResultModelCall28>(taken[28]);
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
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQDeclarativeSearchResultModelCall29 cuteCall = reinterpret_cast<CuteQDeclarativeSearchResultModelCall29>(taken[29]);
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
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQDeclarativeSearchResultModelCall30 cuteCall = reinterpret_cast<CuteQDeclarativeSearchResultModelCall30>(taken[30]);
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
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQDeclarativeSearchResultModelCall31 cuteCall = reinterpret_cast<CuteQDeclarativeSearchResultModelCall31>(taken[31]);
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
    if (taken[32]) {
      int cuteHandled = 0;
      CuteQDeclarativeSearchResultModelCall32 cuteCall = reinterpret_cast<CuteQDeclarativeSearchResultModelCall32>(taken[32]);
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
    if (taken[33]) {
      int cuteHandled = 0;
      CuteQDeclarativeSearchResultModelCall33 cuteCall = reinterpret_cast<CuteQDeclarativeSearchResultModelCall33>(taken[33]);
      bool cuteGiven = cuteCall(this, &sourceParent, sourceColumn, count, &destinationParent, destinationChild, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::moveColumns(sourceParent, sourceColumn, count, destinationParent, destinationChild);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  void QAbstractItemModel::fetchMore(const QModelIndex &parent)
  void fetchMore(const QModelIndex &parent) override {
    if (taken[34]) {
      int cuteHandled = 0;
      CuteQDeclarativeSearchResultModelCall34 cuteCall = reinterpret_cast<CuteQDeclarativeSearchResultModelCall34>(taken[34]);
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
    if (taken[35]) {
      int cuteHandled = 0;
      CuteQDeclarativeSearchResultModelCall35 cuteCall = reinterpret_cast<CuteQDeclarativeSearchResultModelCall35>(taken[35]);
      bool cuteGiven = cuteCall(this, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::canFetchMore(parent);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  void QAbstractItemModel::sort(int column, Qt::SortOrder order)
  void sort(int column, Qt::SortOrder order) override {
    if (taken[36]) {
      int cuteHandled = 0;
      CuteQDeclarativeSearchResultModelCall36 cuteCall = reinterpret_cast<CuteQDeclarativeSearchResultModelCall36>(taken[36]);
      cuteCall(this, column, static_cast<int>(order), &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemModel::sort(column, order);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QModelIndex QAbstractItemModel::buddy(const QModelIndex &index) const
  QModelIndex buddy(const QModelIndex &index) const override {
    if (taken[37]) {
      int cuteHandled = 0;
      CuteQDeclarativeSearchResultModelCall37 cuteCall = reinterpret_cast<CuteQDeclarativeSearchResultModelCall37>(taken[37]);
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
    if (taken[38]) {
      int cuteHandled = 0;
      CuteQDeclarativeSearchResultModelCall38 cuteCall = reinterpret_cast<CuteQDeclarativeSearchResultModelCall38>(taken[38]);
      const QList<QModelIndex> * cuteGiven = cuteCall(this, &start, role, &value, hits, static_cast<int>(flags.toInt()), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractItemModel::match(start, role, value, hits, flags);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QSize QAbstractItemModel::span(const QModelIndex &index) const
  QSize span(const QModelIndex &index) const override {
    if (taken[39]) {
      int cuteHandled = 0;
      CuteQDeclarativeSearchResultModelCall39 cuteCall = reinterpret_cast<CuteQDeclarativeSearchResultModelCall39>(taken[39]);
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
    if (taken[40]) {
      int cuteHandled = 0;
      CuteQDeclarativeSearchResultModelCall40 cuteCall = reinterpret_cast<CuteQDeclarativeSearchResultModelCall40>(taken[40]);
      cuteCall(this, &index, &roleDataSpan, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemModel::multiData(index, roleDataSpan);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  bool QAbstractItemModel::submit()
  bool submit() override {
    if (taken[41]) {
      int cuteHandled = 0;
      CuteQDeclarativeSearchResultModelCall41 cuteCall = reinterpret_cast<CuteQDeclarativeSearchResultModelCall41>(taken[41]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::submit();
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  void QAbstractItemModel::revert()
  void revert() override {
    if (taken[42]) {
      int cuteHandled = 0;
      CuteQDeclarativeSearchResultModelCall42 cuteCall = reinterpret_cast<CuteQDeclarativeSearchResultModelCall42>(taken[42]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemModel::revert();
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  void QAbstractItemModel::resetInternalData()
  void resetInternalData() override {
    if (taken[43]) {
      int cuteHandled = 0;
      CuteQDeclarativeSearchResultModelCall43 cuteCall = reinterpret_cast<CuteQDeclarativeSearchResultModelCall43>(taken[43]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemModel::resetInternalData();
  }
#endif  // QT_CONFIG(itemmodel)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[44]) {
      int cuteHandled = 0;
      CuteQDeclarativeSearchResultModelCall44 cuteCall = reinterpret_cast<CuteQDeclarativeSearchResultModelCall44>(taken[44]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[45]) {
      int cuteHandled = 0;
      CuteQDeclarativeSearchResultModelCall45 cuteCall = reinterpret_cast<CuteQDeclarativeSearchResultModelCall45>(taken[45]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[46]) {
      int cuteHandled = 0;
      CuteQDeclarativeSearchResultModelCall46 cuteCall = reinterpret_cast<CuteQDeclarativeSearchResultModelCall46>(taken[46]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[47]) {
      int cuteHandled = 0;
      CuteQDeclarativeSearchResultModelCall47 cuteCall = reinterpret_cast<CuteQDeclarativeSearchResultModelCall47>(taken[47]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[48]) {
      int cuteHandled = 0;
      CuteQDeclarativeSearchResultModelCall48 cuteCall = reinterpret_cast<CuteQDeclarativeSearchResultModelCall48>(taken[48]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[49]) {
      int cuteHandled = 0;
      CuteQDeclarativeSearchResultModelCall49 cuteCall = reinterpret_cast<CuteQDeclarativeSearchResultModelCall49>(taken[49]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[50]) {
      int cuteHandled = 0;
      CuteQDeclarativeSearchResultModelCall50 cuteCall = reinterpret_cast<CuteQDeclarativeSearchResultModelCall50>(taken[50]);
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
    return cuteClassMeta ? cuteClassMeta : QDeclarativeSearchResultModel::metaObject();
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
    return QDeclarativeSearchResultModel::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QDeclarativeSearchResultModel::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK29QDeclarativeSearchResultModel10metaObjectEv(
    const QDeclarativeSearchResultModel *self) {
  return self->metaObject();
}

//  void *QDeclarativeSearchResultModel::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN29QDeclarativeSearchResultModel11qt_metacastEPKc(
    QDeclarativeSearchResultModel *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QDeclarativeSearchResultModel::qt_metacall(QMetaObject::Call a0, int
//      a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN29QDeclarativeSearchResultModel11qt_metacallEN11QMetaObject4CallEiPPv(
    QDeclarativeSearchResultModel *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QDeclarativeSearchResultModel::tr(const char *s, const char *c,
//      int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN29QDeclarativeSearchResultModel2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QDeclarativeSearchResultModel::tr(s, c, n));
}

//  QDeclarativeSearchResultModel::QDeclarativeSearchResultModel(QObject
//      *parent)
extern "C" Q_DECL_EXPORT
QDeclarativeSearchResultModel *ritual_ZN29QDeclarativeSearchResultModelC1EP7QObject(
    QObject *parent) {
  return new CuteQDeclarativeSearchResultModel(parent);
}

//  QDeclarativeSearchResultModel::~QDeclarativeSearchResultModel()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QDeclarativeSearchResultModelD1Ev(
    QDeclarativeSearchResultModel *self) {
  delete self;
}

//  QString QDeclarativeSearchResultModel::searchTerm() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK29QDeclarativeSearchResultModel10searchTermEv(
    const QDeclarativeSearchResultModel *self) {
  return new QString(self->searchTerm());
}

//  void QDeclarativeSearchResultModel::setSearchTerm(const QString
//      &searchTerm)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QDeclarativeSearchResultModel13setSearchTermERK7QString(
    QDeclarativeSearchResultModel *self,
    const QString *searchTerm) {
  self->setSearchTerm(*searchTerm);
}

//  QQmlListProperty<QDeclarativeCategory>
//      QDeclarativeSearchResultModel::categories()
extern "C" Q_DECL_EXPORT
QQmlListProperty<QDeclarativeCategory> *ritual_ZN29QDeclarativeSearchResultModel10categoriesEv(
    QDeclarativeSearchResultModel *self) {
  return new QQmlListProperty<QDeclarativeCategory>(self->categories());
}

//  void QDeclarativeSearchResultModel::categories_append(QQmlListProperty<QD
//      eclarativeCategory> *list, QDeclarativeCategory *category)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QDeclarativeSearchResultModel17categories_appendEP16QQmlListPropertyI20QDeclarativeCategoryEPS1_(
    QQmlListProperty<QDeclarativeCategory> *list,
    QDeclarativeCategory *category) {
  QDeclarativeSearchResultModel::categories_append(list, category);
}

//  qsizetype QDeclarativeSearchResultModel::categories_count(QQmlListPropert
//      y<QDeclarativeCategory> *list)
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZN29QDeclarativeSearchResultModel16categories_countEP16QQmlListPropertyI20QDeclarativeCategoryE(
    QQmlListProperty<QDeclarativeCategory> *list) {
  return QDeclarativeSearchResultModel::categories_count(list);
}

//  QDeclarativeCategory *QDeclarativeSearchResultModel::category_at(QQmlList
//      Property<QDeclarativeCategory> *list, qsizetype index)
extern "C" Q_DECL_EXPORT
QDeclarativeCategory *ritual_ZN29QDeclarativeSearchResultModel11category_atEP16QQmlListPropertyI20QDeclarativeCategoryEx(
    QQmlListProperty<QDeclarativeCategory> *list,
    qsizetype index) {
  return QDeclarativeSearchResultModel::category_at(list, index);
}

//  void QDeclarativeSearchResultModel::categories_clear(QQmlListProperty<QDe
//      clarativeCategory> *list)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QDeclarativeSearchResultModel16categories_clearEP16QQmlListPropertyI20QDeclarativeCategoryE(
    QQmlListProperty<QDeclarativeCategory> *list) {
  QDeclarativeSearchResultModel::categories_clear(list);
}

//  QString QDeclarativeSearchResultModel::recommendationId() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK29QDeclarativeSearchResultModel16recommendationIdEv(
    const QDeclarativeSearchResultModel *self) {
  return new QString(self->recommendationId());
}

//  void QDeclarativeSearchResultModel::setRecommendationId(const QString
//      &recommendationId)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QDeclarativeSearchResultModel19setRecommendationIdERK7QString(
    QDeclarativeSearchResultModel *self,
    const QString *recommendationId) {
  self->setRecommendationId(*recommendationId);
}

//  QDeclarativeSearchResultModel::RelevanceHint
//      QDeclarativeSearchResultModel::relevanceHint() const
extern "C" Q_DECL_EXPORT
QDeclarativeSearchResultModel::RelevanceHint ritual_ZNK29QDeclarativeSearchResultModel13relevanceHintEv(
    const QDeclarativeSearchResultModel *self) {
  return self->relevanceHint();
}

//  void QDeclarativeSearchResultModel::setRelevanceHint(QDeclarativeSearchRe
//      sultModel::RelevanceHint hint)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QDeclarativeSearchResultModel16setRelevanceHintENS_13RelevanceHintE(
    QDeclarativeSearchResultModel *self,
    QDeclarativeSearchResultModel::RelevanceHint hint) {
  self->setRelevanceHint(hint);
}

//  QDeclarativePlace::Visibility
//      QDeclarativeSearchResultModel::visibilityScope() const
extern "C" Q_DECL_EXPORT
QDeclarativePlace::Visibility ritual_ZNK29QDeclarativeSearchResultModel15visibilityScopeEv(
    const QDeclarativeSearchResultModel *self) {
  return self->visibilityScope();
}

//  void QDeclarativeSearchResultModel::setVisibilityScope(QDeclarativePlace:
//      :Visibility visibilityScope)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QDeclarativeSearchResultModel18setVisibilityScopeEN17QDeclarativePlace10VisibilityE(
    QDeclarativeSearchResultModel *self,
    QDeclarativePlace::Visibility visibilityScope) {
  self->setVisibilityScope(visibilityScope);
}

//  QDeclarativeGeoServiceProvider
//      *QDeclarativeSearchResultModel::favoritesPlugin() const
extern "C" Q_DECL_EXPORT
QDeclarativeGeoServiceProvider *ritual_ZNK29QDeclarativeSearchResultModel15favoritesPluginEv(
    const QDeclarativeSearchResultModel *self) {
  return self->favoritesPlugin();
}

//  void QDeclarativeSearchResultModel::setFavoritesPlugin(QDeclarativeGeoSer
//      viceProvider *plugin)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QDeclarativeSearchResultModel18setFavoritesPluginEP30QDeclarativeGeoServiceProvider(
    QDeclarativeSearchResultModel *self,
    QDeclarativeGeoServiceProvider *plugin) {
  self->setFavoritesPlugin(plugin);
}

//  QVariantMap QDeclarativeSearchResultModel::favoritesMatchParameters()
//      const
extern "C" Q_DECL_EXPORT
QMap<QString, QVariant> *ritual_ZNK29QDeclarativeSearchResultModel24favoritesMatchParametersEv(
    const QDeclarativeSearchResultModel *self) {
  return new QMap<QString, QVariant>(self->favoritesMatchParameters());
}

//  void QDeclarativeSearchResultModel::setFavoritesMatchParameters(const
//      QVariantMap &parameters)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QDeclarativeSearchResultModel27setFavoritesMatchParametersERK4QMapI7QString8QVariantE(
    QDeclarativeSearchResultModel *self,
    const QMap<QString, QVariant> *parameters) {
  self->setFavoritesMatchParameters(*parameters);
}

//  int QDeclarativeSearchResultModel::rowCount(const QModelIndex &parent)
//      const
extern "C" Q_DECL_EXPORT
int ritual_ZNK29QDeclarativeSearchResultModel8rowCountERK11QModelIndex(
    const QDeclarativeSearchResultModel *self,
    const QModelIndex *parent) {
  return self->rowCount(*parent);
}

//  void QDeclarativeSearchResultModel::clearData(bool suppressSignal)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QDeclarativeSearchResultModel9clearDataEb(
    QDeclarativeSearchResultModel *self,
    bool suppressSignal) {
  self->clearData(suppressSignal);
}

//  QVariant QDeclarativeSearchResultModel::data(const QModelIndex &index,
//      int role) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK29QDeclarativeSearchResultModel4dataERK11QModelIndexi(
    const QDeclarativeSearchResultModel *self,
    const QModelIndex *index,
    int role) {
  return new QVariant(self->data(*index, role));
}

//  QVariant QDeclarativeSearchResultModel::data(int index, const QString
//      &roleName) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK29QDeclarativeSearchResultModel4dataEiRK7QString(
    const QDeclarativeSearchResultModel *self,
    int index,
    const QString *roleName) {
  return new QVariant(self->data(index, *roleName));
}

//  QHash<int, QByteArray> QDeclarativeSearchResultModel::roleNames() const
extern "C" Q_DECL_EXPORT
QHash<int, QByteArray> *ritual_ZNK29QDeclarativeSearchResultModel9roleNamesEv(
    const QDeclarativeSearchResultModel *self) {
  return new QHash<int, QByteArray>(self->roleNames());
}

//  void QDeclarativeSearchResultModel::updateWith(int proposedSearchIndex)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QDeclarativeSearchResultModel10updateWithEi(
    QDeclarativeSearchResultModel *self,
    int proposedSearchIndex) {
  self->updateWith(proposedSearchIndex);
}

//  void QDeclarativeSearchResultModel::searchTermChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QDeclarativeSearchResultModel17searchTermChangedEv(
    QDeclarativeSearchResultModel *self) {
  self->searchTermChanged();
}

//  void QDeclarativeSearchResultModel::categoriesChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QDeclarativeSearchResultModel17categoriesChangedEv(
    QDeclarativeSearchResultModel *self) {
  self->categoriesChanged();
}

//  void QDeclarativeSearchResultModel::recommendationIdChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QDeclarativeSearchResultModel23recommendationIdChangedEv(
    QDeclarativeSearchResultModel *self) {
  self->recommendationIdChanged();
}

//  void QDeclarativeSearchResultModel::relevanceHintChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QDeclarativeSearchResultModel20relevanceHintChangedEv(
    QDeclarativeSearchResultModel *self) {
  self->relevanceHintChanged();
}

//  void QDeclarativeSearchResultModel::visibilityScopeChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QDeclarativeSearchResultModel22visibilityScopeChangedEv(
    QDeclarativeSearchResultModel *self) {
  self->visibilityScopeChanged();
}

//  void QDeclarativeSearchResultModel::rowCountChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QDeclarativeSearchResultModel15rowCountChangedEv(
    QDeclarativeSearchResultModel *self) {
  self->rowCountChanged();
}

//  void QDeclarativeSearchResultModel::favoritesPluginChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QDeclarativeSearchResultModel22favoritesPluginChangedEv(
    QDeclarativeSearchResultModel *self) {
  self->favoritesPluginChanged();
}

//  void QDeclarativeSearchResultModel::favoritesMatchParametersChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QDeclarativeSearchResultModel31favoritesMatchParametersChangedEv(
    QDeclarativeSearchResultModel *self) {
  self->favoritesMatchParametersChanged();
}

//  void QDeclarativeSearchResultModel::dataChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QDeclarativeSearchResultModel11dataChangedEv(
    QDeclarativeSearchResultModel *self) {
  self->dataChanged();
}

//  void QDeclarativeSearchResultModel::incrementalChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QDeclarativeSearchResultModel18incrementalChangedEv(
    QDeclarativeSearchResultModel *self) {
  self->incrementalChanged();
}

//  QPlaceReply *QDeclarativeSearchResultModel::sendQuery(QPlaceManager
//      *manager, const QPlaceSearchRequest &request)
extern "C" Q_DECL_EXPORT
QPlaceReply *ritual_ZN29QDeclarativeSearchResultModel9sendQueryEP13QPlaceManagerRK19QPlaceSearchRequest(
    QDeclarativeSearchResultModel *self,
    QPlaceManager *manager,
    const QPlaceSearchRequest *request) {
  return self->sendQuery(manager, *request);
}

//  void QDeclarativeSearchResultModel::initializePlugin(QDeclarativeGeoServi
//      ceProvider *plugin)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QDeclarativeSearchResultModel16initializePluginEP30QDeclarativeGeoServiceProvider(
    QDeclarativeSearchResultModel *self,
    QDeclarativeGeoServiceProvider *plugin) {
  self->initializePlugin(plugin);
}

//  void QDeclarativeSearchResultModel::queryFinished()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QDeclarativeSearchResultModel13queryFinishedEv(
    QDeclarativeSearchResultModel *self) {
  self->queryFinished();
}

//  void QDeclarativeSearchResultModel::onContentUpdated()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QDeclarativeSearchResultModel16onContentUpdatedEv(
    QDeclarativeSearchResultModel *self) {
  self->onContentUpdated();
}

//  void QDeclarativeSearchResultModel::updateLayout(const QList<QPlace>
//      &favoritePlaces)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QDeclarativeSearchResultModel12updateLayoutERK5QListI6QPlaceE(
    QDeclarativeSearchResultModel *self,
    const QList<QPlace> *favoritePlaces) {
  self->updateLayout(*favoritePlaces);
}

//  void QDeclarativeSearchResultModel::placeUpdated(const QString &placeId)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QDeclarativeSearchResultModel12placeUpdatedERK7QString(
    QDeclarativeSearchResultModel *self,
    const QString *placeId) {
  self->placeUpdated(*placeId);
}

//  void QDeclarativeSearchResultModel::placeRemoved(const QString &placeId)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QDeclarativeSearchResultModel12placeRemovedERK7QString(
    QDeclarativeSearchResultModel *self,
    const QString *placeId) {
  self->placeRemoved(*placeId);
}

//  int QDeclarativeSearchResultModel::getRow(const QString &placeId) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK29QDeclarativeSearchResultModel6getRowERK7QString(
    const QDeclarativeSearchResultModel *self,
    const QString *placeId) {
  return self->getRow(*placeId);
}

//  QList<QPlaceSearchResult>
//      QDeclarativeSearchResultModel::resultsFromPages() const
extern "C" Q_DECL_EXPORT
QList<QPlaceSearchResult> *ritual_ZNK29QDeclarativeSearchResultModel16resultsFromPagesEv(
    const QDeclarativeSearchResultModel *self) {
  return new QList<QPlaceSearchResult>(self->resultsFromPages());
}

//  void QDeclarativeSearchResultModel::removePageRow(int row)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QDeclarativeSearchResultModel13removePageRowEi(
    QDeclarativeSearchResultModel *self,
    int row) {
  self->removePageRow(row);
}

//  a Python function taken by a CuteQDeclarativeSearchResultModel, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QDeclarativeSearchResultModel(
    QDeclarativeSearchResultModel *self,
    const char *key,
    void *call) {
  return static_cast<CuteQDeclarativeSearchResultModel *>(self)->take(key, call);
}

//  the method list moc wrote for QDeclarativeSearchResultModel, for the
//      extra method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QDeclarativeSearchResultModel() {
  return &QDeclarativeSearchResultModel::staticMetaObject;
}

//  int QDeclarativeSearchResultModel::rowCount(const QModelIndex &parent)
//      const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK29QDeclarativeSearchResultModel8rowCountERK11QModelIndex(
    const QDeclarativeSearchResultModel *self,
    const QModelIndex *parent) {
  return self->QDeclarativeSearchResultModel::rowCount(*parent);
}

//  void QDeclarativeSearchResultModel::clearData(bool suppressSignal)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN29QDeclarativeSearchResultModel9clearDataEb(
    QDeclarativeSearchResultModel *self,
    bool suppressSignal) {
  self->QDeclarativeSearchResultModel::clearData(suppressSignal);
}

//  QVariant QDeclarativeSearchResultModel::data(const QModelIndex &index,
//      int role) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZNK29QDeclarativeSearchResultModel4dataERK11QModelIndexi(
    const QDeclarativeSearchResultModel *self,
    const QModelIndex *index,
    int role) {
  return new QVariant(
      self->QDeclarativeSearchResultModel::data(
          *index,
          role));
}

//  QPlaceReply *QDeclarativeSearchResultModel::sendQuery(QPlaceManager
//      *manager, const QPlaceSearchRequest &request)
extern "C" Q_DECL_EXPORT
QPlaceReply *ritual_own_ZN29QDeclarativeSearchResultModel9sendQueryEP13QPlaceManagerRK19QPlaceSearchRequest(
    QDeclarativeSearchResultModel *self,
    QPlaceManager *manager,
    const QPlaceSearchRequest *request) {
  return static_cast<OwnQDeclarativeSearchResultModel *>(self)->OwnQDeclarativeSearchResultModel::sendQuery(
      manager,
      *request);
}

//  void QDeclarativeSearchResultModel::initializePlugin(QDeclarativeGeoServi
//      ceProvider *plugin)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN29QDeclarativeSearchResultModel16initializePluginEP30QDeclarativeGeoServiceProvider(
    QDeclarativeSearchResultModel *self,
    QDeclarativeGeoServiceProvider *plugin) {
  static_cast<OwnQDeclarativeSearchResultModel *>(self)->OwnQDeclarativeSearchResultModel::initializePlugin(
      plugin);
}

//  void QDeclarativeSearchResultModel::queryFinished()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN29QDeclarativeSearchResultModel13queryFinishedEv(
    QDeclarativeSearchResultModel *self) {
  static_cast<OwnQDeclarativeSearchResultModel *>(self)->OwnQDeclarativeSearchResultModel::queryFinished();
}

//  void QDeclarativeSearchResultModel::onContentUpdated()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN29QDeclarativeSearchResultModel16onContentUpdatedEv(
    QDeclarativeSearchResultModel *self) {
  static_cast<OwnQDeclarativeSearchResultModel *>(self)->OwnQDeclarativeSearchResultModel::onContentUpdated();
}

//  a QQmlListProperty<QDeclarativeCategory> a ritual of
//      QDeclarativeSearchResultModel gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QDeclarativeSearchResultModel__QQmlListProperty_QDeclarativeCategory(
    QQmlListProperty<QDeclarativeCategory> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtLocation/6.12.0/QtLocation/private/qdeclarativecategory_p.h>
#include <QtLocation/6.12.0/QtLocation/private/qdeclarativeplace_p.h>
#include <QtLocation/qplaceicon.h>

//  reads the data member QList<QDeclarativeCategory *>
//      QDeclarativeSearchResultModel::m_categories
extern "C" Q_DECL_EXPORT
QList<QDeclarativeCategory *> *ritual_get_29QDeclarativeSearchResultModel12m_categories(
    QDeclarativeSearchResultModel *self) {
  return &self->m_categories;
}

//  writes the data member QList<QDeclarativeCategory *>
//      QDeclarativeSearchResultModel::m_categories
extern "C" Q_DECL_EXPORT
void ritual_set_29QDeclarativeSearchResultModel12m_categories(
    QDeclarativeSearchResultModel *self,
    const QList<QDeclarativeCategory *> *value) {
  self->m_categories = *value;
}

//  reads the data member QLocation::VisibilityScope
//      QDeclarativeSearchResultModel::m_visibilityScope
extern "C" Q_DECL_EXPORT
int ritual_get_29QDeclarativeSearchResultModel17m_visibilityScope(
    QDeclarativeSearchResultModel *self) {
  return static_cast<int>(self->m_visibilityScope.toInt());
}

//  writes the data member QLocation::VisibilityScope
//      QDeclarativeSearchResultModel::m_visibilityScope
extern "C" Q_DECL_EXPORT
void ritual_set_29QDeclarativeSearchResultModel17m_visibilityScope(
    QDeclarativeSearchResultModel *self,
    int value) {
  self->m_visibilityScope = QFlags<QLocation::Visibility>::fromInt(value);
}

//  reads the data member QList<QPlaceSearchResult>
//      QDeclarativeSearchResultModel::m_results
extern "C" Q_DECL_EXPORT
QList<QPlaceSearchResult> *ritual_get_29QDeclarativeSearchResultModel9m_results(
    QDeclarativeSearchResultModel *self) {
  return &self->m_results;
}

//  writes the data member QList<QPlaceSearchResult>
//      QDeclarativeSearchResultModel::m_results
extern "C" Q_DECL_EXPORT
void ritual_set_29QDeclarativeSearchResultModel9m_results(
    QDeclarativeSearchResultModel *self,
    const QList<QPlaceSearchResult> *value) {
  self->m_results = *value;
}

//  reads the data member QList<QPlaceSearchResult>
//      QDeclarativeSearchResultModel::m_resultsBuffer
extern "C" Q_DECL_EXPORT
QList<QPlaceSearchResult> *ritual_get_29QDeclarativeSearchResultModel15m_resultsBuffer(
    QDeclarativeSearchResultModel *self) {
  return &self->m_resultsBuffer;
}

//  writes the data member QList<QPlaceSearchResult>
//      QDeclarativeSearchResultModel::m_resultsBuffer
extern "C" Q_DECL_EXPORT
void ritual_set_29QDeclarativeSearchResultModel15m_resultsBuffer(
    QDeclarativeSearchResultModel *self,
    const QList<QPlaceSearchResult> *value) {
  self->m_resultsBuffer = *value;
}

//  reads the data member QList<QDeclarativePlace *>
//      QDeclarativeSearchResultModel::m_places
extern "C" Q_DECL_EXPORT
QList<QDeclarativePlace *> *ritual_get_29QDeclarativeSearchResultModel8m_places(
    QDeclarativeSearchResultModel *self) {
  return &self->m_places;
}

//  writes the data member QList<QDeclarativePlace *>
//      QDeclarativeSearchResultModel::m_places
extern "C" Q_DECL_EXPORT
void ritual_set_29QDeclarativeSearchResultModel8m_places(
    QDeclarativeSearchResultModel *self,
    const QList<QDeclarativePlace *> *value) {
  self->m_places = *value;
}

//  reads the data member QList<QPlaceIcon>
//      QDeclarativeSearchResultModel::m_icons
extern "C" Q_DECL_EXPORT
QList<QPlaceIcon> *ritual_get_29QDeclarativeSearchResultModel7m_icons(
    QDeclarativeSearchResultModel *self) {
  return &self->m_icons;
}

//  writes the data member QList<QPlaceIcon>
//      QDeclarativeSearchResultModel::m_icons
extern "C" Q_DECL_EXPORT
void ritual_set_29QDeclarativeSearchResultModel7m_icons(
    QDeclarativeSearchResultModel *self,
    const QList<QPlaceIcon> *value) {
  self->m_icons = *value;
}

//  reads the data member QDeclarativeGeoServiceProvider *
//      QDeclarativeSearchResultModel::m_favoritesPlugin
extern "C" Q_DECL_EXPORT
QDeclarativeGeoServiceProvider *ritual_get_29QDeclarativeSearchResultModel17m_favoritesPlugin(
    QDeclarativeSearchResultModel *self) {
  return self->m_favoritesPlugin;
}

//  writes the data member QDeclarativeGeoServiceProvider *
//      QDeclarativeSearchResultModel::m_favoritesPlugin
extern "C" Q_DECL_EXPORT
void ritual_set_29QDeclarativeSearchResultModel17m_favoritesPlugin(
    QDeclarativeSearchResultModel *self,
    QDeclarativeGeoServiceProvider *value) {
  self->m_favoritesPlugin = value;
}

//  reads the data member QVariantMap
//      QDeclarativeSearchResultModel::m_matchParameters
extern "C" Q_DECL_EXPORT
QMap<QString, QVariant> *ritual_get_29QDeclarativeSearchResultModel17m_matchParameters(
    QDeclarativeSearchResultModel *self) {
  return &self->m_matchParameters;
}

//  writes the data member QVariantMap
//      QDeclarativeSearchResultModel::m_matchParameters
extern "C" Q_DECL_EXPORT
void ritual_set_29QDeclarativeSearchResultModel17m_matchParameters(
    QDeclarativeSearchResultModel *self,
    const QMap<QString, QVariant> *value) {
  self->m_matchParameters = *value;
}

//  reads the data member bool QDeclarativeSearchResultModel::m_incremental
extern "C" Q_DECL_EXPORT
bool ritual_get_29QDeclarativeSearchResultModel13m_incremental(
    QDeclarativeSearchResultModel *self) {
  return self->m_incremental;
}

//  writes the data member bool QDeclarativeSearchResultModel::m_incremental
extern "C" Q_DECL_EXPORT
void ritual_set_29QDeclarativeSearchResultModel13m_incremental(
    QDeclarativeSearchResultModel *self,
    bool value) {
  self->m_incremental = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QHash<int, QByteArray> QDeclarativeSearchResultModel::roleNames() const
extern "C" Q_DECL_EXPORT
QHash<int, QByteArray> *ritual_own_ZNK29QDeclarativeSearchResultModel9roleNamesEv(
    const QDeclarativeSearchResultModel *self) {
  return new QHash<int, QByteArray>(
      self->QDeclarativeSearchResultModel::roleNames());
}
