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
#include <QtCore/qlist.h>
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
#include <memory>
#include <utility>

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
//  One that is on its way out of the scene is in it for some frames more,
//  below no node of it; see 'cute_components_leave.cpp' of Qt3DCore.
static const Qt3DCore::QNode *cuteTopOf(const Qt3DCore::QNode *node) {
  while (node->parentNode()) node = node->parentNode();
  return node;
}

static void cuteBringIntoScene(void *address) {
  auto *settings = static_cast<Qt3DRender::QRenderSettings *>(address);
  Qt3DCore::QNode *node = settings->activeFrameGraph();
  const auto *scene = Qt3DCore::QNodePrivate::get(settings)->m_scene;
  if (!node || !scene) return;
  const auto *own = Qt3DCore::QNodePrivate::get(node)->m_scene;
  if (own == scene && cuteTopOf(node) == cuteTopOf(settings)) return;
  if (own && own != scene) {
    //  The other scene goes on drawing by it.
    settings->setActiveFrameGraph(nullptr);
    return;
  }
  while (qobject_cast<Qt3DRender::QFrameGraphNode *>(node->parentNode()))
    node = node->parentNode();
  node->setParent(settings);
}

//  The way from the frame graph some settings draw by to the top of the
//  scene. By hand on 2026-12-24 (the ledger's P272): where the frame graph,
//  or a node it hangs on, is given another parent, as by 'setParent(None)',
//  it may have left the scene, and the settings hold it from then on.
struct CuteWayUp {
  Qt3DRender::QRenderSettings *settings;
  QList<QMetaObject::Connection> links;
  bool moving = false;
};

static void cuteWatchWayUp(const std::shared_ptr<CuteWayUp> &way) {
  for (const auto &link : std::as_const(way->links))
    QObject::disconnect(link);
  way->links.clear();
  Qt3DCore::QNode *node = way->settings->activeFrameGraph();
  for (; node; node = node->parentNode())
    way->links.append(QObject::connect(
        node, &Qt3DCore::QNode::parentChanged, way->settings, [way] {
          if (way->moving) return;
          way->moving = true;
          cuteBringIntoScene(way->settings);
          way->moving = false;
          cuteWatchWayUp(way);
        }));
}

//  Whether a frame graph is in another scene than the settings are in, that
//  of another window: one node is in one scene alone. By hand on 2026-12-24
//  (the ledger's P272).
extern "C" Q_DECL_EXPORT
bool ritual_cute_frame_graph_elsewhere(
    Qt3DRender::QRenderSettings *settings,
    Qt3DRender::QFrameGraphNode *node) {
  const auto *here = Qt3DCore::QNodePrivate::get(settings)->m_scene;
  const auto *there = Qt3DCore::QNodePrivate::get(node)->m_scene;
  return here && there && here != there;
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
  const auto way = std::make_shared<CuteWayUp>(CuteWayUp{settings, {}});
  const auto fill = [settings, window, nothing, way]() mutable {
    //  What they have, whatever a program says as it emits the signal
    //  itself.
    Qt3DRender::QFrameGraphNode *node = settings->activeFrameGraph();
    if (!node) {
      if (!nothing) nothing = new CuteDrawsNothing(settings);
      node = nothing;
      //  A program that heard of changes was handed that one. By hand on
      //  2026-12-26 (the ledger's P333).
      const QSignalBlocker quiet(settings);
      settings->setActiveFrameGraph(node);
      Qt3DCore::QNodePrivate::get(settings)->update();
    }
    cutePutUnderSurface(node, window);
    cuteBringIntoScene(settings);
    cuteWatchWayUp(way);
  };
  QObject::connect(
      settings, &Qt3DRender::QRenderSettings::activeFrameGraphChanged,
      settings, fill);
  //  Qt 3D reads the settings of a scene from every QRenderSettings in it
  //  into one place. One that goes, or is taken out of the scene, left its
  //  frame graph there, which went with it: those that stay are read once
  //  more. By hand on 2026-12-24 (the ledger's P272).
  const auto holder = std::make_shared<QPointer<Qt3DCore::QNode>>(
      settings->parentNode());
  const auto leave = [settings, holder] {
    Qt3DCore::QNode *top = *holder;
    *holder = settings->parentNode();
    if (!top) return;
    while (top->parentNode()) top = top->parentNode();
    for (auto *other : top->findChildren<Qt3DRender::QRenderSettings *>())
      if (other != settings) Qt3DCore::QNodePrivate::get(other)->update();
  };
  QObject::connect(
      settings, &Qt3DCore::QNode::parentChanged, settings, leave);
  QObject::connect(settings, &Qt3DCore::QNode::nodeDestroyed, leave);
  if (!settings->activeFrameGraph()) {
    auto *first = new CuteDrawsNothing(settings);
    settings->setActiveFrameGraph(first);
  } else {
    cutePutUnderSurface(settings->activeFrameGraph(), window);
  }
  cuteWatchWayUp(way);
}

//  What a program is told the frame graph is: none where it is that one.
extern "C" Q_DECL_EXPORT
Qt3DRender::QFrameGraphNode *ritual_cute_frame_graph_told(
    Qt3DRender::QFrameGraphNode *node) {
  return dynamic_cast<CuteDrawsNothing *>(node) ? nullptr : node;
}
