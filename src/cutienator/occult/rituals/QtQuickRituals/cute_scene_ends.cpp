//  Written by hand on 2026-12-22, whole, and kept by hand (the ledger's
//  P215): how Python is told that a node, a geometry, a material or a shader
//  of the scene graph of Qt Quick goes. None of them is a QObject, so Qt
//  tells nobody that it removed one, as a node removes its children, and its
//  geometry and its material where a flag says so.
//
//  - One Python makes is of a Cute++ class, whose destructor calls
//    'cuteSceneEnd'; each ritual file of such a class declares that.
//  - A node Qt makes for the program, as 'QQuickWindow::createImageNode'
//    does, is given one child more, a 'CuteSceneMark', which it removes as
//    it goes itself. The child draws nothing, and the rituals of QSGNode and
//    the Cute++ class of QSGNodeVisitor pass over it.
//  - Any other is looked for where the program found it, before each use;
//    see 'ritual_cute_scene_is_there' and 'SoughtUgly'.
#include <QtQuick/qsggeometry.h>
#include <QtQuick/qsgmaterial.h>
#include <QtQuick/qsgnode.h>
#include <atomic>
#include <typeinfo>

//  The function of Python that is told: the address of what goes, and that
//  of the geometry a node is about to remove with itself, or null. It says
//  whether Python goes on using that geometry, and so removes it later.
typedef bool (*CuteSceneCall)(const void *, const void *);
static std::atomic<void *> cuteSceneCall{nullptr};

static bool cuteSceneTell(const void *object, const void *geometry) {
  void *call = cuteSceneCall.load();
  return call && reinterpret_cast<CuteSceneCall>(call)(object, geometry);
}

//  Tells Python that an object of the scene graph goes, while all it had of
//  Qt is still there.
void cuteSceneEnd(const void *object) { cuteSceneTell(object, nullptr); }

//  The same for a node with a geometry. One that is the node's own, and
//  whose memory something of Python still reads, as an array of numpy, is
//  left to Python.
void cuteSceneEndOf(QSGBasicGeometryNode *node) {
  const bool owns = node->flags() & QSGNode::OwnsGeometry;
  if (cuteSceneTell(node, owns ? node->geometry() : nullptr))
    node->setFlag(QSGNode::OwnsGeometry, false);
}

//  The child that tells of the end of a node Qt made.
class CuteSceneMark : public QSGNode {
public:
  explicit CuteSceneMark(QSGNode *node) : watched(node) {}
  ~CuteSceneMark() override { cuteSceneEnd(watched); }

private:
  QSGNode *const watched;
};

//  Says whether a node is such a child, which no program is shown.
bool cuteIsSceneMark(const QSGNode *node) {
  return node->type() == QSGNode::BasicNodeType
      && typeid(*node) == typeid(CuteSceneMark);
}

//  Takes the mark out of a node for as long as something is done with all
//  its children, and gives it, or null where the node has none. The caller
//  appends it again.
QSGNode *cuteTakeSceneMark(QSGNode *node) {
  for (QSGNode *each = node->firstChild(); each;
       each = each->nextSibling()) {
    if (!cuteIsSceneMark(each)) continue;
    node->removeChildNode(each);
    return each;
  }
  return nullptr;
}

//  Takes the function of Python to tell, or null for none any more, as
//  Python ends.
extern "C" Q_DECL_EXPORT
void ritual_cute_scene_tell(void *call) { cuteSceneCall.store(call); }

//  Has a node Qt made tell of its end from now on. Called once for each.
extern "C" Q_DECL_EXPORT
void ritual_cute_scene_mark(QSGNode *node) {
  node->appendChildNode(new CuteSceneMark(node));
}

//  Says why a node cannot become a child of another one, where Qt only
//  asserts: 1 for one that has a parent already, 2 for that other one itself
//  or one above it; 0 where it can.
extern "C" Q_DECL_EXPORT
int ritual_cute_scene_may_take(const QSGNode *self, const QSGNode *node) {
  if (node->parent()) return 1;
  for (const QSGNode *each = self; each; each = each->parent()) {
    if (each == node) return 2;
  }
  return 0;
}

//  Says whether an object of the scene graph is still where it was found
//  from another one that is there. Only its address is looked at, as it may
//  be gone. The numbers are those of 'SoughtUgly.__ways__'.
extern "C" Q_DECL_EXPORT
bool ritual_cute_scene_is_there(const void *from, const void *to, int way) {
  switch (way) {
  case 0:  // above a node
    for (const QSGNode *each = static_cast<const QSGNode *>(from)->parent();
         each; each = each->parent()) {
      if (each == to) return true;
    }
    return false;
  case 1:  // among the children of a node
    for (const QSGNode *each =
             static_cast<const QSGNode *>(from)->firstChild();
         each; each = each->nextSibling()) {
      if (each == to) return true;
    }
    return false;
  case 2:  // the geometry of a node
    return static_cast<const QSGBasicGeometryNode *>(from)->geometry() == to;
  case 3: {  // a material of a node
    const QSGGeometryNode *node = static_cast<const QSGGeometryNode *>(from);
    return node->material() == to || node->opaqueMaterial() == to;
  }
  case 4: {  // a vertex of a geometry
    const QSGGeometry *geometry = static_cast<const QSGGeometry *>(from);
    const quintptr first = quintptr(geometry->vertexData());
    const quintptr size = geometry->sizeOfVertex();
    const quintptr place = quintptr(to) - first;
    return first && quintptr(to) >= first && size && place % size == 0
        && place / size < quintptr(geometry->vertexCount());
  }
  }
  return false;
}
