//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qstandarditemmodel.h, Qt 6.12.0. Changes made here are lost, save
//  'CuteQStandardItemModel', 'CutePlacedQStandardItemModel',
//  'ritual_cute_placed_size_QStandardItemModel',
//  'ritual_cute_place_QStandardItemModel', written by hand on 2026-12-24,
//  and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <new>
#include <QtCore/qglobal.h>
#include <QtGui/qtguiglobal.h>
#if QT_CONFIG(standarditemmodel)
#if QT_CONFIG(standarditemmodel)
#include <QtGui/qstandarditemmodel.h>
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qabstractitemmodel.h>
#include <QtCore/qvariant.h>
#include <QtCore/qsize.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>
#include <cstring>
#include <QtCore/QBindable>
#include <QtCore/qdatastream.h>
#include <QtCore/qmimedata.h>
#include <QtCore/qset.h>
#include <memory>
#include <typeinfo>

//  By hand on 2026-12-23 (the ledger's P227): 'QStandardItemModel::mimeData',
//  the data of a copy or a drag, once more. Qt's own reads through null
//  where a cell among the children of an item asked for is empty: its loop
//  that writes them does not look, where the one before it does.
#if QT_CONFIG(standarditemmodel)

//  Whether a cell among the children of the items at some places, or among
//  the children of those, is empty. False where one is of no item: Qt looks
//  at that itself.
static bool cuteHasEmptyCell(
    const QStandardItemModel *model, const QModelIndexList &indexes) {
  QList<const QStandardItem *> waiting;
  QSet<const QStandardItem *> seen;
  for (const QModelIndex &index : indexes) {
    const QStandardItem *item = model->itemFromIndex(index);
    if (!item)
      return false;
    waiting.append(item);
  }
  while (!waiting.isEmpty()) {
    const QStandardItem *item = waiting.takeLast();
    if (seen.contains(item))
      continue;
    seen.insert(item);
    for (int row = 0; row < item->rowCount(); ++row)
      for (int column = 0; column < item->columnCount(); ++column) {
        const QStandardItem *child = item->child(row, column);
        if (!child)
          return true;
        waiting.append(child);
      }
  }
  return false;
}

//  What 'mimeData' gives. Where no cell is empty Qt's own runs. Else the
//  same is written here: each item asked for that is in no other of them,
//  with its place, and after each item how many columns and children it has,
//  and the children from the last to the first. What reads it knows the
//  place of a child by the count alone, so an empty cell is written as an
//  item that holds nothing.
static QMimeData *cuteMimeData(
    const QStandardItemModel *model, const QModelIndexList &indexes) {
  if (!cuteHasEmptyCell(model, indexes))
    return model->QStandardItemModel::mimeData(indexes);
  std::unique_ptr<QMimeData> data(
      model->QAbstractItemModel::mimeData(indexes));
  const QString format =
      QStringLiteral("application/x-qstandarditemmodeldatalist");
  if (!data || !model->mimeTypes().contains(format))
    return data.release();
  QSet<const QStandardItem *> chosen;
  for (const QModelIndex &index : indexes)
    chosen.insert(model->itemFromIndex(index));
  QByteArray encoded;
  QDataStream stream(&encoded, QIODevice::WriteOnly);
  const QStandardItem nothing;
  QSet<const QStandardItem *> written;
  for (const QModelIndex &index : indexes) {
    const QStandardItem *top = model->itemFromIndex(index);
    bool inside = written.contains(top);
    written.insert(top);
    for (const QStandardItem *above = top->parent(); above && !inside;
         above = above->parent())
      inside = chosen.contains(above);
    if (inside)
      continue;
    stream << top->row() << top->column();
    QList<const QStandardItem *> waiting{top};
    while (!waiting.isEmpty()) {
      const QStandardItem *item = waiting.takeLast();
      if (!item)
        item = &nothing;
      const int rows = item->rowCount(), columns = item->columnCount();
      stream << *item << columns << rows * columns;
      for (int row = 0; row < rows; ++row)
        for (int column = 0; column < columns; ++column)
          waiting.append(item->child(row, column));
    }
  }
  data->setData(format, encoded);
  return data.release();
}
#endif  // QT_CONFIG(standarditemmodel)

//  A QStandardItemModel that Python can take functions over in. Every QStandardItemModel
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(standarditemmodel)
typedef const QHash<int, QByteArray> * (*CuteQStandardItemModelCall0)(const void *, int *);
#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(standarditemmodel)
typedef const QModelIndex * (*CuteQStandardItemModelCall1)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(standarditemmodel)
typedef const QModelIndex * (*CuteQStandardItemModelCall2)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(standarditemmodel)
typedef int (*CuteQStandardItemModelCall3)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(standarditemmodel)
typedef int (*CuteQStandardItemModelCall4)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(standarditemmodel)
typedef bool (*CuteQStandardItemModelCall5)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(standarditemmodel)
typedef const QVariant * (*CuteQStandardItemModelCall6)(const void *, const QModelIndex *, int, int *);
#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(standarditemmodel)
typedef void (*CuteQStandardItemModelCall7)(const void *, const QModelIndex *, const QModelRoleDataSpan *, int *);
#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(standarditemmodel)
typedef bool (*CuteQStandardItemModelCall8)(const void *, const QModelIndex *, const QVariant *, int, int *);
#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(standarditemmodel)
typedef bool (*CuteQStandardItemModelCall9)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(standarditemmodel)
typedef const QVariant * (*CuteQStandardItemModelCall10)(const void *, int, int, int, int *);
#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(standarditemmodel)
typedef bool (*CuteQStandardItemModelCall11)(const void *, int, int, const QVariant *, int, int *);
#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(standarditemmodel)
typedef bool (*CuteQStandardItemModelCall12)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(standarditemmodel)
typedef bool (*CuteQStandardItemModelCall13)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(standarditemmodel)
typedef bool (*CuteQStandardItemModelCall14)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(standarditemmodel)
typedef bool (*CuteQStandardItemModelCall15)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(standarditemmodel)
typedef int (*CuteQStandardItemModelCall16)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(standarditemmodel)
typedef int (*CuteQStandardItemModelCall17)(const void *, int *);
#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(standarditemmodel)
typedef const QMap<int, QVariant> * (*CuteQStandardItemModelCall18)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(standarditemmodel)
typedef bool (*CuteQStandardItemModelCall19)(const void *, const QModelIndex *, const QMap<int, QVariant> *, int *);
#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(standarditemmodel)
typedef void (*CuteQStandardItemModelCall20)(const void *, int, int, int *);
#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(standarditemmodel)
typedef const QList<QString> * (*CuteQStandardItemModelCall21)(const void *, int *);
#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(standarditemmodel)
typedef void * (*CuteQStandardItemModelCall22)(const void *, const QList<QModelIndex> *, int *);
#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(standarditemmodel)
typedef bool (*CuteQStandardItemModelCall23)(const void *, const QMimeData *, int, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QModelIndex * (*CuteQStandardItemModelCall24)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQStandardItemModelCall25)(const void *, const QMimeData *, int, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef int (*CuteQStandardItemModelCall26)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQStandardItemModelCall27)(const void *, const QModelIndex *, int, int, const QModelIndex *, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQStandardItemModelCall28)(const void *, const QModelIndex *, int, int, const QModelIndex *, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQStandardItemModelCall29)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQStandardItemModelCall30)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QModelIndex * (*CuteQStandardItemModelCall31)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QList<QModelIndex> * (*CuteQStandardItemModelCall32)(const void *, const QModelIndex *, int, const QVariant *, int, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QSize * (*CuteQStandardItemModelCall33)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQStandardItemModelCall34)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQStandardItemModelCall35)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQStandardItemModelCall36)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQStandardItemModelCall37)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQStandardItemModelCall38)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQStandardItemModelCall39)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQStandardItemModelCall40)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQStandardItemModelCall41)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQStandardItemModelCall42)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQStandardItemModelCall43)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQStandardItemModel : public QStandardItemModel {
public:
  using QStandardItemModel::QStandardItemModel;
  void *taken[44] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(standarditemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel9roleNamesEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(standarditemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel5indexEiiRK11QModelIndex")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(standarditemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel6parentERK11QModelIndex")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(standarditemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel8rowCountERK11QModelIndex")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(standarditemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel11columnCountERK11QModelIndex")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(standarditemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel11hasChildrenERK11QModelIndex")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(standarditemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel4dataERK11QModelIndexi")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(standarditemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel9multiDataERK11QModelIndex18QModelRoleDataSpan")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(standarditemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel7setDataERK11QModelIndexRK8QVarianti")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(standarditemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel13clearItemDataERK11QModelIndex")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(standarditemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel10headerDataEiN2Qt11OrientationEi")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(standarditemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel13setHeaderDataEiN2Qt11OrientationERK8QVarianti")) {
      taken[11] = call;
      return true;
    }
#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(standarditemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel10insertRowsEiiRK11QModelIndex")) {
      taken[12] = call;
      return true;
    }
#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(standarditemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel13insertColumnsEiiRK11QModelIndex")) {
      taken[13] = call;
      return true;
    }
#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(standarditemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel10removeRowsEiiRK11QModelIndex")) {
      taken[14] = call;
      return true;
    }
#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(standarditemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel13removeColumnsEiiRK11QModelIndex")) {
      taken[15] = call;
      return true;
    }
#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(standarditemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel5flagsERK11QModelIndex")) {
      taken[16] = call;
      return true;
    }
#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(standarditemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel20supportedDropActionsEv")) {
      taken[17] = call;
      return true;
    }
#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(standarditemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel8itemDataERK11QModelIndex")) {
      taken[18] = call;
      return true;
    }
#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(standarditemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel11setItemDataERK11QModelIndexRK4QMapIi8QVariantE")) {
      taken[19] = call;
      return true;
    }
#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(standarditemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel4sortEiN2Qt9SortOrderE")) {
      taken[20] = call;
      return true;
    }
#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(standarditemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel9mimeTypesEv")) {
      taken[21] = call;
      return true;
    }
#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(standarditemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel8mimeDataERK5QListI11QModelIndexE")) {
      taken[22] = call;
      return true;
    }
#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(standarditemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel12dropMimeDataEPK9QMimeDataN2Qt10DropActionEiiRK11QModelIndex")) {
      taken[23] = call;
      return true;
    }
#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel7siblingEiiRK11QModelIndex")) {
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
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel20supportedDragActionsEv")) {
      taken[26] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel8moveRowsERK11QModelIndexiiS2_i")) {
      taken[27] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel11moveColumnsERK11QModelIndexiiS2_i")) {
      taken[28] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel9fetchMoreERK11QModelIndex")) {
      taken[29] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel12canFetchMoreERK11QModelIndex")) {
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
#if QT_CONFIG(standarditemmodel)
  //  QHash<int, QByteArray> QStandardItemModel::roleNames() const
  QHash<int, QByteArray> roleNames() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQStandardItemModelCall0 cuteCall = reinterpret_cast<CuteQStandardItemModelCall0>(taken[0]);
      const QHash<int, QByteArray> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QStandardItemModel::roleNames();
  }
#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(standarditemmodel)
  //  QModelIndex QStandardItemModel::index(int row, int column, const
  //      QModelIndex &parent) const
  QModelIndex index(
      int row,
      int column,
      const QModelIndex &parent) const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQStandardItemModelCall1 cuteCall = reinterpret_cast<CuteQStandardItemModelCall1>(taken[1]);
      const QModelIndex * cuteGiven = cuteCall(this, row, column, &parent, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QStandardItemModel::index(row, column, parent);
  }
#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(standarditemmodel)
  //  QModelIndex QStandardItemModel::parent(const QModelIndex &child)
  //      const
  QModelIndex parent(const QModelIndex &child) const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQStandardItemModelCall2 cuteCall = reinterpret_cast<CuteQStandardItemModelCall2>(taken[2]);
      const QModelIndex * cuteGiven = cuteCall(this, &child, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QStandardItemModel::parent(child);
  }
#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(standarditemmodel)
  //  int QStandardItemModel::rowCount(const QModelIndex &parent) const
  int rowCount(const QModelIndex &parent) const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQStandardItemModelCall3 cuteCall = reinterpret_cast<CuteQStandardItemModelCall3>(taken[3]);
      int cuteGiven = cuteCall(this, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QStandardItemModel::rowCount(parent);
  }
#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(standarditemmodel)
  //  int QStandardItemModel::columnCount(const QModelIndex &parent) const
  int columnCount(const QModelIndex &parent) const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQStandardItemModelCall4 cuteCall = reinterpret_cast<CuteQStandardItemModelCall4>(taken[4]);
      int cuteGiven = cuteCall(this, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QStandardItemModel::columnCount(parent);
  }
#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(standarditemmodel)
  //  bool QStandardItemModel::hasChildren(const QModelIndex &parent) const
  bool hasChildren(const QModelIndex &parent) const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQStandardItemModelCall5 cuteCall = reinterpret_cast<CuteQStandardItemModelCall5>(taken[5]);
      bool cuteGiven = cuteCall(this, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QStandardItemModel::hasChildren(parent);
  }
#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(standarditemmodel)
  //  QVariant QStandardItemModel::data(const QModelIndex &index, int role)
  //      const
  QVariant data(const QModelIndex &index, int role) const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQStandardItemModelCall6 cuteCall = reinterpret_cast<CuteQStandardItemModelCall6>(taken[6]);
      const QVariant * cuteGiven = cuteCall(this, &index, role, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QStandardItemModel::data(index, role);
  }
#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(standarditemmodel)
  //  void QStandardItemModel::multiData(const QModelIndex &index,
  //      QModelRoleDataSpan roleDataSpan) const
  void multiData(
      const QModelIndex &index,
      QModelRoleDataSpan roleDataSpan) const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQStandardItemModelCall7 cuteCall = reinterpret_cast<CuteQStandardItemModelCall7>(taken[7]);
      cuteCall(this, &index, &roleDataSpan, &cuteHandled);
      if (cuteHandled) return;
    }
    QStandardItemModel::multiData(index, roleDataSpan);
  }
#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(standarditemmodel)
  //  bool QStandardItemModel::setData(const QModelIndex &index, const
  //      QVariant &value, int role)
  bool setData(
      const QModelIndex &index,
      const QVariant &value,
      int role) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQStandardItemModelCall8 cuteCall = reinterpret_cast<CuteQStandardItemModelCall8>(taken[8]);
      bool cuteGiven = cuteCall(this, &index, &value, role, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QStandardItemModel::setData(index, value, role);
  }
#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(standarditemmodel)
  //  bool QStandardItemModel::clearItemData(const QModelIndex &index)
  bool clearItemData(const QModelIndex &index) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQStandardItemModelCall9 cuteCall = reinterpret_cast<CuteQStandardItemModelCall9>(taken[9]);
      bool cuteGiven = cuteCall(this, &index, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QStandardItemModel::clearItemData(index);
  }
#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(standarditemmodel)
  //  QVariant QStandardItemModel::headerData(int section, Qt::Orientation
  //      orientation, int role) const
  QVariant headerData(
      int section,
      Qt::Orientation orientation,
      int role) const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQStandardItemModelCall10 cuteCall = reinterpret_cast<CuteQStandardItemModelCall10>(taken[10]);
      const QVariant * cuteGiven = cuteCall(this, section, static_cast<int>(orientation), role, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QStandardItemModel::headerData(section, orientation, role);
  }
#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(standarditemmodel)
  //  bool QStandardItemModel::setHeaderData(int section, Qt::Orientation
  //      orientation, const QVariant &value, int role)
  bool setHeaderData(
      int section,
      Qt::Orientation orientation,
      const QVariant &value,
      int role) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQStandardItemModelCall11 cuteCall = reinterpret_cast<CuteQStandardItemModelCall11>(taken[11]);
      bool cuteGiven = cuteCall(this, section, static_cast<int>(orientation), &value, role, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QStandardItemModel::setHeaderData(section, orientation, value, role);
  }
#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(standarditemmodel)
  //  bool QStandardItemModel::insertRows(int row, int count, const
  //      QModelIndex &parent)
  bool insertRows(int row, int count, const QModelIndex &parent) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQStandardItemModelCall12 cuteCall = reinterpret_cast<CuteQStandardItemModelCall12>(taken[12]);
      bool cuteGiven = cuteCall(this, row, count, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QStandardItemModel::insertRows(row, count, parent);
  }
#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(standarditemmodel)
  //  bool QStandardItemModel::insertColumns(int column, int count, const
  //      QModelIndex &parent)
  bool insertColumns(
      int column,
      int count,
      const QModelIndex &parent) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQStandardItemModelCall13 cuteCall = reinterpret_cast<CuteQStandardItemModelCall13>(taken[13]);
      bool cuteGiven = cuteCall(this, column, count, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QStandardItemModel::insertColumns(column, count, parent);
  }
#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(standarditemmodel)
  //  bool QStandardItemModel::removeRows(int row, int count, const
  //      QModelIndex &parent)
  bool removeRows(int row, int count, const QModelIndex &parent) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQStandardItemModelCall14 cuteCall = reinterpret_cast<CuteQStandardItemModelCall14>(taken[14]);
      bool cuteGiven = cuteCall(this, row, count, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QStandardItemModel::removeRows(row, count, parent);
  }
#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(standarditemmodel)
  //  bool QStandardItemModel::removeColumns(int column, int count, const
  //      QModelIndex &parent)
  bool removeColumns(
      int column,
      int count,
      const QModelIndex &parent) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQStandardItemModelCall15 cuteCall = reinterpret_cast<CuteQStandardItemModelCall15>(taken[15]);
      bool cuteGiven = cuteCall(this, column, count, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QStandardItemModel::removeColumns(column, count, parent);
  }
#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(standarditemmodel)
  //  Qt::ItemFlags QStandardItemModel::flags(const QModelIndex &index)
  //      const
  Qt::ItemFlags flags(const QModelIndex &index) const override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQStandardItemModelCall16 cuteCall = reinterpret_cast<CuteQStandardItemModelCall16>(taken[16]);
      int cuteGiven = cuteCall(this, &index, &cuteHandled);
      if (cuteHandled) return QFlags<Qt::ItemFlag>::fromInt(cuteGiven);
    }
    return QStandardItemModel::flags(index);
  }
#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(standarditemmodel)
  //  Qt::DropActions QStandardItemModel::supportedDropActions() const
  Qt::DropActions supportedDropActions() const override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQStandardItemModelCall17 cuteCall = reinterpret_cast<CuteQStandardItemModelCall17>(taken[17]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return QFlags<Qt::DropAction>::fromInt(cuteGiven);
    }
    return QStandardItemModel::supportedDropActions();
  }
#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(standarditemmodel)
  //  QMap<int, QVariant> QStandardItemModel::itemData(const QModelIndex
  //      &index) const
  QMap<int, QVariant> itemData(const QModelIndex &index) const override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQStandardItemModelCall18 cuteCall = reinterpret_cast<CuteQStandardItemModelCall18>(taken[18]);
      const QMap<int, QVariant> * cuteGiven = cuteCall(this, &index, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QStandardItemModel::itemData(index);
  }
#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(standarditemmodel)
  //  bool QStandardItemModel::setItemData(const QModelIndex &index, const
  //      QMap<int, QVariant> &roles)
  bool setItemData(
      const QModelIndex &index,
      const QMap<int, QVariant> &roles) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQStandardItemModelCall19 cuteCall = reinterpret_cast<CuteQStandardItemModelCall19>(taken[19]);
      bool cuteGiven = cuteCall(this, &index, &roles, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QStandardItemModel::setItemData(index, roles);
  }
#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(standarditemmodel)
  //  void QStandardItemModel::sort(int column, Qt::SortOrder order)
  void sort(int column, Qt::SortOrder order) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQStandardItemModelCall20 cuteCall = reinterpret_cast<CuteQStandardItemModelCall20>(taken[20]);
      cuteCall(this, column, static_cast<int>(order), &cuteHandled);
      if (cuteHandled) return;
    }
    QStandardItemModel::sort(column, order);
  }
#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(standarditemmodel)
  //  QStringList QStandardItemModel::mimeTypes() const
  QStringList mimeTypes() const override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQStandardItemModelCall21 cuteCall = reinterpret_cast<CuteQStandardItemModelCall21>(taken[21]);
      const QList<QString> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QStandardItemModel::mimeTypes();
  }
#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(standarditemmodel)
  //  QMimeData *QStandardItemModel::mimeData(const QModelIndexList
  //      &indexes) const
  QMimeData *mimeData(const QModelIndexList &indexes) const override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQStandardItemModelCall22 cuteCall = reinterpret_cast<CuteQStandardItemModelCall22>(taken[22]);
      void * cuteGiven = cuteCall(this, &indexes, &cuteHandled);
      if (cuteHandled) return static_cast<QMimeData *>(cuteGiven);
    }
    //  By hand on 2026-12-23 (the ledger's P227); see 'cuteMimeData'.
    return cuteMimeData(this, indexes);
  }
#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(standarditemmodel)
  //  bool QStandardItemModel::dropMimeData(const QMimeData *data,
  //      Qt::DropAction action, int row, int column, const QModelIndex
  //      &parent)
  bool dropMimeData(
      const QMimeData *data,
      Qt::DropAction action,
      int row,
      int column,
      const QModelIndex &parent) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQStandardItemModelCall23 cuteCall = reinterpret_cast<CuteQStandardItemModelCall23>(taken[23]);
      bool cuteGiven = cuteCall(this, data, static_cast<int>(action), row, column, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QStandardItemModel::dropMimeData(data, action, row, column, parent);
  }
#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QModelIndex QAbstractItemModel::sibling(int row, int column, const
  //      QModelIndex &idx) const
  QModelIndex sibling(
      int row,
      int column,
      const QModelIndex &idx) const override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQStandardItemModelCall24 cuteCall = reinterpret_cast<CuteQStandardItemModelCall24>(taken[24]);
      const QModelIndex * cuteGiven = cuteCall(this, row, column, &idx, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractItemModel::sibling(row, column, idx);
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
      CuteQStandardItemModelCall25 cuteCall = reinterpret_cast<CuteQStandardItemModelCall25>(taken[25]);
      bool cuteGiven = cuteCall(this, data, static_cast<int>(action), row, column, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::canDropMimeData(data, action, row, column, parent);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  Qt::DropActions QAbstractItemModel::supportedDragActions() const
  Qt::DropActions supportedDragActions() const override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQStandardItemModelCall26 cuteCall = reinterpret_cast<CuteQStandardItemModelCall26>(taken[26]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return QFlags<Qt::DropAction>::fromInt(cuteGiven);
    }
    return QAbstractItemModel::supportedDragActions();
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
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQStandardItemModelCall27 cuteCall = reinterpret_cast<CuteQStandardItemModelCall27>(taken[27]);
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
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQStandardItemModelCall28 cuteCall = reinterpret_cast<CuteQStandardItemModelCall28>(taken[28]);
      bool cuteGiven = cuteCall(this, &sourceParent, sourceColumn, count, &destinationParent, destinationChild, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::moveColumns(sourceParent, sourceColumn, count, destinationParent, destinationChild);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  void QAbstractItemModel::fetchMore(const QModelIndex &parent)
  void fetchMore(const QModelIndex &parent) override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQStandardItemModelCall29 cuteCall = reinterpret_cast<CuteQStandardItemModelCall29>(taken[29]);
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
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQStandardItemModelCall30 cuteCall = reinterpret_cast<CuteQStandardItemModelCall30>(taken[30]);
      bool cuteGiven = cuteCall(this, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::canFetchMore(parent);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QModelIndex QAbstractItemModel::buddy(const QModelIndex &index) const
  QModelIndex buddy(const QModelIndex &index) const override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQStandardItemModelCall31 cuteCall = reinterpret_cast<CuteQStandardItemModelCall31>(taken[31]);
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
      CuteQStandardItemModelCall32 cuteCall = reinterpret_cast<CuteQStandardItemModelCall32>(taken[32]);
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
      CuteQStandardItemModelCall33 cuteCall = reinterpret_cast<CuteQStandardItemModelCall33>(taken[33]);
      const QSize * cuteGiven = cuteCall(this, &index, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractItemModel::span(index);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  bool QAbstractItemModel::submit()
  bool submit() override {
    if (taken[34]) {
      int cuteHandled = 0;
      CuteQStandardItemModelCall34 cuteCall = reinterpret_cast<CuteQStandardItemModelCall34>(taken[34]);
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
      CuteQStandardItemModelCall35 cuteCall = reinterpret_cast<CuteQStandardItemModelCall35>(taken[35]);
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
      CuteQStandardItemModelCall36 cuteCall = reinterpret_cast<CuteQStandardItemModelCall36>(taken[36]);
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
      CuteQStandardItemModelCall37 cuteCall = reinterpret_cast<CuteQStandardItemModelCall37>(taken[37]);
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
      CuteQStandardItemModelCall38 cuteCall = reinterpret_cast<CuteQStandardItemModelCall38>(taken[38]);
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
      CuteQStandardItemModelCall39 cuteCall = reinterpret_cast<CuteQStandardItemModelCall39>(taken[39]);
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
      CuteQStandardItemModelCall40 cuteCall = reinterpret_cast<CuteQStandardItemModelCall40>(taken[40]);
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
      CuteQStandardItemModelCall41 cuteCall = reinterpret_cast<CuteQStandardItemModelCall41>(taken[41]);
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
      CuteQStandardItemModelCall42 cuteCall = reinterpret_cast<CuteQStandardItemModelCall42>(taken[42]);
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
      CuteQStandardItemModelCall43 cuteCall = reinterpret_cast<CuteQStandardItemModelCall43>(taken[43]);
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
    return QStandardItemModel::metaObject();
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
    return QStandardItemModel::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QStandardItemModel::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK18QStandardItemModel10metaObjectEv(
    const QStandardItemModel *self) {
  return self->metaObject();
}

//  void *QStandardItemModel::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN18QStandardItemModel11qt_metacastEPKc(
    QStandardItemModel *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QStandardItemModel::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN18QStandardItemModel11qt_metacallEN11QMetaObject4CallEiPPv(
    QStandardItemModel *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QStandardItemModel::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN18QStandardItemModel2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QStandardItemModel::tr(s, c, n));
}

//  QStandardItemModel::QStandardItemModel(QObject *parent)
extern "C" Q_DECL_EXPORT
QStandardItemModel *ritual_ZN18QStandardItemModelC1EP7QObject(
    QObject *parent) {
  return new CuteQStandardItemModel(parent);
}

//  QStandardItemModel::QStandardItemModel(int rows, int columns, QObject
//      *parent)
extern "C" Q_DECL_EXPORT
QStandardItemModel *ritual_ZN18QStandardItemModelC1EiiP7QObject(
    int rows,
    int columns,
    QObject *parent) {
  return new CuteQStandardItemModel(rows, columns, parent);
}

//  By hand on 2026-12-24 (the ledger's P288): an object of a class of
//  Python made in memory QML reserved for it, for a class of Python that
//  is a type of QML. It is to QML what Qt's own 'QQmlPrivate::
//  QQmlElement' is: as it goes, QML lets go of it first, by the function
//  'end' a ritual of QtQml hands over, and its memory is given back
//  without its size, as QML keeps more behind it.
class CutePlacedQStandardItemModel final : public CuteQStandardItemModel {
public:
  typedef void (*CuteEnd)(QObject *);
  explicit CutePlacedQStandardItemModel(CuteEnd end)
      : CuteQStandardItemModel(static_cast<QObject *>(nullptr)),
        cuteEnd(end) {}
  ~CutePlacedQStandardItemModel() override { cuteEnd(this); }
  static void operator delete(void *memory) { ::operator delete(memory); }
  static void operator delete(void *, void *) {}

private:
  CuteEnd cuteEnd;
};

//  How many bytes such an object takes. Where its QQmlParserStatus
//  begins is written to 'status': -1, as it has none.
extern "C" Q_DECL_EXPORT
int ritual_cute_placed_size_QStandardItemModel(int *status) {
  *status = -1;
  return static_cast<int>(sizeof(CutePlacedQStandardItemModel));
}

//  Makes one at 'memory' and gives its address.
extern "C" Q_DECL_EXPORT
QStandardItemModel *ritual_cute_place_QStandardItemModel(
    void *memory,
    void *end) {
  return new (memory) CutePlacedQStandardItemModel(
      reinterpret_cast<CutePlacedQStandardItemModel::CuteEnd>(end));
}

//  QStandardItemModel::~QStandardItemModel()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QStandardItemModelD1Ev(QStandardItemModel *self) {
  delete self;
}

//  void QStandardItemModel::setItemRoleNames(const QHash<int, QByteArray>
//      &roleNames)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QStandardItemModel16setItemRoleNamesERK5QHashIi10QByteArrayE(
    QStandardItemModel *self,
    const QHash<int, QByteArray> *roleNames) {
  self->setItemRoleNames(*roleNames);
}

//  QHash<int, QByteArray> QStandardItemModel::roleNames() const
extern "C" Q_DECL_EXPORT
QHash<int, QByteArray> *ritual_ZNK18QStandardItemModel9roleNamesEv(
    const QStandardItemModel *self) {
  return new QHash<int, QByteArray>(self->roleNames());
}

//  QModelIndex QStandardItemModel::index(int row, int column, const
//      QModelIndex &parent) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZNK18QStandardItemModel5indexEiiRK11QModelIndex(
    const QStandardItemModel *self,
    int row,
    int column,
    const QModelIndex *parent) {
  return new QModelIndex(self->index(row, column, *parent));
}

//  QModelIndex QStandardItemModel::parent(const QModelIndex &child) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZNK18QStandardItemModel6parentERK11QModelIndex(
    const QStandardItemModel *self,
    const QModelIndex *child) {
  return new QModelIndex(self->parent(*child));
}

//  int QStandardItemModel::rowCount(const QModelIndex &parent) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK18QStandardItemModel8rowCountERK11QModelIndex(
    const QStandardItemModel *self,
    const QModelIndex *parent) {
  return self->rowCount(*parent);
}

//  int QStandardItemModel::columnCount(const QModelIndex &parent) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK18QStandardItemModel11columnCountERK11QModelIndex(
    const QStandardItemModel *self,
    const QModelIndex *parent) {
  return self->columnCount(*parent);
}

//  bool QStandardItemModel::hasChildren(const QModelIndex &parent) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QStandardItemModel11hasChildrenERK11QModelIndex(
    const QStandardItemModel *self,
    const QModelIndex *parent) {
  return self->hasChildren(*parent);
}

//  QVariant QStandardItemModel::data(const QModelIndex &index, int role)
//      const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK18QStandardItemModel4dataERK11QModelIndexi(
    const QStandardItemModel *self,
    const QModelIndex *index,
    int role) {
  return new QVariant(self->data(*index, role));
}

//  void QStandardItemModel::multiData(const QModelIndex &index,
//      QModelRoleDataSpan roleDataSpan) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK18QStandardItemModel9multiDataERK11QModelIndex18QModelRoleDataSpan(
    const QStandardItemModel *self,
    const QModelIndex *index,
    const QModelRoleDataSpan *roleDataSpan) {
  self->multiData(*index, *roleDataSpan);
}

//  bool QStandardItemModel::setData(const QModelIndex &index, const QVariant
//      &value, int role)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QStandardItemModel7setDataERK11QModelIndexRK8QVarianti(
    QStandardItemModel *self,
    const QModelIndex *index,
    const QVariant *value,
    int role) {
  return self->setData(*index, *value, role);
}

//  bool QStandardItemModel::clearItemData(const QModelIndex &index)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QStandardItemModel13clearItemDataERK11QModelIndex(
    QStandardItemModel *self,
    const QModelIndex *index) {
  return self->clearItemData(*index);
}

//  QVariant QStandardItemModel::headerData(int section, Qt::Orientation
//      orientation, int role) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK18QStandardItemModel10headerDataEiN2Qt11OrientationEi(
    const QStandardItemModel *self,
    int section,
    Qt::Orientation orientation,
    int role) {
  return new QVariant(self->headerData(section, orientation, role));
}

//  bool QStandardItemModel::setHeaderData(int section, Qt::Orientation
//      orientation, const QVariant &value, int role)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QStandardItemModel13setHeaderDataEiN2Qt11OrientationERK8QVarianti(
    QStandardItemModel *self,
    int section,
    Qt::Orientation orientation,
    const QVariant *value,
    int role) {
  return self->setHeaderData(section, orientation, *value, role);
}

//  bool QStandardItemModel::insertRows(int row, int count, const QModelIndex
//      &parent)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QStandardItemModel10insertRowsEiiRK11QModelIndex(
    QStandardItemModel *self,
    int row,
    int count,
    const QModelIndex *parent) {
  return self->insertRows(row, count, *parent);
}

//  bool QStandardItemModel::insertColumns(int column, int count, const
//      QModelIndex &parent)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QStandardItemModel13insertColumnsEiiRK11QModelIndex(
    QStandardItemModel *self,
    int column,
    int count,
    const QModelIndex *parent) {
  return self->insertColumns(column, count, *parent);
}

//  bool QStandardItemModel::removeRows(int row, int count, const QModelIndex
//      &parent)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QStandardItemModel10removeRowsEiiRK11QModelIndex(
    QStandardItemModel *self,
    int row,
    int count,
    const QModelIndex *parent) {
  return self->removeRows(row, count, *parent);
}

//  bool QStandardItemModel::removeColumns(int column, int count, const
//      QModelIndex &parent)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QStandardItemModel13removeColumnsEiiRK11QModelIndex(
    QStandardItemModel *self,
    int column,
    int count,
    const QModelIndex *parent) {
  return self->removeColumns(column, count, *parent);
}

//  Qt::ItemFlags QStandardItemModel::flags(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK18QStandardItemModel5flagsERK11QModelIndex(
    const QStandardItemModel *self,
    const QModelIndex *index) {
  return static_cast<int>(self->flags(*index).toInt());
}

//  Qt::DropActions QStandardItemModel::supportedDropActions() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK18QStandardItemModel20supportedDropActionsEv(
    const QStandardItemModel *self) {
  return static_cast<int>(self->supportedDropActions().toInt());
}

//  QMap<int, QVariant> QStandardItemModel::itemData(const QModelIndex
//      &index) const
extern "C" Q_DECL_EXPORT
QMap<int, QVariant> *ritual_ZNK18QStandardItemModel8itemDataERK11QModelIndex(
    const QStandardItemModel *self,
    const QModelIndex *index) {
  return new QMap<int, QVariant>(self->itemData(*index));
}

//  bool QStandardItemModel::setItemData(const QModelIndex &index, const
//      QMap<int, QVariant> &roles)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QStandardItemModel11setItemDataERK11QModelIndexRK4QMapIi8QVariantE(
    QStandardItemModel *self,
    const QModelIndex *index,
    const QMap<int, QVariant> *roles) {
  return self->setItemData(*index, *roles);
}

//  void QStandardItemModel::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QStandardItemModel5clearEv(QStandardItemModel *self) {
  self->clear();
}

//  void QStandardItemModel::sort(int column, Qt::SortOrder order)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QStandardItemModel4sortEiN2Qt9SortOrderE(
    QStandardItemModel *self,
    int column,
    Qt::SortOrder order) {
  self->sort(column, order);
}

//  QStandardItem *QStandardItemModel::itemFromIndex(const QModelIndex
//      &index) const
extern "C" Q_DECL_EXPORT
QStandardItem *ritual_ZNK18QStandardItemModel13itemFromIndexERK11QModelIndex(
    const QStandardItemModel *self,
    const QModelIndex *index) {
  return self->itemFromIndex(*index);
}

//  QModelIndex QStandardItemModel::indexFromItem(const QStandardItem *item)
//      const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZNK18QStandardItemModel13indexFromItemEPK13QStandardItem(
    const QStandardItemModel *self,
    const QStandardItem *item) {
  return new QModelIndex(self->indexFromItem(item));
}

//  QStandardItem *QStandardItemModel::item(int row, int column) const
extern "C" Q_DECL_EXPORT
QStandardItem *ritual_ZNK18QStandardItemModel4itemEii(
    const QStandardItemModel *self,
    int row,
    int column) {
  return self->item(row, column);
}

//  void QStandardItemModel::setItem(int row, int column, QStandardItem
//      *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QStandardItemModel7setItemEiiP13QStandardItem(
    QStandardItemModel *self,
    int row,
    int column,
    QStandardItem *item) {
  self->setItem(row, column, item);
}

//  void QStandardItemModel::setItem(int row, QStandardItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QStandardItemModel7setItemEiP13QStandardItem(
    QStandardItemModel *self,
    int row,
    QStandardItem *item) {
  self->setItem(row, item);
}

//  QStandardItem *QStandardItemModel::invisibleRootItem() const
extern "C" Q_DECL_EXPORT
QStandardItem *ritual_ZNK18QStandardItemModel17invisibleRootItemEv(
    const QStandardItemModel *self) {
  return self->invisibleRootItem();
}

//  QStandardItem *QStandardItemModel::horizontalHeaderItem(int column) const
extern "C" Q_DECL_EXPORT
QStandardItem *ritual_ZNK18QStandardItemModel20horizontalHeaderItemEi(
    const QStandardItemModel *self,
    int column) {
  return self->horizontalHeaderItem(column);
}

//  void QStandardItemModel::setHorizontalHeaderItem(int column,
//      QStandardItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QStandardItemModel23setHorizontalHeaderItemEiP13QStandardItem(
    QStandardItemModel *self,
    int column,
    QStandardItem *item) {
  self->setHorizontalHeaderItem(column, item);
}

//  QStandardItem *QStandardItemModel::verticalHeaderItem(int row) const
extern "C" Q_DECL_EXPORT
QStandardItem *ritual_ZNK18QStandardItemModel18verticalHeaderItemEi(
    const QStandardItemModel *self,
    int row) {
  return self->verticalHeaderItem(row);
}

//  void QStandardItemModel::setVerticalHeaderItem(int row, QStandardItem
//      *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QStandardItemModel21setVerticalHeaderItemEiP13QStandardItem(
    QStandardItemModel *self,
    int row,
    QStandardItem *item) {
  self->setVerticalHeaderItem(row, item);
}

//  void QStandardItemModel::setHorizontalHeaderLabels(const QStringList
//      &labels)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QStandardItemModel25setHorizontalHeaderLabelsERK5QListI7QStringE(
    QStandardItemModel *self,
    const QList<QString> *labels) {
  self->setHorizontalHeaderLabels(*labels);
}

//  void QStandardItemModel::setVerticalHeaderLabels(const QStringList
//      &labels)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QStandardItemModel23setVerticalHeaderLabelsERK5QListI7QStringE(
    QStandardItemModel *self,
    const QList<QString> *labels) {
  self->setVerticalHeaderLabels(*labels);
}

//  void QStandardItemModel::setRowCount(int rows)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QStandardItemModel11setRowCountEi(
    QStandardItemModel *self,
    int rows) {
  self->setRowCount(rows);
}

//  void QStandardItemModel::setColumnCount(int columns)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QStandardItemModel14setColumnCountEi(
    QStandardItemModel *self,
    int columns) {
  self->setColumnCount(columns);
}

//  void QStandardItemModel::appendRow(const QList<QStandardItem *> &items)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QStandardItemModel9appendRowERK5QListIP13QStandardItemE(
    QStandardItemModel *self,
    const QList<QStandardItem *> *items) {
  self->appendRow(*items);
}

//  void QStandardItemModel::appendColumn(const QList<QStandardItem *>
//      &items)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QStandardItemModel12appendColumnERK5QListIP13QStandardItemE(
    QStandardItemModel *self,
    const QList<QStandardItem *> *items) {
  self->appendColumn(*items);
}

//  void QStandardItemModel::appendRow(QStandardItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QStandardItemModel9appendRowEP13QStandardItem(
    QStandardItemModel *self,
    QStandardItem *item) {
  self->appendRow(item);
}

//  void QStandardItemModel::insertRow(int row, const QList<QStandardItem *>
//      &items)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QStandardItemModel9insertRowEiRK5QListIP13QStandardItemE(
    QStandardItemModel *self,
    int row,
    const QList<QStandardItem *> *items) {
  self->insertRow(row, *items);
}

//  void QStandardItemModel::insertColumn(int column, const
//      QList<QStandardItem *> &items)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QStandardItemModel12insertColumnEiRK5QListIP13QStandardItemE(
    QStandardItemModel *self,
    int column,
    const QList<QStandardItem *> *items) {
  self->insertColumn(column, *items);
}

//  void QStandardItemModel::insertRow(int row, QStandardItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QStandardItemModel9insertRowEiP13QStandardItem(
    QStandardItemModel *self,
    int row,
    QStandardItem *item) {
  self->insertRow(row, item);
}

//  bool QStandardItemModel::insertRow(int row, const QModelIndex &parent)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QStandardItemModel9insertRowEiRK11QModelIndex(
    QStandardItemModel *self,
    int row,
    const QModelIndex *parent) {
  return self->insertRow(row, *parent);
}

//  bool QStandardItemModel::insertColumn(int column, const QModelIndex
//      &parent)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QStandardItemModel12insertColumnEiRK11QModelIndex(
    QStandardItemModel *self,
    int column,
    const QModelIndex *parent) {
  return self->insertColumn(column, *parent);
}

//  QStandardItem *QStandardItemModel::takeItem(int row, int column)
extern "C" Q_DECL_EXPORT
QStandardItem *ritual_ZN18QStandardItemModel8takeItemEii(
    QStandardItemModel *self,
    int row,
    int column) {
  return self->takeItem(row, column);
}

//  QList<QStandardItem *> QStandardItemModel::takeRow(int row)
extern "C" Q_DECL_EXPORT
QList<QStandardItem *> *ritual_ZN18QStandardItemModel7takeRowEi(
    QStandardItemModel *self,
    int row) {
  return new QList<QStandardItem *>(self->takeRow(row));
}

//  QList<QStandardItem *> QStandardItemModel::takeColumn(int column)
extern "C" Q_DECL_EXPORT
QList<QStandardItem *> *ritual_ZN18QStandardItemModel10takeColumnEi(
    QStandardItemModel *self,
    int column) {
  return new QList<QStandardItem *>(self->takeColumn(column));
}

//  QStandardItem *QStandardItemModel::takeHorizontalHeaderItem(int column)
extern "C" Q_DECL_EXPORT
QStandardItem *ritual_ZN18QStandardItemModel24takeHorizontalHeaderItemEi(
    QStandardItemModel *self,
    int column) {
  return self->takeHorizontalHeaderItem(column);
}

//  QStandardItem *QStandardItemModel::takeVerticalHeaderItem(int row)
extern "C" Q_DECL_EXPORT
QStandardItem *ritual_ZN18QStandardItemModel22takeVerticalHeaderItemEi(
    QStandardItemModel *self,
    int row) {
  return self->takeVerticalHeaderItem(row);
}

//  const QStandardItem *QStandardItemModel::itemPrototype() const
extern "C" Q_DECL_EXPORT
const QStandardItem *ritual_ZNK18QStandardItemModel13itemPrototypeEv(
    const QStandardItemModel *self) {
  return self->itemPrototype();
}

//  void QStandardItemModel::setItemPrototype(const QStandardItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QStandardItemModel16setItemPrototypeEPK13QStandardItem(
    QStandardItemModel *self,
    const QStandardItem *item) {
  self->setItemPrototype(item);
}

//  QList<QStandardItem *> QStandardItemModel::findItems(const QString &text,
//      Qt::MatchFlags flags, int column) const
extern "C" Q_DECL_EXPORT
QList<QStandardItem *> *ritual_ZNK18QStandardItemModel9findItemsERK7QString6QFlagsIN2Qt9MatchFlagEEi(
    const QStandardItemModel *self,
    const QString *text,
    int flags,
    int column) {
  return new QList<QStandardItem *>(
      self->findItems(
          *text,
          QFlags<Qt::MatchFlag>::fromInt(flags),
          column));
}

//  int QStandardItemModel::sortRole() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK18QStandardItemModel8sortRoleEv(
    const QStandardItemModel *self) {
  return self->sortRole();
}

//  void QStandardItemModel::setSortRole(int role)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QStandardItemModel11setSortRoleEi(
    QStandardItemModel *self,
    int role) {
  self->setSortRole(role);
}

//  QBindable<int> QStandardItemModel::bindableSortRole()
extern "C" Q_DECL_EXPORT
QBindable<int> *ritual_ZN18QStandardItemModel16bindableSortRoleEv(
    QStandardItemModel *self) {
  return new QBindable<int>(self->bindableSortRole());
}

//  QStringList QStandardItemModel::mimeTypes() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK18QStandardItemModel9mimeTypesEv(
    const QStandardItemModel *self) {
  return new QList<QString>(self->mimeTypes());
}

//  QMimeData *QStandardItemModel::mimeData(const QModelIndexList &indexes)
//      const
extern "C" Q_DECL_EXPORT
QMimeData *ritual_ZNK18QStandardItemModel8mimeDataERK5QListI11QModelIndexE(
    const QStandardItemModel *self,
    const QList<QModelIndex> *indexes) {
  //  By hand on 2026-12-23 (the ledger's P227): one Qt made, as that of a
  //  QComboBox, has Qt's own function.
  if (typeid(*self) == typeid(QStandardItemModel))
    return cuteMimeData(self, *indexes);
  return self->mimeData(*indexes);
}

//  Whether 'mimeData' of a model ends the program: a class of C++ code built
//  on QStandardItemModel may have one of its own, which is not known here,
//  and nor is whether that runs Qt's. By hand on 2026-12-23 (the ledger's
//  P227).
extern "C" Q_DECL_EXPORT
bool ritual_cute_standard_item_model_mime_fails(
    const QStandardItemModel *self,
    const QList<QModelIndex> *indexes) {
  return !dynamic_cast<const CuteQStandardItemModel *>(self) &&
         typeid(*self) != typeid(QStandardItemModel) &&
         cuteHasEmptyCell(self, *indexes);
}

//  bool QStandardItemModel::dropMimeData(const QMimeData *data,
//      Qt::DropAction action, int row, int column, const QModelIndex
//      &parent)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QStandardItemModel12dropMimeDataEPK9QMimeDataN2Qt10DropActionEiiRK11QModelIndex(
    QStandardItemModel *self,
    const QMimeData *data,
    Qt::DropAction action,
    int row,
    int column,
    const QModelIndex *parent) {
  return self->dropMimeData(data, action, row, column, *parent);
}

//  void QStandardItemModel::itemChanged(QStandardItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QStandardItemModel11itemChangedEP13QStandardItem(
    QStandardItemModel *self,
    QStandardItem *item) {
  self->itemChanged(item);
}

//  a Python function taken by a CuteQStandardItemModel, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QStandardItemModel(
    QStandardItemModel *self,
    const char *key,
    void *call) {
  return static_cast<CuteQStandardItemModel *>(self)->take(key, call);
}

//  the method list moc wrote for QStandardItemModel, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QStandardItemModel() {
  return &QStandardItemModel::staticMetaObject;
}

//  QHash<int, QByteArray> QStandardItemModel::roleNames() const
extern "C" Q_DECL_EXPORT
QHash<int, QByteArray> *ritual_own_ZNK18QStandardItemModel9roleNamesEv(
    const QStandardItemModel *self) {
  return new QHash<int, QByteArray>(self->QStandardItemModel::roleNames());
}

//  QModelIndex QStandardItemModel::index(int row, int column, const
//      QModelIndex &parent) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_own_ZNK18QStandardItemModel5indexEiiRK11QModelIndex(
    const QStandardItemModel *self,
    int row,
    int column,
    const QModelIndex *parent) {
  return new QModelIndex(
      self->QStandardItemModel::index(
          row,
          column,
          *parent));
}

//  QModelIndex QStandardItemModel::parent(const QModelIndex &child) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_own_ZNK18QStandardItemModel6parentERK11QModelIndex(
    const QStandardItemModel *self,
    const QModelIndex *child) {
  return new QModelIndex(self->QStandardItemModel::parent(*child));
}

//  int QStandardItemModel::rowCount(const QModelIndex &parent) const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK18QStandardItemModel8rowCountERK11QModelIndex(
    const QStandardItemModel *self,
    const QModelIndex *parent) {
  return self->QStandardItemModel::rowCount(*parent);
}

//  int QStandardItemModel::columnCount(const QModelIndex &parent) const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK18QStandardItemModel11columnCountERK11QModelIndex(
    const QStandardItemModel *self,
    const QModelIndex *parent) {
  return self->QStandardItemModel::columnCount(*parent);
}

//  bool QStandardItemModel::hasChildren(const QModelIndex &parent) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK18QStandardItemModel11hasChildrenERK11QModelIndex(
    const QStandardItemModel *self,
    const QModelIndex *parent) {
  return self->QStandardItemModel::hasChildren(*parent);
}

//  QVariant QStandardItemModel::data(const QModelIndex &index, int role)
//      const
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZNK18QStandardItemModel4dataERK11QModelIndexi(
    const QStandardItemModel *self,
    const QModelIndex *index,
    int role) {
  return new QVariant(self->QStandardItemModel::data(*index, role));
}

//  void QStandardItemModel::multiData(const QModelIndex &index,
//      QModelRoleDataSpan roleDataSpan) const
extern "C" Q_DECL_EXPORT
void ritual_own_ZNK18QStandardItemModel9multiDataERK11QModelIndex18QModelRoleDataSpan(
    const QStandardItemModel *self,
    const QModelIndex *index,
    const QModelRoleDataSpan *roleDataSpan) {
  self->QStandardItemModel::multiData(*index, *roleDataSpan);
}

//  bool QStandardItemModel::setData(const QModelIndex &index, const QVariant
//      &value, int role)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN18QStandardItemModel7setDataERK11QModelIndexRK8QVarianti(
    QStandardItemModel *self,
    const QModelIndex *index,
    const QVariant *value,
    int role) {
  return self->QStandardItemModel::setData(*index, *value, role);
}

//  bool QStandardItemModel::clearItemData(const QModelIndex &index)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN18QStandardItemModel13clearItemDataERK11QModelIndex(
    QStandardItemModel *self,
    const QModelIndex *index) {
  return self->QStandardItemModel::clearItemData(*index);
}

//  QVariant QStandardItemModel::headerData(int section, Qt::Orientation
//      orientation, int role) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZNK18QStandardItemModel10headerDataEiN2Qt11OrientationEi(
    const QStandardItemModel *self,
    int section,
    Qt::Orientation orientation,
    int role) {
  return new QVariant(
      self->QStandardItemModel::headerData(
          section,
          orientation,
          role));
}

//  bool QStandardItemModel::setHeaderData(int section, Qt::Orientation
//      orientation, const QVariant &value, int role)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN18QStandardItemModel13setHeaderDataEiN2Qt11OrientationERK8QVarianti(
    QStandardItemModel *self,
    int section,
    Qt::Orientation orientation,
    const QVariant *value,
    int role) {
  return self->QStandardItemModel::setHeaderData(
      section,
      orientation,
      *value,
      role);
}

//  bool QStandardItemModel::insertRows(int row, int count, const QModelIndex
//      &parent)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN18QStandardItemModel10insertRowsEiiRK11QModelIndex(
    QStandardItemModel *self,
    int row,
    int count,
    const QModelIndex *parent) {
  return self->QStandardItemModel::insertRows(row, count, *parent);
}

//  bool QStandardItemModel::insertColumns(int column, int count, const
//      QModelIndex &parent)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN18QStandardItemModel13insertColumnsEiiRK11QModelIndex(
    QStandardItemModel *self,
    int column,
    int count,
    const QModelIndex *parent) {
  return self->QStandardItemModel::insertColumns(column, count, *parent);
}

//  bool QStandardItemModel::removeRows(int row, int count, const QModelIndex
//      &parent)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN18QStandardItemModel10removeRowsEiiRK11QModelIndex(
    QStandardItemModel *self,
    int row,
    int count,
    const QModelIndex *parent) {
  return self->QStandardItemModel::removeRows(row, count, *parent);
}

//  bool QStandardItemModel::removeColumns(int column, int count, const
//      QModelIndex &parent)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN18QStandardItemModel13removeColumnsEiiRK11QModelIndex(
    QStandardItemModel *self,
    int column,
    int count,
    const QModelIndex *parent) {
  return self->QStandardItemModel::removeColumns(column, count, *parent);
}

//  Qt::ItemFlags QStandardItemModel::flags(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK18QStandardItemModel5flagsERK11QModelIndex(
    const QStandardItemModel *self,
    const QModelIndex *index) {
  return static_cast<int>(self->QStandardItemModel::flags(*index).toInt());
}

//  Qt::DropActions QStandardItemModel::supportedDropActions() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK18QStandardItemModel20supportedDropActionsEv(
    const QStandardItemModel *self) {
  return static_cast<int>(
      self->QStandardItemModel::supportedDropActions().toInt());
}

//  QMap<int, QVariant> QStandardItemModel::itemData(const QModelIndex
//      &index) const
extern "C" Q_DECL_EXPORT
QMap<int, QVariant> *ritual_own_ZNK18QStandardItemModel8itemDataERK11QModelIndex(
    const QStandardItemModel *self,
    const QModelIndex *index) {
  return new QMap<int, QVariant>(self->QStandardItemModel::itemData(*index));
}

//  bool QStandardItemModel::setItemData(const QModelIndex &index, const
//      QMap<int, QVariant> &roles)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN18QStandardItemModel11setItemDataERK11QModelIndexRK4QMapIi8QVariantE(
    QStandardItemModel *self,
    const QModelIndex *index,
    const QMap<int, QVariant> *roles) {
  return self->QStandardItemModel::setItemData(*index, *roles);
}

//  void QStandardItemModel::sort(int column, Qt::SortOrder order)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18QStandardItemModel4sortEiN2Qt9SortOrderE(
    QStandardItemModel *self,
    int column,
    Qt::SortOrder order) {
  self->QStandardItemModel::sort(column, order);
}

//  QStringList QStandardItemModel::mimeTypes() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_own_ZNK18QStandardItemModel9mimeTypesEv(
    const QStandardItemModel *self) {
  return new QList<QString>(self->QStandardItemModel::mimeTypes());
}

//  QMimeData *QStandardItemModel::mimeData(const QModelIndexList &indexes)
//      const
extern "C" Q_DECL_EXPORT
QMimeData *ritual_own_ZNK18QStandardItemModel8mimeDataERK5QListI11QModelIndexE(
    const QStandardItemModel *self,
    const QList<QModelIndex> *indexes) {
  //  By hand on 2026-12-23 (the ledger's P227); see 'cuteMimeData'.
  return cuteMimeData(self, *indexes);
}

//  bool QStandardItemModel::dropMimeData(const QMimeData *data,
//      Qt::DropAction action, int row, int column, const QModelIndex
//      &parent)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN18QStandardItemModel12dropMimeDataEPK9QMimeDataN2Qt10DropActionEiiRK11QModelIndex(
    QStandardItemModel *self,
    const QMimeData *data,
    Qt::DropAction action,
    int row,
    int column,
    const QModelIndex *parent) {
  return self->QStandardItemModel::dropMimeData(
      data,
      action,
      row,
      column,
      *parent);
}

//  a QBindable<int> a ritual of QStandardItemModel gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QStandardItemModel__QBindable_int(QBindable<int> *self) {
  delete self;
}

#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(standarditemmodel)
