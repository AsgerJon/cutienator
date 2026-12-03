//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qtoolbarlayout_p.h, Qt 6.12.0. Edited
//  by hand on 2026-11-26: added are 2 rituals that lean on what moc writes
//  for a class of the part Qt keeps to itself, whose ritual file carries
//  moc's output, drafted by a copy of the generator that lets those names
//  through. A copy of a meta-object is a second one: 'qobject_cast' between
//  it and Qt's own does not match. Edited by hand on 2026-11-27: code taken
//  from Qt's source no longer stands under defined(Q_OS_LINUX), which Qt
//  does not write there; its rituals no longer stand under
//  defined(Q_OS_LINUX), as the code taken from Qt they call no longer does.
//  Edited by hand on 2026-11-30: for macOS Qt's QMainWindowPrivate (defined
//  in qmainwindow.cpp alone), qt_mainwindow_layout, lcUnifiedToolBar,
//  QMainWindowLayout::registerUnifiedToolBarArea and
//  updateUnifiedToolBarArea are taken from Qt's source, as
//  updateMacBorderMetrics calls them there and Qt's library for macOS
//  exports none of them. Kept as it is when the generator runs again.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/6.12.0/QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(toolbar)
#if QT_CONFIG(toolbar)
#include <QtWidgets/6.12.0/QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/6.12.0/QtWidgets/private/qtoolbarlayout_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qrect.h>
#include <QtCore/qsize.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/qapplication.h>
#include <QtWidgets/qaction.h>
#include <QtWidgets/qwidgetaction.h>
#include <QtWidgets/qtoolbar.h>
#include <QtWidgets/qstyleoption.h>
#if QT_CONFIG(toolbutton)
#include <QtWidgets/qtoolbutton.h>
#endif
#include <QtWidgets/qmenu.h>
#include <QtCore/qdebug.h>
#include <QtCore/qmath.h>
#ifdef Q_OS_MACOS
#include <QtGui/qpa/qplatformnativeinterface.h>
#endif
#include <QtWidgets/private/qmainwindowlayout_p.h>
#if QT_CONFIG(toolbutton)
#include <QtWidgets/private/qtoolbarextension_p.h>
#endif
#include <QtWidgets/private/qtoolbarlayout_p.h>
#include <QtWidgets/private/qtoolbarseparator_p.h>
#include <QtWidgets/private/qtoolbarextension_p.h>
#include <QtGui/qevent.h>
#include <QtWidgets/qstyle.h>
#include <QtWidgets/qstylepainter.h>
#include <QtWidgets/qstyleoption.h>
#include <QtWidgets/private/qtoolbarseparator_p.h>
#include <QtWidgets/qstyle.h>
#include <QtWidgets/qstyleoption.h>
#include <QtWidgets/qtoolbar.h>
#include <QtGui/qpainter.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

#if defined(Q_OS_MACOS)
//  Taken by hand on 2026-11-30 for macOS, where Qt's library exports
//  none of these: updateMacBorderMetrics below calls qt_mainwindow_layout
//  and registerUnifiedToolBarArea there; QMainWindowPrivate, which Qt
//  defines in qmainwindow.cpp alone, is what qt_mainwindow_layout reads.
#include <QtGui/qpa/qplatformwindow_p.h>
#include <QtCore/qoperatingsystemversion.h>
#include <QtWidgets/private/qwidget_p.h>

//  from src/widgets/widgets/qmainwindow.cpp, line 41, taken by hand
class QMainWindowPrivate : public QWidgetPrivate
{
    Q_DECLARE_PUBLIC(QMainWindow)
public:
    inline QMainWindowPrivate()
        : layout(nullptr), explicitIconSize(false), toolButtonStyle(Qt::ToolButtonIconOnly)
#ifdef Q_OS_MACOS
            , useUnifiedToolBar(false)
#endif
    { }
    QPointer<QMainWindowLayout> layout;
    QSize iconSize;
    bool explicitIconSize;
    Qt::ToolButtonStyle toolButtonStyle;
#ifdef Q_OS_MACOS
    bool useUnifiedToolBar;
#endif
    void init();

    static inline QMainWindowLayout *mainWindowLayout(const QMainWindow *mainWindow)
    {
        return mainWindow ? mainWindow->d_func()->layout.data() : static_cast<QMainWindowLayout *>(nullptr);
    }
};

//  from src/widgets/widgets/qmainwindow.cpp, line 66, taken by hand
inline QMainWindowLayout *qt_mainwindow_layout(const QMainWindow *mainWindow)
{
    return QMainWindowPrivate::mainWindowLayout(mainWindow);
}

//  from src/widgets/widgets/qmainwindowlayout.cpp, line 64, taken by hand
Q_STATIC_LOGGING_CATEGORY(lcUnifiedToolBar, "qt.mainwindow.unifiedtoolbar");

//  from src/widgets/widgets/qmainwindowlayout.cpp, line 3475, taken by hand
inline void QMainWindowLayout::registerUnifiedToolBarArea(QWidget *widget, int upper, int lower)
{
    qCDebug(lcUnifiedToolBar) << "Registering unified toolbar area" << upper << lower << "for" << widget;
    m_unifiedToolBarAreas.insert(widget, UnifiedToolBarRange(widget, upper, lower));
    updateUnifiedToolBarArea();
}

//  from src/widgets/widgets/qmainwindowlayout.cpp, line 3500, taken by hand
inline void QMainWindowLayout::updateUnifiedToolBarArea()
{
    qCDebug(lcUnifiedToolBar) << "Updating unified toolbar area";

    QWindow *window = parentWidget()->windowHandle();
    if (!window) {
        qCDebug(lcUnifiedToolBar) << "No window yet, skipping";
        return;
    }

    // Find consecutive registered border areas, starting from the top.
    std::vector<UnifiedToolBarRange> ranges(m_unifiedToolBarAreas.cbegin(), m_unifiedToolBarAreas.cend());
    std::sort(ranges.begin(), ranges.end());

    // We account for the height of the titlebar and any native NSToolBars
    // by taking the safe area top margin into account.
    const auto safeAreaMargins = QWidgetPrivate::get(parentWidget())->safeAreaMargins();
    int height = safeAreaMargins.top();

    for (UnifiedToolBarRange range : ranges) {
        bool enabled = m_enabledUnifiedToolBarAreas.value(range.widget, false);
        qCDebug(lcUnifiedToolBar) << "Considering" << (enabled ? "enabled" : "disabled")
            << "toolbar area" << range.upper << range.lower << "for" << range.widget;

        // Skip disabled ranges (typically hidden tool bars)
        // FIXME: This effectively adds a border below each toolbar
        // in a stack if one of them is hidden. Why do we do this?
        if (!enabled)
            continue;

        // Is this sub-range adjacent to or overlapping the
        // existing total border area range? If so merge
        // it into the total range,
        if (range.upper <= (height + 1))
            height = qMax(height, range.lower);
        else
            break;
    }

    QSize unifiedToolBarAreaSize(window->width(), height);
    if (unifiedToolBarAreaSize == m_unifiedToolBarAreaSize)
        return;

    qCDebug(lcUnifiedToolBar) << "New unified toolbar area size is" << unifiedToolBarAreaSize;
    m_unifiedToolBarAreaSize = unifiedToolBarAreaSize;

    // macOS Tahoe and above uses a fully transparent titlebar with no material,
    // while for earlier versions we need to manage a visual effects view ourselves.
    if (QOperatingSystemVersion::current() < QOperatingSystemVersion::MacOSTahoe) {
        if (auto *cocoaWindow = window->nativeInterface<QNativeInterface::Private::QCocoaWindow>()) {
            cocoaWindow->manageVisualEffectArea(quintptr(this), QRect(QPoint(), m_unifiedToolBarAreaSize),
                NSVisualEffectMaterial(3) /* NSVisualEffectMaterialTitlebar */,
                NSVisualEffectBlendingMode(1) /* NSVisualEffectBlendingModeWithinWindow */,
                NSVisualEffectState(0) /* NSVisualEffectStateFollowsWindowActiveState */);
        }
    }
}
#endif  // defined(Q_OS_MACOS)

using namespace Qt::StringLiterals;

//  from src/widgets/widgets/qtoolbarlayout.cpp, line 308, as local:qtoolbarlayout.cpp:defaultWidgetAction
static bool defaultWidgetAction(QToolBarItem *item)
{
    QWidgetAction *a = qobject_cast<QWidgetAction*>(item->action);
    return a != nullptr && a->defaultWidget() == item->widget();
}

//  from src/widgets/widgets/qtoolbarlayout.cpp, line 196, as _ZN14QToolBarLayout10invalidateEv
inline void QToolBarLayout::invalidate()
{
    dirty = true;
    QLayout::invalidate();
}

//  from src/widgets/widgets/qtoolbarlayout.cpp, line 340, as _ZN14QToolBarLayout11setGeometryERK5QRect
inline void QToolBarLayout::setGeometry(const QRect &rect)
{
    QToolBar *tb = qobject_cast<QToolBar*>(parentWidget());
    if (!tb)
        return;
    QStyle *style = tb->style();
    QStyleOptionToolBar opt;
    tb->initStyleOption(&opt);
    const QMargins margins = contentsMargins();
    const int extensionExtent = style->pixelMetric(QStyle::PM_ToolBarExtensionExtent, &opt, tb);
    Qt::Orientation o = tb->orientation();

    QLayout::setGeometry(rect);

    updateMacBorderMetrics();

    bool ranOutOfSpace = false;
    if (!animating)
        ranOutOfSpace = layoutActions(rect.size());

    if (expanded || animating || ranOutOfSpace) {
        Qt::ToolBarArea area = Qt::TopToolBarArea;
        if (QMainWindow *win = qobject_cast<QMainWindow*>(tb->parentWidget()))
            area = win->toolBarArea(tb);
        QSize hint = sizeHint();

        QPoint pos;
        rpick(o, pos) = pick(o, rect.bottomRight()) -
                pick(o, QSize(margins.bottom(), margins.right())) - extensionExtent + 2;
        if (area == Qt::LeftToolBarArea || area == Qt::TopToolBarArea)
            rperp(o, pos) = perp(o, rect.topLeft()) +
                    perp(o, QSize(margins.top(), margins.left()));
        else
            rperp(o, pos) = perp(o, rect.bottomRight()) -
                    perp(o, QSize(margins.bottom(), margins.right())) -
                    (perp(o, hint) - perp(o, margins)) + 1;
        QSize size;
        rpick(o, size) = extensionExtent;
        rperp(o, size) = perp(o, hint) - perp(o, margins);
        QRect r(pos, size);

        if (o == Qt::Horizontal)
            r = QStyle::visualRect(parentWidget()->layoutDirection(), rect, r);

        extension->setGeometry(r);

        if (extension->isHidden())
            extension->show();
    } else {
        if (!extension->isHidden())
            extension->hide();
    }
}

//  from src/widgets/widgets/qtoolbarlayout.cpp, line 141, as _ZN14QToolBarLayout6takeAtEi
inline QLayoutItem *QToolBarLayout::takeAt(int index)
{
    if (index < 0 || index >= items.size())
        return nullptr;
    QToolBarItem *item = items.takeAt(index);

    if (popupMenu)
        popupMenu->removeAction(item->action);

    QWidgetAction *widgetAction = qobject_cast<QWidgetAction*>(item->action);
    if (widgetAction != nullptr && item->customWidget) {
        widgetAction->releaseWidget(item->widget());
    } else {
        // destroy the QToolButton/QToolBarSeparator
        item->widget()->hide();
        item->widget()->deleteLater();
    }

    invalidate();
    return item;
}

//  from src/widgets/widgets/qtoolbarlayout.cpp, line 128, as _ZN14QToolBarLayout7addItemEP11QLayoutItem
inline void QToolBarLayout::addItem(QLayoutItem*)
{
    qWarning("QToolBarLayout::addItem(): please use addAction() instead");
    return;
}

//  from src/widgets/widgets/qtoolbarextension.cpp, line 15, as _ZN17QToolBarExtensionC1EP7QWidget
inline QToolBarExtension::QToolBarExtension(QWidget *parent)
    : QToolButton(parent)
    , m_orientation(Qt::Horizontal)
{
    setObjectName("qt_toolbar_ext_button"_L1);
    setAutoRaise(true);
    setOrientation(m_orientation);
    setSizePolicy(QSizePolicy::Minimum, QSizePolicy::Minimum);
    setCheckable(true);
}

//  from src/widgets/widgets/qtoolbarlayout.cpp, line 657, as _ZNK14QToolBarLayout11minimumSizeEv
inline QSize QToolBarLayout::minimumSize() const
{
    if (dirty)
        updateGeomArray();
    return minSize;
}

//  from src/widgets/widgets/qtoolbarlayout.cpp, line 202, as _ZNK14QToolBarLayout19expandingDirectionsEv
inline Qt::Orientations QToolBarLayout::expandingDirections() const
{
    if (dirty)
        updateGeomArray();
    QToolBar *tb = qobject_cast<QToolBar*>(parentWidget());
    if (!tb)
        return {};
    Qt::Orientation o = tb->orientation();
    return expanding ? Qt::Orientations(o) : Qt::Orientations{};
}

//  from src/widgets/widgets/qtoolbarlayout.cpp, line 184, as _ZNK14QToolBarLayout5countEv
inline int QToolBarLayout::count() const
{
    return items.size();
}

//  from src/widgets/widgets/qtoolbarlayout.cpp, line 134, as _ZNK14QToolBarLayout6itemAtEi
inline QLayoutItem *QToolBarLayout::itemAt(int index) const
{
    if (index < 0 || index >= items.size())
        return nullptr;
    return items.at(index);
}

//  from src/widgets/widgets/qtoolbarlayout.cpp, line 189, as _ZNK14QToolBarLayout7isEmptyEv
inline bool QToolBarLayout::isEmpty() const
{
    if (dirty)
        updateGeomArray();
    return empty;
}

//  from src/widgets/widgets/qtoolbarlayout.cpp, line 664, as _ZNK14QToolBarLayout8sizeHintEv
inline QSize QToolBarLayout::sizeHint() const
{
    if (dirty)
        updateGeomArray();
    return hint;
}

//  from src/widgets/widgets/qtoolbarlayout.cpp, line 36, as _ZN12QToolBarItemC1EP7QWidget
inline QToolBarItem::QToolBarItem(QWidget *widget)
    : QWidgetItem(widget), action(nullptr), customWidget(false)
{
}

//  from src/widgets/widgets/qtoolbarseparator.cpp, line 21, as _ZN17QToolBarSeparatorC1EP8QToolBar
inline QToolBarSeparator::QToolBarSeparator(QToolBar *parent)
    : QWidget(parent), orient(parent->orientation())
{ setSizePolicy(QSizePolicy::Minimum, QSizePolicy::Minimum); }

//  from src/widgets/widgets/qtoolbarlayout.cpp, line 41, as _ZNK12QToolBarItem7isEmptyEv
inline bool QToolBarItem::isEmpty() const
{
    return action == nullptr || !action->isVisible();
}

//  from src/widgets/widgets/qtoolbarlayout.cpp, line 67, as _ZN14QToolBarLayoutD1Ev
inline QToolBarLayout::~QToolBarLayout()
{
    while (!items.isEmpty()) {
        QToolBarItem *item = items.takeFirst();
        if (QWidgetAction *widgetAction = qobject_cast<QWidgetAction*>(item->action)) {
            if (item->customWidget)
                widgetAction->releaseWidget(item->widget());
        }
        delete item;
    }
}

//  from src/widgets/widgets/qtoolbarlayout.cpp, line 163, as _ZN14QToolBarLayout12insertActionEiP7QAction
inline void QToolBarLayout::insertAction(int index, QAction *action)
{
    index = qMax(0, index);
    index = qMin(items.size(), index);

    QToolBarItem *item = createItem(action);
    if (item) {
        items.insert(index, item);
        invalidate();
    }
}

//  from src/widgets/widgets/qtoolbarlayout.cpp, line 175, as _ZNK14QToolBarLayout7indexOfEPK7QAction
inline int QToolBarLayout::indexOf(const QAction *action) const
{
    for (int i = 0; i < items.size(); ++i) {
        if (items.at(i)->action == action)
            return i;
    }
    return -1;
}

//  from src/widgets/widgets/qtoolbarlayout.cpp, line 394, as _ZN14QToolBarLayout13layoutActionsERK5QSize
inline bool QToolBarLayout::layoutActions(const QSize &size)
{
    if (dirty)
        updateGeomArray();

    QRect rect(0, 0, size.width(), size.height());

    QList<QWidget*> showWidgets, hideWidgets;

    QToolBar *tb = qobject_cast<QToolBar*>(parentWidget());
    if (!tb)
        return false;
    QStyle *style = tb->style();
    QStyleOptionToolBar opt;
    tb->initStyleOption(&opt);
    const int handleExtent = movable()
            ? style->pixelMetric(QStyle::PM_ToolBarHandleExtent, &opt, tb) : 0;
    const QMargins margins = contentsMargins();
    const int spacing = this->spacing();
    const int extensionExtent = style->pixelMetric(QStyle::PM_ToolBarExtensionExtent, &opt, tb);
    Qt::Orientation o = tb->orientation();
    bool extensionMenuContainsOnlyWidgetActions = true;

    int space = pick(o, rect.size()) - pick(o, margins) - handleExtent;
    if (space <= 0)
        return false;  // nothing to do.

    if (popupMenu)
        popupMenu->clear();

    bool ranOutOfSpace = false;
    int rows = 0;
    int rowPos = perp(o, rect.topLeft()) + perp(o, QSize(margins.top(), margins.left()));
    int i = 0;
    while (i < items.size()) {
        QList<QLayoutStruct> a = geomArray;

        int start = i;
        int size = 0;
        int prev = -1;
        int rowHeight = 0;
        int count = 0;
        int maximumSize = 0;
        bool expansiveRow = false;
        for (; i < items.size(); ++i) {
            if (a[i].empty)
                continue;

            int newSize = size + (count == 0 ? 0 : spacing) + a[i].minimumSize;
            if (prev != -1 && newSize > space) {
                if (rows == 0)
                    ranOutOfSpace = true;
                // do we have to move the previous item to the next line to make space for
                // the extension button?
                if (count > 1 && size + spacing + extensionExtent > space)
                    i = prev;
                break;
            }

            if (expanded)
                rowHeight = qMax(rowHeight, perp(o, items.at(i)->sizeHint()));
            expansiveRow = expansiveRow || a[i].expansive;
            size = newSize;
            maximumSize += spacing + (a[i].expansive ? a[i].maximumSize : a[i].smartSizeHint());
            prev = i;
            ++count;
        }

        // stretch at the end
        a[i].sizeHint = 0;
        a[i].maximumSize = QWIDGETSIZE_MAX;
        a[i].minimumSize = 0;
        a[i].expansive = true;
        a[i].stretch = 0;
        a[i].empty = true;

        if (expansiveRow && maximumSize < space) {
            expansiveRow = false;
            a[i].maximumSize = space - maximumSize;
        }

        qGeomCalc(a, start, i - start + (expansiveRow ? 0 : 1), 0,
                    space - (ranOutOfSpace ? (extensionExtent + spacing) : 0),
                    spacing);

        for (int j = start; j < i; ++j) {
            QToolBarItem *item = items.at(j);

            if (a[j].empty) {
                if (!item->widget()->isHidden())
                    hideWidgets << item->widget();
                continue;
            }

            QPoint pos;
            rpick(o, pos) = pick(o, QSize(margins.top(), margins.left())) + handleExtent + a[j].pos;
            rperp(o, pos) = rowPos;
            QSize size;
            rpick(o, size) = a[j].size;
            if (expanded)
                rperp(o, size) = rowHeight;
            else
                rperp(o, size) = perp(o, rect.size()) - perp(o, margins);
            QRect r(pos, size);

            if (o == Qt::Horizontal)
                r = QStyle::visualRect(parentWidget()->layoutDirection(), rect, r);

            item->setGeometry(r);

            if (item->widget()->isHidden())
                showWidgets << item->widget();
        }

        if (!expanded) {
            for (int j = i; j < items.size(); ++j) {
                QToolBarItem *item = items.at(j);
                if (!item->widget()->isHidden())
                    hideWidgets << item->widget();
                if (popupMenu) {
                    if (!defaultWidgetAction(item)) {
                        popupMenu->addAction(item->action);
                        extensionMenuContainsOnlyWidgetActions = false;
                    }
                }
            }
            break;
        }

        rowPos += rowHeight + spacing;
        ++rows;
    }

    // if we are using a popup menu, not the expadning toolbar effect, we cannot move custom
    // widgets into the menu. If only custom widget actions are chopped off, the popup menu
    // is empty. So we show the little extension button to show something is chopped off,
    // but we make it disabled.
    extension->setEnabled(popupMenu == nullptr || !extensionMenuContainsOnlyWidgetActions);

    // we have to do the show/hide here, because it triggers more calls to setGeometry :(
    for (int i = 0; i < showWidgets.size(); ++i)
        showWidgets.at(i)->show();
    for (int i = 0; i < hideWidgets.size(); ++i)
        hideWidgets.at(i)->hide();

    return ranOutOfSpace;
}

//  from src/widgets/widgets/qtoolbarlayout.cpp, line 542, as _ZNK14QToolBarLayout12expandedSizeERK5QSize
inline QSize QToolBarLayout::expandedSize(const QSize &size) const
{
    if (dirty)
        updateGeomArray();

    QToolBar *tb = qobject_cast<QToolBar*>(parentWidget());
    if (!tb)
        return QSize(0, 0);
    QMainWindow *win = qobject_cast<QMainWindow*>(tb->parentWidget());
    Qt::Orientation o = tb->orientation();
    QStyle *style = tb->style();
    QStyleOptionToolBar opt;
    tb->initStyleOption(&opt);
    const int handleExtent = movable()
            ? style->pixelMetric(QStyle::PM_ToolBarHandleExtent, &opt, tb) : 0;
    const QMargins margins = contentsMargins();
    const int spacing = this->spacing();
    const int extensionExtent = style->pixelMetric(QStyle::PM_ToolBarExtensionExtent, &opt, tb);

    int total_w = 0;
    int count = 0;
    for (int x = 0; x < items.size(); ++x) {
        if (!geomArray[x].empty) {
            total_w += (count == 0 ? 0 : spacing) + geomArray[x].minimumSize;
            ++count;
        }
    }
    if (count == 0)
        return QSize(0, 0);

    int min_w = pick(o, size);
    int rows = (int)qSqrt(qreal(count));
    if (rows == 1)
        ++rows;      // we want to expand to at least two rows
    int space = total_w/rows + spacing + extensionExtent;
    space = qMax(space, min_w - pick(o, margins) - handleExtent);
    if (win != nullptr)
        space = qMin(space, pick(o, win->size()) - pick(o, margins) - handleExtent);

    int w = 0;
    int h = 0;
    int i = 0;
    while (i < items.size()) {
        int count = 0;
        int size = 0;
        int prev = -1;
        int rowHeight = 0;
        for (; i < items.size(); ++i) {
            if (geomArray[i].empty)
                continue;

            int newSize = size + (count == 0 ? 0 : spacing) + geomArray[i].minimumSize;
            rowHeight = qMax(rowHeight, perp(o, items.at(i)->sizeHint()));
            if (prev != -1 && newSize > space) {
                if (count > 1 && size + spacing + extensionExtent > space) {
                    size -= spacing + geomArray[prev].minimumSize;
                    i = prev;
                }
                break;
            }

            size = newSize;
            prev = i;
            ++count;
        }

        w = qMax(size, w);
        h += rowHeight + spacing;
    }

    w += pick(Qt::Horizontal, margins) + handleExtent + spacing + extensionExtent;
    w = qMax(w, min_w);
    if (win != nullptr)
        w = qMin(w, pick(o, win->size()));
    h += pick(Qt::Vertical, margins) - spacing; //there is no spacing before the first row

    QSize result;
    rpick(o, result) = w;
    rperp(o, result) = h;
    return result;
}

//  from src/widgets/widgets/qtoolbarlayout.cpp, line 98, as _ZN14QToolBarLayout15setUsePopupMenuEb
inline void QToolBarLayout::setUsePopupMenu(bool set)
{
    if (!dirty && ((popupMenu == nullptr) == set))
        invalidate();
    if (!set) {
        QObject::connect(extension, SIGNAL(clicked(bool)),
                        this, SLOT(setExpanded(bool)), Qt::UniqueConnection);
        extension->setPopupMode(QToolButton::DelayedPopup);
        extension->setMenu(nullptr);
        delete popupMenu;
        popupMenu = nullptr;
    } else {
        QObject::disconnect(extension, SIGNAL(clicked(bool)),
                            this, SLOT(setExpanded(bool)));
        extension->setPopupMode(QToolButton::InstantPopup);
        if (!popupMenu) {
            popupMenu = new QMenu(extension);
        }
        extension->setMenu(popupMenu);
    }
}

//  from src/widgets/widgets/qtoolbarlayout.cpp, line 120, as _ZN14QToolBarLayout17checkUsePopupMenuEv
inline void QToolBarLayout::checkUsePopupMenu()
{
    QToolBar *tb = static_cast<QToolBar *>(parent());
    QMainWindow *mw = qobject_cast<QMainWindow *>(tb->parent());
    Qt::Orientation o = tb->orientation();
    setUsePopupMenu(!mw || tb->isFloating() || perp(o, expandedSize(mw->size())) >= perp(o, mw->size()));
}

//  from src/widgets/widgets/qtoolbarlayout.cpp, line 213, as _ZNK14QToolBarLayout7movableEv
inline bool QToolBarLayout::movable() const
{
    QToolBar *tb = qobject_cast<QToolBar*>(parentWidget());
    if (!tb)
        return false;
    QMainWindow *win = qobject_cast<QMainWindow*>(tb->parentWidget());
    return tb->isMovable() && win != nullptr;
}

//  from src/widgets/widgets/qtoolbarlayout.cpp, line 79, as _ZN14QToolBarLayout22updateMarginAndSpacingEv
inline void QToolBarLayout::updateMarginAndSpacing()
{
    QToolBar *tb = qobject_cast<QToolBar*>(parentWidget());
    if (!tb)
        return;
    QStyle *style = tb->style();
    QStyleOptionToolBar opt;
    tb->initStyleOption(&opt);
    const int margin = style->pixelMetric(QStyle::PM_ToolBarItemMargin, &opt, tb)
            + style->pixelMetric(QStyle::PM_ToolBarFrameWidth, &opt, tb);
    setContentsMargins(margin, margin, margin, margin);
    setSpacing(style->pixelMetric(QStyle::PM_ToolBarItemSpacing, &opt, tb));
}

//  from src/widgets/widgets/qtoolbarlayout.cpp, line 93, as _ZNK14QToolBarLayout13hasExpandFlagEv
inline bool QToolBarLayout::hasExpandFlag() const
{
    return expandFlag;
}

//  from src/widgets/widgets/qtoolbarlayout.cpp, line 314, as _ZN14QToolBarLayout22updateMacBorderMetricsEv
inline void QToolBarLayout::updateMacBorderMetrics()
{
#ifdef Q_OS_MACOS
    QToolBar *tb = qobject_cast<QToolBar*>(parentWidget());
    if (!tb)
        return;

    QRect rect = geometry();

    QMainWindow *mainWindow = qobject_cast<QMainWindow*>(tb->parentWidget());
    if (!mainWindow || !mainWindow->isWindow() || !mainWindow->unifiedTitleAndToolBarOnMac())
        return;

    extern QMainWindowLayout *qt_mainwindow_layout(const QMainWindow *window);
    auto *mainWindowLayout = qt_mainwindow_layout(mainWindow);

    QPoint upper = tb->mapToParent(rect.topLeft());
    QPoint lower = tb->mapToParent(rect.bottomLeft() + QPoint(0, 1));

    if (mainWindow->toolBarArea(tb) == Qt::TopToolBarArea)
        mainWindowLayout->registerUnifiedToolBarArea(tb, upper.y(), lower.y());
    else
        mainWindowLayout->registerUnifiedToolBarArea(tb, 0, 0);
#endif
}

//  from src/widgets/widgets/qtoolbarlayout.cpp, line 222, as _ZNK14QToolBarLayout15updateGeomArrayEv
inline void QToolBarLayout::updateGeomArray() const
{
    if (!dirty)
        return;

    QToolBarLayout *that = const_cast<QToolBarLayout*>(this);

    QToolBar *tb = qobject_cast<QToolBar*>(parentWidget());
    if (!tb)
        return;
    QStyle *style = tb->style();
    QStyleOptionToolBar opt;
    tb->initStyleOption(&opt);
    const int handleExtent = movable()
            ? style->pixelMetric(QStyle::PM_ToolBarHandleExtent, &opt, tb) : 0;
    const QMargins margins = contentsMargins();
    const int spacing = this->spacing();
    const int extensionExtent = style->pixelMetric(QStyle::PM_ToolBarExtensionExtent, &opt, tb);
    Qt::Orientation o = tb->orientation();

    that->minSize = QSize(0, 0);
    that->hint = QSize(0, 0);
    rperp(o, that->minSize) = style->pixelMetric(QStyle::PM_ToolBarHandleExtent, &opt, tb);
    rperp(o, that->hint) = style->pixelMetric(QStyle::PM_ToolBarHandleExtent, &opt, tb);

    that->expanding = false;
    that->empty = false;

    QList<QLayoutStruct> a(items.size() + 1); // + 1 for the stretch

    int count = 0;
    for (int i = 0; i < items.size(); ++i) {
        QToolBarItem *item = items.at(i);

        QSize max = item->maximumSize();
        QSize min = item->minimumSize();
        QSize hint = item->sizeHint();
        Qt::Orientations exp = item->expandingDirections();
        bool empty = item->isEmpty();

        that->expanding = expanding || exp & o;


        if (item->widget()) {
            if ((item->widget()->sizePolicy().horizontalPolicy() & QSizePolicy::ExpandFlag)) {
                that->expandFlag = true;
            }
        }

        if (!empty) {
            if (count == 0) // the minimum size only displays one widget
                rpick(o, that->minSize) += pick(o, min);
            int s = perp(o, minSize);
            rperp(o, that->minSize) = qMax(s, perp(o, min));

            //we only add spacing before item (ie never before the first one)
            rpick(o, that->hint) += (count == 0 ? 0 : spacing) + pick(o, hint);
            s = perp(o, that->hint);
            rperp(o, that->hint) = qMax(s, perp(o, hint));
            ++count;
        }

        a[i].sizeHint = pick(o, hint);
        a[i].maximumSize = pick(o, max);
        a[i].minimumSize = pick(o, min);
        a[i].expansive = exp & o;
        if (o == Qt::Horizontal)
            a[i].stretch = item->widget()->sizePolicy().horizontalStretch();
        else
            a[i].stretch = item->widget()->sizePolicy().verticalStretch();
        a[i].empty = empty;
    }

    that->geomArray = a;
    that->empty = count == 0;

    rpick(o, that->minSize) += handleExtent;
    that->minSize += QSize(pick(Qt::Horizontal, margins), pick(Qt::Vertical, margins));
    if (items.size() > 1)
        rpick(o, that->minSize) += spacing + extensionExtent;

    rpick(o, that->hint) += handleExtent;
    that->hint += QSize(pick(Qt::Horizontal, margins), pick(Qt::Vertical, margins));
    that->dirty = false;
}

//  from src/widgets/widgets/qtoolbarlayout.cpp, line 671, as _ZN14QToolBarLayout10createItemEP7QAction
inline QToolBarItem *QToolBarLayout::createItem(QAction *action)
{
    bool customWidget = false;
    bool standardButtonWidget = false;
    QWidget *widget = nullptr;
    QToolBar *tb = qobject_cast<QToolBar*>(parentWidget());
    if (!tb)
        return (QToolBarItem *)nullptr;

    if (QWidgetAction *widgetAction = qobject_cast<QWidgetAction *>(action)) {
        widget = widgetAction->requestWidget(tb);
        if (widget != nullptr) {
            widget->setAttribute(Qt::WA_LayoutUsesWidgetRect);
            customWidget = true;
        }
    } else if (action->isSeparator()) {
        QToolBarSeparator *sep = new QToolBarSeparator(tb);
        connect(tb, SIGNAL(orientationChanged(Qt::Orientation)),
                sep, SLOT(setOrientation(Qt::Orientation)));
        widget = sep;
    }

    if (!widget) {
        QToolButton *button = new QToolButton(tb);
        button->setAutoRaise(true);
        button->setFocusPolicy(Qt::NoFocus);
        button->setIconSize(tb->iconSize());
        button->setToolButtonStyle(tb->toolButtonStyle());
        QObject::connect(tb, SIGNAL(iconSizeChanged(QSize)),
                         button, SLOT(setIconSize(QSize)));
        QObject::connect(tb, SIGNAL(toolButtonStyleChanged(Qt::ToolButtonStyle)),
                         button, SLOT(setToolButtonStyle(Qt::ToolButtonStyle)));
        button->setDefaultAction(action);
        QObject::connect(button, SIGNAL(triggered(QAction*)), tb, SIGNAL(actionTriggered(QAction*)));
        widget = button;
        standardButtonWidget = true;
    }

    widget->hide();
    QToolBarItem *result = new QToolBarItem(widget);
    if (standardButtonWidget)
        result->setAlignment(Qt::AlignJustify);
    result->customWidget = customWidget;
    result->action = action;
    return result;
}
//  -----------------------------------------------------------------------

//  A QToolBarLayout that Python can take functions over in. Every QToolBarLayout
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(toolbar)
typedef void (*CuteQToolBarLayoutCall0)(const void *, QLayoutItem *, int *);
#endif  // QT_CONFIG(toolbar)
#if QT_CONFIG(toolbar)
typedef void * (*CuteQToolBarLayoutCall1)(const void *, int, int *);
#endif  // QT_CONFIG(toolbar)
#if QT_CONFIG(toolbar)
typedef void * (*CuteQToolBarLayoutCall2)(const void *, int, int *);
#endif  // QT_CONFIG(toolbar)
#if QT_CONFIG(toolbar)
typedef int (*CuteQToolBarLayoutCall3)(const void *, int *);
#endif  // QT_CONFIG(toolbar)
#if QT_CONFIG(toolbar)
typedef bool (*CuteQToolBarLayoutCall4)(const void *, int *);
#endif  // QT_CONFIG(toolbar)
#if QT_CONFIG(toolbar)
typedef void (*CuteQToolBarLayoutCall5)(const void *, int *);
#endif  // QT_CONFIG(toolbar)
#if QT_CONFIG(toolbar)
typedef int (*CuteQToolBarLayoutCall6)(const void *, int *);
#endif  // QT_CONFIG(toolbar)
#if QT_CONFIG(toolbar)
typedef void (*CuteQToolBarLayoutCall7)(const void *, const QRect *, int *);
#endif  // QT_CONFIG(toolbar)
#if QT_CONFIG(toolbar)
typedef const QSize * (*CuteQToolBarLayoutCall8)(const void *, int *);
#endif  // QT_CONFIG(toolbar)
#if QT_CONFIG(toolbar)
typedef const QSize * (*CuteQToolBarLayoutCall9)(const void *, int *);
#endif  // QT_CONFIG(toolbar)
typedef int (*CuteQToolBarLayoutCall10)(const void *, int *);
typedef void (*CuteQToolBarLayoutCall11)(const void *, int, int *);
typedef const QRect * (*CuteQToolBarLayoutCall12)(const void *, int *);
typedef const QSize * (*CuteQToolBarLayoutCall13)(const void *, int *);
typedef int (*CuteQToolBarLayoutCall14)(const void *, const QWidget *, int *);
typedef int (*CuteQToolBarLayoutCall15)(const void *, const QLayoutItem *, int *);
typedef int (*CuteQToolBarLayoutCall16)(const void *, int *);
typedef void * (*CuteQToolBarLayoutCall17)(const void *, QWidget *, QWidget *, int, int *);
typedef void * (*CuteQToolBarLayoutCall18)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQToolBarLayoutCall19)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQToolBarLayoutCall20)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQToolBarLayoutCall21)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQToolBarLayoutCall22)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQToolBarLayoutCall23)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQToolBarLayoutCall24)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQToolBarLayoutCall25)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
typedef bool (*CuteQToolBarLayoutCall26)(const void *, int *);
typedef int (*CuteQToolBarLayoutCall27)(const void *, int, int *);
typedef int (*CuteQToolBarLayoutCall28)(const void *, int, int *);
typedef void * (*CuteQToolBarLayoutCall29)(const void *, int *);
typedef void * (*CuteQToolBarLayoutCall30)(const void *, int *);
class CuteQToolBarLayout : public QToolBarLayout {
public:
  using QToolBarLayout::QToolBarLayout;
  void *taken[31] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(toolbar)
    if (!std::strcmp(key, "_ZN7QLayout7addItemEP11QLayoutItem")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(toolbar)
#if QT_CONFIG(toolbar)
    if (!std::strcmp(key, "_ZNK7QLayout6itemAtEi")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(toolbar)
#if QT_CONFIG(toolbar)
    if (!std::strcmp(key, "_ZN7QLayout6takeAtEi")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(toolbar)
#if QT_CONFIG(toolbar)
    if (!std::strcmp(key, "_ZNK7QLayout5countEv")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(toolbar)
#if QT_CONFIG(toolbar)
    if (!std::strcmp(key, "_ZNK11QLayoutItem7isEmptyEv")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(toolbar)
#if QT_CONFIG(toolbar)
    if (!std::strcmp(key, "_ZN11QLayoutItem10invalidateEv")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(toolbar)
#if QT_CONFIG(toolbar)
    if (!std::strcmp(key, "_ZNK11QLayoutItem19expandingDirectionsEv")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(toolbar)
#if QT_CONFIG(toolbar)
    if (!std::strcmp(key, "_ZN11QLayoutItem11setGeometryERK5QRect")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(toolbar)
#if QT_CONFIG(toolbar)
    if (!std::strcmp(key, "_ZNK11QLayoutItem11minimumSizeEv")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(toolbar)
#if QT_CONFIG(toolbar)
    if (!std::strcmp(key, "_ZNK11QLayoutItem8sizeHintEv")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(toolbar)
    if (!std::strcmp(key, "_ZNK7QLayout7spacingEv")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QLayout10setSpacingEi")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QLayoutItem8geometryEv")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QLayoutItem11maximumSizeEv")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QLayout7indexOfEPK7QWidget")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QLayout7indexOfEPK11QLayoutItem")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QLayoutItem12controlTypesEv")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QLayout13replaceWidgetEP7QWidgetS1_6QFlagsIN2Qt15FindChildOptionEE")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QLayoutItem6layoutEv")) {
      taken[18] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[19] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[20] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[21] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[22] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[23] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[24] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[25] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZNK11QLayoutItem17hasHeightForWidthEv")) {
      taken[26] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QLayoutItem14heightForWidthEi")) {
      taken[27] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QLayoutItem21minimumHeightForWidthEi")) {
      taken[28] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QLayoutItem6widgetEv")) {
      taken[29] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QLayoutItem10spacerItemEv")) {
      taken[30] = call;
      return true;
    }
    return false;
  }

#if QT_CONFIG(toolbar)
  //  void QToolBarLayout::addItem(QLayoutItem *item)
  void addItem(QLayoutItem *item) override {
    if (taken[0]) {
      int handled = 0;
      CuteQToolBarLayoutCall0 call = reinterpret_cast<CuteQToolBarLayoutCall0>(taken[0]);
      call(this, item, &handled);
      if (handled) return;
    }
    QToolBarLayout::addItem(item);
  }
#endif  // QT_CONFIG(toolbar)

#if QT_CONFIG(toolbar)
  //  QLayoutItem *QToolBarLayout::itemAt(int index) const
  QLayoutItem *itemAt(int index) const override {
    if (taken[1]) {
      int handled = 0;
      CuteQToolBarLayoutCall1 call = reinterpret_cast<CuteQToolBarLayoutCall1>(taken[1]);
      void * given = call(this, index, &handled);
      if (handled) return static_cast<QLayoutItem *>(given);
    }
    return QToolBarLayout::itemAt(index);
  }
#endif  // QT_CONFIG(toolbar)

#if QT_CONFIG(toolbar)
  //  QLayoutItem *QToolBarLayout::takeAt(int index)
  QLayoutItem *takeAt(int index) override {
    if (taken[2]) {
      int handled = 0;
      CuteQToolBarLayoutCall2 call = reinterpret_cast<CuteQToolBarLayoutCall2>(taken[2]);
      void * given = call(this, index, &handled);
      if (handled) return static_cast<QLayoutItem *>(given);
    }
    return QToolBarLayout::takeAt(index);
  }
#endif  // QT_CONFIG(toolbar)

#if QT_CONFIG(toolbar)
  //  int QToolBarLayout::count() const
  int count() const override {
    if (taken[3]) {
      int handled = 0;
      CuteQToolBarLayoutCall3 call = reinterpret_cast<CuteQToolBarLayoutCall3>(taken[3]);
      int given = call(this, &handled);
      if (handled) return given;
    }
    return QToolBarLayout::count();
  }
#endif  // QT_CONFIG(toolbar)

#if QT_CONFIG(toolbar)
  //  bool QToolBarLayout::isEmpty() const
  bool isEmpty() const override {
    if (taken[4]) {
      int handled = 0;
      CuteQToolBarLayoutCall4 call = reinterpret_cast<CuteQToolBarLayoutCall4>(taken[4]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QToolBarLayout::isEmpty();
  }
#endif  // QT_CONFIG(toolbar)

#if QT_CONFIG(toolbar)
  //  void QToolBarLayout::invalidate()
  void invalidate() override {
    if (taken[5]) {
      int handled = 0;
      CuteQToolBarLayoutCall5 call = reinterpret_cast<CuteQToolBarLayoutCall5>(taken[5]);
      call(this, &handled);
      if (handled) return;
    }
    QToolBarLayout::invalidate();
  }
#endif  // QT_CONFIG(toolbar)

#if QT_CONFIG(toolbar)
  //  Qt::Orientations QToolBarLayout::expandingDirections() const
  Qt::Orientations expandingDirections() const override {
    if (taken[6]) {
      int handled = 0;
      CuteQToolBarLayoutCall6 call = reinterpret_cast<CuteQToolBarLayoutCall6>(taken[6]);
      int given = call(this, &handled);
      if (handled) return QFlags<Qt::Orientation>::fromInt(given);
    }
    return QToolBarLayout::expandingDirections();
  }
#endif  // QT_CONFIG(toolbar)

#if QT_CONFIG(toolbar)
  //  void QToolBarLayout::setGeometry(const QRect &r)
  void setGeometry(const QRect &r) override {
    if (taken[7]) {
      int handled = 0;
      CuteQToolBarLayoutCall7 call = reinterpret_cast<CuteQToolBarLayoutCall7>(taken[7]);
      call(this, &r, &handled);
      if (handled) return;
    }
    QToolBarLayout::setGeometry(r);
  }
#endif  // QT_CONFIG(toolbar)

#if QT_CONFIG(toolbar)
  //  QSize QToolBarLayout::minimumSize() const
  QSize minimumSize() const override {
    if (taken[8]) {
      int handled = 0;
      CuteQToolBarLayoutCall8 call = reinterpret_cast<CuteQToolBarLayoutCall8>(taken[8]);
      const QSize * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QToolBarLayout::minimumSize();
  }
#endif  // QT_CONFIG(toolbar)

#if QT_CONFIG(toolbar)
  //  QSize QToolBarLayout::sizeHint() const
  QSize sizeHint() const override {
    if (taken[9]) {
      int handled = 0;
      CuteQToolBarLayoutCall9 call = reinterpret_cast<CuteQToolBarLayoutCall9>(taken[9]);
      const QSize * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QToolBarLayout::sizeHint();
  }
#endif  // QT_CONFIG(toolbar)

  //  int QLayout::spacing() const
  int spacing() const override {
    if (taken[10]) {
      int handled = 0;
      CuteQToolBarLayoutCall10 call = reinterpret_cast<CuteQToolBarLayoutCall10>(taken[10]);
      int given = call(this, &handled);
      if (handled) return given;
    }
    return QLayout::spacing();
  }

  //  void QLayout::setSpacing(int a0)
  void setSpacing(int a0) override {
    if (taken[11]) {
      int handled = 0;
      CuteQToolBarLayoutCall11 call = reinterpret_cast<CuteQToolBarLayoutCall11>(taken[11]);
      call(this, a0, &handled);
      if (handled) return;
    }
    QLayout::setSpacing(a0);
  }

  //  QRect QLayout::geometry() const
  QRect geometry() const override {
    if (taken[12]) {
      int handled = 0;
      CuteQToolBarLayoutCall12 call = reinterpret_cast<CuteQToolBarLayoutCall12>(taken[12]);
      const QRect * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QLayout::geometry();
  }

  //  QSize QLayout::maximumSize() const
  QSize maximumSize() const override {
    if (taken[13]) {
      int handled = 0;
      CuteQToolBarLayoutCall13 call = reinterpret_cast<CuteQToolBarLayoutCall13>(taken[13]);
      const QSize * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QLayout::maximumSize();
  }

  //  int QLayout::indexOf(const QWidget *a0) const
  int indexOf(const QWidget *a0) const override {
    if (taken[14]) {
      int handled = 0;
      CuteQToolBarLayoutCall14 call = reinterpret_cast<CuteQToolBarLayoutCall14>(taken[14]);
      int given = call(this, a0, &handled);
      if (handled) return given;
    }
    return QLayout::indexOf(a0);
  }

  //  int QLayout::indexOf(const QLayoutItem *a0) const
  int indexOf(const QLayoutItem *a0) const override {
    if (taken[15]) {
      int handled = 0;
      CuteQToolBarLayoutCall15 call = reinterpret_cast<CuteQToolBarLayoutCall15>(taken[15]);
      int given = call(this, a0, &handled);
      if (handled) return given;
    }
    return QLayout::indexOf(a0);
  }

  //  QSizePolicy::ControlTypes QLayout::controlTypes() const
  QSizePolicy::ControlTypes controlTypes() const override {
    if (taken[16]) {
      int handled = 0;
      CuteQToolBarLayoutCall16 call = reinterpret_cast<CuteQToolBarLayoutCall16>(taken[16]);
      int given = call(this, &handled);
      if (handled) return QFlags<QSizePolicy::ControlType>::fromInt(given);
    }
    return QLayout::controlTypes();
  }

  //  QLayoutItem *QLayout::replaceWidget(QWidget *from, QWidget *to,
  //      Qt::FindChildOptions options)
  QLayoutItem *replaceWidget(
      QWidget *from,
      QWidget *to,
      Qt::FindChildOptions options) override {
    if (taken[17]) {
      int handled = 0;
      CuteQToolBarLayoutCall17 call = reinterpret_cast<CuteQToolBarLayoutCall17>(taken[17]);
      void * given = call(this, from, to, static_cast<int>(options.toInt()), &handled);
      if (handled) return static_cast<QLayoutItem *>(given);
    }
    return QLayout::replaceWidget(from, to, options);
  }

  //  QLayout *QLayout::layout()
  QLayout *layout() override {
    if (taken[18]) {
      int handled = 0;
      CuteQToolBarLayoutCall18 call = reinterpret_cast<CuteQToolBarLayoutCall18>(taken[18]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QLayout *>(given);
    }
    return QLayout::layout();
  }

#if !defined(QT_NO_QOBJECT)
  //  void QLayout::childEvent(QChildEvent *e)
  void childEvent(QChildEvent *e) override {
    if (taken[19]) {
      int handled = 0;
      CuteQToolBarLayoutCall19 call = reinterpret_cast<CuteQToolBarLayoutCall19>(taken[19]);
      call(this, e, &handled);
      if (handled) return;
    }
    QLayout::childEvent(e);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[20]) {
      int handled = 0;
      CuteQToolBarLayoutCall20 call = reinterpret_cast<CuteQToolBarLayoutCall20>(taken[20]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[21]) {
      int handled = 0;
      CuteQToolBarLayoutCall21 call = reinterpret_cast<CuteQToolBarLayoutCall21>(taken[21]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[22]) {
      int handled = 0;
      CuteQToolBarLayoutCall22 call = reinterpret_cast<CuteQToolBarLayoutCall22>(taken[22]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[23]) {
      int handled = 0;
      CuteQToolBarLayoutCall23 call = reinterpret_cast<CuteQToolBarLayoutCall23>(taken[23]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[24]) {
      int handled = 0;
      CuteQToolBarLayoutCall24 call = reinterpret_cast<CuteQToolBarLayoutCall24>(taken[24]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[25]) {
      int handled = 0;
      CuteQToolBarLayoutCall25 call = reinterpret_cast<CuteQToolBarLayoutCall25>(taken[25]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::disconnectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  bool QLayoutItem::hasHeightForWidth() const
  bool hasHeightForWidth() const override {
    if (taken[26]) {
      int handled = 0;
      CuteQToolBarLayoutCall26 call = reinterpret_cast<CuteQToolBarLayoutCall26>(taken[26]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QLayoutItem::hasHeightForWidth();
  }

  //  int QLayoutItem::heightForWidth(int a0) const
  int heightForWidth(int a0) const override {
    if (taken[27]) {
      int handled = 0;
      CuteQToolBarLayoutCall27 call = reinterpret_cast<CuteQToolBarLayoutCall27>(taken[27]);
      int given = call(this, a0, &handled);
      if (handled) return given;
    }
    return QLayoutItem::heightForWidth(a0);
  }

  //  int QLayoutItem::minimumHeightForWidth(int a0) const
  int minimumHeightForWidth(int a0) const override {
    if (taken[28]) {
      int handled = 0;
      CuteQToolBarLayoutCall28 call = reinterpret_cast<CuteQToolBarLayoutCall28>(taken[28]);
      int given = call(this, a0, &handled);
      if (handled) return given;
    }
    return QLayoutItem::minimumHeightForWidth(a0);
  }

  //  QWidget *QLayoutItem::widget() const
  QWidget *widget() const override {
    if (taken[29]) {
      int handled = 0;
      CuteQToolBarLayoutCall29 call = reinterpret_cast<CuteQToolBarLayoutCall29>(taken[29]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QWidget *>(given);
    }
    return QLayoutItem::widget();
  }

  //  QSpacerItem *QLayoutItem::spacerItem()
  QSpacerItem *spacerItem() override {
    if (taken[30]) {
      int handled = 0;
      CuteQToolBarLayoutCall30 call = reinterpret_cast<CuteQToolBarLayoutCall30>(taken[30]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QSpacerItem *>(given);
    }
    return QLayoutItem::spacerItem();
  }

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
    return cuteClassMeta ? cuteClassMeta : QToolBarLayout::metaObject();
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
    return QToolBarLayout::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QToolBarLayout::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK14QToolBarLayout10metaObjectEv(
    const QToolBarLayout *self) {
  return self->metaObject();
}

//  void *QToolBarLayout::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN14QToolBarLayout11qt_metacastEPKc(
    QToolBarLayout *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QToolBarLayout::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN14QToolBarLayout11qt_metacallEN11QMetaObject4CallEiPPv(
    QToolBarLayout *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QToolBarLayout::~QToolBarLayout()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QToolBarLayoutD1Ev(QToolBarLayout *self) {
  delete self;
}

//  void QToolBarLayout::addItem(QLayoutItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QToolBarLayout7addItemEP11QLayoutItem(
    QToolBarLayout *self,
    QLayoutItem *item) {
  self->addItem(item);
}

//  QLayoutItem *QToolBarLayout::itemAt(int index) const
extern "C" Q_DECL_EXPORT
QLayoutItem *ritual_ZNK14QToolBarLayout6itemAtEi(
    const QToolBarLayout *self,
    int index) {
  return self->itemAt(index);
}

//  QLayoutItem *QToolBarLayout::takeAt(int index)
extern "C" Q_DECL_EXPORT
QLayoutItem *ritual_ZN14QToolBarLayout6takeAtEi(
    QToolBarLayout *self,
    int index) {
  return self->takeAt(index);
}

//  int QToolBarLayout::count() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK14QToolBarLayout5countEv(const QToolBarLayout *self) {
  return self->count();
}

//  bool QToolBarLayout::isEmpty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14QToolBarLayout7isEmptyEv(const QToolBarLayout *self) {
  return self->isEmpty();
}

//  void QToolBarLayout::invalidate()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QToolBarLayout10invalidateEv(QToolBarLayout *self) {
  self->invalidate();
}

//  Qt::Orientations QToolBarLayout::expandingDirections() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK14QToolBarLayout19expandingDirectionsEv(
    const QToolBarLayout *self) {
  return static_cast<int>(self->expandingDirections().toInt());
}

//  void QToolBarLayout::setGeometry(const QRect &r)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QToolBarLayout11setGeometryERK5QRect(
    QToolBarLayout *self,
    const QRect *r) {
  self->setGeometry(*r);
}

//  QSize QToolBarLayout::minimumSize() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK14QToolBarLayout11minimumSizeEv(
    const QToolBarLayout *self) {
  return new QSize(self->minimumSize());
}

//  QSize QToolBarLayout::sizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK14QToolBarLayout8sizeHintEv(const QToolBarLayout *self) {
  return new QSize(self->sizeHint());
}

//  void QToolBarLayout::insertAction(int index, QAction *action)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QToolBarLayout12insertActionEiP7QAction(
    QToolBarLayout *self,
    int index,
    QAction *action) {
  self->insertAction(index, action);
}

//  int QToolBarLayout::indexOf(const QAction *action) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK14QToolBarLayout7indexOfEPK7QAction(
    const QToolBarLayout *self,
    const QAction *action) {
  return self->indexOf(action);
}

//  bool QToolBarLayout::layoutActions(const QSize &size)
extern "C" Q_DECL_EXPORT
bool ritual_ZN14QToolBarLayout13layoutActionsERK5QSize(
    QToolBarLayout *self,
    const QSize *size) {
  return self->layoutActions(*size);
}

//  QSize QToolBarLayout::expandedSize(const QSize &size) const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK14QToolBarLayout12expandedSizeERK5QSize(
    const QToolBarLayout *self,
    const QSize *size) {
  return new QSize(self->expandedSize(*size));
}

//  void QToolBarLayout::setUsePopupMenu(bool set)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QToolBarLayout15setUsePopupMenuEb(
    QToolBarLayout *self,
    bool set) {
  self->setUsePopupMenu(set);
}

//  void QToolBarLayout::checkUsePopupMenu()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QToolBarLayout17checkUsePopupMenuEv(QToolBarLayout *self) {
  self->checkUsePopupMenu();
}

//  bool QToolBarLayout::movable() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14QToolBarLayout7movableEv(const QToolBarLayout *self) {
  return self->movable();
}

//  void QToolBarLayout::updateMarginAndSpacing()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QToolBarLayout22updateMarginAndSpacingEv(
    QToolBarLayout *self) {
  self->updateMarginAndSpacing();
}

//  bool QToolBarLayout::hasExpandFlag() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14QToolBarLayout13hasExpandFlagEv(
    const QToolBarLayout *self) {
  return self->hasExpandFlag();
}

//  void QToolBarLayout::updateMacBorderMetrics()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QToolBarLayout22updateMacBorderMetricsEv(
    QToolBarLayout *self) {
  self->updateMacBorderMetrics();
}

//  void QToolBarLayout::setExpanded(bool b)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QToolBarLayout11setExpandedEb(QToolBarLayout *self, bool b) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QToolBarLayout")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "setExpanded(bool)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "setExpanded(bool)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(&b)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QToolBarLayout::updateGeomArray() const
extern "C" Q_DECL_EXPORT
void ritual_ZNK14QToolBarLayout15updateGeomArrayEv(
    const QToolBarLayout *self) {
  self->updateGeomArray();
}

//  QToolBarItem *QToolBarLayout::createItem(QAction *action)
extern "C" Q_DECL_EXPORT
QToolBarItem *ritual_ZN14QToolBarLayout10createItemEP7QAction(
    QToolBarLayout *self,
    QAction *action) {
  return self->createItem(action);
}

//  a Python function taken by a CuteQToolBarLayout, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QToolBarLayout(
    QToolBarLayout *self,
    const char *key,
    void *call) {
  return static_cast<CuteQToolBarLayout *>(self)->take(key, call);
}

//  the method list moc wrote for QToolBarLayout, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QToolBarLayout() {
  return &QToolBarLayout::staticMetaObject;
}

//  void QToolBarLayout::addItem(QLayoutItem *item)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN14QToolBarLayout7addItemEP11QLayoutItem(
    QToolBarLayout *self,
    QLayoutItem *item) {
  self->QToolBarLayout::addItem(item);
}

//  QLayoutItem *QToolBarLayout::itemAt(int index) const
extern "C" Q_DECL_EXPORT
QLayoutItem *ritual_own_ZNK14QToolBarLayout6itemAtEi(
    const QToolBarLayout *self,
    int index) {
  return self->QToolBarLayout::itemAt(index);
}

//  QLayoutItem *QToolBarLayout::takeAt(int index)
extern "C" Q_DECL_EXPORT
QLayoutItem *ritual_own_ZN14QToolBarLayout6takeAtEi(
    QToolBarLayout *self,
    int index) {
  return self->QToolBarLayout::takeAt(index);
}

//  int QToolBarLayout::count() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK14QToolBarLayout5countEv(const QToolBarLayout *self) {
  return self->QToolBarLayout::count();
}

//  bool QToolBarLayout::isEmpty() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK14QToolBarLayout7isEmptyEv(const QToolBarLayout *self) {
  return self->QToolBarLayout::isEmpty();
}

//  void QToolBarLayout::invalidate()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN14QToolBarLayout10invalidateEv(QToolBarLayout *self) {
  self->QToolBarLayout::invalidate();
}

//  Qt::Orientations QToolBarLayout::expandingDirections() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK14QToolBarLayout19expandingDirectionsEv(
    const QToolBarLayout *self) {
  return static_cast<int>(
      self->QToolBarLayout::expandingDirections().toInt());
}

//  void QToolBarLayout::setGeometry(const QRect &r)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN14QToolBarLayout11setGeometryERK5QRect(
    QToolBarLayout *self,
    const QRect *r) {
  self->QToolBarLayout::setGeometry(*r);
}

//  QSize QToolBarLayout::minimumSize() const
extern "C" Q_DECL_EXPORT
QSize *ritual_own_ZNK14QToolBarLayout11minimumSizeEv(
    const QToolBarLayout *self) {
  return new QSize(self->QToolBarLayout::minimumSize());
}

//  QSize QToolBarLayout::sizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_own_ZNK14QToolBarLayout8sizeHintEv(
    const QToolBarLayout *self) {
  return new QSize(self->QToolBarLayout::sizeHint());
}

#endif  // QT_CONFIG(toolbar)
#endif  // QT_CONFIG(toolbar)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(toolbar)
#if QT_CONFIG(toolbar)
#include <QtWidgets/6.12.0/QtWidgets/private/qlayoutengine_p.h>
#include <QtCore/qlist.h>

//  reads the data member bool QToolBarLayout::expanded
extern "C" Q_DECL_EXPORT
bool ritual_get_14QToolBarLayout8expanded(QToolBarLayout *self) {
  return self->expanded;
}

//  writes the data member bool QToolBarLayout::expanded
extern "C" Q_DECL_EXPORT
void ritual_set_14QToolBarLayout8expanded(QToolBarLayout *self, bool value) {
  self->expanded = value;
}

//  reads the data member bool QToolBarLayout::animating
extern "C" Q_DECL_EXPORT
bool ritual_get_14QToolBarLayout9animating(QToolBarLayout *self) {
  return self->animating;
}

//  writes the data member bool QToolBarLayout::animating
extern "C" Q_DECL_EXPORT
void ritual_set_14QToolBarLayout9animating(
    QToolBarLayout *self,
    bool value) {
  self->animating = value;
}

//  reads the data member QList<QToolBarItem *> QToolBarLayout::items
extern "C" Q_DECL_EXPORT
QList<QToolBarItem *> *ritual_get_14QToolBarLayout5items(
    QToolBarLayout *self) {
  return &self->items;
}

//  writes the data member QList<QToolBarItem *> QToolBarLayout::items
extern "C" Q_DECL_EXPORT
void ritual_set_14QToolBarLayout5items(
    QToolBarLayout *self,
    const QList<QToolBarItem *> *value) {
  self->items = *value;
}

//  reads the data member QSize QToolBarLayout::hint
extern "C" Q_DECL_EXPORT
QSize *ritual_get_14QToolBarLayout4hint(QToolBarLayout *self) {
  return &self->hint;
}

//  writes the data member QSize QToolBarLayout::hint
extern "C" Q_DECL_EXPORT
void ritual_set_14QToolBarLayout4hint(
    QToolBarLayout *self,
    const QSize *value) {
  self->hint = *value;
}

//  reads the data member QSize QToolBarLayout::minSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_14QToolBarLayout7minSize(QToolBarLayout *self) {
  return &self->minSize;
}

//  writes the data member QSize QToolBarLayout::minSize
extern "C" Q_DECL_EXPORT
void ritual_set_14QToolBarLayout7minSize(
    QToolBarLayout *self,
    const QSize *value) {
  self->minSize = *value;
}

//  reads the data member bool QToolBarLayout::dirty
extern "C" Q_DECL_EXPORT
bool ritual_get_14QToolBarLayout5dirty(QToolBarLayout *self) {
  return self->dirty;
}

//  writes the data member bool QToolBarLayout::dirty
extern "C" Q_DECL_EXPORT
void ritual_set_14QToolBarLayout5dirty(QToolBarLayout *self, bool value) {
  self->dirty = value;
}

//  reads the data member bool QToolBarLayout::expanding
extern "C" Q_DECL_EXPORT
bool ritual_get_14QToolBarLayout9expanding(QToolBarLayout *self) {
  return self->expanding;
}

//  writes the data member bool QToolBarLayout::expanding
extern "C" Q_DECL_EXPORT
void ritual_set_14QToolBarLayout9expanding(
    QToolBarLayout *self,
    bool value) {
  self->expanding = value;
}

//  reads the data member bool QToolBarLayout::empty
extern "C" Q_DECL_EXPORT
bool ritual_get_14QToolBarLayout5empty(QToolBarLayout *self) {
  return self->empty;
}

//  writes the data member bool QToolBarLayout::empty
extern "C" Q_DECL_EXPORT
void ritual_set_14QToolBarLayout5empty(QToolBarLayout *self, bool value) {
  self->empty = value;
}

//  reads the data member bool QToolBarLayout::expandFlag
extern "C" Q_DECL_EXPORT
bool ritual_get_14QToolBarLayout10expandFlag(QToolBarLayout *self) {
  return self->expandFlag;
}

//  writes the data member bool QToolBarLayout::expandFlag
extern "C" Q_DECL_EXPORT
void ritual_set_14QToolBarLayout10expandFlag(
    QToolBarLayout *self,
    bool value) {
  self->expandFlag = value;
}

//  reads the data member QList<QLayoutStruct> QToolBarLayout::geomArray
extern "C" Q_DECL_EXPORT
QList<QLayoutStruct> *ritual_get_14QToolBarLayout9geomArray(
    QToolBarLayout *self) {
  return &self->geomArray;
}

//  writes the data member QList<QLayoutStruct> QToolBarLayout::geomArray
extern "C" Q_DECL_EXPORT
void ritual_set_14QToolBarLayout9geomArray(
    QToolBarLayout *self,
    const QList<QLayoutStruct> *value) {
  self->geomArray = *value;
}

//  reads the data member QRect QToolBarLayout::handRect
extern "C" Q_DECL_EXPORT
QRect *ritual_get_14QToolBarLayout8handRect(QToolBarLayout *self) {
  return &self->handRect;
}

//  writes the data member QRect QToolBarLayout::handRect
extern "C" Q_DECL_EXPORT
void ritual_set_14QToolBarLayout8handRect(
    QToolBarLayout *self,
    const QRect *value) {
  self->handRect = *value;
}

//  reads the data member QToolBarExtension * QToolBarLayout::extension
extern "C" Q_DECL_EXPORT
QToolBarExtension *ritual_get_14QToolBarLayout9extension(
    QToolBarLayout *self) {
  return self->extension;
}

//  writes the data member QToolBarExtension * QToolBarLayout::extension
extern "C" Q_DECL_EXPORT
void ritual_set_14QToolBarLayout9extension(
    QToolBarLayout *self,
    QToolBarExtension *value) {
  self->extension = value;
}

//  reads the data member QMenu * QToolBarLayout::popupMenu
extern "C" Q_DECL_EXPORT
QMenu *ritual_get_14QToolBarLayout9popupMenu(QToolBarLayout *self) {
  return self->popupMenu;
}

//  writes the data member QMenu * QToolBarLayout::popupMenu
extern "C" Q_DECL_EXPORT
void ritual_set_14QToolBarLayout9popupMenu(
    QToolBarLayout *self,
    QMenu *value) {
  self->popupMenu = value;
}

#endif  // QT_CONFIG(toolbar)
#endif  // QT_CONFIG(toolbar)
