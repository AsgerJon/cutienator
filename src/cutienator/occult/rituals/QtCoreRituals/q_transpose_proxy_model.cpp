//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qtransposeproxymodel.h, Qt 6.12.0. Changes made here are lost,
//  save what 'setSourceModel' does after Qt's own, written by hand on
//  2026-12-23, and 'cuteIndexFits', 'CuteQTransposeProxyModel', written by
//  hand on 2026-12-24, and 'CuteQTransposeProxyModel',
//  'CutePlacedQTransposeProxyModel',
//  'ritual_cute_placed_size_QTransposeProxyModel',
//  'ritual_cute_place_QTransposeProxyModel', written by hand on 2026-12-24,
//  and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <new>
#include <QtCore/qglobal.h>
#if QT_CONFIG(proxymodel) && QT_CONFIG(transposeproxymodel)
#if QT_CONFIG(transposeproxymodel)
#include <QtCore/qtransposeproxymodel.h>
#include <QtCore/qstring.h>
#include <QtCore/qabstractitemmodel.h>
#include <QtCore/qvariant.h>
#include <QtCore/qsize.h>
#include <QtCore/qitemselectionmodel.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>
#include <cstring>

//  Of the ritual file of QAbstractProxyModel.
void cuteTellAsSourceGoes(QAbstractProxyModel *self,
                          QAbstractItemModel *source);

//  A QTransposeProxyModel that Python can take functions over in. Every QTransposeProxyModel
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(proxymodel)
#if QT_CONFIG(transposeproxymodel)
typedef void (*CuteQTransposeProxyModelCall0)(const void *, QAbstractItemModel *, int *);
#endif  // QT_CONFIG(transposeproxymodel)
#endif  // QT_CONFIG(proxymodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(transposeproxymodel)
typedef int (*CuteQTransposeProxyModelCall1)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(transposeproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(transposeproxymodel)
typedef int (*CuteQTransposeProxyModelCall2)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(transposeproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(transposeproxymodel)
typedef const QVariant * (*CuteQTransposeProxyModelCall3)(const void *, int, int, int, int *);
#endif  // QT_CONFIG(transposeproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(transposeproxymodel)
typedef bool (*CuteQTransposeProxyModelCall4)(const void *, int, int, const QVariant *, int, int *);
#endif  // QT_CONFIG(transposeproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(transposeproxymodel)
typedef bool (*CuteQTransposeProxyModelCall5)(const void *, const QModelIndex *, const QMap<int, QVariant> *, int *);
#endif  // QT_CONFIG(transposeproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(transposeproxymodel)
typedef const QSize * (*CuteQTransposeProxyModelCall6)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(transposeproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(transposeproxymodel)
typedef const QMap<int, QVariant> * (*CuteQTransposeProxyModelCall7)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(transposeproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
#if QT_CONFIG(transposeproxymodel)
typedef const QModelIndex * (*CuteQTransposeProxyModelCall8)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(transposeproxymodel)
#endif  // QT_CONFIG(proxymodel)
#if QT_CONFIG(proxymodel)
#if QT_CONFIG(transposeproxymodel)
typedef const QModelIndex * (*CuteQTransposeProxyModelCall9)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(transposeproxymodel)
#endif  // QT_CONFIG(proxymodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(transposeproxymodel)
typedef const QModelIndex * (*CuteQTransposeProxyModelCall10)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(transposeproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(transposeproxymodel)
typedef const QModelIndex * (*CuteQTransposeProxyModelCall11)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(transposeproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(transposeproxymodel)
typedef bool (*CuteQTransposeProxyModelCall12)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(transposeproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(transposeproxymodel)
typedef bool (*CuteQTransposeProxyModelCall13)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(transposeproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(transposeproxymodel)
typedef bool (*CuteQTransposeProxyModelCall14)(const void *, const QModelIndex *, int, int, const QModelIndex *, int, int *);
#endif  // QT_CONFIG(transposeproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(transposeproxymodel)
typedef bool (*CuteQTransposeProxyModelCall15)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(transposeproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(transposeproxymodel)
typedef bool (*CuteQTransposeProxyModelCall16)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(transposeproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(transposeproxymodel)
typedef bool (*CuteQTransposeProxyModelCall17)(const void *, const QModelIndex *, int, int, const QModelIndex *, int, int *);
#endif  // QT_CONFIG(transposeproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(transposeproxymodel)
typedef void (*CuteQTransposeProxyModelCall18)(const void *, int, int, int *);
#endif  // QT_CONFIG(transposeproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
typedef const QItemSelection * (*CuteQTransposeProxyModelCall19)(const void *, const QItemSelection *, int *);
#endif  // QT_CONFIG(proxymodel)
#if QT_CONFIG(proxymodel)
typedef const QItemSelection * (*CuteQTransposeProxyModelCall20)(const void *, const QItemSelection *, int *);
#endif  // QT_CONFIG(proxymodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
typedef bool (*CuteQTransposeProxyModelCall21)(const void *, int *);
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
typedef void (*CuteQTransposeProxyModelCall22)(const void *, int *);
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
typedef const QVariant * (*CuteQTransposeProxyModelCall23)(const void *, const QModelIndex *, int, int *);
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
typedef int (*CuteQTransposeProxyModelCall24)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
typedef bool (*CuteQTransposeProxyModelCall25)(const void *, const QModelIndex *, const QVariant *, int, int *);
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
typedef bool (*CuteQTransposeProxyModelCall26)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
typedef const QModelIndex * (*CuteQTransposeProxyModelCall27)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
typedef bool (*CuteQTransposeProxyModelCall28)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
typedef void (*CuteQTransposeProxyModelCall29)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
typedef bool (*CuteQTransposeProxyModelCall30)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
typedef const QModelIndex * (*CuteQTransposeProxyModelCall31)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
typedef void * (*CuteQTransposeProxyModelCall32)(const void *, const QList<QModelIndex> *, int *);
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
typedef bool (*CuteQTransposeProxyModelCall33)(const void *, const QMimeData *, int, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
typedef bool (*CuteQTransposeProxyModelCall34)(const void *, const QMimeData *, int, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
typedef const QList<QString> * (*CuteQTransposeProxyModelCall35)(const void *, int *);
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
typedef int (*CuteQTransposeProxyModelCall36)(const void *, int *);
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
typedef int (*CuteQTransposeProxyModelCall37)(const void *, int *);
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
typedef const QHash<int, QByteArray> * (*CuteQTransposeProxyModelCall38)(const void *, int *);
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QList<QModelIndex> * (*CuteQTransposeProxyModelCall39)(const void *, const QModelIndex *, int, const QVariant *, int, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQTransposeProxyModelCall40)(const void *, const QModelIndex *, const QModelRoleDataSpan *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQTransposeProxyModelCall41)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQTransposeProxyModelCall42)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQTransposeProxyModelCall43)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTransposeProxyModelCall44)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTransposeProxyModelCall45)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTransposeProxyModelCall46)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTransposeProxyModelCall47)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTransposeProxyModelCall48)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
//  By hand on 2026-12-24 (the ledger's P274): whether an index is one of a
//  model. Qt's class trusts that it is, and hands what is at the address
//  inside of it on to the source model. An index of another gives none, as
//  with a QSortFilterProxyModel, which looks itself.
static bool cuteIndexFits(
    const QModelIndex &index, const QAbstractItemModel *model,
    const char *function) {
  if (!index.isValid() || index.model() == model)
    return true;
  qWarning("%s: index of another model", function);
  return false;
}

class CuteQTransposeProxyModel : public QTransposeProxyModel {
public:
  using QTransposeProxyModel::QTransposeProxyModel;
  void *taken[49] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(proxymodel)
#if QT_CONFIG(transposeproxymodel)
    if (!std::strcmp(key, "_ZN19QAbstractProxyModel14setSourceModelEP18QAbstractItemModel")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(transposeproxymodel)
#endif  // QT_CONFIG(proxymodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(transposeproxymodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel8rowCountERK11QModelIndex")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(transposeproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(transposeproxymodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel11columnCountERK11QModelIndex")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(transposeproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(transposeproxymodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel10headerDataEiN2Qt11OrientationEi")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(transposeproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(transposeproxymodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel13setHeaderDataEiN2Qt11OrientationERK8QVarianti")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(transposeproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(transposeproxymodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel11setItemDataERK11QModelIndexRK4QMapIi8QVariantE")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(transposeproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(transposeproxymodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel4spanERK11QModelIndex")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(transposeproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(transposeproxymodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel8itemDataERK11QModelIndex")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(transposeproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
#if QT_CONFIG(transposeproxymodel)
    if (!std::strcmp(key, "_ZNK19QAbstractProxyModel13mapFromSourceERK11QModelIndex")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(transposeproxymodel)
#endif  // QT_CONFIG(proxymodel)
#if QT_CONFIG(proxymodel)
#if QT_CONFIG(transposeproxymodel)
    if (!std::strcmp(key, "_ZNK19QAbstractProxyModel11mapToSourceERK11QModelIndex")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(transposeproxymodel)
#endif  // QT_CONFIG(proxymodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(transposeproxymodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel6parentERK11QModelIndex")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(transposeproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(transposeproxymodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel5indexEiiRK11QModelIndex")) {
      taken[11] = call;
      return true;
    }
#endif  // QT_CONFIG(transposeproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(transposeproxymodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel10insertRowsEiiRK11QModelIndex")) {
      taken[12] = call;
      return true;
    }
#endif  // QT_CONFIG(transposeproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(transposeproxymodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel10removeRowsEiiRK11QModelIndex")) {
      taken[13] = call;
      return true;
    }
#endif  // QT_CONFIG(transposeproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(transposeproxymodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel8moveRowsERK11QModelIndexiiS2_i")) {
      taken[14] = call;
      return true;
    }
#endif  // QT_CONFIG(transposeproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(transposeproxymodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel13insertColumnsEiiRK11QModelIndex")) {
      taken[15] = call;
      return true;
    }
#endif  // QT_CONFIG(transposeproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(transposeproxymodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel13removeColumnsEiiRK11QModelIndex")) {
      taken[16] = call;
      return true;
    }
#endif  // QT_CONFIG(transposeproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(transposeproxymodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel11moveColumnsERK11QModelIndexiiS2_i")) {
      taken[17] = call;
      return true;
    }
#endif  // QT_CONFIG(transposeproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(transposeproxymodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel4sortEiN2Qt9SortOrderE")) {
      taken[18] = call;
      return true;
    }
#endif  // QT_CONFIG(transposeproxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
    if (!std::strcmp(key, "_ZNK19QAbstractProxyModel20mapSelectionToSourceERK14QItemSelection")) {
      taken[19] = call;
      return true;
    }
#endif  // QT_CONFIG(proxymodel)
#if QT_CONFIG(proxymodel)
    if (!std::strcmp(key, "_ZNK19QAbstractProxyModel22mapSelectionFromSourceERK14QItemSelection")) {
      taken[20] = call;
      return true;
    }
#endif  // QT_CONFIG(proxymodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel6submitEv")) {
      taken[21] = call;
      return true;
    }
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel6revertEv")) {
      taken[22] = call;
      return true;
    }
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel4dataERK11QModelIndexi")) {
      taken[23] = call;
      return true;
    }
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel5flagsERK11QModelIndex")) {
      taken[24] = call;
      return true;
    }
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel7setDataERK11QModelIndexRK8QVarianti")) {
      taken[25] = call;
      return true;
    }
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel13clearItemDataERK11QModelIndex")) {
      taken[26] = call;
      return true;
    }
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel5buddyERK11QModelIndex")) {
      taken[27] = call;
      return true;
    }
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel12canFetchMoreERK11QModelIndex")) {
      taken[28] = call;
      return true;
    }
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel9fetchMoreERK11QModelIndex")) {
      taken[29] = call;
      return true;
    }
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel11hasChildrenERK11QModelIndex")) {
      taken[30] = call;
      return true;
    }
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel7siblingEiiRK11QModelIndex")) {
      taken[31] = call;
      return true;
    }
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel8mimeDataERK5QListI11QModelIndexE")) {
      taken[32] = call;
      return true;
    }
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel15canDropMimeDataEPK9QMimeDataN2Qt10DropActionEiiRK11QModelIndex")) {
      taken[33] = call;
      return true;
    }
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel12dropMimeDataEPK9QMimeDataN2Qt10DropActionEiiRK11QModelIndex")) {
      taken[34] = call;
      return true;
    }
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel9mimeTypesEv")) {
      taken[35] = call;
      return true;
    }
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel20supportedDragActionsEv")) {
      taken[36] = call;
      return true;
    }
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel20supportedDropActionsEv")) {
      taken[37] = call;
      return true;
    }
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel9roleNamesEv")) {
      taken[38] = call;
      return true;
    }
#endif  // QT_CONFIG(proxymodel)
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
#if QT_CONFIG(transposeproxymodel)
  //  void QTransposeProxyModel::setSourceModel(QAbstractItemModel
  //      *newSourceModel)
  void setSourceModel(QAbstractItemModel *newSourceModel) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQTransposeProxyModelCall0 cuteCall = reinterpret_cast<CuteQTransposeProxyModelCall0>(taken[0]);
      cuteCall(this, newSourceModel, &cuteHandled);
      if (cuteHandled) return;
    }
    QTransposeProxyModel::setSourceModel(newSourceModel);
    cuteTellAsSourceGoes(this, newSourceModel);
  }
#endif  // QT_CONFIG(transposeproxymodel)
#endif  // QT_CONFIG(proxymodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(transposeproxymodel)
  //  int QTransposeProxyModel::rowCount(const QModelIndex &parent) const
  int rowCount(const QModelIndex &parent) const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQTransposeProxyModelCall1 cuteCall = reinterpret_cast<CuteQTransposeProxyModelCall1>(taken[1]);
      int cuteGiven = cuteCall(this, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QTransposeProxyModel::rowCount(parent);
  }
#endif  // QT_CONFIG(transposeproxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(transposeproxymodel)
  //  int QTransposeProxyModel::columnCount(const QModelIndex &parent)
  //      const
  int columnCount(const QModelIndex &parent) const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQTransposeProxyModelCall2 cuteCall = reinterpret_cast<CuteQTransposeProxyModelCall2>(taken[2]);
      int cuteGiven = cuteCall(this, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QTransposeProxyModel::columnCount(parent);
  }
#endif  // QT_CONFIG(transposeproxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(transposeproxymodel)
  //  QVariant QTransposeProxyModel::headerData(int section,
  //      Qt::Orientation orientation, int role) const
  QVariant headerData(
      int section,
      Qt::Orientation orientation,
      int role) const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQTransposeProxyModelCall3 cuteCall = reinterpret_cast<CuteQTransposeProxyModelCall3>(taken[3]);
      const QVariant * cuteGiven = cuteCall(this, section, static_cast<int>(orientation), role, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QTransposeProxyModel::headerData(section, orientation, role);
  }
#endif  // QT_CONFIG(transposeproxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(transposeproxymodel)
  //  bool QTransposeProxyModel::setHeaderData(int section, Qt::Orientation
  //      orientation, const QVariant &value, int role)
  bool setHeaderData(
      int section,
      Qt::Orientation orientation,
      const QVariant &value,
      int role) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQTransposeProxyModelCall4 cuteCall = reinterpret_cast<CuteQTransposeProxyModelCall4>(taken[4]);
      bool cuteGiven = cuteCall(this, section, static_cast<int>(orientation), &value, role, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QTransposeProxyModel::setHeaderData(section, orientation, value, role);
  }
#endif  // QT_CONFIG(transposeproxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(transposeproxymodel)
  //  bool QTransposeProxyModel::setItemData(const QModelIndex &index,
  //      const QMap<int, QVariant> &roles)
  bool setItemData(
      const QModelIndex &index,
      const QMap<int, QVariant> &roles) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQTransposeProxyModelCall5 cuteCall = reinterpret_cast<CuteQTransposeProxyModelCall5>(taken[5]);
      bool cuteGiven = cuteCall(this, &index, &roles, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QTransposeProxyModel::setItemData(index, roles);
  }
#endif  // QT_CONFIG(transposeproxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(transposeproxymodel)
  //  QSize QTransposeProxyModel::span(const QModelIndex &index) const
  QSize span(const QModelIndex &index) const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQTransposeProxyModelCall6 cuteCall = reinterpret_cast<CuteQTransposeProxyModelCall6>(taken[6]);
      const QSize * cuteGiven = cuteCall(this, &index, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QTransposeProxyModel::span(index);
  }
#endif  // QT_CONFIG(transposeproxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(transposeproxymodel)
  //  QMap<int, QVariant> QTransposeProxyModel::itemData(const QModelIndex
  //      &index) const
  QMap<int, QVariant> itemData(const QModelIndex &index) const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQTransposeProxyModelCall7 cuteCall = reinterpret_cast<CuteQTransposeProxyModelCall7>(taken[7]);
      const QMap<int, QVariant> * cuteGiven = cuteCall(this, &index, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QTransposeProxyModel::itemData(index);
  }
#endif  // QT_CONFIG(transposeproxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(proxymodel)
#if QT_CONFIG(transposeproxymodel)
  //  QModelIndex QTransposeProxyModel::mapFromSource(const QModelIndex
  //      &sourceIndex) const
  QModelIndex mapFromSource(const QModelIndex &sourceIndex) const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQTransposeProxyModelCall8 cuteCall = reinterpret_cast<CuteQTransposeProxyModelCall8>(taken[8]);
      const QModelIndex * cuteGiven = cuteCall(this, &sourceIndex, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    if (!cuteIndexFits(
            sourceIndex, sourceModel(), "QTransposeProxyModel::mapFromSource"))
      return QModelIndex();
    return QTransposeProxyModel::mapFromSource(sourceIndex);
  }
#endif  // QT_CONFIG(transposeproxymodel)
#endif  // QT_CONFIG(proxymodel)

#if QT_CONFIG(proxymodel)
#if QT_CONFIG(transposeproxymodel)
  //  QModelIndex QTransposeProxyModel::mapToSource(const QModelIndex
  //      &proxyIndex) const
  QModelIndex mapToSource(const QModelIndex &proxyIndex) const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQTransposeProxyModelCall9 cuteCall = reinterpret_cast<CuteQTransposeProxyModelCall9>(taken[9]);
      const QModelIndex * cuteGiven = cuteCall(this, &proxyIndex, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    if (!cuteIndexFits(proxyIndex, this, "QTransposeProxyModel::mapToSource"))
      return QModelIndex();
    return QTransposeProxyModel::mapToSource(proxyIndex);
  }
#endif  // QT_CONFIG(transposeproxymodel)
#endif  // QT_CONFIG(proxymodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(transposeproxymodel)
  //  QModelIndex QTransposeProxyModel::parent(const QModelIndex &index)
  //      const
  QModelIndex parent(const QModelIndex &index) const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQTransposeProxyModelCall10 cuteCall = reinterpret_cast<CuteQTransposeProxyModelCall10>(taken[10]);
      const QModelIndex * cuteGiven = cuteCall(this, &index, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    if (!cuteIndexFits(index, this, "QTransposeProxyModel::parent"))
      return QModelIndex();
    return QTransposeProxyModel::parent(index);
  }
#endif  // QT_CONFIG(transposeproxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(transposeproxymodel)
  //  QModelIndex QTransposeProxyModel::index(int row, int column, const
  //      QModelIndex &parent) const
  QModelIndex index(
      int row,
      int column,
      const QModelIndex &parent) const override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQTransposeProxyModelCall11 cuteCall = reinterpret_cast<CuteQTransposeProxyModelCall11>(taken[11]);
      const QModelIndex * cuteGiven = cuteCall(this, row, column, &parent, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QTransposeProxyModel::index(row, column, parent);
  }
#endif  // QT_CONFIG(transposeproxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(transposeproxymodel)
  //  bool QTransposeProxyModel::insertRows(int row, int count, const
  //      QModelIndex &parent)
  bool insertRows(int row, int count, const QModelIndex &parent) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQTransposeProxyModelCall12 cuteCall = reinterpret_cast<CuteQTransposeProxyModelCall12>(taken[12]);
      bool cuteGiven = cuteCall(this, row, count, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QTransposeProxyModel::insertRows(row, count, parent);
  }
#endif  // QT_CONFIG(transposeproxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(transposeproxymodel)
  //  bool QTransposeProxyModel::removeRows(int row, int count, const
  //      QModelIndex &parent)
  bool removeRows(int row, int count, const QModelIndex &parent) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQTransposeProxyModelCall13 cuteCall = reinterpret_cast<CuteQTransposeProxyModelCall13>(taken[13]);
      bool cuteGiven = cuteCall(this, row, count, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QTransposeProxyModel::removeRows(row, count, parent);
  }
#endif  // QT_CONFIG(transposeproxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(transposeproxymodel)
  //  bool QTransposeProxyModel::moveRows(const QModelIndex &sourceParent,
  //      int sourceRow, int count, const QModelIndex &destinationParent,
  //      int destinationChild)
  bool moveRows(
      const QModelIndex &sourceParent,
      int sourceRow,
      int count,
      const QModelIndex &destinationParent,
      int destinationChild) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQTransposeProxyModelCall14 cuteCall = reinterpret_cast<CuteQTransposeProxyModelCall14>(taken[14]);
      bool cuteGiven = cuteCall(this, &sourceParent, sourceRow, count, &destinationParent, destinationChild, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QTransposeProxyModel::moveRows(sourceParent, sourceRow, count, destinationParent, destinationChild);
  }
#endif  // QT_CONFIG(transposeproxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(transposeproxymodel)
  //  bool QTransposeProxyModel::insertColumns(int column, int count, const
  //      QModelIndex &parent)
  bool insertColumns(
      int column,
      int count,
      const QModelIndex &parent) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQTransposeProxyModelCall15 cuteCall = reinterpret_cast<CuteQTransposeProxyModelCall15>(taken[15]);
      bool cuteGiven = cuteCall(this, column, count, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QTransposeProxyModel::insertColumns(column, count, parent);
  }
#endif  // QT_CONFIG(transposeproxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(transposeproxymodel)
  //  bool QTransposeProxyModel::removeColumns(int column, int count, const
  //      QModelIndex &parent)
  bool removeColumns(
      int column,
      int count,
      const QModelIndex &parent) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQTransposeProxyModelCall16 cuteCall = reinterpret_cast<CuteQTransposeProxyModelCall16>(taken[16]);
      bool cuteGiven = cuteCall(this, column, count, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QTransposeProxyModel::removeColumns(column, count, parent);
  }
#endif  // QT_CONFIG(transposeproxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(transposeproxymodel)
  //  bool QTransposeProxyModel::moveColumns(const QModelIndex
  //      &sourceParent, int sourceColumn, int count, const QModelIndex
  //      &destinationParent, int destinationChild)
  bool moveColumns(
      const QModelIndex &sourceParent,
      int sourceColumn,
      int count,
      const QModelIndex &destinationParent,
      int destinationChild) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQTransposeProxyModelCall17 cuteCall = reinterpret_cast<CuteQTransposeProxyModelCall17>(taken[17]);
      bool cuteGiven = cuteCall(this, &sourceParent, sourceColumn, count, &destinationParent, destinationChild, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QTransposeProxyModel::moveColumns(sourceParent, sourceColumn, count, destinationParent, destinationChild);
  }
#endif  // QT_CONFIG(transposeproxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(transposeproxymodel)
  //  void QTransposeProxyModel::sort(int column, Qt::SortOrder order)
  void sort(int column, Qt::SortOrder order) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQTransposeProxyModelCall18 cuteCall = reinterpret_cast<CuteQTransposeProxyModelCall18>(taken[18]);
      cuteCall(this, column, static_cast<int>(order), &cuteHandled);
      if (cuteHandled) return;
    }
    QTransposeProxyModel::sort(column, order);
  }
#endif  // QT_CONFIG(transposeproxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(proxymodel)
  //  QItemSelection QAbstractProxyModel::mapSelectionToSource(const
  //      QItemSelection &selection) const
  QItemSelection mapSelectionToSource(
      const QItemSelection &selection) const override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQTransposeProxyModelCall19 cuteCall = reinterpret_cast<CuteQTransposeProxyModelCall19>(taken[19]);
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
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQTransposeProxyModelCall20 cuteCall = reinterpret_cast<CuteQTransposeProxyModelCall20>(taken[20]);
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
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQTransposeProxyModelCall21 cuteCall = reinterpret_cast<CuteQTransposeProxyModelCall21>(taken[21]);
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
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQTransposeProxyModelCall22 cuteCall = reinterpret_cast<CuteQTransposeProxyModelCall22>(taken[22]);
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
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQTransposeProxyModelCall23 cuteCall = reinterpret_cast<CuteQTransposeProxyModelCall23>(taken[23]);
      const QVariant * cuteGiven = cuteCall(this, &proxyIndex, role, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractProxyModel::data(proxyIndex, role);
  }
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
  //  Qt::ItemFlags QAbstractProxyModel::flags(const QModelIndex &index)
  //      const
  Qt::ItemFlags flags(const QModelIndex &index) const override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQTransposeProxyModelCall24 cuteCall = reinterpret_cast<CuteQTransposeProxyModelCall24>(taken[24]);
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
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQTransposeProxyModelCall25 cuteCall = reinterpret_cast<CuteQTransposeProxyModelCall25>(taken[25]);
      bool cuteGiven = cuteCall(this, &index, &value, role, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractProxyModel::setData(index, value, role);
  }
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
  //  bool QAbstractProxyModel::clearItemData(const QModelIndex &index)
  bool clearItemData(const QModelIndex &index) override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQTransposeProxyModelCall26 cuteCall = reinterpret_cast<CuteQTransposeProxyModelCall26>(taken[26]);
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
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQTransposeProxyModelCall27 cuteCall = reinterpret_cast<CuteQTransposeProxyModelCall27>(taken[27]);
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
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQTransposeProxyModelCall28 cuteCall = reinterpret_cast<CuteQTransposeProxyModelCall28>(taken[28]);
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
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQTransposeProxyModelCall29 cuteCall = reinterpret_cast<CuteQTransposeProxyModelCall29>(taken[29]);
      cuteCall(this, &parent, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractProxyModel::fetchMore(parent);
  }
#endif  // QT_CONFIG(proxymodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(proxymodel)
  //  bool QAbstractProxyModel::hasChildren(const QModelIndex &parent)
  //      const
  bool hasChildren(const QModelIndex &parent) const override {
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQTransposeProxyModelCall30 cuteCall = reinterpret_cast<CuteQTransposeProxyModelCall30>(taken[30]);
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
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQTransposeProxyModelCall31 cuteCall = reinterpret_cast<CuteQTransposeProxyModelCall31>(taken[31]);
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
    if (taken[32]) {
      int cuteHandled = 0;
      CuteQTransposeProxyModelCall32 cuteCall = reinterpret_cast<CuteQTransposeProxyModelCall32>(taken[32]);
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
    if (taken[33]) {
      int cuteHandled = 0;
      CuteQTransposeProxyModelCall33 cuteCall = reinterpret_cast<CuteQTransposeProxyModelCall33>(taken[33]);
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
    if (taken[34]) {
      int cuteHandled = 0;
      CuteQTransposeProxyModelCall34 cuteCall = reinterpret_cast<CuteQTransposeProxyModelCall34>(taken[34]);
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
    if (taken[35]) {
      int cuteHandled = 0;
      CuteQTransposeProxyModelCall35 cuteCall = reinterpret_cast<CuteQTransposeProxyModelCall35>(taken[35]);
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
    if (taken[36]) {
      int cuteHandled = 0;
      CuteQTransposeProxyModelCall36 cuteCall = reinterpret_cast<CuteQTransposeProxyModelCall36>(taken[36]);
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
    if (taken[37]) {
      int cuteHandled = 0;
      CuteQTransposeProxyModelCall37 cuteCall = reinterpret_cast<CuteQTransposeProxyModelCall37>(taken[37]);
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
    if (taken[38]) {
      int cuteHandled = 0;
      CuteQTransposeProxyModelCall38 cuteCall = reinterpret_cast<CuteQTransposeProxyModelCall38>(taken[38]);
      const QHash<int, QByteArray> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractProxyModel::roleNames();
  }
#endif  // QT_CONFIG(proxymodel)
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
      CuteQTransposeProxyModelCall39 cuteCall = reinterpret_cast<CuteQTransposeProxyModelCall39>(taken[39]);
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
      CuteQTransposeProxyModelCall40 cuteCall = reinterpret_cast<CuteQTransposeProxyModelCall40>(taken[40]);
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
      CuteQTransposeProxyModelCall41 cuteCall = reinterpret_cast<CuteQTransposeProxyModelCall41>(taken[41]);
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
      CuteQTransposeProxyModelCall42 cuteCall = reinterpret_cast<CuteQTransposeProxyModelCall42>(taken[42]);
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
      CuteQTransposeProxyModelCall43 cuteCall = reinterpret_cast<CuteQTransposeProxyModelCall43>(taken[43]);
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
      CuteQTransposeProxyModelCall44 cuteCall = reinterpret_cast<CuteQTransposeProxyModelCall44>(taken[44]);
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
      CuteQTransposeProxyModelCall45 cuteCall = reinterpret_cast<CuteQTransposeProxyModelCall45>(taken[45]);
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
      CuteQTransposeProxyModelCall46 cuteCall = reinterpret_cast<CuteQTransposeProxyModelCall46>(taken[46]);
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
      CuteQTransposeProxyModelCall47 cuteCall = reinterpret_cast<CuteQTransposeProxyModelCall47>(taken[47]);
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
      CuteQTransposeProxyModelCall48 cuteCall = reinterpret_cast<CuteQTransposeProxyModelCall48>(taken[48]);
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
    return QTransposeProxyModel::metaObject();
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
    return QTransposeProxyModel::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QTransposeProxyModel::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK20QTransposeProxyModel10metaObjectEv(
    const QTransposeProxyModel *self) {
  return self->metaObject();
}

//  void *QTransposeProxyModel::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN20QTransposeProxyModel11qt_metacastEPKc(
    QTransposeProxyModel *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QTransposeProxyModel::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN20QTransposeProxyModel11qt_metacallEN11QMetaObject4CallEiPPv(
    QTransposeProxyModel *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QTransposeProxyModel::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN20QTransposeProxyModel2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QTransposeProxyModel::tr(s, c, n));
}

//  QTransposeProxyModel::QTransposeProxyModel(QObject *parent)
extern "C" Q_DECL_EXPORT
QTransposeProxyModel *ritual_ZN20QTransposeProxyModelC1EP7QObject(
    QObject *parent) {
  return new CuteQTransposeProxyModel(parent);
}

//  By hand on 2026-12-24 (the ledger's P288): an object of a class of
//  Python made in memory QML reserved for it, for a class of Python that
//  is a type of QML. It is to QML what Qt's own 'QQmlPrivate::
//  QQmlElement' is: as it goes, QML lets go of it first, by the function
//  'end' a ritual of QtQml hands over, and its memory is given back
//  without its size, as QML keeps more behind it.
class CutePlacedQTransposeProxyModel final : public CuteQTransposeProxyModel {
public:
  typedef void (*CuteEnd)(QObject *);
  explicit CutePlacedQTransposeProxyModel(CuteEnd end)
      : CuteQTransposeProxyModel(static_cast<QObject *>(nullptr)),
        cuteEnd(end) {}
  ~CutePlacedQTransposeProxyModel() override { cuteEnd(this); }
  static void operator delete(void *memory) { ::operator delete(memory); }
  static void operator delete(void *, void *) {}

private:
  CuteEnd cuteEnd;
};

//  How many bytes such an object takes. Where its QQmlParserStatus
//  begins is written to 'status': -1, as it has none.
extern "C" Q_DECL_EXPORT
int ritual_cute_placed_size_QTransposeProxyModel(int *status) {
  *status = -1;
  return static_cast<int>(sizeof(CutePlacedQTransposeProxyModel));
}

//  Makes one at 'memory' and gives its address.
extern "C" Q_DECL_EXPORT
QTransposeProxyModel *ritual_cute_place_QTransposeProxyModel(
    void *memory,
    void *end) {
  return new (memory) CutePlacedQTransposeProxyModel(
      reinterpret_cast<CutePlacedQTransposeProxyModel::CuteEnd>(end));
}

//  QTransposeProxyModel::~QTransposeProxyModel()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QTransposeProxyModelD1Ev(QTransposeProxyModel *self) {
  delete self;
}

//  void QTransposeProxyModel::setSourceModel(QAbstractItemModel
//      *newSourceModel)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QTransposeProxyModel14setSourceModelEP18QAbstractItemModel(
    QTransposeProxyModel *self,
    QAbstractItemModel *newSourceModel) {
  self->setSourceModel(newSourceModel);
  //  One Python made tells by itself.
  if (!dynamic_cast<CuteQTransposeProxyModel *>(self))
    cuteTellAsSourceGoes(self, newSourceModel);
}

//  int QTransposeProxyModel::rowCount(const QModelIndex &parent) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK20QTransposeProxyModel8rowCountERK11QModelIndex(
    const QTransposeProxyModel *self,
    const QModelIndex *parent) {
  return self->rowCount(*parent);
}

//  int QTransposeProxyModel::columnCount(const QModelIndex &parent) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK20QTransposeProxyModel11columnCountERK11QModelIndex(
    const QTransposeProxyModel *self,
    const QModelIndex *parent) {
  return self->columnCount(*parent);
}

//  QVariant QTransposeProxyModel::headerData(int section, Qt::Orientation
//      orientation, int role) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK20QTransposeProxyModel10headerDataEiN2Qt11OrientationEi(
    const QTransposeProxyModel *self,
    int section,
    Qt::Orientation orientation,
    int role) {
  return new QVariant(self->headerData(section, orientation, role));
}

//  bool QTransposeProxyModel::setHeaderData(int section, Qt::Orientation
//      orientation, const QVariant &value, int role)
extern "C" Q_DECL_EXPORT
bool ritual_ZN20QTransposeProxyModel13setHeaderDataEiN2Qt11OrientationERK8QVarianti(
    QTransposeProxyModel *self,
    int section,
    Qt::Orientation orientation,
    const QVariant *value,
    int role) {
  return self->setHeaderData(section, orientation, *value, role);
}

//  bool QTransposeProxyModel::setItemData(const QModelIndex &index, const
//      QMap<int, QVariant> &roles)
extern "C" Q_DECL_EXPORT
bool ritual_ZN20QTransposeProxyModel11setItemDataERK11QModelIndexRK4QMapIi8QVariantE(
    QTransposeProxyModel *self,
    const QModelIndex *index,
    const QMap<int, QVariant> *roles) {
  return self->setItemData(*index, *roles);
}

//  QSize QTransposeProxyModel::span(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK20QTransposeProxyModel4spanERK11QModelIndex(
    const QTransposeProxyModel *self,
    const QModelIndex *index) {
  return new QSize(self->span(*index));
}

//  QMap<int, QVariant> QTransposeProxyModel::itemData(const QModelIndex
//      &index) const
extern "C" Q_DECL_EXPORT
QMap<int, QVariant> *ritual_ZNK20QTransposeProxyModel8itemDataERK11QModelIndex(
    const QTransposeProxyModel *self,
    const QModelIndex *index) {
  return new QMap<int, QVariant>(self->itemData(*index));
}

//  QModelIndex QTransposeProxyModel::mapFromSource(const QModelIndex
//      &sourceIndex) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZNK20QTransposeProxyModel13mapFromSourceERK11QModelIndex(
    const QTransposeProxyModel *self,
    const QModelIndex *sourceIndex) {
  return new QModelIndex(self->mapFromSource(*sourceIndex));
}

//  QModelIndex QTransposeProxyModel::mapToSource(const QModelIndex
//      &proxyIndex) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZNK20QTransposeProxyModel11mapToSourceERK11QModelIndex(
    const QTransposeProxyModel *self,
    const QModelIndex *proxyIndex) {
  return new QModelIndex(self->mapToSource(*proxyIndex));
}

//  QModelIndex QTransposeProxyModel::parent(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZNK20QTransposeProxyModel6parentERK11QModelIndex(
    const QTransposeProxyModel *self,
    const QModelIndex *index) {
  return new QModelIndex(self->parent(*index));
}

//  QModelIndex QTransposeProxyModel::index(int row, int column, const
//      QModelIndex &parent) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZNK20QTransposeProxyModel5indexEiiRK11QModelIndex(
    const QTransposeProxyModel *self,
    int row,
    int column,
    const QModelIndex *parent) {
  return new QModelIndex(self->index(row, column, *parent));
}

//  bool QTransposeProxyModel::insertRows(int row, int count, const
//      QModelIndex &parent)
extern "C" Q_DECL_EXPORT
bool ritual_ZN20QTransposeProxyModel10insertRowsEiiRK11QModelIndex(
    QTransposeProxyModel *self,
    int row,
    int count,
    const QModelIndex *parent) {
  return self->insertRows(row, count, *parent);
}

//  bool QTransposeProxyModel::removeRows(int row, int count, const
//      QModelIndex &parent)
extern "C" Q_DECL_EXPORT
bool ritual_ZN20QTransposeProxyModel10removeRowsEiiRK11QModelIndex(
    QTransposeProxyModel *self,
    int row,
    int count,
    const QModelIndex *parent) {
  return self->removeRows(row, count, *parent);
}

//  bool QTransposeProxyModel::moveRows(const QModelIndex &sourceParent, int
//      sourceRow, int count, const QModelIndex &destinationParent, int
//      destinationChild)
extern "C" Q_DECL_EXPORT
bool ritual_ZN20QTransposeProxyModel8moveRowsERK11QModelIndexiiS2_i(
    QTransposeProxyModel *self,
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

//  bool QTransposeProxyModel::insertColumns(int column, int count, const
//      QModelIndex &parent)
extern "C" Q_DECL_EXPORT
bool ritual_ZN20QTransposeProxyModel13insertColumnsEiiRK11QModelIndex(
    QTransposeProxyModel *self,
    int column,
    int count,
    const QModelIndex *parent) {
  return self->insertColumns(column, count, *parent);
}

//  bool QTransposeProxyModel::removeColumns(int column, int count, const
//      QModelIndex &parent)
extern "C" Q_DECL_EXPORT
bool ritual_ZN20QTransposeProxyModel13removeColumnsEiiRK11QModelIndex(
    QTransposeProxyModel *self,
    int column,
    int count,
    const QModelIndex *parent) {
  return self->removeColumns(column, count, *parent);
}

//  bool QTransposeProxyModel::moveColumns(const QModelIndex &sourceParent,
//      int sourceColumn, int count, const QModelIndex &destinationParent,
//      int destinationChild)
extern "C" Q_DECL_EXPORT
bool ritual_ZN20QTransposeProxyModel11moveColumnsERK11QModelIndexiiS2_i(
    QTransposeProxyModel *self,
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

//  void QTransposeProxyModel::sort(int column, Qt::SortOrder order)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QTransposeProxyModel4sortEiN2Qt9SortOrderE(
    QTransposeProxyModel *self,
    int column,
    Qt::SortOrder order) {
  self->sort(column, order);
}

//  a Python function taken by a CuteQTransposeProxyModel, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QTransposeProxyModel(
    QTransposeProxyModel *self,
    const char *key,
    void *call) {
  return static_cast<CuteQTransposeProxyModel *>(self)->take(key, call);
}

//  the method list moc wrote for QTransposeProxyModel, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QTransposeProxyModel() {
  return &QTransposeProxyModel::staticMetaObject;
}

//  void QTransposeProxyModel::setSourceModel(QAbstractItemModel
//      *newSourceModel)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20QTransposeProxyModel14setSourceModelEP18QAbstractItemModel(
    QTransposeProxyModel *self,
    QAbstractItemModel *newSourceModel) {
  self->QTransposeProxyModel::setSourceModel(newSourceModel);
  cuteTellAsSourceGoes(self, newSourceModel);
}

//  int QTransposeProxyModel::rowCount(const QModelIndex &parent) const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK20QTransposeProxyModel8rowCountERK11QModelIndex(
    const QTransposeProxyModel *self,
    const QModelIndex *parent) {
  return self->QTransposeProxyModel::rowCount(*parent);
}

//  int QTransposeProxyModel::columnCount(const QModelIndex &parent) const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK20QTransposeProxyModel11columnCountERK11QModelIndex(
    const QTransposeProxyModel *self,
    const QModelIndex *parent) {
  return self->QTransposeProxyModel::columnCount(*parent);
}

//  QVariant QTransposeProxyModel::headerData(int section, Qt::Orientation
//      orientation, int role) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZNK20QTransposeProxyModel10headerDataEiN2Qt11OrientationEi(
    const QTransposeProxyModel *self,
    int section,
    Qt::Orientation orientation,
    int role) {
  return new QVariant(
      self->QTransposeProxyModel::headerData(
          section,
          orientation,
          role));
}

//  bool QTransposeProxyModel::setHeaderData(int section, Qt::Orientation
//      orientation, const QVariant &value, int role)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN20QTransposeProxyModel13setHeaderDataEiN2Qt11OrientationERK8QVarianti(
    QTransposeProxyModel *self,
    int section,
    Qt::Orientation orientation,
    const QVariant *value,
    int role) {
  return self->QTransposeProxyModel::setHeaderData(
      section,
      orientation,
      *value,
      role);
}

//  bool QTransposeProxyModel::setItemData(const QModelIndex &index, const
//      QMap<int, QVariant> &roles)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN20QTransposeProxyModel11setItemDataERK11QModelIndexRK4QMapIi8QVariantE(
    QTransposeProxyModel *self,
    const QModelIndex *index,
    const QMap<int, QVariant> *roles) {
  return self->QTransposeProxyModel::setItemData(*index, *roles);
}

//  QSize QTransposeProxyModel::span(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
QSize *ritual_own_ZNK20QTransposeProxyModel4spanERK11QModelIndex(
    const QTransposeProxyModel *self,
    const QModelIndex *index) {
  return new QSize(self->QTransposeProxyModel::span(*index));
}

//  QMap<int, QVariant> QTransposeProxyModel::itemData(const QModelIndex
//      &index) const
extern "C" Q_DECL_EXPORT
QMap<int, QVariant> *ritual_own_ZNK20QTransposeProxyModel8itemDataERK11QModelIndex(
    const QTransposeProxyModel *self,
    const QModelIndex *index) {
  return new QMap<int, QVariant>(
      self->QTransposeProxyModel::itemData(
          *index));
}

//  QModelIndex QTransposeProxyModel::mapFromSource(const QModelIndex
//      &sourceIndex) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_own_ZNK20QTransposeProxyModel13mapFromSourceERK11QModelIndex(
    const QTransposeProxyModel *self,
    const QModelIndex *sourceIndex) {
  return new QModelIndex(
      self->QTransposeProxyModel::mapFromSource(
          *sourceIndex));
}

//  QModelIndex QTransposeProxyModel::mapToSource(const QModelIndex
//      &proxyIndex) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_own_ZNK20QTransposeProxyModel11mapToSourceERK11QModelIndex(
    const QTransposeProxyModel *self,
    const QModelIndex *proxyIndex) {
  return new QModelIndex(
      self->QTransposeProxyModel::mapToSource(
          *proxyIndex));
}

//  QModelIndex QTransposeProxyModel::parent(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_own_ZNK20QTransposeProxyModel6parentERK11QModelIndex(
    const QTransposeProxyModel *self,
    const QModelIndex *index) {
  return new QModelIndex(self->QTransposeProxyModel::parent(*index));
}

//  QModelIndex QTransposeProxyModel::index(int row, int column, const
//      QModelIndex &parent) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_own_ZNK20QTransposeProxyModel5indexEiiRK11QModelIndex(
    const QTransposeProxyModel *self,
    int row,
    int column,
    const QModelIndex *parent) {
  return new QModelIndex(
      self->QTransposeProxyModel::index(
          row,
          column,
          *parent));
}

//  bool QTransposeProxyModel::insertRows(int row, int count, const
//      QModelIndex &parent)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN20QTransposeProxyModel10insertRowsEiiRK11QModelIndex(
    QTransposeProxyModel *self,
    int row,
    int count,
    const QModelIndex *parent) {
  return self->QTransposeProxyModel::insertRows(row, count, *parent);
}

//  bool QTransposeProxyModel::removeRows(int row, int count, const
//      QModelIndex &parent)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN20QTransposeProxyModel10removeRowsEiiRK11QModelIndex(
    QTransposeProxyModel *self,
    int row,
    int count,
    const QModelIndex *parent) {
  return self->QTransposeProxyModel::removeRows(row, count, *parent);
}

//  bool QTransposeProxyModel::moveRows(const QModelIndex &sourceParent, int
//      sourceRow, int count, const QModelIndex &destinationParent, int
//      destinationChild)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN20QTransposeProxyModel8moveRowsERK11QModelIndexiiS2_i(
    QTransposeProxyModel *self,
    const QModelIndex *sourceParent,
    int sourceRow,
    int count,
    const QModelIndex *destinationParent,
    int destinationChild) {
  return self->QTransposeProxyModel::moveRows(
      *sourceParent,
      sourceRow,
      count,
      *destinationParent,
      destinationChild);
}

//  bool QTransposeProxyModel::insertColumns(int column, int count, const
//      QModelIndex &parent)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN20QTransposeProxyModel13insertColumnsEiiRK11QModelIndex(
    QTransposeProxyModel *self,
    int column,
    int count,
    const QModelIndex *parent) {
  return self->QTransposeProxyModel::insertColumns(column, count, *parent);
}

//  bool QTransposeProxyModel::removeColumns(int column, int count, const
//      QModelIndex &parent)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN20QTransposeProxyModel13removeColumnsEiiRK11QModelIndex(
    QTransposeProxyModel *self,
    int column,
    int count,
    const QModelIndex *parent) {
  return self->QTransposeProxyModel::removeColumns(column, count, *parent);
}

//  bool QTransposeProxyModel::moveColumns(const QModelIndex &sourceParent,
//      int sourceColumn, int count, const QModelIndex &destinationParent,
//      int destinationChild)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN20QTransposeProxyModel11moveColumnsERK11QModelIndexiiS2_i(
    QTransposeProxyModel *self,
    const QModelIndex *sourceParent,
    int sourceColumn,
    int count,
    const QModelIndex *destinationParent,
    int destinationChild) {
  return self->QTransposeProxyModel::moveColumns(
      *sourceParent,
      sourceColumn,
      count,
      *destinationParent,
      destinationChild);
}

//  void QTransposeProxyModel::sort(int column, Qt::SortOrder order)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20QTransposeProxyModel4sortEiN2Qt9SortOrderE(
    QTransposeProxyModel *self,
    int column,
    Qt::SortOrder order) {
  self->QTransposeProxyModel::sort(column, order);
}

#endif  // QT_CONFIG(transposeproxymodel)
#endif  // QT_CONFIG(proxymodel) && QT_CONFIG(transposeproxymodel)
