//  Written by hand on 2026-12-15, on his order of 2026-12-14: the rituals of
//  QRhiGles2NativeHandles, a struct: the OpenGL context a QRhi draws with.
//  Qt declares it in 'rhi/qrhi_platform.h', which 'rhi/qrhi.h' brings in,
//  gives its objects in 'QRhi::nativeHandles' and takes them in
//  'QRhi::create'. Its one data member is read and written by rituals of its
//  own. The dev tooling writes no ritual file for a class of that folder.
#include <QtGui/rhi/qrhi.h>

#if QT_CONFIG(opengl)
#include <QtGui/qopenglcontext.h>

//  QRhiGles2NativeHandles::QRhiGles2NativeHandles(), which the compiler
//      writes
extern "C" Q_DECL_EXPORT
QRhiGles2NativeHandles *ritual_cute_rhi_gles2_native_handles_new() {
  return new QRhiGles2NativeHandles();
}

//  QRhiGles2NativeHandles::QRhiGles2NativeHandles(const
//      QRhiGles2NativeHandles &other), which the compiler writes
extern "C" Q_DECL_EXPORT
QRhiGles2NativeHandles *ritual_cute_rhi_gles2_native_handles_copy(
    const QRhiGles2NativeHandles *other) {
  return new QRhiGles2NativeHandles(*other);
}

//  QRhiGles2NativeHandles::~QRhiGles2NativeHandles(), which the compiler
//      writes
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_gles2_native_handles_drop(
    QRhiGles2NativeHandles *self) {
  delete self;
}

//  reads the data member QOpenGLContext *QRhiGles2NativeHandles::context
extern "C" Q_DECL_EXPORT
QOpenGLContext *ritual_cute_rhi_gles2_native_handles_context(
    const QRhiGles2NativeHandles *self) {
  return self->context;
}

//  writes the data member QOpenGLContext *QRhiGles2NativeHandles::context
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_gles2_native_handles_set_context(
    QRhiGles2NativeHandles *self,
    QOpenGLContext *value) {
  self->context = value;
}

#endif  // QT_CONFIG(opengl)
