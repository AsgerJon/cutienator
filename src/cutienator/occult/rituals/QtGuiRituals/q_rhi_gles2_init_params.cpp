//  Written by hand on 2026-12-15, on his order of 2026-12-14: the rituals of
//  QRhiGles2InitParams, a struct: what a program makes a QRhi with that
//  draws by OpenGL. Qt declares it in 'rhi/qrhi_platform.h', which
//  'rhi/qrhi.h' brings in, and takes its objects in 'QRhi::create'. It has
//  data members, each read and written by rituals of its own, and one static
//  function. The dev tooling writes no ritual file for a class of that
//  folder.
#include <QtGui/rhi/qrhi.h>

#if QT_CONFIG(opengl)
#include <QtGui/qoffscreensurface.h>
#include <QtGui/qopenglcontext.h>
#include <QtGui/qsurfaceformat.h>
#include <QtGui/qwindow.h>

//  QRhiGles2InitParams::QRhiGles2InitParams()
extern "C" Q_DECL_EXPORT
QRhiGles2InitParams *ritual_cute_rhi_gles2_init_params_new() {
  return new QRhiGles2InitParams();
}

//  QRhiGles2InitParams::QRhiGles2InitParams(const QRhiGles2InitParams
//      &other), which the compiler writes
extern "C" Q_DECL_EXPORT
QRhiGles2InitParams *ritual_cute_rhi_gles2_init_params_copy(
    const QRhiGles2InitParams *other) {
  return new QRhiGles2InitParams(*other);
}

//  QRhiGles2InitParams::~QRhiGles2InitParams(), which the compiler writes
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_gles2_init_params_drop(QRhiGles2InitParams *self) {
  delete self;
}

//  gives where the data member QSurfaceFormat QRhiGles2InitParams::format is
extern "C" Q_DECL_EXPORT
QSurfaceFormat *ritual_cute_rhi_gles2_init_params_format(
    QRhiGles2InitParams *self) {
  return &self->format;
}

//  writes the data member QSurfaceFormat QRhiGles2InitParams::format
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_gles2_init_params_set_format(
    QRhiGles2InitParams *self,
    const QSurfaceFormat *value) {
  self->format = *value;
}

//  reads the data member QSurface *QRhiGles2InitParams::fallbackSurface
extern "C" Q_DECL_EXPORT
QSurface *ritual_cute_rhi_gles2_init_params_fallback_surface(
    const QRhiGles2InitParams *self) {
  return self->fallbackSurface;
}

//  writes the data member QSurface *QRhiGles2InitParams::fallbackSurface
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_gles2_init_params_set_fallback_surface(
    QRhiGles2InitParams *self,
    QSurface *value) {
  self->fallbackSurface = value;
}

//  reads the data member QWindow *QRhiGles2InitParams::window
extern "C" Q_DECL_EXPORT
QWindow *ritual_cute_rhi_gles2_init_params_window(
    const QRhiGles2InitParams *self) {
  return self->window;
}

//  writes the data member QWindow *QRhiGles2InitParams::window
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_gles2_init_params_set_window(
    QRhiGles2InitParams *self,
    QWindow *value) {
  self->window = value;
}

//  reads the data member QOpenGLContext *QRhiGles2InitParams::shareContext
extern "C" Q_DECL_EXPORT
QOpenGLContext *ritual_cute_rhi_gles2_init_params_share_context(
    const QRhiGles2InitParams *self) {
  return self->shareContext;
}

//  writes the data member QOpenGLContext *QRhiGles2InitParams::shareContext
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_gles2_init_params_set_share_context(
    QRhiGles2InitParams *self,
    QOpenGLContext *value) {
  self->shareContext = value;
}

//  static QOffscreenSurface *QRhiGles2InitParams::newFallbackSurface(const
//      QSurfaceFormat &format)
extern "C" Q_DECL_EXPORT
QOffscreenSurface *ritual_cute_rhi_gles2_init_params_new_fallback_surface(
    const QSurfaceFormat *format) {
  return QRhiGles2InitParams::newFallbackSurface(*format);
}

#endif  // QT_CONFIG(opengl)
