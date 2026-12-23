//  Written by hand on 2026-12-22, whole, and kept by hand (the ledger's
//  P197): the rituals of QQuick3DExtensionHelpers, which gives the ids of
//  the objects of a 3D scene. Qt declares it in the folder 'ssg' of
//  QtQuick3D, "part of the QtQuick3D API, with limited compatibility
//  guarantees".
//
//  An id is the address of what Qt draws for an object, which Qt removes
//  and makes anew as it sees fit, and reads without a look. So the object
//  each id was asked of is noted here, and 'ritual_cute_front_look' asks
//  that object again: an id it no longer gives is of no use any more.
#include <QtQuick3D/ssg/qquick3dextensionhelpers.h>
#include <QtQuick3D/qquick3dobject.h>
#include <atomic>
#include <mutex>
#include <unordered_map>
#include <unordered_set>

typedef unsigned long long CuteId;

//  What an id was asked as
enum CuteFrontKind { CuteNode, CuteResource, CuteCamera, CuteExtension };

struct CuteFront {
  const QQuick3DObject *object;
  CuteFrontKind kind;
};

//  The objects the ids were asked of, each while it is there: Qt tells of
//  the end of one in the destructor of its QObject, and waits there while
//  another thread asks it. Never removed, as an object may go last of all.
struct CuteFronts {
  std::mutex mutex;
  std::unordered_map<CuteId, CuteFront> given;
  std::unordered_set<const QQuick3DObject *> watched;
};

static CuteFronts &cuteFronts() {
  static CuteFronts *all = new CuteFronts;
  return *all;
}

//  Asks an object for its id, as the kind of thing it was asked as
static CuteId cuteAsk(const QQuick3DObject &object, CuteFrontKind kind) {
  switch (kind) {
  case CuteNode:
    return static_cast<CuteId>(QQuick3DExtensionHelpers::getNodeId(object));
  case CuteResource:
    return static_cast<CuteId>(
        QQuick3DExtensionHelpers::getResourceId(object));
  case CuteCamera:
    return static_cast<CuteId>(
        QQuick3DExtensionHelpers::getCameraId(object));
  default:
    return static_cast<CuteId>(
        QQuick3DExtensionHelpers::getExtensionId(object));
  }
}

//  Gives the id of an object and notes whose it is
static CuteId cuteGive(QQuick3DObject *object, CuteFrontKind kind) {
  const CuteId id = cuteAsk(*object, kind);
  if (!id) return id;
  CuteFronts &all = cuteFronts();
  bool isNew = false;
  {
    const std::lock_guard<std::mutex> lock(all.mutex);
    all.given[id] = CuteFront{object, kind};
    isNew = all.watched.insert(object).second;
  }
  if (isNew) {
    QObject::connect(object, &QObject::destroyed, [object]() {
      CuteFronts &fronts = cuteFronts();
      const std::lock_guard<std::mutex> lock(fronts.mutex);
      fronts.watched.erase(object);
      for (auto it = fronts.given.begin(); it != fronts.given.end();) {
        it = it->second.object == object ? fronts.given.erase(it)
                                         : std::next(it);
      }
    });
  }
  return id;
}

//  The type of the object of the scene an id stands for, or 0 where the
//  object of the program it was asked of is gone or gives another id now
static unsigned int cuteFrontLook(CuteId id) {
  CuteFronts &all = cuteFronts();
  const std::lock_guard<std::mutex> lock(all.mutex);
  const auto found = all.given.find(id);
  if (found == all.given.end()) return 0;
  if (cuteAsk(*found->second.object, found->second.kind) != id) {
    all.given.erase(found);
    return 0;
  }
  const QSSGRenderGraphObject *node =
      reinterpret_cast<const QSSGRenderGraphObject *>(quintptr(id));
  return static_cast<unsigned int>(node->type);
}

//  Asks the layer Qt is drawing for the type of an id; see 'cuteTypeAt' of
//  QtQuick3DRuntimeRender, which asks 'cuteFrontLook' in its turn
typedef unsigned int (*CuteTypeAt)(CuteId);
static std::atomic<void *> cuteTypeAt{nullptr};

//  QQuick3DExtensionHelpers::QQuick3DExtensionHelpers()
extern "C" Q_DECL_EXPORT
QQuick3DExtensionHelpers *ritual_cute_extension_helpers_make() {
  return new QQuick3DExtensionHelpers();
}

//  QQuick3DExtensionHelpers::~QQuick3DExtensionHelpers()
extern "C" Q_DECL_EXPORT
void ritual_cute_extension_helpers_drop(QQuick3DExtensionHelpers *self) {
  delete self;
}

//  static QSSGNodeId QQuick3DExtensionHelpers::getNodeId(const
//      QQuick3DObject &node)
extern "C" Q_DECL_EXPORT
CuteId ritual_cute_extension_helpers_node_id(QQuick3DObject *node) {
  return cuteGive(node, CuteNode);
}

//  static QSSGResourceId QQuick3DExtensionHelpers::getResourceId(const
//      QQuick3DObject &resource)
extern "C" Q_DECL_EXPORT
CuteId ritual_cute_extension_helpers_resource_id(QQuick3DObject *resource) {
  return cuteGive(resource, CuteResource);
}

//  static QSSGCameraId QQuick3DExtensionHelpers::getCameraId(const
//      QQuick3DObject &camera)
extern "C" Q_DECL_EXPORT
CuteId ritual_cute_extension_helpers_camera_id(QQuick3DObject *camera) {
  return cuteGive(camera, CuteCamera);
}

//  static QSSGExtensionId QQuick3DExtensionHelpers::getExtensionId(const
//      QQuick3DObject &extension)
extern "C" Q_DECL_EXPORT
CuteId ritual_cute_extension_helpers_extension_id(
    QQuick3DObject *extension) {
  return cuteGive(extension, CuteExtension);
}

//  static QSSGRenderGraphObject::Type
//      QQuick3DExtensionHelpers::getNodeIdType(QSSGNodeId nodeId)
//  0, Qt's 'Unknown', for an id that is neither one of the scene Qt is
//  drawing, in a call of an extension, nor one an object of the program
//  gives now: the class file refuses that.
extern "C" Q_DECL_EXPORT
unsigned int ritual_cute_extension_helpers_node_id_type(CuteId nodeId) {
  void *call = cuteTypeAt.load();
  return call ? reinterpret_cast<CuteTypeAt>(call)(nodeId)
              : cuteFrontLook(nodeId);
}

//  'cuteFrontLook' itself, for the rituals of QtQuick3DRuntimeRender
extern "C" Q_DECL_EXPORT
void *ritual_cute_front_look() {
  return reinterpret_cast<void *>(&cuteFrontLook);
}

//  The function that asks the layer first
extern "C" Q_DECL_EXPORT
void ritual_cute_front_ask_layer(void *call) {
  cuteTypeAt.store(call);
}
