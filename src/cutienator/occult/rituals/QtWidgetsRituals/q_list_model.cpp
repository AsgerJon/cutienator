//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qlistwidget_p.h, Qt 6.12.0. Edited by
//  hand on 2026-11-26: moc's output for 'QListModel' is pasted in, cut from
//  what the moc of Qt 6.12.0 writes for its header: Qt's library keeps it to
//  itself; added are 2 rituals that lean on what moc writes for a class of
//  the part Qt keeps to itself, whose ritual file carries moc's output,
//  drafted by a copy of the generator that lets those names through. A copy
//  of a meta-object is a second one: 'qobject_cast' between it and Qt's own
//  does not match. Edited by hand on 2026-11-27: the constructors and the
//  destructor of QListModel taken from Qt are no longer 'inline' (2): the
//  one definition the target file has of each, which the ritual files of
//  other classes of the part call, as Microsoft's ABI emits an 'inline' one
//  only where it is used. Kept as it is when the generator runs again.
#include <QtGui/qtguiglobal.h>
#include <QtCore/qglobal.h>
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/6.12.0/QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(listwidget)
#if QT_CONFIG(listwidget)
#include <QtWidgets/6.12.0/QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/6.12.0/QtWidgets/private/qlistwidget_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qabstractitemmodel.h>
#include <QtCore/qvariant.h>
#include <QtCore/qsize.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>
#include <cstring>
#include <QtCore/QList>
#include <QtWidgets/QListWidgetItem>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qmetatype.h>
#include <QtCore/qtmochelpers.h>
#include <memory>
#include <QtCore/qxptype_traits.h>
#include <QtWidgets/qlistwidget.h>
#include <QtWidgets/private/qlistview_p.h>
#include <QtWidgets/private/qwidgetitemdata_p.h>
#include <QtWidgets/private/qlistwidget_p.h>
#include <algorithm>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from QtWidgets__QListModel.cpp, line 1, as moc:QListModel
#ifndef Q_CONSTINIT
#define Q_CONSTINIT
#endif
QT_WARNING_PUSH
QT_WARNING_DISABLE_DEPRECATED
namespace {
struct qt_meta_tag_ZN10QListModelE_t {};
} // unnamed namespace

template <> constexpr inline auto QListModel::qt_create_metaobjectdata<qt_meta_tag_ZN10QListModelE_t>()
{
    namespace QMC = QtMocConstants;
    QtMocHelpers::StringRefStorage qt_stringData {
        "QListModel"
    };

    QtMocHelpers::UintData qt_methods {
    };
    QtMocHelpers::UintData qt_properties {
    };
    QtMocHelpers::UintData qt_enums {
    };
    return QtMocHelpers::metaObjectData<QListModel, qt_meta_tag_ZN10QListModelE_t>(QMC::MetaObjectFlag{}, qt_stringData,
            qt_methods, qt_properties, qt_enums);
}
Q_CONSTINIT const QMetaObject QListModel::staticMetaObject = { {
    QMetaObject::SuperData::link<QAbstractListModel::staticMetaObject>(),
    qt_staticMetaObjectStaticContent<qt_meta_tag_ZN10QListModelE_t>.stringdata,
    qt_staticMetaObjectStaticContent<qt_meta_tag_ZN10QListModelE_t>.data,
    qt_static_metacall,
    nullptr,
    qt_staticMetaObjectRelocatingContent<qt_meta_tag_ZN10QListModelE_t>.metaTypes,
    nullptr
} };

void QListModel::qt_static_metacall(QObject *_o, QMetaObject::Call _c, int _id, void **_a)
{
    auto *_t = static_cast<QListModel *>(_o);
    (void)_t;
    (void)_c;
    (void)_id;
    (void)_a;
}

const QMetaObject *QListModel::metaObject() const
{
    return QObject::d_ptr->metaObject ? QObject::d_ptr->dynamicMetaObject() : &staticMetaObject;
}

void *QListModel::qt_metacast(const char *_clname)
{
    if (!_clname) return nullptr;
    if (!strcmp(_clname, qt_staticMetaObjectStaticContent<qt_meta_tag_ZN10QListModelE_t>.strings))
        return static_cast<void*>(this);
    return QAbstractListModel::qt_metacast(_clname);
}

int QListModel::qt_metacall(QMetaObject::Call _c, int _id, void **_a)
{
    _id = QAbstractListModel::qt_metacall(_c, _id, _a);
    return _id;
}
QT_WARNING_POP

//  from src/widgets/itemviews/qlistwidget.cpp, line 221, as _ZN10QListModel10insertRowsEiiRK11QModelIndex
inline bool QListModel::insertRows(int row, int count, const QModelIndex &parent)
{
    if (count < 1 || row < 0 || row > rowCount() || parent.isValid())
        return false;

    beginInsertRows(QModelIndex(), row, row + count - 1);
    QListWidget *view = this->view();
    QListWidgetItem *itm = nullptr;

    for (int r = row; r < row + count; ++r) {
        itm = new QListWidgetItem;
        itm->view = view;
        itm->d->theid = r;
        items.insert(r, itm);
    }

    endInsertRows();
    return true;
}

//  from src/widgets/itemviews/qlistwidget.cpp, line 241, as _ZN10QListModel10removeRowsEiiRK11QModelIndex
inline bool QListModel::removeRows(int row, int count, const QModelIndex &parent)
{
    if (count < 1 || row < 0 || (row + count) > rowCount() || parent.isValid())
        return false;

    beginRemoveRows(QModelIndex(), row, row + count - 1);
    QListWidgetItem *itm = nullptr;
    for (int r = row; r < row + count; ++r) {
        itm = items.takeAt(row);
        itm->view = nullptr;
        itm->d->theid = -1;
        delete itm;
    }
    endRemoveRows();
    return true;
}

//  from src/widgets/itemviews/qlistwidget.cpp, line 423, as _ZN10QListModel12dropMimeDataEPK9QMimeDataN2Qt10DropActionEiiRK11QModelIndex
#if QT_CONFIG(draganddrop)
inline bool QListModel::dropMimeData(const QMimeData *data, Qt::DropAction action,
                              int row, int column, const QModelIndex &index)
{
    Q_UNUSED(column);
    if (index.isValid())
        row = index.row();
    else if (row == -1)
        row = items.size();

    return view()->dropMimeData(row, data, action);
}
#endif  // QT_CONFIG(draganddrop)

//  from src/widgets/itemviews/qlistwidget.cpp, line 194, as _ZN10QListModel13clearItemDataERK11QModelIndex
inline bool QListModel::clearItemData(const QModelIndex &index)
{
    if (!checkIndex(index, CheckIndexOption::IndexIsValid))
        return false;
    QListWidgetItem *item = items.at(index.row());
    const auto beginIter = item->d->values.cbegin();
    const auto endIter = item->d->values.cend();
    if (std::all_of(beginIter, endIter, [](const QWidgetItemData& data) -> bool { return !data.value.isValid(); }))
        return true; //it's already cleared
    item->d->values.clear();
    emit dataChanged(index, index, QList<int> {});
    return true;
}

//  from src/widgets/itemviews/qlistwidget.cpp, line 302, as _ZN10QListModel4sortEiN2Qt9SortOrderE
inline void QListModel::sort(int column, Qt::SortOrder order)
{
    if (column != 0)
        return;

    emit layoutAboutToBeChanged({}, QAbstractItemModel::VerticalSortHint);

    QList<std::pair<QListWidgetItem *, int>> sorting(items.size());
    for (int i = 0; i < items.size(); ++i) {
        QListWidgetItem *item = items.at(i);
        sorting[i].first = item;
        sorting[i].second = i;
    }

    const auto compare = (order == Qt::AscendingOrder ? &itemLessThan : &itemGreaterThan);
    std::stable_sort(sorting.begin(), sorting.end(), compare);
    QModelIndexList fromIndexes;
    QModelIndexList toIndexes;
    const int sortingCount = sorting.size();
    fromIndexes.reserve(sortingCount);
    toIndexes.reserve(sortingCount);
    for (int r = 0; r < sortingCount; ++r) {
        QListWidgetItem *item = sorting.at(r).first;
        toIndexes.append(createIndex(r, 0, item));
        fromIndexes.append(createIndex(sorting.at(r).second, 0, sorting.at(r).first));
        items[r] = sorting.at(r).first;
    }
    changePersistentIndexList(fromIndexes, toIndexes);

    emit layoutChanged({}, QAbstractItemModel::VerticalSortHint);
}

//  from src/widgets/itemviews/qlistwidget.cpp, line 186, as _ZN10QListModel7setDataERK11QModelIndexRK8QVarianti
inline bool QListModel::setData(const QModelIndex &index, const QVariant &value, int role)
{
    if (!index.isValid() || index.row() >= items.size())
        return false;
    items.at(index.row())->setData(role, value);
    return true;
}

//  from src/widgets/itemviews/qlistwidget.cpp, line 268, as _ZN10QListModel8moveRowsERK11QModelIndexiiS2_i
inline bool QListModel::moveRows(const QModelIndex &sourceParent, int sourceRow, int count, const QModelIndex &destinationParent, int destinationChild)
{
    if (sourceRow < 0
        || sourceRow + count - 1 >= rowCount(sourceParent)
        || destinationChild < 0
        || destinationChild > rowCount(destinationParent)
        || sourceRow == destinationChild
        || sourceRow == destinationChild - 1
        || count <= 0
        || sourceParent.isValid()
        || destinationParent.isValid()) {
        return false;
    }
    if (!beginMoveRows(QModelIndex(), sourceRow, sourceRow + count - 1, QModelIndex(), destinationChild))
        return false;

    int fromRow = sourceRow;
    if (destinationChild < sourceRow)
        fromRow += count - 1;
    else
        destinationChild--;
    while (count--)
        items.move(fromRow, destinationChild);
    endMoveRows();
    return true;
}

//  from src/widgets/itemviews/qlistwidget.cpp, line 440, as _ZNK10QListModel20supportedDragActionsEv
#if QT_CONFIG(draganddrop)
inline Qt::DropActions QListModel::supportedDragActions() const
{
    return view()->supportedDragActions();
}
#endif  // QT_CONFIG(draganddrop)

//  from src/widgets/itemviews/qlistwidget.cpp, line 435, as _ZNK10QListModel20supportedDropActionsEv
#if QT_CONFIG(draganddrop)
inline Qt::DropActions QListModel::supportedDropActions() const
{
    return view()->supportedDropActions();
}
#endif  // QT_CONFIG(draganddrop)

//  from src/widgets/itemviews/qlistwidget.cpp, line 179, as _ZNK10QListModel4dataERK11QModelIndexi
inline QVariant QListModel::data(const QModelIndex &index, int role) const
{
    if (!index.isValid() || index.row() >= items.size())
        return QVariant();
    return items.at(index.row())->data(role);
}

//  from src/widgets/itemviews/qlistwidget.cpp, line 295, as _ZNK10QListModel5flagsERK11QModelIndex
inline Qt::ItemFlags QListModel::flags(const QModelIndex &index) const
{
    if (!index.isValid() || index.row() >= items.size() || index.model() != this)
        return Qt::ItemIsDropEnabled; // we allow drops outside the items
    return items.at(index.row())->flags();
}

//  from src/widgets/itemviews/qlistwidget.cpp, line 172, as _ZNK10QListModel5indexEiiRK11QModelIndex
inline QModelIndex QListModel::index(int row, int column, const QModelIndex &parent) const
{
    if (hasIndex(row, column, parent))
        return createIndex(row, column, items.at(row));
    return QModelIndex();
}

//  from src/widgets/itemviews/qlistwidget.cpp, line 208, as _ZNK10QListModel8itemDataERK11QModelIndex
inline QMap<int, QVariant> QListModel::itemData(const QModelIndex &index) const
{
    QMap<int, QVariant> roles;
    if (!index.isValid() || index.row() >= items.size())
        return roles;
    QListWidgetItem *itm = items.at(index.row());
    for (int i = 0; i < itm->d->values.size(); ++i) {
        roles.insert(itm->d->values.at(i).role,
                     itm->d->values.at(i).value);
    }
    return roles;
}

//  from src/widgets/itemviews/qlistwidget.cpp, line 408, as _ZNK10QListModel8mimeDataERK5QListI11QModelIndexE
inline QMimeData *QListModel::mimeData(const QModelIndexList &indexes) const
{
    QList<QListWidgetItem*> itemlist;
    const int indexesCount = indexes.size();
    itemlist.reserve(indexesCount);
    for (int i = 0; i < indexesCount; ++i)
        itemlist << at(indexes.at(i).row());

    cachedIndexes = indexes;
    QMimeData *mimeData = view()->mimeData(itemlist);
    cachedIndexes.clear();
    return mimeData;
}

//  from src/widgets/itemviews/qlistwidget.cpp, line 148, as _ZNK10QListModel8rowCountERK11QModelIndex
inline int QListModel::rowCount(const QModelIndex &parent) const
{
    return parent.isValid() ? 0 : items.size();
}

//  from src/widgets/itemviews/qlistwidget.cpp, line 395, as _ZNK10QListModel9mimeTypesEv
inline QStringList QListModel::mimeTypes() const
{
    const QListWidget *view = this->view();
    if (view)
        return view->mimeTypes();
    return {};
}

//  from src/widgets/itemviews/qlistwidget.cpp, line 26, as _ZN10QListModelC1EP11QListWidget
QListModel::QListModel(QListWidget *parent)
    : QAbstractListModel(parent)
{
}

//  from src/widgets/itemviews/qlistwidget.cpp, line 31, as _ZN10QListModelD1Ev
QListModel::~QListModel()
{
    clear();
}

//  from src/widgets/itemviews/qlistwidget.cpp, line 36, as _ZN10QListModel5clearEv
inline void QListModel::clear()
{
    beginResetModel();
    for (int i = 0; i < items.size(); ++i) {
        if (items.at(i)) {
            items.at(i)->d->theid = -1;
            items.at(i)->view = nullptr;
            delete items.at(i);
        }
    }
    items.clear();
    endResetModel();
}

//  from src/widgets/itemviews/qlistwidget.cpp, line 50, as _ZNK10QListModel2atEi
inline QListWidgetItem *QListModel::at(int row) const
{
    return items.value(row);
}

//  from src/widgets/itemviews/qlistwidget.cpp, line 68, as _ZN10QListModel6insertEiP15QListWidgetItem
inline void QListModel::insert(int row, QListWidgetItem *item)
{
    if (!item)
        return;

    item->view = this->view();
    if (item->view && item->view->isSortingEnabled()) {
        // sorted insertion
        QList<QListWidgetItem*>::iterator it;
        it = sortedInsertionIterator(items.begin(), items.end(),
                                     item->view->sortOrder(), item);
        row = qMax<qsizetype>(it - items.begin(), 0);
    } else {
        if (row < 0)
            row = 0;
        else if (row > items.size())
            row = items.size();
    }
    beginInsertRows(QModelIndex(), row, row);
    items.insert(row, item);
    item->d->theid = row;
    endInsertRows();
}

//  from src/widgets/itemviews/qlistwidget.cpp, line 92, as _ZN10QListModel6insertEiRK5QListI7QStringE
inline void QListModel::insert(int row, const QStringList &labels)
{
    const int count = labels.size();
    if (count <= 0)
        return;
    QListWidget *view = this->view();
    if (view && view->isSortingEnabled()) {
        // sorted insertion
        for (int i = 0; i < count; ++i) {
            QListWidgetItem *item = new QListWidgetItem(labels.at(i));
            insert(row, item);
        }
    } else {
        if (row < 0)
            row = 0;
        else if (row > items.size())
            row = items.size();
        beginInsertRows(QModelIndex(), row, row + count - 1);
        for (int i = 0; i < count; ++i) {
            QListWidgetItem *item = new QListWidgetItem(labels.at(i));
            item->d->theid = row;
            item->view = this->view();
            items.insert(row++, item);
        }
        endInsertRows();
    }
}

//  from src/widgets/itemviews/qlistwidget.cpp, line 55, as _ZN10QListModel6removeEP15QListWidgetItem
inline void QListModel::remove(QListWidgetItem *item)
{
    if (!item)
        return;
    int row = items.indexOf(item); // ### use index(item) - it's faster
    Q_ASSERT(row != -1);
    beginRemoveRows(QModelIndex(), row, row);
    items.at(row)->d->theid = -1;
    items.at(row)->view = nullptr;
    items.removeAt(row);
    endRemoveRows();
}

//  from src/widgets/itemviews/qlistwidget.cpp, line 120, as _ZN10QListModel4takeEi
inline QListWidgetItem *QListModel::take(int row)
{
    if (row < 0 || row >= items.size())
        return nullptr;

    beginRemoveRows(QModelIndex(), row, row);
    items.at(row)->d->theid = -1;
    items.at(row)->view = nullptr;
    QListWidgetItem *item = items.takeAt(row);
    endRemoveRows();
    return item;
}

//  from src/widgets/itemviews/qlistwidget.cpp, line 133, as _ZN10QListModel4moveEii
inline void QListModel::move(int srcRow, int dstRow)
{
    if (srcRow == dstRow
        || srcRow < 0 || srcRow >= items.size()
        || dstRow < 0 || dstRow > items.size())
        return;

    if (!beginMoveRows(QModelIndex(), srcRow, srcRow, QModelIndex(), dstRow))
        return;
    if (srcRow < dstRow)
        --dstRow;
    items.move(srcRow, dstRow);
    endMoveRows();
}

//  from src/widgets/itemviews/qlistwidget.cpp, line 153, as _ZNK10QListModel5indexEPK15QListWidgetItem
inline QModelIndex QListModel::index(const QListWidgetItem *item_) const
{
    QListWidgetItem *item = const_cast<QListWidgetItem *>(item_);
    if (!item || !item->view || static_cast<const QListModel *>(item->view->model()) != this
        || items.isEmpty())
        return QModelIndex();
    int row;
    const int theid = item->d->theid;
    if (theid >= 0 && theid < items.size() && items.at(theid) == item) {
        row = theid;
    } else { // we need to search for the item
        row = items.lastIndexOf(item);  // lastIndexOf is an optimization in favor of indexOf
        if (row == -1) // not found
            return QModelIndex();
        item->d->theid = row;
    }
    return createIndex(row, 0, item);
}

//  from src/widgets/itemviews/qlistwidget.cpp, line 338, as _ZN10QListModel12ensureSortedEiN2Qt9SortOrderEii
inline void QListModel::ensureSorted(int column, Qt::SortOrder order, int start, int end)
{
    if (column != 0)
        return;

    const auto compareLt = [](const QListWidgetItem *left, const QListWidgetItem *right) -> bool {
        return *left < *right;
    };

    const auto compareGt = [](const QListWidgetItem *left, const QListWidgetItem *right) -> bool {
        return *right < *left;
    };

    /** Check if range [start,end] is already in sorted position in list.
     *  Take for this the assumption, that outside [start,end] the list
     *  is already sorted. Therefore the sorted check has to be extended
     *  to the first element that is known to be sorted before the range
     *  [start, end], which is (start-1) and the first element after the
     *  range [start, end], which is (end+2) due to end being included.
    */
    const auto beginChangedIterator = items.constBegin() + qMax(start - 1, 0);
    const auto endChangedIterator = items.constBegin() + qMin(end + 2, items.size());
    const bool needsSorting = !std::is_sorted(beginChangedIterator, endChangedIterator,
                                              order == Qt::AscendingOrder ? compareLt : compareGt);

    if (needsSorting)
        sort(column, order);
}

//  from src/widgets/itemviews/qlistwidget.cpp, line 367, as _ZN10QListModel12itemLessThanERKSt4pairIP15QListWidgetItemiES5_
inline bool QListModel::itemLessThan(const std::pair<QListWidgetItem*,int> &left,
                              const std::pair<QListWidgetItem*,int> &right)
{
    return (*left.first) < (*right.first);
}

//  from src/widgets/itemviews/qlistwidget.cpp, line 373, as _ZN10QListModel15itemGreaterThanERKSt4pairIP15QListWidgetItemiES5_
inline bool QListModel::itemGreaterThan(const std::pair<QListWidgetItem*,int> &left,
                                 const std::pair<QListWidgetItem*,int> &right)
{
    return (*right.first) < (*left.first);
}

//  from src/widgets/itemviews/qlistwidget.cpp, line 379, as _ZN10QListModel23sortedInsertionIteratorERKN5QListIP15QListWidgetItemE8iteratorES6_N2Qt9SortOrderES2_
inline QList<QListWidgetItem*>::iterator QListModel::sortedInsertionIterator(
    const QList<QListWidgetItem*>::iterator &begin,
    const QList<QListWidgetItem*>::iterator &end,
    Qt::SortOrder order, QListWidgetItem *item)
{
    if (order == Qt::AscendingOrder)
        return std::lower_bound(begin, end, item, QListModelLessThan());
    return std::lower_bound(begin, end, item, QListModelGreaterThan());
}

//  from src/widgets/itemviews/qlistwidget.cpp, line 389, as _ZN10QListModel11itemChangedEP15QListWidgetItemRK5QListIiE
inline void QListModel::itemChanged(QListWidgetItem *item, const QList<int> &roles)
{
    const QModelIndex idx = index(item);
    emit dataChanged(idx, idx, roles);
}

//  from src/widgets/itemviews/qlistwidget.cpp, line 403, as _ZNK10QListModel16internalMimeDataEv
inline QMimeData *QListModel::internalMimeData()  const
{
    return QAbstractItemModel::mimeData(cachedIndexes);
}
//  -----------------------------------------------------------------------

//  A QListModel that Python can take functions over in. Every QListModel
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(listwidget)
typedef int (*CuteQListModelCall0)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(listwidget)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(listwidget)
typedef const QModelIndex * (*CuteQListModelCall1)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(listwidget)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(listwidget)
typedef const QVariant * (*CuteQListModelCall2)(const void *, const QModelIndex *, int, int *);
#endif  // QT_CONFIG(listwidget)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(listwidget)
typedef bool (*CuteQListModelCall3)(const void *, const QModelIndex *, const QVariant *, int, int *);
#endif  // QT_CONFIG(listwidget)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(listwidget)
typedef bool (*CuteQListModelCall4)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(listwidget)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(listwidget)
typedef const QMap<int, QVariant> * (*CuteQListModelCall5)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(listwidget)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(listwidget)
typedef bool (*CuteQListModelCall6)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(listwidget)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(listwidget)
typedef bool (*CuteQListModelCall7)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(listwidget)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(listwidget)
typedef bool (*CuteQListModelCall8)(const void *, const QModelIndex *, int, int, const QModelIndex *, int, int *);
#endif  // QT_CONFIG(listwidget)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(listwidget)
typedef int (*CuteQListModelCall9)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(listwidget)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(listwidget)
typedef void (*CuteQListModelCall10)(const void *, int, int, int *);
#endif  // QT_CONFIG(listwidget)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(listwidget)
typedef const QList<QString> * (*CuteQListModelCall11)(const void *, int *);
#endif  // QT_CONFIG(listwidget)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(listwidget)
typedef void * (*CuteQListModelCall12)(const void *, const QList<QModelIndex> *, int *);
#endif  // QT_CONFIG(listwidget)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(listwidget)
#if QT_CONFIG(draganddrop)
typedef bool (*CuteQListModelCall13)(const void *, const QMimeData *, int, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(draganddrop)
#endif  // QT_CONFIG(listwidget)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(listwidget)
#if QT_CONFIG(draganddrop)
typedef int (*CuteQListModelCall14)(const void *, int *);
#endif  // QT_CONFIG(draganddrop)
#endif  // QT_CONFIG(listwidget)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(listwidget)
#if QT_CONFIG(draganddrop)
typedef int (*CuteQListModelCall15)(const void *, int *);
#endif  // QT_CONFIG(draganddrop)
#endif  // QT_CONFIG(listwidget)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QModelIndex * (*CuteQListModelCall16)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QModelIndex * (*CuteQListModelCall17)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef int (*CuteQListModelCall18)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQListModelCall19)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QVariant * (*CuteQListModelCall20)(const void *, int, int, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQListModelCall21)(const void *, int, int, const QVariant *, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQListModelCall22)(const void *, const QModelIndex *, const QMap<int, QVariant> *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQListModelCall23)(const void *, const QMimeData *, int, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQListModelCall24)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQListModelCall25)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQListModelCall26)(const void *, const QModelIndex *, int, int, const QModelIndex *, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQListModelCall27)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQListModelCall28)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QModelIndex * (*CuteQListModelCall29)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QList<QModelIndex> * (*CuteQListModelCall30)(const void *, const QModelIndex *, int, const QVariant *, int, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QSize * (*CuteQListModelCall31)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QHash<int, QByteArray> * (*CuteQListModelCall32)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQListModelCall33)(const void *, const QModelIndex *, const QModelRoleDataSpan *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQListModelCall34)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQListModelCall35)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQListModelCall36)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQListModelCall37)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQListModelCall38)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQListModelCall39)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQListModelCall40)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQListModelCall41)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQListModelCall42)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQListModelCall43)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQListModel : public QListModel {
public:
  using QListModel::QListModel;
  void *taken[44] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(listwidget)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel8rowCountERK11QModelIndex")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(listwidget)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(listwidget)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel5indexEiiRK11QModelIndex")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(listwidget)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(listwidget)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel4dataERK11QModelIndexi")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(listwidget)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(listwidget)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel7setDataERK11QModelIndexRK8QVarianti")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(listwidget)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(listwidget)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel13clearItemDataERK11QModelIndex")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(listwidget)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(listwidget)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel8itemDataERK11QModelIndex")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(listwidget)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(listwidget)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel10insertRowsEiiRK11QModelIndex")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(listwidget)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(listwidget)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel10removeRowsEiiRK11QModelIndex")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(listwidget)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(listwidget)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel8moveRowsERK11QModelIndexiiS2_i")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(listwidget)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(listwidget)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel5flagsERK11QModelIndex")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(listwidget)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(listwidget)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel4sortEiN2Qt9SortOrderE")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(listwidget)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(listwidget)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel9mimeTypesEv")) {
      taken[11] = call;
      return true;
    }
#endif  // QT_CONFIG(listwidget)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(listwidget)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel8mimeDataERK5QListI11QModelIndexE")) {
      taken[12] = call;
      return true;
    }
#endif  // QT_CONFIG(listwidget)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(listwidget)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel12dropMimeDataEPK9QMimeDataN2Qt10DropActionEiiRK11QModelIndex")) {
      taken[13] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#endif  // QT_CONFIG(listwidget)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(listwidget)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel20supportedDropActionsEv")) {
      taken[14] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#endif  // QT_CONFIG(listwidget)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(listwidget)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel20supportedDragActionsEv")) {
      taken[15] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#endif  // QT_CONFIG(listwidget)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel7siblingEiiRK11QModelIndex")) {
      taken[16] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel6parentERK11QModelIndex")) {
      taken[17] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel11columnCountERK11QModelIndex")) {
      taken[18] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel11hasChildrenERK11QModelIndex")) {
      taken[19] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel10headerDataEiN2Qt11OrientationEi")) {
      taken[20] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel13setHeaderDataEiN2Qt11OrientationERK8QVarianti")) {
      taken[21] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel11setItemDataERK11QModelIndexRK4QMapIi8QVariantE")) {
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
    if (!std::strcmp(key, "_ZN18QAbstractItemModel13insertColumnsEiiRK11QModelIndex")) {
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
    if (!std::strcmp(key, "_ZN18QAbstractItemModel11moveColumnsERK11QModelIndexiiS2_i")) {
      taken[26] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel9fetchMoreERK11QModelIndex")) {
      taken[27] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel12canFetchMoreERK11QModelIndex")) {
      taken[28] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel5buddyERK11QModelIndex")) {
      taken[29] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel5matchERK11QModelIndexiRK8QVarianti6QFlagsIN2Qt9MatchFlagEE")) {
      taken[30] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel4spanERK11QModelIndex")) {
      taken[31] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel9roleNamesEv")) {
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
#if QT_CONFIG(listwidget)
  //  int QListModel::rowCount(const QModelIndex &parent) const
  int rowCount(const QModelIndex &parent) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQListModelCall0 cuteCall = reinterpret_cast<CuteQListModelCall0>(taken[0]);
      int cuteGiven = cuteCall(this, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QListModel::rowCount(parent);
  }
#endif  // QT_CONFIG(listwidget)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(listwidget)
  //  QModelIndex QListModel::index(int row, int column, const QModelIndex
  //      &parent) const
  QModelIndex index(
      int row,
      int column,
      const QModelIndex &parent) const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQListModelCall1 cuteCall = reinterpret_cast<CuteQListModelCall1>(taken[1]);
      const QModelIndex * cuteGiven = cuteCall(this, row, column, &parent, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QListModel::index(row, column, parent);
  }
#endif  // QT_CONFIG(listwidget)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(listwidget)
  //  QVariant QListModel::data(const QModelIndex &index, int role) const
  QVariant data(const QModelIndex &index, int role) const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQListModelCall2 cuteCall = reinterpret_cast<CuteQListModelCall2>(taken[2]);
      const QVariant * cuteGiven = cuteCall(this, &index, role, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QListModel::data(index, role);
  }
#endif  // QT_CONFIG(listwidget)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(listwidget)
  //  bool QListModel::setData(const QModelIndex &index, const QVariant
  //      &value, int role)
  bool setData(
      const QModelIndex &index,
      const QVariant &value,
      int role) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQListModelCall3 cuteCall = reinterpret_cast<CuteQListModelCall3>(taken[3]);
      bool cuteGiven = cuteCall(this, &index, &value, role, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QListModel::setData(index, value, role);
  }
#endif  // QT_CONFIG(listwidget)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(listwidget)
  //  bool QListModel::clearItemData(const QModelIndex &index)
  bool clearItemData(const QModelIndex &index) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQListModelCall4 cuteCall = reinterpret_cast<CuteQListModelCall4>(taken[4]);
      bool cuteGiven = cuteCall(this, &index, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QListModel::clearItemData(index);
  }
#endif  // QT_CONFIG(listwidget)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(listwidget)
  //  QMap<int, QVariant> QListModel::itemData(const QModelIndex &index)
  //      const
  QMap<int, QVariant> itemData(const QModelIndex &index) const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQListModelCall5 cuteCall = reinterpret_cast<CuteQListModelCall5>(taken[5]);
      const QMap<int, QVariant> * cuteGiven = cuteCall(this, &index, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QListModel::itemData(index);
  }
#endif  // QT_CONFIG(listwidget)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(listwidget)
  //  bool QListModel::insertRows(int row, int count, const QModelIndex
  //      &parent)
  bool insertRows(int row, int count, const QModelIndex &parent) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQListModelCall6 cuteCall = reinterpret_cast<CuteQListModelCall6>(taken[6]);
      bool cuteGiven = cuteCall(this, row, count, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QListModel::insertRows(row, count, parent);
  }
#endif  // QT_CONFIG(listwidget)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(listwidget)
  //  bool QListModel::removeRows(int row, int count, const QModelIndex
  //      &parent)
  bool removeRows(int row, int count, const QModelIndex &parent) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQListModelCall7 cuteCall = reinterpret_cast<CuteQListModelCall7>(taken[7]);
      bool cuteGiven = cuteCall(this, row, count, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QListModel::removeRows(row, count, parent);
  }
#endif  // QT_CONFIG(listwidget)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(listwidget)
  //  bool QListModel::moveRows(const QModelIndex &sourceParent, int
  //      sourceRow, int count, const QModelIndex &destinationParent, int
  //      destinationChild)
  bool moveRows(
      const QModelIndex &sourceParent,
      int sourceRow,
      int count,
      const QModelIndex &destinationParent,
      int destinationChild) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQListModelCall8 cuteCall = reinterpret_cast<CuteQListModelCall8>(taken[8]);
      bool cuteGiven = cuteCall(this, &sourceParent, sourceRow, count, &destinationParent, destinationChild, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QListModel::moveRows(sourceParent, sourceRow, count, destinationParent, destinationChild);
  }
#endif  // QT_CONFIG(listwidget)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(listwidget)
  //  Qt::ItemFlags QListModel::flags(const QModelIndex &index) const
  Qt::ItemFlags flags(const QModelIndex &index) const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQListModelCall9 cuteCall = reinterpret_cast<CuteQListModelCall9>(taken[9]);
      int cuteGiven = cuteCall(this, &index, &cuteHandled);
      if (cuteHandled) return QFlags<Qt::ItemFlag>::fromInt(cuteGiven);
    }
    return QListModel::flags(index);
  }
#endif  // QT_CONFIG(listwidget)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(listwidget)
  //  void QListModel::sort(int column, Qt::SortOrder order)
  void sort(int column, Qt::SortOrder order) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQListModelCall10 cuteCall = reinterpret_cast<CuteQListModelCall10>(taken[10]);
      cuteCall(this, column, static_cast<int>(order), &cuteHandled);
      if (cuteHandled) return;
    }
    QListModel::sort(column, order);
  }
#endif  // QT_CONFIG(listwidget)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(listwidget)
  //  QStringList QListModel::mimeTypes() const
  QStringList mimeTypes() const override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQListModelCall11 cuteCall = reinterpret_cast<CuteQListModelCall11>(taken[11]);
      const QList<QString> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QListModel::mimeTypes();
  }
#endif  // QT_CONFIG(listwidget)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(listwidget)
  //  QMimeData *QListModel::mimeData(const QModelIndexList &indexes) const
  QMimeData *mimeData(const QModelIndexList &indexes) const override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQListModelCall12 cuteCall = reinterpret_cast<CuteQListModelCall12>(taken[12]);
      void * cuteGiven = cuteCall(this, &indexes, &cuteHandled);
      if (cuteHandled) return static_cast<QMimeData *>(cuteGiven);
    }
    return QListModel::mimeData(indexes);
  }
#endif  // QT_CONFIG(listwidget)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(listwidget)
#if QT_CONFIG(draganddrop)
  //  bool QListModel::dropMimeData(const QMimeData *data, Qt::DropAction
  //      action, int row, int column, const QModelIndex &parent)
  bool dropMimeData(
      const QMimeData *data,
      Qt::DropAction action,
      int row,
      int column,
      const QModelIndex &parent) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQListModelCall13 cuteCall = reinterpret_cast<CuteQListModelCall13>(taken[13]);
      bool cuteGiven = cuteCall(this, data, static_cast<int>(action), row, column, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QListModel::dropMimeData(data, action, row, column, parent);
  }
#endif  // QT_CONFIG(draganddrop)
#endif  // QT_CONFIG(listwidget)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(listwidget)
#if QT_CONFIG(draganddrop)
  //  Qt::DropActions QListModel::supportedDropActions() const
  Qt::DropActions supportedDropActions() const override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQListModelCall14 cuteCall = reinterpret_cast<CuteQListModelCall14>(taken[14]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return QFlags<Qt::DropAction>::fromInt(cuteGiven);
    }
    return QListModel::supportedDropActions();
  }
#endif  // QT_CONFIG(draganddrop)
#endif  // QT_CONFIG(listwidget)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(listwidget)
#if QT_CONFIG(draganddrop)
  //  Qt::DropActions QListModel::supportedDragActions() const
  Qt::DropActions supportedDragActions() const override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQListModelCall15 cuteCall = reinterpret_cast<CuteQListModelCall15>(taken[15]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return QFlags<Qt::DropAction>::fromInt(cuteGiven);
    }
    return QListModel::supportedDragActions();
  }
#endif  // QT_CONFIG(draganddrop)
#endif  // QT_CONFIG(listwidget)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QModelIndex QAbstractListModel::sibling(int row, int column, const
  //      QModelIndex &idx) const
  QModelIndex sibling(
      int row,
      int column,
      const QModelIndex &idx) const override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQListModelCall16 cuteCall = reinterpret_cast<CuteQListModelCall16>(taken[16]);
      const QModelIndex * cuteGiven = cuteCall(this, row, column, &idx, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractListModel::sibling(row, column, idx);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QModelIndex QAbstractListModel::parent(const QModelIndex &child)
  //      const
  QModelIndex parent(const QModelIndex &child) const override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQListModelCall17 cuteCall = reinterpret_cast<CuteQListModelCall17>(taken[17]);
      const QModelIndex * cuteGiven = cuteCall(this, &child, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractListModel::parent(child);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  int QAbstractListModel::columnCount(const QModelIndex &parent) const
  int columnCount(const QModelIndex &parent) const override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQListModelCall18 cuteCall = reinterpret_cast<CuteQListModelCall18>(taken[18]);
      int cuteGiven = cuteCall(this, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractListModel::columnCount(parent);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  bool QAbstractListModel::hasChildren(const QModelIndex &parent) const
  bool hasChildren(const QModelIndex &parent) const override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQListModelCall19 cuteCall = reinterpret_cast<CuteQListModelCall19>(taken[19]);
      bool cuteGiven = cuteCall(this, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractListModel::hasChildren(parent);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QVariant QAbstractItemModel::headerData(int section, Qt::Orientation
  //      orientation, int role) const
  QVariant headerData(
      int section,
      Qt::Orientation orientation,
      int role) const override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQListModelCall20 cuteCall = reinterpret_cast<CuteQListModelCall20>(taken[20]);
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
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQListModelCall21 cuteCall = reinterpret_cast<CuteQListModelCall21>(taken[21]);
      bool cuteGiven = cuteCall(this, section, static_cast<int>(orientation), &value, role, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::setHeaderData(section, orientation, value, role);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  bool QAbstractItemModel::setItemData(const QModelIndex &index, const
  //      QMap<int, QVariant> &roles)
  bool setItemData(
      const QModelIndex &index,
      const QMap<int, QVariant> &roles) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQListModelCall22 cuteCall = reinterpret_cast<CuteQListModelCall22>(taken[22]);
      bool cuteGiven = cuteCall(this, &index, &roles, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::setItemData(index, roles);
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
      CuteQListModelCall23 cuteCall = reinterpret_cast<CuteQListModelCall23>(taken[23]);
      bool cuteGiven = cuteCall(this, data, static_cast<int>(action), row, column, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::canDropMimeData(data, action, row, column, parent);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  bool QAbstractItemModel::insertColumns(int column, int count, const
  //      QModelIndex &parent)
  bool insertColumns(
      int column,
      int count,
      const QModelIndex &parent) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQListModelCall24 cuteCall = reinterpret_cast<CuteQListModelCall24>(taken[24]);
      bool cuteGiven = cuteCall(this, column, count, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::insertColumns(column, count, parent);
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
      CuteQListModelCall25 cuteCall = reinterpret_cast<CuteQListModelCall25>(taken[25]);
      bool cuteGiven = cuteCall(this, column, count, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::removeColumns(column, count, parent);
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
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQListModelCall26 cuteCall = reinterpret_cast<CuteQListModelCall26>(taken[26]);
      bool cuteGiven = cuteCall(this, &sourceParent, sourceColumn, count, &destinationParent, destinationChild, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::moveColumns(sourceParent, sourceColumn, count, destinationParent, destinationChild);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  void QAbstractItemModel::fetchMore(const QModelIndex &parent)
  void fetchMore(const QModelIndex &parent) override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQListModelCall27 cuteCall = reinterpret_cast<CuteQListModelCall27>(taken[27]);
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
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQListModelCall28 cuteCall = reinterpret_cast<CuteQListModelCall28>(taken[28]);
      bool cuteGiven = cuteCall(this, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::canFetchMore(parent);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QModelIndex QAbstractItemModel::buddy(const QModelIndex &index) const
  QModelIndex buddy(const QModelIndex &index) const override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQListModelCall29 cuteCall = reinterpret_cast<CuteQListModelCall29>(taken[29]);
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
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQListModelCall30 cuteCall = reinterpret_cast<CuteQListModelCall30>(taken[30]);
      const QList<QModelIndex> * cuteGiven = cuteCall(this, &start, role, &value, hits, static_cast<int>(flags.toInt()), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractItemModel::match(start, role, value, hits, flags);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QSize QAbstractItemModel::span(const QModelIndex &index) const
  QSize span(const QModelIndex &index) const override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQListModelCall31 cuteCall = reinterpret_cast<CuteQListModelCall31>(taken[31]);
      const QSize * cuteGiven = cuteCall(this, &index, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractItemModel::span(index);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QHash<int, QByteArray> QAbstractItemModel::roleNames() const
  QHash<int, QByteArray> roleNames() const override {
    if (taken[32]) {
      int cuteHandled = 0;
      CuteQListModelCall32 cuteCall = reinterpret_cast<CuteQListModelCall32>(taken[32]);
      const QHash<int, QByteArray> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractItemModel::roleNames();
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
      CuteQListModelCall33 cuteCall = reinterpret_cast<CuteQListModelCall33>(taken[33]);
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
      CuteQListModelCall34 cuteCall = reinterpret_cast<CuteQListModelCall34>(taken[34]);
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
      CuteQListModelCall35 cuteCall = reinterpret_cast<CuteQListModelCall35>(taken[35]);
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
      CuteQListModelCall36 cuteCall = reinterpret_cast<CuteQListModelCall36>(taken[36]);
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
      CuteQListModelCall37 cuteCall = reinterpret_cast<CuteQListModelCall37>(taken[37]);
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
      CuteQListModelCall38 cuteCall = reinterpret_cast<CuteQListModelCall38>(taken[38]);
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
      CuteQListModelCall39 cuteCall = reinterpret_cast<CuteQListModelCall39>(taken[39]);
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
      CuteQListModelCall40 cuteCall = reinterpret_cast<CuteQListModelCall40>(taken[40]);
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
      CuteQListModelCall41 cuteCall = reinterpret_cast<CuteQListModelCall41>(taken[41]);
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
      CuteQListModelCall42 cuteCall = reinterpret_cast<CuteQListModelCall42>(taken[42]);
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
      CuteQListModelCall43 cuteCall = reinterpret_cast<CuteQListModelCall43>(taken[43]);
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
    return cuteClassMeta ? cuteClassMeta : QListModel::metaObject();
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
    return QListModel::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QListModel::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK10QListModel10metaObjectEv(
    const QListModel *self) {
  return self->metaObject();
}

//  void *QListModel::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN10QListModel11qt_metacastEPKc(
    QListModel *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QListModel::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN10QListModel11qt_metacallEN11QMetaObject4CallEiPPv(
    QListModel *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QListModel::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN10QListModel2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QListModel::tr(s, c, n));
}

#if QT_CONFIG(draganddrop)
//  QListModel::QListModel(QListWidget *parent)
extern "C" Q_DECL_EXPORT
QListModel *ritual_ZN10QListModelC1EP11QListWidget(QListWidget *parent) {
  return new CuteQListModel(parent);
}
#endif  // QT_CONFIG(draganddrop)

//  QListModel::~QListModel()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QListModelD1Ev(QListModel *self) {
  delete self;
}

//  QListWidget *QListModel::view() const
extern "C" Q_DECL_EXPORT
QListWidget *ritual_ZNK10QListModel4viewEv(const QListModel *self) {
  return self->view();
}

//  void QListModel::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QListModel5clearEv(QListModel *self) {
  self->clear();
}

//  QListWidgetItem *QListModel::at(int row) const
extern "C" Q_DECL_EXPORT
QListWidgetItem *ritual_ZNK10QListModel2atEi(
    const QListModel *self,
    int row) {
  return self->at(row);
}

//  void QListModel::insert(int row, QListWidgetItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QListModel6insertEiP15QListWidgetItem(
    QListModel *self,
    int row,
    QListWidgetItem *item) {
  self->insert(row, item);
}

//  void QListModel::insert(int row, const QStringList &items)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QListModel6insertEiRK5QListI7QStringE(
    QListModel *self,
    int row,
    const QList<QString> *items) {
  self->insert(row, *items);
}

//  void QListModel::remove(QListWidgetItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QListModel6removeEP15QListWidgetItem(
    QListModel *self,
    QListWidgetItem *item) {
  self->remove(item);
}

//  QListWidgetItem *QListModel::take(int row)
extern "C" Q_DECL_EXPORT
QListWidgetItem *ritual_ZN10QListModel4takeEi(QListModel *self, int row) {
  return self->take(row);
}

//  void QListModel::move(int srcRow, int dstRow)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QListModel4moveEii(
    QListModel *self,
    int srcRow,
    int dstRow) {
  self->move(srcRow, dstRow);
}

//  int QListModel::rowCount(const QModelIndex &parent) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10QListModel8rowCountERK11QModelIndex(
    const QListModel *self,
    const QModelIndex *parent) {
  return self->rowCount(*parent);
}

//  QModelIndex QListModel::index(const QListWidgetItem *item) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZNK10QListModel5indexEPK15QListWidgetItem(
    const QListModel *self,
    const QListWidgetItem *item) {
  return new QModelIndex(self->index(item));
}

//  QModelIndex QListModel::index(int row, int column, const QModelIndex
//      &parent) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZNK10QListModel5indexEiiRK11QModelIndex(
    const QListModel *self,
    int row,
    int column,
    const QModelIndex *parent) {
  return new QModelIndex(self->index(row, column, *parent));
}

//  QVariant QListModel::data(const QModelIndex &index, int role) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK10QListModel4dataERK11QModelIndexi(
    const QListModel *self,
    const QModelIndex *index,
    int role) {
  return new QVariant(self->data(*index, role));
}

//  bool QListModel::setData(const QModelIndex &index, const QVariant &value,
//      int role)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10QListModel7setDataERK11QModelIndexRK8QVarianti(
    QListModel *self,
    const QModelIndex *index,
    const QVariant *value,
    int role) {
  return self->setData(*index, *value, role);
}

//  bool QListModel::clearItemData(const QModelIndex &index)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10QListModel13clearItemDataERK11QModelIndex(
    QListModel *self,
    const QModelIndex *index) {
  return self->clearItemData(*index);
}

//  QMap<int, QVariant> QListModel::itemData(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
QMap<int, QVariant> *ritual_ZNK10QListModel8itemDataERK11QModelIndex(
    const QListModel *self,
    const QModelIndex *index) {
  return new QMap<int, QVariant>(self->itemData(*index));
}

//  bool QListModel::insertRows(int row, int count, const QModelIndex
//      &parent)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10QListModel10insertRowsEiiRK11QModelIndex(
    QListModel *self,
    int row,
    int count,
    const QModelIndex *parent) {
  return self->insertRows(row, count, *parent);
}

//  bool QListModel::removeRows(int row, int count, const QModelIndex
//      &parent)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10QListModel10removeRowsEiiRK11QModelIndex(
    QListModel *self,
    int row,
    int count,
    const QModelIndex *parent) {
  return self->removeRows(row, count, *parent);
}

//  bool QListModel::moveRows(const QModelIndex &sourceParent, int sourceRow,
//      int count, const QModelIndex &destinationParent, int
//      destinationChild)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10QListModel8moveRowsERK11QModelIndexiiS2_i(
    QListModel *self,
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

//  Qt::ItemFlags QListModel::flags(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10QListModel5flagsERK11QModelIndex(
    const QListModel *self,
    const QModelIndex *index) {
  return static_cast<int>(self->flags(*index).toInt());
}

//  void QListModel::sort(int column, Qt::SortOrder order)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QListModel4sortEiN2Qt9SortOrderE(
    QListModel *self,
    int column,
    Qt::SortOrder order) {
  self->sort(column, order);
}

//  void QListModel::ensureSorted(int column, Qt::SortOrder order, int start,
//      int end)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QListModel12ensureSortedEiN2Qt9SortOrderEii(
    QListModel *self,
    int column,
    Qt::SortOrder order,
    int start,
    int end) {
  self->ensureSorted(column, order, start, end);
}

//  bool QListModel::itemLessThan(const std::pair<QListWidgetItem *, int>
//      &left, const std::pair<QListWidgetItem *, int> &right)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10QListModel12itemLessThanERKSt4pairIP15QListWidgetItemiES5_(
    const std::pair<QListWidgetItem *, int> *left,
    const std::pair<QListWidgetItem *, int> *right) {
  return QListModel::itemLessThan(*left, *right);
}

//  bool QListModel::itemGreaterThan(const std::pair<QListWidgetItem *, int>
//      &left, const std::pair<QListWidgetItem *, int> &right)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10QListModel15itemGreaterThanERKSt4pairIP15QListWidgetItemiES5_(
    const std::pair<QListWidgetItem *, int> *left,
    const std::pair<QListWidgetItem *, int> *right) {
  return QListModel::itemGreaterThan(*left, *right);
}

//  QList<QListWidgetItem *>::iterator
//      QListModel::sortedInsertionIterator(const QList<QListWidgetItem
//      *>::iterator &begin, const QList<QListWidgetItem *>::iterator &end,
//      Qt::SortOrder order, QListWidgetItem *item)
extern "C" Q_DECL_EXPORT
QList<QListWidgetItem *>::iterator *ritual_ZN10QListModel23sortedInsertionIteratorERKN5QListIP15QListWidgetItemE8iteratorES6_N2Qt9SortOrderES2_(
    const QList<QListWidgetItem *>::iterator *begin,
    const QList<QListWidgetItem *>::iterator *end,
    Qt::SortOrder order,
    QListWidgetItem *item) {
  return new QList<QListWidgetItem *>::iterator(
      QListModel::sortedInsertionIterator(
          *begin,
          *end,
          order,
          item));
}

//  void QListModel::itemChanged(QListWidgetItem *item, const QList<int>
//      &roles)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QListModel11itemChangedEP15QListWidgetItemRK5QListIiE(
    QListModel *self,
    QListWidgetItem *item,
    const QList<int> *roles) {
  self->itemChanged(item, *roles);
}

//  QStringList QListModel::mimeTypes() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK10QListModel9mimeTypesEv(const QListModel *self) {
  return new QList<QString>(self->mimeTypes());
}

//  QMimeData *QListModel::mimeData(const QModelIndexList &indexes) const
extern "C" Q_DECL_EXPORT
QMimeData *ritual_ZNK10QListModel8mimeDataERK5QListI11QModelIndexE(
    const QListModel *self,
    const QList<QModelIndex> *indexes) {
  return self->mimeData(*indexes);
}

#if QT_CONFIG(draganddrop)
//  bool QListModel::dropMimeData(const QMimeData *data, Qt::DropAction
//      action, int row, int column, const QModelIndex &parent)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10QListModel12dropMimeDataEPK9QMimeDataN2Qt10DropActionEiiRK11QModelIndex(
    QListModel *self,
    const QMimeData *data,
    Qt::DropAction action,
    int row,
    int column,
    const QModelIndex *parent) {
  return self->dropMimeData(data, action, row, column, *parent);
}
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
//  Qt::DropActions QListModel::supportedDropActions() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10QListModel20supportedDropActionsEv(const QListModel *self) {
  return static_cast<int>(self->supportedDropActions().toInt());
}
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
//  Qt::DropActions QListModel::supportedDragActions() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10QListModel20supportedDragActionsEv(const QListModel *self) {
  return static_cast<int>(self->supportedDragActions().toInt());
}
#endif  // QT_CONFIG(draganddrop)

//  QMimeData *QListModel::internalMimeData() const
extern "C" Q_DECL_EXPORT
QMimeData *ritual_ZNK10QListModel16internalMimeDataEv(
    const QListModel *self) {
  return self->internalMimeData();
}

//  a Python function taken by a CuteQListModel, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QListModel(QListModel *self, const char *key, void *call) {
  return static_cast<CuteQListModel *>(self)->take(key, call);
}

//  the method list moc wrote for QListModel, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QListModel() {
  return &QListModel::staticMetaObject;
}

//  int QListModel::rowCount(const QModelIndex &parent) const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK10QListModel8rowCountERK11QModelIndex(
    const QListModel *self,
    const QModelIndex *parent) {
  return self->QListModel::rowCount(*parent);
}

//  QModelIndex QListModel::index(int row, int column, const QModelIndex
//      &parent) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_own_ZNK10QListModel5indexEiiRK11QModelIndex(
    const QListModel *self,
    int row,
    int column,
    const QModelIndex *parent) {
  return new QModelIndex(self->QListModel::index(row, column, *parent));
}

//  QVariant QListModel::data(const QModelIndex &index, int role) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZNK10QListModel4dataERK11QModelIndexi(
    const QListModel *self,
    const QModelIndex *index,
    int role) {
  return new QVariant(self->QListModel::data(*index, role));
}

//  bool QListModel::setData(const QModelIndex &index, const QVariant &value,
//      int role)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN10QListModel7setDataERK11QModelIndexRK8QVarianti(
    QListModel *self,
    const QModelIndex *index,
    const QVariant *value,
    int role) {
  return self->QListModel::setData(*index, *value, role);
}

//  bool QListModel::clearItemData(const QModelIndex &index)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN10QListModel13clearItemDataERK11QModelIndex(
    QListModel *self,
    const QModelIndex *index) {
  return self->QListModel::clearItemData(*index);
}

//  bool QListModel::insertRows(int row, int count, const QModelIndex
//      &parent)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN10QListModel10insertRowsEiiRK11QModelIndex(
    QListModel *self,
    int row,
    int count,
    const QModelIndex *parent) {
  return self->QListModel::insertRows(row, count, *parent);
}

//  bool QListModel::removeRows(int row, int count, const QModelIndex
//      &parent)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN10QListModel10removeRowsEiiRK11QModelIndex(
    QListModel *self,
    int row,
    int count,
    const QModelIndex *parent) {
  return self->QListModel::removeRows(row, count, *parent);
}

//  bool QListModel::moveRows(const QModelIndex &sourceParent, int sourceRow,
//      int count, const QModelIndex &destinationParent, int
//      destinationChild)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN10QListModel8moveRowsERK11QModelIndexiiS2_i(
    QListModel *self,
    const QModelIndex *sourceParent,
    int sourceRow,
    int count,
    const QModelIndex *destinationParent,
    int destinationChild) {
  return self->QListModel::moveRows(
      *sourceParent,
      sourceRow,
      count,
      *destinationParent,
      destinationChild);
}

//  Qt::ItemFlags QListModel::flags(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK10QListModel5flagsERK11QModelIndex(
    const QListModel *self,
    const QModelIndex *index) {
  return static_cast<int>(self->QListModel::flags(*index).toInt());
}

//  void QListModel::sort(int column, Qt::SortOrder order)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10QListModel4sortEiN2Qt9SortOrderE(
    QListModel *self,
    int column,
    Qt::SortOrder order) {
  self->QListModel::sort(column, order);
}

#if QT_CONFIG(draganddrop)
//  bool QListModel::dropMimeData(const QMimeData *data, Qt::DropAction
//      action, int row, int column, const QModelIndex &parent)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN10QListModel12dropMimeDataEPK9QMimeDataN2Qt10DropActionEiiRK11QModelIndex(
    QListModel *self,
    const QMimeData *data,
    Qt::DropAction action,
    int row,
    int column,
    const QModelIndex *parent) {
  return self->QListModel::dropMimeData(data, action, row, column, *parent);
}
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
//  Qt::DropActions QListModel::supportedDropActions() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK10QListModel20supportedDropActionsEv(
    const QListModel *self) {
  return static_cast<int>(self->QListModel::supportedDropActions().toInt());
}
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
//  Qt::DropActions QListModel::supportedDragActions() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK10QListModel20supportedDragActionsEv(
    const QListModel *self) {
  return static_cast<int>(self->QListModel::supportedDragActions().toInt());
}
#endif  // QT_CONFIG(draganddrop)

//  a QList<QListWidgetItem *>::iterator a ritual of QListModel gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QListModel__QList_QListWidgetItem_iterator(
    QList<QListWidgetItem *>::iterator *self) {
  delete self;
}

#endif  // QT_CONFIG(listwidget)
#endif  // QT_CONFIG(listwidget)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(listwidget)
#if QT_CONFIG(listwidget)

//  reads the data member QList<QListWidgetItem *> QListModel::items
extern "C" Q_DECL_EXPORT
QList<QListWidgetItem *> *ritual_get_10QListModel5items(QListModel *self) {
  return &self->items;
}

//  writes the data member QList<QListWidgetItem *> QListModel::items
extern "C" Q_DECL_EXPORT
void ritual_set_10QListModel5items(
    QListModel *self,
    const QList<QListWidgetItem *> *value) {
  self->items = *value;
}

//  reads the data member QModelIndexList QListModel::cachedIndexes
extern "C" Q_DECL_EXPORT
QList<QModelIndex> *ritual_get_10QListModel13cachedIndexes(
    QListModel *self) {
  return &self->cachedIndexes;
}

//  writes the data member QModelIndexList QListModel::cachedIndexes
extern "C" Q_DECL_EXPORT
void ritual_set_10QListModel13cachedIndexes(
    QListModel *self,
    const QList<QModelIndex> *value) {
  self->cachedIndexes = *value;
}

#endif  // QT_CONFIG(listwidget)
#endif  // QT_CONFIG(listwidget)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(listwidget)
#if QT_CONFIG(listwidget)

//  QMap<int, QVariant> QListModel::itemData(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
QMap<int, QVariant> *ritual_own_ZNK10QListModel8itemDataERK11QModelIndex(
    const QListModel *self,
    const QModelIndex *index) {
  return new QMap<int, QVariant>(self->QListModel::itemData(*index));
}

//  QStringList QListModel::mimeTypes() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_own_ZNK10QListModel9mimeTypesEv(
    const QListModel *self) {
  return new QList<QString>(self->QListModel::mimeTypes());
}

//  QMimeData *QListModel::mimeData(const QModelIndexList &indexes) const
extern "C" Q_DECL_EXPORT
QMimeData *ritual_own_ZNK10QListModel8mimeDataERK5QListI11QModelIndexE(
    const QListModel *self,
    const QList<QModelIndex> *indexes) {
  return self->QListModel::mimeData(*indexes);
}

#endif  // QT_CONFIG(listwidget)
#endif  // QT_CONFIG(listwidget)
