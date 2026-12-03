//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qabstractproxymodel.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#if QT_CONFIG(proxymodel)
#if QT_CONFIG(proxymodel)
#include <QtCore/qabstractproxymodel.h>
#include <QtCore/qstring.h>
#if QT_CONFIG(itemmodel)
#include <QtCore/qabstractitemmodel.h>
#endif
#if QT_CONFIG(itemmodel)
#include <QtCore/qitemselectionmodel.h>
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
#include <QtCore/QBindable>
#include <QtCore/QAbstractItemModel>

//  A QAbstractProxyModel that Python can take functions over in. Every QAbstractProxyModel
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(proxymodel)
typedef void (*CuteQAbstractProxyModelCall0)(const void *, QAbstractItemModel *, int *);
#endif  // QT_CONFIG(proxymodel)
#if QT_CONFIG(proxymodel)
typedef const QModelIndex * (*CuteQAbstractProxyModelCall1)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(proxymodel)
#if QT_CONFIG(proxymodel)
typedef const QModelIndex * (*CuteQAbstractProxyModelCall2)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(proxymodel)
#if QT_CONFIG(proxymodel)
typedef const QItemSelection * (*CuteQAbstractProxyModelCall3)(const void *, const QItemSelection *, int *);
#endif  // QT_CONFIG(proxymodel)
#if QT_CONFIG(proxymodel)
typedef const QItemSelection * (*CuteQAbstractProxyModelCall4)(const void *, const QItemSelection *, int *);
#endif  // QT_CONFIG(proxymodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
typedef bool (*CuteQAbstractProxyModelCall5)(const void *, int *);
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
typedef void (*CuteQAbstractProxyModelCall6)(const void *, int *);
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
typedef const QVariant * (*CuteQAbstractProxyModelCall7)(const void *, const QModelIndex *, int, int *);
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
typedef const QVariant * (*CuteQAbstractProxyModelCall8)(const void *, int, int, int, int *);
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
typedef const QMap<int, QVariant> * (*CuteQAbstractProxyModelCall9)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
typedef int (*CuteQAbstractProxyModelCall10)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
typedef bool (*CuteQAbstractProxyModelCall11)(const void *, const QModelIndex *, const QVariant *, int, int *);
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
typedef bool (*CuteQAbstractProxyModelCall12)(const void *, const QModelIndex *, const QMap<int, QVariant> *, int *);
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
typedef bool (*CuteQAbstractProxyModelCall13)(const void *, int, int, const QVariant *, int, int *);
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
typedef bool (*CuteQAbstractProxyModelCall14)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
typedef const QModelIndex * (*CuteQAbstractProxyModelCall15)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
typedef bool (*CuteQAbstractProxyModelCall16)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
typedef void (*CuteQAbstractProxyModelCall17)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
typedef void (*CuteQAbstractProxyModelCall18)(const void *, int, int, int *);
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
typedef const QSize * (*CuteQAbstractProxyModelCall19)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
typedef bool (*CuteQAbstractProxyModelCall20)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
typedef const QModelIndex * (*CuteQAbstractProxyModelCall21)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
typedef void * (*CuteQAbstractProxyModelCall22)(const void *, const QList<QModelIndex> *, int *);
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
typedef bool (*CuteQAbstractProxyModelCall23)(const void *, const QMimeData *, int, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
typedef bool (*CuteQAbstractProxyModelCall24)(const void *, const QMimeData *, int, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
typedef const QList<QString> * (*CuteQAbstractProxyModelCall25)(const void *, int *);
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
typedef int (*CuteQAbstractProxyModelCall26)(const void *, int *);
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
typedef int (*CuteQAbstractProxyModelCall27)(const void *, int *);
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
typedef const QHash<int, QByteArray> * (*CuteQAbstractProxyModelCall28)(const void *, int *);
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QModelIndex * (*CuteQAbstractProxyModelCall29)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QModelIndex * (*CuteQAbstractProxyModelCall30)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef int (*CuteQAbstractProxyModelCall31)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef int (*CuteQAbstractProxyModelCall32)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQAbstractProxyModelCall33)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQAbstractProxyModelCall34)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQAbstractProxyModelCall35)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQAbstractProxyModelCall36)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQAbstractProxyModelCall37)(const void *, const QModelIndex *, int, int, const QModelIndex *, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQAbstractProxyModelCall38)(const void *, const QModelIndex *, int, int, const QModelIndex *, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QList<QModelIndex> * (*CuteQAbstractProxyModelCall39)(const void *, const QModelIndex *, int, const QVariant *, int, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQAbstractProxyModelCall40)(const void *, const QModelIndex *, const QModelRoleDataSpan *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQAbstractProxyModelCall41)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQAbstractProxyModelCall42)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQAbstractProxyModelCall43)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractProxyModelCall44)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractProxyModelCall45)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractProxyModelCall46)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractProxyModelCall47)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAbstractProxyModelCall48)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQAbstractProxyModel : public QAbstractProxyModel {
public:
  using QAbstractProxyModel::QAbstractProxyModel;
  void *taken[49] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(proxymodel)
    if (!std::strcmp(key, "_ZN19QAbstractProxyModel14setSourceModelEP18QAbstractItemModel")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(proxymodel)
#if QT_CONFIG(proxymodel)
    if (!std::strcmp(key, "_ZNK19QAbstractProxyModel11mapToSourceERK11QModelIndex")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(proxymodel)
#if QT_CONFIG(proxymodel)
    if (!std::strcmp(key, "_ZNK19QAbstractProxyModel13mapFromSourceERK11QModelIndex")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(proxymodel)
#if QT_CONFIG(proxymodel)
    if (!std::strcmp(key, "_ZNK19QAbstractProxyModel20mapSelectionToSourceERK14QItemSelection")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(proxymodel)
#if QT_CONFIG(proxymodel)
    if (!std::strcmp(key, "_ZNK19QAbstractProxyModel22mapSelectionFromSourceERK14QItemSelection")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(proxymodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel6submitEv")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel6revertEv")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel4dataERK11QModelIndexi")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel10headerDataEiN2Qt11OrientationEi")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel8itemDataERK11QModelIndex")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel5flagsERK11QModelIndex")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel7setDataERK11QModelIndexRK8QVarianti")) {
      taken[11] = call;
      return true;
    }
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel11setItemDataERK11QModelIndexRK4QMapIi8QVariantE")) {
      taken[12] = call;
      return true;
    }
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel13setHeaderDataEiN2Qt11OrientationERK8QVarianti")) {
      taken[13] = call;
      return true;
    }
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel13clearItemDataERK11QModelIndex")) {
      taken[14] = call;
      return true;
    }
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel5buddyERK11QModelIndex")) {
      taken[15] = call;
      return true;
    }
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel12canFetchMoreERK11QModelIndex")) {
      taken[16] = call;
      return true;
    }
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel9fetchMoreERK11QModelIndex")) {
      taken[17] = call;
      return true;
    }
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel4sortEiN2Qt9SortOrderE")) {
      taken[18] = call;
      return true;
    }
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel4spanERK11QModelIndex")) {
      taken[19] = call;
      return true;
    }
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel11hasChildrenERK11QModelIndex")) {
      taken[20] = call;
      return true;
    }
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel7siblingEiiRK11QModelIndex")) {
      taken[21] = call;
      return true;
    }
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel8mimeDataERK5QListI11QModelIndexE")) {
      taken[22] = call;
      return true;
    }
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel15canDropMimeDataEPK9QMimeDataN2Qt10DropActionEiiRK11QModelIndex")) {
      taken[23] = call;
      return true;
    }
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel12dropMimeDataEPK9QMimeDataN2Qt10DropActionEiiRK11QModelIndex")) {
      taken[24] = call;
      return true;
    }
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel9mimeTypesEv")) {
      taken[25] = call;
      return true;
    }
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel20supportedDragActionsEv")) {
      taken[26] = call;
      return true;
    }
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel20supportedDropActionsEv")) {
      taken[27] = call;
      return true;
    }
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel9roleNamesEv")) {
      taken[28] = call;
      return true;
    }
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel5indexEiiRK11QModelIndex")) {
      taken[29] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel6parentERK11QModelIndex")) {
      taken[30] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel8rowCountERK11QModelIndex")) {
      taken[31] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel11columnCountERK11QModelIndex")) {
      taken[32] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel10insertRowsEiiRK11QModelIndex")) {
      taken[33] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel13insertColumnsEiiRK11QModelIndex")) {
      taken[34] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel10removeRowsEiiRK11QModelIndex")) {
      taken[35] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel13removeColumnsEiiRK11QModelIndex")) {
      taken[36] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel8moveRowsERK11QModelIndexiiS2_i")) {
      taken[37] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel11moveColumnsERK11QModelIndexiiS2_i")) {
      taken[38] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel5matchERK11QModelIndexiRK8QVarianti6QFlagsIN2Qt9MatchFlagEE")) {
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
    if (!std::strcmp(key, "_ZN18QAbstractItemModel17resetInternalDataEv")) {
      taken[41] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[42] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[43] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[44] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[45] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[46] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[47] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[48] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if QT_CONFIG(proxymodel)
  //  void QAbstractProxyModel::setSourceModel(QAbstractItemModel
  //      *sourceModel)
  void setSourceModel(QAbstractItemModel *sourceModel) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQAbstractProxyModelCall0 cuteCall = reinterpret_cast<CuteQAbstractProxyModelCall0>(taken[0]);
      cuteCall(this, sourceModel, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractProxyModel::setSourceModel(sourceModel);
  }
#endif  // QT_CONFIG(proxymodel)

#if QT_CONFIG(proxymodel)
  //  QModelIndex QAbstractProxyModel::mapToSource(const QModelIndex
  //      &proxyIndex) const
  QModelIndex mapToSource(const QModelIndex &proxyIndex) const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQAbstractProxyModelCall1 cuteCall = reinterpret_cast<CuteQAbstractProxyModelCall1>(taken[1]);
      const QModelIndex * cuteGiven = cuteCall(this, &proxyIndex, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QModelIndex();
  }
#endif  // QT_CONFIG(proxymodel)

#if QT_CONFIG(proxymodel)
  //  QModelIndex QAbstractProxyModel::mapFromSource(const QModelIndex
  //      &sourceIndex) const
  QModelIndex mapFromSource(const QModelIndex &sourceIndex) const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQAbstractProxyModelCall2 cuteCall = reinterpret_cast<CuteQAbstractProxyModelCall2>(taken[2]);
      const QModelIndex * cuteGiven = cuteCall(this, &sourceIndex, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QModelIndex();
  }
#endif  // QT_CONFIG(proxymodel)

#if QT_CONFIG(proxymodel)
  //  QItemSelection QAbstractProxyModel::mapSelectionToSource(const
  //      QItemSelection &selection) const
  QItemSelection mapSelectionToSource(
      const QItemSelection &selection) const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQAbstractProxyModelCall3 cuteCall = reinterpret_cast<CuteQAbstractProxyModelCall3>(taken[3]);
      const QItemSelection * cuteGiven = cuteCall(this, &selection, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractProxyModel::mapSelectionToSource(selection);
  }
#endif  // QT_CONFIG(proxymodel)

#if QT_CONFIG(proxymodel)
  //  QItemSelection QAbstractProxyModel::mapSelectionFromSource(const
  //      QItemSelection &selection) const
  QItemSelection mapSelectionFromSource(
      const QItemSelection &selection) const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQAbstractProxyModelCall4 cuteCall = reinterpret_cast<CuteQAbstractProxyModelCall4>(taken[4]);
      const QItemSelection * cuteGiven = cuteCall(this, &selection, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractProxyModel::mapSelectionFromSource(selection);
  }
#endif  // QT_CONFIG(proxymodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
  //  bool QAbstractProxyModel::submit()
  bool submit() override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQAbstractProxyModelCall5 cuteCall = reinterpret_cast<CuteQAbstractProxyModelCall5>(taken[5]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractProxyModel::submit();
  }
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
  //  void QAbstractProxyModel::revert()
  void revert() override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQAbstractProxyModelCall6 cuteCall = reinterpret_cast<CuteQAbstractProxyModelCall6>(taken[6]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractProxyModel::revert();
  }
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
  //  QVariant QAbstractProxyModel::data(const QModelIndex &proxyIndex, int
  //      role) const
  QVariant data(const QModelIndex &proxyIndex, int role) const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQAbstractProxyModelCall7 cuteCall = reinterpret_cast<CuteQAbstractProxyModelCall7>(taken[7]);
      const QVariant * cuteGiven = cuteCall(this, &proxyIndex, role, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractProxyModel::data(proxyIndex, role);
  }
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
  //  QVariant QAbstractProxyModel::headerData(int section, Qt::Orientation
  //      orientation, int role) const
  QVariant headerData(
      int section,
      Qt::Orientation orientation,
      int role) const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQAbstractProxyModelCall8 cuteCall = reinterpret_cast<CuteQAbstractProxyModelCall8>(taken[8]);
      const QVariant * cuteGiven = cuteCall(this, section, static_cast<int>(orientation), role, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractProxyModel::headerData(section, orientation, role);
  }
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
  //  QMap<int, QVariant> QAbstractProxyModel::itemData(const QModelIndex
  //      &index) const
  QMap<int, QVariant> itemData(const QModelIndex &index) const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQAbstractProxyModelCall9 cuteCall = reinterpret_cast<CuteQAbstractProxyModelCall9>(taken[9]);
      const QMap<int, QVariant> * cuteGiven = cuteCall(this, &index, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractProxyModel::itemData(index);
  }
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
  //  Qt::ItemFlags QAbstractProxyModel::flags(const QModelIndex &index)
  //      const
  Qt::ItemFlags flags(const QModelIndex &index) const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQAbstractProxyModelCall10 cuteCall = reinterpret_cast<CuteQAbstractProxyModelCall10>(taken[10]);
      int cuteGiven = cuteCall(this, &index, &cuteHandled);
      if (cuteHandled) return QFlags<Qt::ItemFlag>::fromInt(cuteGiven);
    }
    return QAbstractProxyModel::flags(index);
  }
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
  //  bool QAbstractProxyModel::setData(const QModelIndex &index, const
  //      QVariant &value, int role)
  bool setData(
      const QModelIndex &index,
      const QVariant &value,
      int role) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQAbstractProxyModelCall11 cuteCall = reinterpret_cast<CuteQAbstractProxyModelCall11>(taken[11]);
      bool cuteGiven = cuteCall(this, &index, &value, role, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractProxyModel::setData(index, value, role);
  }
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
  //  bool QAbstractProxyModel::setItemData(const QModelIndex &index, const
  //      QMap<int, QVariant> &roles)
  bool setItemData(
      const QModelIndex &index,
      const QMap<int, QVariant> &roles) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQAbstractProxyModelCall12 cuteCall = reinterpret_cast<CuteQAbstractProxyModelCall12>(taken[12]);
      bool cuteGiven = cuteCall(this, &index, &roles, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractProxyModel::setItemData(index, roles);
  }
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
  //  bool QAbstractProxyModel::setHeaderData(int section, Qt::Orientation
  //      orientation, const QVariant &value, int role)
  bool setHeaderData(
      int section,
      Qt::Orientation orientation,
      const QVariant &value,
      int role) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQAbstractProxyModelCall13 cuteCall = reinterpret_cast<CuteQAbstractProxyModelCall13>(taken[13]);
      bool cuteGiven = cuteCall(this, section, static_cast<int>(orientation), &value, role, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractProxyModel::setHeaderData(section, orientation, value, role);
  }
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
  //  bool QAbstractProxyModel::clearItemData(const QModelIndex &index)
  bool clearItemData(const QModelIndex &index) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQAbstractProxyModelCall14 cuteCall = reinterpret_cast<CuteQAbstractProxyModelCall14>(taken[14]);
      bool cuteGiven = cuteCall(this, &index, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractProxyModel::clearItemData(index);
  }
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
  //  QModelIndex QAbstractProxyModel::buddy(const QModelIndex &index)
  //      const
  QModelIndex buddy(const QModelIndex &index) const override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQAbstractProxyModelCall15 cuteCall = reinterpret_cast<CuteQAbstractProxyModelCall15>(taken[15]);
      const QModelIndex * cuteGiven = cuteCall(this, &index, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractProxyModel::buddy(index);
  }
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
  //  bool QAbstractProxyModel::canFetchMore(const QModelIndex &parent)
  //      const
  bool canFetchMore(const QModelIndex &parent) const override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQAbstractProxyModelCall16 cuteCall = reinterpret_cast<CuteQAbstractProxyModelCall16>(taken[16]);
      bool cuteGiven = cuteCall(this, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractProxyModel::canFetchMore(parent);
  }
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
  //  void QAbstractProxyModel::fetchMore(const QModelIndex &parent)
  void fetchMore(const QModelIndex &parent) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQAbstractProxyModelCall17 cuteCall = reinterpret_cast<CuteQAbstractProxyModelCall17>(taken[17]);
      cuteCall(this, &parent, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractProxyModel::fetchMore(parent);
  }
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
  //  void QAbstractProxyModel::sort(int column, Qt::SortOrder order)
  void sort(int column, Qt::SortOrder order) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQAbstractProxyModelCall18 cuteCall = reinterpret_cast<CuteQAbstractProxyModelCall18>(taken[18]);
      cuteCall(this, column, static_cast<int>(order), &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractProxyModel::sort(column, order);
  }
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
  //  QSize QAbstractProxyModel::span(const QModelIndex &index) const
  QSize span(const QModelIndex &index) const override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQAbstractProxyModelCall19 cuteCall = reinterpret_cast<CuteQAbstractProxyModelCall19>(taken[19]);
      const QSize * cuteGiven = cuteCall(this, &index, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractProxyModel::span(index);
  }
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
  //  bool QAbstractProxyModel::hasChildren(const QModelIndex &parent)
  //      const
  bool hasChildren(const QModelIndex &parent) const override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQAbstractProxyModelCall20 cuteCall = reinterpret_cast<CuteQAbstractProxyModelCall20>(taken[20]);
      bool cuteGiven = cuteCall(this, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractProxyModel::hasChildren(parent);
  }
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
  //  QModelIndex QAbstractProxyModel::sibling(int row, int column, const
  //      QModelIndex &idx) const
  QModelIndex sibling(
      int row,
      int column,
      const QModelIndex &idx) const override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQAbstractProxyModelCall21 cuteCall = reinterpret_cast<CuteQAbstractProxyModelCall21>(taken[21]);
      const QModelIndex * cuteGiven = cuteCall(this, row, column, &idx, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractProxyModel::sibling(row, column, idx);
  }
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
  //  QMimeData *QAbstractProxyModel::mimeData(const QModelIndexList
  //      &indexes) const
  QMimeData *mimeData(const QModelIndexList &indexes) const override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQAbstractProxyModelCall22 cuteCall = reinterpret_cast<CuteQAbstractProxyModelCall22>(taken[22]);
      void * cuteGiven = cuteCall(this, &indexes, &cuteHandled);
      if (cuteHandled) return static_cast<QMimeData *>(cuteGiven);
    }
    return QAbstractProxyModel::mimeData(indexes);
  }
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
  //  bool QAbstractProxyModel::canDropMimeData(const QMimeData *data,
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
      CuteQAbstractProxyModelCall23 cuteCall = reinterpret_cast<CuteQAbstractProxyModelCall23>(taken[23]);
      bool cuteGiven = cuteCall(this, data, static_cast<int>(action), row, column, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractProxyModel::canDropMimeData(data, action, row, column, parent);
  }
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
  //  bool QAbstractProxyModel::dropMimeData(const QMimeData *data,
  //      Qt::DropAction action, int row, int column, const QModelIndex
  //      &parent)
  bool dropMimeData(
      const QMimeData *data,
      Qt::DropAction action,
      int row,
      int column,
      const QModelIndex &parent) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQAbstractProxyModelCall24 cuteCall = reinterpret_cast<CuteQAbstractProxyModelCall24>(taken[24]);
      bool cuteGiven = cuteCall(this, data, static_cast<int>(action), row, column, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractProxyModel::dropMimeData(data, action, row, column, parent);
  }
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
  //  QStringList QAbstractProxyModel::mimeTypes() const
  QStringList mimeTypes() const override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQAbstractProxyModelCall25 cuteCall = reinterpret_cast<CuteQAbstractProxyModelCall25>(taken[25]);
      const QList<QString> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractProxyModel::mimeTypes();
  }
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
  //  Qt::DropActions QAbstractProxyModel::supportedDragActions() const
  Qt::DropActions supportedDragActions() const override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQAbstractProxyModelCall26 cuteCall = reinterpret_cast<CuteQAbstractProxyModelCall26>(taken[26]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return QFlags<Qt::DropAction>::fromInt(cuteGiven);
    }
    return QAbstractProxyModel::supportedDragActions();
  }
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
  //  Qt::DropActions QAbstractProxyModel::supportedDropActions() const
  Qt::DropActions supportedDropActions() const override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQAbstractProxyModelCall27 cuteCall = reinterpret_cast<CuteQAbstractProxyModelCall27>(taken[27]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return QFlags<Qt::DropAction>::fromInt(cuteGiven);
    }
    return QAbstractProxyModel::supportedDropActions();
  }
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
  //  QHash<int, QByteArray> QAbstractProxyModel::roleNames() const
  QHash<int, QByteArray> roleNames() const override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQAbstractProxyModelCall28 cuteCall = reinterpret_cast<CuteQAbstractProxyModelCall28>(taken[28]);
      const QHash<int, QByteArray> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractProxyModel::roleNames();
  }
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QModelIndex QAbstractItemModel::index(int row, int column, const
  //      QModelIndex &parent) const
  QModelIndex index(
      int row,
      int column,
      const QModelIndex &parent) const override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQAbstractProxyModelCall29 cuteCall = reinterpret_cast<CuteQAbstractProxyModelCall29>(taken[29]);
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
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQAbstractProxyModelCall30 cuteCall = reinterpret_cast<CuteQAbstractProxyModelCall30>(taken[30]);
      const QModelIndex * cuteGiven = cuteCall(this, &child, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QModelIndex();
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  int QAbstractItemModel::rowCount(const QModelIndex &parent) const
  int rowCount(const QModelIndex &parent) const override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQAbstractProxyModelCall31 cuteCall = reinterpret_cast<CuteQAbstractProxyModelCall31>(taken[31]);
      int cuteGiven = cuteCall(this, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return int();
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  int QAbstractItemModel::columnCount(const QModelIndex &parent) const
  int columnCount(const QModelIndex &parent) const override {
    if (taken[32]) {
      int cuteHandled = 0;
      CuteQAbstractProxyModelCall32 cuteCall = reinterpret_cast<CuteQAbstractProxyModelCall32>(taken[32]);
      int cuteGiven = cuteCall(this, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return int();
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  bool QAbstractItemModel::insertRows(int row, int count, const
  //      QModelIndex &parent)
  bool insertRows(int row, int count, const QModelIndex &parent) override {
    if (taken[33]) {
      int cuteHandled = 0;
      CuteQAbstractProxyModelCall33 cuteCall = reinterpret_cast<CuteQAbstractProxyModelCall33>(taken[33]);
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
    if (taken[34]) {
      int cuteHandled = 0;
      CuteQAbstractProxyModelCall34 cuteCall = reinterpret_cast<CuteQAbstractProxyModelCall34>(taken[34]);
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
    if (taken[35]) {
      int cuteHandled = 0;
      CuteQAbstractProxyModelCall35 cuteCall = reinterpret_cast<CuteQAbstractProxyModelCall35>(taken[35]);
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
    if (taken[36]) {
      int cuteHandled = 0;
      CuteQAbstractProxyModelCall36 cuteCall = reinterpret_cast<CuteQAbstractProxyModelCall36>(taken[36]);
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
    if (taken[37]) {
      int cuteHandled = 0;
      CuteQAbstractProxyModelCall37 cuteCall = reinterpret_cast<CuteQAbstractProxyModelCall37>(taken[37]);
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
    if (taken[38]) {
      int cuteHandled = 0;
      CuteQAbstractProxyModelCall38 cuteCall = reinterpret_cast<CuteQAbstractProxyModelCall38>(taken[38]);
      bool cuteGiven = cuteCall(this, &sourceParent, sourceColumn, count, &destinationParent, destinationChild, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::moveColumns(sourceParent, sourceColumn, count, destinationParent, destinationChild);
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
    if (taken[39]) {
      int cuteHandled = 0;
      CuteQAbstractProxyModelCall39 cuteCall = reinterpret_cast<CuteQAbstractProxyModelCall39>(taken[39]);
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
    if (taken[40]) {
      int cuteHandled = 0;
      CuteQAbstractProxyModelCall40 cuteCall = reinterpret_cast<CuteQAbstractProxyModelCall40>(taken[40]);
      cuteCall(this, &index, &roleDataSpan, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemModel::multiData(index, roleDataSpan);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  void QAbstractItemModel::resetInternalData()
  void resetInternalData() override {
    if (taken[41]) {
      int cuteHandled = 0;
      CuteQAbstractProxyModelCall41 cuteCall = reinterpret_cast<CuteQAbstractProxyModelCall41>(taken[41]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemModel::resetInternalData();
  }
#endif  // QT_CONFIG(itemmodel)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[42]) {
      int cuteHandled = 0;
      CuteQAbstractProxyModelCall42 cuteCall = reinterpret_cast<CuteQAbstractProxyModelCall42>(taken[42]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[43]) {
      int cuteHandled = 0;
      CuteQAbstractProxyModelCall43 cuteCall = reinterpret_cast<CuteQAbstractProxyModelCall43>(taken[43]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[44]) {
      int cuteHandled = 0;
      CuteQAbstractProxyModelCall44 cuteCall = reinterpret_cast<CuteQAbstractProxyModelCall44>(taken[44]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[45]) {
      int cuteHandled = 0;
      CuteQAbstractProxyModelCall45 cuteCall = reinterpret_cast<CuteQAbstractProxyModelCall45>(taken[45]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[46]) {
      int cuteHandled = 0;
      CuteQAbstractProxyModelCall46 cuteCall = reinterpret_cast<CuteQAbstractProxyModelCall46>(taken[46]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[47]) {
      int cuteHandled = 0;
      CuteQAbstractProxyModelCall47 cuteCall = reinterpret_cast<CuteQAbstractProxyModelCall47>(taken[47]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[48]) {
      int cuteHandled = 0;
      CuteQAbstractProxyModelCall48 cuteCall = reinterpret_cast<CuteQAbstractProxyModelCall48>(taken[48]);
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
    return cuteClassMeta ? cuteClassMeta : QAbstractProxyModel::metaObject();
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
    return QAbstractProxyModel::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QAbstractProxyModel::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK19QAbstractProxyModel10metaObjectEv(
    const QAbstractProxyModel *self) {
  return self->metaObject();
}

//  void *QAbstractProxyModel::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN19QAbstractProxyModel11qt_metacastEPKc(
    QAbstractProxyModel *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QAbstractProxyModel::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN19QAbstractProxyModel11qt_metacallEN11QMetaObject4CallEiPPv(
    QAbstractProxyModel *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QAbstractProxyModel::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN19QAbstractProxyModel2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QAbstractProxyModel::tr(s, c, n));
}

//  QAbstractProxyModel::QAbstractProxyModel(QObject *parent)
extern "C" Q_DECL_EXPORT
QAbstractProxyModel *ritual_ZN19QAbstractProxyModelC1EP7QObject(
    QObject *parent) {
  return new CuteQAbstractProxyModel(parent);
}

//  QAbstractProxyModel::~QAbstractProxyModel()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QAbstractProxyModelD1Ev(QAbstractProxyModel *self) {
  delete self;
}

//  void QAbstractProxyModel::setSourceModel(QAbstractItemModel *sourceModel)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QAbstractProxyModel14setSourceModelEP18QAbstractItemModel(
    QAbstractProxyModel *self,
    QAbstractItemModel *sourceModel) {
  self->setSourceModel(sourceModel);
}

//  QAbstractItemModel *QAbstractProxyModel::sourceModel() const
extern "C" Q_DECL_EXPORT
QAbstractItemModel *ritual_ZNK19QAbstractProxyModel11sourceModelEv(
    const QAbstractProxyModel *self) {
  return self->sourceModel();
}

//  QBindable<QAbstractItemModel *>
//      QAbstractProxyModel::bindableSourceModel()
extern "C" Q_DECL_EXPORT
QBindable<QAbstractItemModel *> *ritual_ZN19QAbstractProxyModel19bindableSourceModelEv(
    QAbstractProxyModel *self) {
  return new QBindable<QAbstractItemModel *>(self->bindableSourceModel());
}

//  QModelIndex QAbstractProxyModel::mapToSource(const QModelIndex
//      &proxyIndex) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZNK19QAbstractProxyModel11mapToSourceERK11QModelIndex(
    const QAbstractProxyModel *self,
    const QModelIndex *proxyIndex) {
  return new QModelIndex(self->mapToSource(*proxyIndex));
}

//  QModelIndex QAbstractProxyModel::mapFromSource(const QModelIndex
//      &sourceIndex) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZNK19QAbstractProxyModel13mapFromSourceERK11QModelIndex(
    const QAbstractProxyModel *self,
    const QModelIndex *sourceIndex) {
  return new QModelIndex(self->mapFromSource(*sourceIndex));
}

//  QItemSelection QAbstractProxyModel::mapSelectionToSource(const
//      QItemSelection &selection) const
extern "C" Q_DECL_EXPORT
QItemSelection *ritual_ZNK19QAbstractProxyModel20mapSelectionToSourceERK14QItemSelection(
    const QAbstractProxyModel *self,
    const QItemSelection *selection) {
  return new QItemSelection(self->mapSelectionToSource(*selection));
}

//  QItemSelection QAbstractProxyModel::mapSelectionFromSource(const
//      QItemSelection &selection) const
extern "C" Q_DECL_EXPORT
QItemSelection *ritual_ZNK19QAbstractProxyModel22mapSelectionFromSourceERK14QItemSelection(
    const QAbstractProxyModel *self,
    const QItemSelection *selection) {
  return new QItemSelection(self->mapSelectionFromSource(*selection));
}

//  bool QAbstractProxyModel::submit()
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QAbstractProxyModel6submitEv(QAbstractProxyModel *self) {
  return self->submit();
}

//  void QAbstractProxyModel::revert()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QAbstractProxyModel6revertEv(QAbstractProxyModel *self) {
  self->revert();
}

//  QVariant QAbstractProxyModel::data(const QModelIndex &proxyIndex, int
//      role) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK19QAbstractProxyModel4dataERK11QModelIndexi(
    const QAbstractProxyModel *self,
    const QModelIndex *proxyIndex,
    int role) {
  return new QVariant(self->data(*proxyIndex, role));
}

//  QVariant QAbstractProxyModel::headerData(int section, Qt::Orientation
//      orientation, int role) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK19QAbstractProxyModel10headerDataEiN2Qt11OrientationEi(
    const QAbstractProxyModel *self,
    int section,
    Qt::Orientation orientation,
    int role) {
  return new QVariant(self->headerData(section, orientation, role));
}

//  QMap<int, QVariant> QAbstractProxyModel::itemData(const QModelIndex
//      &index) const
extern "C" Q_DECL_EXPORT
QMap<int, QVariant> *ritual_ZNK19QAbstractProxyModel8itemDataERK11QModelIndex(
    const QAbstractProxyModel *self,
    const QModelIndex *index) {
  return new QMap<int, QVariant>(self->itemData(*index));
}

//  Qt::ItemFlags QAbstractProxyModel::flags(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK19QAbstractProxyModel5flagsERK11QModelIndex(
    const QAbstractProxyModel *self,
    const QModelIndex *index) {
  return static_cast<int>(self->flags(*index).toInt());
}

//  bool QAbstractProxyModel::setData(const QModelIndex &index, const
//      QVariant &value, int role)
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QAbstractProxyModel7setDataERK11QModelIndexRK8QVarianti(
    QAbstractProxyModel *self,
    const QModelIndex *index,
    const QVariant *value,
    int role) {
  return self->setData(*index, *value, role);
}

//  bool QAbstractProxyModel::setItemData(const QModelIndex &index, const
//      QMap<int, QVariant> &roles)
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QAbstractProxyModel11setItemDataERK11QModelIndexRK4QMapIi8QVariantE(
    QAbstractProxyModel *self,
    const QModelIndex *index,
    const QMap<int, QVariant> *roles) {
  return self->setItemData(*index, *roles);
}

//  bool QAbstractProxyModel::setHeaderData(int section, Qt::Orientation
//      orientation, const QVariant &value, int role)
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QAbstractProxyModel13setHeaderDataEiN2Qt11OrientationERK8QVarianti(
    QAbstractProxyModel *self,
    int section,
    Qt::Orientation orientation,
    const QVariant *value,
    int role) {
  return self->setHeaderData(section, orientation, *value, role);
}

//  bool QAbstractProxyModel::clearItemData(const QModelIndex &index)
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QAbstractProxyModel13clearItemDataERK11QModelIndex(
    QAbstractProxyModel *self,
    const QModelIndex *index) {
  return self->clearItemData(*index);
}

//  QModelIndex QAbstractProxyModel::buddy(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZNK19QAbstractProxyModel5buddyERK11QModelIndex(
    const QAbstractProxyModel *self,
    const QModelIndex *index) {
  return new QModelIndex(self->buddy(*index));
}

//  bool QAbstractProxyModel::canFetchMore(const QModelIndex &parent) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QAbstractProxyModel12canFetchMoreERK11QModelIndex(
    const QAbstractProxyModel *self,
    const QModelIndex *parent) {
  return self->canFetchMore(*parent);
}

//  void QAbstractProxyModel::fetchMore(const QModelIndex &parent)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QAbstractProxyModel9fetchMoreERK11QModelIndex(
    QAbstractProxyModel *self,
    const QModelIndex *parent) {
  self->fetchMore(*parent);
}

//  void QAbstractProxyModel::sort(int column, Qt::SortOrder order)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QAbstractProxyModel4sortEiN2Qt9SortOrderE(
    QAbstractProxyModel *self,
    int column,
    Qt::SortOrder order) {
  self->sort(column, order);
}

//  QSize QAbstractProxyModel::span(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK19QAbstractProxyModel4spanERK11QModelIndex(
    const QAbstractProxyModel *self,
    const QModelIndex *index) {
  return new QSize(self->span(*index));
}

//  bool QAbstractProxyModel::hasChildren(const QModelIndex &parent) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QAbstractProxyModel11hasChildrenERK11QModelIndex(
    const QAbstractProxyModel *self,
    const QModelIndex *parent) {
  return self->hasChildren(*parent);
}

//  QModelIndex QAbstractProxyModel::sibling(int row, int column, const
//      QModelIndex &idx) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZNK19QAbstractProxyModel7siblingEiiRK11QModelIndex(
    const QAbstractProxyModel *self,
    int row,
    int column,
    const QModelIndex *idx) {
  return new QModelIndex(self->sibling(row, column, *idx));
}

//  QMimeData *QAbstractProxyModel::mimeData(const QModelIndexList &indexes)
//      const
extern "C" Q_DECL_EXPORT
QMimeData *ritual_ZNK19QAbstractProxyModel8mimeDataERK5QListI11QModelIndexE(
    const QAbstractProxyModel *self,
    const QList<QModelIndex> *indexes) {
  return self->mimeData(*indexes);
}

//  bool QAbstractProxyModel::canDropMimeData(const QMimeData *data,
//      Qt::DropAction action, int row, int column, const QModelIndex
//      &parent) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QAbstractProxyModel15canDropMimeDataEPK9QMimeDataN2Qt10DropActionEiiRK11QModelIndex(
    const QAbstractProxyModel *self,
    const QMimeData *data,
    Qt::DropAction action,
    int row,
    int column,
    const QModelIndex *parent) {
  return self->canDropMimeData(data, action, row, column, *parent);
}

//  bool QAbstractProxyModel::dropMimeData(const QMimeData *data,
//      Qt::DropAction action, int row, int column, const QModelIndex
//      &parent)
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QAbstractProxyModel12dropMimeDataEPK9QMimeDataN2Qt10DropActionEiiRK11QModelIndex(
    QAbstractProxyModel *self,
    const QMimeData *data,
    Qt::DropAction action,
    int row,
    int column,
    const QModelIndex *parent) {
  return self->dropMimeData(data, action, row, column, *parent);
}

//  QStringList QAbstractProxyModel::mimeTypes() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK19QAbstractProxyModel9mimeTypesEv(
    const QAbstractProxyModel *self) {
  return new QList<QString>(self->mimeTypes());
}

//  Qt::DropActions QAbstractProxyModel::supportedDragActions() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK19QAbstractProxyModel20supportedDragActionsEv(
    const QAbstractProxyModel *self) {
  return static_cast<int>(self->supportedDragActions().toInt());
}

//  Qt::DropActions QAbstractProxyModel::supportedDropActions() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK19QAbstractProxyModel20supportedDropActionsEv(
    const QAbstractProxyModel *self) {
  return static_cast<int>(self->supportedDropActions().toInt());
}

//  QHash<int, QByteArray> QAbstractProxyModel::roleNames() const
extern "C" Q_DECL_EXPORT
QHash<int, QByteArray> *ritual_ZNK19QAbstractProxyModel9roleNamesEv(
    const QAbstractProxyModel *self) {
  return new QHash<int, QByteArray>(self->roleNames());
}

//  void QAbstractProxyModel::sourceModelChanged(QPrivateSignal a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QAbstractProxyModel18sourceModelChangedENS_14QPrivateSignalE(
    QAbstractProxyModel *self) {
  self->sourceModelChanged(QAbstractProxyModel::QPrivateSignal());
}

//  QModelIndex QAbstractProxyModel::createSourceIndex(int row, int col, void
//      *internalPtr) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZNK19QAbstractProxyModel17createSourceIndexEiiPv(
    const QAbstractProxyModel *self,
    int row,
    int col,
    void *internalPtr) {
  return new QModelIndex(self->createSourceIndex(row, col, internalPtr));
}

//  QAbstractProxyModel::QAbstractProxyModel(QAbstractProxyModelPrivate &a0,
//      QObject *parent)
extern "C" Q_DECL_EXPORT
QAbstractProxyModel *ritual_ZN19QAbstractProxyModelC1ER26QAbstractProxyModelPrivateP7QObject(
    QAbstractProxyModelPrivate *a0,
    QObject *parent) {
  return new CuteQAbstractProxyModel(*a0, parent);
}

//  QAbstractProxyModelPrivate *QAbstractProxyModel::d_func()
extern "C" Q_DECL_EXPORT
QAbstractProxyModelPrivate *ritual_ZN19QAbstractProxyModel6d_funcEv(
    QAbstractProxyModel *self) {
  return self->d_func();
}

//  const QAbstractProxyModelPrivate *QAbstractProxyModel::d_func() const
extern "C" Q_DECL_EXPORT
const QAbstractProxyModelPrivate *ritual_ZNK19QAbstractProxyModel6d_funcEv(
    const QAbstractProxyModel *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQAbstractProxyModel, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAbstractProxyModel(
    QAbstractProxyModel *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAbstractProxyModel *>(self)->take(key, call);
}

//  the method list moc wrote for QAbstractProxyModel, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QAbstractProxyModel() {
  return &QAbstractProxyModel::staticMetaObject;
}

//  void QAbstractProxyModel::setSourceModel(QAbstractItemModel *sourceModel)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QAbstractProxyModel14setSourceModelEP18QAbstractItemModel(
    QAbstractProxyModel *self,
    QAbstractItemModel *sourceModel) {
  self->QAbstractProxyModel::setSourceModel(sourceModel);
}

//  QItemSelection QAbstractProxyModel::mapSelectionToSource(const
//      QItemSelection &selection) const
extern "C" Q_DECL_EXPORT
QItemSelection *ritual_own_ZNK19QAbstractProxyModel20mapSelectionToSourceERK14QItemSelection(
    const QAbstractProxyModel *self,
    const QItemSelection *selection) {
  return new QItemSelection(
      self->QAbstractProxyModel::mapSelectionToSource(
          *selection));
}

//  QItemSelection QAbstractProxyModel::mapSelectionFromSource(const
//      QItemSelection &selection) const
extern "C" Q_DECL_EXPORT
QItemSelection *ritual_own_ZNK19QAbstractProxyModel22mapSelectionFromSourceERK14QItemSelection(
    const QAbstractProxyModel *self,
    const QItemSelection *selection) {
  return new QItemSelection(
      self->QAbstractProxyModel::mapSelectionFromSource(
          *selection));
}

//  bool QAbstractProxyModel::submit()
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN19QAbstractProxyModel6submitEv(QAbstractProxyModel *self) {
  return self->QAbstractProxyModel::submit();
}

//  void QAbstractProxyModel::revert()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QAbstractProxyModel6revertEv(QAbstractProxyModel *self) {
  self->QAbstractProxyModel::revert();
}

//  QVariant QAbstractProxyModel::data(const QModelIndex &proxyIndex, int
//      role) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZNK19QAbstractProxyModel4dataERK11QModelIndexi(
    const QAbstractProxyModel *self,
    const QModelIndex *proxyIndex,
    int role) {
  return new QVariant(self->QAbstractProxyModel::data(*proxyIndex, role));
}

//  QVariant QAbstractProxyModel::headerData(int section, Qt::Orientation
//      orientation, int role) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZNK19QAbstractProxyModel10headerDataEiN2Qt11OrientationEi(
    const QAbstractProxyModel *self,
    int section,
    Qt::Orientation orientation,
    int role) {
  return new QVariant(
      self->QAbstractProxyModel::headerData(
          section,
          orientation,
          role));
}

//  Qt::ItemFlags QAbstractProxyModel::flags(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK19QAbstractProxyModel5flagsERK11QModelIndex(
    const QAbstractProxyModel *self,
    const QModelIndex *index) {
  return static_cast<int>(self->QAbstractProxyModel::flags(*index).toInt());
}

//  bool QAbstractProxyModel::setData(const QModelIndex &index, const
//      QVariant &value, int role)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN19QAbstractProxyModel7setDataERK11QModelIndexRK8QVarianti(
    QAbstractProxyModel *self,
    const QModelIndex *index,
    const QVariant *value,
    int role) {
  return self->QAbstractProxyModel::setData(*index, *value, role);
}

//  bool QAbstractProxyModel::setHeaderData(int section, Qt::Orientation
//      orientation, const QVariant &value, int role)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN19QAbstractProxyModel13setHeaderDataEiN2Qt11OrientationERK8QVarianti(
    QAbstractProxyModel *self,
    int section,
    Qt::Orientation orientation,
    const QVariant *value,
    int role) {
  return self->QAbstractProxyModel::setHeaderData(
      section,
      orientation,
      *value,
      role);
}

//  bool QAbstractProxyModel::clearItemData(const QModelIndex &index)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN19QAbstractProxyModel13clearItemDataERK11QModelIndex(
    QAbstractProxyModel *self,
    const QModelIndex *index) {
  return self->QAbstractProxyModel::clearItemData(*index);
}

//  QModelIndex QAbstractProxyModel::buddy(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_own_ZNK19QAbstractProxyModel5buddyERK11QModelIndex(
    const QAbstractProxyModel *self,
    const QModelIndex *index) {
  return new QModelIndex(self->QAbstractProxyModel::buddy(*index));
}

//  bool QAbstractProxyModel::canFetchMore(const QModelIndex &parent) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK19QAbstractProxyModel12canFetchMoreERK11QModelIndex(
    const QAbstractProxyModel *self,
    const QModelIndex *parent) {
  return self->QAbstractProxyModel::canFetchMore(*parent);
}

//  void QAbstractProxyModel::fetchMore(const QModelIndex &parent)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QAbstractProxyModel9fetchMoreERK11QModelIndex(
    QAbstractProxyModel *self,
    const QModelIndex *parent) {
  self->QAbstractProxyModel::fetchMore(*parent);
}

//  void QAbstractProxyModel::sort(int column, Qt::SortOrder order)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QAbstractProxyModel4sortEiN2Qt9SortOrderE(
    QAbstractProxyModel *self,
    int column,
    Qt::SortOrder order) {
  self->QAbstractProxyModel::sort(column, order);
}

//  QSize QAbstractProxyModel::span(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
QSize *ritual_own_ZNK19QAbstractProxyModel4spanERK11QModelIndex(
    const QAbstractProxyModel *self,
    const QModelIndex *index) {
  return new QSize(self->QAbstractProxyModel::span(*index));
}

//  bool QAbstractProxyModel::hasChildren(const QModelIndex &parent) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK19QAbstractProxyModel11hasChildrenERK11QModelIndex(
    const QAbstractProxyModel *self,
    const QModelIndex *parent) {
  return self->QAbstractProxyModel::hasChildren(*parent);
}

//  QModelIndex QAbstractProxyModel::sibling(int row, int column, const
//      QModelIndex &idx) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_own_ZNK19QAbstractProxyModel7siblingEiiRK11QModelIndex(
    const QAbstractProxyModel *self,
    int row,
    int column,
    const QModelIndex *idx) {
  return new QModelIndex(
      self->QAbstractProxyModel::sibling(
          row,
          column,
          *idx));
}

//  bool QAbstractProxyModel::canDropMimeData(const QMimeData *data,
//      Qt::DropAction action, int row, int column, const QModelIndex
//      &parent) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK19QAbstractProxyModel15canDropMimeDataEPK9QMimeDataN2Qt10DropActionEiiRK11QModelIndex(
    const QAbstractProxyModel *self,
    const QMimeData *data,
    Qt::DropAction action,
    int row,
    int column,
    const QModelIndex *parent) {
  return self->QAbstractProxyModel::canDropMimeData(
      data,
      action,
      row,
      column,
      *parent);
}

//  bool QAbstractProxyModel::dropMimeData(const QMimeData *data,
//      Qt::DropAction action, int row, int column, const QModelIndex
//      &parent)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN19QAbstractProxyModel12dropMimeDataEPK9QMimeDataN2Qt10DropActionEiiRK11QModelIndex(
    QAbstractProxyModel *self,
    const QMimeData *data,
    Qt::DropAction action,
    int row,
    int column,
    const QModelIndex *parent) {
  return self->QAbstractProxyModel::dropMimeData(
      data,
      action,
      row,
      column,
      *parent);
}

//  Qt::DropActions QAbstractProxyModel::supportedDragActions() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK19QAbstractProxyModel20supportedDragActionsEv(
    const QAbstractProxyModel *self) {
  return static_cast<int>(
      self->QAbstractProxyModel::supportedDragActions().toInt());
}

//  Qt::DropActions QAbstractProxyModel::supportedDropActions() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK19QAbstractProxyModel20supportedDropActionsEv(
    const QAbstractProxyModel *self) {
  return static_cast<int>(
      self->QAbstractProxyModel::supportedDropActions().toInt());
}

//  a QBindable<QAbstractItemModel *> a ritual of QAbstractProxyModel gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QAbstractProxyModel__QBindable_QAbstractItemModel(
    QBindable<QAbstractItemModel *> *self) {
  delete self;
}

#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(proxymodel)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(proxymodel)
#if QT_CONFIG(proxymodel)

//  QMap<int, QVariant> QAbstractProxyModel::itemData(const QModelIndex
//      &index) const
extern "C" Q_DECL_EXPORT
QMap<int, QVariant> *ritual_own_ZNK19QAbstractProxyModel8itemDataERK11QModelIndex(
    const QAbstractProxyModel *self,
    const QModelIndex *index) {
  return new QMap<int, QVariant>(
      self->QAbstractProxyModel::itemData(
          *index));
}

//  bool QAbstractProxyModel::setItemData(const QModelIndex &index, const
//      QMap<int, QVariant> &roles)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN19QAbstractProxyModel11setItemDataERK11QModelIndexRK4QMapIi8QVariantE(
    QAbstractProxyModel *self,
    const QModelIndex *index,
    const QMap<int, QVariant> *roles) {
  return self->QAbstractProxyModel::setItemData(*index, *roles);
}

//  QMimeData *QAbstractProxyModel::mimeData(const QModelIndexList &indexes)
//      const
extern "C" Q_DECL_EXPORT
QMimeData *ritual_own_ZNK19QAbstractProxyModel8mimeDataERK5QListI11QModelIndexE(
    const QAbstractProxyModel *self,
    const QList<QModelIndex> *indexes) {
  return self->QAbstractProxyModel::mimeData(*indexes);
}

//  QStringList QAbstractProxyModel::mimeTypes() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_own_ZNK19QAbstractProxyModel9mimeTypesEv(
    const QAbstractProxyModel *self) {
  return new QList<QString>(self->QAbstractProxyModel::mimeTypes());
}

//  QHash<int, QByteArray> QAbstractProxyModel::roleNames() const
extern "C" Q_DECL_EXPORT
QHash<int, QByteArray> *ritual_own_ZNK19QAbstractProxyModel9roleNamesEv(
    const QAbstractProxyModel *self) {
  return new QHash<int, QByteArray>(self->QAbstractProxyModel::roleNames());
}

#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(proxymodel)
