//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qopenglcontext_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25: the rituals of
//  toggleMakeCurrentTracker and cleanMakeCurrentTracker are taken
//  out, as they use static members (makeCurrentTracker and its
//  mutex) that Qt's library does not offer (undefined reference).
//  Kept as it is when the generator runs again.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(opengl)
#if !defined(QT_NO_OPENGL)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/qopenglcontext.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qopenglcontext_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QOpenGLContext *QOpenGLContextPrivate::q_func()
extern "C" Q_DECL_EXPORT
QOpenGLContext *ritual_ZN21QOpenGLContextPrivate6q_funcEv(
    QOpenGLContextPrivate *self) {
  return self->q_func();
}

//  const QOpenGLContext *QOpenGLContextPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QOpenGLContext *ritual_ZNK21QOpenGLContextPrivate6q_funcEv(
    const QOpenGLContextPrivate *self) {
  return self->q_func();
}

//  QOpenGLContextPrivate::QOpenGLContextPrivate()
extern "C" Q_DECL_EXPORT
QOpenGLContextPrivate *ritual_ZN21QOpenGLContextPrivateC1Ev() {
  return new QOpenGLContextPrivate();
}

//  QOpenGLContextPrivate::~QOpenGLContextPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QOpenGLContextPrivateD1Ev(QOpenGLContextPrivate *self) {
  delete self;
}

//  void QOpenGLContextPrivate::adopt(QPlatformOpenGLContext *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QOpenGLContextPrivate5adoptEP22QPlatformOpenGLContext(
    QOpenGLContextPrivate *self,
    QPlatformOpenGLContext *a0) {
  self->adopt(a0);
}

//  QOpenGLContext *QOpenGLContextPrivate::setCurrentContext(QOpenGLContext
//      *context)
extern "C" Q_DECL_EXPORT
QOpenGLContext *ritual_ZN21QOpenGLContextPrivate17setCurrentContextEP14QOpenGLContext(
    QOpenGLContext *context) {
  return QOpenGLContextPrivate::setCurrentContext(context);
}

//  int QOpenGLContextPrivate::maxTextureSize()
extern "C" Q_DECL_EXPORT
int ritual_ZN21QOpenGLContextPrivate14maxTextureSizeEv(
    QOpenGLContextPrivate *self) {
  return self->maxTextureSize();
}

//  QOpenGLContextPrivate *QOpenGLContextPrivate::get(QOpenGLContext
//      *context)
extern "C" Q_DECL_EXPORT
QOpenGLContextPrivate *ritual_ZN21QOpenGLContextPrivate3getEP14QOpenGLContext(
    QOpenGLContext *context) {
  return QOpenGLContextPrivate::get(context);
}

//  void QOpenGLContextPrivate::_q_screenDestroyed(QObject *object)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QOpenGLContextPrivate18_q_screenDestroyedEP7QObject(
    QOpenGLContextPrivate *self,
    QObject *object) {
  self->_q_screenDestroyed(object);
}

#endif  // !defined(QT_NO_OPENGL)
#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(opengl)
#if !defined(QT_NO_OPENGL)
#include <QtGui/qsurfaceformat.h>

//  reads the data member QSurfaceFormat
//      QOpenGLContextPrivate::requestedFormat
extern "C" Q_DECL_EXPORT
QSurfaceFormat *ritual_get_21QOpenGLContextPrivate15requestedFormat(
    QOpenGLContextPrivate *self) {
  return &self->requestedFormat;
}

//  writes the data member QSurfaceFormat
//      QOpenGLContextPrivate::requestedFormat
extern "C" Q_DECL_EXPORT
void ritual_set_21QOpenGLContextPrivate15requestedFormat(
    QOpenGLContextPrivate *self,
    const QSurfaceFormat *value) {
  self->requestedFormat = *value;
}

//  reads the data member QPlatformOpenGLContext *
//      QOpenGLContextPrivate::platformGLContext
extern "C" Q_DECL_EXPORT
QPlatformOpenGLContext *ritual_get_21QOpenGLContextPrivate17platformGLContext(
    QOpenGLContextPrivate *self) {
  return self->platformGLContext;
}

//  writes the data member QPlatformOpenGLContext *
//      QOpenGLContextPrivate::platformGLContext
extern "C" Q_DECL_EXPORT
void ritual_set_21QOpenGLContextPrivate17platformGLContext(
    QOpenGLContextPrivate *self,
    QPlatformOpenGLContext *value) {
  self->platformGLContext = value;
}

//  reads the data member QOpenGLContext *
//      QOpenGLContextPrivate::shareContext
extern "C" Q_DECL_EXPORT
QOpenGLContext *ritual_get_21QOpenGLContextPrivate12shareContext(
    QOpenGLContextPrivate *self) {
  return self->shareContext;
}

//  writes the data member QOpenGLContext *
//      QOpenGLContextPrivate::shareContext
extern "C" Q_DECL_EXPORT
void ritual_set_21QOpenGLContextPrivate12shareContext(
    QOpenGLContextPrivate *self,
    QOpenGLContext *value) {
  self->shareContext = value;
}

//  reads the data member QOpenGLContextGroup *
//      QOpenGLContextPrivate::shareGroup
extern "C" Q_DECL_EXPORT
QOpenGLContextGroup *ritual_get_21QOpenGLContextPrivate10shareGroup(
    QOpenGLContextPrivate *self) {
  return self->shareGroup;
}

//  writes the data member QOpenGLContextGroup *
//      QOpenGLContextPrivate::shareGroup
extern "C" Q_DECL_EXPORT
void ritual_set_21QOpenGLContextPrivate10shareGroup(
    QOpenGLContextPrivate *self,
    QOpenGLContextGroup *value) {
  self->shareGroup = value;
}

//  reads the data member QScreen * QOpenGLContextPrivate::screen
extern "C" Q_DECL_EXPORT
QScreen *ritual_get_21QOpenGLContextPrivate6screen(
    QOpenGLContextPrivate *self) {
  return self->screen;
}

//  writes the data member QScreen * QOpenGLContextPrivate::screen
extern "C" Q_DECL_EXPORT
void ritual_set_21QOpenGLContextPrivate6screen(
    QOpenGLContextPrivate *self,
    QScreen *value) {
  self->screen = value;
}

//  reads the data member QSurface * QOpenGLContextPrivate::surface
extern "C" Q_DECL_EXPORT
QSurface *ritual_get_21QOpenGLContextPrivate7surface(
    QOpenGLContextPrivate *self) {
  return self->surface;
}

//  writes the data member QSurface * QOpenGLContextPrivate::surface
extern "C" Q_DECL_EXPORT
void ritual_set_21QOpenGLContextPrivate7surface(
    QOpenGLContextPrivate *self,
    QSurface *value) {
  self->surface = value;
}

//  reads the data member QOpenGLFunctions * QOpenGLContextPrivate::functions
extern "C" Q_DECL_EXPORT
QOpenGLFunctions *ritual_get_21QOpenGLContextPrivate9functions(
    QOpenGLContextPrivate *self) {
  return self->functions;
}

//  writes the data member QOpenGLFunctions *
//      QOpenGLContextPrivate::functions
extern "C" Q_DECL_EXPORT
void ritual_set_21QOpenGLContextPrivate9functions(
    QOpenGLContextPrivate *self,
    QOpenGLFunctions *value) {
  self->functions = value;
}

//  reads the data member QOpenGLTextureHelper *
//      QOpenGLContextPrivate::textureFunctions
extern "C" Q_DECL_EXPORT
QOpenGLTextureHelper *ritual_get_21QOpenGLContextPrivate16textureFunctions(
    QOpenGLContextPrivate *self) {
  return self->textureFunctions;
}

//  writes the data member QOpenGLTextureHelper *
//      QOpenGLContextPrivate::textureFunctions
extern "C" Q_DECL_EXPORT
void ritual_set_21QOpenGLContextPrivate16textureFunctions(
    QOpenGLContextPrivate *self,
    QOpenGLTextureHelper *value) {
  self->textureFunctions = value;
}

//  reads the data member QOpenGLContextVersionFunctionHelper *
//      QOpenGLContextPrivate::versionFunctions
extern "C" Q_DECL_EXPORT
QOpenGLContextVersionFunctionHelper *ritual_get_21QOpenGLContextPrivate16versionFunctions(
    QOpenGLContextPrivate *self) {
  return self->versionFunctions;
}

//  writes the data member QOpenGLContextVersionFunctionHelper *
//      QOpenGLContextPrivate::versionFunctions
extern "C" Q_DECL_EXPORT
void ritual_set_21QOpenGLContextPrivate16versionFunctions(
    QOpenGLContextPrivate *self,
    QOpenGLContextVersionFunctionHelper *value) {
  self->versionFunctions = value;
}

//  reads the data member QOpenGLVertexArrayObjectHelper *
//      QOpenGLContextPrivate::vaoHelper
extern "C" Q_DECL_EXPORT
QOpenGLVertexArrayObjectHelper *ritual_get_21QOpenGLContextPrivate9vaoHelper(
    QOpenGLContextPrivate *self) {
  return self->vaoHelper;
}

//  writes the data member QOpenGLVertexArrayObjectHelper *
//      QOpenGLContextPrivate::vaoHelper
extern "C" Q_DECL_EXPORT
void ritual_set_21QOpenGLContextPrivate9vaoHelper(
    QOpenGLContextPrivate *self,
    QOpenGLVertexArrayObjectHelper *value) {
  self->vaoHelper = value;
}

//  reads the data member QOpenGLVertexArrayObjectHelperDestroyCallback_t
//      QOpenGLContextPrivate::vaoHelperDestroyCallback
extern "C" Q_DECL_EXPORT
void *ritual_get_21QOpenGLContextPrivate24vaoHelperDestroyCallback(
    QOpenGLContextPrivate *self) {
  return reinterpret_cast<void *>(self->vaoHelperDestroyCallback);
}

//  writes the data member QOpenGLVertexArrayObjectHelperDestroyCallback_t
//      QOpenGLContextPrivate::vaoHelperDestroyCallback
extern "C" Q_DECL_EXPORT
void ritual_set_21QOpenGLContextPrivate24vaoHelperDestroyCallback(
    QOpenGLContextPrivate *self,
    void *value) {
  self->vaoHelperDestroyCallback = reinterpret_cast<QOpenGLContextPrivate::QOpenGLVertexArrayObjectHelperDestroyCallback_t>(value);
}

//  reads the data member GLint QOpenGLContextPrivate::max_texture_size
extern "C" Q_DECL_EXPORT
GLint ritual_get_21QOpenGLContextPrivate16max_texture_size(
    QOpenGLContextPrivate *self) {
  return self->max_texture_size;
}

//  writes the data member GLint QOpenGLContextPrivate::max_texture_size
extern "C" Q_DECL_EXPORT
void ritual_set_21QOpenGLContextPrivate16max_texture_size(
    QOpenGLContextPrivate *self,
    GLint value) {
  self->max_texture_size = value;
}

//  reads the data member bool
//      QOpenGLContextPrivate::workaround_brokenFBOReadBack
extern "C" Q_DECL_EXPORT
bool ritual_get_21QOpenGLContextPrivate28workaround_brokenFBOReadBack(
    QOpenGLContextPrivate *self) {
  return self->workaround_brokenFBOReadBack;
}

//  writes the data member bool
//      QOpenGLContextPrivate::workaround_brokenFBOReadBack
extern "C" Q_DECL_EXPORT
void ritual_set_21QOpenGLContextPrivate28workaround_brokenFBOReadBack(
    QOpenGLContextPrivate *self,
    bool value) {
  self->workaround_brokenFBOReadBack = value;
}

//  reads the data member bool
//      QOpenGLContextPrivate::workaround_brokenTexSubImage
extern "C" Q_DECL_EXPORT
bool ritual_get_21QOpenGLContextPrivate28workaround_brokenTexSubImage(
    QOpenGLContextPrivate *self) {
  return self->workaround_brokenTexSubImage;
}

//  writes the data member bool
//      QOpenGLContextPrivate::workaround_brokenTexSubImage
extern "C" Q_DECL_EXPORT
void ritual_set_21QOpenGLContextPrivate28workaround_brokenTexSubImage(
    QOpenGLContextPrivate *self,
    bool value) {
  self->workaround_brokenTexSubImage = value;
}

//  reads the data member bool
//      QOpenGLContextPrivate::workaround_missingPrecisionQualifiers
extern "C" Q_DECL_EXPORT
bool ritual_get_21QOpenGLContextPrivate37workaround_missingPrecisionQualifiers(
    QOpenGLContextPrivate *self) {
  return self->workaround_missingPrecisionQualifiers;
}

//  writes the data member bool
//      QOpenGLContextPrivate::workaround_missingPrecisionQualifiers
extern "C" Q_DECL_EXPORT
void ritual_set_21QOpenGLContextPrivate37workaround_missingPrecisionQualifiers(
    QOpenGLContextPrivate *self,
    bool value) {
  self->workaround_missingPrecisionQualifiers = value;
}

//  reads the data member QPaintEngineEx *
//      QOpenGLContextPrivate::active_engine
extern "C" Q_DECL_EXPORT
QPaintEngineEx *ritual_get_21QOpenGLContextPrivate13active_engine(
    QOpenGLContextPrivate *self) {
  return self->active_engine;
}

//  writes the data member QPaintEngineEx *
//      QOpenGLContextPrivate::active_engine
extern "C" Q_DECL_EXPORT
void ritual_set_21QOpenGLContextPrivate13active_engine(
    QOpenGLContextPrivate *self,
    QPaintEngineEx *value) {
  self->active_engine = value;
}

//  reads the data member bool QOpenGLContextPrivate::qgl_current_fbo_invalid
extern "C" Q_DECL_EXPORT
bool ritual_get_21QOpenGLContextPrivate23qgl_current_fbo_invalid(
    QOpenGLContextPrivate *self) {
  return self->qgl_current_fbo_invalid;
}

//  writes the data member bool
//      QOpenGLContextPrivate::qgl_current_fbo_invalid
extern "C" Q_DECL_EXPORT
void ritual_set_21QOpenGLContextPrivate23qgl_current_fbo_invalid(
    QOpenGLContextPrivate *self,
    bool value) {
  self->qgl_current_fbo_invalid = value;
}

//  reads the data member QOpenGLFramebufferObject *
//      QOpenGLContextPrivate::qgl_current_fbo
extern "C" Q_DECL_EXPORT
QOpenGLFramebufferObject *ritual_get_21QOpenGLContextPrivate15qgl_current_fbo(
    QOpenGLContextPrivate *self) {
  return self->qgl_current_fbo;
}

//  writes the data member QOpenGLFramebufferObject *
//      QOpenGLContextPrivate::qgl_current_fbo
extern "C" Q_DECL_EXPORT
void ritual_set_21QOpenGLContextPrivate15qgl_current_fbo(
    QOpenGLContextPrivate *self,
    QOpenGLFramebufferObject *value) {
  self->qgl_current_fbo = value;
}

//  reads the data member GLuint QOpenGLContextPrivate::defaultFboRedirect
extern "C" Q_DECL_EXPORT
GLuint ritual_get_21QOpenGLContextPrivate18defaultFboRedirect(
    QOpenGLContextPrivate *self) {
  return self->defaultFboRedirect;
}

//  writes the data member GLuint QOpenGLContextPrivate::defaultFboRedirect
extern "C" Q_DECL_EXPORT
void ritual_set_21QOpenGLContextPrivate18defaultFboRedirect(
    QOpenGLContextPrivate *self,
    GLuint value) {
  self->defaultFboRedirect = value;
}

#endif  // !defined(QT_NO_OPENGL)
#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qbytearray.h>
#include <QtCore/qlist.h>

#if QT_CONFIG(opengl)
#if !defined(QT_NO_OPENGL)

//  reads the data member QSet<QByteArray>
//      QOpenGLContextPrivate::extensionNames
extern "C" Q_DECL_EXPORT
QSet<QByteArray> *ritual_get_21QOpenGLContextPrivate14extensionNames(
    QOpenGLContextPrivate *self) {
  return &self->extensionNames;
}

//  writes the data member QSet<QByteArray>
//      QOpenGLContextPrivate::extensionNames
extern "C" Q_DECL_EXPORT
void ritual_set_21QOpenGLContextPrivate14extensionNames(
    QOpenGLContextPrivate *self,
    const QSet<QByteArray> *value) {
  self->extensionNames = *value;
}

#endif  // !defined(QT_NO_OPENGL)
#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(opengl)
#if !defined(QT_NO_OPENGL)

//  the QMetaType of QOpenGLContextPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpenGLContextPrivate() {
  return new QMetaType(QMetaType::fromType<QOpenGLContextPrivate>());
}

#endif  // !defined(QT_NO_OPENGL)
#endif  // QT_CONFIG(opengl)
