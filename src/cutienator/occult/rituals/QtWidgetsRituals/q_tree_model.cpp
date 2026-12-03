//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qtreewidget_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-26: moc's output for 'QTreeModel' is pasted in,
//  cut from what the moc of Qt 6.12.0 writes for its header: Qt's library
//  keeps it to itself; added are 3 rituals that lean on what moc writes for
//  a class of the part Qt keeps to itself, whose ritual file carries moc's
//  output, drafted by a copy of the generator that lets those names through.
//  A copy of a meta-object is a second one: 'qobject_cast' between it and
//  Qt's own does not match. Kept as it is when the generator runs again.
#include <QtCore/qglobal.h>
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/6.12.0/QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(treewidget)
#if QT_CONFIG(treewidget)
#include <QtWidgets/6.12.0/QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/6.12.0/QtWidgets/private/qtreewidget_p.h>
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
#include <QtWidgets/QTreeWidgetItem>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qmetatype.h>
#include <QtCore/qtmochelpers.h>
#include <memory>
#include <QtCore/qxptype_traits.h>
#include <QtWidgets/qtreewidget.h>
#include <QtWidgets/qheaderview.h>
#include <QtGui/qpainter.h>
#include <QtCore/qstack.h>
#include <QtCore/qdebug.h>
#include <QtWidgets/private/qtreewidget_p.h>
#include <QtWidgets/private/qwidgetitemdata_p.h>
#include <QtWidgets/private/qtreewidgetitemiterator_p.h>
#include <QtCore/private/qduplicatetracker_p.h>
#include <algorithm>
#include <QtWidgets/private/qtreewidgetitemiterator_p.h>
#include <QtWidgets/qtreewidget.h>
#include <QtWidgets/private/qtreewidget_p.h>
#include <QtWidgets/private/qwidgetitemdata_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/widgets/itemviews/qtreewidget.cpp, line 21, as local:qtreewidget.cpp:QTreeModelLessThan
class QTreeModelLessThan
{
public:
    inline bool operator()(QTreeWidgetItem *i1, QTreeWidgetItem *i2) const
        { return *i1 < *i2; }
};

//  from src/widgets/itemviews/qtreewidget.cpp, line 28, as local:qtreewidget.cpp:QTreeModelGreaterThan
class QTreeModelGreaterThan
{
public:
    inline bool operator()(QTreeWidgetItem *i1, QTreeWidgetItem *i2) const
        { return *i2 < *i1; }
};

//  from QtWidgets__QTreeModel.cpp, line 1, as moc:QTreeModel
#ifndef Q_CONSTINIT
#define Q_CONSTINIT
#endif
QT_WARNING_PUSH
QT_WARNING_DISABLE_DEPRECATED
namespace {
struct qt_meta_tag_ZN10QTreeModelE_t {};
} // unnamed namespace

template <> constexpr inline auto QTreeModel::qt_create_metaobjectdata<qt_meta_tag_ZN10QTreeModelE_t>()
{
    namespace QMC = QtMocConstants;
    QtMocHelpers::StringRefStorage qt_stringData {
        "QTreeModel"
    };

    QtMocHelpers::UintData qt_methods {
    };
    QtMocHelpers::UintData qt_properties {
    };
    QtMocHelpers::UintData qt_enums {
    };
    return QtMocHelpers::metaObjectData<QTreeModel, qt_meta_tag_ZN10QTreeModelE_t>(QMC::MetaObjectFlag{}, qt_stringData,
            qt_methods, qt_properties, qt_enums);
}
Q_CONSTINIT const QMetaObject QTreeModel::staticMetaObject = { {
    QMetaObject::SuperData::link<QAbstractItemModel::staticMetaObject>(),
    qt_staticMetaObjectStaticContent<qt_meta_tag_ZN10QTreeModelE_t>.stringdata,
    qt_staticMetaObjectStaticContent<qt_meta_tag_ZN10QTreeModelE_t>.data,
    qt_static_metacall,
    nullptr,
    qt_staticMetaObjectRelocatingContent<qt_meta_tag_ZN10QTreeModelE_t>.metaTypes,
    nullptr
} };

void QTreeModel::qt_static_metacall(QObject *_o, QMetaObject::Call _c, int _id, void **_a)
{
    auto *_t = static_cast<QTreeModel *>(_o);
    (void)_t;
    (void)_c;
    (void)_id;
    (void)_a;
}

const QMetaObject *QTreeModel::metaObject() const
{
    return QObject::d_ptr->metaObject ? QObject::d_ptr->dynamicMetaObject() : &staticMetaObject;
}

void *QTreeModel::qt_metacast(const char *_clname)
{
    if (!_clname) return nullptr;
    if (!strcmp(_clname, qt_staticMetaObjectStaticContent<qt_meta_tag_ZN10QTreeModelE_t>.strings))
        return static_cast<void*>(this);
    return QAbstractItemModel::qt_metacast(_clname);
}

int QTreeModel::qt_metacall(QMetaObject::Call _c, int _id, void **_a)
{
    _id = QAbstractItemModel::qt_metacall(_c, _id, _a);
    return _id;
}
QT_WARNING_POP

//  from src/widgets/itemviews/qtreewidget.cpp, line 404, as _ZN10QTreeModel10insertRowsEiiRK11QModelIndex
inline bool QTreeModel::insertRows(int row, int count, const QModelIndex &parent)
{
    SkipSorting skipSorting(this);
    if (count < 1 || row < 0 || row > rowCount(parent) || parent.column() > 0)
        return false;

    beginInsertRows(parent, row, row + count - 1);
    QTreeWidgetItem *par = item(parent);
    while (count > 0) {
        QTreeWidgetItem *item = new QTreeWidgetItem();
        item->view = view();
        item->par = par;
        if (par)
            par->children.insert(row++, item);
        else
            rootItem->children.insert(row++, item);
        --count;
    }
    endInsertRows();
    return true;
}

//  from src/widgets/itemviews/qtreewidget.cpp, line 467, as _ZN10QTreeModel10removeRowsEiiRK11QModelIndex
inline bool QTreeModel::removeRows(int row, int count, const QModelIndex &parent) {
    if (count < 1 || row < 0 || (row + count) > rowCount(parent))
        return false;
    QTreeWidgetItem *parentItem = item(parent);
    // if parentItem is valid, begin/end RemoveRows is handled by takeChild below
    if (!parentItem)
        beginRemoveRows(parent, row, row + count - 1);
    for (int i = row + count - 1; i >= row; --i) {
        QTreeWidgetItem *child = parentItem ? parentItem->takeChild(i) : rootItem->children.takeAt(i);
        Q_ASSERT(child);
        child->view = nullptr;
        delete child;
    }
    if (!parentItem)
        endRemoveRows();
    return true;
}

//  from src/widgets/itemviews/qtreewidget.cpp, line 875, as _ZN10QTreeModel10timerEventEP11QTimerEvent
inline void QTreeModel::timerEvent(QTimerEvent *ev)
{
    if (ev->timerId() == sortPendingTimer.timerId()) {
        executePendingSort();
    } else {
        QAbstractItemModel::timerEvent(ev);
    }
}

//  from src/widgets/itemviews/qtreewidget.cpp, line 734, as _ZN10QTreeModel12dropMimeDataEPK9QMimeDataN2Qt10DropActionEiiRK11QModelIndex
inline bool QTreeModel::dropMimeData(const QMimeData *data, Qt::DropAction action,
                              int row, int column, const QModelIndex &parent)
{
    if (row == -1 && column == -1)
        row = rowCount(parent); // append
    return view()->dropMimeData(item(parent), row, data, action);
}

//  from src/widgets/itemviews/qtreewidget.cpp, line 356, as _ZN10QTreeModel13clearItemDataERK11QModelIndex
inline bool QTreeModel::clearItemData(const QModelIndex &index)
{
    if (!checkIndex(index, CheckIndexOption::IndexIsValid))
        return false;
    QTreeWidgetItem *itm = item(index);
    if (!itm)
        return false;
    const auto beginIter = itm->values.at(index.column()).cbegin();
    const auto endIter = itm->values.at(index.column()).cend();
    if (std::all_of(beginIter, endIter, [](const QWidgetItemData& data) -> bool { return !data.value.isValid(); })
        && !itm->d->display.at(index.column()).isValid()) {
        return true; //it's already cleared
    }
    itm->d->display[index.column()] = QVariant();
    itm->values[index.column()].clear();
    emit dataChanged(index, index, QList<int> {});
    return true;
}

//  from src/widgets/itemviews/qtreewidget.cpp, line 430, as _ZN10QTreeModel13insertColumnsEiiRK11QModelIndex
inline bool QTreeModel::insertColumns(int column, int count, const QModelIndex &parent)
{
    SkipSorting skipSorting(this);
    if (count < 1 || column < 0 || column > columnCount(parent) || parent.column() > 0 || !headerItem)
        return false;

    beginInsertColumns(parent, column, column + count - 1);

    int oldCount = columnCount(parent);
    column = qBound(0, column, oldCount);
    headerItem->values.resize(oldCount + count);
    for (int i = oldCount; i < oldCount + count; ++i) {
        headerItem->values[i].append(QWidgetItemData(Qt::DisplayRole, QString::number(i + 1)));
        headerItem->d->display.append(QString::number(i + 1));
    }

    QStack<QTreeWidgetItem*> itemstack;
    itemstack.push(0);
    while (!itemstack.isEmpty()) {
        QTreeWidgetItem *par = itemstack.pop();
        QList<QTreeWidgetItem*> children = par ? par->children : rootItem->children;
        for (int row = 0; row < children.size(); ++row) {
            QTreeWidgetItem *child = children.at(row);
            if (child->children.size())
                itemstack.push(child);
            child->values.insert(column, count, QList<QWidgetItemData>());
        }
    }

    endInsertColumns();
    return true;
}

//  from src/widgets/itemviews/qtreewidget.cpp, line 515, as _ZN10QTreeModel13setHeaderDataEiN2Qt11OrientationERK8QVarianti
inline bool QTreeModel::setHeaderData(int section, Qt::Orientation orientation,
                               const QVariant &value, int role)
{
    if (section < 0 || orientation != Qt::Horizontal || !headerItem || section >= columnCount())
        return false;

    headerItem->setData(section, role, value);
    return true;
}

//  from src/widgets/itemviews/qtreewidget.cpp, line 554, as _ZN10QTreeModel4sortEiN2Qt9SortOrderE
inline void QTreeModel::sort(int column, Qt::SortOrder order)
{
    SkipSorting skipSorting(this);
    sortPendingTimer.stop();

    if (column < 0 || column >= columnCount())
        return;

    //layoutAboutToBeChanged and layoutChanged will be called by sortChildren
    rootItem->sortChildren(column, order, true);
}

//  from src/widgets/itemviews/qtreewidget.cpp, line 344, as _ZN10QTreeModel7setDataERK11QModelIndexRK8QVarianti
inline bool QTreeModel::setData(const QModelIndex &index, const QVariant &value, int role)
{
    if (!index.isValid())
        return false;
    QTreeWidgetItem *itm = item(index);
    if (itm) {
        itm->setData(index.column(), role, value);
        return true;
    }
    return false;
}

//  from src/widgets/itemviews/qtreewidget.cpp, line 493, as _ZNK10QTreeModel10headerDataEiN2Qt11OrientationEi
inline QVariant QTreeModel::headerData(int section, Qt::Orientation orientation, int role) const
{
    if (orientation != Qt::Horizontal)
        return QVariant();

    if (headerItem)
        return headerItem->data(section, role);
    if (role == Qt::DisplayRole)
        return QString::number(section + 1);
    return QVariant();
}

//  from src/widgets/itemviews/qtreewidget.cpp, line 289, as _ZNK10QTreeModel11columnCountERK11QModelIndex
inline int QTreeModel::columnCount(const QModelIndex &index) const
{
    Q_UNUSED(index);
    if (!headerItem)
        return 0;
    return headerItem->columnCount();
}

//  from src/widgets/itemviews/qtreewidget.cpp, line 297, as _ZNK10QTreeModel11hasChildrenERK11QModelIndex
inline bool QTreeModel::hasChildren(const QModelIndex &parent) const
{
    if (!parent.isValid())
        return (rootItem->childCount() > 0);

    QTreeWidgetItem *itm = item(parent);
    if (!itm)
        return false;
    switch (itm->d->policy) {
    case QTreeWidgetItem::ShowIndicator:
        return true;
    case QTreeWidgetItem::DontShowIndicator:
        return false;
    case QTreeWidgetItem::DontShowIndicatorWhenChildless:
        return (itm->childCount() > 0);
    }
    return false;
}

//  from src/widgets/itemviews/qtreewidget.cpp, line 747, as _ZNK10QTreeModel20supportedDragActionsEv
inline Qt::DropActions QTreeModel::supportedDragActions() const
{
#if QT_CONFIG(draganddrop)
    return view()->supportedDragActions();
#else
    return Qt::DropActions(Qt::IgnoreAction);
#endif
}

//  from src/widgets/itemviews/qtreewidget.cpp, line 742, as _ZNK10QTreeModel20supportedDropActionsEv
inline Qt::DropActions QTreeModel::supportedDropActions() const
{
    return view()->supportedDropActions();
}

//  from src/widgets/itemviews/qtreewidget.cpp, line 324, as _ZNK10QTreeModel4dataERK11QModelIndexi
inline QVariant QTreeModel::data(const QModelIndex &index, int role) const
{
    if (!index.isValid())
        return QVariant();
    QTreeWidgetItem *itm = item(index);
    if (itm)
        return itm->data(index.column(), role);
    return QVariant();
}

//  from src/widgets/itemviews/qtreewidget.cpp, line 538, as _ZNK10QTreeModel5flagsERK11QModelIndex
inline Qt::ItemFlags QTreeModel::flags(const QModelIndex &index) const
{
    if (!index.isValid())
        return rootItem->flags();
    QTreeWidgetItem *itm = item(index);
    Q_ASSERT(itm);
    return itm->flags();
}

//  from src/widgets/itemviews/qtreewidget.cpp, line 222, as _ZNK10QTreeModel5indexEiiRK11QModelIndex
inline QModelIndex QTreeModel::index(int row, int column, const QModelIndex &parent) const
{
    executePendingSort();

    int c = columnCount(parent);
    if (row < 0 || column < 0 || column >= c)
        return QModelIndex();

    QTreeWidgetItem *parentItem = parent.isValid() ? item(parent) : rootItem;
    if (parentItem && row < parentItem->childCount()) {
        QTreeWidgetItem *itm = parentItem->child(row);
        if (itm)
            return createIndex(row, column, itm);
        return QModelIndex();
    }

    return QModelIndex();
}

//  from src/widgets/itemviews/qtreewidget.cpp, line 249, as _ZNK10QTreeModel6parentERK11QModelIndex
inline QModelIndex QTreeModel::parent(const QModelIndex &child) const
{
    SkipSorting skipSorting(this); //The reason we don't sort here is that this might be called from a valid QPersistentModelIndex
                                   //We don't want it to become suddenly invalid

    if (!child.isValid())
        return QModelIndex();
    QTreeWidgetItem *itm = static_cast<QTreeWidgetItem *>(child.internalPointer());
    if (!itm || itm == rootItem)
        return QModelIndex();
    QTreeWidgetItem *parent = itm->parent();
    return index(parent, 0);
}

//  from src/widgets/itemviews/qtreewidget.cpp, line 375, as _ZNK10QTreeModel8itemDataERK11QModelIndex
inline QMap<int, QVariant> QTreeModel::itemData(const QModelIndex &index) const
{
    QMap<int, QVariant> roles;
    QTreeWidgetItem *itm = item(index);
    if (itm) {
        int column = index.column();
        if (column < itm->values.size()) {
            for (int i = 0; i < itm->values.at(column).size(); ++i) {
                roles.insert(itm->values.at(column).at(i).role,
                             itm->values.at(column).at(i).value);
            }
        }

        // the two special cases
        QVariant displayValue = itm->data(column, Qt::DisplayRole);
        if (displayValue.isValid())
            roles.insert(Qt::DisplayRole, displayValue);

        QVariant checkValue = itm->data(column, Qt::CheckStateRole);
        if (checkValue.isValid())
            roles.insert(Qt::CheckStateRole, checkValue);
    }
    return roles;
}

//  from src/widgets/itemviews/qtreewidget.cpp, line 715, as _ZNK10QTreeModel8mimeDataERK5QListI11QModelIndexE
inline QMimeData *QTreeModel::mimeData(const QModelIndexList &indexes) const
{
    QList<QTreeWidgetItem *> items;
    std::transform(indexes.begin(), indexes.end(), std::back_inserter(items),
                   [this](const QModelIndex &idx) -> QTreeWidgetItem * { return item(idx); });

    // Ensure we only have one item as an item may have more than
    // one index selected if there is more than one column
    std::sort(items.begin(), items.end());
    items.erase(std::unique(items.begin(), items.end()), items.end());

    // cachedIndexes is a little hack to avoid copying from QModelIndexList to
    // QList<QTreeWidgetItem*> and back again in the view
    cachedIndexes = indexes;
    QMimeData *mimeData = view()->mimeData(items);
    cachedIndexes.clear();
    return mimeData;
}

//  from src/widgets/itemviews/qtreewidget.cpp, line 270, as _ZNK10QTreeModel8rowCountERK11QModelIndex
inline int QTreeModel::rowCount(const QModelIndex &parent) const
{
    if (!parent.isValid())
        return rootItem->childCount();

    QTreeWidgetItem *parentItem = item(parent);
    if (parentItem)
        return parentItem->childCount();
    return 0;
}

//  from src/widgets/itemviews/qtreewidget.cpp, line 702, as _ZNK10QTreeModel9mimeTypesEv
inline QStringList QTreeModel::mimeTypes() const
{
    auto v = view();
    if (v)
        return v->mimeTypes();
    return {};
}

//  from src/widgets/itemviews/qtreewidget.cpp, line 3368, as _ZNK17QTreeModelPrivate24executePendingOperationsEv
inline void QTreeModelPrivate::executePendingOperations() const
{
    q_func()->executePendingSort();
}

//  from src/widgets/itemviews/qtreewidgetitemiterator.cpp, line 297, as _ZN30QTreeWidgetItemIteratorPrivate19ensureValidIteratorEPK15QTreeWidgetItem
inline void QTreeWidgetItemIteratorPrivate::ensureValidIterator(const QTreeWidgetItem *itemToBeRemoved)
{
    Q_Q(QTreeWidgetItemIterator);
    Q_ASSERT(itemToBeRemoved);

    if (!q->current) return;
    QTreeWidgetItem *nextItem = q->current;

    // Do not walk to the ancestor to find the other item if they have the same parent.
    if (nextItem->parent() != itemToBeRemoved->parent()) {
        while (nextItem->parent() && nextItem != itemToBeRemoved) {
            nextItem = nextItem->parent();
        }
    }
    // If the item to be removed is an ancestor of the current iterator item,
    // we need to adjust the iterator.
    if (nextItem == itemToBeRemoved) {
        QTreeWidgetItem *parent = nextItem;
        nextItem = nullptr;
        while (parent && !nextItem) {
            nextItem = nextSibling(parent);
            parent = parent->parent();
        }
        if (nextItem) {
            // Ooooh... Set the iterator to the next valid item
            *q = QTreeWidgetItemIterator(nextItem, q->flags);
            if (!(q->matchesFlags(nextItem))) ++(*q);
        } else {
            // set it to null.
            q->current = nullptr;
            m_parentIndex.clear();
            return;
        }
    }
    if (nextItem->parent() == itemToBeRemoved->parent()) {
        // They have the same parent, i.e. we have to adjust the m_currentIndex member of the iterator
        // if the deleted item is to the left of the nextItem.

        QTreeWidgetItem *par = itemToBeRemoved->parent();   // We know they both have the same parent.
        QTreeWidget *tw = itemToBeRemoved->treeWidget();    // ..and widget
        int indexOfItemToBeRemoved = par ? par->indexOfChild(const_cast<QTreeWidgetItem *>(itemToBeRemoved))
            : tw->indexOfTopLevelItem(const_cast<QTreeWidgetItem *>(itemToBeRemoved));
        int indexOfNextItem = par ? par->indexOfChild(nextItem) : tw->indexOfTopLevelItem(nextItem);

        if (indexOfItemToBeRemoved <= indexOfNextItem) {
            // A sibling to the left of us was deleted, adjust the m_currentIndex member of the iterator.
            // Note that the m_currentIndex will be wrong until the item is actually removed!
            m_currentIndex--;
        }
    }
}

//  from src/widgets/itemviews/qtreewidgetitemiterator.cpp, line 231, as _ZNK30QTreeWidgetItemIteratorPrivate11nextSiblingEPK15QTreeWidgetItem
inline QTreeWidgetItem* QTreeWidgetItemIteratorPrivate::nextSibling(const QTreeWidgetItem* item) const
{
    Q_ASSERT(item);
    QTreeWidgetItem *next = nullptr;
    if (QTreeWidgetItem *par = item->parent()) {
        int i = par->indexOfChild(const_cast<QTreeWidgetItem*>(item));
        next = par->child(i + 1);
    } else {
        QTreeWidget *tw = item->treeWidget();
        int i = tw->indexOfTopLevelItem(const_cast<QTreeWidgetItem*>(item));
        next = tw->topLevelItem(i + 1);
    }
    return next;
}

//  from src/widgets/itemviews/qtreewidget.cpp, line 75, as _ZN10QTreeModelC1EiP11QTreeWidget
inline QTreeModel::QTreeModel(int columns, QTreeWidget *parent)
    : QAbstractItemModel(*new QTreeModelPrivate, parent),
      rootItem(new QTreeWidgetItem),
      headerItem(new QTreeWidgetItem)
{
    rootItem->view = parent;
    rootItem->itemFlags = Qt::ItemIsDropEnabled;
    headerItem->view = parent;
    setColumnCount(columns);
}

//  from src/widgets/itemviews/qtreewidget.cpp, line 105, as _ZN10QTreeModelD1Ev
inline QTreeModel::~QTreeModel()
{
    clear();
    headerItem->view = nullptr;
    delete headerItem;
    rootItem->view = nullptr;
    delete rootItem;
}

//  from src/widgets/itemviews/qtreewidget.cpp, line 120, as _ZN10QTreeModel5clearEv
inline void QTreeModel::clear()
{
    SkipSorting skipSorting(this);
    beginResetModel();
    for (int i = 0; i < rootItem->childCount(); ++i) {
        QTreeWidgetItem *item = rootItem->children.at(i);
        item->par = nullptr;
        item->view = nullptr;
        delete item;
    }
    rootItem->children.clear();
    sortPendingTimer.stop();
    endResetModel();
}

//  from src/widgets/itemviews/qtreewidget.cpp, line 141, as _ZN10QTreeModel14setColumnCountEi
inline void QTreeModel::setColumnCount(int columns)
{
    SkipSorting skipSorting(this);
    if (columns < 0)
        return;
    if (!headerItem) {
        headerItem = new QTreeWidgetItem();
        headerItem->view = view();
    }
    int count = columnCount();
    if (count == columns)
        return;

    if (columns < count) {
        beginRemoveColumns(QModelIndex(), columns, count - 1);
        headerItem->values.resize(columns);
        endRemoveColumns();
    } else {
        beginInsertColumns(QModelIndex(), count, columns - 1);
        headerItem->values.resize(columns);
        for (int i = count; i < columns; ++i) {// insert data without emitting the dataChanged signal
            headerItem->values[i].append(QWidgetItemData(Qt::DisplayRole, QString::number(i + 1)));
            headerItem->d->display.append(QString::number(i + 1));
        }
        endInsertColumns();
    }
}

//  from src/widgets/itemviews/qtreewidget.cpp, line 177, as _ZNK10QTreeModel4itemERK11QModelIndex
inline QTreeWidgetItem *QTreeModel::item(const QModelIndex &index) const
{
    if (!index.isValid())
        return nullptr;
    return static_cast<QTreeWidgetItem*>(index.internalPointer());
}

//  from src/widgets/itemviews/qtreewidget.cpp, line 756, as _ZN10QTreeModel11itemChangedEP15QTreeWidgetItem
inline void QTreeModel::itemChanged(QTreeWidgetItem *item)
{
    if (item->columnCount() <= 0)
        return;
    SkipSorting skipSorting(this); //this is kind of wrong, but not doing this would kill performance
    QModelIndex left = index(item, 0);
    QModelIndex right = index(item, item->columnCount() - 1);
    emit dataChanged(left, right);
}

//  from src/widgets/itemviews/qtreewidget.cpp, line 191, as _ZNK10QTreeModel5indexEPK15QTreeWidgetItemi
inline QModelIndex QTreeModel::index(const QTreeWidgetItem *item, int column) const
{
    executePendingSort();

    if (!item || (item == rootItem))
        return QModelIndex();
    const QTreeWidgetItem *par = item->parent();
    QTreeWidgetItem *itm = const_cast<QTreeWidgetItem*>(item);
    if (!par)
        par = rootItem;
    int row;
    int guess = item->d->rowGuess;
    if (guess >= 0
        && par->children.size() > guess
        && par->children.at(guess) == itm) {
        row = guess;
    } else {
        row = par->children.lastIndexOf(itm);
        itm->d->rowGuess = row;
    }
    return createIndex(row, column, itm);
}

//  from src/widgets/itemviews/qtreewidget.cpp, line 569, as _ZN10QTreeModel12ensureSortedEiN2Qt9SortOrderEiiRK11QModelIndex
inline void QTreeModel::ensureSorted(int column, Qt::SortOrder order,
                              int start, int end, const QModelIndex &parent)
{
    if (isChanging())
        return;

    sortPendingTimer.stop();

    if (column < 0 || column >= columnCount())
        return;

    SkipSorting skipSorting(this);

    QTreeWidgetItem *itm = item(parent);
    if (!itm)
        itm = rootItem;
    QList<QTreeWidgetItem*> lst = itm->children;

    int count = end - start + 1;
    QList<std::pair<QTreeWidgetItem *, int>> sorting(count);
    for (int i = 0; i < count; ++i) {
        sorting[i].first = lst.at(start + i);
        sorting[i].second = start + i;
    }

    const auto compare = (order == Qt::AscendingOrder ? &itemLessThan : &itemGreaterThan);
    std::stable_sort(sorting.begin(), sorting.end(), compare);

    QModelIndexList oldPersistentIndexes;
    QModelIndexList newPersistentIndexes;
    QList<QTreeWidgetItem*>::iterator lit = lst.begin();
    bool changed = false;

    for (int i = 0; i < count; ++i) {
        int oldRow = sorting.at(i).second;

        int tmpitepos = lit - lst.begin();
        QTreeWidgetItem *item = lst.takeAt(oldRow);
        if (tmpitepos > lst.size())
            --tmpitepos;
        lit = lst.begin() + tmpitepos;

        lit = sortedInsertionIterator(lit, lst.end(), order, item);
        int newRow = qMax<qsizetype>(lit - lst.begin(), 0);

        if ((newRow < oldRow) && !(*item < *lst.at(oldRow - 1)) && !(*lst.at(oldRow - 1) < *item ))
            newRow = oldRow;

        lit = lst.insert(lit, item);
        if (newRow != oldRow) {
            // we are going to change the persistent indexes, so we need to prepare
            if (!changed) { // this will only happen once
                changed = true;
                emit layoutAboutToBeChanged({parent}, QAbstractItemModel::VerticalSortHint); // the selection model needs to know
                oldPersistentIndexes = persistentIndexList();
                newPersistentIndexes = oldPersistentIndexes;
            }
            for (int j = i + 1; j < count; ++j) {
                int otherRow = sorting.at(j).second;
                if (oldRow < otherRow && newRow >= otherRow)
                    --sorting[j].second;
                else if (oldRow > otherRow && newRow <= otherRow)
                    ++sorting[j].second;
            }
            for (int k = 0; k < newPersistentIndexes.size(); ++k) {
                QModelIndex pi = newPersistentIndexes.at(k);
                if (pi.parent() != parent)
                    continue;
                int oldPersistentRow = pi.row();
                int newPersistentRow = oldPersistentRow;
                if (oldPersistentRow == oldRow)
                    newPersistentRow = newRow;
                else if (oldRow < oldPersistentRow && newRow >= oldPersistentRow)
                    newPersistentRow = oldPersistentRow - 1;
                else if (oldRow > oldPersistentRow && newRow <= oldPersistentRow)
                    newPersistentRow = oldPersistentRow + 1;
                if (newPersistentRow != oldPersistentRow)
                    newPersistentIndexes[k] = createIndex(newPersistentRow,
                                                          pi.column(), pi.internalPointer());
            }
        }
    }

    if (changed) {
        itm->children = lst;
        changePersistentIndexList(oldPersistentIndexes, newPersistentIndexes);
        emit layoutChanged({parent}, QAbstractItemModel::VerticalSortHint);
    }
}

//  from src/widgets/itemviews/qtreewidget.cpp, line 668, as _ZN10QTreeModel12itemLessThanERKSt4pairIP15QTreeWidgetItemiES5_
inline bool QTreeModel::itemLessThan(const std::pair<QTreeWidgetItem*,int> &left,
                              const std::pair<QTreeWidgetItem*,int> &right)
{
    return *(left.first) < *(right.first);
}

//  from src/widgets/itemviews/qtreewidget.cpp, line 683, as _ZN10QTreeModel15itemGreaterThanERKSt4pairIP15QTreeWidgetItemiES5_
inline bool QTreeModel::itemGreaterThan(const std::pair<QTreeWidgetItem*,int> &left,
                                 const std::pair<QTreeWidgetItem*,int> &right)
{
    return *(right.first) < *(left.first);
}

//  from src/widgets/itemviews/qtreewidget.cpp, line 692, as _ZN10QTreeModel23sortedInsertionIteratorERKN5QListIP15QTreeWidgetItemE8iteratorES6_N2Qt9SortOrderES2_
inline QList<QTreeWidgetItem*>::iterator QTreeModel::sortedInsertionIterator(
    const QList<QTreeWidgetItem*>::iterator &begin,
    const QList<QTreeWidgetItem*>::iterator &end,
    Qt::SortOrder order, QTreeWidgetItem *item)
{
    if (order == Qt::AscendingOrder)
        return std::lower_bound(begin, end, item, QTreeModelLessThan());
    return std::lower_bound(begin, end, item, QTreeModelGreaterThan());
}

//  from src/widgets/itemviews/qtreewidget.cpp, line 710, as _ZNK10QTreeModel16internalMimeDataEv
inline QMimeData *QTreeModel::internalMimeData()  const
{
    return QAbstractItemModel::mimeData(cachedIndexes);
}

//  from src/widgets/itemviews/qtreewidget.cpp, line 91, as _ZN10QTreeModelC1ER17QTreeModelPrivateP11QTreeWidget
inline QTreeModel::QTreeModel(QTreeModelPrivate &dd, QTreeWidget *parent)
    : QAbstractItemModel(dd, parent), rootItem(new QTreeWidgetItem), headerItem(new QTreeWidgetItem)
{
    rootItem->view = parent;
    rootItem->itemFlags = Qt::ItemIsDropEnabled;
    headerItem->view = parent;
}

//  from src/widgets/itemviews/qtreewidget.cpp, line 778, as _ZN10QTreeModel15emitDataChangedEP15QTreeWidgetItemiRK5QListIiE
inline void QTreeModel::emitDataChanged(QTreeWidgetItem *item, int column, const QList<int> &roles)
{
    if (signalsBlocked())
        return;

    if (headerItem == item && column < item->columnCount()) {
        if (column == -1)
            emit headerDataChanged(Qt::Horizontal, 0, columnCount() - 1);
        else
            emit headerDataChanged(Qt::Horizontal, column, column);
        return;
    }

    SkipSorting skipSorting(this); //This is a little bit wrong, but not doing it would kill performance

    QModelIndex bottomRight, topLeft;
    if (column == -1) {
        topLeft = index(item, 0);
        bottomRight = createIndex(topLeft.row(), columnCount() - 1, item);
    } else {
        topLeft = index(item, column);
        bottomRight = topLeft;
    }
    emit dataChanged(topLeft, bottomRight, roles);
}

//  from src/widgets/itemviews/qtreewidget.cpp, line 804, as _ZN10QTreeModel16beginInsertItemsEP15QTreeWidgetItemii
inline void QTreeModel::beginInsertItems(QTreeWidgetItem *parent, int row, int count)
{
    QModelIndex par = index(parent, 0);
    beginInsertRows(par, row, row + count - 1);
}

//  from src/widgets/itemviews/qtreewidget.cpp, line 810, as _ZN10QTreeModel14endInsertItemsEv
inline void QTreeModel::endInsertItems()
{
    endInsertRows();
}

//  from src/widgets/itemviews/qtreewidget.cpp, line 815, as _ZN10QTreeModel16beginRemoveItemsEP15QTreeWidgetItemii
inline void QTreeModel::beginRemoveItems(QTreeWidgetItem *parent, int row, int count)
{
    Q_ASSERT(row >= 0);
    Q_ASSERT(count > 0);
    beginRemoveRows(index(parent, 0), row, row + count - 1);
    if (!parent)
        parent = rootItem;
    // now update the iterators
    for (int i = 0; i < iterators.size(); ++i) {
        for (int j = 0; j < count; j++) {
            QTreeWidgetItem *c = parent->child(row + j);
            iterators[i]->d_func()->ensureValidIterator(c);
        }
    }
}

//  from src/widgets/itemviews/qtreewidget.cpp, line 831, as _ZN10QTreeModel14endRemoveItemsEv
inline void QTreeModel::endRemoveItems()
{
    endRemoveRows();
}

//  from src/widgets/itemviews/qtreewidget.cpp, line 836, as _ZN10QTreeModel9sortItemsEP5QListIP15QTreeWidgetItemEiN2Qt9SortOrderE
inline void QTreeModel::sortItems(QList<QTreeWidgetItem*> *items, int column, Qt::SortOrder order)
{
    // see QTreeViewItem::operator<
    Q_UNUSED(column);
    if (isChanging())
        return;

    // store the original order of indexes
    QList<std::pair<QTreeWidgetItem *, int>> sorting(items->size());
    for (int i = 0; i < sorting.size(); ++i) {
        sorting[i].first = items->at(i);
        sorting[i].second = i;
    }

    // do the sorting
    const auto compare = (order == Qt::AscendingOrder ? &itemLessThan : &itemGreaterThan);
    std::stable_sort(sorting.begin(), sorting.end(), compare);

    QModelIndexList fromList;
    QModelIndexList toList;
    int colCount = columnCount();
    for (int r = 0; r < sorting.size(); ++r) {
        int oldRow = sorting.at(r).second;
        if (oldRow == r)
            continue;
        QTreeWidgetItem *item = sorting.at(r).first;
        items->replace(r, item);
        for (int c = 0; c < colCount; ++c) {
            QModelIndex from = createIndex(oldRow, c, item);
            if (static_cast<QAbstractItemModelPrivate *>(d_ptr.data())->persistent.indexes.contains(from)) {
                QModelIndex to = createIndex(r, c, item);
                fromList << from;
                toList << to;
            }
        }
    }
    changePersistentIndexList(fromList, toList);
}

//  from src/widgets/itemviews/qtreewidget.cpp, line 766, as _ZNK10QTreeModel10isChangingEv
inline bool QTreeModel::isChanging() const
{
    Q_D(const QTreeModel);
    return !d->changes.isEmpty();
}
//  -----------------------------------------------------------------------

//  Only a class built on QTreeModel may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQTreeModel : QTreeModel {
  using QTreeModel::timerEvent;
};

//  A QTreeModel that Python can take functions over in. Every QTreeModel
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(treewidget)
typedef const QModelIndex * (*CuteQTreeModelCall0)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(treewidget)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(treewidget)
typedef const QModelIndex * (*CuteQTreeModelCall1)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(treewidget)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(treewidget)
typedef int (*CuteQTreeModelCall2)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(treewidget)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(treewidget)
typedef int (*CuteQTreeModelCall3)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(treewidget)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(treewidget)
typedef bool (*CuteQTreeModelCall4)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(treewidget)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(treewidget)
typedef const QVariant * (*CuteQTreeModelCall5)(const void *, const QModelIndex *, int, int *);
#endif  // QT_CONFIG(treewidget)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(treewidget)
typedef bool (*CuteQTreeModelCall6)(const void *, const QModelIndex *, const QVariant *, int, int *);
#endif  // QT_CONFIG(treewidget)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(treewidget)
typedef bool (*CuteQTreeModelCall7)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(treewidget)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(treewidget)
typedef const QMap<int, QVariant> * (*CuteQTreeModelCall8)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(treewidget)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(treewidget)
typedef const QVariant * (*CuteQTreeModelCall9)(const void *, int, int, int, int *);
#endif  // QT_CONFIG(treewidget)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(treewidget)
typedef bool (*CuteQTreeModelCall10)(const void *, int, int, const QVariant *, int, int *);
#endif  // QT_CONFIG(treewidget)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(treewidget)
typedef int (*CuteQTreeModelCall11)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(treewidget)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(treewidget)
typedef void (*CuteQTreeModelCall12)(const void *, int, int, int *);
#endif  // QT_CONFIG(treewidget)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(treewidget)
typedef bool (*CuteQTreeModelCall13)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(treewidget)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(treewidget)
typedef bool (*CuteQTreeModelCall14)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(treewidget)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(treewidget)
typedef bool (*CuteQTreeModelCall15)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(treewidget)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(treewidget)
typedef const QList<QString> * (*CuteQTreeModelCall16)(const void *, int *);
#endif  // QT_CONFIG(treewidget)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(treewidget)
typedef void * (*CuteQTreeModelCall17)(const void *, const QList<QModelIndex> *, int *);
#endif  // QT_CONFIG(treewidget)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(treewidget)
typedef bool (*CuteQTreeModelCall18)(const void *, const QMimeData *, int, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(treewidget)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(treewidget)
typedef int (*CuteQTreeModelCall19)(const void *, int *);
#endif  // QT_CONFIG(treewidget)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(treewidget)
typedef int (*CuteQTreeModelCall20)(const void *, int *);
#endif  // QT_CONFIG(treewidget)
#endif  // QT_CONFIG(itemmodel)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(treewidget)
typedef void (*CuteQTreeModelCall21)(const void *, QTimerEvent *, int *);
#endif  // QT_CONFIG(treewidget)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(itemmodel)
typedef const QModelIndex * (*CuteQTreeModelCall22)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQTreeModelCall23)(const void *, const QModelIndex *, const QMap<int, QVariant> *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQTreeModelCall24)(const void *, const QMimeData *, int, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQTreeModelCall25)(const void *, int, int, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQTreeModelCall26)(const void *, const QModelIndex *, int, int, const QModelIndex *, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQTreeModelCall27)(const void *, const QModelIndex *, int, int, const QModelIndex *, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQTreeModelCall28)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQTreeModelCall29)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QModelIndex * (*CuteQTreeModelCall30)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QList<QModelIndex> * (*CuteQTreeModelCall31)(const void *, const QModelIndex *, int, const QVariant *, int, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QSize * (*CuteQTreeModelCall32)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef const QHash<int, QByteArray> * (*CuteQTreeModelCall33)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQTreeModelCall34)(const void *, const QModelIndex *, const QModelRoleDataSpan *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef bool (*CuteQTreeModelCall35)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQTreeModelCall36)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQTreeModelCall37)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQTreeModelCall38)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQTreeModelCall39)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTreeModelCall40)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTreeModelCall41)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTreeModelCall42)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTreeModelCall43)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQTreeModel : public QTreeModel {
public:
  using QTreeModel::QTreeModel;
  void *taken[44] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(treewidget)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel5indexEiiRK11QModelIndex")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(treewidget)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(treewidget)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel6parentERK11QModelIndex")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(treewidget)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(treewidget)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel8rowCountERK11QModelIndex")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(treewidget)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(treewidget)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel11columnCountERK11QModelIndex")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(treewidget)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(treewidget)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel11hasChildrenERK11QModelIndex")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(treewidget)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(treewidget)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel4dataERK11QModelIndexi")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(treewidget)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(treewidget)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel7setDataERK11QModelIndexRK8QVarianti")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(treewidget)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(treewidget)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel13clearItemDataERK11QModelIndex")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(treewidget)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(treewidget)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel8itemDataERK11QModelIndex")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(treewidget)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(treewidget)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel10headerDataEiN2Qt11OrientationEi")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(treewidget)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(treewidget)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel13setHeaderDataEiN2Qt11OrientationERK8QVarianti")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(treewidget)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(treewidget)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel5flagsERK11QModelIndex")) {
      taken[11] = call;
      return true;
    }
#endif  // QT_CONFIG(treewidget)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(treewidget)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel4sortEiN2Qt9SortOrderE")) {
      taken[12] = call;
      return true;
    }
#endif  // QT_CONFIG(treewidget)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(treewidget)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel10insertRowsEiiRK11QModelIndex")) {
      taken[13] = call;
      return true;
    }
#endif  // QT_CONFIG(treewidget)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(treewidget)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel13insertColumnsEiiRK11QModelIndex")) {
      taken[14] = call;
      return true;
    }
#endif  // QT_CONFIG(treewidget)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(treewidget)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel10removeRowsEiiRK11QModelIndex")) {
      taken[15] = call;
      return true;
    }
#endif  // QT_CONFIG(treewidget)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(treewidget)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel9mimeTypesEv")) {
      taken[16] = call;
      return true;
    }
#endif  // QT_CONFIG(treewidget)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(treewidget)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel8mimeDataERK5QListI11QModelIndexE")) {
      taken[17] = call;
      return true;
    }
#endif  // QT_CONFIG(treewidget)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(treewidget)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel12dropMimeDataEPK9QMimeDataN2Qt10DropActionEiiRK11QModelIndex")) {
      taken[18] = call;
      return true;
    }
#endif  // QT_CONFIG(treewidget)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(treewidget)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel20supportedDropActionsEv")) {
      taken[19] = call;
      return true;
    }
#endif  // QT_CONFIG(treewidget)
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(treewidget)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel20supportedDragActionsEv")) {
      taken[20] = call;
      return true;
    }
#endif  // QT_CONFIG(treewidget)
#endif  // QT_CONFIG(itemmodel)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(treewidget)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[21] = call;
      return true;
    }
#endif  // QT_CONFIG(treewidget)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel7siblingEiiRK11QModelIndex")) {
      taken[22] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel11setItemDataERK11QModelIndexRK4QMapIi8QVariantE")) {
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
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel5buddyERK11QModelIndex")) {
      taken[30] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel5matchERK11QModelIndexiRK8QVarianti6QFlagsIN2Qt9MatchFlagEE")) {
      taken[31] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel4spanERK11QModelIndex")) {
      taken[32] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel9roleNamesEv")) {
      taken[33] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZNK18QAbstractItemModel9multiDataERK11QModelIndex18QModelRoleDataSpan")) {
      taken[34] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel6submitEv")) {
      taken[35] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel6revertEv")) {
      taken[36] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN18QAbstractItemModel17resetInternalDataEv")) {
      taken[37] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[38] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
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
#if QT_CONFIG(treewidget)
  //  QModelIndex QTreeModel::index(int row, int column, const QModelIndex
  //      &parent) const
  QModelIndex index(
      int row,
      int column,
      const QModelIndex &parent) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQTreeModelCall0 cuteCall = reinterpret_cast<CuteQTreeModelCall0>(taken[0]);
      const QModelIndex * cuteGiven = cuteCall(this, row, column, &parent, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QTreeModel::index(row, column, parent);
  }
#endif  // QT_CONFIG(treewidget)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(treewidget)
  //  QModelIndex QTreeModel::parent(const QModelIndex &child) const
  QModelIndex parent(const QModelIndex &child) const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQTreeModelCall1 cuteCall = reinterpret_cast<CuteQTreeModelCall1>(taken[1]);
      const QModelIndex * cuteGiven = cuteCall(this, &child, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QTreeModel::parent(child);
  }
#endif  // QT_CONFIG(treewidget)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(treewidget)
  //  int QTreeModel::rowCount(const QModelIndex &parent) const
  int rowCount(const QModelIndex &parent) const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQTreeModelCall2 cuteCall = reinterpret_cast<CuteQTreeModelCall2>(taken[2]);
      int cuteGiven = cuteCall(this, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QTreeModel::rowCount(parent);
  }
#endif  // QT_CONFIG(treewidget)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(treewidget)
  //  int QTreeModel::columnCount(const QModelIndex &parent) const
  int columnCount(const QModelIndex &parent) const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQTreeModelCall3 cuteCall = reinterpret_cast<CuteQTreeModelCall3>(taken[3]);
      int cuteGiven = cuteCall(this, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QTreeModel::columnCount(parent);
  }
#endif  // QT_CONFIG(treewidget)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(treewidget)
  //  bool QTreeModel::hasChildren(const QModelIndex &parent) const
  bool hasChildren(const QModelIndex &parent) const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQTreeModelCall4 cuteCall = reinterpret_cast<CuteQTreeModelCall4>(taken[4]);
      bool cuteGiven = cuteCall(this, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QTreeModel::hasChildren(parent);
  }
#endif  // QT_CONFIG(treewidget)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(treewidget)
  //  QVariant QTreeModel::data(const QModelIndex &index, int role) const
  QVariant data(const QModelIndex &index, int role) const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQTreeModelCall5 cuteCall = reinterpret_cast<CuteQTreeModelCall5>(taken[5]);
      const QVariant * cuteGiven = cuteCall(this, &index, role, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QTreeModel::data(index, role);
  }
#endif  // QT_CONFIG(treewidget)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(treewidget)
  //  bool QTreeModel::setData(const QModelIndex &index, const QVariant
  //      &value, int role)
  bool setData(
      const QModelIndex &index,
      const QVariant &value,
      int role) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQTreeModelCall6 cuteCall = reinterpret_cast<CuteQTreeModelCall6>(taken[6]);
      bool cuteGiven = cuteCall(this, &index, &value, role, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QTreeModel::setData(index, value, role);
  }
#endif  // QT_CONFIG(treewidget)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(treewidget)
  //  bool QTreeModel::clearItemData(const QModelIndex &index)
  bool clearItemData(const QModelIndex &index) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQTreeModelCall7 cuteCall = reinterpret_cast<CuteQTreeModelCall7>(taken[7]);
      bool cuteGiven = cuteCall(this, &index, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QTreeModel::clearItemData(index);
  }
#endif  // QT_CONFIG(treewidget)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(treewidget)
  //  QMap<int, QVariant> QTreeModel::itemData(const QModelIndex &index)
  //      const
  QMap<int, QVariant> itemData(const QModelIndex &index) const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQTreeModelCall8 cuteCall = reinterpret_cast<CuteQTreeModelCall8>(taken[8]);
      const QMap<int, QVariant> * cuteGiven = cuteCall(this, &index, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QTreeModel::itemData(index);
  }
#endif  // QT_CONFIG(treewidget)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(treewidget)
  //  QVariant QTreeModel::headerData(int section, Qt::Orientation
  //      orientation, int role) const
  QVariant headerData(
      int section,
      Qt::Orientation orientation,
      int role) const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQTreeModelCall9 cuteCall = reinterpret_cast<CuteQTreeModelCall9>(taken[9]);
      const QVariant * cuteGiven = cuteCall(this, section, static_cast<int>(orientation), role, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QTreeModel::headerData(section, orientation, role);
  }
#endif  // QT_CONFIG(treewidget)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(treewidget)
  //  bool QTreeModel::setHeaderData(int section, Qt::Orientation
  //      orientation, const QVariant &value, int role)
  bool setHeaderData(
      int section,
      Qt::Orientation orientation,
      const QVariant &value,
      int role) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQTreeModelCall10 cuteCall = reinterpret_cast<CuteQTreeModelCall10>(taken[10]);
      bool cuteGiven = cuteCall(this, section, static_cast<int>(orientation), &value, role, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QTreeModel::setHeaderData(section, orientation, value, role);
  }
#endif  // QT_CONFIG(treewidget)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(treewidget)
  //  Qt::ItemFlags QTreeModel::flags(const QModelIndex &index) const
  Qt::ItemFlags flags(const QModelIndex &index) const override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQTreeModelCall11 cuteCall = reinterpret_cast<CuteQTreeModelCall11>(taken[11]);
      int cuteGiven = cuteCall(this, &index, &cuteHandled);
      if (cuteHandled) return QFlags<Qt::ItemFlag>::fromInt(cuteGiven);
    }
    return QTreeModel::flags(index);
  }
#endif  // QT_CONFIG(treewidget)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(treewidget)
  //  void QTreeModel::sort(int column, Qt::SortOrder order)
  void sort(int column, Qt::SortOrder order) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQTreeModelCall12 cuteCall = reinterpret_cast<CuteQTreeModelCall12>(taken[12]);
      cuteCall(this, column, static_cast<int>(order), &cuteHandled);
      if (cuteHandled) return;
    }
    QTreeModel::sort(column, order);
  }
#endif  // QT_CONFIG(treewidget)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(treewidget)
  //  bool QTreeModel::insertRows(int row, int count, const QModelIndex
  //      &a2)
  bool insertRows(int row, int count, const QModelIndex &a2) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQTreeModelCall13 cuteCall = reinterpret_cast<CuteQTreeModelCall13>(taken[13]);
      bool cuteGiven = cuteCall(this, row, count, &a2, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QTreeModel::insertRows(row, count, a2);
  }
#endif  // QT_CONFIG(treewidget)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(treewidget)
  //  bool QTreeModel::insertColumns(int column, int count, const
  //      QModelIndex &a2)
  bool insertColumns(int column, int count, const QModelIndex &a2) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQTreeModelCall14 cuteCall = reinterpret_cast<CuteQTreeModelCall14>(taken[14]);
      bool cuteGiven = cuteCall(this, column, count, &a2, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QTreeModel::insertColumns(column, count, a2);
  }
#endif  // QT_CONFIG(treewidget)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(treewidget)
  //  bool QTreeModel::removeRows(int row, int count, const QModelIndex
  //      &parent)
  bool removeRows(int row, int count, const QModelIndex &parent) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQTreeModelCall15 cuteCall = reinterpret_cast<CuteQTreeModelCall15>(taken[15]);
      bool cuteGiven = cuteCall(this, row, count, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QTreeModel::removeRows(row, count, parent);
  }
#endif  // QT_CONFIG(treewidget)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(treewidget)
  //  QStringList QTreeModel::mimeTypes() const
  QStringList mimeTypes() const override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQTreeModelCall16 cuteCall = reinterpret_cast<CuteQTreeModelCall16>(taken[16]);
      const QList<QString> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QTreeModel::mimeTypes();
  }
#endif  // QT_CONFIG(treewidget)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(treewidget)
  //  QMimeData *QTreeModel::mimeData(const QModelIndexList &indexes) const
  QMimeData *mimeData(const QModelIndexList &indexes) const override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQTreeModelCall17 cuteCall = reinterpret_cast<CuteQTreeModelCall17>(taken[17]);
      void * cuteGiven = cuteCall(this, &indexes, &cuteHandled);
      if (cuteHandled) return static_cast<QMimeData *>(cuteGiven);
    }
    return QTreeModel::mimeData(indexes);
  }
#endif  // QT_CONFIG(treewidget)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(treewidget)
  //  bool QTreeModel::dropMimeData(const QMimeData *data, Qt::DropAction
  //      action, int row, int column, const QModelIndex &parent)
  bool dropMimeData(
      const QMimeData *data,
      Qt::DropAction action,
      int row,
      int column,
      const QModelIndex &parent) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQTreeModelCall18 cuteCall = reinterpret_cast<CuteQTreeModelCall18>(taken[18]);
      bool cuteGiven = cuteCall(this, data, static_cast<int>(action), row, column, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QTreeModel::dropMimeData(data, action, row, column, parent);
  }
#endif  // QT_CONFIG(treewidget)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(treewidget)
  //  Qt::DropActions QTreeModel::supportedDropActions() const
  Qt::DropActions supportedDropActions() const override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQTreeModelCall19 cuteCall = reinterpret_cast<CuteQTreeModelCall19>(taken[19]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return QFlags<Qt::DropAction>::fromInt(cuteGiven);
    }
    return QTreeModel::supportedDropActions();
  }
#endif  // QT_CONFIG(treewidget)
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(treewidget)
  //  Qt::DropActions QTreeModel::supportedDragActions() const
  Qt::DropActions supportedDragActions() const override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQTreeModelCall20 cuteCall = reinterpret_cast<CuteQTreeModelCall20>(taken[20]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return QFlags<Qt::DropAction>::fromInt(cuteGiven);
    }
    return QTreeModel::supportedDragActions();
  }
#endif  // QT_CONFIG(treewidget)
#endif  // QT_CONFIG(itemmodel)

#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(treewidget)
  //  void QTreeModel::timerEvent(QTimerEvent *a0)
  void timerEvent(QTimerEvent *a0) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQTreeModelCall21 cuteCall = reinterpret_cast<CuteQTreeModelCall21>(taken[21]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QTreeModel::timerEvent(a0);
  }
#endif  // QT_CONFIG(treewidget)
#endif  // !defined(QT_NO_QOBJECT)

#if QT_CONFIG(itemmodel)
  //  QModelIndex QAbstractItemModel::sibling(int row, int column, const
  //      QModelIndex &idx) const
  QModelIndex sibling(
      int row,
      int column,
      const QModelIndex &idx) const override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQTreeModelCall22 cuteCall = reinterpret_cast<CuteQTreeModelCall22>(taken[22]);
      const QModelIndex * cuteGiven = cuteCall(this, row, column, &idx, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractItemModel::sibling(row, column, idx);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  bool QAbstractItemModel::setItemData(const QModelIndex &index, const
  //      QMap<int, QVariant> &roles)
  bool setItemData(
      const QModelIndex &index,
      const QMap<int, QVariant> &roles) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQTreeModelCall23 cuteCall = reinterpret_cast<CuteQTreeModelCall23>(taken[23]);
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
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQTreeModelCall24 cuteCall = reinterpret_cast<CuteQTreeModelCall24>(taken[24]);
      bool cuteGiven = cuteCall(this, data, static_cast<int>(action), row, column, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::canDropMimeData(data, action, row, column, parent);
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
      CuteQTreeModelCall25 cuteCall = reinterpret_cast<CuteQTreeModelCall25>(taken[25]);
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
      CuteQTreeModelCall26 cuteCall = reinterpret_cast<CuteQTreeModelCall26>(taken[26]);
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
      CuteQTreeModelCall27 cuteCall = reinterpret_cast<CuteQTreeModelCall27>(taken[27]);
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
      CuteQTreeModelCall28 cuteCall = reinterpret_cast<CuteQTreeModelCall28>(taken[28]);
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
      CuteQTreeModelCall29 cuteCall = reinterpret_cast<CuteQTreeModelCall29>(taken[29]);
      bool cuteGiven = cuteCall(this, &parent, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::canFetchMore(parent);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QModelIndex QAbstractItemModel::buddy(const QModelIndex &index) const
  QModelIndex buddy(const QModelIndex &index) const override {
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQTreeModelCall30 cuteCall = reinterpret_cast<CuteQTreeModelCall30>(taken[30]);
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
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQTreeModelCall31 cuteCall = reinterpret_cast<CuteQTreeModelCall31>(taken[31]);
      const QList<QModelIndex> * cuteGiven = cuteCall(this, &start, role, &value, hits, static_cast<int>(flags.toInt()), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractItemModel::match(start, role, value, hits, flags);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QSize QAbstractItemModel::span(const QModelIndex &index) const
  QSize span(const QModelIndex &index) const override {
    if (taken[32]) {
      int cuteHandled = 0;
      CuteQTreeModelCall32 cuteCall = reinterpret_cast<CuteQTreeModelCall32>(taken[32]);
      const QSize * cuteGiven = cuteCall(this, &index, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractItemModel::span(index);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  QHash<int, QByteArray> QAbstractItemModel::roleNames() const
  QHash<int, QByteArray> roleNames() const override {
    if (taken[33]) {
      int cuteHandled = 0;
      CuteQTreeModelCall33 cuteCall = reinterpret_cast<CuteQTreeModelCall33>(taken[33]);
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
    if (taken[34]) {
      int cuteHandled = 0;
      CuteQTreeModelCall34 cuteCall = reinterpret_cast<CuteQTreeModelCall34>(taken[34]);
      cuteCall(this, &index, &roleDataSpan, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemModel::multiData(index, roleDataSpan);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  bool QAbstractItemModel::submit()
  bool submit() override {
    if (taken[35]) {
      int cuteHandled = 0;
      CuteQTreeModelCall35 cuteCall = reinterpret_cast<CuteQTreeModelCall35>(taken[35]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemModel::submit();
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  void QAbstractItemModel::revert()
  void revert() override {
    if (taken[36]) {
      int cuteHandled = 0;
      CuteQTreeModelCall36 cuteCall = reinterpret_cast<CuteQTreeModelCall36>(taken[36]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemModel::revert();
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  void QAbstractItemModel::resetInternalData()
  void resetInternalData() override {
    if (taken[37]) {
      int cuteHandled = 0;
      CuteQTreeModelCall37 cuteCall = reinterpret_cast<CuteQTreeModelCall37>(taken[37]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemModel::resetInternalData();
  }
#endif  // QT_CONFIG(itemmodel)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[38]) {
      int cuteHandled = 0;
      CuteQTreeModelCall38 cuteCall = reinterpret_cast<CuteQTreeModelCall38>(taken[38]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[39]) {
      int cuteHandled = 0;
      CuteQTreeModelCall39 cuteCall = reinterpret_cast<CuteQTreeModelCall39>(taken[39]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[40]) {
      int cuteHandled = 0;
      CuteQTreeModelCall40 cuteCall = reinterpret_cast<CuteQTreeModelCall40>(taken[40]);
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
      CuteQTreeModelCall41 cuteCall = reinterpret_cast<CuteQTreeModelCall41>(taken[41]);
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
      CuteQTreeModelCall42 cuteCall = reinterpret_cast<CuteQTreeModelCall42>(taken[42]);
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
      CuteQTreeModelCall43 cuteCall = reinterpret_cast<CuteQTreeModelCall43>(taken[43]);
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
    return cuteClassMeta ? cuteClassMeta : QTreeModel::metaObject();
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
    return QTreeModel::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QTreeModel::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK10QTreeModel10metaObjectEv(
    const QTreeModel *self) {
  return self->metaObject();
}

//  void *QTreeModel::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN10QTreeModel11qt_metacastEPKc(
    QTreeModel *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QTreeModel::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN10QTreeModel11qt_metacallEN11QMetaObject4CallEiPPv(
    QTreeModel *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QTreeModel::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN10QTreeModel2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QTreeModel::tr(s, c, n));
}

//  QTreeModel::QTreeModel(int columns, QTreeWidget *parent)
extern "C" Q_DECL_EXPORT
QTreeModel *ritual_ZN10QTreeModelC1EiP11QTreeWidget(
    int columns,
    QTreeWidget *parent) {
  return new CuteQTreeModel(columns, parent);
}

//  QTreeModel::~QTreeModel()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTreeModelD1Ev(QTreeModel *self) {
  delete self;
}

//  QTreeWidget *QTreeModel::view() const
extern "C" Q_DECL_EXPORT
QTreeWidget *ritual_ZNK10QTreeModel4viewEv(const QTreeModel *self) {
  return self->view();
}

//  void QTreeModel::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTreeModel5clearEv(QTreeModel *self) {
  self->clear();
}

//  void QTreeModel::setColumnCount(int columns)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTreeModel14setColumnCountEi(QTreeModel *self, int columns) {
  self->setColumnCount(columns);
}

//  QTreeWidgetItem *QTreeModel::item(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
QTreeWidgetItem *ritual_ZNK10QTreeModel4itemERK11QModelIndex(
    const QTreeModel *self,
    const QModelIndex *index) {
  return self->item(*index);
}

//  void QTreeModel::itemChanged(QTreeWidgetItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTreeModel11itemChangedEP15QTreeWidgetItem(
    QTreeModel *self,
    QTreeWidgetItem *item) {
  self->itemChanged(item);
}

//  QModelIndex QTreeModel::index(const QTreeWidgetItem *item, int column)
//      const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZNK10QTreeModel5indexEPK15QTreeWidgetItemi(
    const QTreeModel *self,
    const QTreeWidgetItem *item,
    int column) {
  return new QModelIndex(self->index(item, column));
}

//  QModelIndex QTreeModel::index(int row, int column, const QModelIndex
//      &parent) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZNK10QTreeModel5indexEiiRK11QModelIndex(
    const QTreeModel *self,
    int row,
    int column,
    const QModelIndex *parent) {
  return new QModelIndex(self->index(row, column, *parent));
}

//  QModelIndex QTreeModel::parent(const QModelIndex &child) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZNK10QTreeModel6parentERK11QModelIndex(
    const QTreeModel *self,
    const QModelIndex *child) {
  return new QModelIndex(self->parent(*child));
}

//  int QTreeModel::rowCount(const QModelIndex &parent) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10QTreeModel8rowCountERK11QModelIndex(
    const QTreeModel *self,
    const QModelIndex *parent) {
  return self->rowCount(*parent);
}

//  int QTreeModel::columnCount(const QModelIndex &parent) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10QTreeModel11columnCountERK11QModelIndex(
    const QTreeModel *self,
    const QModelIndex *parent) {
  return self->columnCount(*parent);
}

//  bool QTreeModel::hasChildren(const QModelIndex &parent) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QTreeModel11hasChildrenERK11QModelIndex(
    const QTreeModel *self,
    const QModelIndex *parent) {
  return self->hasChildren(*parent);
}

//  QVariant QTreeModel::data(const QModelIndex &index, int role) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK10QTreeModel4dataERK11QModelIndexi(
    const QTreeModel *self,
    const QModelIndex *index,
    int role) {
  return new QVariant(self->data(*index, role));
}

//  bool QTreeModel::setData(const QModelIndex &index, const QVariant &value,
//      int role)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10QTreeModel7setDataERK11QModelIndexRK8QVarianti(
    QTreeModel *self,
    const QModelIndex *index,
    const QVariant *value,
    int role) {
  return self->setData(*index, *value, role);
}

//  bool QTreeModel::clearItemData(const QModelIndex &index)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10QTreeModel13clearItemDataERK11QModelIndex(
    QTreeModel *self,
    const QModelIndex *index) {
  return self->clearItemData(*index);
}

//  QMap<int, QVariant> QTreeModel::itemData(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
QMap<int, QVariant> *ritual_ZNK10QTreeModel8itemDataERK11QModelIndex(
    const QTreeModel *self,
    const QModelIndex *index) {
  return new QMap<int, QVariant>(self->itemData(*index));
}

//  QVariant QTreeModel::headerData(int section, Qt::Orientation orientation,
//      int role) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK10QTreeModel10headerDataEiN2Qt11OrientationEi(
    const QTreeModel *self,
    int section,
    Qt::Orientation orientation,
    int role) {
  return new QVariant(self->headerData(section, orientation, role));
}

//  bool QTreeModel::setHeaderData(int section, Qt::Orientation orientation,
//      const QVariant &value, int role)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10QTreeModel13setHeaderDataEiN2Qt11OrientationERK8QVarianti(
    QTreeModel *self,
    int section,
    Qt::Orientation orientation,
    const QVariant *value,
    int role) {
  return self->setHeaderData(section, orientation, *value, role);
}

//  Qt::ItemFlags QTreeModel::flags(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10QTreeModel5flagsERK11QModelIndex(
    const QTreeModel *self,
    const QModelIndex *index) {
  return static_cast<int>(self->flags(*index).toInt());
}

//  void QTreeModel::sort(int column, Qt::SortOrder order)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTreeModel4sortEiN2Qt9SortOrderE(
    QTreeModel *self,
    int column,
    Qt::SortOrder order) {
  self->sort(column, order);
}

//  void QTreeModel::ensureSorted(int column, Qt::SortOrder order, int start,
//      int end, const QModelIndex &parent)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTreeModel12ensureSortedEiN2Qt9SortOrderEiiRK11QModelIndex(
    QTreeModel *self,
    int column,
    Qt::SortOrder order,
    int start,
    int end,
    const QModelIndex *parent) {
  self->ensureSorted(column, order, start, end, *parent);
}

//  bool QTreeModel::itemLessThan(const std::pair<QTreeWidgetItem *, int>
//      &left, const std::pair<QTreeWidgetItem *, int> &right)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10QTreeModel12itemLessThanERKSt4pairIP15QTreeWidgetItemiES5_(
    const std::pair<QTreeWidgetItem *, int> *left,
    const std::pair<QTreeWidgetItem *, int> *right) {
  return QTreeModel::itemLessThan(*left, *right);
}

//  bool QTreeModel::itemGreaterThan(const std::pair<QTreeWidgetItem *, int>
//      &left, const std::pair<QTreeWidgetItem *, int> &right)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10QTreeModel15itemGreaterThanERKSt4pairIP15QTreeWidgetItemiES5_(
    const std::pair<QTreeWidgetItem *, int> *left,
    const std::pair<QTreeWidgetItem *, int> *right) {
  return QTreeModel::itemGreaterThan(*left, *right);
}

//  QList<QTreeWidgetItem *>::iterator
//      QTreeModel::sortedInsertionIterator(const QList<QTreeWidgetItem
//      *>::iterator &begin, const QList<QTreeWidgetItem *>::iterator &end,
//      Qt::SortOrder order, QTreeWidgetItem *item)
extern "C" Q_DECL_EXPORT
QList<QTreeWidgetItem *>::iterator *ritual_ZN10QTreeModel23sortedInsertionIteratorERKN5QListIP15QTreeWidgetItemE8iteratorES6_N2Qt9SortOrderES2_(
    const QList<QTreeWidgetItem *>::iterator *begin,
    const QList<QTreeWidgetItem *>::iterator *end,
    Qt::SortOrder order,
    QTreeWidgetItem *item) {
  return new QList<QTreeWidgetItem *>::iterator(
      QTreeModel::sortedInsertionIterator(
          *begin,
          *end,
          order,
          item));
}

//  bool QTreeModel::insertRows(int row, int count, const QModelIndex &a2)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10QTreeModel10insertRowsEiiRK11QModelIndex(
    QTreeModel *self,
    int row,
    int count,
    const QModelIndex *a2) {
  return self->insertRows(row, count, *a2);
}

//  bool QTreeModel::insertColumns(int column, int count, const QModelIndex
//      &a2)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10QTreeModel13insertColumnsEiiRK11QModelIndex(
    QTreeModel *self,
    int column,
    int count,
    const QModelIndex *a2) {
  return self->insertColumns(column, count, *a2);
}

//  bool QTreeModel::removeRows(int row, int count, const QModelIndex
//      &parent)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10QTreeModel10removeRowsEiiRK11QModelIndex(
    QTreeModel *self,
    int row,
    int count,
    const QModelIndex *parent) {
  return self->removeRows(row, count, *parent);
}

//  QStringList QTreeModel::mimeTypes() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK10QTreeModel9mimeTypesEv(const QTreeModel *self) {
  return new QList<QString>(self->mimeTypes());
}

//  QMimeData *QTreeModel::mimeData(const QModelIndexList &indexes) const
extern "C" Q_DECL_EXPORT
QMimeData *ritual_ZNK10QTreeModel8mimeDataERK5QListI11QModelIndexE(
    const QTreeModel *self,
    const QList<QModelIndex> *indexes) {
  return self->mimeData(*indexes);
}

//  bool QTreeModel::dropMimeData(const QMimeData *data, Qt::DropAction
//      action, int row, int column, const QModelIndex &parent)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10QTreeModel12dropMimeDataEPK9QMimeDataN2Qt10DropActionEiiRK11QModelIndex(
    QTreeModel *self,
    const QMimeData *data,
    Qt::DropAction action,
    int row,
    int column,
    const QModelIndex *parent) {
  return self->dropMimeData(data, action, row, column, *parent);
}

//  Qt::DropActions QTreeModel::supportedDropActions() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10QTreeModel20supportedDropActionsEv(const QTreeModel *self) {
  return static_cast<int>(self->supportedDropActions().toInt());
}

//  Qt::DropActions QTreeModel::supportedDragActions() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10QTreeModel20supportedDragActionsEv(const QTreeModel *self) {
  return static_cast<int>(self->supportedDragActions().toInt());
}

//  QMimeData *QTreeModel::internalMimeData() const
extern "C" Q_DECL_EXPORT
QMimeData *ritual_ZNK10QTreeModel16internalMimeDataEv(
    const QTreeModel *self) {
  return self->internalMimeData();
}

//  QModelIndex QTreeModel::createIndexFromItem(int row, int col,
//      QTreeWidgetItem *item) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZNK10QTreeModel19createIndexFromItemEiiP15QTreeWidgetItem(
    const QTreeModel *self,
    int row,
    int col,
    QTreeWidgetItem *item) {
  return new QModelIndex(self->createIndexFromItem(row, col, item));
}

//  QTreeModel::QTreeModel(QTreeModelPrivate &a0, QTreeWidget *parent)
extern "C" Q_DECL_EXPORT
QTreeModel *ritual_ZN10QTreeModelC1ER17QTreeModelPrivateP11QTreeWidget(
    QTreeModelPrivate *a0,
    QTreeWidget *parent) {
  return new CuteQTreeModel(*a0, parent);
}

//  void QTreeModel::emitDataChanged(QTreeWidgetItem *item, int column, const
//      QList<int> &roles)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTreeModel15emitDataChangedEP15QTreeWidgetItemiRK5QListIiE(
    QTreeModel *self,
    QTreeWidgetItem *item,
    int column,
    const QList<int> *roles) {
  self->emitDataChanged(item, column, *roles);
}

//  void QTreeModel::beginInsertItems(QTreeWidgetItem *parent, int row, int
//      count)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTreeModel16beginInsertItemsEP15QTreeWidgetItemii(
    QTreeModel *self,
    QTreeWidgetItem *parent,
    int row,
    int count) {
  self->beginInsertItems(parent, row, count);
}

//  void QTreeModel::endInsertItems()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTreeModel14endInsertItemsEv(QTreeModel *self) {
  self->endInsertItems();
}

//  void QTreeModel::beginRemoveItems(QTreeWidgetItem *parent, int row, int
//      count)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTreeModel16beginRemoveItemsEP15QTreeWidgetItemii(
    QTreeModel *self,
    QTreeWidgetItem *parent,
    int row,
    int count) {
  self->beginRemoveItems(parent, row, count);
}

//  void QTreeModel::endRemoveItems()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTreeModel14endRemoveItemsEv(QTreeModel *self) {
  self->endRemoveItems();
}

//  void QTreeModel::sortItems(QList<QTreeWidgetItem *> *items, int column,
//      Qt::SortOrder order)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTreeModel9sortItemsEP5QListIP15QTreeWidgetItemEiN2Qt9SortOrderE(
    QTreeModel *self,
    QList<QTreeWidgetItem *> *items,
    int column,
    Qt::SortOrder order) {
  self->sortItems(items, column, order);
}

//  void QTreeModel::timerEvent(QTimerEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTreeModel10timerEventEP11QTimerEvent(
    QTreeModel *self,
    QTimerEvent *a0) {
  self->timerEvent(a0);
}

//  bool QTreeModel::executePendingSort() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QTreeModel18executePendingSortEv(const QTreeModel *self) {
  return self->executePendingSort();
}

//  bool QTreeModel::isChanging() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QTreeModel10isChangingEv(const QTreeModel *self) {
  return self->isChanging();
}

//  QTreeModelPrivate *QTreeModel::d_func()
extern "C" Q_DECL_EXPORT
QTreeModelPrivate *ritual_ZN10QTreeModel6d_funcEv(QTreeModel *self) {
  return self->d_func();
}

//  const QTreeModelPrivate *QTreeModel::d_func() const
extern "C" Q_DECL_EXPORT
const QTreeModelPrivate *ritual_ZNK10QTreeModel6d_funcEv(
    const QTreeModel *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQTreeModel, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QTreeModel(QTreeModel *self, const char *key, void *call) {
  return static_cast<CuteQTreeModel *>(self)->take(key, call);
}

//  the method list moc wrote for QTreeModel, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QTreeModel() {
  return &QTreeModel::staticMetaObject;
}

//  QModelIndex QTreeModel::index(int row, int column, const QModelIndex
//      &parent) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_own_ZNK10QTreeModel5indexEiiRK11QModelIndex(
    const QTreeModel *self,
    int row,
    int column,
    const QModelIndex *parent) {
  return new QModelIndex(self->QTreeModel::index(row, column, *parent));
}

//  QModelIndex QTreeModel::parent(const QModelIndex &child) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_own_ZNK10QTreeModel6parentERK11QModelIndex(
    const QTreeModel *self,
    const QModelIndex *child) {
  return new QModelIndex(self->QTreeModel::parent(*child));
}

//  int QTreeModel::rowCount(const QModelIndex &parent) const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK10QTreeModel8rowCountERK11QModelIndex(
    const QTreeModel *self,
    const QModelIndex *parent) {
  return self->QTreeModel::rowCount(*parent);
}

//  int QTreeModel::columnCount(const QModelIndex &parent) const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK10QTreeModel11columnCountERK11QModelIndex(
    const QTreeModel *self,
    const QModelIndex *parent) {
  return self->QTreeModel::columnCount(*parent);
}

//  bool QTreeModel::hasChildren(const QModelIndex &parent) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK10QTreeModel11hasChildrenERK11QModelIndex(
    const QTreeModel *self,
    const QModelIndex *parent) {
  return self->QTreeModel::hasChildren(*parent);
}

//  QVariant QTreeModel::data(const QModelIndex &index, int role) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZNK10QTreeModel4dataERK11QModelIndexi(
    const QTreeModel *self,
    const QModelIndex *index,
    int role) {
  return new QVariant(self->QTreeModel::data(*index, role));
}

//  bool QTreeModel::setData(const QModelIndex &index, const QVariant &value,
//      int role)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN10QTreeModel7setDataERK11QModelIndexRK8QVarianti(
    QTreeModel *self,
    const QModelIndex *index,
    const QVariant *value,
    int role) {
  return self->QTreeModel::setData(*index, *value, role);
}

//  bool QTreeModel::clearItemData(const QModelIndex &index)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN10QTreeModel13clearItemDataERK11QModelIndex(
    QTreeModel *self,
    const QModelIndex *index) {
  return self->QTreeModel::clearItemData(*index);
}

//  QVariant QTreeModel::headerData(int section, Qt::Orientation orientation,
//      int role) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZNK10QTreeModel10headerDataEiN2Qt11OrientationEi(
    const QTreeModel *self,
    int section,
    Qt::Orientation orientation,
    int role) {
  return new QVariant(
      self->QTreeModel::headerData(
          section,
          orientation,
          role));
}

//  bool QTreeModel::setHeaderData(int section, Qt::Orientation orientation,
//      const QVariant &value, int role)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN10QTreeModel13setHeaderDataEiN2Qt11OrientationERK8QVarianti(
    QTreeModel *self,
    int section,
    Qt::Orientation orientation,
    const QVariant *value,
    int role) {
  return self->QTreeModel::setHeaderData(section, orientation, *value, role);
}

//  Qt::ItemFlags QTreeModel::flags(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK10QTreeModel5flagsERK11QModelIndex(
    const QTreeModel *self,
    const QModelIndex *index) {
  return static_cast<int>(self->QTreeModel::flags(*index).toInt());
}

//  void QTreeModel::sort(int column, Qt::SortOrder order)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10QTreeModel4sortEiN2Qt9SortOrderE(
    QTreeModel *self,
    int column,
    Qt::SortOrder order) {
  self->QTreeModel::sort(column, order);
}

//  bool QTreeModel::insertRows(int row, int count, const QModelIndex &a2)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN10QTreeModel10insertRowsEiiRK11QModelIndex(
    QTreeModel *self,
    int row,
    int count,
    const QModelIndex *a2) {
  return self->QTreeModel::insertRows(row, count, *a2);
}

//  bool QTreeModel::insertColumns(int column, int count, const QModelIndex
//      &a2)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN10QTreeModel13insertColumnsEiiRK11QModelIndex(
    QTreeModel *self,
    int column,
    int count,
    const QModelIndex *a2) {
  return self->QTreeModel::insertColumns(column, count, *a2);
}

//  bool QTreeModel::removeRows(int row, int count, const QModelIndex
//      &parent)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN10QTreeModel10removeRowsEiiRK11QModelIndex(
    QTreeModel *self,
    int row,
    int count,
    const QModelIndex *parent) {
  return self->QTreeModel::removeRows(row, count, *parent);
}

//  bool QTreeModel::dropMimeData(const QMimeData *data, Qt::DropAction
//      action, int row, int column, const QModelIndex &parent)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN10QTreeModel12dropMimeDataEPK9QMimeDataN2Qt10DropActionEiiRK11QModelIndex(
    QTreeModel *self,
    const QMimeData *data,
    Qt::DropAction action,
    int row,
    int column,
    const QModelIndex *parent) {
  return self->QTreeModel::dropMimeData(data, action, row, column, *parent);
}

//  Qt::DropActions QTreeModel::supportedDropActions() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK10QTreeModel20supportedDropActionsEv(
    const QTreeModel *self) {
  return static_cast<int>(self->QTreeModel::supportedDropActions().toInt());
}

//  Qt::DropActions QTreeModel::supportedDragActions() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK10QTreeModel20supportedDragActionsEv(
    const QTreeModel *self) {
  return static_cast<int>(self->QTreeModel::supportedDragActions().toInt());
}

//  void QTreeModel::timerEvent(QTimerEvent *a0)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10QTreeModel10timerEventEP11QTimerEvent(
    QTreeModel *self,
    QTimerEvent *a0) {
  static_cast<OwnQTreeModel *>(self)->OwnQTreeModel::timerEvent(a0);
}

//  a QList<QTreeWidgetItem *>::iterator a ritual of QTreeModel gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QTreeModel__QList_QTreeWidgetItem_iterator(
    QList<QTreeWidgetItem *>::iterator *self) {
  delete self;
}

#endif  // QT_CONFIG(treewidget)
#endif  // QT_CONFIG(treewidget)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(treewidget)
#if QT_CONFIG(treewidget)
#include <QtWidgets/qtreewidgetitemiterator.h>

//  reads the data member QTreeWidgetItem * QTreeModel::rootItem
extern "C" Q_DECL_EXPORT
QTreeWidgetItem *ritual_get_10QTreeModel8rootItem(QTreeModel *self) {
  return self->rootItem;
}

//  writes the data member QTreeWidgetItem * QTreeModel::rootItem
extern "C" Q_DECL_EXPORT
void ritual_set_10QTreeModel8rootItem(
    QTreeModel *self,
    QTreeWidgetItem *value) {
  self->rootItem = value;
}

//  reads the data member QTreeWidgetItem * QTreeModel::headerItem
extern "C" Q_DECL_EXPORT
QTreeWidgetItem *ritual_get_10QTreeModel10headerItem(QTreeModel *self) {
  return self->headerItem;
}

//  writes the data member QTreeWidgetItem * QTreeModel::headerItem
extern "C" Q_DECL_EXPORT
void ritual_set_10QTreeModel10headerItem(
    QTreeModel *self,
    QTreeWidgetItem *value) {
  self->headerItem = value;
}

//  reads the data member QModelIndexList QTreeModel::cachedIndexes
extern "C" Q_DECL_EXPORT
QList<QModelIndex> *ritual_get_10QTreeModel13cachedIndexes(
    QTreeModel *self) {
  return &self->cachedIndexes;
}

//  writes the data member QModelIndexList QTreeModel::cachedIndexes
extern "C" Q_DECL_EXPORT
void ritual_set_10QTreeModel13cachedIndexes(
    QTreeModel *self,
    const QList<QModelIndex> *value) {
  self->cachedIndexes = *value;
}

//  reads the data member QList<QTreeWidgetItemIterator *>
//      QTreeModel::iterators
extern "C" Q_DECL_EXPORT
QList<QTreeWidgetItemIterator *> *ritual_get_10QTreeModel9iterators(
    QTreeModel *self) {
  return &self->iterators;
}

//  writes the data member QList<QTreeWidgetItemIterator *>
//      QTreeModel::iterators
extern "C" Q_DECL_EXPORT
void ritual_set_10QTreeModel9iterators(
    QTreeModel *self,
    const QList<QTreeWidgetItemIterator *> *value) {
  self->iterators = *value;
}

//  reads the data member bool QTreeModel::skipPendingSort
extern "C" Q_DECL_EXPORT
bool ritual_get_10QTreeModel15skipPendingSort(QTreeModel *self) {
  return self->skipPendingSort;
}

//  writes the data member bool QTreeModel::skipPendingSort
extern "C" Q_DECL_EXPORT
void ritual_set_10QTreeModel15skipPendingSort(QTreeModel *self, bool value) {
  self->skipPendingSort = value;
}

#endif  // QT_CONFIG(treewidget)
#endif  // QT_CONFIG(treewidget)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(treewidget)
#if QT_CONFIG(treewidget)

//  QMap<int, QVariant> QTreeModel::itemData(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
QMap<int, QVariant> *ritual_own_ZNK10QTreeModel8itemDataERK11QModelIndex(
    const QTreeModel *self,
    const QModelIndex *index) {
  return new QMap<int, QVariant>(self->QTreeModel::itemData(*index));
}

//  QStringList QTreeModel::mimeTypes() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_own_ZNK10QTreeModel9mimeTypesEv(
    const QTreeModel *self) {
  return new QList<QString>(self->QTreeModel::mimeTypes());
}

//  QMimeData *QTreeModel::mimeData(const QModelIndexList &indexes) const
extern "C" Q_DECL_EXPORT
QMimeData *ritual_own_ZNK10QTreeModel8mimeDataERK5QListI11QModelIndexE(
    const QTreeModel *self,
    const QList<QModelIndex> *indexes) {
  return self->QTreeModel::mimeData(*indexes);
}

#endif  // QT_CONFIG(treewidget)
#endif  // QT_CONFIG(treewidget)
