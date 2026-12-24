//  Written by hand on 2026-12-24, whole, and kept by hand (the ledger's
//  P260): what Qt 3D needs to draw a scene, and does not look for.
//
//  Its renderer asks OpenGL without a look whether there is any, and walks
//  the frame graph of the QRenderSettings in every frame without a look
//  whether there is one: 'setActiveFrameGraph(nullptr)', and the removal of
//  the frame graph in use, which sets the same, end the program with the next
//  frame. So does a branch of it that draws and names no surface, as one that
//  draws into a texture: Qt makes a swap chain for it all the same.
#include <QtCore/qbytearray.h>
#include <QtCore/qobject.h>
#include <QtCore/qpointer.h>
#include <QtGui/qoffscreensurface.h>
#include <QtGui/qtguiglobal.h>
#include <QtGui/qwindow.h>
#if QT_CONFIG(opengl)
#include <QtGui/qopenglcontext.h>
#endif  // QT_CONFIG(opengl)
#include <Qt3DRender/qabstracttexture.h>
#include <Qt3DRender/qframegraphnode.h>
#include <Qt3DRender/qnodraw.h>
#include <Qt3DRender/qrendersettings.h>
#include <Qt3DRender/qrendersurfaceselector.h>
#include <Qt3DCore/private/qnode_p.h>

static bool cuteHasOpenGL() {
#if QT_CONFIG(opengl)
  if (QOpenGLContext::currentContext()) return true;
  QOffscreenSurface surface;
  surface.create();
  QOpenGLContext context;
  return context.create() && context.makeCurrent(&surface);
#else
  return false;
#endif  // QT_CONFIG(opengl)
}

//  The answer 'yes' is kept, as OpenGL does not go away.
extern "C" Q_DECL_EXPORT
bool ritual_cute_3d_has_opengl() {
  static bool found = false;
  if (!found) found = cuteHasOpenGL();
  return found;
}

//  Whether the renderer Qt 3D is about to start finds what it draws by, or
//  goes on without: read as Qt reads it, from the two variables of the
//  environment that choose. That of a Qt3DWindow, 'rhi', reads what it made
//  without a look; the other one draws nothing where it finds no OpenGL.
extern "C" Q_DECL_EXPORT
bool ritual_cute_3d_can_draw() {
  if (qgetenv("QT3D_RENDERER") != "rhi") return true;
  const QByteArray api = qgetenv("QSG_RHI_BACKEND").toLower();
  if (api == "null") return true;
#if defined(Q_OS_WIN) || defined(Q_OS_MACOS) || defined(Q_OS_IOS)
  //  Direct3D or Metal, which these systems always have.
  if (api != "opengl" && api != "gl" && api != "gles2") return true;
#else
  if (api == "vulkan") return true;
#endif
  return ritual_cute_3d_has_opengl();
}

//  Whether what draws has a texture format. Qt's renderer of a Qt3DWindow, which
//  that one chooses by the variable, turns a format into one of QRhi by a list,
//  and goes around for ever over one that is not in it. 'now' asks for the
//  renderer chosen by now, and otherwise for that one.
extern "C" Q_DECL_EXPORT
bool ritual_cute_3d_format_fits(int format, bool now) {
  using Texture = Qt3DRender::QAbstractTexture;
  if (now && qgetenv("QT3D_RENDERER") != "rhi") return true;
  switch (static_cast<Texture::TextureFormat>(format)) {
  case Texture::NoFormat:
  case Texture::Automatic:
  case Texture::RGBA8_UNorm:
  case Texture::RGBAFormat:
  case Texture::SRGB8_Alpha8:
  case Texture::SRGB8:
  case Texture::R8_UNorm:
  case Texture::R16_UNorm:
  case Texture::RGBA16F:
  case Texture::RGBA32F:
  case Texture::R16F:
  case Texture::R32F:
  case Texture::D16:
  case Texture::D24:
  case Texture::D24S8:
  case Texture::D32F:
  case Texture::RGB_DXT1:
  case Texture::RGBA_DXT1:
  case Texture::RGBA_DXT3:
  case Texture::RGBA_DXT5:
  case Texture::RGB8_ETC2:
  case Texture::SRGB8_ETC2:
  case Texture::RGB8_PunchThrough_Alpha1_ETC2:
  case Texture::SRGB8_PunchThrough_Alpha1_ETC2:
  case Texture::RGBA8_ETC2_EAC:
  case Texture::DepthFormat:
    return true;
  default:
    return false;
  }
}

//  The frame graph of settings that have none: Qt walks it and draws nothing.
class CuteDrawsNothing : public Qt3DRender::QNoDraw {
public:
  using Qt3DRender::QNoDraw::QNoDraw;
};

//  The surface of whatever names none. Qt takes the one nearest to the leaf
//  that draws, so this one stands above the whole frame graph.
class CuteSurfaceOfWindow : public Qt3DRender::QRenderSurfaceSelector {
public:
  using Qt3DRender::QRenderSurfaceSelector::QRenderSurfaceSelector;
};

static void cutePutUnderSurface(
    Qt3DRender::QFrameGraphNode *node, QWindow *window) {
  if (!window || dynamic_cast<CuteDrawsNothing *>(node)) return;
  for (;;) {
    if (dynamic_cast<CuteSurfaceOfWindow *>(node)) return;
    auto *above = qobject_cast<Qt3DRender::QFrameGraphNode *>(
        node->parentNode());
    if (!above) break;
    node = above;
  }
  auto *surface = new CuteSurfaceOfWindow(node->parentNode());
  surface->setSurface(window);
  node->setParent(surface);
}

//  A frame graph hangs on a node of the program, or on none, and then Qt has
//  the settings hold it. Where that node is no part of the scene that is
//  drawn, the engine knows nothing of the frame graph and reads it all the
//  same: the settings hold it then too.
static void cuteBringIntoScene(void *address) {
  auto *settings = static_cast<Qt3DRender::QRenderSettings *>(address);
  Qt3DCore::QNode *node = settings->activeFrameGraph();
  const auto *scene = Qt3DCore::QNodePrivate::get(settings)->m_scene;
  if (!node || !scene || Qt3DCore::QNodePrivate::get(node)->m_scene == scene)
    return;
  while (qobject_cast<Qt3DRender::QFrameGraphNode *>(node->parentNode()))
    node = node->parentNode();
  node->setParent(settings);
}

//  Where that is, for the window, which asks for it as it is shown first.
extern "C" Q_DECL_EXPORT
void *ritual_cute_frame_graph_bringer() {
  return reinterpret_cast<void *>(&cuteBringIntoScene);
}

//  Has the settings hold that one whenever they would hold none, and a
//  surface above any other, the window, where they are those of one.
extern "C" Q_DECL_EXPORT
void ritual_cute_frame_graph_always(
    Qt3DRender::QRenderSettings *settings, QWindow *window) {
  QPointer<CuteDrawsNothing> nothing;
  const auto fill = [settings, window, nothing](
      Qt3DRender::QFrameGraphNode *node) mutable {
    if (node) {
      cutePutUnderSurface(node, window);
      cuteBringIntoScene(settings);
      return;
    }
    if (!nothing) nothing = new CuteDrawsNothing(settings);
    settings->setActiveFrameGraph(nothing);
  };
  QObject::connect(
      settings, &Qt3DRender::QRenderSettings::activeFrameGraphChanged,
      settings, fill);
  if (!settings->activeFrameGraph()) {
    auto *first = new CuteDrawsNothing(settings);
    settings->setActiveFrameGraph(first);
  } else {
    cutePutUnderSurface(settings->activeFrameGraph(), window);
  }
}

//  What a program is told the frame graph is: none where it is that one.
extern "C" Q_DECL_EXPORT
Qt3DRender::QFrameGraphNode *ritual_cute_frame_graph_told(
    Qt3DRender::QFrameGraphNode *node) {
  return dynamic_cast<CuteDrawsNothing *>(node) ? nullptr : node;
}
