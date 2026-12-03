//  Written by hand on 2026-11-25 from
//  QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qquickstyleitem_p.h,
//  Qt 6.12.0, from Qt's source. Edited by hand on 2026-11-30: for macOS,
//  where Qt's library exports nothing of the QQC2 style classes, the whole
//  of Qt's qquickstyleitem.cpp is taken, with moc's code, after the
//  includes: the one definition of each of its functions in the target file.
//  Kept as it is when the generator runs again. The whole file stands under
//  the condition Qt builds the module under (macOS and Windows only, as
//  quickcontrols/CMakeLists.txt says). Qt's library offers nothing of this
//  class by name: only its inline functions and its virtual functions are
//  called, through the object. Not written: the constructor, since Qt does
//  not export the class, and what is not inline and not virtual
//  (contentWidth, markGeometryDirty and the like, the signals, controlSize,
//  initStyleOptionBase). Not written either: 'style', which calls
//  'QQC2::style' that Qt's library offers not, and the template 'control'.
//  No include of QtWidgets, whose 'QStyle' would be ambiguous with that of
//  QQC2 under the header's 'using'.
//  Edited by hand on 2026-11-30 (the hand fix): the rituals the cute class
//  calls that this file lacked are added at its end, under the heading of
//  that day: written by dev_tooling.RitualGenerator, with its probe compiled
//  as the summon compiles the file, which its probe of every part at once
//  refused.
#include <QtCore/qglobal.h>
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#if defined(Q_OS_MACOS) || defined(Q_OS_WIN)
#include <QtQuickNativeStyle/qtquicknativestyleexports.h>
#include <QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qquickstyleitem_p.h>
#include <QtCore/qrect.h>
#include <QtCore/qsize.h>
#include <QtGui/qfont.h>

#if defined(Q_OS_MACOS) || defined(Q_OS_WIN)
//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.
#include <QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qquickstyleitem_p.h>

#include <QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qqc2qstylehelper_p.h>
#include <QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qquickbutton_p.h>
#include <QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qquickcontrol_p.h>
#include <QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qquickstyleitembutton_p.h>
#include <QtQuick/6.12.0/QtQuick/private/qquickwindow_p.h>

#include <QtQuick/qquickrendercontrol.h>
#include <QtQuick/qquickwindow.h>
#include <QtQuick/qsgninepatchnode.h>

#include <QtQml/qqml.h>

#include <QtCore/qdir.h>
#include <QtCore/qscopedvaluerollback.h>

QT_BEGIN_NAMESPACE

QDebug operator<<(QDebug debug, const QQuickStyleMargins &padding)
{
    QDebugStateSaver saver(debug);
    debug.nospace();
    debug << "StyleMargins(";
    debug << padding.left() << ", ";
    debug << padding.top() << ", ";
    debug << padding.right() << ", ";
    debug << padding.bottom();
    debug << ')';
    return debug;
}

QDebug operator<<(QDebug debug, const StyleItemGeometry &cg)
{
    QDebugStateSaver saver(debug);
    debug.nospace();
    debug << "StyleItemGeometry(";
    debug << "implicitSize:" << cg.implicitSize << ", ";
    debug << "contentRect:" << cg.contentRect << ", ";
    debug << "layoutRect:" << cg.layoutRect << ", ";
    debug << "minimumSize:" << cg.minimumSize << ", ";
    debug << "9patchMargins:" << cg.ninePatchMargins;
    debug << ')';
    return debug;
}

int QQuickStyleItem::dprAlignedSize(const int size) const
{
    // Return the first value equal to or bigger than size
    // that is a whole number when multiplied with the dpr.
    static int multiplier = [&]() {
        const qreal dpr = window()->effectiveDevicePixelRatio();
        for (int m = 1; m <= 10; ++m) {
            const qreal v = m * dpr;
            if (v == int(v))
                return m;
        }

        qWarning() << "The current dpr (" << dpr << ") is not supported"
                   << "by the style and might result in drawing artifacts";
        return 1;
    }();

    return int(qCeil(qreal(size) / qreal(multiplier)) * multiplier);
}

QQuickStyleItem::QQuickStyleItem(QQuickItem *parent)
    : QQuickItem(parent)
{
    setFlag(QQuickItem::ItemHasContents);
}

QQuickStyleItem::~QQuickStyleItem()
{
}

void QQuickStyleItem::connectToControl() const
{
    connect(m_control, &QQuickStyleItem::enabledChanged, this, &QQuickStyleItem::markImageDirty);
    connect(m_control, &QQuickItem::activeFocusChanged, this, &QQuickStyleItem::markImageDirty);

    if (QQuickWindow *win = window()) {
        connect(win, &QQuickWindow::activeChanged, this, &QQuickStyleItem::markImageDirty);
        m_connectedWindow = win;
    }
}

void QQuickStyleItem::markImageDirty()
{
    m_dirty.setFlag(DirtyFlag::Image);
    if (isComponentComplete())
        polish();
}

void QQuickStyleItem::markGeometryDirty()
{
    m_dirty.setFlag(DirtyFlag::Geometry);
    if (isComponentComplete())
        polish();
}

QSGNode *QQuickStyleItem::updatePaintNode(QSGNode *oldNode, QQuickItem::UpdatePaintNodeData *)
{
    QSGNinePatchNode *node = static_cast<QSGNinePatchNode *>(oldNode);
    if (!node)
        node = window()->createNinePatchNode();

    if (m_paintedImage.isNull()) {
        // If we cannot create a texture, the node should not exist either
        // because its material requires a texture.
        delete node;
        return nullptr;
    }

    const auto texture = window()->createTextureFromImage(m_paintedImage, QQuickWindow::TextureCanUseAtlas);

    QRectF bounds = boundingRect();
    const qreal dpr = window()->effectiveDevicePixelRatio();
    const QSizeF unscaledImageSize = QSizeF(m_paintedImage.size()) / dpr;

    // We can scale the image up with a nine patch node, but should
    // avoid to scale it down. Otherwise the nine patch image will look
    // wrapped (or look truncated, in case of no padding). So if the
    // item is smaller that the image, don't scale.
    if (bounds.width() < unscaledImageSize.width())
        bounds.setWidth(unscaledImageSize.width());
    if (bounds.height() < unscaledImageSize.height())
        bounds.setHeight(unscaledImageSize.height());

#ifdef QT_DEBUG
    if (m_debugFlags.testFlag(Unscaled)) {
        bounds.setSize(unscaledImageSize);
        qqc2Info() << "Setting qsg node size to the unscaled size of m_paintedImage:" << bounds;
    }
#endif

    if (m_useNinePatchImage) {
        QMargins padding = m_styleItemGeometry.ninePatchMargins;
        if (padding.right() == -1) {
            // Special case: a padding of -1 means that
            // the image shouldn't scale in the given direction.
            padding.setLeft(0);
            padding.setRight(0);
        }
        if (padding.bottom() == -1) {
            padding.setTop(0);
            padding.setBottom(0);
        }
        node->setPadding(padding.left(), padding.top(), padding.right(), padding.bottom());
    }

    node->setBounds(bounds);
    node->setTexture(texture);
    node->setDevicePixelRatio(dpr);
    node->update();

    return node;
}

QStyle::State QQuickStyleItem::controlSize(QQuickItem *item)
{
    // TODO: add proper API for small and mini
    if (item->metaObject()->indexOfProperty("qqc2_style_small") != -1)
        return QStyle::State_Small;
    if (item->metaObject()->indexOfProperty("qqc2_style_mini") != -1)
        return QStyle::State_Mini;
    return QStyle::State_None;
}

static QWindow *effectiveWindow(QQuickWindow *window)
{
    QWindow *renderWindow = QQuickRenderControl::renderWindowFor(window);
    return renderWindow ? renderWindow : window;
}

void QQuickStyleItem::initStyleOptionBase(QStyleOption &styleOption) const
{
    Q_ASSERT(m_control);

    styleOption.control = const_cast<QQuickItem *>(control<QQuickItem>());
    styleOption.window = effectiveWindow(window());
    styleOption.palette = QQuickItemPrivate::get(m_control)->palette()->toQPalette();
    styleOption.rect = QRect(QPoint(0, 0), imageSize());

    styleOption.state = QStyle::State_None;
    styleOption.state |= controlSize(styleOption.control);

    // Note: not all controls inherit from QQuickControl (e.g QQuickTextField)
    if (const auto quickControl = dynamic_cast<QQuickControl *>(m_control.data()))
        styleOption.direction = quickControl->isMirrored() ? Qt::RightToLeft : Qt::LeftToRight;

    if (styleOption.window) {
        if (styleOption.window->isActive())
            styleOption.state |= QStyle::State_Active;
        if (m_control->isEnabled())
            styleOption.state |= QStyle::State_Enabled;
        if (m_control->hasActiveFocus())
            styleOption.state |= QStyle::State_HasFocus;
        if (m_control->isUnderMouse())
            styleOption.state |= QStyle::State_MouseOver;
        // Should this depend on the focusReason (e.g. only TabFocus) ?
        styleOption.state |= QStyle::State_KeyboardFocusChange;
    }

    if (m_overrideState != None) {
        // In Button.qml we fade between two versions of
        // the handle, depending on if it's hovered or not
        if (m_overrideState & AlwaysHovered)
            styleOption.state |= QStyle::State_MouseOver;
        else if (m_overrideState & NeverHovered)
            styleOption.state &= ~QStyle::State_MouseOver;
    }

    qqc2Info() << styleOption;
}

void QQuickStyleItem::geometryChange(const QRectF &newGeometry, const QRectF &oldGeometry)
{
    QQuickItem::geometryChange(newGeometry, oldGeometry);

    // Ensure that we only schedule a new geometry update
    // and polish if this geometry change was caused by
    // something else than us already updating geometry.
    if (!m_polishing)
        markGeometryDirty();
}

void QQuickStyleItem::itemChange(QQuickItem::ItemChange change, const QQuickItem::ItemChangeData &data)
{
    QQuickItem::itemChange(change, data);

    switch (change) {
    case QQuickItem::ItemVisibleHasChanged:
        if (data.boolValue)
            markImageDirty();
        break;
    case QQuickItem::ItemSceneChange: {
        markImageDirty();
        QQuickWindow *win = data.window;
        if (m_connectedWindow)
            disconnect(m_connectedWindow, &QQuickWindow::activeChanged, this, &QQuickStyleItem::markImageDirty);
        if (win)
            connect(win, &QQuickWindow::activeChanged, this, &QQuickStyleItem::markImageDirty);
        m_connectedWindow = win;
        break;}
    default:
        break;
    }
}

bool QQuickStyleItem::event(QEvent *event)
{
    if (event->type() == QEvent::ApplicationPaletteChange) {
        markImageDirty();
        if (auto *style = QQuickStyleItem::style())
            style->polish();
    }

    return QQuickItem::event(event);
}

void QQuickStyleItem::updateGeometry()
{
    qqc2InfoHeading("GEOMETRY");
    m_dirty.setFlag(DirtyFlag::Geometry, false);

    const QQuickStyleMargins oldContentPadding = contentPadding();
    const QQuickStyleMargins oldLayoutMargins = layoutMargins();
    const QSize oldMinimumSize = minimumSize();

    m_styleItemGeometry = calculateGeometry();

#ifdef QT_DEBUG
    if (m_styleItemGeometry.minimumSize.isEmpty())
        qmlWarning(this) << "(StyleItem) minimumSize is empty!";
#endif

    if (m_styleItemGeometry.implicitSize.isEmpty()) {
        // If the item has no contents (or its size is
        // empty), we just use the minimum size as implicit size.
        m_styleItemGeometry.implicitSize = m_styleItemGeometry.minimumSize;
        qqc2Info() << "implicitSize is empty, using minimumSize instead";
    }

#ifdef QT_DEBUG
    if (m_styleItemGeometry.implicitSize.width() < m_styleItemGeometry.minimumSize.width())
        qmlWarning(this) << "(StyleItem) implicit width is smaller than minimum width!";
    if (m_styleItemGeometry.implicitSize.height() < m_styleItemGeometry.minimumSize.height())
        qmlWarning(this) << "(StyleItem) implicit height is smaller than minimum height!";
#endif

    if (contentPadding() != oldContentPadding)
        emit contentPaddingChanged();
    if (layoutMargins() != oldLayoutMargins)
        emit layoutMarginsChanged();
    if (minimumSize() != oldMinimumSize)
        emit minimumSizeChanged();

    setImplicitSize(m_styleItemGeometry.implicitSize.width(), m_styleItemGeometry.implicitSize.height());

    qqc2Info() << m_styleItemGeometry
                << "bounding rect:" << boundingRect()
                << "layout margins:" << layoutMargins()
                << "content padding:" << contentPadding()
                << "input content size:" << m_contentSize;
}

void QQuickStyleItem::paintControlToImage()
{
    qqc2InfoHeading("PAINT");
    const QSize imgSize = imageSize();
    if (imgSize.isEmpty())
        return;

    m_dirty.setFlag(DirtyFlag::Image, false);

    // The size of m_paintedImage should normally be imgSize * dpr. The problem is
    // that the dpr can be e.g 1.25, which means that the size can end up having a
    // fraction. But an image cannot have a size with a fraction, so it would need
    // to be rounded. But on the flip side, rounding the size means that the size
    // of the scene graph node (which is, when the texture is not scaled,
    // m_paintedImage.size() / dpr), will end up with a fraction instead. And this
    // causes rendering artifacts in the scene graph when the texture is mapped
    // to physical screen coordinates. So for that reason we calculate an image size
    // that might be slightly larger than imgSize, so that imgSize * dpr lands on a
    // whole number. The result is that neither the image size, nor the scene graph
    // node, ends up with a size that has a fraction.
    const qreal dpr = window()->effectiveDevicePixelRatio();
    const int alignedW = int(dprAlignedSize(imgSize.width()) * dpr);
    const int alignedH = int(dprAlignedSize(imgSize.height()) * dpr);
    const QSize alignedSize = QSize(alignedW, alignedH);

    if (m_paintedImage.size() != alignedSize) {
        m_paintedImage = QImage(alignedSize, QImage::Format_ARGB32_Premultiplied);
        m_paintedImage.setDevicePixelRatio(dpr);
        qqc2Info() << "created image with dpr aligned size:" << alignedSize;
    }

    m_paintedImage.fill(Qt::transparent);

    QPainter painter(&m_paintedImage);
    paintEvent(&painter);

#ifdef QT_DEBUG
    if (m_debugFlags != NoDebug) {
        painter.setPen(QColor(255, 0, 0, 255));
        if (m_debugFlags.testFlag(ImageRect))
            painter.drawRect(QRect(QPoint(0, 0), alignedSize / dpr));
        if (m_debugFlags.testFlag(LayoutRect)) {
            const auto m = layoutMargins();
            QRect rect = QRect(QPoint(0, 0), imgSize);
            rect.adjust(m.left(), m.top(), -m.right(), -m.bottom());
            painter.drawRect(rect);
        }
        if (m_debugFlags.testFlag(ContentRect)) {
            const auto p = contentPadding();
            QRect rect = QRect(QPoint(0, 0), imgSize);
            rect.adjust(p.left(), p.top(), -p.right(), -p.bottom());
            painter.drawRect(rect);
        }
        if (m_debugFlags.testFlag(InputContentSize)) {
            const int offset = 2;
            const QPoint p = m_styleItemGeometry.contentRect.topLeft();
            painter.drawLine(p.x() - offset, p.y() - offset, p.x() + m_contentSize.width(), p.y() - offset);
            painter.drawLine(p.x() - offset, p.y() - offset, p.x() - offset, p.y() + m_contentSize.height());
        }
        if (m_debugFlags.testFlag(NinePatchMargins)) {
            const QMargins m = m_styleItemGeometry.ninePatchMargins;
            if (m.right() != -1) {
                painter.drawLine(m.left(), 0, m.left(), imgSize.height());
                painter.drawLine(imgSize.width() - m.right(), 0, imgSize.width() - m.right(), imgSize.height());
            }
            if (m.bottom() != -1) {
                painter.drawLine(0, m.top(), imgSize.width(), m.top());
                painter.drawLine(0, imgSize.height() - m.bottom(), imgSize.width(), imgSize.height() - m.bottom());
            }
        }
        if (m_debugFlags.testFlag(SaveImage)) {
            static int nr = -1;
            ++nr;
            static QString filename = QStringLiteral("styleitem_saveimage_");
            const QString path = QDir::current().absoluteFilePath(filename);
            const QString name = path + QString::number(nr) + QStringLiteral(".png");
            m_paintedImage.save(name);
            qDebug() << "image saved to:" << name;
        }
    }
#endif

    update();
}

void QQuickStyleItem::updatePolish()
{
    QScopedValueRollback<bool> guard(m_polishing, true);

    const bool dirtyGeometry = m_dirty & DirtyFlag::Geometry;
    const bool dirtyImage = isVisible() && ((m_dirty & DirtyFlag::Image) || (!m_useNinePatchImage && dirtyGeometry));

    if (dirtyGeometry)
        updateGeometry();
    if (dirtyImage)
        paintControlToImage();
}

#ifdef QT_DEBUG
void QQuickStyleItem::addDebugInfo()
{
    // Example debug strings:
    // "QQC2_NATIVESTYLE_DEBUG="myButton info contentRect"
    // "QQC2_NATIVESTYLE_DEBUG="ComboBox ninepatchmargins"
    // "QQC2_NATIVESTYLE_DEBUG="All layoutrect"

    static const auto debugString = qEnvironmentVariable("QQC2_NATIVESTYLE_DEBUG");
    static const auto matchAll = debugString.startsWith(QLatin1String("All "));
    static const auto prefix = QStringLiteral("QQuickStyleItem");
    if (debugString.isEmpty())
        return;

    const auto objectName = m_control->objectName();
    const auto typeName = QString::fromUtf8(metaObject()->className()).remove(prefix);
    const bool matchName = !objectName.isEmpty() && debugString.startsWith(objectName);
    const bool matchType = debugString.startsWith(typeName);

    if (!(matchAll || matchName || matchType))
        return;

#define QQC2_DEBUG_FLAG(FLAG) \
    if (debugString.contains(QLatin1String(#FLAG), Qt::CaseInsensitive)) m_debugFlags |= FLAG

    QQC2_DEBUG_FLAG(Info);
    QQC2_DEBUG_FLAG(ImageRect);
    QQC2_DEBUG_FLAG(ContentRect);
    QQC2_DEBUG_FLAG(LayoutRect);
    QQC2_DEBUG_FLAG(InputContentSize);
    QQC2_DEBUG_FLAG(DontUseNinePatchImage);
    QQC2_DEBUG_FLAG(NinePatchMargins);
    QQC2_DEBUG_FLAG(Unscaled);
    QQC2_DEBUG_FLAG(Debug);
    QQC2_DEBUG_FLAG(SaveImage);

    if (m_debugFlags & (DontUseNinePatchImage
                        | InputContentSize
                        | ContentRect
                        | LayoutRect
                        | NinePatchMargins)) {
        // Some rects will not fit inside the drawn image unless
        // we switch off (nine patch) image scaling.
        m_debugFlags |= DontUseNinePatchImage;
        m_useNinePatchImage = false;
    }

    if (m_debugFlags != NoDebug)
        qDebug() << "debug options set for" << typeName << "(" << objectName << "):" << m_debugFlags;
    else
        qDebug() << "available debug options:" << DebugFlags(0xFFFF);
}
#endif

void QQuickStyleItem::componentComplete()
{
    Q_ASSERT_X(m_control, Q_FUNC_INFO, "You need to assign a value to property 'control'");
#ifdef QT_DEBUG
    addDebugInfo();
#endif
    QQuickItem::componentComplete();
    updateGeometry();
    connectToControl();
    polish();
}

qreal QQuickStyleItem::contentWidth()
{
    return m_contentSize.width();
}

void QQuickStyleItem::setContentWidth(qreal contentWidth)
{
    if (qFuzzyCompare(m_contentSize.width(), contentWidth))
        return;

    m_contentSize.setWidth(contentWidth);
    markGeometryDirty();
}

qreal QQuickStyleItem::contentHeight()
{
    return m_contentSize.height();
}

void QQuickStyleItem::setContentHeight(qreal contentHeight)
{
    if (qFuzzyCompare(m_contentSize.height(), contentHeight))
        return;

    m_contentSize.setHeight(contentHeight);
    markGeometryDirty();
}

QQuickStyleMargins QQuickStyleItem::contentPadding() const
{
    const QRect outerRect(QPoint(0, 0), m_styleItemGeometry.implicitSize);
    return QQuickStyleMargins(outerRect, m_styleItemGeometry.contentRect);
}

QQuickStyleMargins QQuickStyleItem::layoutMargins() const
{
    // ### TODO: layoutRect is currently not being used for anything. But
    // eventually this information will be needed by layouts to align the controls
    // correctly. This because the images drawn by QStyle are usually a bit bigger
    // than the control(frame) itself, to e.g make room for shadow effects
    // or focus rects/glow. And this will differ from control to control. The
    // layoutRect will then inform where the frame of the control is.
    QQuickStyleMargins margins;
    if (m_styleItemGeometry.layoutRect.isValid()) {
        const QRect outerRect(QPoint(0, 0), m_styleItemGeometry.implicitSize);
        margins = QQuickStyleMargins(outerRect, m_styleItemGeometry.layoutRect);
    }
    return margins;
}

QSize QQuickStyleItem::minimumSize() const
{
    // The style item should not be scaled below this size.
    // Otherwise the image will be truncated.
    return m_styleItemGeometry.minimumSize;
}

QSize QQuickStyleItem::imageSize() const
{
    // Returns the size of the QImage (unscaled) that
    // is used to draw the control from QStyle.
    return m_useNinePatchImage ? m_styleItemGeometry.minimumSize : size().toSize();
}

qreal QQuickStyleItem::focusFrameRadius() const
{
    return m_styleItemGeometry.focusFrameRadius;
}

QFont QQuickStyleItem::styleFont(QQuickItem *control) const
{
    Q_ASSERT(control);
    // Note: This function should be treated as if it was static
    // (meaning, don't assume anything in this object to be initialized).
    // Resolving the font/font size should be done early on from QML, before we get
    // around to calculate geometry and paint. Otherwise we typically need to do it
    // all over again when/if the font changes. In practice this means that other
    // items in QML that uses a style font, and at the same time, affects our input
    // contentSize, cannot wait for this item to be fully constructed before it
    // gets the font. So we need to resolve it here and now, even if this
    // object might be in a half initialized state (hence also the control
    // argument, instead of relying on m_control to be set).
    return QGuiApplication::font();
}

QT_END_NAMESPACE

//  moc of Qt 6.12.0, for qquickstyleitem_p.h
/****************************************************************************
** Meta object code from reading C++ file 'qquickstyleitem_p.h'
**
** Created by: The Qt Meta Object Compiler version 69 (Qt 6.12.0)
**
** WARNING! All changes made in this file will be lost!
*****************************************************************************/

#include <QtQuickNativeStyle/6.12.0/QtQuickNativeStyle/private/qquickstyleitem_p.h>
#include <QtCore/qmetatype.h>

#include <QtCore/qtmochelpers.h>

#include <memory>


#include <QtCore/qxptype_traits.h>
#if !defined(Q_MOC_OUTPUT_REVISION)
#error "The header file 'qquickstyleitem_p.h' doesn't include <QObject>."
#elif Q_MOC_OUTPUT_REVISION != 69
#error "This file was generated using the moc from 6.12.0. It"
#error "cannot be used with the include files from this version of Qt."
#error "(The moc has changed too much.)"
#endif

#ifndef Q_CONSTINIT
#define Q_CONSTINIT
#endif

QT_WARNING_PUSH
QT_WARNING_DISABLE_DEPRECATED
QT_WARNING_DISABLE_GCC("-Wuseless-cast")
namespace {
struct qt_meta_tag_ZN18QQuickStyleMarginsE_t {};
} // unnamed namespace

template <> constexpr inline auto QQuickStyleMargins::qt_create_metaobjectdata<qt_meta_tag_ZN18QQuickStyleMarginsE_t>()
{
    namespace QMC = QtMocConstants;
    QtMocHelpers::StringRefStorage qt_stringData {
        "QQuickStyleMargins",
        "left",
        "top",
        "right",
        "bottom"
    };

    QtMocHelpers::UintData qt_methods {
    };
    QtMocHelpers::UintData qt_properties {
        // property 'left'
        QtMocHelpers::PropertyData<int>(1, QMetaType::Int, QMC::DefaultPropertyFlags),
        // property 'top'
        QtMocHelpers::PropertyData<int>(2, QMetaType::Int, QMC::DefaultPropertyFlags),
        // property 'right'
        QtMocHelpers::PropertyData<int>(3, QMetaType::Int, QMC::DefaultPropertyFlags),
        // property 'bottom'
        QtMocHelpers::PropertyData<int>(4, QMetaType::Int, QMC::DefaultPropertyFlags),
    };
    QtMocHelpers::UintData qt_enums {
    };
    return QtMocHelpers::metaObjectData<QQuickStyleMargins, qt_meta_tag_ZN18QQuickStyleMarginsE_t>(QMC::PropertyAccessInStaticMetaCall, qt_stringData,
            qt_methods, qt_properties, qt_enums);
}
Q_CONSTINIT const QMetaObject QQuickStyleMargins::staticMetaObject = { {
    nullptr,
    qt_staticMetaObjectStaticContent<qt_meta_tag_ZN18QQuickStyleMarginsE_t>.stringdata,
    qt_staticMetaObjectStaticContent<qt_meta_tag_ZN18QQuickStyleMarginsE_t>.data,
    qt_static_metacall,
    nullptr,
    qt_staticMetaObjectRelocatingContent<qt_meta_tag_ZN18QQuickStyleMarginsE_t>.metaTypes,
    nullptr
} };

void QQuickStyleMargins::qt_static_metacall(QObject *_o, QMetaObject::Call _c, int _id, void **_a)
{
    auto *_t = reinterpret_cast<QQuickStyleMargins *>(_o);
    if (_c == QMetaObject::ReadProperty) {
        void *_v = _a[0];
        switch (_id) {
        case 0: *reinterpret_cast<int*>(_v) = _t->left(); break;
        case 1: *reinterpret_cast<int*>(_v) = _t->top(); break;
        case 2: *reinterpret_cast<int*>(_v) = _t->right(); break;
        case 3: *reinterpret_cast<int*>(_v) = _t->bottom(); break;
        default: break;
        }
    }
}
namespace {
struct qt_meta_tag_ZN15QQuickStyleItemE_t {};
} // unnamed namespace

template <> constexpr inline auto QQuickStyleItem::qt_create_metaobjectdata<qt_meta_tag_ZN15QQuickStyleItemE_t>()
{
    namespace QMC = QtMocConstants;
    QtMocHelpers::StringRefStorage qt_stringData {
        "QQuickStyleItem",
        "controlChanged",
        "",
        "contentPaddingChanged",
        "layoutMarginsChanged",
        "fontChanged",
        "minimumSizeChanged",
        "styleFont",
        "QFont",
        "QQuickItem*",
        "control",
        "contentWidth",
        "contentHeight",
        "useNinePatchImage",
        "overrideState",
        "OverrideState",
        "contentPadding",
        "QQuickStyleMargins",
        "layoutMargins",
        "minimumSize",
        "QSize",
        "transitionDuration",
        "None",
        "AlwaysHovered",
        "NeverHovered",
        "AlwaysSunken"
    };

    QtMocHelpers::UintData qt_methods {
        // Signal 'controlChanged'
        QtMocHelpers::SignalData<void()>(1, 2, QMC::AccessPublic, QMetaType::Void),
        // Signal 'contentPaddingChanged'
        QtMocHelpers::SignalData<void()>(3, 2, QMC::AccessPublic, QMetaType::Void),
        // Signal 'layoutMarginsChanged'
        QtMocHelpers::SignalData<void()>(4, 2, QMC::AccessPublic, QMetaType::Void),
        // Signal 'fontChanged'
        QtMocHelpers::SignalData<void()>(5, 2, QMC::AccessPublic, QMetaType::Void),
        // Signal 'minimumSizeChanged'
        QtMocHelpers::SignalData<void()>(6, 2, QMC::AccessPublic, QMetaType::Void),
        // Method 'styleFont'
        QtMocHelpers::MethodData<QFont(QQuickItem *) const>(7, 2, QMC::AccessPublic, 0x80000000 | 8, {{
            { 0x80000000 | 9, 10 },
        }}),
    };
    QtMocHelpers::UintData qt_properties {
        // property 'control'
        QtMocHelpers::PropertyData<QQuickItem*>(10, 0x80000000 | 9, QMC::DefaultPropertyFlags | QMC::Writable | QMC::EnumOrFlag, 0),
        // property 'contentWidth'
        QtMocHelpers::PropertyData<qreal>(11, QMetaType::QReal, QMC::DefaultPropertyFlags | QMC::Writable | QMC::StdCppSet),
        // property 'contentHeight'
        QtMocHelpers::PropertyData<qreal>(12, QMetaType::QReal, QMC::DefaultPropertyFlags | QMC::Writable | QMC::StdCppSet),
        // property 'useNinePatchImage'
        QtMocHelpers::PropertyData<bool>(13, QMetaType::Bool, QMC::DefaultPropertyFlags | QMC::Writable),
        // property 'overrideState'
        QtMocHelpers::PropertyData<enum OverrideState>(14, 0x80000000 | 15, QMC::DefaultPropertyFlags | QMC::Writable | QMC::EnumOrFlag),
        // property 'contentPadding'
        QtMocHelpers::PropertyData<QQuickStyleMargins>(16, 0x80000000 | 17, QMC::DefaultPropertyFlags | QMC::EnumOrFlag, 1),
        // property 'layoutMargins'
        QtMocHelpers::PropertyData<QQuickStyleMargins>(18, 0x80000000 | 17, QMC::DefaultPropertyFlags | QMC::EnumOrFlag, 2),
        // property 'minimumSize'
        QtMocHelpers::PropertyData<QSize>(19, 0x80000000 | 20, QMC::DefaultPropertyFlags | QMC::EnumOrFlag, 4),
        // property 'transitionDuration'
        QtMocHelpers::PropertyData<int>(21, QMetaType::Int, QMC::DefaultPropertyFlags | QMC::Constant),
    };
    QtMocHelpers::UintData qt_enums {
        // enum 'OverrideState'
        QtMocHelpers::EnumData<enum OverrideState>(15, 15, QMC::EnumFlags{}).add({
            {   22, OverrideState::None },
            {   23, OverrideState::AlwaysHovered },
            {   24, OverrideState::NeverHovered },
            {   25, OverrideState::AlwaysSunken },
        }),
    };
    return QtMocHelpers::metaObjectData<QQuickStyleItem, qt_meta_tag_ZN15QQuickStyleItemE_t>(QMC::MetaObjectFlag{}, qt_stringData,
            qt_methods, qt_properties, qt_enums);
}
Q_CONSTINIT const QMetaObject QQuickStyleItem::staticMetaObject = { {
    QMetaObject::SuperData::link<QQuickItem::staticMetaObject>(),
    qt_staticMetaObjectStaticContent<qt_meta_tag_ZN15QQuickStyleItemE_t>.stringdata,
    qt_staticMetaObjectStaticContent<qt_meta_tag_ZN15QQuickStyleItemE_t>.data,
    qt_static_metacall,
    nullptr,
    qt_staticMetaObjectRelocatingContent<qt_meta_tag_ZN15QQuickStyleItemE_t>.metaTypes,
    nullptr
} };

void QQuickStyleItem::qt_static_metacall(QObject *_o, QMetaObject::Call _c, int _id, void **_a)
{
    auto *_t = static_cast<QQuickStyleItem *>(_o);
    if (_c == QMetaObject::InvokeMetaMethod) {
        switch (_id) {
        case 0: _t->controlChanged(); break;
        case 1: _t->contentPaddingChanged(); break;
        case 2: _t->layoutMarginsChanged(); break;
        case 3: _t->fontChanged(); break;
        case 4: _t->minimumSizeChanged(); break;
        case 5: { QFont _r = _t->styleFont((*reinterpret_cast<std::add_pointer_t<QQuickItem*>>(_a[1])));
            if (_a[0]) *reinterpret_cast<QFont*>(_a[0]) = std::move(_r); }  break;
        default: ;
        }
    }
    if (_c == QMetaObject::IndexOfMethod) {
        if (QtMocHelpers::indexOfMethod<void (QQuickStyleItem::*)()>(_a, &QQuickStyleItem::controlChanged, 0))
            return;
        if (QtMocHelpers::indexOfMethod<void (QQuickStyleItem::*)()>(_a, &QQuickStyleItem::contentPaddingChanged, 1))
            return;
        if (QtMocHelpers::indexOfMethod<void (QQuickStyleItem::*)()>(_a, &QQuickStyleItem::layoutMarginsChanged, 2))
            return;
        if (QtMocHelpers::indexOfMethod<void (QQuickStyleItem::*)()>(_a, &QQuickStyleItem::fontChanged, 3))
            return;
        if (QtMocHelpers::indexOfMethod<void (QQuickStyleItem::*)()>(_a, &QQuickStyleItem::minimumSizeChanged, 4))
            return;
    }
    if (_c == QMetaObject::ReadProperty) {
        void *_v = _a[0];
        switch (_id) {
        case 0: *reinterpret_cast<QQuickItem**>(_v) = _t->m_control; break;
        case 1: *reinterpret_cast<qreal*>(_v) = _t->contentWidth(); break;
        case 2: *reinterpret_cast<qreal*>(_v) = _t->contentHeight(); break;
        case 3: *reinterpret_cast<bool*>(_v) = _t->m_useNinePatchImage; break;
        case 4: *reinterpret_cast<enum OverrideState*>(_v) = _t->m_overrideState; break;
        case 5: *reinterpret_cast<QQuickStyleMargins*>(_v) = _t->contentPadding(); break;
        case 6: *reinterpret_cast<QQuickStyleMargins*>(_v) = _t->layoutMargins(); break;
        case 7: *reinterpret_cast<QSize*>(_v) = _t->minimumSize(); break;
        case 8: *reinterpret_cast<int*>(_v) = _t->m_transitionDuration; break;
        default: break;
        }
    }
    if (_c == QMetaObject::WriteProperty) {
        void *_v = _a[0];
        switch (_id) {
        case 0:
            if (QtMocHelpers::setProperty(_t->m_control, *reinterpret_cast<QQuickItem**>(_v)))
                Q_EMIT _t->controlChanged();
            break;
        case 1: _t->setContentWidth(*reinterpret_cast<qreal*>(_v)); break;
        case 2: _t->setContentHeight(*reinterpret_cast<qreal*>(_v)); break;
        case 3: QtMocHelpers::setProperty(_t->m_useNinePatchImage, *reinterpret_cast<bool*>(_v)); break;
        case 4: QtMocHelpers::setProperty(_t->m_overrideState, *reinterpret_cast<enum OverrideState*>(_v)); break;
        default: break;
        }
    }
}

const QMetaObject *QQuickStyleItem::metaObject() const
{
    return QObject::d_ptr->metaObject ? QObject::d_ptr->dynamicMetaObject() : &staticMetaObject;
}

void *QQuickStyleItem::qt_metacast(const char *_clname)
{
    if (!_clname) return nullptr;
    if (!strcmp(_clname, qt_staticMetaObjectStaticContent<qt_meta_tag_ZN15QQuickStyleItemE_t>.strings))
        return static_cast<void*>(this);
    return QQuickItem::qt_metacast(_clname);
}

int QQuickStyleItem::qt_metacall(QMetaObject::Call _c, int _id, void **_a)
{
    _id = QQuickItem::qt_metacall(_c, _id, _a);
    if (_id < 0)
        return _id;
    if (_c == QMetaObject::InvokeMetaMethod) {
        if (_id < 6)
            qt_static_metacall(this, _c, _id, _a);
        _id -= 6;
    }
    if (_c == QMetaObject::RegisterMethodArgumentMetaType) {
        if (_id < 6)
            *reinterpret_cast<QMetaType *>(_a[0]) = QMetaType();
        _id -= 6;
    }
    if (_c == QMetaObject::ReadProperty || _c == QMetaObject::WriteProperty
            || _c == QMetaObject::ResetProperty || _c == QMetaObject::BindableProperty
            || _c == QMetaObject::RegisterPropertyMetaType) {
        qt_static_metacall(this, _c, _id, _a);
        _id -= 9;
    }
    return _id;
}

// SIGNAL 0
void QQuickStyleItem::controlChanged()
{
    QMetaObject::activate(this, &staticMetaObject, 0, nullptr);
}

// SIGNAL 1
void QQuickStyleItem::contentPaddingChanged()
{
    QMetaObject::activate(this, &staticMetaObject, 1, nullptr);
}

// SIGNAL 2
void QQuickStyleItem::layoutMarginsChanged()
{
    QMetaObject::activate(this, &staticMetaObject, 2, nullptr);
}

// SIGNAL 3
void QQuickStyleItem::fontChanged()
{
    QMetaObject::activate(this, &staticMetaObject, 3, nullptr);
}

// SIGNAL 4
void QQuickStyleItem::minimumSizeChanged()
{
    QMetaObject::activate(this, &staticMetaObject, 4, nullptr);
}
QT_WARNING_POP

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/items/qquickstyleitem.cpp, line 174, as local:qquickstyleitem.cpp:effectiveWindow
static QWindow *effectiveWindow(QQuickWindow *window)
{
    QWindow *renderWindow = QQuickRenderControl::renderWindowFor(window);
    return renderWindow ? renderWindow : window;
}

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/items/qquickstyleitem.cpp, line 232, as _ZN15QQuickStyleItem10itemChangeEN10QQuickItem10ItemChangeERKNS0_14ItemChangeDataE
inline void QQuickStyleItem::itemChange(QQuickItem::ItemChange change, const QQuickItem::ItemChangeData &data)
{
    QQuickItem::itemChange(change, data);

    switch (change) {
    case QQuickItem::ItemVisibleHasChanged:
        if (data.boolValue)
            markImageDirty();
        break;
    case QQuickItem::ItemSceneChange: {
        markImageDirty();
        QQuickWindow *win = data.window;
        if (m_connectedWindow)
            disconnect(m_connectedWindow, &QQuickWindow::activeChanged, this, &QQuickStyleItem::markImageDirty);
        if (win)
            connect(win, &QQuickWindow::activeChanged, this, &QQuickStyleItem::markImageDirty);
        m_connectedWindow = win;
        break;}
    default:
        break;
    }
}

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/items/qquickstyleitem.cpp, line 545, as _ZNK15QQuickStyleItem9styleFontEP10QQuickItem
inline QFont QQuickStyleItem::styleFont(QQuickItem *control) const
{
    Q_ASSERT(control);
    // Note: This function should be treated as if it was static
    // (meaning, don't assume anything in this object to be initialized).
    // Resolving the font/font size should be done early on from QML, before we get
    // around to calculate geometry and paint. Otherwise we typically need to do it
    // all over again when/if the font changes. In practice this means that other
    // items in QML that uses a style font, and at the same time, affects our input
    // contentSize, cannot wait for this item to be fully constructed before it
    // gets the font. So we need to resolve it here and now, even if this
    // object might be in a half initialized state (hence also the control
    // argument, instead of relying on m_control to be set).
    return QGuiApplication::font();
}

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/items/qquickstyleitem.cpp, line 106, as _ZN15QQuickStyleItem15updatePaintNodeEP7QSGNodePN10QQuickItem19UpdatePaintNodeDataE
inline QSGNode *QQuickStyleItem::updatePaintNode(QSGNode *oldNode, QQuickItem::UpdatePaintNodeData *)
{
    QSGNinePatchNode *node = static_cast<QSGNinePatchNode *>(oldNode);
    if (!node)
        node = window()->createNinePatchNode();

    if (m_paintedImage.isNull()) {
        // If we cannot create a texture, the node should not exist either
        // because its material requires a texture.
        delete node;
        return nullptr;
    }

    const auto texture = window()->createTextureFromImage(m_paintedImage, QQuickWindow::TextureCanUseAtlas);

    QRectF bounds = boundingRect();
    const qreal dpr = window()->effectiveDevicePixelRatio();
    const QSizeF unscaledImageSize = QSizeF(m_paintedImage.size()) / dpr;

    // We can scale the image up with a nine patch node, but should
    // avoid to scale it down. Otherwise the nine patch image will look
    // wrapped (or look truncated, in case of no padding). So if the
    // item is smaller that the image, don't scale.
    if (bounds.width() < unscaledImageSize.width())
        bounds.setWidth(unscaledImageSize.width());
    if (bounds.height() < unscaledImageSize.height())
        bounds.setHeight(unscaledImageSize.height());

#ifdef QT_DEBUG
    if (m_debugFlags.testFlag(Unscaled)) {
        bounds.setSize(unscaledImageSize);
        qqc2Info() << "Setting qsg node size to the unscaled size of m_paintedImage:" << bounds;
    }
#endif

    if (m_useNinePatchImage) {
        QMargins padding = m_styleItemGeometry.ninePatchMargins;
        if (padding.right() == -1) {
            // Special case: a padding of -1 means that
            // the image shouldn't scale in the given direction.
            padding.setLeft(0);
            padding.setRight(0);
        }
        if (padding.bottom() == -1) {
            padding.setTop(0);
            padding.setBottom(0);
        }
        node->setPadding(padding.left(), padding.top(), padding.right(), padding.bottom());
    }

    node->setBounds(bounds);
    node->setTexture(texture);
    node->setDevicePixelRatio(dpr);
    node->update();

    return node;
}

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/items/qquickstyleitem.cpp, line 221, as _ZN15QQuickStyleItem14geometryChangeERK6QRectFS2_
inline void QQuickStyleItem::geometryChange(const QRectF &newGeometry, const QRectF &oldGeometry)
{
    QQuickItem::geometryChange(newGeometry, oldGeometry);

    // Ensure that we only schedule a new geometry update
    // and polish if this geometry change was caused by
    // something else than us already updating geometry.
    if (!m_polishing)
        markGeometryDirty();
}

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/items/qquickstyleitem.cpp, line 81, as _ZNK15QQuickStyleItem16connectToControlEv
inline void QQuickStyleItem::connectToControl() const
{
    connect(m_control, &QQuickStyleItem::enabledChanged, this, &QQuickStyleItem::markImageDirty);
    connect(m_control, &QQuickItem::activeFocusChanged, this, &QQuickStyleItem::markImageDirty);

    if (QQuickWindow *win = window()) {
        connect(win, &QQuickWindow::activeChanged, this, &QQuickStyleItem::markImageDirty);
        m_connectedWindow = win;
    }
}

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/items/qquickstyleitem.cpp, line 476, as _ZN15QQuickStyleItem12contentWidthEv
inline qreal QQuickStyleItem::contentWidth()
{
    return m_contentSize.width();
}

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/items/qquickstyleitem.cpp, line 481, as _ZN15QQuickStyleItem15setContentWidthEd
inline void QQuickStyleItem::setContentWidth(qreal contentWidth)
{
    if (qFuzzyCompare(m_contentSize.width(), contentWidth))
        return;

    m_contentSize.setWidth(contentWidth);
    markGeometryDirty();
}

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/items/qquickstyleitem.cpp, line 490, as _ZN15QQuickStyleItem13contentHeightEv
inline qreal QQuickStyleItem::contentHeight()
{
    return m_contentSize.height();
}

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/items/qquickstyleitem.cpp, line 495, as _ZN15QQuickStyleItem16setContentHeightEd
inline void QQuickStyleItem::setContentHeight(qreal contentHeight)
{
    if (qFuzzyCompare(m_contentSize.height(), contentHeight))
        return;

    m_contentSize.setHeight(contentHeight);
    markGeometryDirty();
}

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/items/qquickstyleitem.cpp, line 504, as _ZNK15QQuickStyleItem14contentPaddingEv
inline QQuickStyleMargins QQuickStyleItem::contentPadding() const
{
    const QRect outerRect(QPoint(0, 0), m_styleItemGeometry.implicitSize);
    return QQuickStyleMargins(outerRect, m_styleItemGeometry.contentRect);
}

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/items/qquickstyleitem.cpp, line 510, as _ZNK15QQuickStyleItem13layoutMarginsEv
inline QQuickStyleMargins QQuickStyleItem::layoutMargins() const
{
    // ### TODO: layoutRect is currently not being used for anything. But
    // eventually this information will be needed by layouts to align the controls
    // correctly. This because the images drawn by QStyle are usually a bit bigger
    // than the control(frame) itself, to e.g make room for shadow effects
    // or focus rects/glow. And this will differ from control to control. The
    // layoutRect will then inform where the frame of the control is.
    QQuickStyleMargins margins;
    if (m_styleItemGeometry.layoutRect.isValid()) {
        const QRect outerRect(QPoint(0, 0), m_styleItemGeometry.implicitSize);
        margins = QQuickStyleMargins(outerRect, m_styleItemGeometry.layoutRect);
    }
    return margins;
}

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/items/qquickstyleitem.cpp, line 526, as _ZNK15QQuickStyleItem11minimumSizeEv
inline QSize QQuickStyleItem::minimumSize() const
{
    // The style item should not be scaled below this size.
    // Otherwise the image will be truncated.
    return m_styleItemGeometry.minimumSize;
}

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/items/qquickstyleitem.cpp, line 533, as _ZNK15QQuickStyleItem9imageSizeEv
inline QSize QQuickStyleItem::imageSize() const
{
    // Returns the size of the QImage (unscaled) that
    // is used to draw the control from QStyle.
    return m_useNinePatchImage ? m_styleItemGeometry.minimumSize : size().toSize();
}

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/items/qquickstyleitem.cpp, line 540, as _ZNK15QQuickStyleItem16focusFrameRadiusEv
inline qreal QQuickStyleItem::focusFrameRadius() const
{
    return m_styleItemGeometry.focusFrameRadius;
}

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/items/qquickstyleitem.cpp, line 99, as _ZN15QQuickStyleItem17markGeometryDirtyEv
inline void QQuickStyleItem::markGeometryDirty()
{
    m_dirty.setFlag(DirtyFlag::Geometry);
    if (isComponentComplete())
        polish();
}

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/items/qquickstyleitem.cpp, line 92, as _ZN15QQuickStyleItem14markImageDirtyEv
inline void QQuickStyleItem::markImageDirty()
{
    m_dirty.setFlag(DirtyFlag::Image);
    if (isComponentComplete())
        polish();
}

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/items/qquickstyleitem.cpp, line 164, as _ZN15QQuickStyleItem11controlSizeEP10QQuickItem
inline QStyle::State QQuickStyleItem::controlSize(QQuickItem *item)
{
    // TODO: add proper API for small and mini
    if (item->metaObject()->indexOfProperty("qqc2_style_small") != -1)
        return QStyle::State_Small;
    if (item->metaObject()->indexOfProperty("qqc2_style_mini") != -1)
        return QStyle::State_Mini;
    return QStyle::State_None;
}

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/items/qquickstyleitem.cpp, line 180, as _ZNK15QQuickStyleItem19initStyleOptionBaseERN4QQC212QStyleOptionE
inline void QQuickStyleItem::initStyleOptionBase(QStyleOption &styleOption) const
{
    Q_ASSERT(m_control);

    styleOption.control = const_cast<QQuickItem *>(control<QQuickItem>());
    styleOption.window = effectiveWindow(window());
    styleOption.palette = QQuickItemPrivate::get(m_control)->palette()->toQPalette();
    styleOption.rect = QRect(QPoint(0, 0), imageSize());

    styleOption.state = QStyle::State_None;
    styleOption.state |= controlSize(styleOption.control);

    // Note: not all controls inherit from QQuickControl (e.g QQuickTextField)
    if (const auto quickControl = dynamic_cast<QQuickControl *>(m_control.data()))
        styleOption.direction = quickControl->isMirrored() ? Qt::RightToLeft : Qt::LeftToRight;

    if (styleOption.window) {
        if (styleOption.window->isActive())
            styleOption.state |= QStyle::State_Active;
        if (m_control->isEnabled())
            styleOption.state |= QStyle::State_Enabled;
        if (m_control->hasActiveFocus())
            styleOption.state |= QStyle::State_HasFocus;
        if (m_control->isUnderMouse())
            styleOption.state |= QStyle::State_MouseOver;
        // Should this depend on the focusReason (e.g. only TabFocus) ?
        styleOption.state |= QStyle::State_KeyboardFocusChange;
    }

    if (m_overrideState != None) {
        // In Button.qml we fade between two versions of
        // the handle, depending on if it's hovered or not
        if (m_overrideState & AlwaysHovered)
            styleOption.state |= QStyle::State_MouseOver;
        else if (m_overrideState & NeverHovered)
            styleOption.state &= ~QStyle::State_MouseOver;
    }

    qqc2Info() << styleOption;
}

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/items/qquickstyleitem.cpp, line 312, as _ZN15QQuickStyleItem19paintControlToImageEv
inline void QQuickStyleItem::paintControlToImage()
{
    qqc2InfoHeading("PAINT");
    const QSize imgSize = imageSize();
    if (imgSize.isEmpty())
        return;

    m_dirty.setFlag(DirtyFlag::Image, false);

    // The size of m_paintedImage should normally be imgSize * dpr. The problem is
    // that the dpr can be e.g 1.25, which means that the size can end up having a
    // fraction. But an image cannot have a size with a fraction, so it would need
    // to be rounded. But on the flip side, rounding the size means that the size
    // of the scene graph node (which is, when the texture is not scaled,
    // m_paintedImage.size() / dpr), will end up with a fraction instead. And this
    // causes rendering artifacts in the scene graph when the texture is mapped
    // to physical screen coordinates. So for that reason we calculate an image size
    // that might be slightly larger than imgSize, so that imgSize * dpr lands on a
    // whole number. The result is that neither the image size, nor the scene graph
    // node, ends up with a size that has a fraction.
    const qreal dpr = window()->effectiveDevicePixelRatio();
    const int alignedW = int(dprAlignedSize(imgSize.width()) * dpr);
    const int alignedH = int(dprAlignedSize(imgSize.height()) * dpr);
    const QSize alignedSize = QSize(alignedW, alignedH);

    if (m_paintedImage.size() != alignedSize) {
        m_paintedImage = QImage(alignedSize, QImage::Format_ARGB32_Premultiplied);
        m_paintedImage.setDevicePixelRatio(dpr);
        qqc2Info() << "created image with dpr aligned size:" << alignedSize;
    }

    m_paintedImage.fill(Qt::transparent);

    QPainter painter(&m_paintedImage);
    paintEvent(&painter);

#ifdef QT_DEBUG
    if (m_debugFlags != NoDebug) {
        painter.setPen(QColor(255, 0, 0, 255));
        if (m_debugFlags.testFlag(ImageRect))
            painter.drawRect(QRect(QPoint(0, 0), alignedSize / dpr));
        if (m_debugFlags.testFlag(LayoutRect)) {
            const auto m = layoutMargins();
            QRect rect = QRect(QPoint(0, 0), imgSize);
            rect.adjust(m.left(), m.top(), -m.right(), -m.bottom());
            painter.drawRect(rect);
        }
        if (m_debugFlags.testFlag(ContentRect)) {
            const auto p = contentPadding();
            QRect rect = QRect(QPoint(0, 0), imgSize);
            rect.adjust(p.left(), p.top(), -p.right(), -p.bottom());
            painter.drawRect(rect);
        }
        if (m_debugFlags.testFlag(InputContentSize)) {
            const int offset = 2;
            const QPoint p = m_styleItemGeometry.contentRect.topLeft();
            painter.drawLine(p.x() - offset, p.y() - offset, p.x() + m_contentSize.width(), p.y() - offset);
            painter.drawLine(p.x() - offset, p.y() - offset, p.x() - offset, p.y() + m_contentSize.height());
        }
        if (m_debugFlags.testFlag(NinePatchMargins)) {
            const QMargins m = m_styleItemGeometry.ninePatchMargins;
            if (m.right() != -1) {
                painter.drawLine(m.left(), 0, m.left(), imgSize.height());
                painter.drawLine(imgSize.width() - m.right(), 0, imgSize.width() - m.right(), imgSize.height());
            }
            if (m.bottom() != -1) {
                painter.drawLine(0, m.top(), imgSize.width(), m.top());
                painter.drawLine(0, imgSize.height() - m.bottom(), imgSize.width(), imgSize.height() - m.bottom());
            }
        }
        if (m_debugFlags.testFlag(SaveImage)) {
            static int nr = -1;
            ++nr;
            static QString filename = QStringLiteral("styleitem_saveimage_");
            const QString path = QDir::current().absoluteFilePath(filename);
            const QString name = path + QString::number(nr) + QStringLiteral(".png");
            m_paintedImage.save(name);
            qDebug() << "image saved to:" << name;
        }
    }
#endif

    update();
}

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/items/qquickstyleitem.cpp, line 51, as _ZNK15QQuickStyleItem14dprAlignedSizeEi
inline int QQuickStyleItem::dprAlignedSize(const int size) const
{
    // Return the first value equal to or bigger than size
    // that is a whole number when multiplied with the dpr.
    static int multiplier = [&]() {
        const qreal dpr = window()->effectiveDevicePixelRatio();
        for (int m = 1; m <= 10; ++m) {
            const qreal v = m * dpr;
            if (v == int(v))
                return m;
        }

        qWarning() << "The current dpr (" << dpr << ") is not supported"
                   << "by the style and might result in drawing artifacts";
        return 1;
    }();

    return int(qCeil(qreal(size) / qreal(multiplier)) * multiplier);
}

//  from ../qtdeclarative/src/quickcontrols/quicknativestyle/items/qquickstyleitem.cpp, line 411, as _ZN15QQuickStyleItem12addDebugInfoEv
#if defined(QT_DEBUG)
inline void QQuickStyleItem::addDebugInfo()
{
    // Example debug strings:
    // "QQC2_NATIVESTYLE_DEBUG="myButton info contentRect"
    // "QQC2_NATIVESTYLE_DEBUG="ComboBox ninepatchmargins"
    // "QQC2_NATIVESTYLE_DEBUG="All layoutrect"

    static const auto debugString = qEnvironmentVariable("QQC2_NATIVESTYLE_DEBUG");
    static const auto matchAll = debugString.startsWith(QLatin1String("All "));
    static const auto prefix = QStringLiteral("QQuickStyleItem");
    if (debugString.isEmpty())
        return;

    const auto objectName = m_control->objectName();
    const auto typeName = QString::fromUtf8(metaObject()->className()).remove(prefix);
    const bool matchName = !objectName.isEmpty() && debugString.startsWith(objectName);
    const bool matchType = debugString.startsWith(typeName);

    if (!(matchAll || matchName || matchType))
        return;

#define QQC2_DEBUG_FLAG(FLAG) \
    if (debugString.contains(QLatin1String(#FLAG), Qt::CaseInsensitive)) m_debugFlags |= FLAG

    QQC2_DEBUG_FLAG(Info);
    QQC2_DEBUG_FLAG(ImageRect);
    QQC2_DEBUG_FLAG(ContentRect);
    QQC2_DEBUG_FLAG(LayoutRect);
    QQC2_DEBUG_FLAG(InputContentSize);
    QQC2_DEBUG_FLAG(DontUseNinePatchImage);
    QQC2_DEBUG_FLAG(NinePatchMargins);
    QQC2_DEBUG_FLAG(Unscaled);
    QQC2_DEBUG_FLAG(Debug);
    QQC2_DEBUG_FLAG(SaveImage);

    if (m_debugFlags & (DontUseNinePatchImage
                        | InputContentSize
                        | ContentRect
                        | LayoutRect
                        | NinePatchMargins)) {
        // Some rects will not fit inside the drawn image unless
        // we switch off (nine patch) image scaling.
        m_debugFlags |= DontUseNinePatchImage;
        m_useNinePatchImage = false;
    }

    if (m_debugFlags != NoDebug)
        qDebug() << "debug options set for" << typeName << "(" << objectName << "):" << m_debugFlags;
    else
        qDebug() << "available debug options:" << DebugFlags(0xFFFF);
}
#endif  // defined(QT_DEBUG)
//  -----------------------------------------------------------------------
#endif  // defined(Q_OS_MACOS) || defined(Q_OS_WIN)

//  const QMetaObject *QQuickStyleItem::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK15QQuickStyleItem10metaObjectEv(
    const QQuickStyleItem *self) {
  return self->metaObject();
}

//  QQuickStyleItem::~QQuickStyleItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQuickStyleItemD1Ev(QQuickStyleItem *self) {
  delete self;
}

//  QSize QQuickStyleItem::contentSize() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK15QQuickStyleItem11contentSizeEv(
    const QQuickStyleItem *self) {
  return new QSize(self->contentSize());
}

//  QFont QQuickStyleItem::styleFont(QQuickItem *control) const
extern "C" Q_DECL_EXPORT
QFont *ritual_ZNK15QQuickStyleItem9styleFontEP10QQuickItem(
    const QQuickStyleItem *self,
    QQuickItem *control) {
  return new QFont(self->styleFont(control));
}

//  void QQuickStyleItem::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQuickStyleItem17componentCompleteEv(
    QQuickStyleItem *self) {
  self->componentComplete();
}

//  QSGNode *QQuickStyleItem::updatePaintNode(QSGNode *oldNode,
//      QQuickItem::UpdatePaintNodeData *updatePaintNodeData)
extern "C" Q_DECL_EXPORT
QSGNode *ritual_ZN15QQuickStyleItem15updatePaintNodeEP7QSGNodePN10QQuickItem19UpdatePaintNodeDataE(
    QQuickStyleItem *self,
    QSGNode *oldNode,
    QQuickItem::UpdatePaintNodeData *updatePaintNodeData) {
  return self->updatePaintNode(oldNode, updatePaintNodeData);
}

//  void QQuickStyleItem::geometryChange(const QRectF &newGeometry,
//      const QRectF &oldGeometry)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQuickStyleItem14geometryChangeERK6QRectFS2_(
    QQuickStyleItem *self,
    const QRectF *newGeometry,
    const QRectF *oldGeometry) {
  self->geometryChange(*newGeometry, *oldGeometry);
}

//  void QQuickStyleItem::itemChange(ItemChange change, const
//      ItemChangeData &data)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQuickStyleItem10itemChangeEN10QQuickItem10ItemChangeERKNS0_14ItemChangeDataE(
    QQuickStyleItem *self,
    QQuickItem::ItemChange change,
    const QQuickItem::ItemChangeData *data) {
  self->itemChange(change, *data);
}

//  void QQuickStyleItem::updatePolish()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQuickStyleItem12updatePolishEv(QQuickStyleItem *self) {
  self->updatePolish();
}

//  void QQuickStyleItem::connectToControl() const
extern "C" Q_DECL_EXPORT
void ritual_ZNK15QQuickStyleItem16connectToControlEv(
    const QQuickStyleItem *self) {
  self->connectToControl();
}

//  void QQuickStyleItem::paintEvent(QPainter *painter) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK15QQuickStyleItem10paintEventEP8QPainter(
    const QQuickStyleItem *self,
    QPainter *painter) {
  self->paintEvent(painter);
}

//  StyleItemGeometry QQuickStyleItem::calculateGeometry()
extern "C" Q_DECL_EXPORT
StyleItemGeometry *ritual_ZN15QQuickStyleItem17calculateGeometryEv(
    QQuickStyleItem *self) {
  return new StyleItemGeometry(self->calculateGeometry());
}

//  bool QQuickStyleItem::event(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_ZN15QQuickStyleItem5eventEP6QEvent(
    QQuickStyleItem *self,
    QEvent *event) {
  return self->event(event);
}

#endif  // defined(Q_OS_MACOS) || defined(Q_OS_WIN)

//  Added by dev_tooling.RitualGenerator on 2026-11-30 (the hand fix
//  of the classes its probe refused): the rituals the cute class
//  calls that this file did not have yet.

#if defined(Q_OS_MACOS) || defined(Q_OS_WIN)
#include <QtQuick/QtQuick>
#include <QtQuick/qquickitem.h>
#include <QtQuickNativeStyle/QtQuickNativeStyle>
#include <QtCore/qpoint.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <QtGui/qimage.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickNativeStyle/private/qquickstyleitem_p.h>
#include <QtQuickNativeStyle/private/qqc2qstylehelper_p.h>
#include <QtQuickTemplates2/private/qquickbutton_p.h>
#include <QtQuickTemplates2/private/qquickcontrol_p.h>
#include <QtQuickNativeStyle/private/qquickstyleitembutton_p.h>
#include <QtQuick/private/qquickwindow_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  Edited by hand on 2026-11-30: the pieces of qquickstyleitem.cpp
//  taken here are taken out: this file holds the whole of that
//  file already.

//  -----------------------------------------------------------------------

//  Only a class built on QQuickStyleItem may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQQuickStyleItem : QQuickStyleItem {
  using QQuickStyleItem::updatePaintNode;
  using QQuickStyleItem::geometryChange;
  using QQuickStyleItem::itemChange;
  using QQuickStyleItem::connectToControl;
};

//  A QQuickStyleItem that Python can take functions over in. Every QQuickStyleItem
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef const QFont * (*CuteQQuickStyleItemCall0)(const void *, QQuickItem *, int *);
typedef void (*CuteQQuickStyleItemCall1)(const void *, int *);
typedef void * (*CuteQQuickStyleItemCall2)(const void *, QSGNode *, QQuickItem::UpdatePaintNodeData *, int *);
typedef void (*CuteQQuickStyleItemCall3)(const void *, const QRectF *, const QRectF *, int *);
typedef void (*CuteQQuickStyleItemCall4)(const void *, int, const QQuickItem::ItemChangeData *, int *);
typedef void (*CuteQQuickStyleItemCall5)(const void *, int *);
typedef void (*CuteQQuickStyleItemCall6)(const void *, int *);
typedef void (*CuteQQuickStyleItemCall7)(const void *, QPainter *, int *);
typedef const StyleItemGeometry * (*CuteQQuickStyleItemCall8)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickStyleItemCall9)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
typedef const QRectF * (*CuteQQuickStyleItemCall10)(const void *, int *);
typedef const QRectF * (*CuteQQuickStyleItemCall11)(const void *, int *);
typedef bool (*CuteQQuickStyleItemCall12)(const void *, const QPointF *, int *);
#if QT_CONFIG(im)
typedef const QVariant * (*CuteQQuickStyleItemCall13)(const void *, int, int *);
#endif  // QT_CONFIG(im)
typedef bool (*CuteQQuickStyleItemCall14)(const void *, int *);
typedef void * (*CuteQQuickStyleItemCall15)(const void *, int *);
typedef void (*CuteQQuickStyleItemCall16)(const void *, int *);
typedef void (*CuteQQuickStyleItemCall17)(const void *, QKeyEvent *, int *);
typedef void (*CuteQQuickStyleItemCall18)(const void *, QKeyEvent *, int *);
#if QT_CONFIG(im)
typedef void (*CuteQQuickStyleItemCall19)(const void *, QInputMethodEvent *, int *);
#endif  // QT_CONFIG(im)
typedef void (*CuteQQuickStyleItemCall20)(const void *, QFocusEvent *, int *);
typedef void (*CuteQQuickStyleItemCall21)(const void *, QFocusEvent *, int *);
typedef void (*CuteQQuickStyleItemCall22)(const void *, QMouseEvent *, int *);
typedef void (*CuteQQuickStyleItemCall23)(const void *, QMouseEvent *, int *);
typedef void (*CuteQQuickStyleItemCall24)(const void *, QMouseEvent *, int *);
typedef void (*CuteQQuickStyleItemCall25)(const void *, QMouseEvent *, int *);
typedef void (*CuteQQuickStyleItemCall26)(const void *, int *);
typedef void (*CuteQQuickStyleItemCall27)(const void *, int *);
#if QT_CONFIG(wheelevent)
typedef void (*CuteQQuickStyleItemCall28)(const void *, QWheelEvent *, int *);
#endif  // QT_CONFIG(wheelevent)
typedef void (*CuteQQuickStyleItemCall29)(const void *, QTouchEvent *, int *);
typedef void (*CuteQQuickStyleItemCall30)(const void *, QHoverEvent *, int *);
typedef void (*CuteQQuickStyleItemCall31)(const void *, QHoverEvent *, int *);
typedef void (*CuteQQuickStyleItemCall32)(const void *, QHoverEvent *, int *);
#if QT_CONFIG(quick_draganddrop)
typedef void (*CuteQQuickStyleItemCall33)(const void *, QDragEnterEvent *, int *);
#endif  // QT_CONFIG(quick_draganddrop)
#if QT_CONFIG(quick_draganddrop)
typedef void (*CuteQQuickStyleItemCall34)(const void *, QDragMoveEvent *, int *);
#endif  // QT_CONFIG(quick_draganddrop)
#if QT_CONFIG(quick_draganddrop)
typedef void (*CuteQQuickStyleItemCall35)(const void *, QDragLeaveEvent *, int *);
#endif  // QT_CONFIG(quick_draganddrop)
#if QT_CONFIG(quick_draganddrop)
typedef void (*CuteQQuickStyleItemCall36)(const void *, QDropEvent *, int *);
#endif  // QT_CONFIG(quick_draganddrop)
typedef bool (*CuteQQuickStyleItemCall37)(const void *, QQuickItem *, QEvent *, int *);
typedef void (*CuteQQuickStyleItemCall38)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickStyleItemCall39)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickStyleItemCall40)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickStyleItemCall41)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickStyleItemCall42)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickStyleItemCall43)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickStyleItemCall44)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQuickStyleItem : public QQuickStyleItem {
public:
  using QQuickStyleItem::QQuickStyleItem;
  void *taken[45] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK15QQuickStyleItem9styleFontEP10QQuickItem")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQmlParserStatus17componentCompleteEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem15updatePaintNodeEP7QSGNodePNS_19UpdatePaintNodeDataE")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem14geometryChangeERK6QRectFS2_")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem10itemChangeENS_10ItemChangeERKNS_14ItemChangeDataE")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem12updatePolishEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK15QQuickStyleItem16connectToControlEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK15QQuickStyleItem10paintEventEP8QPainter")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QQuickStyleItem17calculateGeometryEv")) {
      taken[8] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZNK10QQuickItem12boundingRectEv")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK10QQuickItem8clipRectEv")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK10QQuickItem8containsERK7QPointF")) {
      taken[12] = call;
      return true;
    }
#if QT_CONFIG(im)
    if (!std::strcmp(key, "_ZNK10QQuickItem16inputMethodQueryEN2Qt16InputMethodQueryE")) {
      taken[13] = call;
      return true;
    }
#endif  // QT_CONFIG(im)
    if (!std::strcmp(key, "_ZNK10QQuickItem17isTextureProviderEv")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK10QQuickItem15textureProviderEv")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQmlParserStatus10classBeginEv")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem13keyPressEventEP9QKeyEvent")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem15keyReleaseEventEP9QKeyEvent")) {
      taken[18] = call;
      return true;
    }
#if QT_CONFIG(im)
    if (!std::strcmp(key, "_ZN10QQuickItem16inputMethodEventEP17QInputMethodEvent")) {
      taken[19] = call;
      return true;
    }
#endif  // QT_CONFIG(im)
    if (!std::strcmp(key, "_ZN10QQuickItem12focusInEventEP11QFocusEvent")) {
      taken[20] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem13focusOutEventEP11QFocusEvent")) {
      taken[21] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem15mousePressEventEP11QMouseEvent")) {
      taken[22] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem14mouseMoveEventEP11QMouseEvent")) {
      taken[23] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem17mouseReleaseEventEP11QMouseEvent")) {
      taken[24] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem21mouseDoubleClickEventEP11QMouseEvent")) {
      taken[25] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem16mouseUngrabEventEv")) {
      taken[26] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem16touchUngrabEventEv")) {
      taken[27] = call;
      return true;
    }
#if QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN10QQuickItem10wheelEventEP11QWheelEvent")) {
      taken[28] = call;
      return true;
    }
#endif  // QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN10QQuickItem10touchEventEP11QTouchEvent")) {
      taken[29] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem15hoverEnterEventEP11QHoverEvent")) {
      taken[30] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem14hoverMoveEventEP11QHoverEvent")) {
      taken[31] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem15hoverLeaveEventEP11QHoverEvent")) {
      taken[32] = call;
      return true;
    }
#if QT_CONFIG(quick_draganddrop)
    if (!std::strcmp(key, "_ZN10QQuickItem14dragEnterEventEP15QDragEnterEvent")) {
      taken[33] = call;
      return true;
    }
#endif  // QT_CONFIG(quick_draganddrop)
#if QT_CONFIG(quick_draganddrop)
    if (!std::strcmp(key, "_ZN10QQuickItem13dragMoveEventEP14QDragMoveEvent")) {
      taken[34] = call;
      return true;
    }
#endif  // QT_CONFIG(quick_draganddrop)
#if QT_CONFIG(quick_draganddrop)
    if (!std::strcmp(key, "_ZN10QQuickItem14dragLeaveEventEP15QDragLeaveEvent")) {
      taken[35] = call;
      return true;
    }
#endif  // QT_CONFIG(quick_draganddrop)
#if QT_CONFIG(quick_draganddrop)
    if (!std::strcmp(key, "_ZN10QQuickItem9dropEventEP10QDropEvent")) {
      taken[36] = call;
      return true;
    }
#endif  // QT_CONFIG(quick_draganddrop)
    if (!std::strcmp(key, "_ZN10QQuickItem21childMouseEventFilterEPS_P6QEvent")) {
      taken[37] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem16releaseResourcesEv")) {
      taken[38] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[39] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[40] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[41] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[42] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[43] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[44] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  QFont QQuickStyleItem::styleFont(QQuickItem *control) const
  QFont styleFont(QQuickItem *control) const override {
    if (taken[0]) {
      int handled = 0;
      CuteQQuickStyleItemCall0 call = reinterpret_cast<CuteQQuickStyleItemCall0>(taken[0]);
      const QFont * given = call(this, control, &handled);
      if (handled && given) return *given;
    }
    return QQuickStyleItem::styleFont(control);
  }

  //  void QQuickStyleItem::componentComplete()
  void componentComplete() override {
    if (taken[1]) {
      int handled = 0;
      CuteQQuickStyleItemCall1 call = reinterpret_cast<CuteQQuickStyleItemCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickStyleItem::componentComplete();
  }

  //  QSGNode *QQuickStyleItem::updatePaintNode(QSGNode *oldNode,
  //      QQuickItem::UpdatePaintNodeData *updatePaintNodeData)
  QSGNode *updatePaintNode(
      QSGNode *oldNode,
      QQuickItem::UpdatePaintNodeData *updatePaintNodeData) override {
    if (taken[2]) {
      int handled = 0;
      CuteQQuickStyleItemCall2 call = reinterpret_cast<CuteQQuickStyleItemCall2>(taken[2]);
      void * given = call(this, oldNode, updatePaintNodeData, &handled);
      if (handled) return static_cast<QSGNode *>(given);
    }
    return QQuickStyleItem::updatePaintNode(oldNode, updatePaintNodeData);
  }

  //  void QQuickStyleItem::geometryChange(const QRectF &newGeometry, const
  //      QRectF &oldGeometry)
  void geometryChange(
      const QRectF &newGeometry,
      const QRectF &oldGeometry) override {
    if (taken[3]) {
      int handled = 0;
      CuteQQuickStyleItemCall3 call = reinterpret_cast<CuteQQuickStyleItemCall3>(taken[3]);
      call(this, &newGeometry, &oldGeometry, &handled);
      if (handled) return;
    }
    QQuickStyleItem::geometryChange(newGeometry, oldGeometry);
  }

  //  void QQuickStyleItem::itemChange(ItemChange change, const
  //      ItemChangeData &data)
  void itemChange(
      QQuickItem::ItemChange change,
      const QQuickItem::ItemChangeData &data) override {
    if (taken[4]) {
      int handled = 0;
      CuteQQuickStyleItemCall4 call = reinterpret_cast<CuteQQuickStyleItemCall4>(taken[4]);
      call(this, static_cast<int>(change), &data, &handled);
      if (handled) return;
    }
    QQuickStyleItem::itemChange(change, data);
  }

  //  void QQuickStyleItem::updatePolish()
  void updatePolish() override {
    if (taken[5]) {
      int handled = 0;
      CuteQQuickStyleItemCall5 call = reinterpret_cast<CuteQQuickStyleItemCall5>(taken[5]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickStyleItem::updatePolish();
  }

  //  void QQuickStyleItem::connectToControl() const
  void connectToControl() const override {
    if (taken[6]) {
      int handled = 0;
      CuteQQuickStyleItemCall6 call = reinterpret_cast<CuteQQuickStyleItemCall6>(taken[6]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickStyleItem::connectToControl();
  }

  //  void QQuickStyleItem::paintEvent(QPainter *painter) const
  void paintEvent(QPainter *painter) const override {
    if (taken[7]) {
      int handled = 0;
      CuteQQuickStyleItemCall7 call = reinterpret_cast<CuteQQuickStyleItemCall7>(taken[7]);
      call(this, painter, &handled);
      if (handled) return;
    }
  }

  //  StyleItemGeometry QQuickStyleItem::calculateGeometry()
  StyleItemGeometry calculateGeometry() override {
    if (taken[8]) {
      int handled = 0;
      CuteQQuickStyleItemCall8 call = reinterpret_cast<CuteQQuickStyleItemCall8>(taken[8]);
      const StyleItemGeometry * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return {};
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QQuickStyleItem::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[9]) {
      int handled = 0;
      CuteQQuickStyleItemCall9 call = reinterpret_cast<CuteQQuickStyleItemCall9>(taken[9]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QQuickStyleItem::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  QRectF QQuickItem::boundingRect() const
  QRectF boundingRect() const override {
    if (taken[10]) {
      int handled = 0;
      CuteQQuickStyleItemCall10 call = reinterpret_cast<CuteQQuickStyleItemCall10>(taken[10]);
      const QRectF * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QQuickItem::boundingRect();
  }

  //  QRectF QQuickItem::clipRect() const
  QRectF clipRect() const override {
    if (taken[11]) {
      int handled = 0;
      CuteQQuickStyleItemCall11 call = reinterpret_cast<CuteQQuickStyleItemCall11>(taken[11]);
      const QRectF * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QQuickItem::clipRect();
  }

  //  bool QQuickItem::contains(const QPointF &point) const
  bool contains(const QPointF &point) const override {
    if (taken[12]) {
      int handled = 0;
      CuteQQuickStyleItemCall12 call = reinterpret_cast<CuteQQuickStyleItemCall12>(taken[12]);
      bool given = call(this, &point, &handled);
      if (handled) return given;
    }
    return QQuickItem::contains(point);
  }

#if QT_CONFIG(im)
  //  QVariant QQuickItem::inputMethodQuery(Qt::InputMethodQuery query)
  //      const
  QVariant inputMethodQuery(Qt::InputMethodQuery query) const override {
    if (taken[13]) {
      int handled = 0;
      CuteQQuickStyleItemCall13 call = reinterpret_cast<CuteQQuickStyleItemCall13>(taken[13]);
      const QVariant * given = call(this, static_cast<int>(query), &handled);
      if (handled && given) return *given;
    }
    return QQuickItem::inputMethodQuery(query);
  }
#endif  // QT_CONFIG(im)

  //  bool QQuickItem::isTextureProvider() const
  bool isTextureProvider() const override {
    if (taken[14]) {
      int handled = 0;
      CuteQQuickStyleItemCall14 call = reinterpret_cast<CuteQQuickStyleItemCall14>(taken[14]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QQuickItem::isTextureProvider();
  }

  //  QSGTextureProvider *QQuickItem::textureProvider() const
  QSGTextureProvider *textureProvider() const override {
    if (taken[15]) {
      int handled = 0;
      CuteQQuickStyleItemCall15 call = reinterpret_cast<CuteQQuickStyleItemCall15>(taken[15]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QSGTextureProvider *>(given);
    }
    return QQuickItem::textureProvider();
  }

  //  void QQuickItem::classBegin()
  void classBegin() override {
    if (taken[16]) {
      int handled = 0;
      CuteQQuickStyleItemCall16 call = reinterpret_cast<CuteQQuickStyleItemCall16>(taken[16]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickItem::classBegin();
  }

  //  void QQuickItem::keyPressEvent(QKeyEvent *event)
  void keyPressEvent(QKeyEvent *event) override {
    if (taken[17]) {
      int handled = 0;
      CuteQQuickStyleItemCall17 call = reinterpret_cast<CuteQQuickStyleItemCall17>(taken[17]);
      call(this, event, &handled);
      if (handled) return;
    }
    QQuickItem::keyPressEvent(event);
  }

  //  void QQuickItem::keyReleaseEvent(QKeyEvent *event)
  void keyReleaseEvent(QKeyEvent *event) override {
    if (taken[18]) {
      int handled = 0;
      CuteQQuickStyleItemCall18 call = reinterpret_cast<CuteQQuickStyleItemCall18>(taken[18]);
      call(this, event, &handled);
      if (handled) return;
    }
    QQuickItem::keyReleaseEvent(event);
  }

#if QT_CONFIG(im)
  //  void QQuickItem::inputMethodEvent(QInputMethodEvent *a0)
  void inputMethodEvent(QInputMethodEvent *a0) override {
    if (taken[19]) {
      int handled = 0;
      CuteQQuickStyleItemCall19 call = reinterpret_cast<CuteQQuickStyleItemCall19>(taken[19]);
      call(this, a0, &handled);
      if (handled) return;
    }
    QQuickItem::inputMethodEvent(a0);
  }
#endif  // QT_CONFIG(im)

  //  void QQuickItem::focusInEvent(QFocusEvent *a0)
  void focusInEvent(QFocusEvent *a0) override {
    if (taken[20]) {
      int handled = 0;
      CuteQQuickStyleItemCall20 call = reinterpret_cast<CuteQQuickStyleItemCall20>(taken[20]);
      call(this, a0, &handled);
      if (handled) return;
    }
    QQuickItem::focusInEvent(a0);
  }

  //  void QQuickItem::focusOutEvent(QFocusEvent *a0)
  void focusOutEvent(QFocusEvent *a0) override {
    if (taken[21]) {
      int handled = 0;
      CuteQQuickStyleItemCall21 call = reinterpret_cast<CuteQQuickStyleItemCall21>(taken[21]);
      call(this, a0, &handled);
      if (handled) return;
    }
    QQuickItem::focusOutEvent(a0);
  }

  //  void QQuickItem::mousePressEvent(QMouseEvent *event)
  void mousePressEvent(QMouseEvent *event) override {
    if (taken[22]) {
      int handled = 0;
      CuteQQuickStyleItemCall22 call = reinterpret_cast<CuteQQuickStyleItemCall22>(taken[22]);
      call(this, event, &handled);
      if (handled) return;
    }
    QQuickItem::mousePressEvent(event);
  }

  //  void QQuickItem::mouseMoveEvent(QMouseEvent *event)
  void mouseMoveEvent(QMouseEvent *event) override {
    if (taken[23]) {
      int handled = 0;
      CuteQQuickStyleItemCall23 call = reinterpret_cast<CuteQQuickStyleItemCall23>(taken[23]);
      call(this, event, &handled);
      if (handled) return;
    }
    QQuickItem::mouseMoveEvent(event);
  }

  //  void QQuickItem::mouseReleaseEvent(QMouseEvent *event)
  void mouseReleaseEvent(QMouseEvent *event) override {
    if (taken[24]) {
      int handled = 0;
      CuteQQuickStyleItemCall24 call = reinterpret_cast<CuteQQuickStyleItemCall24>(taken[24]);
      call(this, event, &handled);
      if (handled) return;
    }
    QQuickItem::mouseReleaseEvent(event);
  }

  //  void QQuickItem::mouseDoubleClickEvent(QMouseEvent *event)
  void mouseDoubleClickEvent(QMouseEvent *event) override {
    if (taken[25]) {
      int handled = 0;
      CuteQQuickStyleItemCall25 call = reinterpret_cast<CuteQQuickStyleItemCall25>(taken[25]);
      call(this, event, &handled);
      if (handled) return;
    }
    QQuickItem::mouseDoubleClickEvent(event);
  }

  //  void QQuickItem::mouseUngrabEvent()
  void mouseUngrabEvent() override {
    if (taken[26]) {
      int handled = 0;
      CuteQQuickStyleItemCall26 call = reinterpret_cast<CuteQQuickStyleItemCall26>(taken[26]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickItem::mouseUngrabEvent();
  }

  //  void QQuickItem::touchUngrabEvent()
  void touchUngrabEvent() override {
    if (taken[27]) {
      int handled = 0;
      CuteQQuickStyleItemCall27 call = reinterpret_cast<CuteQQuickStyleItemCall27>(taken[27]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickItem::touchUngrabEvent();
  }

#if QT_CONFIG(wheelevent)
  //  void QQuickItem::wheelEvent(QWheelEvent *event)
  void wheelEvent(QWheelEvent *event) override {
    if (taken[28]) {
      int handled = 0;
      CuteQQuickStyleItemCall28 call = reinterpret_cast<CuteQQuickStyleItemCall28>(taken[28]);
      call(this, event, &handled);
      if (handled) return;
    }
    QQuickItem::wheelEvent(event);
  }
#endif  // QT_CONFIG(wheelevent)

  //  void QQuickItem::touchEvent(QTouchEvent *event)
  void touchEvent(QTouchEvent *event) override {
    if (taken[29]) {
      int handled = 0;
      CuteQQuickStyleItemCall29 call = reinterpret_cast<CuteQQuickStyleItemCall29>(taken[29]);
      call(this, event, &handled);
      if (handled) return;
    }
    QQuickItem::touchEvent(event);
  }

  //  void QQuickItem::hoverEnterEvent(QHoverEvent *event)
  void hoverEnterEvent(QHoverEvent *event) override {
    if (taken[30]) {
      int handled = 0;
      CuteQQuickStyleItemCall30 call = reinterpret_cast<CuteQQuickStyleItemCall30>(taken[30]);
      call(this, event, &handled);
      if (handled) return;
    }
    QQuickItem::hoverEnterEvent(event);
  }

  //  void QQuickItem::hoverMoveEvent(QHoverEvent *event)
  void hoverMoveEvent(QHoverEvent *event) override {
    if (taken[31]) {
      int handled = 0;
      CuteQQuickStyleItemCall31 call = reinterpret_cast<CuteQQuickStyleItemCall31>(taken[31]);
      call(this, event, &handled);
      if (handled) return;
    }
    QQuickItem::hoverMoveEvent(event);
  }

  //  void QQuickItem::hoverLeaveEvent(QHoverEvent *event)
  void hoverLeaveEvent(QHoverEvent *event) override {
    if (taken[32]) {
      int handled = 0;
      CuteQQuickStyleItemCall32 call = reinterpret_cast<CuteQQuickStyleItemCall32>(taken[32]);
      call(this, event, &handled);
      if (handled) return;
    }
    QQuickItem::hoverLeaveEvent(event);
  }

#if QT_CONFIG(quick_draganddrop)
  //  void QQuickItem::dragEnterEvent(QDragEnterEvent *a0)
  void dragEnterEvent(QDragEnterEvent *a0) override {
    if (taken[33]) {
      int handled = 0;
      CuteQQuickStyleItemCall33 call = reinterpret_cast<CuteQQuickStyleItemCall33>(taken[33]);
      call(this, a0, &handled);
      if (handled) return;
    }
    QQuickItem::dragEnterEvent(a0);
  }
#endif  // QT_CONFIG(quick_draganddrop)

#if QT_CONFIG(quick_draganddrop)
  //  void QQuickItem::dragMoveEvent(QDragMoveEvent *a0)
  void dragMoveEvent(QDragMoveEvent *a0) override {
    if (taken[34]) {
      int handled = 0;
      CuteQQuickStyleItemCall34 call = reinterpret_cast<CuteQQuickStyleItemCall34>(taken[34]);
      call(this, a0, &handled);
      if (handled) return;
    }
    QQuickItem::dragMoveEvent(a0);
  }
#endif  // QT_CONFIG(quick_draganddrop)

#if QT_CONFIG(quick_draganddrop)
  //  void QQuickItem::dragLeaveEvent(QDragLeaveEvent *a0)
  void dragLeaveEvent(QDragLeaveEvent *a0) override {
    if (taken[35]) {
      int handled = 0;
      CuteQQuickStyleItemCall35 call = reinterpret_cast<CuteQQuickStyleItemCall35>(taken[35]);
      call(this, a0, &handled);
      if (handled) return;
    }
    QQuickItem::dragLeaveEvent(a0);
  }
#endif  // QT_CONFIG(quick_draganddrop)

#if QT_CONFIG(quick_draganddrop)
  //  void QQuickItem::dropEvent(QDropEvent *a0)
  void dropEvent(QDropEvent *a0) override {
    if (taken[36]) {
      int handled = 0;
      CuteQQuickStyleItemCall36 call = reinterpret_cast<CuteQQuickStyleItemCall36>(taken[36]);
      call(this, a0, &handled);
      if (handled) return;
    }
    QQuickItem::dropEvent(a0);
  }
#endif  // QT_CONFIG(quick_draganddrop)

  //  bool QQuickItem::childMouseEventFilter(QQuickItem *a0, QEvent *a1)
  bool childMouseEventFilter(QQuickItem *a0, QEvent *a1) override {
    if (taken[37]) {
      int handled = 0;
      CuteQQuickStyleItemCall37 call = reinterpret_cast<CuteQQuickStyleItemCall37>(taken[37]);
      bool given = call(this, a0, a1, &handled);
      if (handled) return given;
    }
    return QQuickItem::childMouseEventFilter(a0, a1);
  }

  //  void QQuickItem::releaseResources()
  void releaseResources() override {
    if (taken[38]) {
      int handled = 0;
      CuteQQuickStyleItemCall38 call = reinterpret_cast<CuteQQuickStyleItemCall38>(taken[38]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickItem::releaseResources();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[39]) {
      int handled = 0;
      CuteQQuickStyleItemCall39 call = reinterpret_cast<CuteQQuickStyleItemCall39>(taken[39]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[40]) {
      int handled = 0;
      CuteQQuickStyleItemCall40 call = reinterpret_cast<CuteQQuickStyleItemCall40>(taken[40]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[41]) {
      int handled = 0;
      CuteQQuickStyleItemCall41 call = reinterpret_cast<CuteQQuickStyleItemCall41>(taken[41]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[42]) {
      int handled = 0;
      CuteQQuickStyleItemCall42 call = reinterpret_cast<CuteQQuickStyleItemCall42>(taken[42]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[43]) {
      int handled = 0;
      CuteQQuickStyleItemCall43 call = reinterpret_cast<CuteQQuickStyleItemCall43>(taken[43]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[44]) {
      int handled = 0;
      CuteQQuickStyleItemCall44 call = reinterpret_cast<CuteQQuickStyleItemCall44>(taken[44]);
      call(this, &signal, &handled);
      if (handled) return;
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
    return cuteClassMeta ? cuteClassMeta : QQuickStyleItem::metaObject();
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
    return QQuickStyleItem::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  qreal QQuickStyleItem::contentWidth()
extern "C" Q_DECL_EXPORT
qreal ritual_ZN15QQuickStyleItem12contentWidthEv(QQuickStyleItem *self) {
  return self->contentWidth();
}

//  void QQuickStyleItem::setContentWidth(qreal contentWidth)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQuickStyleItem15setContentWidthEd(
    QQuickStyleItem *self,
    qreal contentWidth) {
  self->setContentWidth(contentWidth);
}

//  qreal QQuickStyleItem::contentHeight()
extern "C" Q_DECL_EXPORT
qreal ritual_ZN15QQuickStyleItem13contentHeightEv(QQuickStyleItem *self) {
  return self->contentHeight();
}

//  void QQuickStyleItem::setContentHeight(qreal contentHeight)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQuickStyleItem16setContentHeightEd(
    QQuickStyleItem *self,
    qreal contentHeight) {
  self->setContentHeight(contentHeight);
}

//  QQuickStyleMargins QQuickStyleItem::contentPadding() const
extern "C" Q_DECL_EXPORT
QQuickStyleMargins *ritual_ZNK15QQuickStyleItem14contentPaddingEv(
    const QQuickStyleItem *self) {
  return new QQuickStyleMargins(self->contentPadding());
}

//  QQuickStyleMargins QQuickStyleItem::layoutMargins() const
extern "C" Q_DECL_EXPORT
QQuickStyleMargins *ritual_ZNK15QQuickStyleItem13layoutMarginsEv(
    const QQuickStyleItem *self) {
  return new QQuickStyleMargins(self->layoutMargins());
}

//  QSize QQuickStyleItem::minimumSize() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK15QQuickStyleItem11minimumSizeEv(
    const QQuickStyleItem *self) {
  return new QSize(self->minimumSize());
}

//  QSize QQuickStyleItem::imageSize() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK15QQuickStyleItem9imageSizeEv(const QQuickStyleItem *self) {
  return new QSize(self->imageSize());
}

//  qreal QQuickStyleItem::focusFrameRadius() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK15QQuickStyleItem16focusFrameRadiusEv(
    const QQuickStyleItem *self) {
  return self->focusFrameRadius();
}

//  void QQuickStyleItem::markGeometryDirty()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQuickStyleItem17markGeometryDirtyEv(QQuickStyleItem *self) {
  self->markGeometryDirty();
}

//  void QQuickStyleItem::markImageDirty()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQuickStyleItem14markImageDirtyEv(QQuickStyleItem *self) {
  self->markImageDirty();
}

//  void QQuickStyleItem::controlChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQuickStyleItem14controlChangedEv(QQuickStyleItem *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QQuickStyleItem")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "controlChanged()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "controlChanged()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QQuickStyleItem::contentPaddingChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQuickStyleItem21contentPaddingChangedEv(
    QQuickStyleItem *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QQuickStyleItem")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "contentPaddingChanged()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "contentPaddingChanged()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QQuickStyleItem::layoutMarginsChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQuickStyleItem20layoutMarginsChangedEv(
    QQuickStyleItem *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QQuickStyleItem")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "layoutMarginsChanged()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "layoutMarginsChanged()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QQuickStyleItem::fontChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQuickStyleItem11fontChangedEv(QQuickStyleItem *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QQuickStyleItem")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "fontChanged()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "fontChanged()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QQuickStyleItem::minimumSizeChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQuickStyleItem18minimumSizeChangedEv(
    QQuickStyleItem *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QQuickStyleItem")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "minimumSizeChanged()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "minimumSizeChanged()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  QStyle::State QQuickStyleItem::controlSize(QQuickItem *item)
extern "C" Q_DECL_EXPORT
int ritual_ZN15QQuickStyleItem11controlSizeEP10QQuickItem(QQuickItem *item) {
  return static_cast<int>(QQuickStyleItem::controlSize(item).toInt());
}

//  void QQuickStyleItem::initStyleOptionBase(QStyleOption &styleOption)
//      const
extern "C" Q_DECL_EXPORT
void ritual_ZNK15QQuickStyleItem19initStyleOptionBaseERN4QQC212QStyleOptionE(
    const QQuickStyleItem *self,
    QStyleOption *styleOption) {
  self->initStyleOptionBase(*styleOption);
}

//  void QQuickStyleItem::paintControlToImage()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQuickStyleItem19paintControlToImageEv(
    QQuickStyleItem *self) {
  self->paintControlToImage();
}

//  int QQuickStyleItem::dprAlignedSize(const int size) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK15QQuickStyleItem14dprAlignedSizeEi(
    const QQuickStyleItem *self,
    int size) {
  return self->dprAlignedSize(size);
}

#if defined(QT_DEBUG)
//  void QQuickStyleItem::addDebugInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQuickStyleItem12addDebugInfoEv(QQuickStyleItem *self) {
  self->addDebugInfo();
}
#endif  // defined(QT_DEBUG)

#if defined(QT_DEBUG)
//  reads the data member DebugFlags QQuickStyleItem::m_debugFlags
extern "C" Q_DECL_EXPORT
int ritual_get_15QQuickStyleItem12m_debugFlags(QQuickStyleItem *self) {
  return static_cast<int>(self->m_debugFlags.toInt());
}
#endif  // defined(QT_DEBUG)

#if defined(QT_DEBUG)
//  writes the data member DebugFlags QQuickStyleItem::m_debugFlags
extern "C" Q_DECL_EXPORT
void ritual_set_15QQuickStyleItem12m_debugFlags(
    QQuickStyleItem *self,
    int value) {
  self->m_debugFlags = QFlags<QQuickStyleItem::DebugFlag>::fromInt(value);
}
#endif  // defined(QT_DEBUG)

//  reads the data member OverrideState QQuickStyleItem::m_overrideState
extern "C" Q_DECL_EXPORT
QQuickStyleItem::OverrideState ritual_get_15QQuickStyleItem15m_overrideState(
    QQuickStyleItem *self) {
  return self->m_overrideState;
}

//  writes the data member OverrideState QQuickStyleItem::m_overrideState
extern "C" Q_DECL_EXPORT
void ritual_set_15QQuickStyleItem15m_overrideState(
    QQuickStyleItem *self,
    QQuickStyleItem::OverrideState value) {
  self->m_overrideState = value;
}

//  reads the data member QImage QQuickStyleItem::m_paintedImage
extern "C" Q_DECL_EXPORT
QImage *ritual_get_15QQuickStyleItem14m_paintedImage(QQuickStyleItem *self) {
  return &self->m_paintedImage;
}

//  writes the data member QImage QQuickStyleItem::m_paintedImage
extern "C" Q_DECL_EXPORT
void ritual_set_15QQuickStyleItem14m_paintedImage(
    QQuickStyleItem *self,
    const QImage *value) {
  self->m_paintedImage = *value;
}

//  reads the data member StyleItemGeometry
//      QQuickStyleItem::m_styleItemGeometry
extern "C" Q_DECL_EXPORT
StyleItemGeometry *ritual_get_15QQuickStyleItem19m_styleItemGeometry(
    QQuickStyleItem *self) {
  return &self->m_styleItemGeometry;
}

//  writes the data member StyleItemGeometry
//      QQuickStyleItem::m_styleItemGeometry
extern "C" Q_DECL_EXPORT
void ritual_set_15QQuickStyleItem19m_styleItemGeometry(
    QQuickStyleItem *self,
    const StyleItemGeometry *value) {
  self->m_styleItemGeometry = *value;
}

//  reads the data member QSizeF QQuickStyleItem::m_contentSize
extern "C" Q_DECL_EXPORT
QSizeF *ritual_get_15QQuickStyleItem13m_contentSize(QQuickStyleItem *self) {
  return &self->m_contentSize;
}

//  writes the data member QSizeF QQuickStyleItem::m_contentSize
extern "C" Q_DECL_EXPORT
void ritual_set_15QQuickStyleItem13m_contentSize(
    QQuickStyleItem *self,
    const QSizeF *value) {
  self->m_contentSize = *value;
}

//  reads the data member DirtyFlags QQuickStyleItem::m_dirty
extern "C" Q_DECL_EXPORT
int ritual_get_15QQuickStyleItem7m_dirty(QQuickStyleItem *self) {
  return static_cast<int>(self->m_dirty.toInt());
}

//  writes the data member DirtyFlags QQuickStyleItem::m_dirty
extern "C" Q_DECL_EXPORT
void ritual_set_15QQuickStyleItem7m_dirty(QQuickStyleItem *self, int value) {
  self->m_dirty = QFlags<QQuickStyleItem::DirtyFlag>::fromInt(value);
}

//  reads the data member bool QQuickStyleItem::m_useNinePatchImage
extern "C" Q_DECL_EXPORT
bool ritual_get_15QQuickStyleItem19m_useNinePatchImage(
    QQuickStyleItem *self) {
  return self->m_useNinePatchImage;
}

//  writes the data member bool QQuickStyleItem::m_useNinePatchImage
extern "C" Q_DECL_EXPORT
void ritual_set_15QQuickStyleItem19m_useNinePatchImage(
    QQuickStyleItem *self,
    bool value) {
  self->m_useNinePatchImage = value;
}

//  reads the data member bool QQuickStyleItem::m_polishing
extern "C" Q_DECL_EXPORT
bool ritual_get_15QQuickStyleItem11m_polishing(QQuickStyleItem *self) {
  return self->m_polishing;
}

//  writes the data member bool QQuickStyleItem::m_polishing
extern "C" Q_DECL_EXPORT
void ritual_set_15QQuickStyleItem11m_polishing(
    QQuickStyleItem *self,
    bool value) {
  self->m_polishing = value;
}

//  reads the data member QQuickWindow * QQuickStyleItem::m_connectedWindow
extern "C" Q_DECL_EXPORT
QQuickWindow *ritual_get_15QQuickStyleItem17m_connectedWindow(
    QQuickStyleItem *self) {
  return self->m_connectedWindow;
}

//  writes the data member QQuickWindow * QQuickStyleItem::m_connectedWindow
extern "C" Q_DECL_EXPORT
void ritual_set_15QQuickStyleItem17m_connectedWindow(
    QQuickStyleItem *self,
    QQuickWindow *value) {
  self->m_connectedWindow = value;
}

#if !(defined(Q_OS_MACOS))
//  reads the data member int QQuickStyleItem::m_transitionDuration
extern "C" Q_DECL_EXPORT
int ritual_get_15QQuickStyleItem20m_transitionDuration(
    QQuickStyleItem *self) {
  return self->m_transitionDuration;
}
#endif  // !(defined(Q_OS_MACOS))

#if !(defined(Q_OS_MACOS))
//  writes the data member int QQuickStyleItem::m_transitionDuration
extern "C" Q_DECL_EXPORT
void ritual_set_15QQuickStyleItem20m_transitionDuration(
    QQuickStyleItem *self,
    int value) {
  self->m_transitionDuration = value;
}
#endif  // !(defined(Q_OS_MACOS))

//  a Python function taken by a CuteQQuickStyleItem, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickStyleItem(
    QQuickStyleItem *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickStyleItem *>(self)->take(key, call);
}

//  the method list moc wrote for QQuickStyleItem, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQuickStyleItem() {
  return &QQuickStyleItem::staticMetaObject;
}

//  QFont QQuickStyleItem::styleFont(QQuickItem *control) const
extern "C" Q_DECL_EXPORT
QFont *ritual_own_ZNK15QQuickStyleItem9styleFontEP10QQuickItem(
    const QQuickStyleItem *self,
    QQuickItem *control) {
  return new QFont(self->QQuickStyleItem::styleFont(control));
}

//  QSGNode *QQuickStyleItem::updatePaintNode(QSGNode *oldNode,
//      QQuickItem::UpdatePaintNodeData *updatePaintNodeData)
extern "C" Q_DECL_EXPORT
QSGNode *ritual_own_ZN15QQuickStyleItem15updatePaintNodeEP7QSGNodePN10QQuickItem19UpdatePaintNodeDataE(
    QQuickStyleItem *self,
    QSGNode *oldNode,
    QQuickItem::UpdatePaintNodeData *updatePaintNodeData) {
  return static_cast<OwnQQuickStyleItem *>(self)->OwnQQuickStyleItem::updatePaintNode(
      oldNode,
      updatePaintNodeData);
}

//  void QQuickStyleItem::geometryChange(const QRectF &newGeometry, const
//      QRectF &oldGeometry)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QQuickStyleItem14geometryChangeERK6QRectFS2_(
    QQuickStyleItem *self,
    const QRectF *newGeometry,
    const QRectF *oldGeometry) {
  static_cast<OwnQQuickStyleItem *>(self)->OwnQQuickStyleItem::geometryChange(
      *newGeometry,
      *oldGeometry);
}

//  void QQuickStyleItem::itemChange(ItemChange change, const ItemChangeData
//      &data)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QQuickStyleItem10itemChangeEN10QQuickItem10ItemChangeERKNS0_14ItemChangeDataE(
    QQuickStyleItem *self,
    QQuickItem::ItemChange change,
    const QQuickItem::ItemChangeData *data) {
  static_cast<OwnQQuickStyleItem *>(self)->OwnQQuickStyleItem::itemChange(
      change,
      *data);
}

//  void QQuickStyleItem::connectToControl() const
extern "C" Q_DECL_EXPORT
void ritual_own_ZNK15QQuickStyleItem16connectToControlEv(
    const QQuickStyleItem *self) {
  static_cast<const OwnQQuickStyleItem *>(self)->OwnQQuickStyleItem::connectToControl();
}

#endif  // defined(Q_OS_MACOS) || defined(Q_OS_WIN)
