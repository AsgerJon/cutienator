//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/qpa/qplatformwindow_p.h, Qt 6.12.0. Changes made here
//  are lost, save 'ritual_cute_surface_role',
//  'ritual_cute_surface_role_held', written by hand on 2026-12-06 and kept
//  by hand; see bin/dev_tooling/by_hand.txt.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(wayland)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpa/qplatformwindow_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qmargins.h>
#include <QtCore/qrect.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QNativeInterface::Private::QWaylandWindow that Python can take functions over in. Every QNativeInterface::Private::QWaylandWindow
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(wayland)
typedef void * (*CuteQNativeInterface_Private_QWaylandWindowCall0)(const void *, int *);
#endif  // QT_CONFIG(wayland)
#if QT_CONFIG(wayland)
typedef void (*CuteQNativeInterface_Private_QWaylandWindowCall1)(const void *, const QMargins *, int *);
#endif  // QT_CONFIG(wayland)
#if QT_CONFIG(wayland)
typedef void (*CuteQNativeInterface_Private_QWaylandWindowCall2)(const void *, uint, int *);
#endif  // QT_CONFIG(wayland)
#if QT_CONFIG(wayland)
typedef void (*CuteQNativeInterface_Private_QWaylandWindowCall3)(const void *, const QString *, int *);
#endif  // QT_CONFIG(wayland)
#if QT_CONFIG(wayland)
typedef void (*CuteQNativeInterface_Private_QWaylandWindowCall4)(const void *, int, int *);
#endif  // QT_CONFIG(wayland)
#if QT_CONFIG(wayland)
typedef void (*CuteQNativeInterface_Private_QWaylandWindowCall5)(const void *, const QRect *, int *);
#endif  // QT_CONFIG(wayland)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQNativeInterface_Private_QWaylandWindowCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQNativeInterface_Private_QWaylandWindowCall7)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQNativeInterface_Private_QWaylandWindowCall8)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQNativeInterface_Private_QWaylandWindowCall9)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQNativeInterface_Private_QWaylandWindowCall10)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQNativeInterface_Private_QWaylandWindowCall11)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQNativeInterface_Private_QWaylandWindowCall12)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQNativeInterface_Private_QWaylandWindow : public QNativeInterface::Private::QWaylandWindow {
public:
  using QNativeInterface::Private::QWaylandWindow::QWaylandWindow;
  void *taken[13] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(wayland)
    if (!std::strcmp(key, "_ZNK16QNativeInterface7Private14QWaylandWindow7surfaceEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(wayland)
#if QT_CONFIG(wayland)
    if (!std::strcmp(key, "_ZN16QNativeInterface7Private14QWaylandWindow16setCustomMarginsERK8QMargins")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(wayland)
#if QT_CONFIG(wayland)
    if (!std::strcmp(key, "_ZN16QNativeInterface7Private14QWaylandWindow25requestXdgActivationTokenEj")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(wayland)
#if QT_CONFIG(wayland)
    if (!std::strcmp(key, "_ZN16QNativeInterface7Private14QWaylandWindow19setSessionRestoreIdERK7QString")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(wayland)
#if QT_CONFIG(wayland)
    if (!std::strcmp(key, "_ZN16QNativeInterface7Private14QWaylandWindow21setExtendedWindowTypeENS1_10WindowTypeE")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(wayland)
#if QT_CONFIG(wayland)
    if (!std::strcmp(key, "_ZN16QNativeInterface7Private14QWaylandWindow24setParentControlGeometryERK5QRect")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(wayland)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[11] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[12] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if QT_CONFIG(wayland)
  //  wl_surface *QNativeInterface::Private::QWaylandWindow::surface()
  //      const
  wl_surface *surface() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQNativeInterface_Private_QWaylandWindowCall0 call = reinterpret_cast<CuteQNativeInterface_Private_QWaylandWindowCall0>(taken[0]);
      void * given = call(this, &handled);
      if (handled) return static_cast<wl_surface *>(given);
    }
    return {};
  }
#endif  // QT_CONFIG(wayland)

#if QT_CONFIG(wayland)
  //  void
  //      QNativeInterface::Private::QWaylandWindow::setCustomMargins(const
  //      QMargins &margins)
  void setCustomMargins(const QMargins &margins) override {
    if (taken[1]) {
      int handled = 0;
      CuteQNativeInterface_Private_QWaylandWindowCall1 call = reinterpret_cast<CuteQNativeInterface_Private_QWaylandWindowCall1>(taken[1]);
      call(this, &margins, &handled);
      if (handled) return;
    }
  }
#endif  // QT_CONFIG(wayland)

#if QT_CONFIG(wayland)
  //  void QNativeInterface::Private::QWaylandWindow::requestXdgActivationT
  //      oken(uint serial)
  void requestXdgActivationToken(uint serial) override {
    if (taken[2]) {
      int handled = 0;
      CuteQNativeInterface_Private_QWaylandWindowCall2 call = reinterpret_cast<CuteQNativeInterface_Private_QWaylandWindowCall2>(taken[2]);
      call(this, serial, &handled);
      if (handled) return;
    }
  }
#endif  // QT_CONFIG(wayland)

#if QT_CONFIG(wayland)
  //  void
  //      QNativeInterface::Private::QWaylandWindow::setSessionRestoreId(co
  //      nst QString &role)
  void setSessionRestoreId(const QString &role) override {
    if (taken[3]) {
      int handled = 0;
      CuteQNativeInterface_Private_QWaylandWindowCall3 call = reinterpret_cast<CuteQNativeInterface_Private_QWaylandWindowCall3>(taken[3]);
      call(this, &role, &handled);
      if (handled) return;
    }
  }
#endif  // QT_CONFIG(wayland)

#if QT_CONFIG(wayland)
  //  void QNativeInterface::Private::QWaylandWindow::setExtendedWindowType
  //      (WindowType windowType)
  void setExtendedWindowType(
      QNativeInterface::Private::QWaylandWindow::WindowType windowType) override {
    if (taken[4]) {
      int handled = 0;
      CuteQNativeInterface_Private_QWaylandWindowCall4 call = reinterpret_cast<CuteQNativeInterface_Private_QWaylandWindowCall4>(taken[4]);
      call(this, static_cast<int>(windowType), &handled);
      if (handled) return;
    }
  }
#endif  // QT_CONFIG(wayland)

#if QT_CONFIG(wayland)
  //  void QNativeInterface::Private::QWaylandWindow::setParentControlGeome
  //      try(const QRect &parentAnchor)
  void setParentControlGeometry(const QRect &parentAnchor) override {
    if (taken[5]) {
      int handled = 0;
      CuteQNativeInterface_Private_QWaylandWindowCall5 call = reinterpret_cast<CuteQNativeInterface_Private_QWaylandWindowCall5>(taken[5]);
      call(this, &parentAnchor, &handled);
      if (handled) return;
    }
  }
#endif  // QT_CONFIG(wayland)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[6]) {
      int handled = 0;
      CuteQNativeInterface_Private_QWaylandWindowCall6 call = reinterpret_cast<CuteQNativeInterface_Private_QWaylandWindowCall6>(taken[6]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[7]) {
      int handled = 0;
      CuteQNativeInterface_Private_QWaylandWindowCall7 call = reinterpret_cast<CuteQNativeInterface_Private_QWaylandWindowCall7>(taken[7]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[8]) {
      int handled = 0;
      CuteQNativeInterface_Private_QWaylandWindowCall8 call = reinterpret_cast<CuteQNativeInterface_Private_QWaylandWindowCall8>(taken[8]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[9]) {
      int handled = 0;
      CuteQNativeInterface_Private_QWaylandWindowCall9 call = reinterpret_cast<CuteQNativeInterface_Private_QWaylandWindowCall9>(taken[9]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[10]) {
      int handled = 0;
      CuteQNativeInterface_Private_QWaylandWindowCall10 call = reinterpret_cast<CuteQNativeInterface_Private_QWaylandWindowCall10>(taken[10]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[11]) {
      int handled = 0;
      CuteQNativeInterface_Private_QWaylandWindowCall11 call = reinterpret_cast<CuteQNativeInterface_Private_QWaylandWindowCall11>(taken[11]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[12]) {
      int handled = 0;
      CuteQNativeInterface_Private_QWaylandWindowCall12 call = reinterpret_cast<CuteQNativeInterface_Private_QWaylandWindowCall12>(taken[12]);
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
    return cuteClassMeta ? cuteClassMeta : QNativeInterface::Private::QWaylandWindow::metaObject();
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
    return QNativeInterface::Private::QWaylandWindow::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject
//      *QNativeInterface::Private::QWaylandWindow::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK16QNativeInterface7Private14QWaylandWindow10metaObjectEv(
    const QNativeInterface::Private::QWaylandWindow *self) {
  return self->metaObject();
}

//  void *QNativeInterface::Private::QWaylandWindow::qt_metacast(const char
//      *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN16QNativeInterface7Private14QWaylandWindow11qt_metacastEPKc(
    QNativeInterface::Private::QWaylandWindow *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int
//      QNativeInterface::Private::QWaylandWindow::qt_metacall(QMetaObject::C
//      all a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN16QNativeInterface7Private14QWaylandWindow11qt_metacallEN11QMetaObject4CallEiPPv(
    QNativeInterface::Private::QWaylandWindow *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QNativeInterface::Private::QWaylandWindow::tr(const char *s,
//      const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN16QNativeInterface7Private14QWaylandWindow2trEPKcS3_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QNativeInterface::Private::QWaylandWindow::tr(s, c, n));
}

//  QNativeInterface::Private::QWaylandWindow::~QWaylandWindow()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QNativeInterface7Private14QWaylandWindowD1Ev(
    QNativeInterface::Private::QWaylandWindow *self) {
  delete self;
}

//  wl_surface *QNativeInterface::Private::QWaylandWindow::surface() const
extern "C" Q_DECL_EXPORT
wl_surface *ritual_ZNK16QNativeInterface7Private14QWaylandWindow7surfaceEv(
    const QNativeInterface::Private::QWaylandWindow *self) {
  return self->surface();
}

//  void QNativeInterface::Private::QWaylandWindow::setCustomMargins(const
//      QMargins &margins)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QNativeInterface7Private14QWaylandWindow16setCustomMarginsERK8QMargins(
    QNativeInterface::Private::QWaylandWindow *self,
    const QMargins *margins) {
  self->setCustomMargins(*margins);
}

//  void
//      QNativeInterface::Private::QWaylandWindow::requestXdgActivationToken(
//      uint serial)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QNativeInterface7Private14QWaylandWindow25requestXdgActivationTokenEj(
    QNativeInterface::Private::QWaylandWindow *self,
    uint serial) {
  self->requestXdgActivationToken(serial);
}

//  void QNativeInterface::Private::QWaylandWindow::setSessionRestoreId(const
//      QString &role)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QNativeInterface7Private14QWaylandWindow19setSessionRestoreIdERK7QString(
    QNativeInterface::Private::QWaylandWindow *self,
    const QString *role) {
  self->setSessionRestoreId(*role);
}

//  void QNativeInterface::Private::QWaylandWindow::setExtendedWindowType(Win
//      dowType windowType)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QNativeInterface7Private14QWaylandWindow21setExtendedWindowTypeENS1_10WindowTypeE(
    QNativeInterface::Private::QWaylandWindow *self,
    QNativeInterface::Private::QWaylandWindow::WindowType windowType) {
  self->setExtendedWindowType(windowType);
}

//  void
//      QNativeInterface::Private::QWaylandWindow::setParentControlGeometry(c
//      onst QRect &parentAnchor)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QNativeInterface7Private14QWaylandWindow24setParentControlGeometryERK5QRect(
    QNativeInterface::Private::QWaylandWindow *self,
    const QRect *parentAnchor) {
  self->setParentControlGeometry(*parentAnchor);
}

//  void QNativeInterface::Private::QWaylandWindow::surfaceCreated()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QNativeInterface7Private14QWaylandWindow14surfaceCreatedEv(
    QNativeInterface::Private::QWaylandWindow *self) {
  self->surfaceCreated();
}

//  void QNativeInterface::Private::QWaylandWindow::surfaceDestroyed()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QNativeInterface7Private14QWaylandWindow16surfaceDestroyedEv(
    QNativeInterface::Private::QWaylandWindow *self) {
  self->surfaceDestroyed();
}

//  void QNativeInterface::Private::QWaylandWindow::surfaceRoleCreated()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QNativeInterface7Private14QWaylandWindow18surfaceRoleCreatedEv(
    QNativeInterface::Private::QWaylandWindow *self) {
  self->surfaceRoleCreated();
}

//  void QNativeInterface::Private::QWaylandWindow::surfaceRoleDestroyed()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QNativeInterface7Private14QWaylandWindow20surfaceRoleDestroyedEv(
    QNativeInterface::Private::QWaylandWindow *self) {
  self->surfaceRoleDestroyed();
}

//  void QNativeInterface::Private::QWaylandWindow::xdgActivationTokenCreated
//      (const QString &token)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QNativeInterface7Private14QWaylandWindow25xdgActivationTokenCreatedERK7QString(
    QNativeInterface::Private::QWaylandWindow *self,
    const QString *token) {
  self->xdgActivationTokenCreated(*token);
}

//  std::any QNativeInterface::Private::QWaylandWindow::_surfaceRole() const
extern "C" Q_DECL_EXPORT
std::any *ritual_ZNK16QNativeInterface7Private14QWaylandWindow12_surfaceRoleEv(
    const QNativeInterface::Private::QWaylandWindow *self) {
  return new std::any(self->_surfaceRole());
}

//  a Python function taken by a CuteQNativeInterface_Private_QWaylandWindow,
//      for the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QNativeInterface_Private_QWaylandWindow(
    QNativeInterface::Private::QWaylandWindow *self,
    const char *key,
    void *call) {
  return static_cast<CuteQNativeInterface_Private_QWaylandWindow *>(self)->take(key, call);
}

//  the method list moc wrote for QNativeInterface::Private::QWaylandWindow,
//      for the extra method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QNativeInterface_Private_QWaylandWindow() {
  return &QNativeInterface::Private::QWaylandWindow::staticMetaObject;
}

//  a std::any a ritual of QNativeInterface::Private::QWaylandWindow gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QNativeInterface_Private_QWaylandWindow__std_any(
    std::any *self) {
  delete self;
}

//  Added by hand on 2026-12-06, for surfaceRole: Qt's template
//  'T *surfaceRole() const' for each Wayland struct Qt's own Wayland
//  code gives as a role (QWaylandWindow::_surfaceRole and the shell
//  integrations), named by the struct; nullptr where the role is of
//  another struct, as Qt's gives. The structs are Wayland's, declared
//  here as its headers declare them; std::any finds them by name.
struct wl_subsurface;
struct xdg_toplevel;
struct xdg_popup;
struct zwp_fullscreen_shell_v1;
struct wl_shell_surface;
extern "C" Q_DECL_EXPORT
void *ritual_cute_surface_role(
    const QNativeInterface::Private::QWaylandWindow *self,
    const char *name) {
  const QByteArray wanted(name);
  if (wanted == "wl_subsurface")
    return self->surfaceRole<wl_subsurface>();
  if (wanted == "xdg_toplevel")
    return self->surfaceRole<xdg_toplevel>();
  if (wanted == "xdg_popup")
    return self->surfaceRole<xdg_popup>();
  if (wanted == "zwp_fullscreen_shell_v1")
    return self->surfaceRole<zwp_fullscreen_shell_v1>();
  if (wanted == "wl_shell_surface")
    return self->surfaceRole<wl_shell_surface>();
  return nullptr;
}

//  Written by hand on 2026-12-06, for _surfaceRole: the address the
//  std::any of Qt's 'std::any
//  QNativeInterface::Private::QWaylandWindow::_surfaceRole() const' holds.
//  Qt's own Wayland code puts in it the address of a Wayland object of
//  one of the structs below, that of the window's subsurface or the role
//  its shell integration gives (qwaylandwindow.cpp and the shell
//  integrations of qtbase and qtwayland), or nothing. A std::any gives
//  what it holds only to one who names its type, so each is tried by
//  name. 'held' is set to 1 where it holds one of them, 0 where it holds
//  nothing, and -1 where it holds a type none of them is, as a shell
//  integration Qt did not write may give: Python refuses that one.
struct ivi_surface;
struct zqt_shell_surface_v1;
extern "C" Q_DECL_EXPORT
void *ritual_cute_surface_role_held(
    const QNativeInterface::Private::QWaylandWindow *self,
    int *held) {
  const std::any role = self->_surfaceRole();
  *held = 1;
  if (!role.has_value()) {
    *held = 0;
    return nullptr;
  }
  if (wl_subsurface *const *found = std::any_cast<wl_subsurface *>(&role))
    return *found;
  if (xdg_toplevel *const *found = std::any_cast<xdg_toplevel *>(&role))
    return *found;
  if (xdg_popup *const *found = std::any_cast<xdg_popup *>(&role))
    return *found;
  if (zwp_fullscreen_shell_v1 *const *found =
          std::any_cast<zwp_fullscreen_shell_v1 *>(&role))
    return *found;
  if (wl_shell_surface *const *found =
          std::any_cast<wl_shell_surface *>(&role))
    return *found;
  if (ivi_surface *const *found = std::any_cast<ivi_surface *>(&role))
    return *found;
  if (zqt_shell_surface_v1 *const *found =
          std::any_cast<zqt_shell_surface_v1 *>(&role))
    return *found;
  *held = -1;
  return nullptr;
}

#endif  // QT_CONFIG(wayland)
