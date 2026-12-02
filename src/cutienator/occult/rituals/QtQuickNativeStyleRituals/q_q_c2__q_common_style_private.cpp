//  Written by dev_tooling.RitualGenerator from the records of QtQuickNativeS
//  tyle/6.12.0/QtQuickNativeStyle/private/qqc2qcommonstyle_p_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25: the whole file now stands under the
//  condition Qt builds this module under (macOS and Windows only, as
//  quickcontrols/CMakeLists.txt says), as the module and its global header
//  are not there on Linux. The include of QtWidgets is taken out: its
//  'QStyle' would be ambiguous with that of QQC2. The Cute class and its
//  'take' ritual, taken out on 2026-11-25 as Qt does not export this
//  class, are back since 2026-11-30, with the code of Qt's they fall back
//  on taken from Qt's source; the class stands before the constructor
//  ritual of phase 2, which makes one. Kept as it is when the generator
//  runs again. Edited again on 2026-11-29: the
//  rituals added at the end (phase 2) stand under the same condition, with
//  the code of Qt's they need, which Qt's library offers under no name,
//  taken from Qt's source.
#include <QtCore/qglobal.h>
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#if defined(Q_OS_MACOS) || defined(Q_OS_WIN)
#include <QtQuickNativeStyle/QtQuickNativeStyle>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qqc2qcommonstyle_p_p.h>
#include <QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qqc2qstyleoption_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QCommonStyle *QQC2::QCommonStylePrivate::q_func()
extern "C" Q_DECL_EXPORT
QQC2::QCommonStyle *ritual_ZN4QQC219QCommonStylePrivate6q_funcEv(
    QQC2::QCommonStylePrivate *self) {
  return self->q_func();
}

//  const QCommonStyle *QQC2::QCommonStylePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQC2::QCommonStyle *ritual_ZNK4QQC219QCommonStylePrivate6q_funcEv(
    const QQC2::QCommonStylePrivate *self) {
  return self->q_func();
}

#if QT_CONFIG(quick_itemview)
//  QQC2::QCommonStylePrivate::~QCommonStylePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN4QQC219QCommonStylePrivateD1Ev(
    QQC2::QCommonStylePrivate *self) {
  delete self;
}
#endif  // QT_CONFIG(quick_itemview)

#if QT_CONFIG(quick_itemview)
//  bool QQC2::QCommonStylePrivate::isViewItemCached(const
//      QStyleOptionViewItem &option) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK4QQC219QCommonStylePrivate16isViewItemCachedERKNS_20QStyleOptionViewItemE(
    const QQC2::QCommonStylePrivate *self,
    const QQC2::QStyleOptionViewItem *option) {
  return self->isViewItemCached(*option);
}
#endif  // QT_CONFIG(quick_itemview)

//  void QQC2::QCommonStylePrivate::tabLayout(const QStyleOptionTab *opt,
//      QRect *textRect, QRect *pixmapRect) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK4QQC219QCommonStylePrivate9tabLayoutEPKNS_15QStyleOptionTabEP5QRectS5_(
    const QQC2::QCommonStylePrivate *self,
    const QQC2::QStyleOptionTab *opt,
    QRect *textRect,
    QRect *pixmapRect) {
  self->tabLayout(opt, textRect, pixmapRect);
}

#endif  // defined(Q_OS_MACOS) || defined(Q_OS_WIN)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if defined(Q_OS_MACOS) || defined(Q_OS_WIN)
#include <QtCore/qrect.h>
#include <QtGui/qicon.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickNativeStyle/private/qqc2qstyle_p.h>
#include <QtQuickNativeStyle/private/qqc2qstyle_p_p.h>
#include <QtGui/qpa/qplatformtheme.h>
#include <QtGui/private/qguiapplication_p.h>
#include <QtQuickNativeStyle/private/qqc2qstyleoption_p.h>
#include <QtGui/qpainter.h>
#include <QtGui/qbitmap.h>
#include <QtGui/qpixmapcache.h>
#ifndef QT_NO_DEBUG
#    include <QtCore/qdebug.h>
#endif
#include <limits.h>
#include <algorithm>
#include <QtQuickNativeStyle/private/qqc2qstyleoption_p.h>
#include <QtGui/private/qguiapplication_p.h>
#include <QtCore/qdebug.h>
#include <QtCore/qmath.h>
#include <QtQuickNativeStyle/private/qqc2qcommonstyle_p.h>
#include <QtQuickNativeStyle/private/qqc2qcommonstyle_p_p.h>
#include <QtGui/qpa/qplatformtheme.h>
#include <QtGui/private/qguiapplication_p.h>
#include <QtGui/private/qhexstring_p.h>
#include <QtGui/private/qmath_p.h>
#include <QtQuickNativeStyle/private/qqc2qcommonstylepixmaps_p.h>
#include <QtQuickNativeStyle/private/qqc2qstylehelper_p.h>
#include <QtQuickNativeStyle/private/qqc2qstyleoption_p.h>
#include <QtGui/private/qtextengine_p.h>
#include <QtGui/qbitmap.h>
#include <QtGui/qmatrix4x4.h>
#include <QtGui/qpaintengine.h>
#include <QtGui/qpainter.h>
#include <QtGui/qpainterpath.h>
#include <QtGui/qpixmapcache.h>
#include <QtGui/qtextformat.h>
#include <QtGui/qwindow.h>
#include <QtCore/qcache.h>
#include <QtCore/qdebug.h>
#include <QtCore/qdir.h>
#include <QtCore/qfile.h>
#include <QtCore/qfileinfo.h>
#include <QtCore/qmath.h>
#include <QtCore/qvariant.h>
#if QT_CONFIG(settings)
#include <QtCore/qsettings.h>
#endif
#include <limits.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qcommonstyle.cpp, line 712, as local:qqc2qcommonstyle.cpp:viewItemTextLayout
namespace QQC2 {
static QSizeF viewItemTextLayout(QTextLayout &textLayout, int lineWidth, int maxHeight = -1, int *lastVisibleLine = nullptr)
{
    if (lastVisibleLine)
        *lastVisibleLine = -1;
    qreal height = 0;
    qreal widthUsed = 0;
    textLayout.beginLayout();
    int i = 0;
    while (true) {
        QTextLine line = textLayout.createLine();
        if (!line.isValid())
            break;
        line.setLineWidth(lineWidth);
        line.setPosition(QPointF(0, height));
        height += line.height();
        widthUsed = qMax(widthUsed, line.naturalTextWidth());
        // we assume that the height of the next line is the same as the current one
        if (maxHeight > 0 && lastVisibleLine && height + line.height() > maxHeight) {
            const QTextLine nextLine = textLayout.createLine();
            *lastVisibleLine = nextLine.isValid() ? i : -1;
            break;
        }
        ++i;
    }
    textLayout.endLayout();
    return QSizeF(widthUsed, height);
}
}  // namespace QQC2

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyle.cpp, line 231, as _ZN4QQC26QStyle11alignedRectEN2Qt15LayoutDirectionE6QFlagsINS1_13AlignmentFlagEERK5QSizeRK5QRect
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
namespace QQC2 {
inline QRect QStyle::alignedRect(Qt::LayoutDirection direction, Qt::Alignment alignment, const QSize &size, const QRect &rectangle)
{
    alignment = visualAlignment(direction, alignment);
    int x = rectangle.x();
    int y = rectangle.y();
    int w = size.width();
    int h = size.height();
    if ((alignment & Qt::AlignVCenter) == Qt::AlignVCenter)
        y += rectangle.size().height()/2 - h/2;
    else if ((alignment & Qt::AlignBottom) == Qt::AlignBottom)
        y += rectangle.size().height() - h;
    if ((alignment & Qt::AlignRight) == Qt::AlignRight)
        x += rectangle.size().width() - w;
    else if ((alignment & Qt::AlignHCenter) == Qt::AlignHCenter)
        x += rectangle.size().width()/2 - w/2;
    return QRect(x, y, w, h);
}
}  // namespace QQC2
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyle.cpp, line 262, as _ZN4QQC26QStyle15visualAlignmentEN2Qt15LayoutDirectionE6QFlagsINS1_13AlignmentFlagEE
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
namespace QQC2 {
inline Qt::Alignment QStyle::visualAlignment(Qt::LayoutDirection direction, Qt::Alignment alignment)
{
    return QGuiApplicationPrivate::visualAlignment(direction, alignment);
}
}  // namespace QQC2
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyleoption.cpp, line 27, as _ZN4QQC212QStyleOptionD2Ev
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
namespace QQC2 {
inline QStyleOption::~QStyleOption()
{
}
}  // namespace QQC2
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qcommonstyle.cpp, line 1062, as _ZNK4QQC219QCommonStylePrivate9tabLayoutEPKNS_15QStyleOptionTabEP5QRectS5_
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
namespace QQC2 {
inline void QCommonStylePrivate::tabLayout(const QStyleOptionTab *opt, QRect *textRect, QRect *iconRect) const
{
    Q_ASSERT(textRect);
    Q_ASSERT(iconRect);
    QRect tr = opt->rect;
    bool verticalTabs = opt->shape == QStyleOptionTab::RoundedEast
                        || opt->shape == QStyleOptionTab::RoundedWest
                        || opt->shape == QStyleOptionTab::TriangularEast
                        || opt->shape == QStyleOptionTab::TriangularWest;
    if (verticalTabs)
        tr.setRect(0, 0, tr.height(), tr.width()); // 0, 0 as we will have a translate transform

    int verticalShift = proxyStyle->pixelMetric(QStyle::PM_TabBarTabShiftVertical, opt);
    int horizontalShift = proxyStyle->pixelMetric(QStyle::PM_TabBarTabShiftHorizontal, opt);
    int hpadding = proxyStyle->pixelMetric(QStyle::PM_TabBarTabHSpace, opt) / 2;
    int vpadding = proxyStyle->pixelMetric(QStyle::PM_TabBarTabVSpace, opt) / 2;
    if (opt->shape == QStyleOptionTab::RoundedSouth || opt->shape == QStyleOptionTab::TriangularSouth)
        verticalShift = -verticalShift;
    tr.adjust(hpadding, verticalShift - vpadding, horizontalShift - hpadding, vpadding);
    bool selected = opt->state & QStyle::State_Selected;
    if (selected) {
        tr.setTop(tr.top() - verticalShift);
        tr.setRight(tr.right() - horizontalShift);
    }

    // left widget
    if (!opt->leftButtonSize.isEmpty()) {
        tr.setLeft(tr.left() + 4 +
            (verticalTabs ? opt->leftButtonSize.height() : opt->leftButtonSize.width()));
    }
    // right widget
    if (!opt->rightButtonSize.isEmpty()) {
        tr.setRight(tr.right() - 4 -
            (verticalTabs ? opt->rightButtonSize.height() : opt->rightButtonSize.width()));
    }

    // icon
    if (!opt->icon.isNull()) {
        QSize iconSize = opt->iconSize;
        if (!iconSize.isValid()) {
            int iconExtent = proxyStyle->pixelMetric(QStyle::PM_SmallIconSize);
            iconSize = QSize(iconExtent, iconExtent);
        }
        QSize tabIconSize = opt->icon.actualSize(iconSize,
                        (opt->state & QStyle::State_Enabled) ? QIcon::Normal : QIcon::Disabled,
                        (opt->state & QStyle::State_Selected) ? QIcon::On : QIcon::Off);
        // High-dpi icons do not need adjustment; make sure tabIconSize is not larger than iconSize
        tabIconSize = QSize(qMin(tabIconSize.width(), iconSize.width()), qMin(tabIconSize.height(), iconSize.height()));

        const int offsetX = (iconSize.width() - tabIconSize.width()) / 2;
        *iconRect = QRect(tr.left() + offsetX, tr.center().y() - tabIconSize.height() / 2,
                          tabIconSize.width(), tabIconSize.height());
        if (!verticalTabs)
            *iconRect = QStyle::visualRect(opt->direction, opt->rect, *iconRect);
        tr.setLeft(tr.left() + tabIconSize.width() + 4);
    }

    if (!verticalTabs)
        tr = QStyle::visualRect(opt->direction, opt->rect, tr);

    *textRect = tr;
}
}  // namespace QQC2
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qstyle.cpp, line 200, as _ZN4QQC26QStyle10visualRectEN2Qt15LayoutDirectionERK5QRectS5_
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
namespace QQC2 {
inline QRect QStyle::visualRect(Qt::LayoutDirection direction, const QRect &boundingRect, const QRect &logicalRect)
{
    if (direction == Qt::LeftToRight)
        return logicalRect;
    QRect rect = logicalRect;
    rect.translate(2 * (boundingRect.right() - logicalRect.right()) +
                   logicalRect.width() - boundingRect.width(), 0);
    return rect;
}
}  // namespace QQC2
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qcommonstyle.cpp, line 740, as _ZNK4QQC219QCommonStylePrivate19calculateElidedTextERK7QStringRK11QTextOptionRK5QFontRK5QRect6QFlagsIN2Qt13AlignmentFlagEENSE_13TextElideModeEibP7QPointF
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
namespace QQC2 {
inline QString QCommonStylePrivate::calculateElidedText(const QString &text, const QTextOption &textOption,
                                                 const QFont &font, const QRect &textRect, const Qt::Alignment valign,
                                                 Qt::TextElideMode textElideMode, int flags,
                                                 bool lastVisibleLineShouldBeElided, QPointF *paintStartPosition) const
{
    QTextLayout textLayout(text, font);
    textLayout.setTextOption(textOption);

    // In AlignVCenter mode when more than one line is displayed and the height only allows
    // some of the lines it makes no sense to display those. From a users perspective it makes
    // more sense to see the start of the text instead something inbetween.
    const bool vAlignmentOptimization = paintStartPosition && valign.testFlag(Qt::AlignVCenter);

    int lastVisibleLine = -1;
    viewItemTextLayout(textLayout, textRect.width(), vAlignmentOptimization ? textRect.height() : -1, &lastVisibleLine);

    const QRectF boundingRect = textLayout.boundingRect();
    // don't care about LTR/RTL here, only need the height
    const QRect layoutRect = QStyle::alignedRect(Qt::LayoutDirectionAuto, valign,
                                                 boundingRect.size().toSize(), textRect);

    if (paintStartPosition)
        *paintStartPosition = QPointF(textRect.x(), layoutRect.top());

    QString ret;
    qreal height = 0;
    const int lineCount = textLayout.lineCount();
    for (int i = 0; i < lineCount; ++i) {
        const QTextLine line = textLayout.lineAt(i);
        height += line.height();

        // above visible rect
        if (height + layoutRect.top() <= textRect.top()) {
            if (paintStartPosition)
                paintStartPosition->ry() += line.height();
            continue;
        }

        const int start = line.textStart();
        const int length = line.textLength();
        const bool drawElided = line.naturalTextWidth() > textRect.width();
        bool elideLastVisibleLine = lastVisibleLine == i;
        if (!drawElided && i + 1 < lineCount && lastVisibleLineShouldBeElided) {
            const QTextLine nextLine = textLayout.lineAt(i + 1);
            const int nextHeight = height + nextLine.height() / 2;
            // elide when less than the next half line is visible
            if (nextHeight + layoutRect.top() > textRect.height() + textRect.top())
                elideLastVisibleLine = true;
        }

        QString text = textLayout.text().mid(start, length);
        if (drawElided || elideLastVisibleLine) {
            if (elideLastVisibleLine) {
                if (text.endsWith(QChar::LineSeparator))
                    text.chop(1);
                text += QChar(0x2026);
            }
            const QStackTextEngine engine(text, font);
            ret += engine.elidedText(textElideMode, textRect.width(), flags);

            // no newline for the last line (last visible or real)
            // sometimes drawElided is true but no eliding is done so the text ends
            // with QChar::LineSeparator - don't add another one. This happened with
            // arabic text in the testcase for QTBUG-72805
            if (i < lineCount - 1 &&
                !ret.endsWith(QChar::LineSeparator))
                ret += QChar::LineSeparator;
        } else {
            ret += text;
        }

        // below visible text, can stop
        if ((height + layoutRect.top() >= textRect.bottom()) ||
                (lastVisibleLine >= 0 && lastVisibleLine == i))
            break;
    }
    return ret;
}
}  // namespace QQC2
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qcommonstyle.cpp, line 880, as _ZNK4QQC219QCommonStylePrivate16viewItemDrawTextEP8QPainterPKNS_20QStyleOptionViewItemERK5QRect
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
#if QT_CONFIG(quick_itemview)
namespace QQC2 {
inline void QCommonStylePrivate::viewItemDrawText(QPainter *p, const QStyleOptionViewItem *option, const QRect &rect) const
{
    const int textMargin = proxyStyle->pixelMetric(QStyle::PM_FocusFrameHMargin, nullptr) + 1;

    QRect textRect = rect.adjusted(textMargin, 0, -textMargin, 0); // remove width padding
    const bool wrapText = option->features & QStyleOptionViewItem::WrapText;
    QTextOption textOption;
    textOption.setWrapMode(wrapText ? QTextOption::WordWrap : QTextOption::ManualWrap);
    textOption.setTextDirection(option->direction);
    textOption.setAlignment(QStyle::visualAlignment(option->direction, option->displayAlignment));

    QPointF paintPosition;
    const QString newText = calculateElidedText(option->text, textOption,
                                                option->font, textRect, option->displayAlignment,
                                                option->textElideMode, 0,
                                                true, &paintPosition);

    QTextLayout textLayout(newText, option->font);
    textLayout.setTextOption(textOption);
    viewItemTextLayout(textLayout, textRect.width());
    textLayout.draw(p, paintPosition);
}
}  // namespace QQC2
#endif  // QT_CONFIG(quick_itemview)
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qcommonstyle.cpp, line 911, as _ZNK4QQC219QCommonStylePrivate14viewItemLayoutEPKNS_20QStyleOptionViewItemEP5QRectS5_S5_b
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
#if QT_CONFIG(quick_itemview)
namespace QQC2 {
inline void QCommonStylePrivate::viewItemLayout(const QStyleOptionViewItem *opt,  QRect *checkRect,
                                         QRect *pixmapRect, QRect *textRect, bool sizehint) const
{
    Q_ASSERT(checkRect && pixmapRect && textRect);
    *pixmapRect = QRect(QPoint(0, 0), viewItemSize(opt, Qt::DecorationRole));
    *textRect = QRect(QPoint(0, 0), viewItemSize(opt, Qt::DisplayRole));
    *checkRect = QRect(QPoint(0, 0), viewItemSize(opt, Qt::CheckStateRole));

    const bool hasCheck = checkRect->isValid();
    const bool hasPixmap = pixmapRect->isValid();
    const bool hasText = textRect->isValid();
    const bool hasMargin = (hasText | hasPixmap | hasCheck);
    const int frameHMargin = hasMargin ?
                proxyStyle->pixelMetric(QStyle::PM_FocusFrameHMargin, opt) + 1 : 0;
    const int textMargin = hasText ? frameHMargin : 0;
    const int pixmapMargin = hasPixmap ? frameHMargin : 0;
    const int checkMargin = hasCheck ? frameHMargin : 0;
    const int x = opt->rect.left();
    const int y = opt->rect.top();
    int w, h;

    if (textRect->height() == 0 && (!hasPixmap || !sizehint)) {
        //if there is no text, we still want to have a decent height for the item sizeHint and the editor size
        textRect->setHeight(opt->fontMetrics.height());
    }

    QSize pm(0, 0);
    if (hasPixmap) {
        pm = pixmapRect->size();
        pm.rwidth() += 2 * pixmapMargin;
    }
    if (sizehint) {
        h = qMax(checkRect->height(), qMax(textRect->height(), pm.height()));
        if (opt->decorationPosition == QStyleOptionViewItem::Left
            || opt->decorationPosition == QStyleOptionViewItem::Right) {
            w = textRect->width() + pm.width();
        } else {
            w = qMax(textRect->width(), pm.width());
        }
    } else {
        w = opt->rect.width();
        h = opt->rect.height();
    }

    int cw = 0;
    QRect check;
    if (hasCheck) {
        cw = checkRect->width() + 2 * checkMargin;
        if (sizehint) w += cw;
        if (opt->direction == Qt::RightToLeft) {
            check.setRect(x + w - cw, y, cw, h);
        } else {
            check.setRect(x, y, cw, h);
        }
    }

    QRect display;
    QRect decoration;
    switch (opt->decorationPosition) {
    case QStyleOptionViewItem::Top: {
        if (hasPixmap)
            pm.setHeight(pm.height() + pixmapMargin); // add space
        h = sizehint ? textRect->height() : h - pm.height();

        if (opt->direction == Qt::RightToLeft) {
            decoration.setRect(x, y, w - cw, pm.height());
            display.setRect(x, y + pm.height(), w - cw, h);
        } else {
            decoration.setRect(x + cw, y, w - cw, pm.height());
            display.setRect(x + cw, y + pm.height(), w - cw, h);
        }
        break; }
    case QStyleOptionViewItem::Bottom: {
        if (hasText)
            textRect->setHeight(textRect->height() + textMargin); // add space
        h = sizehint ? textRect->height() + pm.height() : h;

        if (opt->direction == Qt::RightToLeft) {
            display.setRect(x, y, w - cw, textRect->height());
            decoration.setRect(x, y + textRect->height(), w - cw, h - textRect->height());
        } else {
            display.setRect(x + cw, y, w - cw, textRect->height());
            decoration.setRect(x + cw, y + textRect->height(), w - cw, h - textRect->height());
        }
        break; }
    case QStyleOptionViewItem::Left: {
        if (opt->direction == Qt::LeftToRight) {
            decoration.setRect(x + cw, y, pm.width(), h);
            display.setRect(decoration.right() + 1, y, w - pm.width() - cw, h);
        } else {
            display.setRect(x, y, w - pm.width() - cw, h);
            decoration.setRect(display.right() + 1, y, pm.width(), h);
        }
        break; }
    case QStyleOptionViewItem::Right: {
        if (opt->direction == Qt::LeftToRight) {
            display.setRect(x + cw, y, w - pm.width() - cw, h);
            decoration.setRect(display.right() + 1, y, pm.width(), h);
        } else {
            decoration.setRect(x, y, pm.width(), h);
            display.setRect(decoration.right() + 1, y, w - pm.width() - cw, h);
        }
        break; }
    default:
        qWarning("doLayout: decoration position is invalid");
        decoration = *pixmapRect;
        break;
    }

    if (!sizehint) { // we only need to do the internal layout if we are going to paint
        *checkRect = QStyle::alignedRect(opt->direction, Qt::AlignCenter,
                                         checkRect->size(), check);
        *pixmapRect = QStyle::alignedRect(opt->direction, opt->decorationAlignment,
                                          pixmapRect->size(), decoration);
        // the text takes up all available space, unless the decoration is not shown as selected
        if (opt->showDecorationSelected)
            *textRect = display;
        else
            *textRect = QStyle::alignedRect(opt->direction, opt->displayAlignment,
                                            textRect->size().boundedTo(display.size()), display);
    } else {
        *checkRect = check;
        *pixmapRect = decoration;
        *textRect = display;
    }
}
}  // namespace QQC2
#endif  // QT_CONFIG(quick_itemview)
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qcommonstyle.cpp, line 820, as _ZNK4QQC219QCommonStylePrivate12viewItemSizeEPKNS_20QStyleOptionViewItemEi
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
#if QT_CONFIG(quick_itemview)
namespace QQC2 {
inline QSize QCommonStylePrivate::viewItemSize(const QStyleOptionViewItem *option, int role) const
{
    switch (role) {
    case Qt::CheckStateRole:
        if (option->features & QStyleOptionViewItem::HasCheckIndicator)
            return QSize(proxyStyle->pixelMetric(QStyle::PM_IndicatorWidth, option),
                         proxyStyle->pixelMetric(QStyle::PM_IndicatorHeight, option));
        break;
    case Qt::DisplayRole:
        if (option->features & QStyleOptionViewItem::HasDisplay) {
            QTextOption textOption;
            textOption.setWrapMode(QTextOption::WordWrap);
            QTextLayout textLayout(option->text, option->font);
            textLayout.setTextOption(textOption);
            const bool wrapText = option->features & QStyleOptionViewItem::WrapText;
            const int textMargin = proxyStyle->pixelMetric(QStyle::PM_FocusFrameHMargin, option) + 1;
            QRect bounds = option->rect;
            switch (option->decorationPosition) {
            case QStyleOptionViewItem::Left:
            case QStyleOptionViewItem::Right: {
                if (wrapText && bounds.isValid()) {
                    int width = bounds.width() - 2 * textMargin;
                    if (option->features & QStyleOptionViewItem::HasDecoration)
                        width -= option->decorationSize.width() + 2 * textMargin;
                    bounds.setWidth(width);
                } else
                    bounds.setWidth(QFIXED_MAX);
                break;
            }
            case QStyleOptionViewItem::Top:
            case QStyleOptionViewItem::Bottom:
                if (wrapText)
                    bounds.setWidth(bounds.isValid() ? bounds.width() - 2 * textMargin : option->decorationSize.width());
                else
                    bounds.setWidth(QFIXED_MAX);
                break;
            default:
                break;
            }

            if (wrapText && option->features & QStyleOptionViewItem::HasCheckIndicator)
                bounds.setWidth(bounds.width() - proxyStyle->pixelMetric(QStyle::PM_IndicatorWidth) - 2 * textMargin);

            const int lineWidth = bounds.width();
            const QSizeF size = viewItemTextLayout(textLayout, lineWidth);
            return QSize(qCeil(size.width()) + 2 * textMargin, qCeil(size.height()));
        }
        break;
    case Qt::DecorationRole:
        if (option->features & QStyleOptionViewItem::HasDecoration) {
            return option->decorationSize;
        }
        break;
    default:
        break;
    }

    return QSize(0, 0);
}
}  // namespace QQC2
#endif  // QT_CONFIG(quick_itemview)
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/qstyle/qqc2qcommonstyle.cpp, line 1039, as _ZNK4QQC219QCommonStylePrivate19toolButtonElideTextEPKNS_22QStyleOptionToolButtonERK5QRecti
#if !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))  // whole source there
namespace QQC2 {
inline QString QCommonStylePrivate::toolButtonElideText(const QStyleOptionToolButton *option,
                                                 const QRect &textRect, int flags) const
{
    if (option->fontMetrics.horizontalAdvance(option->text) <= textRect.width())
        return option->text;

    QString text = option->text;
    text.replace(QLatin1Char('\n'), QChar::LineSeparator);
    QTextOption textOption;
    textOption.setWrapMode(QTextOption::ManualWrap);
    textOption.setTextDirection(option->direction);

    return calculateElidedText(text, textOption,
                               option->font, textRect, Qt::AlignTop,
                               Qt::ElideMiddle, flags,
                               false, nullptr);
}
}  // namespace QQC2
#endif  // !(defined(Q_OS_MACOS) || defined(Q_OS_WIN))

//  -----------------------------------------------------------------------

#include <cstring>

//  A QQC2::QCommonStylePrivate that Python can take functions over in. Every QQC2::QCommonStylePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQC2_QCommonStylePrivateCall0)(const void *, const QQC2::QStyleOptionTab *, QRect *, QRect *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQQC2_QCommonStylePrivateCall1)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQQC2_QCommonStylePrivate : public QQC2::QCommonStylePrivate {
public:
  using QQC2::QCommonStylePrivate::QCommonStylePrivate;
  void *taken[2] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK4QQC219QCommonStylePrivate9tabLayoutEPKNS_15QStyleOptionTabEP5QRectS5_")) {
      taken[0] = call;
      return true;
    }
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

  //  void QQC2::QCommonStylePrivate::tabLayout(const QStyleOptionTab *opt,
  //      QRect *textRect, QRect *pixmapRect) const
  void tabLayout(
      const QQC2::QStyleOptionTab *opt,
      QRect *textRect,
      QRect *pixmapRect) const override {
    if (taken[0]) {
      int handled = 0;
      CuteQQC2_QCommonStylePrivateCall0 call = reinterpret_cast<CuteQQC2_QCommonStylePrivateCall0>(taken[0]);
      call(this, opt, textRect, pixmapRect, &handled);
      if (handled) return;
    }
    QQC2::QCommonStylePrivate::tabLayout(opt, textRect, pixmapRect);
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[1]) {
      int handled = 0;
      CuteQQC2_QCommonStylePrivateCall1 call = reinterpret_cast<CuteQQC2_QCommonStylePrivateCall1>(taken[1]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QQC2::QCommonStylePrivate::QCommonStylePrivate()
extern "C" Q_DECL_EXPORT
QQC2::QCommonStylePrivate *ritual_ZN4QQC219QCommonStylePrivateC1Ev() {
  return new CuteQQC2_QCommonStylePrivate();
}

#if QT_CONFIG(quick_itemview)
//  reads the data member QRect QQC2::QCommonStylePrivate::decorationRect
extern "C" Q_DECL_EXPORT
QRect *ritual_get_4QQC219QCommonStylePrivate14decorationRect(
    QQC2::QCommonStylePrivate *self) {
  return &self->decorationRect;
}
#endif  // QT_CONFIG(quick_itemview)

#if QT_CONFIG(quick_itemview)
//  writes the data member QRect QQC2::QCommonStylePrivate::decorationRect
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC219QCommonStylePrivate14decorationRect(
    QQC2::QCommonStylePrivate *self,
    const QRect *value) {
  self->decorationRect = *value;
}
#endif  // QT_CONFIG(quick_itemview)

#if QT_CONFIG(quick_itemview)
//  reads the data member QRect QQC2::QCommonStylePrivate::displayRect
extern "C" Q_DECL_EXPORT
QRect *ritual_get_4QQC219QCommonStylePrivate11displayRect(
    QQC2::QCommonStylePrivate *self) {
  return &self->displayRect;
}
#endif  // QT_CONFIG(quick_itemview)

#if QT_CONFIG(quick_itemview)
//  writes the data member QRect QQC2::QCommonStylePrivate::displayRect
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC219QCommonStylePrivate11displayRect(
    QQC2::QCommonStylePrivate *self,
    const QRect *value) {
  self->displayRect = *value;
}
#endif  // QT_CONFIG(quick_itemview)

#if QT_CONFIG(quick_itemview)
//  reads the data member QRect QQC2::QCommonStylePrivate::checkRect
extern "C" Q_DECL_EXPORT
QRect *ritual_get_4QQC219QCommonStylePrivate9checkRect(
    QQC2::QCommonStylePrivate *self) {
  return &self->checkRect;
}
#endif  // QT_CONFIG(quick_itemview)

#if QT_CONFIG(quick_itemview)
//  writes the data member QRect QQC2::QCommonStylePrivate::checkRect
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC219QCommonStylePrivate9checkRect(
    QQC2::QCommonStylePrivate *self,
    const QRect *value) {
  self->checkRect = *value;
}
#endif  // QT_CONFIG(quick_itemview)

#if QT_CONFIG(quick_itemview)
//  reads the data member QStyleOptionViewItem *
//      QQC2::QCommonStylePrivate::cachedOption
extern "C" Q_DECL_EXPORT
QQC2::QStyleOptionViewItem *ritual_get_4QQC219QCommonStylePrivate12cachedOption(
    QQC2::QCommonStylePrivate *self) {
  return self->cachedOption;
}
#endif  // QT_CONFIG(quick_itemview)

#if QT_CONFIG(quick_itemview)
//  writes the data member QStyleOptionViewItem *
//      QQC2::QCommonStylePrivate::cachedOption
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC219QCommonStylePrivate12cachedOption(
    QQC2::QCommonStylePrivate *self,
    QQC2::QStyleOptionViewItem *value) {
  self->cachedOption = value;
}
#endif  // QT_CONFIG(quick_itemview)

//  reads the data member QIcon
//      QQC2::QCommonStylePrivate::tabBarcloseButtonIcon
extern "C" Q_DECL_EXPORT
QIcon *ritual_get_4QQC219QCommonStylePrivate21tabBarcloseButtonIcon(
    QQC2::QCommonStylePrivate *self) {
  return &self->tabBarcloseButtonIcon;
}

//  writes the data member QIcon
//      QQC2::QCommonStylePrivate::tabBarcloseButtonIcon
extern "C" Q_DECL_EXPORT
void ritual_set_4QQC219QCommonStylePrivate21tabBarcloseButtonIcon(
    QQC2::QCommonStylePrivate *self,
    const QIcon *value) {
  self->tabBarcloseButtonIcon = *value;
}

#endif  // defined(Q_OS_MACOS) || defined(Q_OS_WIN)

//  Added by dev_tooling.RitualGenerator on 2026-11-30: the rituals
//  the cute class calls that this file, edited by hand before the
//  generator of 2026-11-26, did not have yet.

#if defined(Q_OS_MACOS) || defined(Q_OS_WIN)
#include <QtCore/qstring.h>
#include <QtGui/qtextoption.h>
#include <QtGui/qfont.h>
#include <QtCore/qsize.h>
#include <cstring>

//  QString QQC2::QCommonStylePrivate::calculateElidedText(const QString
//      &text, const QTextOption &textOption, const QFont &font, const QRect
//      &textRect, const Qt::Alignment valign, Qt::TextElideMode
//      textElideMode, int flags, bool lastVisibleLineShouldBeElided, QPointF
//      *paintStartPosition) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK4QQC219QCommonStylePrivate19calculateElidedTextERK7QStringRK11QTextOptionRK5QFontRK5QRect6QFlagsIN2Qt13AlignmentFlagEENSE_13TextElideModeEibP7QPointF(
    const QQC2::QCommonStylePrivate *self,
    const QString *text,
    const QTextOption *textOption,
    const QFont *font,
    const QRect *textRect,
    int valign,
    Qt::TextElideMode textElideMode,
    int flags,
    bool lastVisibleLineShouldBeElided,
    QPointF *paintStartPosition) {
  return new QString(
      self->calculateElidedText(
          *text,
          *textOption,
          *font,
          *textRect,
          QFlags<Qt::AlignmentFlag>::fromInt(valign),
          textElideMode,
          flags,
          lastVisibleLineShouldBeElided,
          paintStartPosition));
}

#if QT_CONFIG(quick_itemview)
//  void QQC2::QCommonStylePrivate::viewItemDrawText(QPainter *p, const
//      QStyleOptionViewItem *option, const QRect &rect) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK4QQC219QCommonStylePrivate16viewItemDrawTextEP8QPainterPKNS_20QStyleOptionViewItemERK5QRect(
    const QQC2::QCommonStylePrivate *self,
    QPainter *p,
    const QQC2::QStyleOptionViewItem *option,
    const QRect *rect) {
  self->viewItemDrawText(p, option, *rect);
}
#endif  // QT_CONFIG(quick_itemview)

#if QT_CONFIG(quick_itemview)
//  void QQC2::QCommonStylePrivate::viewItemLayout(const QStyleOptionViewItem
//      *opt, QRect *checkRect, QRect *pixmapRect, QRect *textRect, bool
//      sizehint) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK4QQC219QCommonStylePrivate14viewItemLayoutEPKNS_20QStyleOptionViewItemEP5QRectS5_S5_b(
    const QQC2::QCommonStylePrivate *self,
    const QQC2::QStyleOptionViewItem *opt,
    QRect *checkRect,
    QRect *pixmapRect,
    QRect *textRect,
    bool sizehint) {
  self->viewItemLayout(opt, checkRect, pixmapRect, textRect, sizehint);
}
#endif  // QT_CONFIG(quick_itemview)

#if QT_CONFIG(quick_itemview)
//  QSize QQC2::QCommonStylePrivate::viewItemSize(const QStyleOptionViewItem
//      *option, int role) const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK4QQC219QCommonStylePrivate12viewItemSizeEPKNS_20QStyleOptionViewItemEi(
    const QQC2::QCommonStylePrivate *self,
    const QQC2::QStyleOptionViewItem *option,
    int role) {
  return new QSize(self->viewItemSize(option, role));
}
#endif  // QT_CONFIG(quick_itemview)

//  QString QQC2::QCommonStylePrivate::toolButtonElideText(const
//      QStyleOptionToolButton *toolbutton, const QRect &textRect, int flags)
//      const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK4QQC219QCommonStylePrivate19toolButtonElideTextEPKNS_22QStyleOptionToolButtonERK5QRecti(
    const QQC2::QCommonStylePrivate *self,
    const QQC2::QStyleOptionToolButton *toolbutton,
    const QRect *textRect,
    int flags) {
  return new QString(
      self->toolButtonElideText(
          toolbutton,
          *textRect,
          flags));
}

//  a Python function taken by a CuteQQC2_QCommonStylePrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQC2_QCommonStylePrivate(
    QQC2::QCommonStylePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQC2_QCommonStylePrivate *>(self)->take(key, call);
}

//  void QQC2::QCommonStylePrivate::tabLayout(const QStyleOptionTab *opt,
//      QRect *textRect, QRect *pixmapRect) const
extern "C" Q_DECL_EXPORT
void ritual_own_ZNK4QQC219QCommonStylePrivate9tabLayoutEPKNS_15QStyleOptionTabEP5QRectS5_(
    const QQC2::QCommonStylePrivate *self,
    const QQC2::QStyleOptionTab *opt,
    QRect *textRect,
    QRect *pixmapRect) {
  self->QQC2::QCommonStylePrivate::tabLayout(opt, textRect, pixmapRect);
}

#endif  // defined(Q_OS_MACOS) || defined(Q_OS_WIN)
