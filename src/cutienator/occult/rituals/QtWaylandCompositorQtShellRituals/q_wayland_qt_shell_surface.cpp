//  Written by dev_tooling.RitualGenerator from the records of
//  QtWaylandCompositorQtShell/qwaylandqtshell.h, Qt 6.12.0. Changes made
//  here are lost, save what stands on the base class, by hand on 2026-12-26
//  (the ledger's P339), and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <QtWaylandCompositor/qtwaylandcompositorglobal.h>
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
//  Qt's 'QtWaylandCompositorQtShell/qwaylandqtshell.h', which no Qt installs: Qt builds QtWaylandCompositorQtShell as a QML
//  plugin alone. The text of the header folder made from
//  Qt's source, as Qt's file has it:
// Copyright (C) 2021 The Qt Company Ltd.
// SPDX-License-Identifier: LicenseRef-Qt-Commercial OR GPL-3.0-only
// Qt-Security score:significant reason:default

#ifndef QWAYLANDQTSHELL_H
#define QWAYLANDQTSHELL_H

#include <QtWaylandCompositor/QWaylandCompositorExtension>
#include <QtWaylandCompositor/QWaylandSurface>
#include <QtWaylandCompositor/QWaylandResource>
#include <QtCore/QSize>

#include <QtWaylandCompositor/QWaylandShellSurface>
#include <QtWaylandCompositor/qwaylandquickchildren.h>
#include <QtWaylandCompositor/qwaylandquickextension.h>

struct wl_resource;
struct wl_interface;

QT_BEGIN_NAMESPACE

class QWaylandQtShellPrivate;
class QWaylandQtShellSurface;
class QWaylandQtShellChrome;

class Q_WAYLANDCOMPOSITOR_EXPORT QWaylandQtShell : public QWaylandCompositorExtensionTemplate<QWaylandQtShell>
{
    Q_OBJECT
    Q_DECLARE_PRIVATE(QWaylandQtShell)

public:
    QWaylandQtShell();
    QWaylandQtShell(QWaylandCompositor *compositor);

    void initialize() override;

    static const struct wl_interface *interface();
    static QByteArray interfaceName();

    void registerChrome(QWaylandQtShellChrome *chrome);
    void unregisterChrome(QWaylandQtShellChrome *chrome);

private Q_SLOTS:
    void chromeActivated();
    void chromeDeactivated();

Q_SIGNALS:
    void qtShellSurfaceRequested(QWaylandSurface *surface, const QWaylandResource &resource);
    void qtShellSurfaceCreated(QWaylandQtShellSurface *qtShellSurface);

private:
    bool moveChromeToFront(QWaylandQtShellChrome *chrome);
};

Q_COMPOSITOR_DECLARE_QUICK_EXTENSION_NAMED_ELEMENT(QWaylandQtShell, QtShell, 1, 0)


class QWaylandQtShellSurfacePrivate;
class QWaylandSurfaceRole;
class QWaylandResource;

class Q_WAYLANDCOMPOSITOR_EXPORT QWaylandQtShellSurface : public QWaylandShellSurfaceTemplate<QWaylandQtShellSurface>
{
    Q_OBJECT
    QML_NAMED_ELEMENT(QtShellSurface)
    QML_ADDED_IN_VERSION(1, 0)
    Q_DECLARE_PRIVATE(QWaylandQtShellSurface)
    Q_WAYLAND_COMPOSITOR_DECLARE_QUICK_CHILDREN(QWaylandQtShellSurface)
    Q_PROPERTY(QWaylandSurface *surface READ surface NOTIFY surfaceChanged)
    Q_PROPERTY(uint windowFlags READ windowFlags NOTIFY windowFlagsChanged)
    Q_PROPERTY(uint windowState READ windowState NOTIFY windowStateChanged)
    Q_PROPERTY(QString windowTitle READ windowTitle READ windowTitle NOTIFY windowTitleChanged)
    Q_PROPERTY(QRect windowGeometry READ windowGeometry NOTIFY windowGeometryChanged)
    Q_PROPERTY(QPoint windowPosition READ windowPosition WRITE setWindowPosition NOTIFY windowGeometryChanged)
    Q_PROPERTY(bool positionAutomatic READ positionAutomatic NOTIFY positionAutomaticChanged)
    Q_PROPERTY(QSize minimumSize READ minimumSize NOTIFY minimumSizeChanged)
    Q_PROPERTY(QSize maximumSize READ maximumSize NOTIFY maximumSizeChanged)
    Q_PROPERTY(int frameMarginLeft READ frameMarginLeft WRITE setFrameMarginLeft NOTIFY frameMarginChanged)
    Q_PROPERTY(int frameMarginRight READ frameMarginRight WRITE setFrameMarginRight NOTIFY frameMarginChanged)
    Q_PROPERTY(int frameMarginTop READ frameMarginTop WRITE setFrameMarginTop NOTIFY frameMarginChanged)
    Q_PROPERTY(int frameMarginBottom READ frameMarginBottom WRITE setFrameMarginBottom NOTIFY frameMarginChanged)
    Q_PROPERTY(bool active READ active WRITE setActive NOTIFY activeChanged)
    Q_PROPERTY(CapabilityFlags capabilities READ capabilities WRITE setCapabilities NOTIFY capabilitiesChanged)
    Q_MOC_INCLUDE("qwaylandsurface.h")

public:
    // Matches the "capabilities" enum in the protocol xml
    enum CapabilityFlag {
        InteractiveMove = 1,
        InteractiveResize = 2
    };
    Q_DECLARE_FLAGS(CapabilityFlags, CapabilityFlag)
    Q_ENUM(CapabilityFlag)

    QWaylandQtShellSurface();
    QWaylandQtShellSurface(QWaylandQtShell *application, QWaylandSurface *surface, const QWaylandResource &resource);

    void initialize(QWaylandQtShell *qtShell, QWaylandSurface *surface,
                    const QWaylandResource &resource);

    QWaylandSurface *surface() const;

    static const wl_interface *interface();
    static QByteArray interfaceName();
    static QWaylandSurfaceRole *role();
    static QWaylandQtShellSurface *fromResource(::wl_resource *resource);

    QRect windowGeometry() const;

    void setWindowPosition(const QPoint &position);
    QPoint windowPosition() const;

    Q_INVOKABLE void requestWindowGeometry(uint windowState, const QRect &windowGeometry);

    QSize minimumSize() const;
    QSize maximumSize() const;

    void setFrameMargins(const QMargins &margins);

    int frameMarginLeft() const;
    void setFrameMarginLeft(int left);

    int frameMarginRight() const;
    void setFrameMarginRight(int right);

    int frameMarginTop() const;
    void setFrameMarginTop(int top);

    int frameMarginBottom() const;
    void setFrameMarginBottom(int bottom);

    bool positionAutomatic() const;

    bool active() const;
    void setActive(bool active);

    QString windowTitle() const;

    uint windowFlags() const;

    Q_INVOKABLE void sendClose();

    uint windowState() const;
    void setWindowState(uint windowState);
#if QT_CONFIG(wayland_compositor_quick)
    QWaylandQuickShellIntegration *createIntegration(QWaylandQuickShellSurfaceItem *item) override;
#endif

    CapabilityFlags capabilities() const;
    void setCapabilities(CapabilityFlags capabilities);

Q_SIGNALS:
    void surfaceChanged();
    void windowFlagsChanged();
    void windowStateChanged();
    void windowGeometryChanged();
    void minimumSizeChanged();
    void maximumSizeChanged();
    void positionAutomaticChanged();
    void startMove();
    void startResize(Qt::Edges edges);
    void windowTitleChanged();
    void frameMarginChanged();
    void raiseRequested();
    void lowerRequested();
    void activeChanged();
    void capabilitiesChanged();

private Q_SLOTS:
    void surfaceCommitted();

private:
    friend class QWaylandQtShellChrome;

    void initialize() override;

    QWaylandQtShell *shell() const;
};

QT_END_NAMESPACE

#endif // QWAYLANDQTSHELL_H
//  The end of Qt's 'QtWaylandCompositorQtShell/qwaylandqtshell.h'.
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtWaylandCompositor/qwaylandresource.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qrect.h>
#include <QtCore/qpoint.h>
#include <QtCore/qsize.h>
#include <QtCore/qmargins.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <QtQml/QQmlListProperty>
#include <QtCore/QObject>

//  A QWaylandQtShellSurface that Python can take functions over in. Every QWaylandQtShellSurface
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(wayland_compositor_quick)
typedef void * (*CuteQWaylandQtShellSurfaceCall0)(const void *, QWaylandQuickShellSurfaceItem *, int *);
#endif  // QT_CONFIG(wayland_compositor_quick)
typedef int (*CuteQWaylandQtShellSurfaceCall1)(const void *, int *);
typedef void * (*CuteQWaylandQtShellSurfaceCall2)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQWaylandQtShellSurfaceCall3)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQWaylandQtShellSurfaceCall4)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandQtShellSurfaceCall5)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandQtShellSurfaceCall6)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandQtShellSurfaceCall7)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandQtShellSurfaceCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQWaylandQtShellSurfaceCall9)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQWaylandQtShellSurface : public QWaylandQtShellSurface {
public:
  using QWaylandQtShellSurface::QWaylandQtShellSurface;
  void *taken[10] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(wayland_compositor_quick)
    if (!std::strcmp(key, "_ZN20QWaylandShellSurface17createIntegrationEP29QWaylandQuickShellSurfaceItem")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(wayland_compositor_quick)
    if (!std::strcmp(key, "_ZNK20QWaylandShellSurface10windowTypeEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK27QWaylandCompositorExtension18extensionInterfaceEv")) {
      taken[2] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if QT_CONFIG(wayland_compositor_quick)
  //  QWaylandQuickShellIntegration *QWaylandQtShellSurface::createIntegrat
  //      ion(QWaylandQuickShellSurfaceItem *item)
  QWaylandQuickShellIntegration *createIntegration(
      QWaylandQuickShellSurfaceItem *item) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQWaylandQtShellSurfaceCall0 cuteCall = reinterpret_cast<CuteQWaylandQtShellSurfaceCall0>(taken[0]);
      void * cuteGiven = cuteCall(this, item, &cuteHandled);
      if (cuteHandled) return static_cast<QWaylandQuickShellIntegration *>(cuteGiven);
    }
    return QWaylandQtShellSurface::createIntegration(item);
  }
#endif  // QT_CONFIG(wayland_compositor_quick)

  //  Qt::WindowType QWaylandShellSurface::windowType() const
  Qt::WindowType windowType() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQWaylandQtShellSurfaceCall1 cuteCall = reinterpret_cast<CuteQWaylandQtShellSurfaceCall1>(taken[1]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<Qt::WindowType>(cuteGiven);
    }
    return QWaylandShellSurface::windowType();
  }

  //  const struct wl_interface
  //      *QWaylandCompositorExtension::extensionInterface() const
  const struct wl_interface *extensionInterface() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQWaylandQtShellSurfaceCall2 cuteCall = reinterpret_cast<CuteQWaylandQtShellSurfaceCall2>(taken[2]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<const struct wl_interface *>(cuteGiven);
    }
    return QWaylandQtShellSurface::extensionInterface();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QWaylandCompositorExtension::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQWaylandQtShellSurfaceCall3 cuteCall = reinterpret_cast<CuteQWaylandQtShellSurfaceCall3>(taken[3]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWaylandCompositorExtension::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQWaylandQtShellSurfaceCall4 cuteCall = reinterpret_cast<CuteQWaylandQtShellSurfaceCall4>(taken[4]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQWaylandQtShellSurfaceCall5 cuteCall = reinterpret_cast<CuteQWaylandQtShellSurfaceCall5>(taken[5]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQWaylandQtShellSurfaceCall6 cuteCall = reinterpret_cast<CuteQWaylandQtShellSurfaceCall6>(taken[6]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQWaylandQtShellSurfaceCall7 cuteCall = reinterpret_cast<CuteQWaylandQtShellSurfaceCall7>(taken[7]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQWaylandQtShellSurfaceCall8 cuteCall = reinterpret_cast<CuteQWaylandQtShellSurfaceCall8>(taken[8]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQWaylandQtShellSurfaceCall9 cuteCall = reinterpret_cast<CuteQWaylandQtShellSurfaceCall9>(taken[9]);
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
    return cuteClassMeta ? cuteClassMeta : QWaylandQtShellSurface::metaObject();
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
    return QWaylandQtShellSurface::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QWaylandQtShellSurface::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK22QWaylandQtShellSurface10metaObjectEv(
    const QWaylandQtShellSurface *self) {
  return self->metaObject();
}

//  void *QWaylandQtShellSurface::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN22QWaylandQtShellSurface11qt_metacastEPKc(
    QWaylandQtShellSurface *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QWaylandQtShellSurface::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN22QWaylandQtShellSurface11qt_metacallEN11QMetaObject4CallEiPPv(
    QWaylandQtShellSurface *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QWaylandQtShellSurface::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN22QWaylandQtShellSurface2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QWaylandQtShellSurface::tr(s, c, n));
}

//  QQmlListProperty<QObject> QWaylandQtShellSurface::data()
extern "C" Q_DECL_EXPORT
QQmlListProperty<QObject> *ritual_ZN22QWaylandQtShellSurface4dataEv(
    QWaylandQtShellSurface *self) {
  return new QQmlListProperty<QObject>(self->data());
}

//  void QWaylandQtShellSurface::appendFunction(QQmlListProperty<QObject>
//      *list, QObject *object)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QWaylandQtShellSurface14appendFunctionEP16QQmlListPropertyI7QObjectEPS1_(
    QQmlListProperty<QObject> *list,
    QObject *object) {
  QWaylandQtShellSurface::appendFunction(list, object);
}

//  qsizetype QWaylandQtShellSurface::countFunction(QQmlListProperty<QObject>
//      *list)
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZN22QWaylandQtShellSurface13countFunctionEP16QQmlListPropertyI7QObjectE(
    QQmlListProperty<QObject> *list) {
  return QWaylandQtShellSurface::countFunction(list);
}

//  QObject *QWaylandQtShellSurface::atFunction(QQmlListProperty<QObject>
//      *list, qsizetype index)
extern "C" Q_DECL_EXPORT
QObject *ritual_ZN22QWaylandQtShellSurface10atFunctionEP16QQmlListPropertyI7QObjectEx(
    QQmlListProperty<QObject> *list,
    qsizetype index) {
  return QWaylandQtShellSurface::atFunction(list, index);
}

//  void QWaylandQtShellSurface::clearFunction(QQmlListProperty<QObject>
//      *list)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QWaylandQtShellSurface13clearFunctionEP16QQmlListPropertyI7QObjectE(
    QQmlListProperty<QObject> *list) {
  QWaylandQtShellSurface::clearFunction(list);
}

//  QWaylandQtShellSurface::QWaylandQtShellSurface()
extern "C" Q_DECL_EXPORT
QWaylandQtShellSurface *ritual_ZN22QWaylandQtShellSurfaceC1Ev() {
  return new CuteQWaylandQtShellSurface();
}

//  QWaylandQtShellSurface::QWaylandQtShellSurface(QWaylandQtShell
//      *application, QWaylandSurface *surface, const QWaylandResource
//      &resource)
extern "C" Q_DECL_EXPORT
QWaylandQtShellSurface *ritual_ZN22QWaylandQtShellSurfaceC1EP15QWaylandQtShellP15QWaylandSurfaceRK16QWaylandResource(
    QWaylandQtShell *application,
    QWaylandSurface *surface,
    const QWaylandResource *resource) {
  return new CuteQWaylandQtShellSurface(application, surface, *resource);
}

//  void QWaylandQtShellSurface::initialize(QWaylandQtShell *qtShell,
//      QWaylandSurface *surface, const QWaylandResource &resource)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QWaylandQtShellSurface10initializeEP15QWaylandQtShellP15QWaylandSurfaceRK16QWaylandResource(
    QWaylandQtShellSurface *self,
    QWaylandQtShell *qtShell,
    QWaylandSurface *surface,
    const QWaylandResource *resource) {
  self->initialize(qtShell, surface, *resource);
}

//  QWaylandSurface *QWaylandQtShellSurface::surface() const
extern "C" Q_DECL_EXPORT
QWaylandSurface *ritual_ZNK22QWaylandQtShellSurface7surfaceEv(
    const QWaylandQtShellSurface *self) {
  return self->surface();
}

//  const wl_interface *QWaylandQtShellSurface::interface()
extern "C" Q_DECL_EXPORT
const wl_interface *ritual_ZN22QWaylandQtShellSurface9interfaceEv() {
  return QWaylandQtShellSurface::interface();
}

//  QByteArray QWaylandQtShellSurface::interfaceName()
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN22QWaylandQtShellSurface13interfaceNameEv() {
  return new QByteArray(QWaylandQtShellSurface::interfaceName());
}

//  QWaylandSurfaceRole *QWaylandQtShellSurface::role()
extern "C" Q_DECL_EXPORT
QWaylandSurfaceRole *ritual_ZN22QWaylandQtShellSurface4roleEv() {
  return QWaylandQtShellSurface::role();
}

//  QWaylandQtShellSurface
//      *QWaylandQtShellSurface::fromResource(::wl_resource *resource)
extern "C" Q_DECL_EXPORT
QWaylandQtShellSurface *ritual_ZN22QWaylandQtShellSurface12fromResourceEP11wl_resource(
    ::wl_resource *resource) {
  return QWaylandQtShellSurface::fromResource(resource);
}

//  QRect QWaylandQtShellSurface::windowGeometry() const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK22QWaylandQtShellSurface14windowGeometryEv(
    const QWaylandQtShellSurface *self) {
  return new QRect(self->windowGeometry());
}

//  void QWaylandQtShellSurface::setWindowPosition(const QPoint &position)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QWaylandQtShellSurface17setWindowPositionERK6QPoint(
    QWaylandQtShellSurface *self,
    const QPoint *position) {
  self->setWindowPosition(*position);
}

//  QPoint QWaylandQtShellSurface::windowPosition() const
extern "C" Q_DECL_EXPORT
QPoint *ritual_ZNK22QWaylandQtShellSurface14windowPositionEv(
    const QWaylandQtShellSurface *self) {
  return new QPoint(self->windowPosition());
}

//  void QWaylandQtShellSurface::requestWindowGeometry(uint windowState,
//      const QRect &windowGeometry)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QWaylandQtShellSurface21requestWindowGeometryEjRK5QRect(
    QWaylandQtShellSurface *self,
    uint windowState,
    const QRect *windowGeometry) {
  self->requestWindowGeometry(windowState, *windowGeometry);
}

//  QSize QWaylandQtShellSurface::minimumSize() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK22QWaylandQtShellSurface11minimumSizeEv(
    const QWaylandQtShellSurface *self) {
  return new QSize(self->minimumSize());
}

//  QSize QWaylandQtShellSurface::maximumSize() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK22QWaylandQtShellSurface11maximumSizeEv(
    const QWaylandQtShellSurface *self) {
  return new QSize(self->maximumSize());
}

//  void QWaylandQtShellSurface::setFrameMargins(const QMargins &margins)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QWaylandQtShellSurface15setFrameMarginsERK8QMargins(
    QWaylandQtShellSurface *self,
    const QMargins *margins) {
  self->setFrameMargins(*margins);
}

//  int QWaylandQtShellSurface::frameMarginLeft() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK22QWaylandQtShellSurface15frameMarginLeftEv(
    const QWaylandQtShellSurface *self) {
  return self->frameMarginLeft();
}

//  void QWaylandQtShellSurface::setFrameMarginLeft(int left)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QWaylandQtShellSurface18setFrameMarginLeftEi(
    QWaylandQtShellSurface *self,
    int left) {
  self->setFrameMarginLeft(left);
}

//  int QWaylandQtShellSurface::frameMarginRight() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK22QWaylandQtShellSurface16frameMarginRightEv(
    const QWaylandQtShellSurface *self) {
  return self->frameMarginRight();
}

//  void QWaylandQtShellSurface::setFrameMarginRight(int right)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QWaylandQtShellSurface19setFrameMarginRightEi(
    QWaylandQtShellSurface *self,
    int right) {
  self->setFrameMarginRight(right);
}

//  int QWaylandQtShellSurface::frameMarginTop() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK22QWaylandQtShellSurface14frameMarginTopEv(
    const QWaylandQtShellSurface *self) {
  return self->frameMarginTop();
}

//  void QWaylandQtShellSurface::setFrameMarginTop(int top)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QWaylandQtShellSurface17setFrameMarginTopEi(
    QWaylandQtShellSurface *self,
    int top) {
  self->setFrameMarginTop(top);
}

//  int QWaylandQtShellSurface::frameMarginBottom() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK22QWaylandQtShellSurface17frameMarginBottomEv(
    const QWaylandQtShellSurface *self) {
  return self->frameMarginBottom();
}

//  void QWaylandQtShellSurface::setFrameMarginBottom(int bottom)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QWaylandQtShellSurface20setFrameMarginBottomEi(
    QWaylandQtShellSurface *self,
    int bottom) {
  self->setFrameMarginBottom(bottom);
}

//  bool QWaylandQtShellSurface::positionAutomatic() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK22QWaylandQtShellSurface17positionAutomaticEv(
    const QWaylandQtShellSurface *self) {
  return self->positionAutomatic();
}

//  bool QWaylandQtShellSurface::active() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK22QWaylandQtShellSurface6activeEv(
    const QWaylandQtShellSurface *self) {
  return self->active();
}

//  void QWaylandQtShellSurface::setActive(bool active)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QWaylandQtShellSurface9setActiveEb(
    QWaylandQtShellSurface *self,
    bool active) {
  self->setActive(active);
}

//  QString QWaylandQtShellSurface::windowTitle() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK22QWaylandQtShellSurface11windowTitleEv(
    const QWaylandQtShellSurface *self) {
  return new QString(self->windowTitle());
}

//  uint QWaylandQtShellSurface::windowFlags() const
extern "C" Q_DECL_EXPORT
uint ritual_ZNK22QWaylandQtShellSurface11windowFlagsEv(
    const QWaylandQtShellSurface *self) {
  return self->windowFlags();
}

//  void QWaylandQtShellSurface::sendClose()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QWaylandQtShellSurface9sendCloseEv(
    QWaylandQtShellSurface *self) {
  self->sendClose();
}

//  uint QWaylandQtShellSurface::windowState() const
extern "C" Q_DECL_EXPORT
uint ritual_ZNK22QWaylandQtShellSurface11windowStateEv(
    const QWaylandQtShellSurface *self) {
  return self->windowState();
}

#if QT_CONFIG(wayland_compositor_quick)
//  QWaylandQuickShellIntegration
//      *QWaylandQtShellSurface::createIntegration(QWaylandQuickShellSurfaceI
//      tem *item)
extern "C" Q_DECL_EXPORT
QWaylandQuickShellIntegration *ritual_ZN22QWaylandQtShellSurface17createIntegrationEP29QWaylandQuickShellSurfaceItem(
    QWaylandQtShellSurface *self,
    QWaylandQuickShellSurfaceItem *item) {
  return self->createIntegration(item);
}
#endif  // QT_CONFIG(wayland_compositor_quick)

//  CapabilityFlags QWaylandQtShellSurface::capabilities() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK22QWaylandQtShellSurface12capabilitiesEv(
    const QWaylandQtShellSurface *self) {
  return static_cast<int>(self->capabilities().toInt());
}

//  void QWaylandQtShellSurface::setCapabilities(CapabilityFlags
//      capabilities)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QWaylandQtShellSurface15setCapabilitiesE6QFlagsINS_14CapabilityFlagEE(
    QWaylandQtShellSurface *self,
    int capabilities) {
  self->setCapabilities(
      QFlags<QWaylandQtShellSurface::CapabilityFlag>::fromInt(capabilities));
}

//  void QWaylandQtShellSurface::surfaceChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QWaylandQtShellSurface14surfaceChangedEv(
    QWaylandQtShellSurface *self) {
  self->surfaceChanged();
}

//  void QWaylandQtShellSurface::windowFlagsChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QWaylandQtShellSurface18windowFlagsChangedEv(
    QWaylandQtShellSurface *self) {
  self->windowFlagsChanged();
}

//  void QWaylandQtShellSurface::windowStateChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QWaylandQtShellSurface18windowStateChangedEv(
    QWaylandQtShellSurface *self) {
  self->windowStateChanged();
}

//  void QWaylandQtShellSurface::windowGeometryChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QWaylandQtShellSurface21windowGeometryChangedEv(
    QWaylandQtShellSurface *self) {
  self->windowGeometryChanged();
}

//  void QWaylandQtShellSurface::minimumSizeChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QWaylandQtShellSurface18minimumSizeChangedEv(
    QWaylandQtShellSurface *self) {
  self->minimumSizeChanged();
}

//  void QWaylandQtShellSurface::maximumSizeChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QWaylandQtShellSurface18maximumSizeChangedEv(
    QWaylandQtShellSurface *self) {
  self->maximumSizeChanged();
}

//  void QWaylandQtShellSurface::positionAutomaticChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QWaylandQtShellSurface24positionAutomaticChangedEv(
    QWaylandQtShellSurface *self) {
  self->positionAutomaticChanged();
}

//  void QWaylandQtShellSurface::startMove()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QWaylandQtShellSurface9startMoveEv(
    QWaylandQtShellSurface *self) {
  self->startMove();
}

//  void QWaylandQtShellSurface::startResize(Qt::Edges edges)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QWaylandQtShellSurface11startResizeE6QFlagsIN2Qt4EdgeEE(
    QWaylandQtShellSurface *self,
    int edges) {
  self->startResize(QFlags<Qt::Edge>::fromInt(edges));
}

//  void QWaylandQtShellSurface::windowTitleChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QWaylandQtShellSurface18windowTitleChangedEv(
    QWaylandQtShellSurface *self) {
  self->windowTitleChanged();
}

//  void QWaylandQtShellSurface::frameMarginChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QWaylandQtShellSurface18frameMarginChangedEv(
    QWaylandQtShellSurface *self) {
  self->frameMarginChanged();
}

//  void QWaylandQtShellSurface::raiseRequested()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QWaylandQtShellSurface14raiseRequestedEv(
    QWaylandQtShellSurface *self) {
  self->raiseRequested();
}

//  void QWaylandQtShellSurface::lowerRequested()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QWaylandQtShellSurface14lowerRequestedEv(
    QWaylandQtShellSurface *self) {
  self->lowerRequested();
}

//  void QWaylandQtShellSurface::activeChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QWaylandQtShellSurface13activeChangedEv(
    QWaylandQtShellSurface *self) {
  self->activeChanged();
}

//  void QWaylandQtShellSurface::capabilitiesChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QWaylandQtShellSurface19capabilitiesChangedEv(
    QWaylandQtShellSurface *self) {
  self->capabilitiesChanged();
}

//  void QWaylandQtShellSurface::initialize()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QWaylandQtShellSurface10initializeEv(
    QWaylandQtShellSurface *self) {
  static_cast<QWaylandCompositorExtension *>(self)->initialize();
}

//  a Python function taken by a CuteQWaylandQtShellSurface, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QWaylandQtShellSurface(
    QWaylandQtShellSurface *self,
    const char *key,
    void *call) {
  return static_cast<CuteQWaylandQtShellSurface *>(self)->take(key, call);
}

//  the method list moc wrote for QWaylandQtShellSurface, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QWaylandQtShellSurface() {
  return &QWaylandQtShellSurface::staticMetaObject;
}

#if QT_CONFIG(wayland_compositor_quick)
//  QWaylandQuickShellIntegration
//      *QWaylandQtShellSurface::createIntegration(QWaylandQuickShellSurfaceI
//      tem *item)
extern "C" Q_DECL_EXPORT
QWaylandQuickShellIntegration *ritual_own_ZN22QWaylandQtShellSurface17createIntegrationEP29QWaylandQuickShellSurfaceItem(
    QWaylandQtShellSurface *self,
    QWaylandQuickShellSurfaceItem *item) {
  return self->QWaylandQtShellSurface::createIntegration(item);
}
#endif  // QT_CONFIG(wayland_compositor_quick)

//  a QQmlListProperty<QObject> a ritual of QWaylandQtShellSurface gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QWaylandQtShellSurface__QQmlListProperty_QObject(
    QQmlListProperty<QObject> *self) {
  delete self;
}
