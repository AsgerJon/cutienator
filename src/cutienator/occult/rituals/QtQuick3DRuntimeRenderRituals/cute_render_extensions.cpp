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
#include <QtQuick3DRuntimeRender/ssg/qssgrenderextensions.h>
#include <QtQuick3DRuntimeRender/ssg/qssgrenderhelpers.h>
#include <QtQuick3DRuntimeRender/ssg/qssgrendergraphobject.h>
#include <QtQuick3DRuntimeRender/ssg/qssgrendercontextcore.h>
#include <QtQuick3DRuntimeRender/ssg/qssgrhicontext.h>
#include <QtCore/qlist.h>
#include <QtGui/qmatrix4x4.h>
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

//  The texture registered as what an extension draws, and the frame data it
//  was registered with, by which it is taken back.
struct CuteResultTexture {
  QSSGFrameData data;
  const QRhiTexture *texture;
};

//  What is known of the extensions Python made, by their addresses. Never
//  removed: Qt may delete the last of them after everything else.
struct CuteExtensions {
  std::mutex mutex;
  std::unordered_set<const void *> there;
  std::unordered_map<const void *, std::vector<CuteCameraSlot>> cameras;
  std::unordered_map<const void *, CuteResultTexture> results;
  std::atomic<bool> over{false};
};

static CuteExtensions &cuteExtensions() {
  static CuteExtensions *all = new CuteExtensions;
  return *all;
}

//  The frame data Qt has handed an extension of this thread right now, and
//  the nodes of its layer, read once in each call and only when an id is
//  looked for: no node is removed while Qt is in that call.
struct CuteFrame {
  const QSSGFrameData *data = nullptr;
  bool read = false;
  std::unordered_set<CuteId> nodes;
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

//  Told by the destructor of an extension Python made, on the thread that
//  deletes it: Python lets go of the object of the program.
typedef void (*CuteExtensionEnd)(const void *);

//  Takes an extension out of what is known. Qt drops the texture of an
//  extension of its own type 'RenderExtension' by itself, and of no other,
//  so it is taken back here: Qt deletes an extension that has one while the
//  context the frame data names is there.
static void cuteExtensionGone(
    const QSSGRenderGraphObject *extension, CuteExtensionEnd end) {
  CuteExtensions &all = cuteExtensions();
  bool hasResult = false;
  {
    const std::lock_guard<std::mutex> lock(all.mutex);
    all.there.erase(extension);
    hasResult = all.results.count(extension) != 0;
  }
  if (hasResult) {
    std::unique_lock<std::mutex> lock(all.mutex);
    const CuteResultTexture held = all.results.at(extension);
    all.results.erase(extension);
    lock.unlock();
    if (extension->type != QSSGRenderGraphObject::Type::RenderExtension) {
      QSSGRenderExtensionHelpers::registerRenderResult(
          held.data, QSSGExtensionId(quintptr(extension)), nullptr);
    }
  }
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
    all.there.insert(static_cast<const QSSGRenderGraphObject *>(this));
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

//  a Python function taken by a CuteQSSGRenderExtension, for the function
//  named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSSGRenderExtension(
    QSSGRenderGraphObject *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSSGRenderExtension *>(self)->take(key, call);
}

//  a Python function taken by a CuteQSSGRenderTextureProviderExtension, for
//  the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSSGRenderTextureProviderExtension(
    QSSGRenderGraphObject *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSSGRenderTextureProviderExtension *>(self)->take(
      key, call);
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

//  Whether an address is that of an extension Python made that is there
extern "C" Q_DECL_EXPORT
bool ritual_cute_render_is_extension(CuteId id) {
  CuteExtensions &all = cuteExtensions();
  const std::lock_guard<std::mutex> lock(all.mutex);
  return all.there.count(reinterpret_cast<const void *>(quintptr(id))) != 0;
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
extern "C" Q_DECL_EXPORT
CuteId ritual_cute_render_helpers_create_renderables(
    const QSSGFrameData *frameData,
    CuteId prepId,
    const QSSGNodeIdList *nodes,
    unsigned int flags) {
  return static_cast<CuteId>(QSSGRenderHelpers::createRenderables(
      *frameData, static_cast<QSSGPrepContextId>(prepId), *nodes,
      QSSGRenderHelpers::CreateFlags::fromInt(flags)));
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

//  static void QSSGRenderExtensionHelpers::registerRenderResult(const
//      QSSGFrameData &frameData, QSSGExtensionId extension, QRhiTexture
//      *texture)
//  Qt keeps the texture by its address and reads it at each frame, so it is
//  noted for the end of the extension and for that of the texture.
extern "C" Q_DECL_EXPORT
void ritual_cute_extension_helpers_register_render_result(
    const QSSGFrameData *frameData,
    CuteId extension,
    QRhiTexture *texture) {
  CuteExtensions &all = cuteExtensions();
  const void *owner = reinterpret_cast<const void *>(quintptr(extension));
  {
    const std::lock_guard<std::mutex> lock(all.mutex);
    all.results.erase(owner);
    if (texture) {
      all.results.emplace(owner, CuteResultTexture{*frameData, texture});
    }
  }
  QSSGRenderExtensionHelpers::registerRenderResult(
      *frameData, static_cast<QSSGExtensionId>(extension), texture);
}

//  Takes a texture back from every extension it is registered for, as the
//  program removes it
extern "C" Q_DECL_EXPORT
void ritual_cute_extension_helpers_take_back(const QRhiTexture *texture) {
  CuteExtensions &all = cuteExtensions();
  std::vector<std::pair<const void *, QSSGFrameData>> found;
  {
    const std::lock_guard<std::mutex> lock(all.mutex);
    for (auto it = all.results.begin(); it != all.results.end();) {
      if (it->second.texture == texture) {
        found.emplace_back(it->first, it->second.data);
        it = all.results.erase(it);
      } else {
        ++it;
      }
    }
  }
  for (const auto &one : found) {
    QSSGRenderExtensionHelpers::registerRenderResult(
        one.second, QSSGExtensionId(quintptr(one.first)), nullptr);
  }
}
