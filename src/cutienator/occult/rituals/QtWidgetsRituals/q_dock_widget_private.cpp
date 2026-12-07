//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qdockwidget_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(dockwidget)
#if QT_CONFIG(dockwidget)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/qdockwidget.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qdockwidget_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qmainwindowlayout_p.h>
#if QT_CONFIG(dockwidget)
#include <QtWidgets/private/qdockarealayout_p.h>
#include <QtWidgets/qdockwidget.h>
#include <QtWidgets/private/qdockwidget_p.h>
#endif
#if QT_CONFIG(toolbar)
#include <QtWidgets/private/qtoolbar_p.h>
#include <QtWidgets/qtoolbar.h>
#include <QtWidgets/private/qtoolbarlayout_p.h>
#endif
#include <QtWidgets/qmainwindow.h>
#if QT_CONFIG(rubberband)
#include <QtWidgets/qrubberband.h>
#endif
#if QT_CONFIG(tabbar)
#include <QtWidgets/private/qtabbar_p.h>
#endif
#include <QtWidgets/qapplication.h>
#if QT_CONFIG(draganddrop)
#include <QtGui/qdrag.h>
#endif
#include <QtCore/qmimedata.h>
#if QT_CONFIG(statusbar)
#include <QtWidgets/qstatusbar.h>
#endif
#include <QtCore/qstring.h>
#include <QtWidgets/qstyle.h>
#include <QtWidgets/qstylepainter.h>
#include <QtCore/qvarlengtharray.h>
#include <QtCore/qstack.h>
#include <QtCore/qmap.h>
#include <QtCore/qpointer.h>
#ifndef QT_NO_DEBUG_STREAM
#  include <QtCore/qdebug.h>
#  include <QtCore/qtextstream.h>
#endif
#include <QtWidgets/private/qmenu_p.h>
#include <QtWidgets/private/qapplication_p.h>
#include <QtWidgets/private/qlayoutengine_p.h>
#include <QtWidgets/private/qwidgetresizehandler_p.h>
#include <QtGui/qpa/qplatformwindow_p.h>
#include <QtCore/QScopedValueRollback>
#include <QtCore/private/qoffsetstringarray_p.h>
#include <optional>
#include <QtWidgets/private/qwidgetresizehandler_p.h>
#include <QtWidgets/qframe.h>
#include <QtWidgets/qapplication.h>
#include <QtWidgets/private/qwidget_p.h>
#include <QtGui/qcursor.h>
#if QT_CONFIG(sizegrip)
#include <QtWidgets/qsizegrip.h>
#endif
#include <QtGui/qevent.h>
#include <QtCore/qdebug.h>
#include <QtWidgets/private/qlayoutengine_p.h>
#include <QtWidgets/qdockwidget.h>
#include <QtWidgets/qaction.h>
#include <QtWidgets/qapplication.h>
#if QT_CONFIG(accessibility)
#include <QtGui/qaccessible.h>
#endif
#include <QtWidgets/qdrawutil.h>
#include <QtGui/qevent.h>
#include <QtGui/qfontmetrics.h>
#include <QtWidgets/qproxystyle.h>
#include <QtGui/qwindow.h>
#include <QtGui/qscreen.h>
#include <QtWidgets/qmainwindow.h>
#include <QtWidgets/qstylepainter.h>
#include <QtWidgets/qtoolbutton.h>
#include <QtCore/qdebug.h>
#include <QtWidgets/private/qwidgetresizehandler_p.h>
#include <QtGui/qpa/qplatformtheme.h>
#include <QtGui/private/qhighdpiscaling_p.h>
#include <QtWidgets/private/qdockwidget_p.h>
#include <QtWidgets/private/qmainwindowlayout_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

using namespace Qt::StringLiterals;

//  from src/widgets/widgets/qdockwidget.cpp, line 39, as local:qdockwidget.cpp:mainwindow_from_dock
static const QMainWindow *mainwindow_from_dock(const QDockWidget *dock)
{
    for (const QWidget *p = dock->parentWidget(); p; p = p->parentWidget()) {
        if (const QMainWindow *window = qobject_cast<const QMainWindow*>(p))
            return window;
    }
    return nullptr;
}

//  from src/widgets/widgets/qdockwidget.cpp, line 54, as local:qdockwidget.cpp:hasFeature
static inline bool hasFeature(const QDockWidgetPrivate *priv, QDockWidget::DockWidgetFeature feature)
{ return (priv->features & feature) == feature; }

//  from src/widgets/widgets/qdockwidget.cpp, line 91, as local:qdockwidget.cpp:QDockWidgetTitleButton
class QDockWidgetTitleButton : public QAbstractButton
{
    Q_OBJECT

public:
    QDockWidgetTitleButton(QDockWidget *dockWidget);

    QSize sizeHint() const override;
    QSize minimumSizeHint() const override
    { return sizeHint(); }

    void enterEvent(QEnterEvent *event) override;
    void leaveEvent(QEvent *event) override;
    void paintEvent(QPaintEvent *event) override;

protected:
    bool event(QEvent *event) override;

private:
    QSize dockButtonIconSize() const;

    mutable int m_iconSize = -1;
};

//  from src/widgets/widgets/qdockwidget.cpp, line 115, as local:qdockwidget.cpp:QDockWidgetTitleButton::QDockWidgetTitleButton
inline QDockWidgetTitleButton::QDockWidgetTitleButton(QDockWidget *dockWidget)
    : QAbstractButton(dockWidget)
{
    setFocusPolicy(Qt::NoFocus);
}

//  from src/widgets/widgets/qdockwidget.cpp, line 121, as local:qdockwidget.cpp:QDockWidgetTitleButton::event
inline bool QDockWidgetTitleButton::event(QEvent *event)
{
    switch (event->type()) {
    case QEvent::StyleChange:
    case QEvent::DevicePixelRatioChange:
        m_iconSize = -1;
        break;
    default:
        break;
    }
    return QAbstractButton::event(event);
}

//  from src/widgets/widgets/qdockwidget.cpp, line 134, as local:qdockwidget.cpp:QDockWidgetTitleButton::dockButtonIconSize
inline QSize QDockWidgetTitleButton::dockButtonIconSize() const
{
    if (m_iconSize < 0) {
        m_iconSize = style()->pixelMetric(QStyle::PM_SmallIconSize, nullptr, this);
        if (style()->styleHint(QStyle::SH_DockWidget_ButtonsHaveFrame, nullptr, this))
            m_iconSize = (m_iconSize * 5) / 8;  // 16 -> 10
    }
    return QSize(m_iconSize, m_iconSize);
}

//  from src/widgets/widgets/qdockwidget.cpp, line 144, as local:qdockwidget.cpp:QDockWidgetTitleButton::sizeHint
inline QSize QDockWidgetTitleButton::sizeHint() const
{
    ensurePolished();

    int size = 2*style()->pixelMetric(QStyle::PM_DockWidgetTitleBarButtonMargin, nullptr, this);
    if (!icon().isNull()) {
        const QSize sz = icon().actualSize(dockButtonIconSize());
        size += qMax(sz.width(), sz.height());
    }

    return QSize(size, size);
}

//  from src/widgets/widgets/qdockwidget.cpp, line 157, as local:qdockwidget.cpp:QDockWidgetTitleButton::enterEvent
inline void QDockWidgetTitleButton::enterEvent(QEnterEvent *event)
{
    if (isEnabled()) update();
    QAbstractButton::enterEvent(event);
}

//  from src/widgets/widgets/qdockwidget.cpp, line 163, as local:qdockwidget.cpp:QDockWidgetTitleButton::leaveEvent
inline void QDockWidgetTitleButton::leaveEvent(QEvent *event)
{
    if (isEnabled()) update();
    QAbstractButton::leaveEvent(event);
}

//  from src/widgets/widgets/qdockwidget.cpp, line 169, as local:qdockwidget.cpp:QDockWidgetTitleButton::paintEvent
inline void QDockWidgetTitleButton::paintEvent(QPaintEvent *)
{
    QStylePainter p(this);

    QStyleOptionToolButton opt;
    opt.initFrom(this);
    opt.state |= QStyle::State_AutoRaise;

    if (style()->styleHint(QStyle::SH_DockWidget_ButtonsHaveFrame, nullptr, this)) {
        if (isEnabled() && underMouse() && !isChecked() && !isDown())
            opt.state |= QStyle::State_Raised;
        if (isChecked())
            opt.state |= QStyle::State_On;
        if (isDown())
            opt.state |= QStyle::State_Sunken;
        p.drawPrimitive(QStyle::PE_PanelButtonTool, opt);
    } else if (isDown() || isChecked()) {
        // no frame, but the icon might have explicit pixmaps for QIcon::On
        opt.state |= QStyle::State_On | QStyle::State_Sunken;
    }

    opt.icon = icon();
    opt.subControls = { };
    opt.activeSubControls = { };
    opt.features = QStyleOptionToolButton::None;
    opt.arrowType = Qt::NoArrow;
    opt.iconSize = dockButtonIconSize();
    p.drawComplexControl(QStyle::CC_ToolButton, opt);
}

//  from src/widgets/widgets/qwidgetresizehandler.cpp, line 22, as local:qwidgetresizehandler.cpp:RANGE
#define RANGE 4

//  from src/widgets/widgets/qmainwindowlayout.cpp, line 3440, as _ZN17QMainWindowLayout17needsPlatformDragEv
#if QT_CONFIG(draganddrop)
inline bool QMainWindowLayout::needsPlatformDrag()
{
    static const bool wayland =
            QGuiApplication::platformName().startsWith("wayland"_L1, Qt::CaseInsensitive);
    return wayland;
}
#endif  // QT_CONFIG(draganddrop)

//  from src/widgets/widgets/qwidgetresizehandler.cpp, line 40, as _ZN20QWidgetResizeHandler10setEnabledEb
inline void QWidgetResizeHandler::setEnabled(bool b)
{
    if (b == enabled)
        return;

    enabled = b;
    if (!enabled)
        setMouseCursor(Nowhere);
}

//  from src/widgets/widgets/qwidgetresizehandler.cpp, line 257, as _ZN20QWidgetResizeHandler14setMouseCursorENS_13MousePositionE
inline void QWidgetResizeHandler::setMouseCursor(MousePosition m)
{
#ifdef QT_NO_CURSOR
    Q_UNUSED(m);
#else
    QObjectList children = widget->children();
    for (int i = 0; i < children.size(); ++i) {
        if (QWidget *w = qobject_cast<QWidget*>(children.at(i))) {
            if (!w->testAttribute(Qt::WA_SetCursor)) {
                w->setCursor(Qt::ArrowCursor);
            }
        }
    }

    switch (m) {
    case TopLeft:
    case BottomRight:
        widget->setCursor(Qt::SizeFDiagCursor);
        break;
    case BottomLeft:
    case TopRight:
        widget->setCursor(Qt::SizeBDiagCursor);
        break;
    case Top:
    case Bottom:
        widget->setCursor(Qt::SizeVerCursor);
        break;
    case Left:
    case Right:
        widget->setCursor(Qt::SizeHorCursor);
        break;
    default:
        widget->setCursor(Qt::ArrowCursor);
        break;
    }
#endif // QT_NO_CURSOR
}

//  from src/widgets/widgets/qdockwidget.cpp, line 667, as _ZN18QDockWidgetPrivate10toggleViewEb
inline void QDockWidgetPrivate::toggleView(bool b)
{
    Q_Q(QDockWidget);
    if (b == q->isHidden()) {
        if (b)
            q->show();
        else
            q->close();
    }
}

//  from src/widgets/widgets/qdockwidget.cpp, line 715, as _ZN18QDockWidgetPrivate14toggleTopLevelEv
inline void QDockWidgetPrivate::toggleTopLevel()
{
    Q_Q(QDockWidget);
    q->setFloating(!q->isFloating());
}

//  from src/widgets/widgets/qdockwidget.cpp, line 875, as _ZN18QDockWidgetPrivate16toDockWidgetAreaEN9QInternal12DockPositionE
inline Qt::DockWidgetArea QDockWidgetPrivate::toDockWidgetArea(QInternal::DockPosition pos)
{
    switch (pos) {
    case QInternal::LeftDock:   return Qt::LeftDockWidgetArea;
    case QInternal::RightDock:  return Qt::RightDockWidgetArea;
    case QInternal::TopDock:    return Qt::TopDockWidgetArea;
    case QInternal::BottomDock: return Qt::BottomDockWidgetArea;
    default: break;
    }
    return Qt::NoDockWidgetArea;
}

//  from src/widgets/widgets/qdockwidget.cpp, line 1139, as _ZN18QDockWidgetPrivate19recalculatePressPosEP12QResizeEvent
inline void QDockWidgetPrivate::recalculatePressPos(QResizeEvent *event)
{
    qreal ratio = event->oldSize().width() / (1.0 * event->size().width());
    state->pressPos.setX(state->pressPos.x() / ratio);
}

//  from src/widgets/widgets/qdockwidget.cpp, line 57, as local:qdockwidget.cpp:hasFeature@57
static inline bool hasFeature(const QDockWidget *dockwidget, QDockWidget::DockWidgetFeature feature)
{ return (dockwidget->features() & feature) == feature; }

//  from src/widgets/widgets/qdockwidget.cpp, line 678, as _ZN18QDockWidgetPrivate13updateButtonsEv
inline void QDockWidgetPrivate::updateButtons()
{
    Q_Q(QDockWidget);
    QDockWidgetLayout *dwLayout = qobject_cast<QDockWidgetLayout*>(layout);

    QStyleOptionDockWidget opt;
    q->initStyleOption(&opt);

    bool customTitleBar = dwLayout->widgetForRole(QDockWidgetLayout::TitleBar) != nullptr;
    bool nativeDeco = dwLayout->nativeWindowDeco();
    bool hideButtons = nativeDeco || customTitleBar;

    bool canClose = hasFeature(this, QDockWidget::DockWidgetClosable);
    bool canFloat = hasFeature(this, QDockWidget::DockWidgetFloatable);

    QAbstractButton *button
        = qobject_cast<QAbstractButton*>(dwLayout->widgetForRole(QDockWidgetLayout::FloatButton));
    button->setIcon(q->style()->standardIcon(QStyle::SP_TitleBarNormalButton, &opt, q));
    button->setVisible(canFloat && !hideButtons);
#if QT_CONFIG(accessibility)
    //: Accessible name for button undocking a dock widget (floating state)
    button->setAccessibleName(QDockWidget::tr("Float"));
    button->setAccessibleDescription(QDockWidget::tr("Undocks and re-attaches the dock widget"));
#endif
    button
        = qobject_cast <QAbstractButton*>(dwLayout->widgetForRole(QDockWidgetLayout::CloseButton));
    button->setIcon(q->style()->standardIcon(QStyle::SP_TitleBarCloseButton, &opt, q));
    button->setVisible(canClose && !hideButtons);
#if QT_CONFIG(accessibility)
    //: Accessible name for button closing a dock widget
    button->setAccessibleName(QDockWidget::tr("Close"));
    button->setAccessibleDescription(QDockWidget::tr("Closes the dock widget"));
#endif

    layout->invalidate();
}

//  from src/widgets/widgets/qdockwidget.cpp, line 947, as _ZN18QDockWidgetPrivate21mouseDoubleClickEventEP11QMouseEvent
inline bool QDockWidgetPrivate::mouseDoubleClickEvent(QMouseEvent *event)
{
    QDockWidgetLayout *dwLayout = qobject_cast<QDockWidgetLayout*>(layout);

    if (!dwLayout->nativeWindowDeco()) {
        QRect titleArea = dwLayout->titleArea();

        if (event->button() == Qt::LeftButton && titleArea.contains(event->position().toPoint()) &&
            hasFeature(this, QDockWidget::DockWidgetFloatable)) {
            toggleTopLevel();
            return true;
        }
    }
    return false;
}
//  -----------------------------------------------------------------------

//  QDockWidget *QDockWidgetPrivate::q_func()
extern "C" Q_DECL_EXPORT
QDockWidget *ritual_ZN18QDockWidgetPrivate6q_funcEv(
    QDockWidgetPrivate *self) {
  return self->q_func();
}

//  const QDockWidget *QDockWidgetPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QDockWidget *ritual_ZNK18QDockWidgetPrivate6q_funcEv(
    const QDockWidgetPrivate *self) {
  return self->q_func();
}

//  void QDockWidgetPrivate::toggleView(bool a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QDockWidgetPrivate10toggleViewEb(
    QDockWidgetPrivate *self,
    bool a0) {
  self->toggleView(a0);
}

//  void QDockWidgetPrivate::toggleTopLevel()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QDockWidgetPrivate14toggleTopLevelEv(
    QDockWidgetPrivate *self) {
  self->toggleTopLevel();
}

//  Qt::DockWidgetArea
//      QDockWidgetPrivate::toDockWidgetArea(QInternal::DockPosition pos)
extern "C" Q_DECL_EXPORT
Qt::DockWidgetArea ritual_ZN18QDockWidgetPrivate16toDockWidgetAreaEN9QInternal12DockPositionE(
    QInternal::DockPosition pos) {
  return QDockWidgetPrivate::toDockWidgetArea(pos);
}

//  void QDockWidgetPrivate::recalculatePressPos(QResizeEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QDockWidgetPrivate19recalculatePressPosEP12QResizeEvent(
    QDockWidgetPrivate *self,
    QResizeEvent *event) {
  self->recalculatePressPos(event);
}

#endif  // QT_CONFIG(dockwidget)
#endif  // QT_CONFIG(dockwidget)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(dockwidget)
#if QT_CONFIG(dockwidget)
#include <QtGui/qfont.h>
#include <QtCore/qrect.h>

//  QDockWidgetPrivate::QDockWidgetPrivate()
extern "C" Q_DECL_EXPORT
QDockWidgetPrivate *ritual_ZN18QDockWidgetPrivateC1Ev() {
  return new QDockWidgetPrivate();
}

#if QT_CONFIG(tabwidget)
//  reads the data member QTabWidget::TabPosition
//      QDockWidgetPrivate::tabPosition
extern "C" Q_DECL_EXPORT
QTabWidget::TabPosition ritual_get_18QDockWidgetPrivate11tabPosition(
    QDockWidgetPrivate *self) {
  return self->tabPosition;
}
#endif  // QT_CONFIG(tabwidget)

#if QT_CONFIG(tabwidget)
//  writes the data member QTabWidget::TabPosition
//      QDockWidgetPrivate::tabPosition
extern "C" Q_DECL_EXPORT
void ritual_set_18QDockWidgetPrivate11tabPosition(
    QDockWidgetPrivate *self,
    QTabWidget::TabPosition value) {
  self->tabPosition = value;
}
#endif  // QT_CONFIG(tabwidget)

//  reads the data member DragState * QDockWidgetPrivate::state
extern "C" Q_DECL_EXPORT
QDockWidgetPrivate::DragState *ritual_get_18QDockWidgetPrivate5state(
    QDockWidgetPrivate *self) {
  return self->state;
}

//  writes the data member DragState * QDockWidgetPrivate::state
extern "C" Q_DECL_EXPORT
void ritual_set_18QDockWidgetPrivate5state(
    QDockWidgetPrivate *self,
    QDockWidgetPrivate::DragState *value) {
  self->state = value;
}

//  reads the data member QDockWidget::DockWidgetFeatures
//      QDockWidgetPrivate::features
extern "C" Q_DECL_EXPORT
int ritual_get_18QDockWidgetPrivate8features(QDockWidgetPrivate *self) {
  return static_cast<int>(self->features.toInt());
}

//  writes the data member QDockWidget::DockWidgetFeatures
//      QDockWidgetPrivate::features
extern "C" Q_DECL_EXPORT
void ritual_set_18QDockWidgetPrivate8features(
    QDockWidgetPrivate *self,
    int value) {
  self->features = QFlags<QDockWidget::DockWidgetFeature>::fromInt(value);
}

//  reads the data member Qt::DockWidgetAreas
//      QDockWidgetPrivate::allowedAreas
extern "C" Q_DECL_EXPORT
int ritual_get_18QDockWidgetPrivate12allowedAreas(QDockWidgetPrivate *self) {
  return static_cast<int>(self->allowedAreas.toInt());
}

//  writes the data member Qt::DockWidgetAreas
//      QDockWidgetPrivate::allowedAreas
extern "C" Q_DECL_EXPORT
void ritual_set_18QDockWidgetPrivate12allowedAreas(
    QDockWidgetPrivate *self,
    int value) {
  self->allowedAreas = QFlags<Qt::DockWidgetArea>::fromInt(value);
}

//  reads the data member QFont QDockWidgetPrivate::font
extern "C" Q_DECL_EXPORT
QFont *ritual_get_18QDockWidgetPrivate4font(QDockWidgetPrivate *self) {
  return &self->font;
}

//  writes the data member QFont QDockWidgetPrivate::font
extern "C" Q_DECL_EXPORT
void ritual_set_18QDockWidgetPrivate4font(
    QDockWidgetPrivate *self,
    const QFont *value) {
  self->font = *value;
}

#if !defined(QT_NO_ACTION)
//  reads the data member QAction * QDockWidgetPrivate::toggleViewAction
extern "C" Q_DECL_EXPORT
QAction *ritual_get_18QDockWidgetPrivate16toggleViewAction(
    QDockWidgetPrivate *self) {
  return self->toggleViewAction;
}
#endif  // !defined(QT_NO_ACTION)

#if !defined(QT_NO_ACTION)
//  writes the data member QAction * QDockWidgetPrivate::toggleViewAction
extern "C" Q_DECL_EXPORT
void ritual_set_18QDockWidgetPrivate16toggleViewAction(
    QDockWidgetPrivate *self,
    QAction *value) {
  self->toggleViewAction = value;
}
#endif  // !defined(QT_NO_ACTION)

//  reads the data member QRect QDockWidgetPrivate::undockedGeometry
extern "C" Q_DECL_EXPORT
QRect *ritual_get_18QDockWidgetPrivate16undockedGeometry(
    QDockWidgetPrivate *self) {
  return &self->undockedGeometry;
}

//  writes the data member QRect QDockWidgetPrivate::undockedGeometry
extern "C" Q_DECL_EXPORT
void ritual_set_18QDockWidgetPrivate16undockedGeometry(
    QDockWidgetPrivate *self,
    const QRect *value) {
  self->undockedGeometry = *value;
}

//  reads the data member QString QDockWidgetPrivate::fixedWindowTitle
extern "C" Q_DECL_EXPORT
QString *ritual_get_18QDockWidgetPrivate16fixedWindowTitle(
    QDockWidgetPrivate *self) {
  return new QString(self->fixedWindowTitle);
}

//  writes the data member QString QDockWidgetPrivate::fixedWindowTitle
extern "C" Q_DECL_EXPORT
void ritual_set_18QDockWidgetPrivate16fixedWindowTitle(
    QDockWidgetPrivate *self,
    const QString *value) {
  self->fixedWindowTitle = *value;
}

//  reads the data member QString QDockWidgetPrivate::dockedWindowTitle
extern "C" Q_DECL_EXPORT
QString *ritual_get_18QDockWidgetPrivate17dockedWindowTitle(
    QDockWidgetPrivate *self) {
  return new QString(self->dockedWindowTitle);
}

//  writes the data member QString QDockWidgetPrivate::dockedWindowTitle
extern "C" Q_DECL_EXPORT
void ritual_set_18QDockWidgetPrivate17dockedWindowTitle(
    QDockWidgetPrivate *self,
    const QString *value) {
  self->dockedWindowTitle = *value;
}

//  reads the data member bool QDockWidgetPrivate::closed
extern "C" Q_DECL_EXPORT
bool ritual_get_18QDockWidgetPrivate6closed(QDockWidgetPrivate *self) {
  return self->closed;
}

//  writes the data member bool QDockWidgetPrivate::closed
extern "C" Q_DECL_EXPORT
void ritual_set_18QDockWidgetPrivate6closed(
    QDockWidgetPrivate *self,
    bool value) {
  self->closed = value;
}

//  reads the data member QWidgetResizeHandler * QDockWidgetPrivate::resizer
extern "C" Q_DECL_EXPORT
QWidgetResizeHandler *ritual_get_18QDockWidgetPrivate7resizer(
    QDockWidgetPrivate *self) {
  return self->resizer;
}

//  writes the data member QWidgetResizeHandler * QDockWidgetPrivate::resizer
extern "C" Q_DECL_EXPORT
void ritual_set_18QDockWidgetPrivate7resizer(
    QDockWidgetPrivate *self,
    QWidgetResizeHandler *value) {
  self->resizer = value;
}

#endif  // QT_CONFIG(dockwidget)
#endif  // QT_CONFIG(dockwidget)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(dockwidget)
#if QT_CONFIG(dockwidget)

//  void QDockWidgetPrivate::updateButtons()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QDockWidgetPrivate13updateButtonsEv(
    QDockWidgetPrivate *self) {
  self->updateButtons();
}

//  bool QDockWidgetPrivate::mouseDoubleClickEvent(QMouseEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QDockWidgetPrivate21mouseDoubleClickEventEP11QMouseEvent(
    QDockWidgetPrivate *self,
    QMouseEvent *event) {
  return self->mouseDoubleClickEvent(event);
}

#endif  // QT_CONFIG(dockwidget)
#endif  // QT_CONFIG(dockwidget)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(dockwidget)
#if QT_CONFIG(dockwidget)

//  the QMetaType of QDockWidgetPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDockWidgetPrivate() {
  return new QMetaType(QMetaType::fromType<QDockWidgetPrivate>());
}

#endif  // QT_CONFIG(dockwidget)
#endif  // QT_CONFIG(dockwidget)
