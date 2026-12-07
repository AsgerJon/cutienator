//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qrhigles2_p.h, Qt 6.12.0.
//  Edited by hand on 2026-12-05: defines, with Qt's own #ifndef lines of
//  qrhigles2.cpp, the constants of the code taken from Qt that Qt defines
//  for itself where the OpenGL headers lack them (GL_COMPUTE_SHADER, which
//  macOS's OpenGL lacks and toGlShaderType uses, among them). Kept as it
//  is when the generator runs again.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(opengl)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qrhigles2_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qrhigles2_p.h>
#include <QtGui/QOffscreenSurface>
#include <QtGui/QOpenGLContext>
#include <QtCore/qmap.h>
#include <QtGui/private/qguiapplication_p.h>
#include <QtGui/private/qopenglextensions_p.h>
#include <QtGui/private/qopenglprogrambinarycache_p.h>
#include <QtGui/private/qwindow_p.h>
#include <QtGui/qpa/qplatformopenglcontext.h>
#include <QtCore/qmath.h>
#include <limits>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  The constants Qt defines for itself where the OpenGL headers
//  lack them.
//  from src/gui/rhi/qrhigles2.cpp, line 353
#ifndef GL_COMPUTE_SHADER
#define GL_COMPUTE_SHADER                 0x91B9
#endif
//  from src/gui/rhi/qrhigles2.cpp, line 525
#ifndef GL_TESS_CONTROL_SHADER
#define GL_TESS_CONTROL_SHADER            0x8E88
#endif
//  from src/gui/rhi/qrhigles2.cpp, line 529
#ifndef GL_TESS_EVALUATION_SHADER
#define GL_TESS_EVALUATION_SHADER         0x8E87
#endif
//  from src/gui/rhi/qrhigles2.cpp, line 545
#ifndef GL_PATCHES
#define GL_PATCHES                        0x000E
#endif
//  from src/gui/rhi/qrhigles2.cpp, line 549
#ifndef GL_GEOMETRY_SHADER
#define GL_GEOMETRY_SHADER                0x8DD9
#endif

//  from src/gui/rhi/qrhigles2.cpp, line 3011, as local:qrhigles2.cpp:toGlTopology
static inline GLenum toGlTopology(QRhiGraphicsPipeline::Topology t)
{
    switch (t) {
    case QRhiGraphicsPipeline::Triangles:
        return GL_TRIANGLES;
    case QRhiGraphicsPipeline::TriangleStrip:
        return GL_TRIANGLE_STRIP;
    case QRhiGraphicsPipeline::TriangleFan:
        return GL_TRIANGLE_FAN;
    case QRhiGraphicsPipeline::Lines:
        return GL_LINES;
    case QRhiGraphicsPipeline::LineStrip:
        return GL_LINE_STRIP;
    case QRhiGraphicsPipeline::Points:
        return GL_POINTS;
    case QRhiGraphicsPipeline::Patches:
        return GL_PATCHES;
    default:
        Q_UNREACHABLE_RETURN(GL_TRIANGLES);
    }
}

//  from src/gui/rhi/qrhigles2.cpp, line 5408, as local:qrhigles2.cpp:isGraphicsStage
static inline bool isGraphicsStage(const QRhiShaderStage &shaderStage)
{
    const QRhiShaderStage::Type t = shaderStage.type();
    return t == QRhiShaderStage::Vertex
            || t == QRhiShaderStage::TessellationControl
            || t == QRhiShaderStage::TessellationEvaluation
            || t == QRhiShaderStage::Geometry
            || t == QRhiShaderStage::Fragment;
}

//  from src/gui/rhi/qrhigles2.cpp, line 6914, as _ZN22QGles2GraphicsPipeline7destroyEv
inline void QGles2GraphicsPipeline::destroy()
{
    if (!program)
        return;

    QRhiGles2::DeferredReleaseEntry e;
    e.type = QRhiGles2::DeferredReleaseEntry::Pipeline;

    e.pipeline.program = program;

    program = 0;
    uniforms.clear();
    samplers.clear();

    QRHI_RES_RHI(QRhiGles2);
    if (rhiD) {
        rhiD->releaseQueue.append(e);
        rhiD->unregisterResource(this);
    }
}

//  from src/gui/rhi/qrhigles2.cpp, line 6909, as _ZN22QGles2GraphicsPipelineD1Ev
inline QGles2GraphicsPipeline::~QGles2GraphicsPipeline()
{
    destroy();
}

//  from src/gui/rhi/qrhigles2.cpp, line 674, as local:qrhigles2.cpp:currentSurfaceForCurrentContext
static inline QSurface *currentSurfaceForCurrentContext(QOpenGLContext *ctx)
{
    static const bool doNotTrustCurrentContext =
        qEnvironmentVariableIntValue("QT_GL_BROKEN_CONTEXT_TRACKING") != 0;
    if (doNotTrustCurrentContext)
        return nullptr; // -> makeCurrent all the time -> may have perf. implications

    if (QOpenGLContext::currentContext() != ctx)
        return nullptr;

    QSurface *currentSurface = ctx->surface();
    if (!currentSurface)
        return nullptr;

    if (currentSurface->surfaceClass() == QSurface::Window && !currentSurface->surfaceHandle())
        return nullptr;

    return currentSurface;
}

//  from src/gui/rhi/qrhigles2.cpp, line 5388, as local:qrhigles2.cpp:toGlShaderType
static inline GLenum toGlShaderType(QRhiShaderStage::Type type)
{
    switch (type) {
    case QRhiShaderStage::Vertex:
        return GL_VERTEX_SHADER;
    case QRhiShaderStage::TessellationControl:
        return GL_TESS_CONTROL_SHADER;
    case QRhiShaderStage::TessellationEvaluation:
        return GL_TESS_EVALUATION_SHADER;
    case QRhiShaderStage::Geometry:
        return GL_GEOMETRY_SHADER;
    case QRhiShaderStage::Fragment:
        return GL_FRAGMENT_SHADER;
    case QRhiShaderStage::Compute:
        return GL_COMPUTE_SHADER;
    default:
        Q_UNREACHABLE_RETURN(GL_VERTEX_SHADER);
    }
}

//  from src/gui/rhi/qrhigles2.cpp, line 5728, as local:qrhigles2.cpp:toShaderStage
static inline QShader::Stage toShaderStage(QRhiShaderStage::Type type)
{
    switch (type) {
    case QRhiShaderStage::Vertex:
        return QShader::VertexStage;
    case QRhiShaderStage::TessellationControl:
        return QShader::TessellationControlStage;
    case QRhiShaderStage::TessellationEvaluation:
        return QShader::TessellationEvaluationStage;
    case QRhiShaderStage::Geometry:
        return QShader::GeometryStage;
    case QRhiShaderStage::Fragment:
        return QShader::FragmentStage;
    case QRhiShaderStage::Compute:
        return QShader::ComputeStage;
    default:
        Q_UNREACHABLE_RETURN(QShader::VertexStage);
    }
}
//  -----------------------------------------------------------------------

//  A QGles2GraphicsPipeline that Python can take functions over in. Every QGles2GraphicsPipeline
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQGles2GraphicsPipelineCall0)(const void *, int *);
typedef bool (*CuteQGles2GraphicsPipelineCall1)(const void *, int *);
typedef int (*CuteQGles2GraphicsPipelineCall2)(const void *, int *);
class CuteQGles2GraphicsPipeline : public QGles2GraphicsPipeline {
public:
  using QGles2GraphicsPipeline::QGles2GraphicsPipeline;
  void *taken[3] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN12QRhiResource7destroyEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QRhiGraphicsPipeline6createEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QRhiResource12resourceTypeEv")) {
      taken[2] = call;
      return true;
    }
    return false;
  }

  //  void QGles2GraphicsPipeline::destroy()
  void destroy() override {
    if (taken[0]) {
      int handled = 0;
      CuteQGles2GraphicsPipelineCall0 call = reinterpret_cast<CuteQGles2GraphicsPipelineCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    QGles2GraphicsPipeline::destroy();
  }

  //  bool QGles2GraphicsPipeline::create()
  bool create() override {
    if (taken[1]) {
      int handled = 0;
      CuteQGles2GraphicsPipelineCall1 call = reinterpret_cast<CuteQGles2GraphicsPipelineCall1>(taken[1]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QGles2GraphicsPipeline::create();
  }

  //  QRhiResource::Type QRhiGraphicsPipeline::resourceType() const
  QRhiResource::Type resourceType() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQGles2GraphicsPipelineCall2 call = reinterpret_cast<CuteQGles2GraphicsPipelineCall2>(taken[2]);
      int given = call(this, &handled);
      if (handled) return static_cast<QRhiResource::Type>(given);
    }
    return QRhiGraphicsPipeline::resourceType();
  }
};

//  QGles2GraphicsPipeline::~QGles2GraphicsPipeline()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QGles2GraphicsPipelineD1Ev(QGles2GraphicsPipeline *self) {
  delete self;
}

//  void QGles2GraphicsPipeline::destroy()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QGles2GraphicsPipeline7destroyEv(
    QGles2GraphicsPipeline *self) {
  self->destroy();
}

//  bool QGles2GraphicsPipeline::create()
extern "C" Q_DECL_EXPORT
bool ritual_ZN22QGles2GraphicsPipeline6createEv(
    QGles2GraphicsPipeline *self) {
  return self->create();
}

//  a Python function taken by a CuteQGles2GraphicsPipeline, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QGles2GraphicsPipeline(
    QGles2GraphicsPipeline *self,
    const char *key,
    void *call) {
  return static_cast<CuteQGles2GraphicsPipeline *>(self)->take(key, call);
}

//  void QGles2GraphicsPipeline::destroy()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN22QGles2GraphicsPipeline7destroyEv(
    QGles2GraphicsPipeline *self) {
  self->QGles2GraphicsPipeline::destroy();
}

#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(opengl)

//  reads the data member GLuint QGles2GraphicsPipeline::program
extern "C" Q_DECL_EXPORT
GLuint ritual_get_22QGles2GraphicsPipeline7program(
    QGles2GraphicsPipeline *self) {
  return self->program;
}

//  writes the data member GLuint QGles2GraphicsPipeline::program
extern "C" Q_DECL_EXPORT
void ritual_set_22QGles2GraphicsPipeline7program(
    QGles2GraphicsPipeline *self,
    GLuint value) {
  self->program = value;
}

//  reads the data member GLenum QGles2GraphicsPipeline::drawMode
extern "C" Q_DECL_EXPORT
GLenum ritual_get_22QGles2GraphicsPipeline8drawMode(
    QGles2GraphicsPipeline *self) {
  return self->drawMode;
}

//  writes the data member GLenum QGles2GraphicsPipeline::drawMode
extern "C" Q_DECL_EXPORT
void ritual_set_22QGles2GraphicsPipeline8drawMode(
    QGles2GraphicsPipeline *self,
    GLenum value) {
  self->drawMode = value;
}

//  reads the data member QRhiShaderResourceBindings *
//      QGles2GraphicsPipeline::currentSrb
extern "C" Q_DECL_EXPORT
QRhiShaderResourceBindings *ritual_get_22QGles2GraphicsPipeline10currentSrb(
    QGles2GraphicsPipeline *self) {
  return self->currentSrb;
}

//  writes the data member QRhiShaderResourceBindings *
//      QGles2GraphicsPipeline::currentSrb
extern "C" Q_DECL_EXPORT
void ritual_set_22QGles2GraphicsPipeline10currentSrb(
    QGles2GraphicsPipeline *self,
    QRhiShaderResourceBindings *value) {
  self->currentSrb = value;
}

//  reads the data member uint QGles2GraphicsPipeline::currentSrbGeneration
extern "C" Q_DECL_EXPORT
uint ritual_get_22QGles2GraphicsPipeline20currentSrbGeneration(
    QGles2GraphicsPipeline *self) {
  return self->currentSrbGeneration;
}

//  writes the data member uint QGles2GraphicsPipeline::currentSrbGeneration
extern "C" Q_DECL_EXPORT
void ritual_set_22QGles2GraphicsPipeline20currentSrbGeneration(
    QGles2GraphicsPipeline *self,
    uint value) {
  self->currentSrbGeneration = value;
}

//  reads the data member uint QGles2GraphicsPipeline::lastUsedInFrameNo
extern "C" Q_DECL_EXPORT
uint ritual_get_22QGles2GraphicsPipeline17lastUsedInFrameNo(
    QGles2GraphicsPipeline *self) {
  return self->lastUsedInFrameNo;
}

//  writes the data member uint QGles2GraphicsPipeline::lastUsedInFrameNo
extern "C" Q_DECL_EXPORT
void ritual_set_22QGles2GraphicsPipeline17lastUsedInFrameNo(
    QGles2GraphicsPipeline *self,
    uint value) {
  self->lastUsedInFrameNo = value;
}

//  reads the data member uint QGles2GraphicsPipeline::generation
extern "C" Q_DECL_EXPORT
uint ritual_get_22QGles2GraphicsPipeline10generation(
    QGles2GraphicsPipeline *self) {
  return self->generation;
}

//  writes the data member uint QGles2GraphicsPipeline::generation
extern "C" Q_DECL_EXPORT
void ritual_set_22QGles2GraphicsPipeline10generation(
    QGles2GraphicsPipeline *self,
    uint value) {
  self->generation = value;
}

#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(opengl)

//  the QMetaType of QGles2GraphicsPipeline, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGles2GraphicsPipeline() {
  return new QMetaType(QMetaType::fromType<QGles2GraphicsPipeline>());
}

#endif  // QT_CONFIG(opengl)
