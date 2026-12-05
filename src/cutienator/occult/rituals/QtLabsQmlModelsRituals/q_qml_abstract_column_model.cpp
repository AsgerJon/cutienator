//  Written by dev_tooling.RitualGenerator from the records of QtLabsQmlModel
//  s/6.12.0/QtLabsQmlModels/private/qqmlabstractcolumnmodel_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQmlModels/6.12.0/QtQmlModels/private/qtqmlmodelsglobal_p.h>
#include <QtCore/qglobal.h>
#include <QtLabsQmlModels/qtlabsqmlmodelsexports.h>
#include <QtLabsQmlModels/6.12.0/QtLabsQmlModels/private/qqmlmodelsglobal_p.h>
#if QT_CONFIG(qml_table_model)
#include <QtLabsQmlModels/6.12.0/QtLabsQmlModels/private/qqmlmodelsglobal_p.h>
#include <QtLabsQmlModels/QtLabsQmlModels>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLabsQmlModels/6.12.0/QtLabsQmlModels/private/qqmlabstractcolumnmodel_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#if QT_CONFIG(itemmodel)
#include <QtCore/qabstractitemmodel.h>
#endif
#include <QtCore/qvariant.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qlatin1stringview.h>
#include <QtQml/QtQml>
#include <QtQml/qjsvalue.h>
#include <QtCore/qsize.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>
#include <cstring>
#include <QtQml/QQmlListProperty>
#include <QtCore/QString>
#include <optional>
#include <QtCore/QVariantList>
#include <QtCore/QVariant>

//  Only a class built on QQmlAbstractColumnModel may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQQmlAbstractColumnModel : QQmlAbstractColumnModel {
  using QQmlAbstractColumnModel::classBegin;
  using QQmlAbstractColumnModel::componentComplete;
  using QQmlAbstractColumnModel::validateNewRow;
};

//  A QQmlAbstractColumnModel that Python can take functions over in. Every QQmlAbstractColumnModel
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(itemmodel)
typedef const QVariant * (*CuteQQmlAbstractColumnModelCall0)(const void *, const QModelIndex *, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQQmlAbstractColumnModelCall1)(const void *, const QModelIndex *, const QVariant *, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QHash<int, QByteArray> * (*CuteQQmlAbstractColumnModelCall2)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef int (*CuteQQmlAbstractColumnModelCall3)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
typedef void (*CuteQQmlAbstractColumnModelCall4)(const void *, int *);
typedef void (*CuteQQmlAbstractColumnModelCall5)(const void *, int *);
typedef const QVariant * (*CuteQQmlAbstractColumnModelCall6)(const void *, int *);
typedef void (*CuteQQmlAbstractColumnModelCall7)(const void *, int *);
typedef const QVariant * (*CuteQQmlAbstractColumnModelCall8)(const void *, const QModelIndex *, const QString *, int *);
typedef void (*CuteQQmlAbstractColumnModelCall9)(const void *, const QModelIndex *, const QString *, const QVariant *, int *);
typedef bool (*CuteQQmlAbstractColumnModelCall10)(const void *, const QLatin1String *, const QVariant *, int, int *);
#if QT_CONFIG(itemmodel)
typedef const QModelIndex * (*CuteQQmlAbstractColumnModelCall11)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QModelIndex * (*CuteQQmlAbstractColumnModelCall12)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QModelIndex * (*CuteQQmlAbstractColumnModelCall13)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef int (*CuteQQmlAbstractColumnModelCall14)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef int (*CuteQQmlAbstractColumnModelCall15)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQQmlAbstractColumnModelCall16)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QVariant * (*CuteQQmlAbstractColumnModelCall17)(const void *, int, int, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQQmlAbstractColumnModelCall18)(const void *, int, int, const QVariant *, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QMap<int, QVariant> * (*CuteQQmlAbstractColumnModelCall19)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQQmlAbstractColumnModelCall20)(const void *, const QModelIndex *, const QMap<int, QVariant> *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQQmlAbstractColumnModelCall21)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QList<QString> * (*CuteQQmlAbstractColumnModelCall22)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void * (*CuteQQmlAbstractColumnModelCall23)(const void *, const QList<QModelIndex> *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQQmlAbstractColumnModelCall24)(const void *, const QMimeData *, int, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQQmlAbstractColumnModelCall25)(const void *, const QMimeData *, int, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef int (*CuteQQmlAbstractColumnModelCall26)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef int (*CuteQQmlAbstractColumnModelCall27)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQQmlAbstractColumnModelCall28)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQQmlAbstractColumnModelCall29)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQQmlAbstractColumnModelCall30)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQQmlAbstractColumnModelCall31)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQQmlAbstractColumnModelCall32)(const void *, const QModelIndex *, int, int, const QModelIndex *, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQQmlAbstractColumnModelCall33)(const void *, const QModelIndex *, int, int, const QModelIndex *, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQQmlAbstractColumnModelCall34)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQQmlAbstractColumnModelCall35)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQQmlAbstractColumnModelCall36)(const void *, int, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QModelIndex * (*CuteQQmlAbstractColumnModelCall37)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QList<QModelIndex> * (*CuteQQmlAbstractColumnModelCall38)(const void *, const QModelIndex *, int, const QVariant *, int, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QSize * (*CuteQQmlAbstractColumnModelCall39)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQQmlAbstractColumnModelCall40)(const void *, const QModelIndex *, const QModelRoleDataSpan *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQQmlAbstractColumnModelCall41)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQQmlAbstractColumnModelCall42)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQQmlAbstractColumnModelCall43)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQmlAbstractColumnModelCall44)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQmlAbstractColumnModelCall45)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlAbstractColumnModelCall46)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlAbstractColumnModelCall47)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlAbstractColumnModelCall48)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlAbstractColumnModelCall49)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQmlAbstractColumnModelCall50)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQmlAbstractColumnModel : public QQmlAbstractColumnModel {
public:
  using QQmlAbstractColumnModel::QQmlAbstractColumnModel;
  void *taken[51] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel4dataERK11QModelIndexi")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel7setDataERK11QModelIndexRK8QVarianti")) {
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
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel5flagsERK11QModelIndex")) {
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
    if (!std::strcmp(key, "_ZNK23QQmlAbstractColumnModel8firstRowEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN23QQmlAbstractColumnModel14setInitialRowsEv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK23QQmlAbstractColumnModel11dataPrivateERK11QModelIndexRK7QString")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN23QQmlAbstractColumnModel14setDataPrivateERK11QModelIndexRK7QString8QVariant")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK23QQmlAbstractColumnModel14validateNewRowE13QLatin1StringRK8QVariantNS_19NewRowOperationFlagE")) {
      taken[10] = call;
      return true;
    }
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel5indexEiiRK11QModelIndex")) {
      taken[11] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel6parentERK11QModelIndex")) {
      taken[12] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel7siblingEiiRK11QModelIndex")) {
      taken[13] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel8rowCountERK11QModelIndex")) {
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
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel10headerDataEiN2Qt11OrientationEi")) {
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
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel8itemDataERK11QModelIndex")) {
      taken[19] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel11setItemDataERK11QModelIndexRK4QMapIi8QVariantE")) {
      taken[20] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel13clearItemDataERK11QModelIndex")) {
      taken[21] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel9mimeTypesEv")) {
      taken[22] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel8mimeDataERK5QListI11QModelIndexE")) {
      taken[23] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel15canDropMimeDataEPK9QMimeDataN2Qt10DropActionEiiRK11QModelIndex")) {
      taken[24] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel12dropMimeDataEPK9QMimeDataN2Qt10DropActionEiiRK11QModelIndex")) {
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
  //  QVariant QQmlAbstractColumnModel::data(const QModelIndex &index, int
  //      role) const
  QVariant data(const QModelIndex &index, int role) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQQmlAbstractColumnModelCall0 cuteCall = reinterpret_cast<CuteQQmlAbstractColumnModelCall0>(taken[0]);
      const QVariant * cuteGiven = cuteCall(this, &index, role, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QQmlAbstractColumnModel::data(index, role);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  bool QQmlAbstractColumnModel::setData(const QModelIndex &index, const
  //      QVariant &value, int role)
  bool setData(
      const QModelIndex &index,
      const QVariant &value,
      int role) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQQmlAbstractColumnModelCall1 cuteCall = reinterpret_cast<CuteQQmlAbstractColumnModelCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, &index, &value, role, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQmlAbstractColumnModel::setData(index, value, role);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QHash<int, QByteArray> QQmlAbstractColumnModel::roleNames() const
  QHash<int, QByteArray> roleNames() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQQmlAbstractColumnModelCall2 cuteCall = reinterpret_cast<CuteQQmlAbstractColumnModelCall2>(taken[2]);
      const QHash<int, QByteArray> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QQmlAbstractColumnModel::roleNames();
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  Qt::ItemFlags QQmlAbstractColumnModel::flags(const QModelIndex
  //      &index) const
  Qt::ItemFlags flags(const QModelIndex &index) const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQQmlAbstractColumnModelCall3 cuteCall = reinterpret_cast<CuteQQmlAbstractColumnModelCall3>(taken[3]);
      int cuteGiven = cuteCall(this, &index, &cuteHandled);
      if (cuteHandled) return QFlags<Qt::ItemFlag>::fromInt(cuteGiven);
    }
    return QQmlAbstractColumnModel::flags(index);
  }
#endif  // QT_CONFIG(itemmodel)

  //  void QQmlAbstractColumnModel::classBegin()
  void classBegin() override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQQmlAbstractColumnModelCall4 cuteCall = reinterpret_cast<CuteQQmlAbstractColumnModelCall4>(taken[4]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQmlAbstractColumnModel::classBegin();
  }

  //  void QQmlAbstractColumnModel::componentComplete()
  void componentComplete() override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQQmlAbstractColumnModelCall5 cuteCall = reinterpret_cast<CuteQQmlAbstractColumnModelCall5>(taken[5]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQmlAbstractColumnModel::componentComplete();
  }

  //  QVariant QQmlAbstractColumnModel::firstRow() const
  QVariant firstRow() const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQQmlAbstractColumnModelCall6 cuteCall = reinterpret_cast<CuteQQmlAbstractColumnModelCall6>(taken[6]);
      const QVariant * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QVariant();
  }

  //  void QQmlAbstractColumnModel::setInitialRows()
  void setInitialRows() override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQQmlAbstractColumnModelCall7 cuteCall = reinterpret_cast<CuteQQmlAbstractColumnModelCall7>(taken[7]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  QVariant QQmlAbstractColumnModel::dataPrivate(const QModelIndex
  //      &index, const QString &roleName) const
  QVariant dataPrivate(
      const QModelIndex &index,
      const QString &roleName) const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQQmlAbstractColumnModelCall8 cuteCall = reinterpret_cast<CuteQQmlAbstractColumnModelCall8>(taken[8]);
      const QVariant * cuteGiven = cuteCall(this, &index, &roleName, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QVariant();
  }

  //  void QQmlAbstractColumnModel::setDataPrivate(const QModelIndex
  //      &index, const QString &roleName, QVariant value)
  void setDataPrivate(
      const QModelIndex &index,
      const QString &roleName,
      QVariant value) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQQmlAbstractColumnModelCall9 cuteCall = reinterpret_cast<CuteQQmlAbstractColumnModelCall9>(taken[9]);
      cuteCall(this, &index, &roleName, &value, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  bool QQmlAbstractColumnModel::validateNewRow(QLatin1StringView
  //      functionName, const QVariant &row, NewRowOperationFlag operation)
  //      const
  bool validateNewRow(
      QLatin1StringView functionName,
      const QVariant &row,
      QQmlAbstractColumnModel::NewRowOperationFlag operation) const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQQmlAbstractColumnModelCall10 cuteCall = reinterpret_cast<CuteQQmlAbstractColumnModelCall10>(taken[10]);
      bool cuteGiven = cuteCall(this, &functionName, &row, static_cast<int>(operation), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQmlAbstractColumnModel::validateNewRow(functionName, row, operation);
  }

#if QT_CONFIG(itemmodel)
  //  QModelIndex QAbstractItemModel::index(int row, int column, const
  //      QModelIndex &parent) const
  QModelIndex index(
      int row,
      int column,
      const QModelIndex &parent) const override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQQmlAbstractColumnModelCall11 cuteCall = reinterpret_cast<CuteQQmlAbstractColumnModelCall11>(taken[11]);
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
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQQmlAbstractColumnModelCall12 cuteCall = reinterpret_cast<CuteQQmlAbstractColumnModelCall12>(taken[12]);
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
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQQmlAbstractColumnModelCall13 cuteCall = reinterpret_cast<CuteQQmlAbstractColumnModelCall13>(taken[13]);
      const QModelIndex * cuteGiven = cuteCall(this, row, column, &idx, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractItemModel::sibling(row, column, idx);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  int QAbstractItemModel::rowCount(const QModelIndex &parent) const
  int rowCount(const QModelIndex &parent) const override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQQmlAbstractColumnModelCall14 cuteCall = reinterpret_cast<CuteQQmlAbstractColumnModelCall14>(taken[14]);
      int cuteGiven = cuteCall(this, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return int();
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  int QAbstractItemModel::columnCount(const QModelIndex &parent) const
  int columnCount(const QModelIndex &parent) const override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQQmlAbstractColumnModelCall15 cuteCall = reinterpret_cast<CuteQQmlAbstractColumnModelCall15>(taken[15]);
      int cuteGiven = cuteCall(this, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return int();
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  bool QAbstractItemModel::hasChildren(const QModelIndex &parent) const
  bool hasChildren(const QModelIndex &parent) const override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQQmlAbstractColumnModelCall16 cuteCall = reinterpret_cast<CuteQQmlAbstractColumnModelCall16>(taken[16]);
      bool cuteGiven = cuteCall(this, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::hasChildren(parent);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QVariant QAbstractItemModel::headerData(int section, Qt::Orientation
  //      orientation, int role) const
  QVariant headerData(
      int section,
      Qt::Orientation orientation,
      int role) const override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQQmlAbstractColumnModelCall17 cuteCall = reinterpret_cast<CuteQQmlAbstractColumnModelCall17>(taken[17]);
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
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQQmlAbstractColumnModelCall18 cuteCall = reinterpret_cast<CuteQQmlAbstractColumnModelCall18>(taken[18]);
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
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQQmlAbstractColumnModelCall19 cuteCall = reinterpret_cast<CuteQQmlAbstractColumnModelCall19>(taken[19]);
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
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQQmlAbstractColumnModelCall20 cuteCall = reinterpret_cast<CuteQQmlAbstractColumnModelCall20>(taken[20]);
      bool cuteGiven = cuteCall(this, &index, &roles, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::setItemData(index, roles);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  bool QAbstractItemModel::clearItemData(const QModelIndex &index)
  bool clearItemData(const QModelIndex &index) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQQmlAbstractColumnModelCall21 cuteCall = reinterpret_cast<CuteQQmlAbstractColumnModelCall21>(taken[21]);
      bool cuteGiven = cuteCall(this, &index, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::clearItemData(index);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QStringList QAbstractItemModel::mimeTypes() const
  QStringList mimeTypes() const override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQQmlAbstractColumnModelCall22 cuteCall = reinterpret_cast<CuteQQmlAbstractColumnModelCall22>(taken[22]);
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
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQQmlAbstractColumnModelCall23 cuteCall = reinterpret_cast<CuteQQmlAbstractColumnModelCall23>(taken[23]);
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
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQQmlAbstractColumnModelCall24 cuteCall = reinterpret_cast<CuteQQmlAbstractColumnModelCall24>(taken[24]);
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
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQQmlAbstractColumnModelCall25 cuteCall = reinterpret_cast<CuteQQmlAbstractColumnModelCall25>(taken[25]);
      bool cuteGiven = cuteCall(this, data, static_cast<int>(action), row, column, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::dropMimeData(data, action, row, column, parent);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  Qt::DropActions QAbstractItemModel::supportedDropActions() const
  Qt::DropActions supportedDropActions() const override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQQmlAbstractColumnModelCall26 cuteCall = reinterpret_cast<CuteQQmlAbstractColumnModelCall26>(taken[26]);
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
      CuteQQmlAbstractColumnModelCall27 cuteCall = reinterpret_cast<CuteQQmlAbstractColumnModelCall27>(taken[27]);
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
      CuteQQmlAbstractColumnModelCall28 cuteCall = reinterpret_cast<CuteQQmlAbstractColumnModelCall28>(taken[28]);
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
      CuteQQmlAbstractColumnModelCall29 cuteCall = reinterpret_cast<CuteQQmlAbstractColumnModelCall29>(taken[29]);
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
      CuteQQmlAbstractColumnModelCall30 cuteCall = reinterpret_cast<CuteQQmlAbstractColumnModelCall30>(taken[30]);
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
      CuteQQmlAbstractColumnModelCall31 cuteCall = reinterpret_cast<CuteQQmlAbstractColumnModelCall31>(taken[31]);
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
      CuteQQmlAbstractColumnModelCall32 cuteCall = reinterpret_cast<CuteQQmlAbstractColumnModelCall32>(taken[32]);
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
      CuteQQmlAbstractColumnModelCall33 cuteCall = reinterpret_cast<CuteQQmlAbstractColumnModelCall33>(taken[33]);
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
      CuteQQmlAbstractColumnModelCall34 cuteCall = reinterpret_cast<CuteQQmlAbstractColumnModelCall34>(taken[34]);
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
      CuteQQmlAbstractColumnModelCall35 cuteCall = reinterpret_cast<CuteQQmlAbstractColumnModelCall35>(taken[35]);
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
      CuteQQmlAbstractColumnModelCall36 cuteCall = reinterpret_cast<CuteQQmlAbstractColumnModelCall36>(taken[36]);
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
      CuteQQmlAbstractColumnModelCall37 cuteCall = reinterpret_cast<CuteQQmlAbstractColumnModelCall37>(taken[37]);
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
      CuteQQmlAbstractColumnModelCall38 cuteCall = reinterpret_cast<CuteQQmlAbstractColumnModelCall38>(taken[38]);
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
      CuteQQmlAbstractColumnModelCall39 cuteCall = reinterpret_cast<CuteQQmlAbstractColumnModelCall39>(taken[39]);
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
      CuteQQmlAbstractColumnModelCall40 cuteCall = reinterpret_cast<CuteQQmlAbstractColumnModelCall40>(taken[40]);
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
      CuteQQmlAbstractColumnModelCall41 cuteCall = reinterpret_cast<CuteQQmlAbstractColumnModelCall41>(taken[41]);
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
      CuteQQmlAbstractColumnModelCall42 cuteCall = reinterpret_cast<CuteQQmlAbstractColumnModelCall42>(taken[42]);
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
      CuteQQmlAbstractColumnModelCall43 cuteCall = reinterpret_cast<CuteQQmlAbstractColumnModelCall43>(taken[43]);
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
      CuteQQmlAbstractColumnModelCall44 cuteCall = reinterpret_cast<CuteQQmlAbstractColumnModelCall44>(taken[44]);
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
      CuteQQmlAbstractColumnModelCall45 cuteCall = reinterpret_cast<CuteQQmlAbstractColumnModelCall45>(taken[45]);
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
      CuteQQmlAbstractColumnModelCall46 cuteCall = reinterpret_cast<CuteQQmlAbstractColumnModelCall46>(taken[46]);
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
      CuteQQmlAbstractColumnModelCall47 cuteCall = reinterpret_cast<CuteQQmlAbstractColumnModelCall47>(taken[47]);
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
      CuteQQmlAbstractColumnModelCall48 cuteCall = reinterpret_cast<CuteQQmlAbstractColumnModelCall48>(taken[48]);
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
      CuteQQmlAbstractColumnModelCall49 cuteCall = reinterpret_cast<CuteQQmlAbstractColumnModelCall49>(taken[49]);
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
      CuteQQmlAbstractColumnModelCall50 cuteCall = reinterpret_cast<CuteQQmlAbstractColumnModelCall50>(taken[50]);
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
    return cuteClassMeta ? cuteClassMeta : QQmlAbstractColumnModel::metaObject();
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
    return QQmlAbstractColumnModel::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QQmlAbstractColumnModel::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK23QQmlAbstractColumnModel10metaObjectEv(
    const QQmlAbstractColumnModel *self) {
  return self->metaObject();
}

//  void *QQmlAbstractColumnModel::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN23QQmlAbstractColumnModel11qt_metacastEPKc(
    QQmlAbstractColumnModel *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQmlAbstractColumnModel::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN23QQmlAbstractColumnModel11qt_metacallEN11QMetaObject4CallEiPPv(
    QQmlAbstractColumnModel *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQmlAbstractColumnModel::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN23QQmlAbstractColumnModel2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQmlAbstractColumnModel::tr(s, c, n));
}

//  void QQmlAbstractColumnModel::qt_qmlMarker_anonymous()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQmlAbstractColumnModel22qt_qmlMarker_anonymousEv(
    QQmlAbstractColumnModel *self) {
  self->qt_qmlMarker_anonymous();
}

//  QQmlAbstractColumnModel::QQmlAbstractColumnModel(QObject *parent)
extern "C" Q_DECL_EXPORT
QQmlAbstractColumnModel *ritual_ZN23QQmlAbstractColumnModelC1EP7QObject(
    QObject *parent) {
  return new CuteQQmlAbstractColumnModel(parent);
}

//  QQmlAbstractColumnModel::~QQmlAbstractColumnModel()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQmlAbstractColumnModelD1Ev(QQmlAbstractColumnModel *self) {
  delete self;
}

//  QQmlListProperty<QQmlTableModelColumn> QQmlAbstractColumnModel::columns()
extern "C" Q_DECL_EXPORT
QQmlListProperty<QQmlTableModelColumn> *ritual_ZN23QQmlAbstractColumnModel7columnsEv(
    QQmlAbstractColumnModel *self) {
  return new QQmlListProperty<QQmlTableModelColumn>(self->columns());
}

//  void QQmlAbstractColumnModel::columns_append(QQmlListProperty<QQmlTableMo
//      delColumn> *property, QQmlTableModelColumn *value)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQmlAbstractColumnModel14columns_appendEP16QQmlListPropertyI20QQmlTableModelColumnEPS1_(
    QQmlListProperty<QQmlTableModelColumn> *property,
    QQmlTableModelColumn *value) {
  QQmlAbstractColumnModel::columns_append(property, value);
}

//  qsizetype QQmlAbstractColumnModel::columns_count(QQmlListProperty<QQmlTab
//      leModelColumn> *property)
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZN23QQmlAbstractColumnModel13columns_countEP16QQmlListPropertyI20QQmlTableModelColumnE(
    QQmlListProperty<QQmlTableModelColumn> *property) {
  return QQmlAbstractColumnModel::columns_count(property);
}

//  QQmlTableModelColumn *QQmlAbstractColumnModel::columns_at(QQmlListPropert
//      y<QQmlTableModelColumn> *property, qsizetype index)
extern "C" Q_DECL_EXPORT
QQmlTableModelColumn *ritual_ZN23QQmlAbstractColumnModel10columns_atEP16QQmlListPropertyI20QQmlTableModelColumnEx(
    QQmlListProperty<QQmlTableModelColumn> *property,
    qsizetype index) {
  return QQmlAbstractColumnModel::columns_at(property, index);
}

//  void QQmlAbstractColumnModel::columns_clear(QQmlListProperty<QQmlTableMod
//      elColumn> *property)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQmlAbstractColumnModel13columns_clearEP16QQmlListPropertyI20QQmlTableModelColumnE(
    QQmlListProperty<QQmlTableModelColumn> *property) {
  QQmlAbstractColumnModel::columns_clear(property);
}

//  void QQmlAbstractColumnModel::columns_replace(QQmlListProperty<QQmlTableM
//      odelColumn> *property, qsizetype index, QQmlTableModelColumn *value)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQmlAbstractColumnModel15columns_replaceEP16QQmlListPropertyI20QQmlTableModelColumnExPS1_(
    QQmlListProperty<QQmlTableModelColumn> *property,
    qsizetype index,
    QQmlTableModelColumn *value) {
  QQmlAbstractColumnModel::columns_replace(property, index, value);
}

//  void QQmlAbstractColumnModel::columns_removeLast(QQmlListProperty<QQmlTab
//      leModelColumn> *property)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQmlAbstractColumnModel18columns_removeLastEP16QQmlListPropertyI20QQmlTableModelColumnE(
    QQmlListProperty<QQmlTableModelColumn> *property) {
  QQmlAbstractColumnModel::columns_removeLast(property);
}

//  QVariant QQmlAbstractColumnModel::data(const QModelIndex &index, const
//      QString &role) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK23QQmlAbstractColumnModel4dataERK11QModelIndexRK7QString(
    const QQmlAbstractColumnModel *self,
    const QModelIndex *index,
    const QString *role) {
  return new QVariant(self->data(*index, *role));
}

//  QVariant QQmlAbstractColumnModel::data(const QModelIndex &index, int
//      role) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK23QQmlAbstractColumnModel4dataERK11QModelIndexi(
    const QQmlAbstractColumnModel *self,
    const QModelIndex *index,
    int role) {
  return new QVariant(self->data(*index, role));
}

//  bool QQmlAbstractColumnModel::setData(const QModelIndex &index, const
//      QVariant &value, const QString &role)
extern "C" Q_DECL_EXPORT
bool ritual_ZN23QQmlAbstractColumnModel7setDataERK11QModelIndexRK8QVariantRK7QString(
    QQmlAbstractColumnModel *self,
    const QModelIndex *index,
    const QVariant *value,
    const QString *role) {
  return self->setData(*index, *value, *role);
}

//  bool QQmlAbstractColumnModel::setData(const QModelIndex &index, const
//      QVariant &value, int role)
extern "C" Q_DECL_EXPORT
bool ritual_ZN23QQmlAbstractColumnModel7setDataERK11QModelIndexRK8QVarianti(
    QQmlAbstractColumnModel *self,
    const QModelIndex *index,
    const QVariant *value,
    int role) {
  return self->setData(*index, *value, role);
}

//  QHash<int, QByteArray> QQmlAbstractColumnModel::roleNames() const
extern "C" Q_DECL_EXPORT
QHash<int, QByteArray> *ritual_ZNK23QQmlAbstractColumnModel9roleNamesEv(
    const QQmlAbstractColumnModel *self) {
  return new QHash<int, QByteArray>(self->roleNames());
}

//  Qt::ItemFlags QQmlAbstractColumnModel::flags(const QModelIndex &index)
//      const
extern "C" Q_DECL_EXPORT
int ritual_ZNK23QQmlAbstractColumnModel5flagsERK11QModelIndex(
    const QQmlAbstractColumnModel *self,
    const QModelIndex *index) {
  return static_cast<int>(self->flags(*index).toInt());
}

//  void QQmlAbstractColumnModel::columnCountChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQmlAbstractColumnModel18columnCountChangedEv(
    QQmlAbstractColumnModel *self) {
  self->columnCountChanged();
}

//  void QQmlAbstractColumnModel::rowsChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQmlAbstractColumnModel11rowsChangedEv(
    QQmlAbstractColumnModel *self) {
  self->rowsChanged();
}

//  void QQmlAbstractColumnModel::classBegin()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQmlAbstractColumnModel10classBeginEv(
    QQmlAbstractColumnModel *self) {
  self->classBegin();
}

//  void QQmlAbstractColumnModel::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQmlAbstractColumnModel17componentCompleteEv(
    QQmlAbstractColumnModel *self) {
  self->componentComplete();
}

//  QVariant QQmlAbstractColumnModel::firstRow() const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK23QQmlAbstractColumnModel8firstRowEv(
    const QQmlAbstractColumnModel *self) {
  return new QVariant(self->firstRow());
}

//  void QQmlAbstractColumnModel::setInitialRows()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQmlAbstractColumnModel14setInitialRowsEv(
    QQmlAbstractColumnModel *self) {
  self->setInitialRows();
}

//  QVariant QQmlAbstractColumnModel::dataPrivate(const QModelIndex &index,
//      const QString &roleName) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK23QQmlAbstractColumnModel11dataPrivateERK11QModelIndexRK7QString(
    const QQmlAbstractColumnModel *self,
    const QModelIndex *index,
    const QString *roleName) {
  return new QVariant(self->dataPrivate(*index, *roleName));
}

//  void QQmlAbstractColumnModel::setDataPrivate(const QModelIndex &index,
//      const QString &roleName, QVariant value)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQmlAbstractColumnModel14setDataPrivateERK11QModelIndexRK7QString8QVariant(
    QQmlAbstractColumnModel *self,
    const QModelIndex *index,
    const QString *roleName,
    const QVariant *value) {
  self->setDataPrivate(*index, *roleName, *value);
}

//  ColumnRoleMetadata QQmlAbstractColumnModel::fetchColumnRoleData(const
//      QString &roleNameKey, QQmlTableModelColumn *tableModelColumn, int
//      columnIndex) const
extern "C" Q_DECL_EXPORT
QQmlAbstractColumnModel::ColumnRoleMetadata *ritual_ZNK23QQmlAbstractColumnModel19fetchColumnRoleDataERK7QStringP20QQmlTableModelColumni(
    const QQmlAbstractColumnModel *self,
    const QString *roleNameKey,
    QQmlTableModelColumn *tableModelColumn,
    int columnIndex) {
  return new QQmlAbstractColumnModel::ColumnRoleMetadata(
      self->fetchColumnRoleData(
          *roleNameKey,
          tableModelColumn,
          columnIndex));
}

//  void QQmlAbstractColumnModel::fetchColumnMetadata()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QQmlAbstractColumnModel19fetchColumnMetadataEv(
    QQmlAbstractColumnModel *self) {
  self->fetchColumnMetadata();
}

//  bool QQmlAbstractColumnModel::validateRowType(QLatin1StringView
//      functionName, const QVariant &row) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK23QQmlAbstractColumnModel15validateRowTypeE13QLatin1StringRK8QVariant(
    const QQmlAbstractColumnModel *self,
    const QLatin1String *functionName,
    const QVariant *row) {
  return self->validateRowType(*functionName, *row);
}

//  bool QQmlAbstractColumnModel::validateNewRow(QLatin1StringView
//      functionName, const QVariant &row, NewRowOperationFlag operation)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK23QQmlAbstractColumnModel14validateNewRowE13QLatin1StringRK8QVariantNS_19NewRowOperationFlagE(
    const QQmlAbstractColumnModel *self,
    const QLatin1String *functionName,
    const QVariant *row,
    QQmlAbstractColumnModel::NewRowOperationFlag operation) {
  return self->validateNewRow(*functionName, *row, operation);
}

//  QLatin1StringView QQmlAbstractColumnModel::jsTypeName(const QJSValue &v)
extern "C" Q_DECL_EXPORT
QLatin1String *ritual_ZN23QQmlAbstractColumnModel10jsTypeNameERK8QJSValue(
    const QJSValue *v) {
  return new QLatin1String(QQmlAbstractColumnModel::jsTypeName(*v));
}

//  std::optional<QVariantList>
//      QQmlAbstractColumnModel::validateRowsArgument(const QVariant &rows)
//      const
extern "C" Q_DECL_EXPORT
std::optional<QVariantList> *ritual_ZNK23QQmlAbstractColumnModel20validateRowsArgumentERK8QVariant(
    const QQmlAbstractColumnModel *self,
    const QVariant *rows) {
  return new std::optional<QVariantList>(self->validateRowsArgument(*rows));
}

//  QQmlAbstractColumnModel as the QQmlParserStatus it is built on
extern "C" Q_DECL_EXPORT
QQmlParserStatus *ritual_cast_QQmlAbstractColumnModel_QQmlParserStatus(
    QQmlAbstractColumnModel *self) {
  return static_cast<QQmlParserStatus *>(self);
}

//  a Python function taken by a CuteQQmlAbstractColumnModel, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQmlAbstractColumnModel(
    QQmlAbstractColumnModel *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQmlAbstractColumnModel *>(self)->take(key, call);
}

//  the method list moc wrote for QQmlAbstractColumnModel, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQmlAbstractColumnModel() {
  return &QQmlAbstractColumnModel::staticMetaObject;
}

//  QVariant QQmlAbstractColumnModel::data(const QModelIndex &index, int
//      role) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZNK23QQmlAbstractColumnModel4dataERK11QModelIndexi(
    const QQmlAbstractColumnModel *self,
    const QModelIndex *index,
    int role) {
  return new QVariant(self->QQmlAbstractColumnModel::data(*index, role));
}

//  bool QQmlAbstractColumnModel::setData(const QModelIndex &index, const
//      QVariant &value, int role)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN23QQmlAbstractColumnModel7setDataERK11QModelIndexRK8QVarianti(
    QQmlAbstractColumnModel *self,
    const QModelIndex *index,
    const QVariant *value,
    int role) {
  return self->QQmlAbstractColumnModel::setData(*index, *value, role);
}

//  Qt::ItemFlags QQmlAbstractColumnModel::flags(const QModelIndex &index)
//      const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK23QQmlAbstractColumnModel5flagsERK11QModelIndex(
    const QQmlAbstractColumnModel *self,
    const QModelIndex *index) {
  return static_cast<int>(
      self->QQmlAbstractColumnModel::flags(
          *index).toInt());
}

//  void QQmlAbstractColumnModel::classBegin()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN23QQmlAbstractColumnModel10classBeginEv(
    QQmlAbstractColumnModel *self) {
  static_cast<OwnQQmlAbstractColumnModel *>(self)->OwnQQmlAbstractColumnModel::classBegin();
}

//  void QQmlAbstractColumnModel::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN23QQmlAbstractColumnModel17componentCompleteEv(
    QQmlAbstractColumnModel *self) {
  static_cast<OwnQQmlAbstractColumnModel *>(self)->OwnQQmlAbstractColumnModel::componentComplete();
}

//  a QQmlListProperty<QQmlTableModelColumn> a ritual of
//      QQmlAbstractColumnModel gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQmlAbstractColumnModel__QQmlListProperty_QQmlTableModelColumn(
    QQmlListProperty<QQmlTableModelColumn> *self) {
  delete self;
}

//  a QQmlAbstractColumnModel::ColumnRoleMetadata a ritual of
//      QQmlAbstractColumnModel gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQmlAbstractColumnModel__QQmlAbstractColumnModel_ColumnRoleMetadata(
    QQmlAbstractColumnModel::ColumnRoleMetadata *self) {
  delete self;
}

//  a std::optional<QVariantList> a ritual of QQmlAbstractColumnModel gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQmlAbstractColumnModel__std_optional_QVariantList(
    std::optional<QVariantList> *self) {
  delete self;
}

#endif  // QT_CONFIG(qml_table_model)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(qml_table_model)
#include <QtLabsQmlModels/6.12.0/QtLabsQmlModels/private/qqmltablemodelcolumn_p.h>
#include <QtCore/qlist.h>

//  reads the data member QList<QQmlTableModelColumn *>
//      QQmlAbstractColumnModel::mColumns
extern "C" Q_DECL_EXPORT
QList<QQmlTableModelColumn *> *ritual_get_23QQmlAbstractColumnModel8mColumns(
    QQmlAbstractColumnModel *self) {
  return &self->mColumns;
}

//  writes the data member QList<QQmlTableModelColumn *>
//      QQmlAbstractColumnModel::mColumns
extern "C" Q_DECL_EXPORT
void ritual_set_23QQmlAbstractColumnModel8mColumns(
    QQmlAbstractColumnModel *self,
    const QList<QQmlTableModelColumn *> *value) {
  self->mColumns = *value;
}

//  reads the data member bool QQmlAbstractColumnModel::mComponentCompleted
extern "C" Q_DECL_EXPORT
bool ritual_get_23QQmlAbstractColumnModel19mComponentCompleted(
    QQmlAbstractColumnModel *self) {
  return self->mComponentCompleted;
}

//  writes the data member bool QQmlAbstractColumnModel::mComponentCompleted
extern "C" Q_DECL_EXPORT
void ritual_set_23QQmlAbstractColumnModel19mComponentCompleted(
    QQmlAbstractColumnModel *self,
    bool value) {
  self->mComponentCompleted = value;
}

//  reads the data member int QQmlAbstractColumnModel::mColumnCount
extern "C" Q_DECL_EXPORT
int ritual_get_23QQmlAbstractColumnModel12mColumnCount(
    QQmlAbstractColumnModel *self) {
  return self->mColumnCount;
}

//  writes the data member int QQmlAbstractColumnModel::mColumnCount
extern "C" Q_DECL_EXPORT
void ritual_set_23QQmlAbstractColumnModel12mColumnCount(
    QQmlAbstractColumnModel *self,
    int value) {
  self->mColumnCount = value;
}

//  reads the data member QHash<int, QByteArray>
//      QQmlAbstractColumnModel::mRoleNames
extern "C" Q_DECL_EXPORT
QHash<int, QByteArray> *ritual_get_23QQmlAbstractColumnModel10mRoleNames(
    QQmlAbstractColumnModel *self) {
  return &self->mRoleNames;
}

//  writes the data member QHash<int, QByteArray>
//      QQmlAbstractColumnModel::mRoleNames
extern "C" Q_DECL_EXPORT
void ritual_set_23QQmlAbstractColumnModel10mRoleNames(
    QQmlAbstractColumnModel *self,
    const QHash<int, QByteArray> *value) {
  self->mRoleNames = *value;
}

#endif  // QT_CONFIG(qml_table_model)

//  Added by dev_tooling.RitualGenerator on 2026-12-01 (finishing):
//  functions Qt calls itself taking a type Qt keeps for its class.

#if QT_CONFIG(qml_table_model)

//  bool QQmlAbstractColumnModel::validateNewRow(QLatin1StringView
//      functionName, const QVariant &row, NewRowOperationFlag operation)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK23QQmlAbstractColumnModel14validateNewRowE13QLatin1StringRK8QVariantNS_19NewRowOperationFlagE(
    const QQmlAbstractColumnModel *self,
    const QLatin1String *functionName,
    const QVariant *row,
    QQmlAbstractColumnModel::NewRowOperationFlag operation) {
  return static_cast<const OwnQQmlAbstractColumnModel *>(self)->OwnQQmlAbstractColumnModel::validateNewRow(
      *functionName,
      *row,
      operation);
}

#endif  // QT_CONFIG(qml_table_model)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(qml_table_model)

//  QHash<int, QByteArray> QQmlAbstractColumnModel::roleNames() const
extern "C" Q_DECL_EXPORT
QHash<int, QByteArray> *ritual_own_ZNK23QQmlAbstractColumnModel9roleNamesEv(
    const QQmlAbstractColumnModel *self) {
  return new QHash<int, QByteArray>(
      self->QQmlAbstractColumnModel::roleNames());
}

#endif  // QT_CONFIG(qml_table_model)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(qml_table_model)

//  reads the data member QList<ColumnMetadata>
//      QQmlAbstractColumnModel::mColumnMetadata
extern "C" Q_DECL_EXPORT
QList<QQmlAbstractColumnModel::ColumnMetadata> *ritual_get_23QQmlAbstractColumnModel15mColumnMetadata(
    QQmlAbstractColumnModel *self) {
  return &self->mColumnMetadata;
}

//  writes the data member QList<ColumnMetadata>
//      QQmlAbstractColumnModel::mColumnMetadata
extern "C" Q_DECL_EXPORT
void ritual_set_23QQmlAbstractColumnModel15mColumnMetadata(
    QQmlAbstractColumnModel *self,
    const QList<QQmlAbstractColumnModel::ColumnMetadata> *value) {
  self->mColumnMetadata = *value;
}

#endif  // QT_CONFIG(qml_table_model)
