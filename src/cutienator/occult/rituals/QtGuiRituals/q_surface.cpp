//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qsurface.h, Qt 6.12.0. Edited by hand on 2026-12-14:
//  ritual_cute_surface_surface_handle added, for QSurface.surfaceHandle,
//  which gives a QPlatformSurface, an eldritch class. Kept as it is when
//  the generator runs again.
#include <QtGui/qsurface.h>
#include <QtGui/qsurfaceformat.h>
#include <QtCore/qsize.h>
#include <cstring>
#include <QtCore/qmetatype.h>

//  A QSurface that Python can take functions over in. Every QSurface
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef const QSurfaceFormat * (*CuteQSurfaceCall0)(const void *, int *);
typedef void * (*CuteQSurfaceCall1)(const void *, int *);
typedef int (*CuteQSurfaceCall2)(const void *, int *);
typedef const QSize * (*CuteQSurfaceCall3)(const void *, int *);
class CuteQSurface : public QSurface {
public:
  using QSurface::QSurface;
  void *taken[4] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK8QSurface6formatEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSurface13surfaceHandleEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSurface11surfaceTypeEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSurface4sizeEv")) {
      taken[3] = call;
      return true;
    }
    return false;
  }

  //  QSurfaceFormat QSurface::format() const
  QSurfaceFormat format() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQSurfaceCall0 cuteCall = reinterpret_cast<CuteQSurfaceCall0>(taken[0]);
      const QSurfaceFormat * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QSurfaceFormat();
  }

  //  QPlatformSurface *QSurface::surfaceHandle() const
  QPlatformSurface *surfaceHandle() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQSurfaceCall1 cuteCall = reinterpret_cast<CuteQSurfaceCall1>(taken[1]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPlatformSurface *>(cuteGiven);
    }
    return nullptr;
  }

  //  SurfaceType QSurface::surfaceType() const
  QSurface::SurfaceType surfaceType() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQSurfaceCall2 cuteCall = reinterpret_cast<CuteQSurfaceCall2>(taken[2]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QSurface::SurfaceType>(cuteGiven);
    }
    return QSurface::SurfaceType();
  }

  //  QSize QSurface::size() const
  QSize size() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQSurfaceCall3 cuteCall = reinterpret_cast<CuteQSurfaceCall3>(taken[3]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QSize();
  }
};

//  QSurface::~QSurface()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QSurfaceD1Ev(QSurface *self) {
  delete self;
}

//  SurfaceClass QSurface::surfaceClass() const
extern "C" Q_DECL_EXPORT
QSurface::SurfaceClass ritual_ZNK8QSurface12surfaceClassEv(
    const QSurface *self) {
  return self->surfaceClass();
}

//  QSurfaceFormat QSurface::format() const
extern "C" Q_DECL_EXPORT
QSurfaceFormat *ritual_ZNK8QSurface6formatEv(const QSurface *self) {
  return new QSurfaceFormat(self->format());
}

//  SurfaceType QSurface::surfaceType() const
extern "C" Q_DECL_EXPORT
QSurface::SurfaceType ritual_ZNK8QSurface11surfaceTypeEv(
    const QSurface *self) {
  return self->surfaceType();
}

//  bool QSurface::supportsOpenGL() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8QSurface14supportsOpenGLEv(const QSurface *self) {
  return self->supportsOpenGL();
}

//  QSize QSurface::size() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK8QSurface4sizeEv(const QSurface *self) {
  return new QSize(self->size());
}

//  QSurface::QSurface(SurfaceClass type)
extern "C" Q_DECL_EXPORT
QSurface *ritual_ZN8QSurfaceC1ENS_12SurfaceClassE(
    QSurface::SurfaceClass type) {
  return new CuteQSurface(type);
}

//  reads the data member SurfaceClass QSurface::m_type
extern "C" Q_DECL_EXPORT
QSurface::SurfaceClass ritual_get_8QSurface6m_type(QSurface *self) {
  return self->m_type;
}

//  writes the data member SurfaceClass QSurface::m_type
extern "C" Q_DECL_EXPORT
void ritual_set_8QSurface6m_type(
    QSurface *self,
    QSurface::SurfaceClass value) {
  self->m_type = value;
}

//  reads the data member QSurfacePrivate * QSurface::m_reserved
extern "C" Q_DECL_EXPORT
QSurfacePrivate *ritual_get_8QSurface10m_reserved(QSurface *self) {
  return self->m_reserved;
}

//  writes the data member QSurfacePrivate * QSurface::m_reserved
extern "C" Q_DECL_EXPORT
void ritual_set_8QSurface10m_reserved(
    QSurface *self,
    QSurfacePrivate *value) {
  self->m_reserved = value;
}

//  a Python function taken by a CuteQSurface, for the function named by the
//      key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSurface(QSurface *self, const char *key, void *call) {
  return static_cast<CuteQSurface *>(self)->take(key, call);
}

//  QPlatformSurface *QSurface::surfaceHandle() const
//  Added by hand on 2026-12-14: QPlatformSurface is an eldritch class,
//  which Qt hands out here.
extern "C" Q_DECL_EXPORT
QPlatformSurface *ritual_cute_surface_surface_handle(const QSurface *self) {
  return self->surfaceHandle();
}

//  the QMetaType of QSurface, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSurface() {
  return new QMetaType(QMetaType::fromType<QSurface>());
}

//  the meta-object moc wrote for QSurface, which Qt marks Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QSurface() {
  return &QSurface::staticMetaObject;
}
