//  Written by hand on 2026-12-22, whole, and kept by hand (the ledger's
//  P197): how a program draws into a 3D scene of Qt Quick 3D. Qt declares
//  these classes in the folder 'ssg' of QtQuick3DRuntimeRender, "part of the
//  QtQuick3D API, with limited compatibility guarantees". Here are the
//  rituals of QSSGRenderGraphObject, QSSGRenderExtension,
//  QSSGRenderTextureProviderExtension, QSSGFrameData, QSSGRenderHelpers,
//  QSSGModelHelpers, QSSGCameraHelpers and QSSGRenderExtensionHelpers. One
//  file holds them all, as they share what is known of the frame Qt is
//  drawing.
//
//  An id of Qt Quick 3D is the address of an object of the scene, which Qt
//  reads without a look. So each id is looked for first: among the nodes of
//  the layer Qt is drawing, or by the object of the program it was asked of;
//  see 'cuteTypeAt'.
//
//  Changed by hand on 2026-12-22 (the ledger's P203): the textures
//  registered are noted for each window they are registered in, and taken
//  back before the context of the window goes ('CuteResult'); a model Qt
//  does not draw is told from the others ('ritual_cute_render_is_drawn').
#include <QtQuick3DRuntimeRender/ssg/qssgrenderextensions.h>
#include <QtQuick3DRuntimeRender/ssg/qssgrenderhelpers.h>
#include <QtQuick3DRuntimeRender/ssg/qssgrendergraphobject.h>
#include <QtQuick3DRuntimeRender/ssg/qssgrendercontextcore.h>
#include <QtQuick3DRuntimeRender/ssg/qssgrhicontext.h>
#include <QtCore/qlist.h>
#include <QtCore/qthread.h>
#include <QtGui/qguiapplication.h>
#include <QtGui/qmatrix4x4.h>
#include <QtQuick/qquickwindow.h>
#include <algorithm>
#include <atomic>
#include <cstring>
#include <deque>
#include <mutex>
#include <new>
#include <set>
#include <unordered_map>
#include <unordered_set>
#include <utility>
#include <vector>

typedef unsigned long long CuteId;

//  The camera an extension prepared a slot of its with, and the slot Qt was
//  given for the two; see 'cuteSlotOf'.
struct CuteCameraSlot {
  unsigned int asked;
  CuteId camera;
  unsigned int given;
};

//  The texture registered as what an extension draws, in one window: the
//  frame data it was registered with, by which it is taken back, the QRhi
//  and the thread of the window, and the window. Null stands for a window
//  that is not known; see 'cuteFindWindow'.
struct CuteResult {
  const void *extension;
  QSSGFrameData data;
  const QRhiTexture *texture;
  const QRhi *rhi;
  const QThread *thread;
  const QQuickWindow *window;
};

//  What is known of the extensions Python made, by their addresses: the
//  thread each was given to Qt on, null until then, the slots of its cameras
//  and the textures registered for it. And the windows that tell when their
//  context goes. Never removed: Qt may delete the last extension after
//  everything else.
struct CuteExtensions {
  std::mutex mutex;
  std::unordered_map<const void *, const QThread *> there;
  std::unordered_map<const void *, std::vector<CuteCameraSlot>> cameras;
  std::vector<CuteResult> results;
  std::unordered_set<const QQuickWindow *> watched;
  std::atomic<bool> over{false};
};

static CuteExtensions &cuteExtensions() {
  static CuteExtensions *all = new CuteExtensions;
  return *all;
}

//  The frame data Qt has handed an extension of this thread right now, and
//  the nodes of its layer, read once in each call and only when an id is
//  looked for: no node is removed while Qt is in that call. And the
//  preparation that lists the models Qt draws, looked for once in each call
//  as well; see 'cuteListDrawn'.
struct CuteFrame {
  const QSSGFrameData *data = nullptr;
  bool read = false;
  std::unordered_set<CuteId> nodes;
  bool listed = false;
  QSSGPrepContextId drawn = QSSGPrepContextId::Invalid;
};

static thread_local CuteFrame cuteFrame;

//  The preparation ids Qt gave on this thread in the frame it is drawing,
//  each with the frame data it was given for. Qt checks the frame an id is
//  of, and not the camera behind it, which it may have deleted.
struct CutePrepared {
  unsigned int frame = 0;
  std::set<std::pair<CuteId, const void *>> given;
};

static thread_local CutePrepared cutePrepared;

//  Notes the frame data for the length of one call, and what was noted
//  before it afterwards.
class CuteFrameNote {
public:
  explicit CuteFrameNote(const QSSGFrameData *data) {
    std::swap(before, cuteFrame);
    cuteFrame.data = data;
  }
  ~CuteFrameNote() { std::swap(before, cuteFrame); }

private:
  CuteFrame before;
};

//  Asks the objects of the program for the object of an id; see
//  'ritual_cute_front_look' of QtQuick3D, which this is given by.
typedef unsigned int (*CuteFrontLook)(CuteId);
static std::atomic<void *> cuteFrontLook{nullptr};

//  The type of the object an id stands for, or 0 where nothing that is
//  there now has the id.
static unsigned int cuteTypeAt(CuteId id) {
  if (!id) return 0;
  CuteFrame &frame = cuteFrame;
  if (frame.data) {
    if (!frame.read) {
      const QSSGNodeIdList nodes = frame.data->getLayerNodes(
          ~quint32(0), QSSGFrameData::TypeMask(0));
      for (const QSSGNodeId &node : nodes) {
        frame.nodes.insert(static_cast<CuteId>(node));
      }
      frame.nodes.insert(static_cast<CuteId>(frame.data->activeCamera()));
      frame.read = true;
    }
    if (frame.nodes.count(id)) {
      const QSSGRenderGraphObject *found =
          reinterpret_cast<const QSSGRenderGraphObject *>(quintptr(id));
      return static_cast<unsigned int>(found->type);
    }
  }
  void *look = cuteFrontLook.load();
  return look ? reinterpret_cast<CuteFrontLook>(look)(id) : 0;
}

//  The slot to hand Qt for a slot of an extension and a camera. A layer of
//  Qt keeps the camera a slot was first prepared with, for as long as the
//  layer is there: it takes no other for that slot, and reads the first one
//  after its removal. So each further camera of a slot is given a slot of
//  its own, counted down from the last, and a camera keeps the slot it had.
static unsigned int cuteSlotOf(
    const void *extension, unsigned int asked, CuteId camera) {
  CuteExtensions &all = cuteExtensions();
  const std::lock_guard<std::mutex> lock(all.mutex);
  std::vector<CuteCameraSlot> &held = all.cameras[extension];
  for (const CuteCameraSlot &one : held) {
    if (one.asked == asked && one.camera == camera) return one.given;
  }
  const auto isGiven = [&held](unsigned int number) {
    for (const CuteCameraSlot &one : held) {
      if (one.given == number) return true;
    }
    return false;
  };
  unsigned int given = asked;
  if (isGiven(given)) {
    given = ~0u;
    while (isGiven(given)) --given;
  }
  held.push_back(CuteCameraSlot{asked, camera, given});
  return given;
}

//  Takes the registered textures a function picks out of what is known, in
//  one look under one lock, and gives them.
template <class CutePick>
static std::vector<CuteResult> cuteTakeResults(CutePick pick) {
  CuteExtensions &all = cuteExtensions();
  const std::lock_guard<std::mutex> lock(all.mutex);
  const auto first = std::partition(
      all.results.begin(), all.results.end(),
      [&pick](const CuteResult &one) { return !pick(one); });
  const std::vector<CuteResult> taken(first, all.results.end());
  all.results.erase(first, all.results.end());
  return taken;
}

//  Has Qt read the textures no more. Each was taken out of what is known
//  before, where one is only while the context of its window is there.
static void cuteUnregister(const std::vector<CuteResult> &taken) {
  for (const CuteResult &one : taken) {
    QSSGRenderExtensionHelpers::registerRenderResult(
        one.data, QSSGExtensionId(quintptr(one.extension)), nullptr);
  }
}

//  The window whose frame is begun on this thread, of those watched.
static thread_local const QQuickWindow *cuteDrawn = nullptr;

//  The scene graph of a window goes, and right after this the context the
//  frame data of the window names: what is registered there is taken back
//  while it can be. Where a window is not known it is one of the same QRhi.
static void cuteWindowOver(const QQuickWindow *window) {
  if (cuteDrawn == window) cuteDrawn = nullptr;
  const QRhi *rhi = window->rhi();
  cuteUnregister(cuteTakeResults([window, rhi](const CuteResult &one) {
    return one.window ? one.window == window : one.rhi == rhi;
  }));
}

//  Finds the window that is drawn right now, by its QRhi, and has it tell
//  when its context goes. An extension may be listed in the View3D of
//  another window than the one its object is in, and only the context of
//  that one is sure to be there for as long as the extension is.
//
//  Null on a thread Qt has for drawing one window alone: that is the window
//  of the object, see 'ritual_cute_extension_helpers_why_not', and the list
//  of windows is read on the thread of the program alone. Null as well at
//  the first look at several windows of one QRhi, as those of QQuickWidgets
//  in one window are; see 'cuteSettleWindow'.
static const QQuickWindow *cuteFindWindow(const QRhi *rhi) {
  if (QThread::currentThread() != qApp->thread()) return nullptr;
  CuteExtensions &all = cuteExtensions();
  const QQuickWindow *found = nullptr;
  int count = 0;
  bool isNew = false;
  const QWindowList windows = QGuiApplication::allWindows();
  for (QWindow *one : windows) {
    const QQuickWindow *window = qobject_cast<QQuickWindow *>(one);
    if (!window || window->rhi() != rhi) continue;
    found = window;
    ++count;
    {
      const std::lock_guard<std::mutex> lock(all.mutex);
      if (!all.watched.insert(window).second) continue;
    }
    isNew = true;
    QObject::connect(window, &QQuickWindow::beforeFrameBegin, [window] {
      cuteDrawn = window;
    });
    QObject::connect(window, &QQuickWindow::afterFrameEnd, [] {
      cuteDrawn = nullptr;
    });
    QObject::connect(window, &QQuickWindow::sceneGraphInvalidated, [window] {
      cuteWindowOver(window);
    });
    QObject::connect(window, &QObject::destroyed, [window] {
      CuteExtensions &known = cuteExtensions();
      const std::lock_guard<std::mutex> lock(known.mutex);
      known.watched.erase(window);
    });
  }
  if (count == 1) return found;
  return isNew ? nullptr : cuteDrawn;
}

//  Notes the window of what an extension registered in the frame in which
//  several windows were first looked at, as one of them is drawn again.
static void cuteSettleWindow(
    const void *extension, const QSSGFrameData &data) {
  if (!cuteDrawn) return;
  CuteExtensions &all = cuteExtensions();
  const std::lock_guard<std::mutex> lock(all.mutex);
  for (CuteResult &one : all.results) {
    if (!one.window && one.extension == extension &&
        one.data.contextInterface() == data.contextInterface()) {
      one.window = cuteDrawn;
    }
  }
}

//  Told by the destructor of an extension Python made, on the thread that
//  deletes it: Python lets go of the object of the program.
typedef void (*CuteExtensionEnd)(const void *);

//  Takes an extension out of what is known. Qt drops the texture of an
//  extension of its own type 'RenderExtension' by itself, in the window of
//  its object, and no other, so each is taken back here.
static void cuteExtensionGone(
    const QSSGRenderGraphObject *extension, CuteExtensionEnd end) {
  CuteExtensions &all = cuteExtensions();
  {
    const std::lock_guard<std::mutex> lock(all.mutex);
    all.there.erase(extension);
  }
  cuteUnregister(cuteTakeResults([extension](const CuteResult &one) {
    return one.extension == extension;
  }));
  if (end && !all.over.load()) end(extension);
}

//  The memory of an extension; see 'CuteGoneExtension' below.
static void *cuteEnterRoom(std::size_t size);
static void cuteLeaveRoom(void *room);
extern const std::size_t cuteRoomSize;

//  The functions Python can take over in an extension, for both classes of
//  Qt a program builds on. Each asks the Python function handed over for
//  it, and runs Qt's own without one. None runs Python once Python is over.
typedef bool (*CuteExtensionCall0)(const void *, QSSGFrameData *, int *);
typedef void (*CuteExtensionCall1)(const void *, QSSGFrameData *, int *);
typedef void (*CuteExtensionCall2)(const void *, int *);
typedef int (*CuteExtensionCall3)(const void *, int *);

template <class ExtensionClass>
class CuteExtensionOf : public ExtensionClass {
public:
  template <class... Given>
  explicit CuteExtensionOf(CuteExtensionEnd end, Given... given)
      : ExtensionClass(given...), cuteEnd(end) {
    CuteExtensions &all = cuteExtensions();
    const std::lock_guard<std::mutex> lock(all.mutex);
    all.there.emplace(
        static_cast<const QSSGRenderGraphObject *>(this), nullptr);
  }
  ~CuteExtensionOf() override { cuteExtensionGone(this, cuteEnd); }

  //  The memory is a room of 'cuteEnterRoom', which an object that does
  //  nothing stands in afterwards; see 'CuteGoneExtension'.
  static void *operator new(std::size_t size) {
    return cuteEnterRoom(std::max(size, cuteRoomSize));
  }
  static void operator delete(void *room) { cuteLeaveRoom(room); }

  std::atomic<void *> taken[6] = {};

  bool take(const char *key, void *call) {
    static const char *const keys[6] = {
        "_ZN19QSSGRenderExtension11prepareDataER13QSSGFrameData",
        "_ZN19QSSGRenderExtension13prepareRenderER13QSSGFrameData",
        "_ZN19QSSGRenderExtension6renderER13QSSGFrameData",
        "_ZN19QSSGRenderExtension13resetForFrameEv",
        "_ZNK19QSSGRenderExtension4modeEv",
        "_ZNK19QSSGRenderExtension5stageEv",
    };
    for (int place = 0; place < 6; ++place) {
      if (!std::strcmp(key, keys[place])) {
        taken[place].store(call);
        return true;
      }
    }
    return false;
  }

  void *cuteCallAt(int place) const {
    return cuteExtensions().over.load() ? nullptr : taken[place].load();
  }

  //  bool QSSGRenderExtension::prepareData(QSSGFrameData &data)
  bool prepareData(QSSGFrameData &data) override {
    cuteSettleWindow(static_cast<const QSSGRenderGraphObject *>(this), data);
    if (void *call = cuteCallAt(0)) {
      const CuteFrameNote note(&data);
      int cuteHandled = 0;
      const CuteExtensionCall0 cuteCall =
          reinterpret_cast<CuteExtensionCall0>(call);
      const bool cuteGiven = cuteCall(this, &data, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSSGRenderExtension::prepareData(data);
  }

  //  void QSSGRenderExtension::prepareRender(QSSGFrameData &data)
  void prepareRender(QSSGFrameData &data) override {
    if (void *call = cuteCallAt(1)) {
      const CuteFrameNote note(&data);
      int cuteHandled = 0;
      reinterpret_cast<CuteExtensionCall1>(call)(this, &data, &cuteHandled);
      if (cuteHandled) return;
    }
    QSSGRenderExtension::prepareRender(data);
  }

  //  void QSSGRenderExtension::render(QSSGFrameData &data)
  void render(QSSGFrameData &data) override {
    if (void *call = cuteCallAt(2)) {
      const CuteFrameNote note(&data);
      int cuteHandled = 0;
      reinterpret_cast<CuteExtensionCall1>(call)(this, &data, &cuteHandled);
      if (cuteHandled) return;
    }
    QSSGRenderExtension::render(data);
  }

  //  void QSSGRenderExtension::resetForFrame()
  void resetForFrame() override {
    if (void *call = cuteCallAt(3)) {
      int cuteHandled = 0;
      reinterpret_cast<CuteExtensionCall2>(call)(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QSSGRenderExtension::resetForFrame();
  }

private:
  CuteExtensionEnd cuteEnd;
};

//  What stands in the memory of an extension Qt has removed. A layer of Qt
//  that drew an extension calls 'resetForFrame' of it once more as it draws
//  again, and a layer whose list Qt did not make anew calls the others too,
//  both by the address alone. So that memory is never given back: this
//  object, which does nothing, stands there until another extension is made
//  in its place, which is after 256 others at the earliest.
class CuteGoneExtension final : public QSSGRenderExtension {
public:
  bool prepareData(QSSGFrameData &) override { return false; }
  void prepareRender(QSSGFrameData &) override {}
  void render(QSSGFrameData &) override {}
  void resetForFrame() override {}
  RenderMode mode() const override { return RenderMode::Main; }
  RenderStage stage() const override { return RenderStage::PostColor; }
};

//  Marks a model in a preparation of 'cuteListDrawn', and says whether it is
//  in it: by an opacity the model does not have in the scene. Of a model the
//  preparation has not, Qt gives the opacity it has in the scene.
static bool cuteMarkModel(
    const QSSGFrameData &data, QSSGPrepContextId prepId, QSSGNodeId model,
    bool write) {
  const float own = QSSGModelHelpers::getGlobalOpacity(
      data, model, QSSGPrepContextId::Invalid);
  const float mark = own == 0.5f ? 0.25f : 0.5f;
  if (write) {
    QSSGModelHelpers::setGlobalOpacity(
        data, static_cast<QSSGRenderablesId>(prepId), model, mark);
  }
  return QSSGModelHelpers::getGlobalOpacity(data, model, prepId) == mark;
}

//  Has Qt list the models of its layer it draws in this frame: those that
//  are visible, with every node above them, and in a layer of the camera. Of
//  any other Qt loads no mesh, keeps the address of the one it had, and
//  frees that once nothing drew it for a frame. Nothing Qt declares for a
//  program tells, but one function goes by it: asked for the models below a
//  node, 'createRenderables' takes those it draws alone. So it is asked once
//  in a frame for all below the nodes at the top of the layer, in the name
//  of an extension of no scene. Gives the id of that preparation, 'Invalid'
//  where the scene has no camera, and nothing is drawn.
//
//  Qt lists the nodes of an 'importScene' first, and not what it hangs them
//  below in the layer, so each node before the root of the scene itself is
//  taken for one at the top. A model there with no node but models above it
//  is below nothing Qt lists, and counts as one Qt does not draw.
//
//  Whether it was asked in this frame is told by the preparation itself, in
//  which a model is marked then: Qt empties it with each frame, while the
//  number of a frame and the address of its data come again in the next
//  window.
static QSSGPrepContextId cuteListDrawn() {
  static const QSSGRenderExtension *const asker = new CuteGoneExtension;
  CuteFrame &frame = cuteFrame;
  if (!frame.data || frame.listed) return frame.drawn;
  frame.listed = true;
  const QSSGFrameData &data = *frame.data;
  const QSSGCameraId camera = data.activeCamera();
  if (camera == QSSGCameraId::Invalid) return frame.drawn;
  const QSSGPrepContextId prepId =
      QSSGRenderHelpers::prepareForRender(data, *asker, camera);
  frame.drawn = prepId;
  if (prepId == QSSGPrepContextId::Invalid) return prepId;
  QSSGNodeIdList tops;
  QSSGNodeIdList models;
  bool isBelowRoot = false;
  const QSSGNodeIdList nodes = data.getLayerNodes(
      ~quint32(0), QSSGFrameData::TypeMask(0));
  for (const QSSGNodeId &node : nodes) {
    const QSSGRenderGraphObject::Type type =
        reinterpret_cast<const QSSGRenderGraphObject *>(
            quintptr(node))->type;
    if (type == QSSGRenderGraphObject::Type::Model) {
      models.push_back(node);
      continue;
    }
    const bool isRoot = type == QSSGRenderGraphObject::Type::SceneRoot;
    if (isRoot || !isBelowRoot || QSSGRenderGraphObject::isCamera(type)) {
      tops.push_back(node);
    }
    isBelowRoot = isBelowRoot || isRoot;
  }
  for (const QSSGNodeId &model : std::as_const(models)) {
    if (cuteMarkModel(data, prepId, model, false)) return prepId;
  }
  QSSGRenderHelpers::createRenderables(
      data, prepId, tops, QSSGRenderHelpers::CreateFlag::Recurse);
  for (const QSSGNodeId &model : std::as_const(models)) {
    if (cuteMarkModel(data, prepId, model, true)) break;
  }
  return prepId;
}

//  Whether Qt draws a model in this frame, by its id: whether it is in the
//  preparation of 'cuteListDrawn'.
static bool cuteIsDrawn(CuteId id) {
  const QSSGPrepContextId prepId = cuteListDrawn();
  return prepId != QSSGPrepContextId::Invalid &&
         cuteMarkModel(
             *cuteFrame.data, prepId, static_cast<QSSGNodeId>(id), true);
}

struct CuteRooms {
  std::mutex mutex;
  std::deque<void *> left;
};

static CuteRooms &cuteRooms() {
  static CuteRooms *rooms = new CuteRooms;
  return *rooms;
}

//  The memory of an extension, of one size for each class of them
static void *cuteEnterRoom(std::size_t size) {
  CuteRooms &rooms = cuteRooms();
  {
    const std::lock_guard<std::mutex> lock(rooms.mutex);
    if (rooms.left.size() > 256) {
      void *room = rooms.left.front();
      rooms.left.pop_front();
      static_cast<CuteGoneExtension *>(room)->~CuteGoneExtension();
      return room;
    }
  }
  return ::operator new(size);
}

static void cuteLeaveRoom(void *room) {
  new (room) CuteGoneExtension();
  CuteRooms &rooms = cuteRooms();
  const std::lock_guard<std::mutex> lock(rooms.mutex);
  rooms.left.push_back(room);
}

class CuteQSSGRenderExtension final
    : public CuteExtensionOf<QSSGRenderExtension> {
public:
  using CuteExtensionOf<QSSGRenderExtension>::CuteExtensionOf;

  //  RenderMode QSSGRenderExtension::mode() const
  RenderMode mode() const override {
    if (void *call = cuteCallAt(4)) {
      int cuteHandled = 0;
      const int cuteGiven =
          reinterpret_cast<CuteExtensionCall3>(call)(this, &cuteHandled);
      if (cuteHandled) return static_cast<RenderMode>(cuteGiven);
    }
    return QSSGRenderExtension::mode();
  }

  //  RenderStage QSSGRenderExtension::stage() const
  RenderStage stage() const override {
    if (void *call = cuteCallAt(5)) {
      int cuteHandled = 0;
      const int cuteGiven =
          reinterpret_cast<CuteExtensionCall3>(call)(this, &cuteHandled);
      if (cuteHandled) return static_cast<RenderStage>(cuteGiven);
    }
    return QSSGRenderExtension::stage();
  }
};

typedef CuteExtensionOf<QSSGRenderTextureProviderExtension>
    CuteQSSGRenderTextureProviderExtension;

//  One size for all of them, as one takes the place of another.
const std::size_t cuteRoomSize = std::max({
    sizeof(CuteQSSGRenderExtension),
    sizeof(CuteQSSGRenderTextureProviderExtension),
    sizeof(CuteGoneExtension)});

//  --------------------------------------------------------------------
//  QSSGRenderGraphObject
//  --------------------------------------------------------------------

//  const Type QSSGRenderGraphObject::type
extern "C" Q_DECL_EXPORT
unsigned int ritual_cute_render_graph_object_type(
    const QSSGRenderGraphObject *self) {
  return static_cast<unsigned int>(self->type);
}

//  FlagT QSSGRenderGraphObject::flags
extern "C" Q_DECL_EXPORT
unsigned int ritual_cute_render_graph_object_flags(
    const QSSGRenderGraphObject *self) {
  return self->flags;
}

//  FlagT QSSGRenderGraphObject::flags, written
extern "C" Q_DECL_EXPORT
void ritual_cute_render_graph_object_set_flags(
    QSSGRenderGraphObject *self,
    unsigned int flags) {
  self->flags = flags;
}

//  bool QSSGRenderGraphObject::hasGraphicsResources() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_render_graph_object_has_graphics_resources(
    const QSSGRenderGraphObject *self) {
  return self->hasGraphicsResources();
}

//  virtual QSSGRenderGraphObject::~QSSGRenderGraphObject(), of an extension
//  Qt was never given
extern "C" Q_DECL_EXPORT
void ritual_cute_render_graph_object_drop(QSSGRenderGraphObject *self) {
  delete self;
}

//  --------------------------------------------------------------------
//  QSSGRenderExtension and QSSGRenderTextureProviderExtension
//  --------------------------------------------------------------------

//  QSSGRenderExtension::QSSGRenderExtension()
extern "C" Q_DECL_EXPORT
QSSGRenderGraphObject *ritual_cute_render_extension_make(void *end) {
  return new CuteQSSGRenderExtension(
      reinterpret_cast<CuteExtensionEnd>(end));
}

//  QSSGRenderExtension::QSSGRenderExtension(Type inType, FlagT inFlags)
extern "C" Q_DECL_EXPORT
QSSGRenderGraphObject *ritual_cute_render_extension_make_of(
    void *end,
    unsigned int inType,
    unsigned int inFlags) {
  return new CuteQSSGRenderExtension(
      reinterpret_cast<CuteExtensionEnd>(end),
      static_cast<QSSGRenderGraphObject::Type>(inType),
      static_cast<QSSGRenderGraphObject::FlagT>(inFlags));
}

//  QSSGRenderTextureProviderExtension::QSSGRenderTextureProviderExtension()
extern "C" Q_DECL_EXPORT
QSSGRenderGraphObject *ritual_cute_render_texture_provider_make(void *end) {
  return new CuteQSSGRenderTextureProviderExtension(
      reinterpret_cast<CuteExtensionEnd>(end));
}

//  Has an extension take a Python function, or let go of one, while it is
//  sure to be there: Python lets go on a thread of its own, as Qt may be
//  deleting the extension.
template <class CuteExtension>
static bool cuteTake(
    QSSGRenderGraphObject *self, const char *key, void *call) {
  CuteExtensions &all = cuteExtensions();
  const std::lock_guard<std::mutex> lock(all.mutex);
  return all.there.count(self) &&
         static_cast<CuteExtension *>(self)->take(key, call);
}

//  a Python function taken by a CuteQSSGRenderExtension, for the function
//  named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSSGRenderExtension(
    QSSGRenderGraphObject *self,
    const char *key,
    void *call) {
  return cuteTake<CuteQSSGRenderExtension>(self, key, call);
}

//  a Python function taken by a CuteQSSGRenderTextureProviderExtension, for
//  the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSSGRenderTextureProviderExtension(
    QSSGRenderGraphObject *self,
    const char *key,
    void *call) {
  return cuteTake<CuteQSSGRenderTextureProviderExtension>(self, key, call);
}

//  An extension is given to Qt, on the thread Qt draws its object on
extern "C" Q_DECL_EXPORT
void ritual_cute_render_extension_given(const QSSGRenderGraphObject *self) {
  CuteExtensions &all = cuteExtensions();
  const std::lock_guard<std::mutex> lock(all.mutex);
  all.there[self] = QThread::currentThread();
}

//  Python is over: no extension runs Python from here on
extern "C" Q_DECL_EXPORT
void ritual_cute_render_extensions_over() {
  cuteExtensions().over.store(true);
}

//  bool QSSGRenderExtension::prepareData(QSSGFrameData &data), Qt's own
extern "C" Q_DECL_EXPORT
bool ritual_cute_render_extension_prepare_data(
    QSSGRenderExtension *self,
    QSSGFrameData *data) {
  return self->QSSGRenderExtension::prepareData(*data);
}

//  void QSSGRenderExtension::prepareRender(QSSGFrameData &data), Qt's own
extern "C" Q_DECL_EXPORT
void ritual_cute_render_extension_prepare_render(
    QSSGRenderExtension *self,
    QSSGFrameData *data) {
  self->QSSGRenderExtension::prepareRender(*data);
}

//  void QSSGRenderExtension::render(QSSGFrameData &data), Qt's own
extern "C" Q_DECL_EXPORT
void ritual_cute_render_extension_render(
    QSSGRenderExtension *self,
    QSSGFrameData *data) {
  self->QSSGRenderExtension::render(*data);
}

//  void QSSGRenderExtension::resetForFrame(), Qt's own
extern "C" Q_DECL_EXPORT
void ritual_cute_render_extension_reset_for_frame(
    QSSGRenderExtension *self) {
  self->QSSGRenderExtension::resetForFrame();
}

//  RenderMode QSSGRenderExtension::mode() const, Qt's own
extern "C" Q_DECL_EXPORT
int ritual_cute_render_extension_mode(const QSSGRenderExtension *self) {
  return static_cast<int>(self->QSSGRenderExtension::mode());
}

//  RenderStage QSSGRenderExtension::stage() const, Qt's own
extern "C" Q_DECL_EXPORT
int ritual_cute_render_extension_stage(const QSSGRenderExtension *self) {
  return static_cast<int>(self->QSSGRenderExtension::stage());
}

//  RenderMode QSSGRenderTextureProviderExtension::mode() const
extern "C" Q_DECL_EXPORT
int ritual_cute_render_texture_provider_mode(
    const QSSGRenderExtension *self) {
  return static_cast<int>(self->mode());
}

//  RenderStage QSSGRenderTextureProviderExtension::stage() const
extern "C" Q_DECL_EXPORT
int ritual_cute_render_texture_provider_stage(
    const QSSGRenderExtension *self) {
  return static_cast<int>(self->stage());
}

//  --------------------------------------------------------------------
//  The ids
//  --------------------------------------------------------------------

//  The function 'cuteTypeAt' asks where the layer does not know an id
extern "C" Q_DECL_EXPORT
void ritual_cute_render_ask_fronts(void *look) {
  cuteFrontLook.store(look);
}

//  The type of the object an id stands for, 0 where there is none
extern "C" Q_DECL_EXPORT
unsigned int ritual_cute_render_id_type(CuteId id) {
  return cuteTypeAt(id);
}

//  'cuteTypeAt' itself, for 'QQuick3DExtensionHelpers.getNodeIdType', whose
//  rituals are in the target file of QtQuick3D
extern "C" Q_DECL_EXPORT
void *ritual_cute_render_id_type_call() {
  return reinterpret_cast<void *>(&cuteTypeAt);
}

//  Whether a preparation id is one Qt gave in this frame for this data
extern "C" Q_DECL_EXPORT
bool ritual_cute_render_is_prepared(
    CuteId id,
    const QSSGFrameData *frameData) {
  return cutePrepared.given.count(std::make_pair(
      id, static_cast<const void *>(frameData))) != 0;
}

//  Whether an id stands for something else than a model, or for a model Qt
//  draws in the frame an extension is called for on this thread
extern "C" Q_DECL_EXPORT
bool ritual_cute_render_is_drawn(CuteId id) {
  return cuteTypeAt(id) != static_cast<unsigned int>(
      QSSGRenderGraphObject::Type::Model) || cuteIsDrawn(id);
}

//  --------------------------------------------------------------------
//  QSSGFrameData
//  --------------------------------------------------------------------

//  Whether Qt is in a call of an extension on this thread with this data
extern "C" Q_DECL_EXPORT
bool ritual_cute_frame_data_is_here(const QSSGFrameData *self) {
  return self && cuteFrame.data == self;
}

//  void QSSGFrameData::scheduleRenderResults(RenderResults results) const
extern "C" Q_DECL_EXPORT
void ritual_cute_frame_data_schedule_render_results(
    const QSSGFrameData *self,
    unsigned int results) {
  self->scheduleRenderResults(
      QSSGFrameData::RenderResults::fromInt(results));
}

//  Result QSSGFrameData::getRenderResult(RenderResult id) const
extern "C" Q_DECL_EXPORT
QSSGFrameData::Result *ritual_cute_frame_data_get_render_result(
    const QSSGFrameData *self,
    unsigned int id) {
  return new QSSGFrameData::Result(
      self->getRenderResult(static_cast<QSSGFrameData::RenderResult>(id)));
}

//  Result QSSGFrameData::getRenderResult(QSSGResourceId userPassId,
//      AttachmentSelector attachment) const
extern "C" Q_DECL_EXPORT
QSSGFrameData::Result *ritual_cute_frame_data_get_pass_result(
    const QSSGFrameData *self,
    CuteId userPassId,
    unsigned int attachment) {
  return new QSSGFrameData::Result(self->getRenderResult(
      static_cast<QSSGResourceId>(userPassId),
      static_cast<QSSGFrameData::AttachmentSelector>(attachment)));
}

//  qsizetype QSSGFrameData::getAttachmentCount(QSSGResourceId userPassId)
//      const
//  Qt reads the result of the pass without looking whether it has one, so a
//  pass with no texture yet answers 0 here.
extern "C" Q_DECL_EXPORT
long long ritual_cute_frame_data_get_attachment_count(
    const QSSGFrameData *self,
    CuteId userPassId) {
  const QSSGResourceId pass = static_cast<QSSGResourceId>(userPassId);
  const QSSGFrameData::Result first = self->getRenderResult(
      pass, QSSGFrameData::AttachmentSelector::Attachment0);
  if (!first.texture) return 0;
  return self->getAttachmentCount(pass);
}

//  QSSGRhiGraphicsPipelineState QSSGFrameData::getPipelineState() const
extern "C" Q_DECL_EXPORT
QSSGRhiGraphicsPipelineState *ritual_cute_frame_data_get_pipeline_state(
    const QSSGFrameData *self) {
  return new QSSGRhiGraphicsPipelineState(self->getPipelineState());
}

//  QSSGCameraId QSSGFrameData::activeCamera() const
extern "C" Q_DECL_EXPORT
CuteId ritual_cute_frame_data_active_camera(const QSSGFrameData *self) {
  return static_cast<CuteId>(self->activeCamera());
}

//  QSSGRenderContextInterface *QSSGFrameData::contextInterface() const
extern "C" Q_DECL_EXPORT
QSSGRenderContextInterface *ritual_cute_frame_data_context_interface(
    const QSSGFrameData *self) {
  return self->contextInterface();
}

//  QSSGNodeIdList QSSGFrameData::getLayerNodes(quint32 layerMask, TypeMask
//      typeMask) const
extern "C" Q_DECL_EXPORT
QSSGNodeIdList *ritual_cute_frame_data_get_layer_nodes(
    const QSSGFrameData *self,
    unsigned int layerMask,
    unsigned int typeMask) {
  return new QSSGNodeIdList(self->getLayerNodes(
      static_cast<quint32>(layerMask),
      static_cast<QSSGFrameData::TypeMask>(typeMask)));
}

//  QSSGNodeIdList QSSGFrameData::getLayerNodes(QSSGCameraId cameraId,
//      TypeMask typeMask) const
extern "C" Q_DECL_EXPORT
QSSGNodeIdList *ritual_cute_frame_data_get_camera_nodes(
    const QSSGFrameData *self,
    CuteId cameraId,
    unsigned int typeMask) {
  return new QSSGNodeIdList(self->getLayerNodes(
      static_cast<QSSGCameraId>(cameraId),
      static_cast<QSSGFrameData::TypeMask>(typeMask)));
}

//  QSSGFrameData::Result::Result()
extern "C" Q_DECL_EXPORT
QSSGFrameData::Result *ritual_cute_frame_result_make() {
  return new QSSGFrameData::Result();
}

//  QSSGFrameData::Result::Result(const Result &other)
extern "C" Q_DECL_EXPORT
QSSGFrameData::Result *ritual_cute_frame_result_copy(
    const QSSGFrameData::Result *other) {
  return new QSSGFrameData::Result(*other);
}

//  QSSGFrameData::Result::~Result()
extern "C" Q_DECL_EXPORT
void ritual_cute_frame_result_drop(QSSGFrameData::Result *self) {
  delete self;
}

//  QRhiTexture *QSSGFrameData::Result::texture
extern "C" Q_DECL_EXPORT
QRhiTexture *ritual_cute_frame_result_texture(
    const QSSGFrameData::Result *self) {
  return self->texture;
}

//  QRhiTexture *QSSGFrameData::Result::texture, written
extern "C" Q_DECL_EXPORT
void ritual_cute_frame_result_set_texture(
    QSSGFrameData::Result *self,
    QRhiTexture *texture) {
  self->texture = texture;
}

//  QRhiRenderBuffer *QSSGFrameData::Result::buffer
extern "C" Q_DECL_EXPORT
QRhiRenderBuffer *ritual_cute_frame_result_buffer(
    const QSSGFrameData::Result *self) {
  return self->buffer;
}

//  QRhiRenderBuffer *QSSGFrameData::Result::buffer, written
extern "C" Q_DECL_EXPORT
void ritual_cute_frame_result_set_buffer(
    QSSGFrameData::Result *self,
    QRhiRenderBuffer *buffer) {
  self->buffer = buffer;
}

//  --------------------------------------------------------------------
//  QSSGRenderHelpers
//  --------------------------------------------------------------------

//  static QSSGPrepContextId QSSGRenderHelpers::prepareForRender(const
//      QSSGFrameData &frameData, const QSSGRenderExtension &ext,
//      QSSGCameraId cameraId, quint32 slot)
//  The camera is one that is there, and each camera has a slot of its own;
//  see 'cuteSlotOf'. The upper half of the id is the number of the frame.
extern "C" Q_DECL_EXPORT
CuteId ritual_cute_render_helpers_prepare_for_render(
    const QSSGFrameData *frameData,
    const QSSGRenderExtension *ext,
    CuteId cameraId,
    unsigned int slot) {
  const CuteId given = static_cast<CuteId>(
      QSSGRenderHelpers::prepareForRender(
          *frameData, *ext, static_cast<QSSGCameraId>(cameraId),
          cameraId ? cuteSlotOf(ext, slot, cameraId) : slot));
  if (!given) return given;
  const unsigned int frame = static_cast<unsigned int>(given >> 32);
  if (frame != cutePrepared.frame) {
    cutePrepared.given.clear();
    cutePrepared.frame = frame;
  }
  cutePrepared.given.insert(std::make_pair(
      given, static_cast<const void *>(frameData)));
  return given;
}

//  static QSSGRenderablesId QSSGRenderHelpers::createRenderables(const
//      QSSGFrameData &frameData, QSSGPrepContextId prepId, const
//      QSSGNodeIdList &nodes, CreateFlags flags)
//  With both flags Qt takes the models out of those it draws, so these are
//  listed before.
extern "C" Q_DECL_EXPORT
CuteId ritual_cute_render_helpers_create_renderables(
    const QSSGFrameData *frameData,
    CuteId prepId,
    const QSSGNodeIdList *nodes,
    unsigned int flags) {
  const auto given = QSSGRenderHelpers::CreateFlags::fromInt(flags);
  if (given.testFlag(QSSGRenderHelpers::CreateFlag::Recurse) &&
      given.testFlag(QSSGRenderHelpers::CreateFlag::Steal)) {
    cuteListDrawn();
  }
  return static_cast<CuteId>(QSSGRenderHelpers::createRenderables(
      *frameData, static_cast<QSSGPrepContextId>(prepId), *nodes, given));
}

//  static QSSGPrepResultId QSSGRenderHelpers::commit(const QSSGFrameData
//      &frameData, QSSGPrepContextId prepId, QSSGRenderablesId
//      renderablesId, float lodThreshold)
extern "C" Q_DECL_EXPORT
CuteId ritual_cute_render_helpers_commit(
    const QSSGFrameData *frameData,
    CuteId prepId,
    CuteId renderablesId,
    float lodThreshold) {
  return static_cast<CuteId>(QSSGRenderHelpers::commit(
      *frameData, static_cast<QSSGPrepContextId>(prepId),
      static_cast<QSSGRenderablesId>(renderablesId), lodThreshold));
}

//  static void QSSGRenderHelpers::prepareRenderables(const QSSGFrameData
//      &frameData, QSSGPrepResultId prepId, QRhiRenderPassDescriptor
//      *renderPassDescriptor, QSSGRhiGraphicsPipelineState &ps,
//      QSSGRenderablesFilters filter)
extern "C" Q_DECL_EXPORT
void ritual_cute_render_helpers_prepare_renderables(
    const QSSGFrameData *frameData,
    CuteId prepId,
    QRhiRenderPassDescriptor *renderPassDescriptor,
    QSSGRhiGraphicsPipelineState *ps,
    unsigned int filter) {
  QSSGRenderHelpers::prepareRenderables(
      *frameData, static_cast<QSSGPrepResultId>(prepId),
      renderPassDescriptor, *ps, QSSGRenderablesFilters::fromInt(filter));
}

//  static void QSSGRenderHelpers::renderRenderables(const QSSGFrameData
//      &frameData, QSSGPrepResultId prepId)
extern "C" Q_DECL_EXPORT
void ritual_cute_render_helpers_render_renderables(
    const QSSGFrameData *frameData,
    CuteId prepId) {
  QSSGRenderHelpers::renderRenderables(
      *frameData, static_cast<QSSGPrepResultId>(prepId));
}

//  --------------------------------------------------------------------
//  QSSGModelHelpers
//  --------------------------------------------------------------------

//  static void QSSGModelHelpers::setModelMaterials(const QSSGFrameData
//      &frameData, QSSGRenderablesId renderablesId, QSSGNodeId model,
//      MaterialList materials)
extern "C" Q_DECL_EXPORT
void ritual_cute_model_helpers_set_model_materials(
    const QSSGFrameData *frameData,
    CuteId renderablesId,
    CuteId model,
    const QList<QSSGResourceId> *materials) {
  QSSGModelHelpers::setModelMaterials(
      *frameData, static_cast<QSSGRenderablesId>(renderablesId),
      static_cast<QSSGNodeId>(model), *materials);
}

//  static void QSSGModelHelpers::setModelMaterials(const QSSGFrameData
//      &frameData, QSSGRenderablesId renderablesId, MaterialList materials)
extern "C" Q_DECL_EXPORT
void ritual_cute_model_helpers_set_all_materials(
    const QSSGFrameData *frameData,
    CuteId renderablesId,
    const QList<QSSGResourceId> *materials) {
  QSSGModelHelpers::setModelMaterials(
      *frameData, static_cast<QSSGRenderablesId>(renderablesId),
      *materials);
}

//  static QMatrix4x4 QSSGModelHelpers::getGlobalTransform(const
//      QSSGFrameData &frameData, QSSGNodeId model, QSSGPrepContextId prepId)
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_cute_model_helpers_get_global_transform(
    const QSSGFrameData *frameData,
    CuteId model,
    CuteId prepId) {
  return new QMatrix4x4(QSSGModelHelpers::getGlobalTransform(
      *frameData, static_cast<QSSGNodeId>(model),
      static_cast<QSSGPrepContextId>(prepId)));
}

//  static QMatrix4x4 QSSGModelHelpers::getLocalTransform(const QSSGFrameData
//      &frameData, QSSGNodeId model)
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_cute_model_helpers_get_local_transform(
    const QSSGFrameData *frameData,
    CuteId model) {
  return new QMatrix4x4(QSSGModelHelpers::getLocalTransform(
      *frameData, static_cast<QSSGNodeId>(model)));
}

//  static float QSSGModelHelpers::getGlobalOpacity(const QSSGFrameData
//      &frameData, QSSGNodeId model, QSSGPrepContextId prepId)
extern "C" Q_DECL_EXPORT
float ritual_cute_model_helpers_get_global_opacity(
    const QSSGFrameData *frameData,
    CuteId model,
    CuteId prepId) {
  return QSSGModelHelpers::getGlobalOpacity(
      *frameData, static_cast<QSSGNodeId>(model),
      static_cast<QSSGPrepContextId>(prepId));
}

//  static float QSSGModelHelpers::getLocalOpacity(const QSSGFrameData
//      &frameData, QSSGNodeId model)
extern "C" Q_DECL_EXPORT
float ritual_cute_model_helpers_get_local_opacity(
    const QSSGFrameData *frameData,
    CuteId model) {
  return QSSGModelHelpers::getLocalOpacity(
      *frameData, static_cast<QSSGNodeId>(model));
}

//  static void QSSGModelHelpers::setGlobalTransform(const QSSGFrameData
//      &frameData, QSSGRenderablesId prepId, QSSGNodeId model, const
//      QMatrix4x4 &transform)
extern "C" Q_DECL_EXPORT
void ritual_cute_model_helpers_set_global_transform(
    const QSSGFrameData *frameData,
    CuteId renderablesId,
    CuteId model,
    const QMatrix4x4 *transform) {
  QSSGModelHelpers::setGlobalTransform(
      *frameData, static_cast<QSSGRenderablesId>(renderablesId),
      static_cast<QSSGNodeId>(model), *transform);
}

//  static void QSSGModelHelpers::setGlobalOpacity(const QSSGFrameData
//      &frameData, QSSGRenderablesId renderablesId, QSSGNodeId model, float
//      opacity)
extern "C" Q_DECL_EXPORT
void ritual_cute_model_helpers_set_global_opacity(
    const QSSGFrameData *frameData,
    CuteId renderablesId,
    CuteId model,
    float opacity) {
  QSSGModelHelpers::setGlobalOpacity(
      *frameData, static_cast<QSSGRenderablesId>(renderablesId),
      static_cast<QSSGNodeId>(model), opacity);
}

//  --------------------------------------------------------------------
//  QSSGCameraHelpers and QSSGRenderExtensionHelpers
//  --------------------------------------------------------------------

//  static QMatrix4x4 QSSGCameraHelpers::getViewProjectionMatrix(const
//      QSSGCameraId cameraId, const QMatrix4x4 *globalTransform)
extern "C" Q_DECL_EXPORT
QMatrix4x4 *ritual_cute_camera_helpers_get_view_projection_matrix(
    CuteId cameraId,
    const QMatrix4x4 *globalTransform) {
  return new QMatrix4x4(QSSGCameraHelpers::getViewProjectionMatrix(
      static_cast<QSSGCameraId>(cameraId), globalTransform));
}

//  What keeps an extension from registering a texture in the window whose
//  frame data this is: 0 for nothing, or
//  1  Qt has no extension of the program by this id;
//  2  Qt draws the object of the extension in another window, on a thread of
//     its own;
//  3  the extension is made without 'Flags::HasGraphicsResources';
//  4  the texture is of another QRhi than the window;
//  5  the texture is one Qt Quick 3D draws the scene into in this frame.
extern "C" Q_DECL_EXPORT
int ritual_cute_extension_helpers_why_not(
    const QSSGFrameData *frameData,
    CuteId extension,
    const QRhiTexture *texture) {
  CuteExtensions &all = cuteExtensions();
  const QSSGRenderGraphObject *owner =
      reinterpret_cast<const QSSGRenderGraphObject *>(quintptr(extension));
  const QSSGRenderContextInterface *context = frameData->contextInterface();
  const QThread *here = QThread::currentThread();
  {
    const std::lock_guard<std::mutex> lock(all.mutex);
    const auto found = all.there.find(owner);
    if (found == all.there.end() || !found->second) return 1;
    if (found->second != here) return 2;
    if (here != qApp->thread()) {
      for (const CuteResult &one : all.results) {
        if (one.extension == owner &&
            one.data.contextInterface() != context) return 2;
      }
    }
  }
  if (!owner->hasGraphicsResources()) return 3;
  if (!texture) return 0;
  if (texture->rhi() != context->rhiContext()->rhi()) return 4;
  for (const QSSGFrameData::RenderResult id : {
           QSSGFrameData::RenderResult::AoTexture,
           QSSGFrameData::RenderResult::DepthTexture,
           QSSGFrameData::RenderResult::ScreenTexture,
           QSSGFrameData::RenderResult::NormalTexture,
           QSSGFrameData::RenderResult::MotionVectorTexture}) {
    if (frameData->getRenderResult(id).texture == texture) return 5;
  }
  return 0;
}

//  static void QSSGRenderExtensionHelpers::registerRenderResult(const
//      QSSGFrameData &frameData, QSSGExtensionId extension, QRhiTexture
//      *texture)
//  Qt keeps the texture by its address and reads it at each frame, so it is
//  noted for the end of the extension, of the texture and of the context.
extern "C" Q_DECL_EXPORT
void ritual_cute_extension_helpers_register_render_result(
    const QSSGFrameData *frameData,
    CuteId extension,
    QRhiTexture *texture) {
  const void *owner = reinterpret_cast<const void *>(quintptr(extension));
  const QSSGRenderContextInterface *context = frameData->contextInterface();
  cuteTakeResults([owner, context](const CuteResult &one) {
    return one.extension == owner && one.data.contextInterface() == context;
  });
  if (texture) {
    const QRhi *rhi = context->rhiContext()->rhi();
    const QQuickWindow *window = cuteFindWindow(rhi);
    CuteExtensions &all = cuteExtensions();
    const std::lock_guard<std::mutex> lock(all.mutex);
    all.results.push_back(CuteResult{
        owner, *frameData, texture, rhi, QThread::currentThread(), window});
  }
  QSSGRenderExtensionHelpers::registerRenderResult(
      *frameData, static_cast<QSSGExtensionId>(extension), texture);
}

//  Takes a texture back from every window it is registered in, as the
//  program removes it, and gives how many there were. Gives -1, and takes
//  back none, on another thread than the one Qt draws one of them on: Qt may
//  be reading what it has registered.
extern "C" Q_DECL_EXPORT
int ritual_cute_extension_helpers_take_back(const QRhiTexture *texture) {
  CuteExtensions &all = cuteExtensions();
  const QThread *here = QThread::currentThread();
  {
    const std::lock_guard<std::mutex> lock(all.mutex);
    for (const CuteResult &one : all.results) {
      if (one.texture == texture && one.thread != here) return -1;
    }
  }
  const std::vector<CuteResult> taken = cuteTakeResults(
      [texture](const CuteResult &one) { return one.texture == texture; });
  cuteUnregister(taken);
  return static_cast<int>(taken.size());
}
