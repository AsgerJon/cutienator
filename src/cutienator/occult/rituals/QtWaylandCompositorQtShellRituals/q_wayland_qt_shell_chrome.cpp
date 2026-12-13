//  Written by dev_tooling.RitualGenerator from the records of
//  QtWaylandCompositorQtShell/qwaylandqtshellchrome.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtQuick/qtquickglobal.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
//  Qt's 'QtWaylandCompositorQtShell/QtWaylandCompositorQtShell', which no Qt installs: Qt builds QtWaylandCompositorQtShell as a QML
//  plugin alone. The text of the header folder made from
//  Qt's source, as Qt's file has it:

// Copyright (C) 2022 The Qt Company Ltd.
// SPDX-License-Identifier: LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR GPL-3.0-only

#ifndef QTWAYLANDCOMPOSITORQTSHELLEXPORTS_H
#define QTWAYLANDCOMPOSITORQTSHELLEXPORTS_H

#include <QtCore/qcompilerdetection.h>
#include <QtCore/qtconfigmacros.h> // Q_WAYLANDCOMPOSITORQTSHELL_EXPORT
#include <QtCore/qtdeprecationmarkers.h> // QT_IF_DEPRECATED_SINCE

#if defined(QT_SHARED) || !defined(QT_STATIC)
#  if defined(QT_BUILD_WAYLANDCOMPOSITORQTSHELL_LIB)
#    define Q_WAYLANDCOMPOSITORQTSHELL_EXPORT Q_DECL_EXPORT
#  else
#    define Q_WAYLANDCOMPOSITORQTSHELL_EXPORT Q_DECL_IMPORT
#  endif
#else
#  define Q_WAYLANDCOMPOSITORQTSHELL_EXPORT
#endif

#if !defined(QT_BUILD_WAYLANDCOMPOSITORQTSHELL_LIB) && !defined(QT_STATIC)
/* outside library -> inline decl + defi */
/* static builds treat everything as part of the library, so they never inline */
#  define QT_WAYLANDCOMPOSITORQTSHELL_INLINE_SINCE(major, minor) inline
#  define QT_WAYLANDCOMPOSITORQTSHELL_CONSTEXPR_INLINE_SINCE(major, minor) constexpr
#  define QT_WAYLANDCOMPOSITORQTSHELL_INLINE_IMPL_SINCE(major, minor) 1
#elif defined(QT_WAYLANDCOMPOSITORQTSHELL_BUILD_REMOVED_API)
/* inside library, inside removed_api.cpp:
 * keep deprecated API -> non-inline decl;
 * remove deprecated API -> inline decl;
 * definition is always available */
#  define QT_WAYLANDCOMPOSITORQTSHELL_INLINE_SINCE(major, minor) \
    QT_IF_DEPRECATED_SINCE(major, minor, inline, /* not inline */)
#  define QT_WAYLANDCOMPOSITORQTSHELL_CONSTEXPR_INLINE_SINCE(major, minor) \
    QT_IF_DEPRECATED_SINCE(major, minor, constexpr, /* not inline */)
#  define QT_WAYLANDCOMPOSITORQTSHELL_INLINE_IMPL_SINCE(major, minor) 1
#else
/* inside library, outside removed_api.cpp, and outside library, using static builds
 * keep deprecated API -> non-inline decl, no defi;
 * remove deprecated API -> inline decl, defi */
#  define QT_WAYLANDCOMPOSITORQTSHELL_INLINE_SINCE(major, minor) \
    QT_IF_DEPRECATED_SINCE(major, minor, inline, /* not inline */)
#  define QT_WAYLANDCOMPOSITORQTSHELL_CONSTEXPR_INLINE_SINCE(major, minor) \
    QT_IF_DEPRECATED_SINCE(major, minor, constexpr, /* not inline */)
#  define QT_WAYLANDCOMPOSITORQTSHELL_INLINE_IMPL_SINCE(major, minor) \
    QT_IF_DEPRECATED_SINCE(major, minor, 1, 0)
#endif

#ifdef QT_WAYLANDCOMPOSITORQTSHELL_BUILD_REMOVED_API
#  define QT_WAYLANDCOMPOSITORQTSHELL_REMOVED_SINCE(major, minor) QT_DEPRECATED_SINCE(major, minor)
#else
#  define QT_WAYLANDCOMPOSITORQTSHELL_REMOVED_SINCE(major, minor) 0
#endif

#endif // QTWAYLANDCOMPOSITORQTSHELLEXPORTS_H
//  The end of Qt's 'QtWaylandCompositorQtShell/QtWaylandCompositorQtShell'.
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
//  Qt's 'QtWaylandCompositorQtShell/qwaylandqtshellchrome.h', which no Qt installs: Qt builds QtWaylandCompositorQtShell as a QML
//  plugin alone. The text of the header folder made from
//  Qt's source, as Qt's file has it:
// Copyright (C) 2021 The Qt Company Ltd.
// SPDX-License-Identifier: LicenseRef-Qt-Commercial OR GPL-3.0-only
// Qt-Security score:significant reason:default

#ifndef QWAYLANDQTSHELLCHROME_H
#define QWAYLANDQTSHELLCHROME_H

#include <QtQuick/qquickitem.h>
#include <QtWaylandCompositor/qwaylandquickshellsurfaceitem.h>

QT_BEGIN_NAMESPACE

class QWaylandQtShellChromePrivate;
class Q_WAYLANDCOMPOSITOR_EXPORT QWaylandQtShellChrome : public QQuickItem
{
    Q_OBJECT
    QML_NAMED_ELEMENT(QtShellChrome)
    QML_ADDED_IN_VERSION(1, 0)
    Q_DECLARE_PRIVATE(QWaylandQtShellChrome)
    Q_PROPERTY(bool hasDecorations READ hasDecorations NOTIFY windowMetaInfoChanged)
    Q_PROPERTY(uint windowState READ currentWindowState NOTIFY currentWindowStateChanged)
    Q_PROPERTY(uint windowFlags READ currentWindowFlags NOTIFY currentWindowFlagsChanged)
    Q_PROPERTY(QWaylandQuickShellSurfaceItem *shellSurfaceItem READ shellSurfaceItem WRITE setShellSurfaceItem NOTIFY shellSurfaceItemChanged)
    Q_PROPERTY(QRect maximizedRect READ maximizedRect WRITE setMaximizedRect NOTIFY maximizedRectChanged)

    Q_PROPERTY(int frameMarginLeft READ frameMarginLeft WRITE setFrameMarginLeft NOTIFY frameMarginChanged)
    Q_PROPERTY(int frameMarginRight READ frameMarginRight WRITE setFrameMarginRight NOTIFY frameMarginChanged)
    Q_PROPERTY(int frameMarginTop READ frameMarginTop WRITE setFrameMarginTop NOTIFY frameMarginChanged)
    Q_PROPERTY(int frameMarginBottom READ frameMarginBottom WRITE setFrameMarginBottom NOTIFY frameMarginChanged)

    Q_PROPERTY(QQuickItem *titleBar READ titleBar WRITE setTitleBar NOTIFY titleBarChanged);
    Q_PROPERTY(QQuickItem *leftResizeHandle READ leftResizeHandle WRITE setLeftResizeHandle NOTIFY leftResizeHandleChanged);
    Q_PROPERTY(QQuickItem *rightResizeHandle READ rightResizeHandle WRITE setRightResizeHandle NOTIFY rightResizeHandleChanged);
    Q_PROPERTY(QQuickItem *topResizeHandle READ topResizeHandle WRITE setTopResizeHandle NOTIFY topResizeHandleChanged);
    Q_PROPERTY(QQuickItem *bottomResizeHandle READ bottomResizeHandle WRITE setBottomResizeHandle NOTIFY bottomResizeHandleChanged);
    Q_PROPERTY(QQuickItem *topLeftResizeHandle READ topLeftResizeHandle WRITE setTopLeftResizeHandle NOTIFY topLeftResizeHandleChanged);
    Q_PROPERTY(QQuickItem *topRightResizeHandle READ topRightResizeHandle WRITE setTopRightResizeHandle NOTIFY topRightResizeHandleChanged);
    Q_PROPERTY(QQuickItem *bottomLeftResizeHandle READ bottomLeftResizeHandle WRITE setBottomLeftResizeHandle NOTIFY bottomLeftResizeHandleChanged);
    Q_PROPERTY(QQuickItem *bottomRightResizeHandle READ bottomRightResizeHandle WRITE setBottomRightResizeHandle NOTIFY bottomRightResizeHandleChanged);
public:
    QWaylandQtShellChrome(QQuickItem *parent = nullptr);
    ~QWaylandQtShellChrome() override;

    bool hasTitleBar() const;
    bool hasDecorations() const;
    uint currentWindowState() const;
    uint currentWindowFlags() const;

    void setMaximizedRect(const QRect &rect);
    QRect maximizedRect() const;

    void setShellSurfaceItem(QWaylandQuickShellSurfaceItem *shellSurfaceItem);
    QWaylandQuickShellSurfaceItem *shellSurfaceItem() const;

    void setTitleBar(QQuickItem *item);
    QQuickItem *titleBar() const;

    void setLeftResizeHandle(QQuickItem *item);
    QQuickItem *leftResizeHandle() const;

    void setRightResizeHandle(QQuickItem *item);
    QQuickItem *rightResizeHandle() const;

    void setTopResizeHandle(QQuickItem *item);
    QQuickItem *topResizeHandle() const;

    void setBottomResizeHandle(QQuickItem *item);
    QQuickItem *bottomResizeHandle() const;

    void setTopLeftResizeHandle(QQuickItem *item);
    QQuickItem *topLeftResizeHandle() const;

    void setBottomLeftResizeHandle(QQuickItem *item);
    QQuickItem *bottomLeftResizeHandle() const;

    void setTopRightResizeHandle(QQuickItem *item);
    QQuickItem *topRightResizeHandle() const;

    void setBottomRightResizeHandle(QQuickItem *item);
    QQuickItem *bottomRightResizeHandle() const;

    int frameMarginLeft() const;
    void setFrameMarginLeft(int left);

    int frameMarginRight() const;
    void setFrameMarginRight(int right);

    int frameMarginTop() const;
    void setFrameMarginTop(int top);

    int frameMarginBottom() const;
    void setFrameMarginBottom(int bottom);

Q_SIGNALS:
    void currentWindowStateChanged();
    void currentWindowFlagsChanged();
    void windowMetaInfoChanged();
    void shellSurfaceItemChanged();
    void maximizedRectChanged();

    void titleBarChanged();
    void leftResizeHandleChanged();
    void rightResizeHandleChanged();
    void topResizeHandleChanged();
    void bottomResizeHandleChanged();
    void topLeftResizeHandleChanged();
    void bottomLeftResizeHandleChanged();
    void topRightResizeHandleChanged();
    void bottomRightResizeHandleChanged();

    void activated();
    void deactivated();

    void clientDestroyed();
    void frameMarginChanged();

public Q_SLOTS:
    void raise();
    void lower();
    void toggleMaximized();
    void toggleMinimized();
    void toggleFullScreen();
    void activate();
    void deactivate();

private Q_SLOTS:
    void activateOnGrab(QPointingDevice::GrabTransition transition);
    void updateSurface();
    void updateShellSurface();
    void updateWindowFlags();
    void updateWindowState();
    void updateGeometry();
    void updateDecorations();
    void updateActiveState();
    void updateAutomaticPosition();
    void stopGrab();
    void leftResize();
    void rightResize();
    void topResize();
    void bottomResize();
    void topLeftResize();
    void topRightResize();
    void bottomLeftResize();
    void bottomRightResize();
    void titleBarMove();

protected:
    QWaylandQtShellChrome(QWaylandQtShellChromePrivate &dd, QQuickItem *parent);

private:
    void setWindowState(uint nextState);
    void init();
    QRect maxContentRect() const;
};

QT_END_NAMESPACE

#endif // QWAYLANDQTSHELLSURFACEITEM_H
//  The end of Qt's 'QtWaylandCompositorQtShell/qwaylandqtshellchrome.h'.
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qrect.h>
#include <QtCore/qpoint.h>
#include <QtCore/qvariant.h>
#include <QtQuick/QtQuick>
#include <QtQuick/qquickitem.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QWaylandQtShellChrome that Python can take functions over in. Every QWaylandQtShellChrome
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef const QRectF * (*CuteQWaylandQtShellChromeCall0)(const void *, int *);
typedef const QRectF * (*CuteQWaylandQtShellChromeCall1)(const void *, int *);
typedef bool (*CuteQWaylandQtShellChromeCall2)(const void *, const QPointF *, int *);
#if QT_CONFIG(im)
typedef const QVariant * (*CuteQWaylandQtShellChromeCall3)(const void *, int, int *);
#endif  // QT_CONFIG(im)
typedef bool (*CuteQWaylandQtShellChromeCall4)(const void *, int *);
typedef void * (*CuteQWaylandQtShellChromeCall5)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQWaylandQtShellChromeCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandQtShellChromeCall7)(const void *, int, const QQuickItem::ItemChangeData *, int *);
typedef void (*CuteQWaylandQtShellChromeCall8)(const void *, const QRectF *, const QRectF *, int *);
typedef void (*CuteQWaylandQtShellChromeCall9)(const void *, int *);
typedef void (*CuteQWaylandQtShellChromeCall10)(const void *, int *);
typedef void (*CuteQWaylandQtShellChromeCall11)(const void *, QKeyEvent *, int *);
typedef void (*CuteQWaylandQtShellChromeCall12)(const void *, QKeyEvent *, int *);
#if QT_CONFIG(im)
typedef void (*CuteQWaylandQtShellChromeCall13)(const void *, QInputMethodEvent *, int *);
#endif  // QT_CONFIG(im)
typedef void (*CuteQWaylandQtShellChromeCall14)(const void *, QFocusEvent *, int *);
typedef void (*CuteQWaylandQtShellChromeCall15)(const void *, QFocusEvent *, int *);
typedef void (*CuteQWaylandQtShellChromeCall16)(const void *, QMouseEvent *, int *);
typedef void (*CuteQWaylandQtShellChromeCall17)(const void *, QMouseEvent *, int *);
typedef void (*CuteQWaylandQtShellChromeCall18)(const void *, QMouseEvent *, int *);
typedef void (*CuteQWaylandQtShellChromeCall19)(const void *, QMouseEvent *, int *);
typedef void (*CuteQWaylandQtShellChromeCall20)(const void *, int *);
typedef void (*CuteQWaylandQtShellChromeCall21)(const void *, int *);
#if QT_CONFIG(wheelevent)
typedef void (*CuteQWaylandQtShellChromeCall22)(const void *, QWheelEvent *, int *);
#endif  // QT_CONFIG(wheelevent)
typedef void (*CuteQWaylandQtShellChromeCall23)(const void *, QTouchEvent *, int *);
typedef void (*CuteQWaylandQtShellChromeCall24)(const void *, QHoverEvent *, int *);
typedef void (*CuteQWaylandQtShellChromeCall25)(const void *, QHoverEvent *, int *);
typedef void (*CuteQWaylandQtShellChromeCall26)(const void *, QHoverEvent *, int *);
#if QT_CONFIG(quick_draganddrop)
typedef void (*CuteQWaylandQtShellChromeCall27)(const void *, QDragEnterEvent *, int *);
#endif  // QT_CONFIG(quick_draganddrop)
#if QT_CONFIG(quick_draganddrop)
typedef void (*CuteQWaylandQtShellChromeCall28)(const void *, QDragMoveEvent *, int *);
#endif  // QT_CONFIG(quick_draganddrop)
#if QT_CONFIG(quick_draganddrop)
typedef void (*CuteQWaylandQtShellChromeCall29)(const void *, QDragLeaveEvent *, int *);
#endif  // QT_CONFIG(quick_draganddrop)
#if QT_CONFIG(quick_draganddrop)
typedef void (*CuteQWaylandQtShellChromeCall30)(const void *, QDropEvent *, int *);
#endif  // QT_CONFIG(quick_draganddrop)
typedef bool (*CuteQWaylandQtShellChromeCall31)(const void *, QQuickItem *, QEvent *, int *);
typedef void * (*CuteQWaylandQtShellChromeCall32)(const void *, QSGNode *, QQuickItem::UpdatePaintNodeData *, int *);
typedef void (*CuteQWaylandQtShellChromeCall33)(const void *, int *);
typedef void (*CuteQWaylandQtShellChromeCall34)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQWaylandQtShellChromeCall35)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandQtShellChromeCall36)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandQtShellChromeCall37)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandQtShellChromeCall38)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandQtShellChromeCall39)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandQtShellChromeCall40)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQWaylandQtShellChrome : public QWaylandQtShellChrome {
public:
  using QWaylandQtShellChrome::QWaylandQtShellChrome;
  void *taken[41] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK10QQuickItem12boundingRectEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK10QQuickItem8clipRectEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK10QQuickItem8containsERK7QPointF")) {
      taken[2] = call;
      return true;
    }
#if QT_CONFIG(im)
    if (!std::strcmp(key, "_ZNK10QQuickItem16inputMethodQueryEN2Qt16InputMethodQueryE")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(im)
    if (!std::strcmp(key, "_ZNK10QQuickItem17isTextureProviderEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK10QQuickItem15textureProviderEv")) {
      taken[5] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN10QQuickItem10itemChangeENS_10ItemChangeERKNS_14ItemChangeDataE")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem14geometryChangeERK6QRectFS2_")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQmlParserStatus10classBeginEv")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQmlParserStatus17componentCompleteEv")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem13keyPressEventEP9QKeyEvent")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem15keyReleaseEventEP9QKeyEvent")) {
      taken[12] = call;
      return true;
    }
#if QT_CONFIG(im)
    if (!std::strcmp(key, "_ZN10QQuickItem16inputMethodEventEP17QInputMethodEvent")) {
      taken[13] = call;
      return true;
    }
#endif  // QT_CONFIG(im)
    if (!std::strcmp(key, "_ZN10QQuickItem12focusInEventEP11QFocusEvent")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem13focusOutEventEP11QFocusEvent")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem15mousePressEventEP11QMouseEvent")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem14mouseMoveEventEP11QMouseEvent")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem17mouseReleaseEventEP11QMouseEvent")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem21mouseDoubleClickEventEP11QMouseEvent")) {
      taken[19] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem16mouseUngrabEventEv")) {
      taken[20] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem16touchUngrabEventEv")) {
      taken[21] = call;
      return true;
    }
#if QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN10QQuickItem10wheelEventEP11QWheelEvent")) {
      taken[22] = call;
      return true;
    }
#endif  // QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN10QQuickItem10touchEventEP11QTouchEvent")) {
      taken[23] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem15hoverEnterEventEP11QHoverEvent")) {
      taken[24] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem14hoverMoveEventEP11QHoverEvent")) {
      taken[25] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem15hoverLeaveEventEP11QHoverEvent")) {
      taken[26] = call;
      return true;
    }
#if QT_CONFIG(quick_draganddrop)
    if (!std::strcmp(key, "_ZN10QQuickItem14dragEnterEventEP15QDragEnterEvent")) {
      taken[27] = call;
      return true;
    }
#endif  // QT_CONFIG(quick_draganddrop)
#if QT_CONFIG(quick_draganddrop)
    if (!std::strcmp(key, "_ZN10QQuickItem13dragMoveEventEP14QDragMoveEvent")) {
      taken[28] = call;
      return true;
    }
#endif  // QT_CONFIG(quick_draganddrop)
#if QT_CONFIG(quick_draganddrop)
    if (!std::strcmp(key, "_ZN10QQuickItem14dragLeaveEventEP15QDragLeaveEvent")) {
      taken[29] = call;
      return true;
    }
#endif  // QT_CONFIG(quick_draganddrop)
#if QT_CONFIG(quick_draganddrop)
    if (!std::strcmp(key, "_ZN10QQuickItem9dropEventEP10QDropEvent")) {
      taken[30] = call;
      return true;
    }
#endif  // QT_CONFIG(quick_draganddrop)
    if (!std::strcmp(key, "_ZN10QQuickItem21childMouseEventFilterEPS_P6QEvent")) {
      taken[31] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem15updatePaintNodeEP7QSGNodePNS_19UpdatePaintNodeDataE")) {
      taken[32] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem16releaseResourcesEv")) {
      taken[33] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem12updatePolishEv")) {
      taken[34] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[35] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[36] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[37] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[38] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[39] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[40] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  QRectF QQuickItem::boundingRect() const
  QRectF boundingRect() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQWaylandQtShellChromeCall0 cuteCall = reinterpret_cast<CuteQWaylandQtShellChromeCall0>(taken[0]);
      const QRectF * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QQuickItem::boundingRect();
  }

  //  QRectF QQuickItem::clipRect() const
  QRectF clipRect() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQWaylandQtShellChromeCall1 cuteCall = reinterpret_cast<CuteQWaylandQtShellChromeCall1>(taken[1]);
      const QRectF * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QQuickItem::clipRect();
  }

  //  bool QQuickItem::contains(const QPointF &point) const
  bool contains(const QPointF &point) const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQWaylandQtShellChromeCall2 cuteCall = reinterpret_cast<CuteQWaylandQtShellChromeCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, &point, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQuickItem::contains(point);
  }

#if QT_CONFIG(im)
  //  QVariant QQuickItem::inputMethodQuery(Qt::InputMethodQuery query)
  //      const
  QVariant inputMethodQuery(Qt::InputMethodQuery query) const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQWaylandQtShellChromeCall3 cuteCall = reinterpret_cast<CuteQWaylandQtShellChromeCall3>(taken[3]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(query), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QQuickItem::inputMethodQuery(query);
  }
#endif  // QT_CONFIG(im)

  //  bool QQuickItem::isTextureProvider() const
  bool isTextureProvider() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQWaylandQtShellChromeCall4 cuteCall = reinterpret_cast<CuteQWaylandQtShellChromeCall4>(taken[4]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQuickItem::isTextureProvider();
  }

  //  QSGTextureProvider *QQuickItem::textureProvider() const
  QSGTextureProvider *textureProvider() const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQWaylandQtShellChromeCall5 cuteCall = reinterpret_cast<CuteQWaylandQtShellChromeCall5>(taken[5]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QSGTextureProvider *>(cuteGiven);
    }
    return QQuickItem::textureProvider();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QQuickItem::event(QEvent *a0)
  bool event(QEvent *a0) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQWaylandQtShellChromeCall6 cuteCall = reinterpret_cast<CuteQWaylandQtShellChromeCall6>(taken[6]);
      bool cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQuickItem::event(a0);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  void QQuickItem::itemChange(ItemChange a0, const ItemChangeData &a1)
  void itemChange(
      QQuickItem::ItemChange a0,
      const QQuickItem::ItemChangeData &a1) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQWaylandQtShellChromeCall7 cuteCall = reinterpret_cast<CuteQWaylandQtShellChromeCall7>(taken[7]);
      cuteCall(this, static_cast<int>(a0), &a1, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::itemChange(a0, a1);
  }

  //  void QQuickItem::geometryChange(const QRectF &newGeometry, const
  //      QRectF &oldGeometry)
  void geometryChange(
      const QRectF &newGeometry,
      const QRectF &oldGeometry) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQWaylandQtShellChromeCall8 cuteCall = reinterpret_cast<CuteQWaylandQtShellChromeCall8>(taken[8]);
      cuteCall(this, &newGeometry, &oldGeometry, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::geometryChange(newGeometry, oldGeometry);
  }

  //  void QQuickItem::classBegin()
  void classBegin() override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQWaylandQtShellChromeCall9 cuteCall = reinterpret_cast<CuteQWaylandQtShellChromeCall9>(taken[9]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::classBegin();
  }

  //  void QQuickItem::componentComplete()
  void componentComplete() override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQWaylandQtShellChromeCall10 cuteCall = reinterpret_cast<CuteQWaylandQtShellChromeCall10>(taken[10]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::componentComplete();
  }

  //  void QQuickItem::keyPressEvent(QKeyEvent *event)
  void keyPressEvent(QKeyEvent *event) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQWaylandQtShellChromeCall11 cuteCall = reinterpret_cast<CuteQWaylandQtShellChromeCall11>(taken[11]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::keyPressEvent(event);
  }

  //  void QQuickItem::keyReleaseEvent(QKeyEvent *event)
  void keyReleaseEvent(QKeyEvent *event) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQWaylandQtShellChromeCall12 cuteCall = reinterpret_cast<CuteQWaylandQtShellChromeCall12>(taken[12]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::keyReleaseEvent(event);
  }

#if QT_CONFIG(im)
  //  void QQuickItem::inputMethodEvent(QInputMethodEvent *a0)
  void inputMethodEvent(QInputMethodEvent *a0) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQWaylandQtShellChromeCall13 cuteCall = reinterpret_cast<CuteQWaylandQtShellChromeCall13>(taken[13]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::inputMethodEvent(a0);
  }
#endif  // QT_CONFIG(im)

  //  void QQuickItem::focusInEvent(QFocusEvent *a0)
  void focusInEvent(QFocusEvent *a0) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQWaylandQtShellChromeCall14 cuteCall = reinterpret_cast<CuteQWaylandQtShellChromeCall14>(taken[14]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::focusInEvent(a0);
  }

  //  void QQuickItem::focusOutEvent(QFocusEvent *a0)
  void focusOutEvent(QFocusEvent *a0) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQWaylandQtShellChromeCall15 cuteCall = reinterpret_cast<CuteQWaylandQtShellChromeCall15>(taken[15]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::focusOutEvent(a0);
  }

  //  void QQuickItem::mousePressEvent(QMouseEvent *event)
  void mousePressEvent(QMouseEvent *event) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQWaylandQtShellChromeCall16 cuteCall = reinterpret_cast<CuteQWaylandQtShellChromeCall16>(taken[16]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::mousePressEvent(event);
  }

  //  void QQuickItem::mouseMoveEvent(QMouseEvent *event)
  void mouseMoveEvent(QMouseEvent *event) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQWaylandQtShellChromeCall17 cuteCall = reinterpret_cast<CuteQWaylandQtShellChromeCall17>(taken[17]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::mouseMoveEvent(event);
  }

  //  void QQuickItem::mouseReleaseEvent(QMouseEvent *event)
  void mouseReleaseEvent(QMouseEvent *event) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQWaylandQtShellChromeCall18 cuteCall = reinterpret_cast<CuteQWaylandQtShellChromeCall18>(taken[18]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::mouseReleaseEvent(event);
  }

  //  void QQuickItem::mouseDoubleClickEvent(QMouseEvent *event)
  void mouseDoubleClickEvent(QMouseEvent *event) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQWaylandQtShellChromeCall19 cuteCall = reinterpret_cast<CuteQWaylandQtShellChromeCall19>(taken[19]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::mouseDoubleClickEvent(event);
  }

  //  void QQuickItem::mouseUngrabEvent()
  void mouseUngrabEvent() override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQWaylandQtShellChromeCall20 cuteCall = reinterpret_cast<CuteQWaylandQtShellChromeCall20>(taken[20]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::mouseUngrabEvent();
  }

  //  void QQuickItem::touchUngrabEvent()
  void touchUngrabEvent() override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQWaylandQtShellChromeCall21 cuteCall = reinterpret_cast<CuteQWaylandQtShellChromeCall21>(taken[21]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::touchUngrabEvent();
  }

#if QT_CONFIG(wheelevent)
  //  void QQuickItem::wheelEvent(QWheelEvent *event)
  void wheelEvent(QWheelEvent *event) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQWaylandQtShellChromeCall22 cuteCall = reinterpret_cast<CuteQWaylandQtShellChromeCall22>(taken[22]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::wheelEvent(event);
  }
#endif  // QT_CONFIG(wheelevent)

  //  void QQuickItem::touchEvent(QTouchEvent *event)
  void touchEvent(QTouchEvent *event) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQWaylandQtShellChromeCall23 cuteCall = reinterpret_cast<CuteQWaylandQtShellChromeCall23>(taken[23]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::touchEvent(event);
  }

  //  void QQuickItem::hoverEnterEvent(QHoverEvent *event)
  void hoverEnterEvent(QHoverEvent *event) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQWaylandQtShellChromeCall24 cuteCall = reinterpret_cast<CuteQWaylandQtShellChromeCall24>(taken[24]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::hoverEnterEvent(event);
  }

  //  void QQuickItem::hoverMoveEvent(QHoverEvent *event)
  void hoverMoveEvent(QHoverEvent *event) override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQWaylandQtShellChromeCall25 cuteCall = reinterpret_cast<CuteQWaylandQtShellChromeCall25>(taken[25]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::hoverMoveEvent(event);
  }

  //  void QQuickItem::hoverLeaveEvent(QHoverEvent *event)
  void hoverLeaveEvent(QHoverEvent *event) override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQWaylandQtShellChromeCall26 cuteCall = reinterpret_cast<CuteQWaylandQtShellChromeCall26>(taken[26]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::hoverLeaveEvent(event);
  }

#if QT_CONFIG(quick_draganddrop)
  //  void QQuickItem::dragEnterEvent(QDragEnterEvent *a0)
  void dragEnterEvent(QDragEnterEvent *a0) override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQWaylandQtShellChromeCall27 cuteCall = reinterpret_cast<CuteQWaylandQtShellChromeCall27>(taken[27]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::dragEnterEvent(a0);
  }
#endif  // QT_CONFIG(quick_draganddrop)

#if QT_CONFIG(quick_draganddrop)
  //  void QQuickItem::dragMoveEvent(QDragMoveEvent *a0)
  void dragMoveEvent(QDragMoveEvent *a0) override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQWaylandQtShellChromeCall28 cuteCall = reinterpret_cast<CuteQWaylandQtShellChromeCall28>(taken[28]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::dragMoveEvent(a0);
  }
#endif  // QT_CONFIG(quick_draganddrop)

#if QT_CONFIG(quick_draganddrop)
  //  void QQuickItem::dragLeaveEvent(QDragLeaveEvent *a0)
  void dragLeaveEvent(QDragLeaveEvent *a0) override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQWaylandQtShellChromeCall29 cuteCall = reinterpret_cast<CuteQWaylandQtShellChromeCall29>(taken[29]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::dragLeaveEvent(a0);
  }
#endif  // QT_CONFIG(quick_draganddrop)

#if QT_CONFIG(quick_draganddrop)
  //  void QQuickItem::dropEvent(QDropEvent *a0)
  void dropEvent(QDropEvent *a0) override {
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQWaylandQtShellChromeCall30 cuteCall = reinterpret_cast<CuteQWaylandQtShellChromeCall30>(taken[30]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::dropEvent(a0);
  }
#endif  // QT_CONFIG(quick_draganddrop)

  //  bool QQuickItem::childMouseEventFilter(QQuickItem *a0, QEvent *a1)
  bool childMouseEventFilter(QQuickItem *a0, QEvent *a1) override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQWaylandQtShellChromeCall31 cuteCall = reinterpret_cast<CuteQWaylandQtShellChromeCall31>(taken[31]);
      bool cuteGiven = cuteCall(this, a0, a1, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQuickItem::childMouseEventFilter(a0, a1);
  }

  //  QSGNode *QQuickItem::updatePaintNode(QSGNode *a0, UpdatePaintNodeData
  //      *a1)
  QSGNode *updatePaintNode(
      QSGNode *a0,
      QQuickItem::UpdatePaintNodeData *a1) override {
    if (taken[32]) {
      int cuteHandled = 0;
      CuteQWaylandQtShellChromeCall32 cuteCall = reinterpret_cast<CuteQWaylandQtShellChromeCall32>(taken[32]);
      void * cuteGiven = cuteCall(this, a0, a1, &cuteHandled);
      if (cuteHandled) return static_cast<QSGNode *>(cuteGiven);
    }
    return QQuickItem::updatePaintNode(a0, a1);
  }

  //  void QQuickItem::releaseResources()
  void releaseResources() override {
    if (taken[33]) {
      int cuteHandled = 0;
      CuteQWaylandQtShellChromeCall33 cuteCall = reinterpret_cast<CuteQWaylandQtShellChromeCall33>(taken[33]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::releaseResources();
  }

  //  void QQuickItem::updatePolish()
  void updatePolish() override {
    if (taken[34]) {
      int cuteHandled = 0;
      CuteQWaylandQtShellChromeCall34 cuteCall = reinterpret_cast<CuteQWaylandQtShellChromeCall34>(taken[34]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::updatePolish();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[35]) {
      int cuteHandled = 0;
      CuteQWaylandQtShellChromeCall35 cuteCall = reinterpret_cast<CuteQWaylandQtShellChromeCall35>(taken[35]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[36]) {
      int cuteHandled = 0;
      CuteQWaylandQtShellChromeCall36 cuteCall = reinterpret_cast<CuteQWaylandQtShellChromeCall36>(taken[36]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[37]) {
      int cuteHandled = 0;
      CuteQWaylandQtShellChromeCall37 cuteCall = reinterpret_cast<CuteQWaylandQtShellChromeCall37>(taken[37]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[38]) {
      int cuteHandled = 0;
      CuteQWaylandQtShellChromeCall38 cuteCall = reinterpret_cast<CuteQWaylandQtShellChromeCall38>(taken[38]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[39]) {
      int cuteHandled = 0;
      CuteQWaylandQtShellChromeCall39 cuteCall = reinterpret_cast<CuteQWaylandQtShellChromeCall39>(taken[39]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[40]) {
      int cuteHandled = 0;
      CuteQWaylandQtShellChromeCall40 cuteCall = reinterpret_cast<CuteQWaylandQtShellChromeCall40>(taken[40]);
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
    return cuteClassMeta ? cuteClassMeta : QWaylandQtShellChrome::metaObject();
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
    return QWaylandQtShellChrome::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QWaylandQtShellChrome::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK21QWaylandQtShellChrome10metaObjectEv(
    const QWaylandQtShellChrome *self) {
  return self->metaObject();
}

//  void *QWaylandQtShellChrome::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN21QWaylandQtShellChrome11qt_metacastEPKc(
    QWaylandQtShellChrome *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QWaylandQtShellChrome::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN21QWaylandQtShellChrome11qt_metacallEN11QMetaObject4CallEiPPv(
    QWaylandQtShellChrome *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QWaylandQtShellChrome::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN21QWaylandQtShellChrome2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QWaylandQtShellChrome::tr(s, c, n));
}

//  QWaylandQtShellChrome::QWaylandQtShellChrome(QQuickItem *parent)
extern "C" Q_DECL_EXPORT
QWaylandQtShellChrome *ritual_ZN21QWaylandQtShellChromeC1EP10QQuickItem(
    QQuickItem *parent) {
  return new CuteQWaylandQtShellChrome(parent);
}

//  QWaylandQtShellChrome::~QWaylandQtShellChrome()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QWaylandQtShellChromeD1Ev(QWaylandQtShellChrome *self) {
  delete self;
}

//  bool QWaylandQtShellChrome::hasTitleBar() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QWaylandQtShellChrome11hasTitleBarEv(
    const QWaylandQtShellChrome *self) {
  return self->hasTitleBar();
}

//  bool QWaylandQtShellChrome::hasDecorations() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QWaylandQtShellChrome14hasDecorationsEv(
    const QWaylandQtShellChrome *self) {
  return self->hasDecorations();
}

//  uint QWaylandQtShellChrome::currentWindowState() const
extern "C" Q_DECL_EXPORT
uint ritual_ZNK21QWaylandQtShellChrome18currentWindowStateEv(
    const QWaylandQtShellChrome *self) {
  return self->currentWindowState();
}

//  uint QWaylandQtShellChrome::currentWindowFlags() const
extern "C" Q_DECL_EXPORT
uint ritual_ZNK21QWaylandQtShellChrome18currentWindowFlagsEv(
    const QWaylandQtShellChrome *self) {
  return self->currentWindowFlags();
}

//  void QWaylandQtShellChrome::setMaximizedRect(const QRect &rect)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QWaylandQtShellChrome16setMaximizedRectERK5QRect(
    QWaylandQtShellChrome *self,
    const QRect *rect) {
  self->setMaximizedRect(*rect);
}

//  QRect QWaylandQtShellChrome::maximizedRect() const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK21QWaylandQtShellChrome13maximizedRectEv(
    const QWaylandQtShellChrome *self) {
  return new QRect(self->maximizedRect());
}

//  void
//      QWaylandQtShellChrome::setShellSurfaceItem(QWaylandQuickShellSurfaceI
//      tem *shellSurfaceItem)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QWaylandQtShellChrome19setShellSurfaceItemEP29QWaylandQuickShellSurfaceItem(
    QWaylandQtShellChrome *self,
    QWaylandQuickShellSurfaceItem *shellSurfaceItem) {
  self->setShellSurfaceItem(shellSurfaceItem);
}

//  QWaylandQuickShellSurfaceItem *QWaylandQtShellChrome::shellSurfaceItem()
//      const
extern "C" Q_DECL_EXPORT
QWaylandQuickShellSurfaceItem *ritual_ZNK21QWaylandQtShellChrome16shellSurfaceItemEv(
    const QWaylandQtShellChrome *self) {
  return self->shellSurfaceItem();
}

//  void QWaylandQtShellChrome::setTitleBar(QQuickItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QWaylandQtShellChrome11setTitleBarEP10QQuickItem(
    QWaylandQtShellChrome *self,
    QQuickItem *item) {
  self->setTitleBar(item);
}

//  QQuickItem *QWaylandQtShellChrome::titleBar() const
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_ZNK21QWaylandQtShellChrome8titleBarEv(
    const QWaylandQtShellChrome *self) {
  return self->titleBar();
}

//  void QWaylandQtShellChrome::setLeftResizeHandle(QQuickItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QWaylandQtShellChrome19setLeftResizeHandleEP10QQuickItem(
    QWaylandQtShellChrome *self,
    QQuickItem *item) {
  self->setLeftResizeHandle(item);
}

//  QQuickItem *QWaylandQtShellChrome::leftResizeHandle() const
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_ZNK21QWaylandQtShellChrome16leftResizeHandleEv(
    const QWaylandQtShellChrome *self) {
  return self->leftResizeHandle();
}

//  void QWaylandQtShellChrome::setRightResizeHandle(QQuickItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QWaylandQtShellChrome20setRightResizeHandleEP10QQuickItem(
    QWaylandQtShellChrome *self,
    QQuickItem *item) {
  self->setRightResizeHandle(item);
}

//  QQuickItem *QWaylandQtShellChrome::rightResizeHandle() const
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_ZNK21QWaylandQtShellChrome17rightResizeHandleEv(
    const QWaylandQtShellChrome *self) {
  return self->rightResizeHandle();
}

//  void QWaylandQtShellChrome::setTopResizeHandle(QQuickItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QWaylandQtShellChrome18setTopResizeHandleEP10QQuickItem(
    QWaylandQtShellChrome *self,
    QQuickItem *item) {
  self->setTopResizeHandle(item);
}

//  QQuickItem *QWaylandQtShellChrome::topResizeHandle() const
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_ZNK21QWaylandQtShellChrome15topResizeHandleEv(
    const QWaylandQtShellChrome *self) {
  return self->topResizeHandle();
}

//  void QWaylandQtShellChrome::setBottomResizeHandle(QQuickItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QWaylandQtShellChrome21setBottomResizeHandleEP10QQuickItem(
    QWaylandQtShellChrome *self,
    QQuickItem *item) {
  self->setBottomResizeHandle(item);
}

//  QQuickItem *QWaylandQtShellChrome::bottomResizeHandle() const
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_ZNK21QWaylandQtShellChrome18bottomResizeHandleEv(
    const QWaylandQtShellChrome *self) {
  return self->bottomResizeHandle();
}

//  void QWaylandQtShellChrome::setTopLeftResizeHandle(QQuickItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QWaylandQtShellChrome22setTopLeftResizeHandleEP10QQuickItem(
    QWaylandQtShellChrome *self,
    QQuickItem *item) {
  self->setTopLeftResizeHandle(item);
}

//  QQuickItem *QWaylandQtShellChrome::topLeftResizeHandle() const
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_ZNK21QWaylandQtShellChrome19topLeftResizeHandleEv(
    const QWaylandQtShellChrome *self) {
  return self->topLeftResizeHandle();
}

//  void QWaylandQtShellChrome::setBottomLeftResizeHandle(QQuickItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QWaylandQtShellChrome25setBottomLeftResizeHandleEP10QQuickItem(
    QWaylandQtShellChrome *self,
    QQuickItem *item) {
  self->setBottomLeftResizeHandle(item);
}

//  QQuickItem *QWaylandQtShellChrome::bottomLeftResizeHandle() const
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_ZNK21QWaylandQtShellChrome22bottomLeftResizeHandleEv(
    const QWaylandQtShellChrome *self) {
  return self->bottomLeftResizeHandle();
}

//  void QWaylandQtShellChrome::setTopRightResizeHandle(QQuickItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QWaylandQtShellChrome23setTopRightResizeHandleEP10QQuickItem(
    QWaylandQtShellChrome *self,
    QQuickItem *item) {
  self->setTopRightResizeHandle(item);
}

//  QQuickItem *QWaylandQtShellChrome::topRightResizeHandle() const
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_ZNK21QWaylandQtShellChrome20topRightResizeHandleEv(
    const QWaylandQtShellChrome *self) {
  return self->topRightResizeHandle();
}

//  void QWaylandQtShellChrome::setBottomRightResizeHandle(QQuickItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QWaylandQtShellChrome26setBottomRightResizeHandleEP10QQuickItem(
    QWaylandQtShellChrome *self,
    QQuickItem *item) {
  self->setBottomRightResizeHandle(item);
}

//  QQuickItem *QWaylandQtShellChrome::bottomRightResizeHandle() const
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_ZNK21QWaylandQtShellChrome23bottomRightResizeHandleEv(
    const QWaylandQtShellChrome *self) {
  return self->bottomRightResizeHandle();
}

//  int QWaylandQtShellChrome::frameMarginLeft() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK21QWaylandQtShellChrome15frameMarginLeftEv(
    const QWaylandQtShellChrome *self) {
  return self->frameMarginLeft();
}

//  void QWaylandQtShellChrome::setFrameMarginLeft(int left)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QWaylandQtShellChrome18setFrameMarginLeftEi(
    QWaylandQtShellChrome *self,
    int left) {
  self->setFrameMarginLeft(left);
}

//  int QWaylandQtShellChrome::frameMarginRight() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK21QWaylandQtShellChrome16frameMarginRightEv(
    const QWaylandQtShellChrome *self) {
  return self->frameMarginRight();
}

//  void QWaylandQtShellChrome::setFrameMarginRight(int right)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QWaylandQtShellChrome19setFrameMarginRightEi(
    QWaylandQtShellChrome *self,
    int right) {
  self->setFrameMarginRight(right);
}

//  int QWaylandQtShellChrome::frameMarginTop() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK21QWaylandQtShellChrome14frameMarginTopEv(
    const QWaylandQtShellChrome *self) {
  return self->frameMarginTop();
}

//  void QWaylandQtShellChrome::setFrameMarginTop(int top)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QWaylandQtShellChrome17setFrameMarginTopEi(
    QWaylandQtShellChrome *self,
    int top) {
  self->setFrameMarginTop(top);
}

//  int QWaylandQtShellChrome::frameMarginBottom() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK21QWaylandQtShellChrome17frameMarginBottomEv(
    const QWaylandQtShellChrome *self) {
  return self->frameMarginBottom();
}

//  void QWaylandQtShellChrome::setFrameMarginBottom(int bottom)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QWaylandQtShellChrome20setFrameMarginBottomEi(
    QWaylandQtShellChrome *self,
    int bottom) {
  self->setFrameMarginBottom(bottom);
}

//  void QWaylandQtShellChrome::currentWindowStateChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QWaylandQtShellChrome25currentWindowStateChangedEv(
    QWaylandQtShellChrome *self) {
  self->currentWindowStateChanged();
}

//  void QWaylandQtShellChrome::currentWindowFlagsChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QWaylandQtShellChrome25currentWindowFlagsChangedEv(
    QWaylandQtShellChrome *self) {
  self->currentWindowFlagsChanged();
}

//  void QWaylandQtShellChrome::windowMetaInfoChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QWaylandQtShellChrome21windowMetaInfoChangedEv(
    QWaylandQtShellChrome *self) {
  self->windowMetaInfoChanged();
}

//  void QWaylandQtShellChrome::shellSurfaceItemChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QWaylandQtShellChrome23shellSurfaceItemChangedEv(
    QWaylandQtShellChrome *self) {
  self->shellSurfaceItemChanged();
}

//  void QWaylandQtShellChrome::maximizedRectChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QWaylandQtShellChrome20maximizedRectChangedEv(
    QWaylandQtShellChrome *self) {
  self->maximizedRectChanged();
}

//  void QWaylandQtShellChrome::titleBarChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QWaylandQtShellChrome15titleBarChangedEv(
    QWaylandQtShellChrome *self) {
  self->titleBarChanged();
}

//  void QWaylandQtShellChrome::leftResizeHandleChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QWaylandQtShellChrome23leftResizeHandleChangedEv(
    QWaylandQtShellChrome *self) {
  self->leftResizeHandleChanged();
}

//  void QWaylandQtShellChrome::rightResizeHandleChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QWaylandQtShellChrome24rightResizeHandleChangedEv(
    QWaylandQtShellChrome *self) {
  self->rightResizeHandleChanged();
}

//  void QWaylandQtShellChrome::topResizeHandleChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QWaylandQtShellChrome22topResizeHandleChangedEv(
    QWaylandQtShellChrome *self) {
  self->topResizeHandleChanged();
}

//  void QWaylandQtShellChrome::bottomResizeHandleChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QWaylandQtShellChrome25bottomResizeHandleChangedEv(
    QWaylandQtShellChrome *self) {
  self->bottomResizeHandleChanged();
}

//  void QWaylandQtShellChrome::topLeftResizeHandleChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QWaylandQtShellChrome26topLeftResizeHandleChangedEv(
    QWaylandQtShellChrome *self) {
  self->topLeftResizeHandleChanged();
}

//  void QWaylandQtShellChrome::bottomLeftResizeHandleChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QWaylandQtShellChrome29bottomLeftResizeHandleChangedEv(
    QWaylandQtShellChrome *self) {
  self->bottomLeftResizeHandleChanged();
}

//  void QWaylandQtShellChrome::topRightResizeHandleChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QWaylandQtShellChrome27topRightResizeHandleChangedEv(
    QWaylandQtShellChrome *self) {
  self->topRightResizeHandleChanged();
}

//  void QWaylandQtShellChrome::bottomRightResizeHandleChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QWaylandQtShellChrome30bottomRightResizeHandleChangedEv(
    QWaylandQtShellChrome *self) {
  self->bottomRightResizeHandleChanged();
}

//  void QWaylandQtShellChrome::activated()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QWaylandQtShellChrome9activatedEv(
    QWaylandQtShellChrome *self) {
  self->activated();
}

//  void QWaylandQtShellChrome::deactivated()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QWaylandQtShellChrome11deactivatedEv(
    QWaylandQtShellChrome *self) {
  self->deactivated();
}

//  void QWaylandQtShellChrome::clientDestroyed()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QWaylandQtShellChrome15clientDestroyedEv(
    QWaylandQtShellChrome *self) {
  self->clientDestroyed();
}

//  void QWaylandQtShellChrome::frameMarginChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QWaylandQtShellChrome18frameMarginChangedEv(
    QWaylandQtShellChrome *self) {
  self->frameMarginChanged();
}

//  void QWaylandQtShellChrome::raise()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QWaylandQtShellChrome5raiseEv(QWaylandQtShellChrome *self) {
  self->raise();
}

//  void QWaylandQtShellChrome::lower()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QWaylandQtShellChrome5lowerEv(QWaylandQtShellChrome *self) {
  self->lower();
}

//  void QWaylandQtShellChrome::toggleMaximized()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QWaylandQtShellChrome15toggleMaximizedEv(
    QWaylandQtShellChrome *self) {
  self->toggleMaximized();
}

//  void QWaylandQtShellChrome::toggleMinimized()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QWaylandQtShellChrome15toggleMinimizedEv(
    QWaylandQtShellChrome *self) {
  self->toggleMinimized();
}

//  void QWaylandQtShellChrome::toggleFullScreen()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QWaylandQtShellChrome16toggleFullScreenEv(
    QWaylandQtShellChrome *self) {
  self->toggleFullScreen();
}

//  void QWaylandQtShellChrome::activate()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QWaylandQtShellChrome8activateEv(
    QWaylandQtShellChrome *self) {
  self->activate();
}

//  void QWaylandQtShellChrome::deactivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QWaylandQtShellChrome10deactivateEv(
    QWaylandQtShellChrome *self) {
  self->deactivate();
}

//  a Python function taken by a CuteQWaylandQtShellChrome, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QWaylandQtShellChrome(
    QWaylandQtShellChrome *self,
    const char *key,
    void *call) {
  return static_cast<CuteQWaylandQtShellChrome *>(self)->take(key, call);
}

//  the method list moc wrote for QWaylandQtShellChrome, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QWaylandQtShellChrome() {
  return &QWaylandQtShellChrome::staticMetaObject;
}
