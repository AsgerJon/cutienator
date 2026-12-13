//  Written by dev_tooling.RitualGenerator from the records of
//  QtWaylandCompositor/qwaylandxdgshell.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtWaylandCompositor/qwaylandxdgshell.h>
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>
#include <cstring>
#include <QtCore/qmetatype.h>

//  A QWaylandXdgShell that Python can take functions over in. Every QWaylandXdgShell
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQWaylandXdgShellCall0)(const void *, int *);
class CuteQWaylandXdgShell : public QWaylandXdgShell {
public:
  using QWaylandXdgShell::QWaylandXdgShell;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN16QWaylandXdgShell10initializeEv")) {
      taken[0] = call;
      return true;
    }
    return false;
  }

  //  void QWaylandXdgShell::initialize()
  void initialize() override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQWaylandXdgShellCall0 cuteCall = reinterpret_cast<CuteQWaylandXdgShellCall0>(taken[0]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QWaylandXdgShell::initialize();
  }
};

//  const QMetaObject *QWaylandXdgShell::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK16QWaylandXdgShell10metaObjectEv(
    const QWaylandXdgShell *self) {
  return self->metaObject();
}

//  void *QWaylandXdgShell::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN16QWaylandXdgShell11qt_metacastEPKc(
    QWaylandXdgShell *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QWaylandXdgShell::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN16QWaylandXdgShell11qt_metacallEN11QMetaObject4CallEiPPv(
    QWaylandXdgShell *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QWaylandXdgShell::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN16QWaylandXdgShell2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QWaylandXdgShell::tr(s, c, n));
}

//  QWaylandXdgShell::QWaylandXdgShell()
extern "C" Q_DECL_EXPORT
QWaylandXdgShell *ritual_ZN16QWaylandXdgShellC1Ev() {
  return new CuteQWaylandXdgShell();
}

//  QWaylandXdgShell::QWaylandXdgShell(QWaylandCompositor *compositor)
extern "C" Q_DECL_EXPORT
QWaylandXdgShell *ritual_ZN16QWaylandXdgShellC1EP18QWaylandCompositor(
    QWaylandCompositor *compositor) {
  return new CuteQWaylandXdgShell(compositor);
}

//  void QWaylandXdgShell::initialize()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QWaylandXdgShell10initializeEv(QWaylandXdgShell *self) {
  self->initialize();
}

//  const struct wl_interface *QWaylandXdgShell::interface()
extern "C" Q_DECL_EXPORT
const struct wl_interface *ritual_ZN16QWaylandXdgShell9interfaceEv() {
  return QWaylandXdgShell::interface();
}

//  QByteArray QWaylandXdgShell::interfaceName()
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN16QWaylandXdgShell13interfaceNameEv() {
  return new QByteArray(QWaylandXdgShell::interfaceName());
}

//  uint QWaylandXdgShell::ping(QWaylandClient *client)
extern "C" Q_DECL_EXPORT
uint ritual_ZN16QWaylandXdgShell4pingEP14QWaylandClient(
    QWaylandXdgShell *self,
    QWaylandClient *client) {
  return self->ping(client);
}

//  void QWaylandXdgShell::xdgSurfaceCreated(QWaylandXdgSurface *xdgSurface)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QWaylandXdgShell17xdgSurfaceCreatedEP18QWaylandXdgSurface(
    QWaylandXdgShell *self,
    QWaylandXdgSurface *xdgSurface) {
  self->xdgSurfaceCreated(xdgSurface);
}

//  void QWaylandXdgShell::toplevelCreated(QWaylandXdgToplevel *toplevel,
//      QWaylandXdgSurface *xdgSurface)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QWaylandXdgShell15toplevelCreatedEP19QWaylandXdgToplevelP18QWaylandXdgSurface(
    QWaylandXdgShell *self,
    QWaylandXdgToplevel *toplevel,
    QWaylandXdgSurface *xdgSurface) {
  self->toplevelCreated(toplevel, xdgSurface);
}

//  void QWaylandXdgShell::popupCreated(QWaylandXdgPopup *popup,
//      QWaylandXdgSurface *xdgSurface)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QWaylandXdgShell12popupCreatedEP16QWaylandXdgPopupP18QWaylandXdgSurface(
    QWaylandXdgShell *self,
    QWaylandXdgPopup *popup,
    QWaylandXdgSurface *xdgSurface) {
  self->popupCreated(popup, xdgSurface);
}

//  void QWaylandXdgShell::pong(uint serial)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QWaylandXdgShell4pongEj(
    QWaylandXdgShell *self,
    uint serial) {
  self->pong(serial);
}

//  a Python function taken by a CuteQWaylandXdgShell, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QWaylandXdgShell(
    QWaylandXdgShell *self,
    const char *key,
    void *call) {
  return static_cast<CuteQWaylandXdgShell *>(self)->take(key, call);
}

//  the QMetaType of QWaylandXdgShell, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWaylandXdgShell() {
  return new QMetaType(QMetaType::fromType<QWaylandXdgShell>());
}

//  the meta-object moc wrote for QWaylandXdgShell, which Qt marks Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QWaylandXdgShell() {
  return &QWaylandXdgShell::staticMetaObject;
}

//  void QWaylandXdgShell::initialize()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN16QWaylandXdgShell10initializeEv(QWaylandXdgShell *self) {
  self->QWaylandXdgShell::initialize();
}
