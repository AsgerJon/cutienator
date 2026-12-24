//  Written by hand on 2026-12-24, whole, and kept by hand (the ledger's
//  P260): whether a graph can be made with a format.
//
//  The graphs of QtDataVisualization call functions of OpenGL 2.1, through
//  addresses a context of the core profile does not have, and do not look:
//  the constructor of a Q3DBars or Q3DScatter ends the program there, and a
//  Q3DSurface as it is shown.
#include <QtGui/qoffscreensurface.h>
#include <QtGui/qopenglcontext.h>
#include <QtGui/qsurfaceformat.h>
#include <QtOpenGL/qopenglfunctions_2_1.h>

//  Says so by a context of its own, made as the graph makes its own: with
//  the format handed over, or with one that asks for nothing. Where there is
//  no OpenGL at all the answer is 'yes', as the graph finds that by itself.
extern "C" Q_DECL_EXPORT
bool ritual_cute_graph_can_draw(const QSurfaceFormat *format) {
#if QT_CONFIG(opengles2)
  Q_UNUSED(format);
  return true;
#else
  QSurfaceFormat wanted;
  if (format) {
    wanted = *format;
    wanted.setRenderableType(QSurfaceFormat::DefaultRenderableType);
  }
  QOpenGLContext *before = QOpenGLContext::currentContext();
  QSurface *surfaceBefore = before ? before->surface() : nullptr;
  bool can = true;
  {
    QOffscreenSurface surface;
    surface.setFormat(wanted);
    surface.create();
    QOpenGLContext context;
    context.setFormat(wanted);
    if (context.create() && context.makeCurrent(&surface)) {
      if (!context.isOpenGLES()) {
        QOpenGLFunctions_2_1 functions;
        can = functions.initializeOpenGLFunctions();
      }
      context.doneCurrent();
    }
  }
  if (before && surfaceBefore) before->makeCurrent(surfaceBefore);
  return can;
#endif  // QT_CONFIG(opengles2)
}
