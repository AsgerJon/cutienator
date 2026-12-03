//  Written by dev_tooling.RitualGenerator from the records of QtLocation/6.1
//  2.0/QtLocation/private/qdeclarativesearchsuggestionmodel_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/qglobal.h>
#include <QtLocation/6.12.0/QtLocation/private/qlocationglobal_p.h>
#include <QtLocation/QtLocation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/6.12.0/QtLocation/private/qdeclarativesearchsuggestionmodel_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#if QT_CONFIG(itemmodel)
#include <QtCore/qabstractitemmodel.h>
#endif
#include <QtCore/qvariant.h>
#include <QtCore/qbytearray.h>
#include <QtLocation/qplacesearchrequest.h>
#include <QtCore/qsize.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>
#include <cstring>

//  Only a class built on QDeclarativeSearchSuggestionModel may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQDeclarativeSearchSuggestionModel : QDeclarativeSearchSuggestionModel {
  using QDeclarativeSearchSuggestionModel::queryFinished;
  using QDeclarativeSearchSuggestionModel::sendQuery;
};

//  A QDeclarativeSearchSuggestionModel that Python can take functions over in. Every QDeclarativeSearchSuggestionModel
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQDeclarativeSearchSuggestionModelCall0)(const void *, bool, int *);
#if QT_CONFIG(itemmodel)
typedef int (*CuteQDeclarativeSearchSuggestionModelCall1)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QVariant * (*CuteQDeclarativeSearchSuggestionModelCall2)(const void *, const QModelIndex *, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QHash<int, QByteArray> * (*CuteQDeclarativeSearchSuggestionModelCall3)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
typedef void (*CuteQDeclarativeSearchSuggestionModelCall4)(const void *, int *);
typedef void * (*CuteQDeclarativeSearchSuggestionModelCall5)(const void *, QPlaceManager *, const QPlaceSearchRequest *, int *);
typedef void (*CuteQDeclarativeSearchSuggestionModelCall6)(const void *, int *);
typedef void (*CuteQDeclarativeSearchSuggestionModelCall7)(const void *, int *);
typedef void (*CuteQDeclarativeSearchSuggestionModelCall8)(const void *, QDeclarativeGeoServiceProvider *, int *);
typedef void (*CuteQDeclarativeSearchSuggestionModelCall9)(const void *, int *);
#if QT_CONFIG(itemmodel)
typedef const QModelIndex * (*CuteQDeclarativeSearchSuggestionModelCall10)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QModelIndex * (*CuteQDeclarativeSearchSuggestionModelCall11)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQDeclarativeSearchSuggestionModelCall12)(const void *, const QMimeData *, int, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef int (*CuteQDeclarativeSearchSuggestionModelCall13)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QModelIndex * (*CuteQDeclarativeSearchSuggestionModelCall14)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef int (*CuteQDeclarativeSearchSuggestionModelCall15)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQDeclarativeSearchSuggestionModelCall16)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQDeclarativeSearchSuggestionModelCall17)(const void *, const QModelIndex *, const QVariant *, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QVariant * (*CuteQDeclarativeSearchSuggestionModelCall18)(const void *, int, int, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQDeclarativeSearchSuggestionModelCall19)(const void *, int, int, const QVariant *, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QMap<int, QVariant> * (*CuteQDeclarativeSearchSuggestionModelCall20)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQDeclarativeSearchSuggestionModelCall21)(const void *, const QModelIndex *, const QMap<int, QVariant> *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQDeclarativeSearchSuggestionModelCall22)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QList<QString> * (*CuteQDeclarativeSearchSuggestionModelCall23)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void * (*CuteQDeclarativeSearchSuggestionModelCall24)(const void *, const QList<QModelIndex> *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQDeclarativeSearchSuggestionModelCall25)(const void *, const QMimeData *, int, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef int (*CuteQDeclarativeSearchSuggestionModelCall26)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef int (*CuteQDeclarativeSearchSuggestionModelCall27)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQDeclarativeSearchSuggestionModelCall28)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQDeclarativeSearchSuggestionModelCall29)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQDeclarativeSearchSuggestionModelCall30)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQDeclarativeSearchSuggestionModelCall31)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQDeclarativeSearchSuggestionModelCall32)(const void *, const QModelIndex *, int, int, const QModelIndex *, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQDeclarativeSearchSuggestionModelCall33)(const void *, const QModelIndex *, int, int, const QModelIndex *, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQDeclarativeSearchSuggestionModelCall34)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQDeclarativeSearchSuggestionModelCall35)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQDeclarativeSearchSuggestionModelCall36)(const void *, int, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QModelIndex * (*CuteQDeclarativeSearchSuggestionModelCall37)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QList<QModelIndex> * (*CuteQDeclarativeSearchSuggestionModelCall38)(const void *, const QModelIndex *, int, const QVariant *, int, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QSize * (*CuteQDeclarativeSearchSuggestionModelCall39)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQDeclarativeSearchSuggestionModelCall40)(const void *, const QModelIndex *, const QModelRoleDataSpan *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQDeclarativeSearchSuggestionModelCall41)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQDeclarativeSearchSuggestionModelCall42)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQDeclarativeSearchSuggestionModelCall43)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQDeclarativeSearchSuggestionModelCall44)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQDeclarativeSearchSuggestionModelCall45)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDeclarativeSearchSuggestionModelCall46)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDeclarativeSearchSuggestionModelCall47)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDeclarativeSearchSuggestionModelCall48)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDeclarativeSearchSuggestionModelCall49)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQDeclarativeSearchSuggestionModelCall50)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQDeclarativeSearchSuggestionModel : public QDeclarativeSearchSuggestionModel {
public:
  using QDeclarativeSearchSuggestionModel::QDeclarativeSearchSuggestionModel;
  void *taken[51] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN27QDeclarativeSearchModelBase9clearDataEb")) {
      taken[0] = call;
      return true;
    }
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
    if (!std::strcmp(key, "_ZN27QDeclarativeSearchModelBase13queryFinishedEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN27QDeclarativeSearchModelBase9sendQueryEP13QPlaceManagerRK19QPlaceSearchRequest")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQmlParserStatus10classBeginEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQmlParserStatus17componentCompleteEv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN27QDeclarativeSearchModelBase16initializePluginEP30QDeclarativeGeoServiceProvider")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN27QDeclarativeSearchModelBase16onContentUpdatedEv")) {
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

  //  void QDeclarativeSearchSuggestionModel::clearData(bool
  //      suppressSignal)
  void clearData(bool suppressSignal) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQDeclarativeSearchSuggestionModelCall0 cuteCall = reinterpret_cast<CuteQDeclarativeSearchSuggestionModelCall0>(taken[0]);
      cuteCall(this, suppressSignal, &cuteHandled);
      if (cuteHandled) return;
    }
    QDeclarativeSearchSuggestionModel::clearData(suppressSignal);
  }

#if QT_CONFIG(itemmodel)
  //  int QDeclarativeSearchSuggestionModel::rowCount(const QModelIndex
  //      &parent) const
  int rowCount(const QModelIndex &parent) const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQDeclarativeSearchSuggestionModelCall1 cuteCall = reinterpret_cast<CuteQDeclarativeSearchSuggestionModelCall1>(taken[1]);
      int cuteGiven = cuteCall(this, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QDeclarativeSearchSuggestionModel::rowCount(parent);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QVariant QDeclarativeSearchSuggestionModel::data(const QModelIndex
  //      &index, int role) const
  QVariant data(const QModelIndex &index, int role) const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQDeclarativeSearchSuggestionModelCall2 cuteCall = reinterpret_cast<CuteQDeclarativeSearchSuggestionModelCall2>(taken[2]);
      const QVariant * cuteGiven = cuteCall(this, &index, role, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QDeclarativeSearchSuggestionModel::data(index, role);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QHash<int, QByteArray> QDeclarativeSearchSuggestionModel::roleNames()
  //      const
  QHash<int, QByteArray> roleNames() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQDeclarativeSearchSuggestionModelCall3 cuteCall = reinterpret_cast<CuteQDeclarativeSearchSuggestionModelCall3>(taken[3]);
      const QHash<int, QByteArray> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QDeclarativeSearchSuggestionModel::roleNames();
  }
#endif  // QT_CONFIG(itemmodel)

  //  void QDeclarativeSearchSuggestionModel::queryFinished()
  void queryFinished() override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQDeclarativeSearchSuggestionModelCall4 cuteCall = reinterpret_cast<CuteQDeclarativeSearchSuggestionModelCall4>(taken[4]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QDeclarativeSearchSuggestionModel::queryFinished();
  }

  //  QPlaceReply
  //      *QDeclarativeSearchSuggestionModel::sendQuery(QPlaceManager
  //      *manager, const QPlaceSearchRequest &request)
  QPlaceReply *sendQuery(
      QPlaceManager *manager,
      const QPlaceSearchRequest &request) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQDeclarativeSearchSuggestionModelCall5 cuteCall = reinterpret_cast<CuteQDeclarativeSearchSuggestionModelCall5>(taken[5]);
      void * cuteGiven = cuteCall(this, manager, &request, &cuteHandled);
      if (cuteHandled) return static_cast<QPlaceReply *>(cuteGiven);
    }
    return QDeclarativeSearchSuggestionModel::sendQuery(manager, request);
  }

  //  void QDeclarativeSearchModelBase::classBegin()
  void classBegin() override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQDeclarativeSearchSuggestionModelCall6 cuteCall = reinterpret_cast<CuteQDeclarativeSearchSuggestionModelCall6>(taken[6]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QDeclarativeSearchModelBase::classBegin();
  }

  //  void QDeclarativeSearchModelBase::componentComplete()
  void componentComplete() override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQDeclarativeSearchSuggestionModelCall7 cuteCall = reinterpret_cast<CuteQDeclarativeSearchSuggestionModelCall7>(taken[7]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QDeclarativeSearchModelBase::componentComplete();
  }

  //  void QDeclarativeSearchModelBase::initializePlugin(QDeclarativeGeoSer
  //      viceProvider *plugin)
  void initializePlugin(QDeclarativeGeoServiceProvider *plugin) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQDeclarativeSearchSuggestionModelCall8 cuteCall = reinterpret_cast<CuteQDeclarativeSearchSuggestionModelCall8>(taken[8]);
      cuteCall(this, plugin, &cuteHandled);
      if (cuteHandled) return;
    }
    QDeclarativeSearchModelBase::initializePlugin(plugin);
  }

  //  void QDeclarativeSearchModelBase::onContentUpdated()
  void onContentUpdated() override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQDeclarativeSearchSuggestionModelCall9 cuteCall = reinterpret_cast<CuteQDeclarativeSearchSuggestionModelCall9>(taken[9]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QDeclarativeSearchModelBase::onContentUpdated();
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
      CuteQDeclarativeSearchSuggestionModelCall10 cuteCall = reinterpret_cast<CuteQDeclarativeSearchSuggestionModelCall10>(taken[10]);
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
      CuteQDeclarativeSearchSuggestionModelCall11 cuteCall = reinterpret_cast<CuteQDeclarativeSearchSuggestionModelCall11>(taken[11]);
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
      CuteQDeclarativeSearchSuggestionModelCall12 cuteCall = reinterpret_cast<CuteQDeclarativeSearchSuggestionModelCall12>(taken[12]);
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
      CuteQDeclarativeSearchSuggestionModelCall13 cuteCall = reinterpret_cast<CuteQDeclarativeSearchSuggestionModelCall13>(taken[13]);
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
      CuteQDeclarativeSearchSuggestionModelCall14 cuteCall = reinterpret_cast<CuteQDeclarativeSearchSuggestionModelCall14>(taken[14]);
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
      CuteQDeclarativeSearchSuggestionModelCall15 cuteCall = reinterpret_cast<CuteQDeclarativeSearchSuggestionModelCall15>(taken[15]);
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
      CuteQDeclarativeSearchSuggestionModelCall16 cuteCall = reinterpret_cast<CuteQDeclarativeSearchSuggestionModelCall16>(taken[16]);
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
      CuteQDeclarativeSearchSuggestionModelCall17 cuteCall = reinterpret_cast<CuteQDeclarativeSearchSuggestionModelCall17>(taken[17]);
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
      CuteQDeclarativeSearchSuggestionModelCall18 cuteCall = reinterpret_cast<CuteQDeclarativeSearchSuggestionModelCall18>(taken[18]);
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
      CuteQDeclarativeSearchSuggestionModelCall19 cuteCall = reinterpret_cast<CuteQDeclarativeSearchSuggestionModelCall19>(taken[19]);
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
      CuteQDeclarativeSearchSuggestionModelCall20 cuteCall = reinterpret_cast<CuteQDeclarativeSearchSuggestionModelCall20>(taken[20]);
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
      CuteQDeclarativeSearchSuggestionModelCall21 cuteCall = reinterpret_cast<CuteQDeclarativeSearchSuggestionModelCall21>(taken[21]);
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
      CuteQDeclarativeSearchSuggestionModelCall22 cuteCall = reinterpret_cast<CuteQDeclarativeSearchSuggestionModelCall22>(taken[22]);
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
      CuteQDeclarativeSearchSuggestionModelCall23 cuteCall = reinterpret_cast<CuteQDeclarativeSearchSuggestionModelCall23>(taken[23]);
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
      CuteQDeclarativeSearchSuggestionModelCall24 cuteCall = reinterpret_cast<CuteQDeclarativeSearchSuggestionModelCall24>(taken[24]);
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
      CuteQDeclarativeSearchSuggestionModelCall25 cuteCall = reinterpret_cast<CuteQDeclarativeSearchSuggestionModelCall25>(taken[25]);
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
      CuteQDeclarativeSearchSuggestionModelCall26 cuteCall = reinterpret_cast<CuteQDeclarativeSearchSuggestionModelCall26>(taken[26]);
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
      CuteQDeclarativeSearchSuggestionModelCall27 cuteCall = reinterpret_cast<CuteQDeclarativeSearchSuggestionModelCall27>(taken[27]);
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
      CuteQDeclarativeSearchSuggestionModelCall28 cuteCall = reinterpret_cast<CuteQDeclarativeSearchSuggestionModelCall28>(taken[28]);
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
      CuteQDeclarativeSearchSuggestionModelCall29 cuteCall = reinterpret_cast<CuteQDeclarativeSearchSuggestionModelCall29>(taken[29]);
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
      CuteQDeclarativeSearchSuggestionModelCall30 cuteCall = reinterpret_cast<CuteQDeclarativeSearchSuggestionModelCall30>(taken[30]);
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
      CuteQDeclarativeSearchSuggestionModelCall31 cuteCall = reinterpret_cast<CuteQDeclarativeSearchSuggestionModelCall31>(taken[31]);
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
      CuteQDeclarativeSearchSuggestionModelCall32 cuteCall = reinterpret_cast<CuteQDeclarativeSearchSuggestionModelCall32>(taken[32]);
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
      CuteQDeclarativeSearchSuggestionModelCall33 cuteCall = reinterpret_cast<CuteQDeclarativeSearchSuggestionModelCall33>(taken[33]);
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
      CuteQDeclarativeSearchSuggestionModelCall34 cuteCall = reinterpret_cast<CuteQDeclarativeSearchSuggestionModelCall34>(taken[34]);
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
      CuteQDeclarativeSearchSuggestionModelCall35 cuteCall = reinterpret_cast<CuteQDeclarativeSearchSuggestionModelCall35>(taken[35]);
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
      CuteQDeclarativeSearchSuggestionModelCall36 cuteCall = reinterpret_cast<CuteQDeclarativeSearchSuggestionModelCall36>(taken[36]);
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
      CuteQDeclarativeSearchSuggestionModelCall37 cuteCall = reinterpret_cast<CuteQDeclarativeSearchSuggestionModelCall37>(taken[37]);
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
      CuteQDeclarativeSearchSuggestionModelCall38 cuteCall = reinterpret_cast<CuteQDeclarativeSearchSuggestionModelCall38>(taken[38]);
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
      CuteQDeclarativeSearchSuggestionModelCall39 cuteCall = reinterpret_cast<CuteQDeclarativeSearchSuggestionModelCall39>(taken[39]);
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
      CuteQDeclarativeSearchSuggestionModelCall40 cuteCall = reinterpret_cast<CuteQDeclarativeSearchSuggestionModelCall40>(taken[40]);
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
      CuteQDeclarativeSearchSuggestionModelCall41 cuteCall = reinterpret_cast<CuteQDeclarativeSearchSuggestionModelCall41>(taken[41]);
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
      CuteQDeclarativeSearchSuggestionModelCall42 cuteCall = reinterpret_cast<CuteQDeclarativeSearchSuggestionModelCall42>(taken[42]);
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
      CuteQDeclarativeSearchSuggestionModelCall43 cuteCall = reinterpret_cast<CuteQDeclarativeSearchSuggestionModelCall43>(taken[43]);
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
      CuteQDeclarativeSearchSuggestionModelCall44 cuteCall = reinterpret_cast<CuteQDeclarativeSearchSuggestionModelCall44>(taken[44]);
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
      CuteQDeclarativeSearchSuggestionModelCall45 cuteCall = reinterpret_cast<CuteQDeclarativeSearchSuggestionModelCall45>(taken[45]);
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
      CuteQDeclarativeSearchSuggestionModelCall46 cuteCall = reinterpret_cast<CuteQDeclarativeSearchSuggestionModelCall46>(taken[46]);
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
      CuteQDeclarativeSearchSuggestionModelCall47 cuteCall = reinterpret_cast<CuteQDeclarativeSearchSuggestionModelCall47>(taken[47]);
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
      CuteQDeclarativeSearchSuggestionModelCall48 cuteCall = reinterpret_cast<CuteQDeclarativeSearchSuggestionModelCall48>(taken[48]);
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
      CuteQDeclarativeSearchSuggestionModelCall49 cuteCall = reinterpret_cast<CuteQDeclarativeSearchSuggestionModelCall49>(taken[49]);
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
      CuteQDeclarativeSearchSuggestionModelCall50 cuteCall = reinterpret_cast<CuteQDeclarativeSearchSuggestionModelCall50>(taken[50]);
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
    return cuteClassMeta ? cuteClassMeta : QDeclarativeSearchSuggestionModel::metaObject();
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
    return QDeclarativeSearchSuggestionModel::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QDeclarativeSearchSuggestionModel::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK33QDeclarativeSearchSuggestionModel10metaObjectEv(
    const QDeclarativeSearchSuggestionModel *self) {
  return self->metaObject();
}

//  void *QDeclarativeSearchSuggestionModel::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN33QDeclarativeSearchSuggestionModel11qt_metacastEPKc(
    QDeclarativeSearchSuggestionModel *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QDeclarativeSearchSuggestionModel::qt_metacall(QMetaObject::Call a0,
//      int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN33QDeclarativeSearchSuggestionModel11qt_metacallEN11QMetaObject4CallEiPPv(
    QDeclarativeSearchSuggestionModel *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QDeclarativeSearchSuggestionModel::tr(const char *s, const char
//      *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN33QDeclarativeSearchSuggestionModel2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QDeclarativeSearchSuggestionModel::tr(s, c, n));
}

//  QDeclarativeSearchSuggestionModel::QDeclarativeSearchSuggestionModel(QObj
//      ect *parent)
extern "C" Q_DECL_EXPORT
QDeclarativeSearchSuggestionModel *ritual_ZN33QDeclarativeSearchSuggestionModelC1EP7QObject(
    QObject *parent) {
  return new CuteQDeclarativeSearchSuggestionModel(parent);
}

//  QDeclarativeSearchSuggestionModel::~QDeclarativeSearchSuggestionModel()
extern "C" Q_DECL_EXPORT
void ritual_ZN33QDeclarativeSearchSuggestionModelD1Ev(
    QDeclarativeSearchSuggestionModel *self) {
  delete self;
}

//  QString QDeclarativeSearchSuggestionModel::searchTerm() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK33QDeclarativeSearchSuggestionModel10searchTermEv(
    const QDeclarativeSearchSuggestionModel *self) {
  return new QString(self->searchTerm());
}

//  void QDeclarativeSearchSuggestionModel::setSearchTerm(const QString
//      &searchTerm)
extern "C" Q_DECL_EXPORT
void ritual_ZN33QDeclarativeSearchSuggestionModel13setSearchTermERK7QString(
    QDeclarativeSearchSuggestionModel *self,
    const QString *searchTerm) {
  self->setSearchTerm(*searchTerm);
}

//  QStringList QDeclarativeSearchSuggestionModel::suggestions() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK33QDeclarativeSearchSuggestionModel11suggestionsEv(
    const QDeclarativeSearchSuggestionModel *self) {
  return new QList<QString>(self->suggestions());
}

//  void QDeclarativeSearchSuggestionModel::clearData(bool suppressSignal)
extern "C" Q_DECL_EXPORT
void ritual_ZN33QDeclarativeSearchSuggestionModel9clearDataEb(
    QDeclarativeSearchSuggestionModel *self,
    bool suppressSignal) {
  self->clearData(suppressSignal);
}

//  int QDeclarativeSearchSuggestionModel::rowCount(const QModelIndex
//      &parent) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK33QDeclarativeSearchSuggestionModel8rowCountERK11QModelIndex(
    const QDeclarativeSearchSuggestionModel *self,
    const QModelIndex *parent) {
  return self->rowCount(*parent);
}

//  QVariant QDeclarativeSearchSuggestionModel::data(const QModelIndex
//      &index, int role) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK33QDeclarativeSearchSuggestionModel4dataERK11QModelIndexi(
    const QDeclarativeSearchSuggestionModel *self,
    const QModelIndex *index,
    int role) {
  return new QVariant(self->data(*index, role));
}

//  QHash<int, QByteArray> QDeclarativeSearchSuggestionModel::roleNames()
//      const
extern "C" Q_DECL_EXPORT
QHash<int, QByteArray> *ritual_ZNK33QDeclarativeSearchSuggestionModel9roleNamesEv(
    const QDeclarativeSearchSuggestionModel *self) {
  return new QHash<int, QByteArray>(self->roleNames());
}

//  void QDeclarativeSearchSuggestionModel::queryFinished()
extern "C" Q_DECL_EXPORT
void ritual_ZN33QDeclarativeSearchSuggestionModel13queryFinishedEv(
    QDeclarativeSearchSuggestionModel *self) {
  self->queryFinished();
}

//  void QDeclarativeSearchSuggestionModel::searchTermChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN33QDeclarativeSearchSuggestionModel17searchTermChangedEv(
    QDeclarativeSearchSuggestionModel *self) {
  self->searchTermChanged();
}

//  void QDeclarativeSearchSuggestionModel::suggestionsChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN33QDeclarativeSearchSuggestionModel18suggestionsChangedEv(
    QDeclarativeSearchSuggestionModel *self) {
  self->suggestionsChanged();
}

//  QPlaceReply *QDeclarativeSearchSuggestionModel::sendQuery(QPlaceManager
//      *manager, const QPlaceSearchRequest &request)
extern "C" Q_DECL_EXPORT
QPlaceReply *ritual_ZN33QDeclarativeSearchSuggestionModel9sendQueryEP13QPlaceManagerRK19QPlaceSearchRequest(
    QDeclarativeSearchSuggestionModel *self,
    QPlaceManager *manager,
    const QPlaceSearchRequest *request) {
  return self->sendQuery(manager, *request);
}

//  a Python function taken by a CuteQDeclarativeSearchSuggestionModel, for
//      the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QDeclarativeSearchSuggestionModel(
    QDeclarativeSearchSuggestionModel *self,
    const char *key,
    void *call) {
  return static_cast<CuteQDeclarativeSearchSuggestionModel *>(self)->take(key, call);
}

//  the method list moc wrote for QDeclarativeSearchSuggestionModel, for the
//      extra method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QDeclarativeSearchSuggestionModel() {
  return &QDeclarativeSearchSuggestionModel::staticMetaObject;
}

//  void QDeclarativeSearchSuggestionModel::clearData(bool suppressSignal)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN33QDeclarativeSearchSuggestionModel9clearDataEb(
    QDeclarativeSearchSuggestionModel *self,
    bool suppressSignal) {
  self->QDeclarativeSearchSuggestionModel::clearData(suppressSignal);
}

//  int QDeclarativeSearchSuggestionModel::rowCount(const QModelIndex
//      &parent) const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK33QDeclarativeSearchSuggestionModel8rowCountERK11QModelIndex(
    const QDeclarativeSearchSuggestionModel *self,
    const QModelIndex *parent) {
  return self->QDeclarativeSearchSuggestionModel::rowCount(*parent);
}

//  QVariant QDeclarativeSearchSuggestionModel::data(const QModelIndex
//      &index, int role) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZNK33QDeclarativeSearchSuggestionModel4dataERK11QModelIndexi(
    const QDeclarativeSearchSuggestionModel *self,
    const QModelIndex *index,
    int role) {
  return new QVariant(
      self->QDeclarativeSearchSuggestionModel::data(
          *index,
          role));
}

//  void QDeclarativeSearchSuggestionModel::queryFinished()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN33QDeclarativeSearchSuggestionModel13queryFinishedEv(
    QDeclarativeSearchSuggestionModel *self) {
  static_cast<OwnQDeclarativeSearchSuggestionModel *>(self)->OwnQDeclarativeSearchSuggestionModel::queryFinished();
}

//  QPlaceReply *QDeclarativeSearchSuggestionModel::sendQuery(QPlaceManager
//      *manager, const QPlaceSearchRequest &request)
extern "C" Q_DECL_EXPORT
QPlaceReply *ritual_own_ZN33QDeclarativeSearchSuggestionModel9sendQueryEP13QPlaceManagerRK19QPlaceSearchRequest(
    QDeclarativeSearchSuggestionModel *self,
    QPlaceManager *manager,
    const QPlaceSearchRequest *request) {
  return static_cast<OwnQDeclarativeSearchSuggestionModel *>(self)->OwnQDeclarativeSearchSuggestionModel::sendQuery(
      manager,
      *request);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QStringList
//      QDeclarativeSearchSuggestionModel::m_suggestions
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_33QDeclarativeSearchSuggestionModel13m_suggestions(
    QDeclarativeSearchSuggestionModel *self) {
  return &self->m_suggestions;
}

//  writes the data member QStringList
//      QDeclarativeSearchSuggestionModel::m_suggestions
extern "C" Q_DECL_EXPORT
void ritual_set_33QDeclarativeSearchSuggestionModel13m_suggestions(
    QDeclarativeSearchSuggestionModel *self,
    const QList<QString> *value) {
  self->m_suggestions = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QHash<int, QByteArray> QDeclarativeSearchSuggestionModel::roleNames()
//      const
extern "C" Q_DECL_EXPORT
QHash<int, QByteArray> *ritual_own_ZNK33QDeclarativeSearchSuggestionModel9roleNamesEv(
    const QDeclarativeSearchSuggestionModel *self) {
  return new QHash<int, QByteArray>(
      self->QDeclarativeSearchSuggestionModel::roleNames());
}
