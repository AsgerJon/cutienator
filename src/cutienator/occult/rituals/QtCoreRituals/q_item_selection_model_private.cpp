//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qitemselectionmodel_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#include <QtCore/private/qglobal_p.h>
#include <QtCore/qitemselectionmodel.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qitemselectionmodel_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qabstractitemmodel.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qitemselectionmodel.h>
#include <QtCore/private/qitemselectionmodel_p.h>
#include <QtCore/private/qitemselectionmodel_p.h>
#include <QtCore/private/qabstractitemmodel_p.h>
#include <QtCore/private/qduplicatetracker_p.h>
#include <QtCore/private/qoffsetstringarray_p.h>
#include <QtCore/qdebug.h>
#include <algorithm>
#include <functional>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/corelib/itemmodels/qitemselectionmodel.cpp, line 289, as local:qitemselectionmodel.cpp:rowLengthsFromRange
static void rowLengthsFromRange(const QItemSelectionRange &range, QList<std::pair<QPersistentModelIndex, uint>> &result)
{
    if (range.isValid() && range.model()) {
        const QModelIndex topLeft = range.topLeft();
        const int bottom = range.bottom();
        const uint width = range.width();
        const int column = topLeft.column();
        for (int row = topLeft.row(); row <= bottom; ++row) {
            // We don't need to keep track of ItemIsSelectable and ItemIsEnabled here. That is
            // required in indexesFromRange() because that method is called from public API
            // which requires the limitation.
            result.emplace_back(topLeft.sibling(row, column), width);
        }
    }
}

//  from src/corelib/itemmodels/qitemselectionmodel.cpp, line 328, as local:qitemselectionmodel.cpp:qSelectionIndexes
template<typename ModelIndexContainer>
static ModelIndexContainer qSelectionIndexes(const QItemSelection &selection)
{
    ModelIndexContainer result;
    for (const auto &range : selection)
        indexesFromRange(range, result);
    return result;
}

//  from src/corelib/itemmodels/qitemselectionmodel.cpp, line 479, as local:qitemselectionmodel.cpp:qSelectionPersistentRowLengths
static QList<std::pair<QPersistentModelIndex, uint>> qSelectionPersistentRowLengths(const QItemSelection &sel)
{
    QList<std::pair<QPersistentModelIndex, uint>> result;
    for (const QItemSelectionRange &range : sel)
        rowLengthsFromRange(range, result);
    return result;
}

//  from src/corelib/itemmodels/qitemselectionmodel.cpp, line 964, as local:qitemselectionmodel.cpp:mergeIndexes
static QItemSelection mergeIndexes(const QList<QPersistentModelIndex> &indexes)
{
    QItemSelection colSpans;
    // merge columns
    int i = 0;
    while (i < indexes.size()) {
        const QPersistentModelIndex &tl = indexes.at(i);
        if (!tl.isValid()) {
            ++i;
            continue;
        }
        QPersistentModelIndex br = tl;
        QModelIndex brParent = br.parent();
        int brRow = br.row();
        int brColumn = br.column();
        while (++i < indexes.size()) {
            const QPersistentModelIndex &next = indexes.at(i);
            if (!next.isValid())
                continue;
            const QModelIndex nextParent = next.parent();
            const int nextRow = next.row();
            const int nextColumn = next.column();
            if ((nextParent == brParent)
                 && (nextRow == brRow)
                 && (nextColumn == brColumn + 1)) {
                br = next;
                brParent = nextParent;
                brRow = nextRow;
                brColumn = nextColumn;
            } else {
                break;
            }
        }
        colSpans.append(QItemSelectionRange(tl, br));
    }
    // merge rows
    QItemSelection rowSpans;
    i = 0;
    while (i < colSpans.size()) {
        QModelIndex tl = colSpans.at(i).topLeft();
        QModelIndex br = colSpans.at(i).bottomRight();
        QModelIndex prevTl = tl;
        while (++i < colSpans.size()) {
            QModelIndex nextTl = colSpans.at(i).topLeft();
            QModelIndex nextBr = colSpans.at(i).bottomRight();

            if (nextTl.parent() != tl.parent())
                break; // we can't merge selection ranges from different parents

            if ((nextTl.column() == prevTl.column()) && (nextBr.column() == br.column())
                && (nextTl.row() == prevTl.row() + 1) && (nextBr.row() == br.row() + 1)) {
                br = nextBr;
                prevTl = nextTl;
            } else {
                break;
            }
        }
        rowSpans.append(QItemSelectionRange(tl, br));
    }
    return rowSpans;
}

//  from src/corelib/itemmodels/qitemselectionmodel.cpp, line 1035, as local:qitemselectionmodel.cpp:qt_PersistentModelIndexLessThan
static bool qt_PersistentModelIndexLessThan(const QPersistentModelIndex &i1, const QPersistentModelIndex &i2)
{
    const QModelIndex parent1 = i1.parent();
    const QModelIndex parent2 = i2.parent();
    return parent1 == parent2 ? i1 < i2 : parent1 < parent2;
}

//  from src/corelib/itemmodels/qitemselectionmodel.cpp, line 594, as _ZN26QItemSelectionModelPrivateD1Ev
inline QItemSelectionModelPrivate::~QItemSelectionModelPrivate()
    = default;

//  from src/corelib/itemmodels/qitemselectionmodel.cpp, line 656, as _ZNK26QItemSelectionModelPrivate15expandSelectionERK14QItemSelection6QFlagsIN19QItemSelectionModel13SelectionFlagEE
inline QItemSelection QItemSelectionModelPrivate::expandSelection(const QItemSelection &selection,
                                                           QItemSelectionModel::SelectionFlags command) const
{
    if (selection.isEmpty() && !((command & QItemSelectionModel::Rows) ||
                                 (command & QItemSelectionModel::Columns)))
        return selection;

    QItemSelection expanded;
    if (command & QItemSelectionModel::Rows) {
        for (int i = 0; i < selection.size(); ++i) {
            QModelIndex parent = selection.at(i).parent();
            int colCount = model->columnCount(parent);
            QModelIndex tl = model->index(selection.at(i).top(), 0, parent);
            QModelIndex br = model->index(selection.at(i).bottom(), colCount - 1, parent);
            //we need to merge because the same row could have already been inserted
            expanded.merge(QItemSelection(tl, br), QItemSelectionModel::Select);
        }
    }
    if (command & QItemSelectionModel::Columns) {
        for (int i = 0; i < selection.size(); ++i) {
            QModelIndex parent = selection.at(i).parent();
            int rowCount = model->rowCount(parent);
            QModelIndex tl = model->index(0, selection.at(i).left(), parent);
            QModelIndex br = model->index(rowCount - 1, selection.at(i).right(), parent);
            //we need to merge because the same column could have already been inserted
            expanded.merge(QItemSelection(tl, br), QItemSelectionModel::Select);
        }
    }
    return expanded;
}

//  from src/corelib/itemmodels/qitemselectionmodel.cpp, line 690, as _ZN26QItemSelectionModelPrivate20rowsAboutToBeRemovedERK11QModelIndexii
inline void QItemSelectionModelPrivate::rowsAboutToBeRemoved(const QModelIndex &parent,
                                                         int start, int end)
{
    Q_Q(QItemSelectionModel);
    Q_ASSERT(start <= end);
    finalize();

    // update current index
    if (currentIndex.isValid() && parent == currentIndex.parent()
        && currentIndex.row() >= start && currentIndex.row() <= end) {
        QModelIndex old = currentIndex;
        if (start > 0) {
            // there are rows left above the change
            currentIndex = model->index(start - 1, old.column(), parent);
        } else if (model.value() && end < model->rowCount(parent) - 1) {
            // there are rows left below the change
            currentIndex = model->index(end + 1, old.column(), parent);
        } else {
            // there are no rows left in the table
            currentIndex = QModelIndex();
        }
        emit q->currentChanged(currentIndex, old);
        emit q->currentRowChanged(currentIndex, old);
        if (currentIndex.column() != old.column())
            emit q->currentColumnChanged(currentIndex, old);
    }

    QItemSelection deselected;
    QItemSelection newParts;
    bool indexesOfSelectionChanged = false;
    QItemSelection::iterator it = ranges.begin();
    while (it != ranges.end()) {
        if (it->topLeft().parent() != parent) {  // Check parents until reaching root or contained in range
            QModelIndex itParent = it->topLeft().parent();
            while (itParent.isValid() && itParent.parent() != parent)
                itParent = itParent.parent();

            if (itParent.isValid() && start <= itParent.row() && itParent.row() <= end) {
                deselected.append(*it);
                it = ranges.erase(it);
            } else {
                if (itParent.isValid() && end < itParent.row())
                    indexesOfSelectionChanged = true;
                ++it;
            }
        } else if (start <= it->bottom() && it->bottom() <= end    // Full inclusion
                   && start <= it->top() && it->top() <= end) {
            deselected.append(*it);
            it = ranges.erase(it);
        } else if (start <= it->top() && it->top() <= end) {      // Top intersection
            deselected.append(QItemSelectionRange(it->topLeft(), model->index(end, it->right(), it->parent())));
            *it = QItemSelectionRange(model->index(end + 1, it->left(), it->parent()), it->bottomRight());
            ++it;
        } else if (start <= it->bottom() && it->bottom() <= end) {    // Bottom intersection
            deselected.append(QItemSelectionRange(model->index(start, it->left(), it->parent()), it->bottomRight()));
            *it = QItemSelectionRange(it->topLeft(), model->index(start - 1, it->right(), it->parent()));
            ++it;
        } else if (it->top() < start && end < it->bottom()) { // Middle intersection
            // If the parent contains (1, 2, 3, 4, 5, 6, 7, 8) and [3, 4, 5, 6] is selected,
            // and [4, 5] is removed, we need to split [3, 4, 5, 6] into [3], [4, 5] and [6].
            // [4, 5] is appended to deselected, and [3] and [6] remain part of the selection
            // in ranges.
            const QItemSelectionRange removedRange(model->index(start, it->left(), it->parent()),
                                                    model->index(end, it->right(), it->parent()));
            deselected.append(removedRange);
            QItemSelection::split(*it, removedRange, &newParts);
            it = ranges.erase(it);
        } else if (end < it->top()) { // deleted row before selection
            indexesOfSelectionChanged = true;
            ++it;
        } else {
            ++it;
        }
    }
    ranges.append(newParts);

    if (!deselected.isEmpty() || indexesOfSelectionChanged)
        emit q->selectionChanged(QItemSelection(), deselected);
}

//  from src/corelib/itemmodels/qitemselectionmodel.cpp, line 773, as _ZN26QItemSelectionModelPrivate23columnsAboutToBeRemovedERK11QModelIndexii
inline void QItemSelectionModelPrivate::columnsAboutToBeRemoved(const QModelIndex &parent,
                                                            int start, int end)
{
    Q_Q(QItemSelectionModel);

    // update current index
    if (currentIndex.isValid() && parent == currentIndex.parent()
        && currentIndex.column() >= start && currentIndex.column() <= end) {
        QModelIndex old = currentIndex;
        if (start > 0) {
            // there are columns to the left of the change
            currentIndex = model->index(old.row(), start - 1, parent);
        } else if (model.value() && end < model->columnCount() - 1) {
            // there are columns to the right of the change
            currentIndex = model->index(old.row(), end + 1, parent);
        } else {
            // there are no columns left in the table
            currentIndex = QModelIndex();
        }
        emit q->currentChanged(currentIndex, old);
        if (currentIndex.row() != old.row())
            emit q->currentRowChanged(currentIndex, old);
        emit q->currentColumnChanged(currentIndex, old);
    }

    // update selections
    QModelIndex tl = model->index(0, start, parent);
    QModelIndex br = model->index(model->rowCount(parent) - 1, end, parent);
    q->select(QItemSelection(tl, br), QItemSelectionModel::Deselect);
    finalize();
}

//  from src/corelib/itemmodels/qitemselectionmodel.cpp, line 840, as _ZN26QItemSelectionModelPrivate21rowsAboutToBeInsertedERK11QModelIndexii
inline void QItemSelectionModelPrivate::rowsAboutToBeInserted(const QModelIndex &parent,
                                                          int start, int end)
{
    Q_Q(QItemSelectionModel);
    Q_UNUSED(end);
    finalize();
    QList<QItemSelectionRange> split;
    QList<QItemSelectionRange>::iterator it = ranges.begin();
    bool indexesOfSelectionChanged = false;
    for (; it != ranges.end(); ) {
        const QModelIndex &itParent = it->parent();
        if ((*it).isValid() && itParent == parent
            && (*it).top() < start && (*it).bottom() >= start) {
            QModelIndex middleRight = model->index(start - 1, (*it).right(), itParent);
            QItemSelectionRange top((*it).topLeft(), middleRight);
            QModelIndex middleLeft = model->index(start, (*it).left(), itParent);
            QItemSelectionRange bottom(middleLeft, (*it).bottomRight());
            it = ranges.erase(it);
            split.append(top);
            split.append(bottom);
        } else if ((*it).isValid() && itParent == parent      // insertion before selection
            && (*it).top() >= start) {
            indexesOfSelectionChanged = true;
            ++it;
        } else {
            ++it;
        }
    }
    ranges += split;

    if (indexesOfSelectionChanged)
        emit q->selectionChanged(QItemSelection(), QItemSelection());
}

//  from src/corelib/itemmodels/qitemselectionmodel.cpp, line 810, as _ZN26QItemSelectionModelPrivate24columnsAboutToBeInsertedERK11QModelIndexii
inline void QItemSelectionModelPrivate::columnsAboutToBeInserted(const QModelIndex &parent,
                                                             int start, int end)
{
    Q_UNUSED(end);
    finalize();
    QList<QItemSelectionRange> split;
    QList<QItemSelectionRange>::iterator it = ranges.begin();
    for (; it != ranges.end(); ) {
        const QModelIndex &itParent = it->parent();
        if ((*it).isValid() && itParent == parent
            && (*it).left() < start && (*it).right() >= start) {
            QModelIndex bottomMiddle = model->index((*it).bottom(), start - 1, itParent);
            QItemSelectionRange left((*it).topLeft(), bottomMiddle);
            QModelIndex topMiddle = model->index((*it).top(), start, itParent);
            QItemSelectionRange right(topMiddle, (*it).bottomRight());
            it = ranges.erase(it);
            split.append(left);
            split.append(right);
        } else {
            ++it;
        }
    }
    ranges += split;
}

//  from src/corelib/itemmodels/qitemselectionmodel.cpp, line 1131, as _ZN26QItemSelectionModelPrivate14modelDestroyedEv
inline void QItemSelectionModelPrivate::modelDestroyed()
{
    model.setValueBypassingBindings(nullptr);
    disconnectModel();
    model.notify();
}

//  from src/corelib/itemmodels/qitemselectionmodel.cpp, line 642, as _ZN26QItemSelectionModelPrivate15disconnectModelEv
inline void QItemSelectionModelPrivate::disconnectModel()
{
    for (auto &connection : connections)
        QObject::disconnect(connection);
}

//  from src/corelib/itemmodels/qitemselectionmodel.cpp, line 305, as local:qitemselectionmodel.cpp:isSelectableAndEnabled
static inline bool isSelectableAndEnabled(Qt::ItemFlags flags)
{
    return flags.testFlags(Qt::ItemIsSelectable | Qt::ItemIsEnabled);
}

//  from src/corelib/itemmodels/qitemselectionmodel.cpp, line 310, as local:qitemselectionmodel.cpp:indexesFromRange
template<typename ModelIndexContainer>
static void indexesFromRange(const QItemSelectionRange &range, ModelIndexContainer &result)
{
    if (range.isValid() && range.model()) {
        const QModelIndex topLeft = range.topLeft();
        const int bottom = range.bottom();
        const int right = range.right();
        for (int row = topLeft.row(); row <= bottom; ++row) {
            const QModelIndex columnLeader = topLeft.sibling(row, topLeft.column());
            for (int column = topLeft.column(); column <= right; ++column) {
                QModelIndex index = columnLeader.sibling(row, column);
                if (isSelectableAndEnabled(range.model()->flags(index)))
                    result.push_back(index);
            }
        }
    }
}

//  from src/corelib/itemmodels/qitemselectionmodel.cpp, line 924, as local:qitemselectionmodel.cpp:mergeRowLengths
static QItemSelection mergeRowLengths(const QList<std::pair<QPersistentModelIndex, uint>> &rowLengths)
{
    if (rowLengths.isEmpty())
      return QItemSelection();

    QItemSelection result;
    int i = 0;
    while (i < rowLengths.size()) {
        const QPersistentModelIndex &tl = rowLengths.at(i).first;
        if (!tl.isValid()) {
            ++i;
            continue;
        }
        QPersistentModelIndex br = tl;
        const uint length = rowLengths.at(i).second;
        while (++i < rowLengths.size()) {
            const QPersistentModelIndex &next = rowLengths.at(i).first;
            if (!next.isValid())
                continue;
            const uint nextLength = rowLengths.at(i).second;
            if ((nextLength == length)
                && (next.row() == br.row() + 1)
                && (next.column() == br.column())
                && (next.parent() == br.parent())) {
                br = next;
            } else {
                break;
            }
        }
        result.append(QItemSelectionRange(tl, br.sibling(br.row(), br.column() + length - 1)));
    }
    return result;
}

//  from src/corelib/itemmodels/qitemselectionmodel.cpp, line 597, as _ZN26QItemSelectionModelPrivate9initModelEP18QAbstractItemModel
inline void QItemSelectionModelPrivate::initModel(QAbstractItemModel *m)
{
    Q_Q(QItemSelectionModel);
    const QAbstractItemModel *oldModel = model.valueBypassingBindings();
    if (oldModel == m)
        return;

    if (oldModel) {
        q->reset();
        disconnectModel();
    }

    // Caller has to call notify(), unless calling during construction (the common case).
    model.setValueBypassingBindings(m);

    if (m) {
        connections = std::array<QMetaObject::Connection, 12> {
            QObjectPrivate::connect(m, &QAbstractItemModel::rowsAboutToBeRemoved,
                                    this, &QItemSelectionModelPrivate::rowsAboutToBeRemoved),
            QObjectPrivate::connect(m, &QAbstractItemModel::columnsAboutToBeRemoved,
                                    this, &QItemSelectionModelPrivate::columnsAboutToBeRemoved),
            QObjectPrivate::connect(m, &QAbstractItemModel::rowsAboutToBeInserted,
                                    this, &QItemSelectionModelPrivate::rowsAboutToBeInserted),
            QObjectPrivate::connect(m, &QAbstractItemModel::columnsAboutToBeInserted,
                                    this, &QItemSelectionModelPrivate::columnsAboutToBeInserted),
            QObjectPrivate::connect(m, &QAbstractItemModel::rowsAboutToBeMoved,
                                    this, &QItemSelectionModelPrivate::triggerLayoutToBeChanged),
            QObjectPrivate::connect(m, &QAbstractItemModel::columnsAboutToBeMoved,
                                    this, &QItemSelectionModelPrivate::triggerLayoutToBeChanged),
            QObjectPrivate::connect(m, &QAbstractItemModel::rowsMoved,
                                    this, &QItemSelectionModelPrivate::triggerLayoutChanged),
            QObjectPrivate::connect(m, &QAbstractItemModel::columnsMoved,
                                    this, &QItemSelectionModelPrivate::triggerLayoutChanged),
            QObjectPrivate::connect(m, &QAbstractItemModel::layoutAboutToBeChanged,
                                    this, &QItemSelectionModelPrivate::layoutAboutToBeChanged),
            QObjectPrivate::connect(m, &QAbstractItemModel::layoutChanged,
                                    this, &QItemSelectionModelPrivate::layoutChanged),
            QObject::connect(m, &QAbstractItemModel::modelReset,
                             q, &QItemSelectionModel::reset),
            QObjectPrivate::connect(m, &QAbstractItemModel::destroyed,
                                    this, &QItemSelectionModelPrivate::modelDestroyed)
        };
    }
}

//  from src/corelib/itemmodels/qitemselectionmodel.cpp, line 881, as _ZN26QItemSelectionModelPrivate22layoutAboutToBeChangedERK5QListI21QPersistentModelIndexEN18QAbstractItemModel16LayoutChangeHintE
inline void QItemSelectionModelPrivate::layoutAboutToBeChanged(const QList<QPersistentModelIndex> &,
                                                        QAbstractItemModel::LayoutChangeHint hint)
{
    savedPersistentIndexes.clear();
    savedPersistentCurrentIndexes.clear();
    savedPersistentRowLengths.clear();
    savedPersistentCurrentRowLengths.clear();

    // optimization for when all indexes are selected
    // (only if there is lots of items (1000) because this is not entirely correct)
    if (ranges.isEmpty() && currentSelection.size() == 1) {
        QItemSelectionRange range = currentSelection.constFirst();
        QModelIndex parent = range.parent();
        tableRowCount = model->rowCount(parent);
        tableColCount = model->columnCount(parent);
        if (tableRowCount * tableColCount > 1000
            && range.top() == 0
            && range.left() == 0
            && range.bottom() == tableRowCount - 1
            && range.right() == tableColCount - 1) {
            tableSelected = true;
            tableParent = parent;
            return;
        }
    }
    tableSelected = false;

    if (hint == QAbstractItemModel::VerticalSortHint) {
        // Special case when we know we're sorting vertically. We can assume that all indexes for columns
        // are displaced the same way, and therefore we only need to track an index from one column per
        // row with a QPersistentModelIndex together with the length of items to the right of it
        // which are displaced the same way.
        // An algorithm which contains the same assumption is used to process layoutChanged.
        savedPersistentRowLengths = qSelectionPersistentRowLengths(ranges);
        savedPersistentCurrentRowLengths = qSelectionPersistentRowLengths(currentSelection);
    } else {
        savedPersistentIndexes = qSelectionIndexes<QList<QPersistentModelIndex>>(ranges);
        savedPersistentCurrentIndexes = qSelectionIndexes<QList<QPersistentModelIndex>>(currentSelection);
    }
}

//  from src/corelib/itemmodels/qitemselectionmodel.cpp, line 1047, as _ZN26QItemSelectionModelPrivate13layoutChangedERK5QListI21QPersistentModelIndexEN18QAbstractItemModel16LayoutChangeHintE
inline void QItemSelectionModelPrivate::layoutChanged(const QList<QPersistentModelIndex> &, QAbstractItemModel::LayoutChangeHint hint)
{
    // special case for when all indexes are selected
    if (tableSelected && tableColCount == model->columnCount(tableParent)
        && tableRowCount == model->rowCount(tableParent)) {
        ranges.clear();
        currentSelection.clear();
        int bottom = tableRowCount - 1;
        int right = tableColCount - 1;
        QModelIndex tl = model->index(0, 0, tableParent);
        QModelIndex br = model->index(bottom, right, tableParent);
        currentSelection << QItemSelectionRange(tl, br);
        tableParent = QModelIndex();
        tableSelected = false;
        return;
    }

    if ((hint != QAbstractItemModel::VerticalSortHint && savedPersistentCurrentIndexes.isEmpty() && savedPersistentIndexes.isEmpty())
     || (hint == QAbstractItemModel::VerticalSortHint && savedPersistentRowLengths.isEmpty() && savedPersistentCurrentRowLengths.isEmpty())) {
        // either the selection was actually empty, or we
        // didn't get the layoutAboutToBeChanged() signal
        return;
    }

    // clear the "old" selection
    ranges.clear();
    currentSelection.clear();

    if (hint != QAbstractItemModel::VerticalSortHint) {
        // sort the "new" selection, as preparation for merging
        std::stable_sort(savedPersistentIndexes.begin(), savedPersistentIndexes.end(),
                         qt_PersistentModelIndexLessThan);
        std::stable_sort(savedPersistentCurrentIndexes.begin(), savedPersistentCurrentIndexes.end(),
                         qt_PersistentModelIndexLessThan);

        // update the selection by merging the individual indexes
        ranges = mergeIndexes(savedPersistentIndexes);
        currentSelection = mergeIndexes(savedPersistentCurrentIndexes);

        // release the persistent indexes
        savedPersistentIndexes.clear();
        savedPersistentCurrentIndexes.clear();
    } else {
        // sort the "new" selection, as preparation for merging
        std::stable_sort(savedPersistentRowLengths.begin(), savedPersistentRowLengths.end());
        std::stable_sort(savedPersistentCurrentRowLengths.begin(), savedPersistentCurrentRowLengths.end());

        // update the selection by merging the individual indexes
        ranges = mergeRowLengths(savedPersistentRowLengths);
        currentSelection = mergeRowLengths(savedPersistentCurrentRowLengths);

        // release the persistent indexes
        savedPersistentRowLengths.clear();
        savedPersistentCurrentRowLengths.clear();
    }
}
//  -----------------------------------------------------------------------

//  A QItemSelectionModelPrivate that Python can take functions over in. Every QItemSelectionModelPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQItemSelectionModelPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQItemSelectionModelPrivate : public QItemSelectionModelPrivate {
public:
  using QItemSelectionModelPrivate::QItemSelectionModelPrivate;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQItemSelectionModelPrivateCall0 cuteCall = reinterpret_cast<CuteQItemSelectionModelPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QItemSelectionModel *QItemSelectionModelPrivate::q_func()
extern "C" Q_DECL_EXPORT
QItemSelectionModel *ritual_ZN26QItemSelectionModelPrivate6q_funcEv(
    QItemSelectionModelPrivate *self) {
  return self->q_func();
}

//  const QItemSelectionModel *QItemSelectionModelPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QItemSelectionModel *ritual_ZNK26QItemSelectionModelPrivate6q_funcEv(
    const QItemSelectionModelPrivate *self) {
  return self->q_func();
}

//  QItemSelectionModelPrivate::QItemSelectionModelPrivate()
extern "C" Q_DECL_EXPORT
QItemSelectionModelPrivate *ritual_ZN26QItemSelectionModelPrivateC1Ev() {
  return new CuteQItemSelectionModelPrivate();
}

//  QItemSelectionModelPrivate::~QItemSelectionModelPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QItemSelectionModelPrivateD1Ev(
    QItemSelectionModelPrivate *self) {
  delete self;
}

//  QItemSelection QItemSelectionModelPrivate::expandSelection(const
//      QItemSelection &selection, QItemSelectionModel::SelectionFlags
//      command) const
extern "C" Q_DECL_EXPORT
QItemSelection *ritual_ZNK26QItemSelectionModelPrivate15expandSelectionERK14QItemSelection6QFlagsIN19QItemSelectionModel13SelectionFlagEE(
    const QItemSelectionModelPrivate *self,
    const QItemSelection *selection,
    int command) {
  return new QItemSelection(
      self->expandSelection(
          *selection,
          QFlags<QItemSelectionModel::SelectionFlag>::fromInt(command)));
}

//  void QItemSelectionModelPrivate::rowsAboutToBeRemoved(const QModelIndex
//      &parent, int start, int end)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QItemSelectionModelPrivate20rowsAboutToBeRemovedERK11QModelIndexii(
    QItemSelectionModelPrivate *self,
    const QModelIndex *parent,
    int start,
    int end) {
  self->rowsAboutToBeRemoved(*parent, start, end);
}

//  void QItemSelectionModelPrivate::columnsAboutToBeRemoved(const
//      QModelIndex &parent, int start, int end)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QItemSelectionModelPrivate23columnsAboutToBeRemovedERK11QModelIndexii(
    QItemSelectionModelPrivate *self,
    const QModelIndex *parent,
    int start,
    int end) {
  self->columnsAboutToBeRemoved(*parent, start, end);
}

//  void QItemSelectionModelPrivate::rowsAboutToBeInserted(const QModelIndex
//      &parent, int start, int end)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QItemSelectionModelPrivate21rowsAboutToBeInsertedERK11QModelIndexii(
    QItemSelectionModelPrivate *self,
    const QModelIndex *parent,
    int start,
    int end) {
  self->rowsAboutToBeInserted(*parent, start, end);
}

//  void QItemSelectionModelPrivate::columnsAboutToBeInserted(const
//      QModelIndex &parent, int start, int end)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QItemSelectionModelPrivate24columnsAboutToBeInsertedERK11QModelIndexii(
    QItemSelectionModelPrivate *self,
    const QModelIndex *parent,
    int start,
    int end) {
  self->columnsAboutToBeInserted(*parent, start, end);
}

//  void QItemSelectionModelPrivate::modelDestroyed()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QItemSelectionModelPrivate14modelDestroyedEv(
    QItemSelectionModelPrivate *self) {
  self->modelDestroyed();
}

//  void QItemSelectionModelPrivate::remove(QList<QItemSelectionRange> &r)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QItemSelectionModelPrivate6removeER5QListI19QItemSelectionRangeE(
    QItemSelectionModelPrivate *self,
    QList<QItemSelectionRange> *r) {
  self->remove(*r);
}

//  void QItemSelectionModelPrivate::finalize()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QItemSelectionModelPrivate8finalizeEv(
    QItemSelectionModelPrivate *self) {
  self->finalize();
}

//  void QItemSelectionModelPrivate::setModel(QAbstractItemModel *mod)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QItemSelectionModelPrivate8setModelEP18QAbstractItemModel(
    QItemSelectionModelPrivate *self,
    QAbstractItemModel *mod) {
  self->setModel(mod);
}

//  void QItemSelectionModelPrivate::disconnectModel()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QItemSelectionModelPrivate15disconnectModelEv(
    QItemSelectionModelPrivate *self) {
  self->disconnectModel();
}

//  void QItemSelectionModelPrivate::modelChanged(QAbstractItemModel *mod)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QItemSelectionModelPrivate12modelChangedEP18QAbstractItemModel(
    QItemSelectionModelPrivate *self,
    QAbstractItemModel *mod) {
  self->modelChanged(mod);
}

//  size_t QItemSelectionModelPrivate::_qt_property_model_offset()
extern "C" Q_DECL_EXPORT
size_t ritual_ZN26QItemSelectionModelPrivate25_qt_property_model_offsetEv() {
  return QItemSelectionModelPrivate::_qt_property_model_offset();
}

#endif  // QT_CONFIG(itemmodel)
#endif  // QT_CONFIG(itemmodel)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#include <QtCore/qlist.h>

//  reads the data member QItemSelection QItemSelectionModelPrivate::ranges
extern "C" Q_DECL_EXPORT
QItemSelection *ritual_get_26QItemSelectionModelPrivate6ranges(
    QItemSelectionModelPrivate *self) {
  return &self->ranges;
}

//  writes the data member QItemSelection QItemSelectionModelPrivate::ranges
extern "C" Q_DECL_EXPORT
void ritual_set_26QItemSelectionModelPrivate6ranges(
    QItemSelectionModelPrivate *self,
    const QItemSelection *value) {
  self->ranges = *value;
}

//  reads the data member QItemSelection
//      QItemSelectionModelPrivate::currentSelection
extern "C" Q_DECL_EXPORT
QItemSelection *ritual_get_26QItemSelectionModelPrivate16currentSelection(
    QItemSelectionModelPrivate *self) {
  return &self->currentSelection;
}

//  writes the data member QItemSelection
//      QItemSelectionModelPrivate::currentSelection
extern "C" Q_DECL_EXPORT
void ritual_set_26QItemSelectionModelPrivate16currentSelection(
    QItemSelectionModelPrivate *self,
    const QItemSelection *value) {
  self->currentSelection = *value;
}

//  reads the data member QPersistentModelIndex
//      QItemSelectionModelPrivate::currentIndex
extern "C" Q_DECL_EXPORT
QPersistentModelIndex *ritual_get_26QItemSelectionModelPrivate12currentIndex(
    QItemSelectionModelPrivate *self) {
  return &self->currentIndex;
}

//  writes the data member QPersistentModelIndex
//      QItemSelectionModelPrivate::currentIndex
extern "C" Q_DECL_EXPORT
void ritual_set_26QItemSelectionModelPrivate12currentIndex(
    QItemSelectionModelPrivate *self,
    const QPersistentModelIndex *value) {
  self->currentIndex = *value;
}

//  reads the data member QItemSelectionModel::SelectionFlags
//      QItemSelectionModelPrivate::currentCommand
extern "C" Q_DECL_EXPORT
int ritual_get_26QItemSelectionModelPrivate14currentCommand(
    QItemSelectionModelPrivate *self) {
  return static_cast<int>(self->currentCommand.toInt());
}

//  writes the data member QItemSelectionModel::SelectionFlags
//      QItemSelectionModelPrivate::currentCommand
extern "C" Q_DECL_EXPORT
void ritual_set_26QItemSelectionModelPrivate14currentCommand(
    QItemSelectionModelPrivate *self,
    int value) {
  self->currentCommand = QFlags<QItemSelectionModel::SelectionFlag>::fromInt(value);
}

//  reads the data member QList<QPersistentModelIndex>
//      QItemSelectionModelPrivate::savedPersistentIndexes
extern "C" Q_DECL_EXPORT
QList<QPersistentModelIndex> *ritual_get_26QItemSelectionModelPrivate22savedPersistentIndexes(
    QItemSelectionModelPrivate *self) {
  return &self->savedPersistentIndexes;
}

//  writes the data member QList<QPersistentModelIndex>
//      QItemSelectionModelPrivate::savedPersistentIndexes
extern "C" Q_DECL_EXPORT
void ritual_set_26QItemSelectionModelPrivate22savedPersistentIndexes(
    QItemSelectionModelPrivate *self,
    const QList<QPersistentModelIndex> *value) {
  self->savedPersistentIndexes = *value;
}

//  reads the data member QList<QPersistentModelIndex>
//      QItemSelectionModelPrivate::savedPersistentCurrentIndexes
extern "C" Q_DECL_EXPORT
QList<QPersistentModelIndex> *ritual_get_26QItemSelectionModelPrivate29savedPersistentCurrentIndexes(
    QItemSelectionModelPrivate *self) {
  return &self->savedPersistentCurrentIndexes;
}

//  writes the data member QList<QPersistentModelIndex>
//      QItemSelectionModelPrivate::savedPersistentCurrentIndexes
extern "C" Q_DECL_EXPORT
void ritual_set_26QItemSelectionModelPrivate29savedPersistentCurrentIndexes(
    QItemSelectionModelPrivate *self,
    const QList<QPersistentModelIndex> *value) {
  self->savedPersistentCurrentIndexes = *value;
}

//  reads the data member bool QItemSelectionModelPrivate::tableSelected
extern "C" Q_DECL_EXPORT
bool ritual_get_26QItemSelectionModelPrivate13tableSelected(
    QItemSelectionModelPrivate *self) {
  return self->tableSelected;
}

//  writes the data member bool QItemSelectionModelPrivate::tableSelected
extern "C" Q_DECL_EXPORT
void ritual_set_26QItemSelectionModelPrivate13tableSelected(
    QItemSelectionModelPrivate *self,
    bool value) {
  self->tableSelected = value;
}

//  reads the data member QPersistentModelIndex
//      QItemSelectionModelPrivate::tableParent
extern "C" Q_DECL_EXPORT
QPersistentModelIndex *ritual_get_26QItemSelectionModelPrivate11tableParent(
    QItemSelectionModelPrivate *self) {
  return &self->tableParent;
}

//  writes the data member QPersistentModelIndex
//      QItemSelectionModelPrivate::tableParent
extern "C" Q_DECL_EXPORT
void ritual_set_26QItemSelectionModelPrivate11tableParent(
    QItemSelectionModelPrivate *self,
    const QPersistentModelIndex *value) {
  self->tableParent = *value;
}

//  reads the data member int QItemSelectionModelPrivate::tableColCount
extern "C" Q_DECL_EXPORT
int ritual_get_26QItemSelectionModelPrivate13tableColCount(
    QItemSelectionModelPrivate *self) {
  return self->tableColCount;
}

//  writes the data member int QItemSelectionModelPrivate::tableColCount
extern "C" Q_DECL_EXPORT
void ritual_set_26QItemSelectionModelPrivate13tableColCount(
    QItemSelectionModelPrivate *self,
    int value) {
  self->tableColCount = value;
}

//  reads the data member int QItemSelectionModelPrivate::tableRowCount
extern "C" Q_DECL_EXPORT
int ritual_get_26QItemSelectionModelPrivate13tableRowCount(
    QItemSelectionModelPrivate *self) {
  return self->tableRowCount;
}

//  writes the data member int QItemSelectionModelPrivate::tableRowCount
extern "C" Q_DECL_EXPORT
void ritual_set_26QItemSelectionModelPrivate13tableRowCount(
    QItemSelectionModelPrivate *self,
    int value) {
  self->tableRowCount = value;
}

#endif  // QT_CONFIG(itemmodel)
#endif  // QT_CONFIG(itemmodel)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)

//  void QItemSelectionModelPrivate::initModel(QAbstractItemModel *model)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QItemSelectionModelPrivate9initModelEP18QAbstractItemModel(
    QItemSelectionModelPrivate *self,
    QAbstractItemModel *model) {
  self->initModel(model);
}

//  void QItemSelectionModelPrivate::layoutAboutToBeChanged(const
//      QList<QPersistentModelIndex> &parents,
//      QAbstractItemModel::LayoutChangeHint hint)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QItemSelectionModelPrivate22layoutAboutToBeChangedERK5QListI21QPersistentModelIndexEN18QAbstractItemModel16LayoutChangeHintE(
    QItemSelectionModelPrivate *self,
    const QList<QPersistentModelIndex> *parents,
    QAbstractItemModel::LayoutChangeHint hint) {
  self->layoutAboutToBeChanged(*parents, hint);
}

//  void QItemSelectionModelPrivate::triggerLayoutToBeChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QItemSelectionModelPrivate24triggerLayoutToBeChangedEv(
    QItemSelectionModelPrivate *self) {
  self->triggerLayoutToBeChanged();
}

//  void QItemSelectionModelPrivate::layoutChanged(const
//      QList<QPersistentModelIndex> &parents,
//      QAbstractItemModel::LayoutChangeHint hint)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QItemSelectionModelPrivate13layoutChangedERK5QListI21QPersistentModelIndexEN18QAbstractItemModel16LayoutChangeHintE(
    QItemSelectionModelPrivate *self,
    const QList<QPersistentModelIndex> *parents,
    QAbstractItemModel::LayoutChangeHint hint) {
  self->layoutChanged(*parents, hint);
}

//  void QItemSelectionModelPrivate::triggerLayoutChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QItemSelectionModelPrivate20triggerLayoutChangedEv(
    QItemSelectionModelPrivate *self) {
  self->triggerLayoutChanged();
}

#endif  // QT_CONFIG(itemmodel)
#endif  // QT_CONFIG(itemmodel)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)

//  a Python function taken by a CuteQItemSelectionModelPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QItemSelectionModelPrivate(
    QItemSelectionModelPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQItemSelectionModelPrivate *>(self)->take(key, call);
}

//  the QMetaType of QItemSelectionModelPrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QItemSelectionModelPrivate() {
  return new QMetaType(QMetaType::fromType<QItemSelectionModelPrivate>());
}

#endif  // QT_CONFIG(itemmodel)
#endif  // QT_CONFIG(itemmodel)
