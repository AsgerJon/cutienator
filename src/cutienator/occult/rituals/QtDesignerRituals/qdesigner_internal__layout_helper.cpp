//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/qlayout_widget_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/qlayout_widget_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qrect.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/qlayout_widget_p.h>
#include <QtDesigner/private/qdesigner_utils_p.h>
#include <QtDesigner/private/layout_p.h>
#include <QtDesigner/private/layoutinfo_p.h>
#include <QtDesigner/private/invisible_widget_p.h>
#include <QtDesigner/private/qdesigner_widgetitem_p.h>
#include <QtDesigner/abstractformwindow.h>
#include <QtDesigner/qextensionmanager.h>
#include <QtDesigner/abstractformeditor.h>
#include <QtDesigner/propertysheet.h>
#include <QtDesigner/abstractwidgetfactory.h>
#include <QtGui/qpainter.h>
#include <QtWidgets/qboxlayout.h>
#include <QtWidgets/qgridlayout.h>
#include <QtWidgets/qformlayout.h>
#include <QtWidgets/qapplication.h>
#include <QtGui/qevent.h>
#include <QtCore/qdebug.h>
#include <QtCore/qalgorithms.h>
#include <QtCore/qhash.h>
#include <QtCore/qmap.h>
#include <QtCore/qstack.h>
#include <QtCore/qset.h>
#include <utility>
#include <algorithm>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only WITH Qt-GPL-exception-1.0
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

using namespace Qt::StringLiterals;

//  from ../qttools/src/designer/src/lib/shared/qlayout_widget.cpp, line 457, as local:qlayout_widget.cpp:BoxLayoutHelper
namespace qdesigner_internal {
using namespace Qt::StringLiterals;
class BoxLayoutHelper : public  LayoutHelper {
    public:
        BoxLayoutHelper(const Qt::Orientation orientation) : m_orientation(orientation) {}

        QRect itemInfo(QLayout *lt, int index) const override;
        void insertWidget(QLayout *lt, const QRect &info, QWidget *w) override;
        void removeWidget(QLayout *lt, QWidget *widget) override;
        void replaceWidget(QLayout *lt, QWidget *before, QWidget *after) override;

        void pushState(const QDesignerFormEditorInterface *, const QWidget *) override;
        void popState(const QDesignerFormEditorInterface *, QWidget *) override;

        bool canSimplify(const QDesignerFormEditorInterface *, const QWidget *, const QRect &) const override { return  false; }
        void simplify(const QDesignerFormEditorInterface *, QWidget *, const QRect &) override {}

        // Helper for restoring layout states
        using LayoutItemVector = QList<QLayoutItem *>;
        static LayoutItemVector disassembleLayout(QLayout *lt);
        static QLayoutItem *findItemOfWidget(const LayoutItemVector &lv, QWidget *w);

    private:
        using BoxLayoutState = QList<QWidget *>;

        static BoxLayoutState state(const QBoxLayout*lt);

        QStack<BoxLayoutState> m_states;
        const Qt::Orientation m_orientation;
    };
}  // namespace qdesigner_internal

//  from ../qttools/src/designer/src/lib/shared/qlayout_widget.cpp, line 486, as local:qlayout_widget.cpp:BoxLayoutHelper::itemInfo
namespace qdesigner_internal {
using namespace Qt::StringLiterals;
inline QRect BoxLayoutHelper::itemInfo(QLayout * /*lt*/, int index) const
    {
        return m_orientation == Qt::Horizontal ?  QRect(index, 0, 1, 1) : QRect(0, index, 1, 1);
    }
}  // namespace qdesigner_internal

//  from ../qttools/src/designer/src/lib/shared/qlayout_widget.cpp, line 491, as local:qlayout_widget.cpp:BoxLayoutHelper::insertWidget
namespace qdesigner_internal {
using namespace Qt::StringLiterals;
inline void BoxLayoutHelper::insertWidget(QLayout *lt, const QRect &info, QWidget *w)
    {
        QDesignerWidgetItemInstaller wii; // Make sure we use QDesignerWidgetItem.
        QBoxLayout *boxLayout = qobject_cast<QBoxLayout *>(lt);
        Q_ASSERT(boxLayout);
        boxLayout->insertWidget(m_orientation == Qt::Horizontal ? info.x() : info.y(), w);
    }
}  // namespace qdesigner_internal

//  from ../qttools/src/designer/src/lib/shared/qlayout_widget.cpp, line 499, as local:qlayout_widget.cpp:BoxLayoutHelper::removeWidget
namespace qdesigner_internal {
using namespace Qt::StringLiterals;
inline void BoxLayoutHelper::removeWidget(QLayout *lt, QWidget *widget)
    {
        QBoxLayout *boxLayout = qobject_cast<QBoxLayout *>(lt);
        Q_ASSERT(boxLayout);
        boxLayout->removeWidget(widget);
    }
}  // namespace qdesigner_internal

//  from ../qttools/src/designer/src/lib/shared/qlayout_widget.cpp, line 506, as local:qlayout_widget.cpp:BoxLayoutHelper::replaceWidget
namespace qdesigner_internal {
using namespace Qt::StringLiterals;
inline void BoxLayoutHelper::replaceWidget(QLayout *lt, QWidget *before, QWidget *after)
    {
        bool ok = false;
        QDesignerWidgetItemInstaller wii; // Make sure we use QDesignerWidgetItem.
        if (QBoxLayout *boxLayout = qobject_cast<QBoxLayout *>(lt)) {
            const int index = boxLayout->indexOf(before);
            if (index != -1) {
                const bool visible = before->isVisible();
                delete boxLayout->takeAt(index);
                if (visible)
                    before->hide();
                before->setParent(nullptr);
                boxLayout->insertWidget(index, after);
                ok = true;
            }
        }
        if (!ok)
            qWarning() << "BoxLayoutHelper::replaceWidget : Unable to replace " << before << " by " << after << " in " << lt;
    }
}  // namespace qdesigner_internal

//  from ../qttools/src/designer/src/lib/shared/qlayout_widget.cpp, line 526, as local:qlayout_widget.cpp:BoxLayoutHelper::state
namespace qdesigner_internal {
using namespace Qt::StringLiterals;
inline BoxLayoutHelper::BoxLayoutState BoxLayoutHelper::state(const QBoxLayout*lt)
    {
        BoxLayoutState rc;
        if (const int count = lt->count()) {
            rc.reserve(count);
            for (int i = 0; i < count; i++)
                if (QWidget *w = lt->itemAt(i)->widget())
                    rc.push_back(w);
        }
        return rc;
    }
}  // namespace qdesigner_internal

//  from ../qttools/src/designer/src/lib/shared/qlayout_widget.cpp, line 538, as local:qlayout_widget.cpp:BoxLayoutHelper::pushState
namespace qdesigner_internal {
using namespace Qt::StringLiterals;
inline void BoxLayoutHelper::pushState(const QDesignerFormEditorInterface *core, const QWidget *w)
    {
        const QBoxLayout *boxLayout = qobject_cast<const QBoxLayout *>(LayoutInfo::managedLayout(core, w));
        Q_ASSERT(boxLayout);
        m_states.push(state(boxLayout));
    }
}  // namespace qdesigner_internal

//  from ../qttools/src/designer/src/lib/shared/qlayout_widget.cpp, line 545, as local:qlayout_widget.cpp:BoxLayoutHelper::findItemOfWidget
namespace qdesigner_internal {
using namespace Qt::StringLiterals;
inline QLayoutItem *BoxLayoutHelper::findItemOfWidget(const LayoutItemVector &lv, QWidget *w)
    {
        for (auto *l : lv) {
            if (l->widget() == w)
                 return l;
        }
        return nullptr;
    }
}  // namespace qdesigner_internal

//  from ../qttools/src/designer/src/lib/shared/qlayout_widget.cpp, line 554, as local:qlayout_widget.cpp:BoxLayoutHelper::disassembleLayout
namespace qdesigner_internal {
using namespace Qt::StringLiterals;
inline BoxLayoutHelper::LayoutItemVector BoxLayoutHelper::disassembleLayout(QLayout *lt)
    {
        // Take items
        const int count = lt->count();
        if (count == 0)
            return LayoutItemVector();
        LayoutItemVector rc;
        rc.reserve(count);
        for (int i = count - 1; i >= 0; i--)
            rc.push_back(lt->takeAt(i));
        return rc;
    }
}  // namespace qdesigner_internal

//  from ../qttools/src/designer/src/lib/shared/qlayout_widget.cpp, line 567, as local:qlayout_widget.cpp:BoxLayoutHelper::popState
namespace qdesigner_internal {
using namespace Qt::StringLiterals;
inline void BoxLayoutHelper::popState(const QDesignerFormEditorInterface *core, QWidget *w)
    {
        QBoxLayout *boxLayout = qobject_cast<QBoxLayout *>(LayoutInfo::managedLayout(core, w));
        Q_ASSERT(boxLayout);
        const BoxLayoutState savedState = m_states.pop();
        const BoxLayoutState currentState = state(boxLayout);
        // Check for equality/empty. Note that this will currently
        // always trigger as box layouts do not have a state apart from
        // the order and there is no layout order editor yet.
        if (savedState == state(boxLayout))
            return;

        Q_ASSERT(savedState.size() == currentState.size());
        // Take items and reassemble in saved order
        const LayoutItemVector items = disassembleLayout(boxLayout);
        for (auto *w : savedState) {
            QLayoutItem *item = findItemOfWidget(items, w);
            Q_ASSERT(item);
            boxLayout->addItem(item);
        }
    }
}  // namespace qdesigner_internal

//  from ../qttools/src/designer/src/lib/shared/qlayout_widget.cpp, line 432, as _ZN18qdesigner_internal12LayoutHelperD2Ev
namespace qdesigner_internal {
using namespace Qt::StringLiterals;
inline LayoutHelper::~LayoutHelper() = default;
}  // namespace qdesigner_internal

//  from ../qttools/src/designer/src/lib/shared/qlayout_widget.cpp, line 430, as _ZN18qdesigner_internal12LayoutHelperC1Ev
namespace qdesigner_internal {
using namespace Qt::StringLiterals;
inline LayoutHelper::LayoutHelper() = default;
}  // namespace qdesigner_internal

//  from ../qttools/src/designer/src/lib/shared/qlayout_widget.cpp, line 434, as _ZN18qdesigner_internal12LayoutHelper7indexOfEPK7QLayoutPK7QWidget
namespace qdesigner_internal {
using namespace Qt::StringLiterals;
inline int LayoutHelper::indexOf(const QLayout *lt, const QWidget *widget)
{
    if (!lt)
        return -1;

    const int itemCount = lt->count();
    for (int i = 0; i < itemCount; i++)
        if (lt->itemAt(i)->widget() == widget)
            return i;
    return -1;
}
}  // namespace qdesigner_internal

//  from ../qttools/src/designer/src/lib/shared/qlayout_widget.cpp, line 446, as _ZNK18qdesigner_internal12LayoutHelper8itemInfoEP7QLayoutPK7QWidget
namespace qdesigner_internal {
using namespace Qt::StringLiterals;
inline QRect LayoutHelper::itemInfo(QLayout *lt, const QWidget *widget) const
{
    const int index = indexOf(lt, widget);
    if (index == -1) {
        qWarning() << "LayoutHelper::itemInfo: " << widget << " not in layout " << lt;
        return QRect(0, 0, 1, 1);
    }
    return itemInfo(lt, index);
}
}  // namespace qdesigner_internal

//  from ../qttools/src/designer/src/lib/shared/qlayout_widget.cpp, line 37, as local:qlayout_widget.cpp:debugLayout
enum { debugLayout = 0 };

//  from ../qttools/src/designer/src/lib/shared/qlayout_widget.cpp, line 58, as local:qlayout_widget.cpp:getGridItemPosition
namespace {
inline void getGridItemPosition(QGridLayout *gridLayout, int index,
    int *row, int *column, int *rowspan, int *colspan)
{
    gridLayout->getItemPosition(index, row, column, rowspan, colspan);
}
}  // namespace

//  from ../qttools/src/designer/src/lib/shared/qlayout_widget.cpp, line 64, as local:qlayout_widget.cpp:gridItemInfo
namespace {
inline QRect gridItemInfo(QGridLayout *grid, int index)
{
    int row, column, rowSpan, columnSpan;
    // getItemPosition is not const, grmbl..
    grid->getItemPosition(index, &row, &column, &rowSpan, &columnSpan);
    return QRect(column, row, columnSpan, rowSpan);
}
}  // namespace

//  from ../qttools/src/designer/src/lib/shared/qlayout_widget.cpp, line 75, as local:qlayout_widget.cpp:getGridItemPosition@75
namespace {
inline void getGridItemPosition(QFormLayout *formLayout, int index, int *row, int *column, int *rowspan, int *colspan)
{
    qdesigner_internal::getFormLayoutItemPosition(formLayout, index, row, column, rowspan, colspan);
}
}  // namespace

//  from ../qttools/src/designer/src/lib/shared/qlayout_widget.cpp, line 105, as local:qlayout_widget.cpp:createGridSpacer
static inline QSpacerItem *createGridSpacer()
{
    return new QSpacerItem(0, 0);
}

//  from ../qttools/src/designer/src/lib/shared/qlayout_widget.cpp, line 166, as local:qlayout_widget.cpp:findGridItemAt
inline template <class GridLikeLayout>
int findGridItemAt(GridLikeLayout *gridLayout, int at_row, int at_column)
{
    Q_ASSERT(gridLayout);
    const int count = gridLayout->count();
    for (int index = 0; index <  count; index++) {
        int row, column, rowspan, colspan;
        getGridItemPosition(gridLayout, index, &row, &column, &rowspan, &colspan);
        if (at_row >= row && at_row < (row + rowspan)
            && at_column >= column && at_column < (column + colspan)) {
            return index;
        }
    }
    return -1;
}

//  from ../qttools/src/designer/src/lib/shared/qlayout_widget.cpp, line 182, as local:qlayout_widget.cpp:removeEmptyCellsOnGrid
template <class GridLikeLayout>
static bool removeEmptyCellsOnGrid(GridLikeLayout *grid, const QRect &area)
{
    // check if there are any items in the way. Should be only spacers
    // Unique out items that span rows/columns.
    QList<int> indexesToBeRemoved;
    indexesToBeRemoved.reserve(grid->count());
    const int rightColumn = area.x() + area.width();
    const int bottomRow = area.y() + area.height();
    for (int c = area.x(); c < rightColumn; c++)
        for (int r = area.y(); r < bottomRow; r++) {
            const int index = findGridItemAt(grid, r ,c);
            if (index != -1)
                if (QLayoutItem *item = grid->itemAt(index)) {
                    if (qdesigner_internal::LayoutInfo::isEmptyItem(item)) {
                        if (indexesToBeRemoved.indexOf(index) == -1)
                            indexesToBeRemoved.push_back(index);
                    } else {
                        return false;
                    }
                }
        }
    // remove, starting from last
    if (!indexesToBeRemoved.isEmpty()) {
        std::stable_sort(indexesToBeRemoved.begin(), indexesToBeRemoved.end());
        std::reverse(indexesToBeRemoved.begin(), indexesToBeRemoved.end());
        for (auto i : std::as_const(indexesToBeRemoved))
            delete grid->takeAt(i);
    }
    return true;
}

//  from ../qttools/src/designer/src/lib/shared/qlayout_widget.cpp, line 593, as local:qlayout_widget.cpp:GridLayoutState
namespace qdesigner_internal {
using namespace Qt::StringLiterals;
struct GridLayoutState {
        GridLayoutState() = default;

        void fromLayout(QGridLayout *l);
        void applyToLayout(const QDesignerFormEditorInterface *core, QWidget *w) const;

        void insertRow(int row);
        void insertColumn(int column);

        bool simplify(const QRect &r, bool testOnly);
        void removeFreeRow(int row);
        void removeFreeColumn(int column);


        // State of a cell in one dimension
        enum DimensionCellState {
            Free,
            Spanned,  // Item spans it
            Occupied  // Item bordering on it
        };
        // Horiontal, Vertical pair of state
        using CellState = std::pair<DimensionCellState, DimensionCellState>;
        using CellStates = QList<CellState>;

        // Figure out states of a cell and return as a flat vector of
        // [column1, column2,...] (address as  row * columnCount + col)
        static CellStates cellStates(const QList<QRect> &rects, int numRows, int numColumns);

        QHash<QWidget *, QRect> widgetItemMap;
        QHash<QWidget *, Qt::Alignment> widgetAlignmentMap;

        int rowCount = 0;
        int colCount = 0;
    };
}  // namespace qdesigner_internal

//  from ../qttools/src/designer/src/lib/shared/qlayout_widget.cpp, line 643, as local:qlayout_widget.cpp:GridLayoutState::cellStates
namespace qdesigner_internal {
using namespace Qt::StringLiterals;
inline GridLayoutState::CellStates GridLayoutState::cellStates(const QList<QRect> &rects, int numRows, int numColumns)
    {
        CellStates rc = CellStates(numRows * numColumns, CellState(Free, Free));
        for (const auto &rect : rects) {
            const int leftColumn = rect.x();
            const int topRow = rect.y();
            const int rightColumn = leftColumn + rect.width() - 1;
            const int bottomRow = topRow + rect.height() - 1;
            for (int r = topRow; r <= bottomRow; r++)
                for (int c = leftColumn; c <= rightColumn; c++) {
                    const int flatIndex = r * numColumns + c;
                    // Bordering horizontally?
                    DimensionCellState &horizState = rc[flatIndex].first;
                    if (c == leftColumn || c == rightColumn) {
                        horizState = Occupied;
                    } else {
                        if (horizState < Spanned)
                            horizState = Spanned;
                    }
                    // Bordering vertically?
                    DimensionCellState &vertState = rc[flatIndex].second;
                    if (r == topRow || r == bottomRow) {
                        vertState = Occupied;
                    } else {
                        if (vertState < Spanned)
                            vertState = Spanned;
                    }
                }
        }
        if (debugLayout) {
            qDebug() << "GridLayoutState::cellStates: " << numRows << " x " << numColumns;
            for (int r = 0; r < numRows; r++)
                for (int c = 0; c < numColumns; c++)
                    qDebug() << "  Row: " << r << " column: " << c <<  rc[r * numColumns + c];
        }
        return rc;
    }
}  // namespace qdesigner_internal

//  from ../qttools/src/designer/src/lib/shared/qlayout_widget.cpp, line 681, as local:qlayout_widget.cpp:GridLayoutState::fromLayout
namespace qdesigner_internal {
using namespace Qt::StringLiterals;
inline void GridLayoutState::fromLayout(QGridLayout *l)
    {
        rowCount = l->rowCount();
        colCount = l->columnCount();
        const int count = l->count();
        for (int i = 0; i < count; i++) {
            QLayoutItem *item = l->itemAt(i);
            if (!LayoutInfo::isEmptyItem(item)) {
                widgetItemMap.insert(item->widget(), gridItemInfo(l, i));
                if (item->alignment())
                    widgetAlignmentMap.insert(item->widget(), item->alignment());
            }
        }
    }
}  // namespace qdesigner_internal

//  from ../qttools/src/designer/src/lib/shared/qlayout_widget.cpp, line 740, as local:qlayout_widget.cpp:GridLayoutState::insertRow
namespace qdesigner_internal {
using namespace Qt::StringLiterals;
inline void GridLayoutState::insertRow(int row)
    {
        rowCount++;
        for (auto it = widgetItemMap.begin(), iend = widgetItemMap.end(); it != iend; ++it) {
            const int topRow = it.value().y();
            if (topRow >= row) {
                it.value().translate(0, 1);
            } else {  //Over  it: Does it span it -> widen?
                const int rowSpan = it.value().height();
                if (rowSpan > 1 && topRow + rowSpan > row)
                    it.value().setHeight(rowSpan + 1);
            }
        }
    }
}  // namespace qdesigner_internal

//  from ../qttools/src/designer/src/lib/shared/qlayout_widget.cpp, line 755, as local:qlayout_widget.cpp:GridLayoutState::insertColumn
namespace qdesigner_internal {
using namespace Qt::StringLiterals;
inline void GridLayoutState::insertColumn(int column)
    {
        colCount++;
        for (auto it = widgetItemMap.begin(), iend = widgetItemMap.end(); it != iend; ++it) {
            const int leftColumn = it.value().x();
            if (leftColumn >= column) {
                it.value().translate(1, 0);
            } else { // Left of it: Does it span it -> widen?
                const int colSpan = it.value().width();
                if (colSpan  > 1 &&  leftColumn + colSpan > column)
                    it.value().setWidth(colSpan + 1);
            }
        }
    }
}  // namespace qdesigner_internal

//  from ../qttools/src/designer/src/lib/shared/qlayout_widget.cpp, line 775, as local:qlayout_widget.cpp:GridLayoutState::simplify
namespace qdesigner_internal {
using namespace Qt::StringLiterals;
inline bool GridLayoutState::simplify(const QRect &r, bool testOnly)
    {
        // figure out free rows/columns.
        QList<bool> occupiedRows(rowCount, false);
        QList<bool> occupiedColumns(colCount, false);
        // Mark everything outside restriction rectangle as occupied
        const int restrictionLeftColumn = r.x();
        const int restrictionRightColumn = restrictionLeftColumn + r.width();
        const int restrictionTopRow = r.y();
        const int restrictionBottomRow = restrictionTopRow + r.height();
        if (restrictionLeftColumn > 0 || restrictionRightColumn < colCount ||
            restrictionTopRow     > 0 || restrictionBottomRow   < rowCount) {
            for (int r = 0; r <  rowCount; r++)
                if (r < restrictionTopRow || r >= restrictionBottomRow)
                    occupiedRows[r] = true;
            for (int c = 0; c < colCount; c++)
                if (c < restrictionLeftColumn ||  c >= restrictionRightColumn)
                    occupiedColumns[c] = true;
        }
        // figure out free fields and tick off occupied rows and columns
        const CellStates cs = cellStates(widgetItemMap.values(), rowCount, colCount);
        for (int r = 0; r < rowCount; r++)
            for (int c = 0; c < colCount; c++) {
                const CellState &state = cs[r * colCount  + c];
                if (state.first == Occupied)
                    occupiedColumns[c] = true;
                if (state.second == Occupied)
                    occupiedRows[r] = true;
            }
        // Any free rows/columns?
        if (occupiedRows.indexOf(false) ==  -1 && occupiedColumns.indexOf(false) == -1)
            return false;
        if (testOnly)
            return true;
        // remove rows
        for (int r = rowCount - 1; r >= 0; r--)
            if (!occupiedRows[r])
                removeFreeRow(r);
        // remove columns
        for (int c = colCount - 1; c >= 0; c--)
            if (!occupiedColumns[c])
                removeFreeColumn(c);
        return true;
    }
}  // namespace qdesigner_internal

//  from ../qttools/src/designer/src/lib/shared/qlayout_widget.cpp, line 820, as local:qlayout_widget.cpp:GridLayoutState::removeFreeRow
namespace qdesigner_internal {
using namespace Qt::StringLiterals;
inline void GridLayoutState::removeFreeRow(int removeRow)
    {
        for (auto it = widgetItemMap.begin(), iend = widgetItemMap.end(); it != iend; ++it) {
            const int r = it.value().y();
            Q_ASSERT(r != removeRow); // Free rows only
            if (r < removeRow) { // Does the item span it? - shrink it
                const int rowSpan = it.value().height();
                if (rowSpan > 1) {
                    const int bottomRow = r + rowSpan;
                    if (bottomRow > removeRow)
                        it.value().setHeight(rowSpan - 1);
                }
            } else
                if (r > removeRow) // Item below it? - move.
                    it.value().translate(0, -1);
        }
        rowCount--;
    }
}  // namespace qdesigner_internal

//  from ../qttools/src/designer/src/lib/shared/qlayout_widget.cpp, line 839, as local:qlayout_widget.cpp:GridLayoutState::removeFreeColumn
namespace qdesigner_internal {
using namespace Qt::StringLiterals;
inline void GridLayoutState::removeFreeColumn(int removeColumn)
    {
        for (auto it = widgetItemMap.begin(), iend = widgetItemMap.end(); it != iend; ++it) {
            const int c = it.value().x();
            Q_ASSERT(c != removeColumn); // Free columns only
            if (c < removeColumn) { // Does the item span it? - shrink it
                const int colSpan = it.value().width();
                if (colSpan > 1) {
                    const int rightColumn = c + colSpan;
                    if (rightColumn > removeColumn)
                        it.value().setWidth(colSpan - 1);
                }
            } else
                if (c > removeColumn) // Item to the right of it?  - move.
                    it.value().translate(-1, 0);
        }
        colCount--;
    }
}  // namespace qdesigner_internal

//  from ../qttools/src/designer/src/lib/shared/qlayout_widget.cpp, line 859, as local:qlayout_widget.cpp:GridLayoutHelper
namespace qdesigner_internal {
using namespace Qt::StringLiterals;
class GridLayoutHelper : public  LayoutHelper {
    public:
        GridLayoutHelper() = default;

        QRect itemInfo(QLayout *lt, int index) const override;
        void insertWidget(QLayout *lt, const QRect &info, QWidget *w) override;
        void removeWidget(QLayout *lt, QWidget *widget) override;
        void replaceWidget(QLayout *lt, QWidget *before, QWidget *after) override;

        void pushState(const QDesignerFormEditorInterface *core, const QWidget *widgetWithManagedLayout) override;
        void popState(const QDesignerFormEditorInterface *core, QWidget *widgetWithManagedLayout) override;

        bool canSimplify(const QDesignerFormEditorInterface *core, const QWidget *widgetWithManagedLayout, const QRect &restrictionArea) const override;
        void simplify(const QDesignerFormEditorInterface *core, QWidget *widgetWithManagedLayout, const QRect &restrictionArea) override;

        static void insertRow(QGridLayout *grid, int row);

    private:
        QStack<GridLayoutState> m_states;
    };
}  // namespace qdesigner_internal

//  from ../qttools/src/designer/src/lib/shared/qlayout_widget.cpp, line 880, as local:qlayout_widget.cpp:GridLayoutHelper::insertRow
namespace qdesigner_internal {
using namespace Qt::StringLiterals;
inline void GridLayoutHelper::insertRow(QGridLayout *grid, int row)
    {
        GridLayoutState state;
        state.fromLayout(grid);
        state.insertRow(row);
        QDesignerFormWindowInterface *fw = QDesignerFormWindowInterface::findFormWindow(grid);
        state.applyToLayout(fw->core(), grid->parentWidget());
    }
}  // namespace qdesigner_internal

//  from ../qttools/src/designer/src/lib/shared/qlayout_widget.cpp, line 889, as local:qlayout_widget.cpp:GridLayoutHelper::itemInfo
namespace qdesigner_internal {
using namespace Qt::StringLiterals;
inline QRect GridLayoutHelper::itemInfo(QLayout * lt, int index) const
    {
        QGridLayout *grid = qobject_cast<QGridLayout *>(lt);
        Q_ASSERT(grid);
        return gridItemInfo(grid, index);
    }
}  // namespace qdesigner_internal

//  from ../qttools/src/designer/src/lib/shared/qlayout_widget.cpp, line 896, as local:qlayout_widget.cpp:GridLayoutHelper::insertWidget
namespace qdesigner_internal {
using namespace Qt::StringLiterals;
inline void GridLayoutHelper::insertWidget(QLayout *lt, const QRect &info, QWidget *w)
    {
        QDesignerWidgetItemInstaller wii; // Make sure we use QDesignerWidgetItem.
        QGridLayout *gridLayout = qobject_cast<QGridLayout *>(lt);
        Q_ASSERT(gridLayout);
        // check if there are any items. Should be only spacers, else something is wrong
        const int row = info.y();
        int column = info.x();
        int colSpan = info.width();
        int rowSpan = info.height();
        // If not empty: A multiselection was dropped on an empty item, insert row
        // and spread items along new row
        if (!removeEmptyCellsOnGrid(gridLayout, info)) {
            int freeColumn = -1;
            colSpan = rowSpan = 1;
            // First look to the right for a free column
            const int columnCount = gridLayout->columnCount();
            for (int c = column; c <  columnCount; c++) {
                const int idx = findGridItemAt(gridLayout, row, c);
                if (idx != -1 && LayoutInfo::isEmptyItem(gridLayout->itemAt(idx))) {
                    freeColumn = c;
                    break;
                }
            }
            if (freeColumn != -1) {
                removeEmptyCellsOnGrid(gridLayout, QRect(freeColumn, row, 1, 1));
                column = freeColumn;
            } else {
                GridLayoutHelper::insertRow(gridLayout, row);
                column = 0;
            }
        }
        gridLayout->addWidget(w, row , column, rowSpan, colSpan);
    }
}  // namespace qdesigner_internal

//  from ../qttools/src/designer/src/lib/shared/qlayout_widget.cpp, line 931, as local:qlayout_widget.cpp:GridLayoutHelper::removeWidget
namespace qdesigner_internal {
using namespace Qt::StringLiterals;
inline void GridLayoutHelper::removeWidget(QLayout *lt, QWidget *widget)
    {
        QGridLayout *gridLayout = qobject_cast<QGridLayout *>(lt);
        Q_ASSERT(gridLayout);
        const int index = gridLayout->indexOf(widget);
        if (index == -1) {
            qWarning() << "GridLayoutHelper::removeWidget : Attempt to remove " << widget <<  " which is not in the layout.";
            return;
        }
        // delete old item and pad with  by spacer items
        int row, column, rowspan, colspan;
        gridLayout->getItemPosition(index, &row, &column, &rowspan, &colspan);
        delete gridLayout->takeAt(index);
        const int rightColumn = column + colspan;
        const int bottomRow = row +  rowspan;
        for (int c = column; c < rightColumn; c++)
            for (int r = row; r < bottomRow; r++)
                gridLayout->addItem(createGridSpacer(), r, c);
    }
}  // namespace qdesigner_internal

//  from ../qttools/src/designer/src/lib/shared/qlayout_widget.cpp, line 951, as local:qlayout_widget.cpp:GridLayoutHelper::replaceWidget
namespace qdesigner_internal {
using namespace Qt::StringLiterals;
inline void GridLayoutHelper::replaceWidget(QLayout *lt, QWidget *before, QWidget *after)
    {
        bool ok = false;
        QDesignerWidgetItemInstaller wii; // Make sure we use QDesignerWidgetItem.
        if (QGridLayout *gridLayout = qobject_cast<QGridLayout *>(lt)) {
            const int index = gridLayout->indexOf(before);
            if (index != -1) {
                int row, column, rowSpan, columnSpan;
                gridLayout->getItemPosition (index,  &row, &column, &rowSpan, &columnSpan);
                const bool visible = before->isVisible();
                delete gridLayout->takeAt(index);
                if (visible)
                    before->hide();
                before->setParent(nullptr);
                gridLayout->addWidget(after, row, column, rowSpan, columnSpan);
                ok = true;
            }
        }
        if (!ok)
            qWarning() << "GridLayoutHelper::replaceWidget : Unable to replace " << before << " by " << after << " in " << lt;
    }
}  // namespace qdesigner_internal

//  from ../qttools/src/designer/src/lib/shared/qlayout_widget.cpp, line 973, as local:qlayout_widget.cpp:GridLayoutHelper::pushState
namespace qdesigner_internal {
using namespace Qt::StringLiterals;
inline void GridLayoutHelper::pushState(const QDesignerFormEditorInterface *core, const QWidget *widgetWithManagedLayout)
    {
        QGridLayout *gridLayout = qobject_cast<QGridLayout *>(LayoutInfo::managedLayout(core, widgetWithManagedLayout));
        Q_ASSERT(gridLayout);
        GridLayoutState gs;
        gs.fromLayout(gridLayout);
        m_states.push(gs);
    }
}  // namespace qdesigner_internal

//  from ../qttools/src/designer/src/lib/shared/qlayout_widget.cpp, line 982, as local:qlayout_widget.cpp:GridLayoutHelper::popState
namespace qdesigner_internal {
using namespace Qt::StringLiterals;
inline void GridLayoutHelper::popState(const QDesignerFormEditorInterface *core, QWidget *widgetWithManagedLayout)
    {
        Q_ASSERT(!m_states.isEmpty());
        const GridLayoutState state = m_states.pop();
        state.applyToLayout(core, widgetWithManagedLayout);
    }
}  // namespace qdesigner_internal

//  from ../qttools/src/designer/src/lib/shared/qlayout_widget.cpp, line 989, as local:qlayout_widget.cpp:GridLayoutHelper::canSimplify
namespace qdesigner_internal {
using namespace Qt::StringLiterals;
inline bool GridLayoutHelper::canSimplify(const QDesignerFormEditorInterface *core, const QWidget *widgetWithManagedLayout, const QRect &restrictionArea) const
    {
        QGridLayout *gridLayout = qobject_cast<QGridLayout *>(LayoutInfo::managedLayout(core, widgetWithManagedLayout));
        Q_ASSERT(gridLayout);
        GridLayoutState gs;
        gs.fromLayout(gridLayout);
        return gs.simplify(restrictionArea, true);
    }
}  // namespace qdesigner_internal
//  -----------------------------------------------------------------------

//  A qdesigner_internal::LayoutHelper that Python can take functions over in. Every qdesigner_internal::LayoutHelper
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef const QRect * (*Cuteqdesigner_internal_LayoutHelperCall0)(const void *, QLayout *, int, int *);
typedef void (*Cuteqdesigner_internal_LayoutHelperCall1)(const void *, QLayout *, const QRect *, QWidget *, int *);
typedef void (*Cuteqdesigner_internal_LayoutHelperCall2)(const void *, QLayout *, QWidget *, int *);
typedef void (*Cuteqdesigner_internal_LayoutHelperCall3)(const void *, QLayout *, QWidget *, QWidget *, int *);
typedef bool (*Cuteqdesigner_internal_LayoutHelperCall4)(const void *, const QDesignerFormEditorInterface *, const QWidget *, const QRect *, int *);
typedef void (*Cuteqdesigner_internal_LayoutHelperCall5)(const void *, const QDesignerFormEditorInterface *, QWidget *, const QRect *, int *);
typedef void (*Cuteqdesigner_internal_LayoutHelperCall6)(const void *, const QDesignerFormEditorInterface *, const QWidget *, int *);
typedef void (*Cuteqdesigner_internal_LayoutHelperCall7)(const void *, const QDesignerFormEditorInterface *, QWidget *, int *);
class Cuteqdesigner_internal_LayoutHelper : public qdesigner_internal::LayoutHelper {
public:
  using qdesigner_internal::LayoutHelper::LayoutHelper;
  void *taken[8] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK18qdesigner_internal12LayoutHelper8itemInfoEP7QLayouti")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18qdesigner_internal12LayoutHelper12insertWidgetEP7QLayoutRK5QRectP7QWidget")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18qdesigner_internal12LayoutHelper12removeWidgetEP7QLayoutP7QWidget")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18qdesigner_internal12LayoutHelper13replaceWidgetEP7QLayoutP7QWidgetS4_")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK18qdesigner_internal12LayoutHelper11canSimplifyEPK28QDesignerFormEditorInterfacePK7QWidgetRK5QRect")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18qdesigner_internal12LayoutHelper8simplifyEPK28QDesignerFormEditorInterfaceP7QWidgetRK5QRect")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18qdesigner_internal12LayoutHelper9pushStateEPK28QDesignerFormEditorInterfacePK7QWidget")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18qdesigner_internal12LayoutHelper8popStateEPK28QDesignerFormEditorInterfaceP7QWidget")) {
      taken[7] = call;
      return true;
    }
    return false;
  }

  //  QRect qdesigner_internal::LayoutHelper::itemInfo(QLayout *lt, int
  //      index) const
  QRect itemInfo(QLayout *lt, int index) const override {
    if (taken[0]) {
      int handled = 0;
      Cuteqdesigner_internal_LayoutHelperCall0 call = reinterpret_cast<Cuteqdesigner_internal_LayoutHelperCall0>(taken[0]);
      const QRect * given = call(this, lt, index, &handled);
      if (handled && given) return *given;
    }
    return {};
  }

  //  void qdesigner_internal::LayoutHelper::insertWidget(QLayout *lt,
  //      const QRect &info, QWidget *w)
  void insertWidget(QLayout *lt, const QRect &info, QWidget *w) override {
    if (taken[1]) {
      int handled = 0;
      Cuteqdesigner_internal_LayoutHelperCall1 call = reinterpret_cast<Cuteqdesigner_internal_LayoutHelperCall1>(taken[1]);
      call(this, lt, &info, w, &handled);
      if (handled) return;
    }
  }

  //  void qdesigner_internal::LayoutHelper::removeWidget(QLayout *lt,
  //      QWidget *widget)
  void removeWidget(QLayout *lt, QWidget *widget) override {
    if (taken[2]) {
      int handled = 0;
      Cuteqdesigner_internal_LayoutHelperCall2 call = reinterpret_cast<Cuteqdesigner_internal_LayoutHelperCall2>(taken[2]);
      call(this, lt, widget, &handled);
      if (handled) return;
    }
  }

  //  void qdesigner_internal::LayoutHelper::replaceWidget(QLayout *lt,
  //      QWidget *before, QWidget *after)
  void replaceWidget(QLayout *lt, QWidget *before, QWidget *after) override {
    if (taken[3]) {
      int handled = 0;
      Cuteqdesigner_internal_LayoutHelperCall3 call = reinterpret_cast<Cuteqdesigner_internal_LayoutHelperCall3>(taken[3]);
      call(this, lt, before, after, &handled);
      if (handled) return;
    }
  }

  //  bool qdesigner_internal::LayoutHelper::canSimplify(const
  //      QDesignerFormEditorInterface *core, const QWidget
  //      *widgetWithManagedLayout, const QRect &restrictionArea) const
  bool canSimplify(
      const QDesignerFormEditorInterface *core,
      const QWidget *widgetWithManagedLayout,
      const QRect &restrictionArea) const override {
    if (taken[4]) {
      int handled = 0;
      Cuteqdesigner_internal_LayoutHelperCall4 call = reinterpret_cast<Cuteqdesigner_internal_LayoutHelperCall4>(taken[4]);
      bool given = call(this, core, widgetWithManagedLayout, &restrictionArea, &handled);
      if (handled) return given;
    }
    return {};
  }

  //  void qdesigner_internal::LayoutHelper::simplify(const
  //      QDesignerFormEditorInterface *core, QWidget
  //      *widgetWithManagedLayout, const QRect &restrictionArea)
  void simplify(
      const QDesignerFormEditorInterface *core,
      QWidget *widgetWithManagedLayout,
      const QRect &restrictionArea) override {
    if (taken[5]) {
      int handled = 0;
      Cuteqdesigner_internal_LayoutHelperCall5 call = reinterpret_cast<Cuteqdesigner_internal_LayoutHelperCall5>(taken[5]);
      call(this, core, widgetWithManagedLayout, &restrictionArea, &handled);
      if (handled) return;
    }
  }

  //  void qdesigner_internal::LayoutHelper::pushState(const
  //      QDesignerFormEditorInterface *core, const QWidget
  //      *widgetWithManagedLayout)
  void pushState(
      const QDesignerFormEditorInterface *core,
      const QWidget *widgetWithManagedLayout) override {
    if (taken[6]) {
      int handled = 0;
      Cuteqdesigner_internal_LayoutHelperCall6 call = reinterpret_cast<Cuteqdesigner_internal_LayoutHelperCall6>(taken[6]);
      call(this, core, widgetWithManagedLayout, &handled);
      if (handled) return;
    }
  }

  //  void qdesigner_internal::LayoutHelper::popState(const
  //      QDesignerFormEditorInterface *core, QWidget
  //      *widgetWithManagedLayout)
  void popState(
      const QDesignerFormEditorInterface *core,
      QWidget *widgetWithManagedLayout) override {
    if (taken[7]) {
      int handled = 0;
      Cuteqdesigner_internal_LayoutHelperCall7 call = reinterpret_cast<Cuteqdesigner_internal_LayoutHelperCall7>(taken[7]);
      call(this, core, widgetWithManagedLayout, &handled);
      if (handled) return;
    }
  }
};

//  qdesigner_internal::LayoutHelper::LayoutHelper()
extern "C" Q_DECL_EXPORT
qdesigner_internal::LayoutHelper *ritual_ZN18qdesigner_internal12LayoutHelperC1Ev() {
  return new Cuteqdesigner_internal_LayoutHelper();
}

//  qdesigner_internal::LayoutHelper::~LayoutHelper()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal12LayoutHelperD1Ev(
    qdesigner_internal::LayoutHelper *self) {
  delete self;
}

//  int qdesigner_internal::LayoutHelper::indexOf(const QLayout *lt, const
//      QWidget *widget)
extern "C" Q_DECL_EXPORT
int ritual_ZN18qdesigner_internal12LayoutHelper7indexOfEPK7QLayoutPK7QWidget(
    const QLayout *lt,
    const QWidget *widget) {
  return qdesigner_internal::LayoutHelper::indexOf(lt, widget);
}

//  QRect qdesigner_internal::LayoutHelper::itemInfo(QLayout *lt, const
//      QWidget *widget) const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK18qdesigner_internal12LayoutHelper8itemInfoEP7QLayoutPK7QWidget(
    const qdesigner_internal::LayoutHelper *self,
    QLayout *lt,
    const QWidget *widget) {
  return new QRect(self->itemInfo(lt, widget));
}

//  QRect qdesigner_internal::LayoutHelper::itemInfo(QLayout *lt, int index)
//      const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK18qdesigner_internal12LayoutHelper8itemInfoEP7QLayouti(
    const qdesigner_internal::LayoutHelper *self,
    QLayout *lt,
    int index) {
  return new QRect(self->itemInfo(lt, index));
}

//  void qdesigner_internal::LayoutHelper::insertWidget(QLayout *lt, const
//      QRect &info, QWidget *w)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal12LayoutHelper12insertWidgetEP7QLayoutRK5QRectP7QWidget(
    qdesigner_internal::LayoutHelper *self,
    QLayout *lt,
    const QRect *info,
    QWidget *w) {
  self->insertWidget(lt, *info, w);
}

//  void qdesigner_internal::LayoutHelper::removeWidget(QLayout *lt, QWidget
//      *widget)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal12LayoutHelper12removeWidgetEP7QLayoutP7QWidget(
    qdesigner_internal::LayoutHelper *self,
    QLayout *lt,
    QWidget *widget) {
  self->removeWidget(lt, widget);
}

//  void qdesigner_internal::LayoutHelper::replaceWidget(QLayout *lt, QWidget
//      *before, QWidget *after)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal12LayoutHelper13replaceWidgetEP7QLayoutP7QWidgetS4_(
    qdesigner_internal::LayoutHelper *self,
    QLayout *lt,
    QWidget *before,
    QWidget *after) {
  self->replaceWidget(lt, before, after);
}

//  bool qdesigner_internal::LayoutHelper::canSimplify(const
//      QDesignerFormEditorInterface *core, const QWidget
//      *widgetWithManagedLayout, const QRect &restrictionArea) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18qdesigner_internal12LayoutHelper11canSimplifyEPK28QDesignerFormEditorInterfacePK7QWidgetRK5QRect(
    const qdesigner_internal::LayoutHelper *self,
    const QDesignerFormEditorInterface *core,
    const QWidget *widgetWithManagedLayout,
    const QRect *restrictionArea) {
  return self->canSimplify(core, widgetWithManagedLayout, *restrictionArea);
}

//  void qdesigner_internal::LayoutHelper::simplify(const
//      QDesignerFormEditorInterface *core, QWidget *widgetWithManagedLayout,
//      const QRect &restrictionArea)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal12LayoutHelper8simplifyEPK28QDesignerFormEditorInterfaceP7QWidgetRK5QRect(
    qdesigner_internal::LayoutHelper *self,
    const QDesignerFormEditorInterface *core,
    QWidget *widgetWithManagedLayout,
    const QRect *restrictionArea) {
  self->simplify(core, widgetWithManagedLayout, *restrictionArea);
}

//  void qdesigner_internal::LayoutHelper::pushState(const
//      QDesignerFormEditorInterface *core, const QWidget
//      *widgetWithManagedLayout)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal12LayoutHelper9pushStateEPK28QDesignerFormEditorInterfacePK7QWidget(
    qdesigner_internal::LayoutHelper *self,
    const QDesignerFormEditorInterface *core,
    const QWidget *widgetWithManagedLayout) {
  self->pushState(core, widgetWithManagedLayout);
}

//  void qdesigner_internal::LayoutHelper::popState(const
//      QDesignerFormEditorInterface *core, QWidget *widgetWithManagedLayout)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal12LayoutHelper8popStateEPK28QDesignerFormEditorInterfaceP7QWidget(
    qdesigner_internal::LayoutHelper *self,
    const QDesignerFormEditorInterface *core,
    QWidget *widgetWithManagedLayout) {
  self->popState(core, widgetWithManagedLayout);
}

//  a Python function taken by a Cuteqdesigner_internal_LayoutHelper, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_qdesigner_internal_LayoutHelper(
    qdesigner_internal::LayoutHelper *self,
    const char *key,
    void *call) {
  return static_cast<Cuteqdesigner_internal_LayoutHelper *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of qdesigner_internal::LayoutHelper, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_qdesigner_internal_LayoutHelper() {
  return new QMetaType(QMetaType::fromType<qdesigner_internal::LayoutHelper>());
}
