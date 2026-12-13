//  Written by dev_tooling.RitualGenerator from the records of
//  QtWaylandCompositorQtShell/qwaylandqtshell.h, Qt 6.12.0. Changes made
//  here are lost.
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
#include <cstring>
#include <QtCore/qmetatype.h>
#include <QtQml/QQmlListProperty>
#include <QtCore/QObject>

//  A QWaylandQtShellQuickExtension that Python can take functions over in. Every QWaylandQtShellQuickExtension
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQWaylandQtShellQuickExtensionCall0)(const void *, int *);
typedef void (*CuteQWaylandQtShellQuickExtensionCall1)(const void *, int *);
typedef void (*CuteQWaylandQtShellQuickExtensionCall2)(const void *, int *);
class CuteQWaylandQtShellQuickExtension : public QWaylandQtShellQuickExtension {
public:
  using QWaylandQtShellQuickExtension::QWaylandQtShellQuickExtension;
  void *taken[3] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN16QQmlParserStatus10classBeginEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQmlParserStatus17componentCompleteEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN15QWaylandQtShell10initializeEv")) {
      taken[2] = call;
      return true;
    }
    return false;
  }

  //  void QWaylandQtShellQuickExtension::classBegin()
  void classBegin() override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQWaylandQtShellQuickExtensionCall0 cuteCall = reinterpret_cast<CuteQWaylandQtShellQuickExtensionCall0>(taken[0]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QWaylandQtShellQuickExtension::classBegin();
  }

  //  void QWaylandQtShellQuickExtension::componentComplete()
  void componentComplete() override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQWaylandQtShellQuickExtensionCall1 cuteCall = reinterpret_cast<CuteQWaylandQtShellQuickExtensionCall1>(taken[1]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QWaylandQtShellQuickExtension::componentComplete();
  }

  //  void QWaylandQtShell::initialize()
  void initialize() override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQWaylandQtShellQuickExtensionCall2 cuteCall = reinterpret_cast<CuteQWaylandQtShellQuickExtensionCall2>(taken[2]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QWaylandQtShell::initialize();
  }
};

//  const QMetaObject *QWaylandQtShellQuickExtension::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK29QWaylandQtShellQuickExtension10metaObjectEv(
    const QWaylandQtShellQuickExtension *self) {
  return self->metaObject();
}

//  void *QWaylandQtShellQuickExtension::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN29QWaylandQtShellQuickExtension11qt_metacastEPKc(
    QWaylandQtShellQuickExtension *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QWaylandQtShellQuickExtension::qt_metacall(QMetaObject::Call a0, int
//      a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN29QWaylandQtShellQuickExtension11qt_metacallEN11QMetaObject4CallEiPPv(
    QWaylandQtShellQuickExtension *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QWaylandQtShellQuickExtension::tr(const char *s, const char *c,
//      int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN29QWaylandQtShellQuickExtension2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QWaylandQtShellQuickExtension::tr(s, c, n));
}

//  QQmlListProperty<QObject> QWaylandQtShellQuickExtension::data()
extern "C" Q_DECL_EXPORT
QQmlListProperty<QObject> *ritual_ZN29QWaylandQtShellQuickExtension4dataEv(
    QWaylandQtShellQuickExtension *self) {
  return new QQmlListProperty<QObject>(self->data());
}

//  void QWaylandQtShellQuickExtension::classBegin()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QWaylandQtShellQuickExtension10classBeginEv(
    QWaylandQtShellQuickExtension *self) {
  self->classBegin();
}

//  void QWaylandQtShellQuickExtension::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QWaylandQtShellQuickExtension17componentCompleteEv(
    QWaylandQtShellQuickExtension *self) {
  self->componentComplete();
}

//  QWaylandQtShellQuickExtension::QWaylandQtShellQuickExtension()
extern "C" Q_DECL_EXPORT
QWaylandQtShellQuickExtension *ritual_ZN29QWaylandQtShellQuickExtensionC1Ev() {
  return new CuteQWaylandQtShellQuickExtension();
}

//  QWaylandQtShellQuickExtension as the QQmlParserStatus it is built on
extern "C" Q_DECL_EXPORT
QQmlParserStatus *ritual_cast_QWaylandQtShellQuickExtension_QQmlParserStatus(
    QWaylandQtShellQuickExtension *self) {
  return static_cast<QQmlParserStatus *>(self);
}

//  a Python function taken by a CuteQWaylandQtShellQuickExtension, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QWaylandQtShellQuickExtension(
    QWaylandQtShellQuickExtension *self,
    const char *key,
    void *call) {
  return static_cast<CuteQWaylandQtShellQuickExtension *>(self)->take(key, call);
}

//  the QMetaType of QWaylandQtShellQuickExtension, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWaylandQtShellQuickExtension() {
  return new QMetaType(QMetaType::fromType<QWaylandQtShellQuickExtension>());
}

//  the meta-object moc wrote for QWaylandQtShellQuickExtension, which Qt
//      marks Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QWaylandQtShellQuickExtension() {
  return &QWaylandQtShellQuickExtension::staticMetaObject;
}

//  void QWaylandQtShellQuickExtension::classBegin()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN29QWaylandQtShellQuickExtension10classBeginEv(
    QWaylandQtShellQuickExtension *self) {
  self->QWaylandQtShellQuickExtension::classBegin();
}

//  void QWaylandQtShellQuickExtension::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN29QWaylandQtShellQuickExtension17componentCompleteEv(
    QWaylandQtShellQuickExtension *self) {
  self->QWaylandQtShellQuickExtension::componentComplete();
}

//  a QQmlListProperty<QObject> a ritual of QWaylandQtShellQuickExtension
//      gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QWaylandQtShellQuickExtension__QQmlListProperty_QObject(
    QQmlListProperty<QObject> *self) {
  delete self;
}
