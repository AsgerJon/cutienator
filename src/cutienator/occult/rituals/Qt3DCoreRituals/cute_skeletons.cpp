//  Written by hand on 2026-12-24, whole, and kept by hand (the ledger's
//  P277): skeletons and joints of Qt 3D that what draws takes for granted.
//
//  - The skeleton of a QArmature is asked for its joints in every frame, and
//    ended the program where it is outside of the scene the armature is in:
//    the armature holds it then.
//  - A joint that changed, or is new in a scene, gives its pose to the
//    skeleton it is in, and ended the program where it is in none, as soon
//    as the scene has an armature: a skeleton nobody is told of has those.
//    Qt reads what joints a skeleton has as one of them gets another inverse
//    bind matrix, so the root joint of that one does.
#include <QtCore/qhash.h>
#include <QtCore/qlist.h>
#include <QtCore/qobject.h>
#include <QtCore/qpointer.h>
#include <QtCore/qset.h>
#include <QtGui/qmatrix4x4.h>
#include <Qt3DCore/qabstractskeleton.h>
#include <Qt3DCore/qarmature.h>
#include <Qt3DCore/qjoint.h>
#include <Qt3DCore/qnode.h>
#include <Qt3DCore/qskeleton.h>
#include <Qt3DCore/private/qnode_p.h>
#include <utility>

void cuteKeepJoints();
//  See cute_held_parts.cpp.
void cuteLookAtHeldParts();
QObject *cuteHearsNodes();

namespace {

using Qt3DCore::QArmature;
using Qt3DCore::QJoint;
using Qt3DCore::QNode;
using Qt3DCore::QNodePrivate;
using Qt3DCore::QSkeleton;

const QNode *topOf(const QNode *node) {
  while (node->parentNode()) node = node->parentNode();
  return node;
}

const Qt3DCore::QScene *sceneOf(const QNode *node) {
  return QNodePrivate::get(node)->m_scene;
}

//  Whether a node is in the scene of another one, and not on its way out.
bool isWith(const QNode *node, const QNode *other) {
  return sceneOf(node) == sceneOf(other) && topOf(node) == topOf(other);
}

//  Has the skeleton of an armature in its scene, whatever moves.
class CuteArmature final : public QObject {
public:
  explicit CuteArmature(QArmature *armature) : m_armature(armature) {
    connect(armature, &QArmature::skeletonChanged, this,
            &CuteArmature::look);
    look();
  }

  void look() {
    m_isToLook = true;
    if (m_isLooking) return;
    m_isLooking = true;
    //  A program may hear of a change below, and make another.
    while (std::exchange(m_isToLook, false)) lookOnce();
    m_isLooking = false;
    cuteKeepJoints();
  }

private:
  void lookOnce() {
    auto *skeleton = m_armature->skeleton();
    const auto *scene = sceneOf(m_armature);
    if (skeleton && scene && !isWith(skeleton, m_armature)) {
      const auto *other = sceneOf(skeleton);
      //  The other scene goes on drawing by it.
      if (other && other != scene) m_armature->setSkeleton(nullptr);
      else skeleton->setParent(m_armature);
    }
    for (const auto &link : std::as_const(m_links)) disconnect(link);
    m_links.clear();
    hearUp(m_armature);
    if (m_armature->skeleton()) hearUp(m_armature->skeleton());
  }

  void hearUp(QNode *node) {
    for (; node; node = node->parentNode())
      m_links.append(connect(
          node, &QNode::parentChanged, this, &CuteArmature::look));
  }

  QArmature *const m_armature;
  QList<QMetaObject::Connection> m_links;
  bool m_isLooking = false;
  bool m_isToLook = false;
};

//  Has the joints of a scene that are in no skeleton of it.
class CuteStrays final : public QSkeleton {
public:
  explicit CuteStrays(QNode *parent) : QSkeleton(parent) {
    setRootJoint(new QJoint(this));
  }

  void take(const QSet<QJoint *> &joints) {
    const auto had = rootJoint()->childJoints();
    bool isOther = false;
    for (QJoint *joint : had) {
      if (joints.contains(joint)) continue;
      rootJoint()->removeChildJoint(joint);
      isOther = true;
    }
    for (QJoint *joint : joints) {
      if (had.contains(joint)) continue;
      rootJoint()->addChildJoint(joint);
      isOther = true;
    }
    if (!isOther) return;
    //  Another one each time: a frame may read what changed twice.
    m_changes = (m_changes + 1) % 100000;
    QMatrix4x4 matrix;
    matrix.translate(float(m_changes), 0.f, 0.f);
    rootJoint()->setInverseBindMatrix(matrix);
  }

private:
  int m_changes = 0;
};

//  What Python made or met, by its address. Never removed itself: a node may
//  go after everything of this file has.
struct CuteKnown {
  QHash<QArmature *, CuteArmature *> armatures;
  QSet<QSkeleton *> skeletons;
  QSet<QJoint *> joints;
  QHash<const Qt3DCore::QScene *, QPointer<CuteStrays>> strays;
  bool isKeeping = false;
};

CuteKnown &known() {
  static CuteKnown *one = new CuteKnown;
  return *one;
}

void addAll(QJoint *joint, QSet<QJoint *> *found) {
  if (!joint || found->contains(joint)) return;
  found->insert(joint);
  for (QJoint *child : joint->childJoints()) addAll(child, found);
}

}  // namespace

//  Called wherever a node, a joint or a skeleton may have come or gone.
void cuteKeepJoints() {
  auto &all = known();
  if (all.joints.isEmpty() || all.armatures.isEmpty() || all.isKeeping)
    return;
  all.isKeeping = true;
  QHash<const Qt3DCore::QScene *, QArmature *> drawn;
  for (QArmature *armature : all.armatures.keys())
    if (sceneOf(armature)) drawn.insert(sceneOf(armature), armature);
  for (auto one = drawn.cbegin(); one != drawn.cend(); ++one) {
    QSet<QJoint *> owned;
    for (QSkeleton *skeleton : std::as_const(all.skeletons)) {
      if (sceneOf(skeleton) == one.key())
        addAll(skeleton->rootJoint(), &owned);
    }
    QSet<QJoint *> alone;
    for (QJoint *joint : std::as_const(all.joints)) {
      if (sceneOf(joint) == one.key() && !owned.contains(joint))
        alone.insert(joint);
    }
    QPointer<CuteStrays> &has = all.strays[one.key()];
    if (!has && alone.isEmpty()) continue;
    if (!has) has = new CuteStrays(one.value());
    has->take(alone);
  }
  all.strays.removeIf([](const auto &one) { return !one.value(); });
  all.isKeeping = false;
}

//  Called with each node Python makes or meets.
extern "C" Q_DECL_EXPORT
void ritual_cute_node_used(QNode *node) {
  auto &all = known();
  if (auto *armature = qobject_cast<QArmature *>(node)) {
    if (all.armatures.contains(armature)) return;
    all.armatures.insert(armature, nullptr);
    QObject::connect(armature, &QNode::nodeDestroyed, cuteHearsNodes(),
                     [armature] {
      delete known().armatures.take(armature);
      //  Those that hang on it go with it, and get another one.
      known().strays.removeIf([armature](const auto &one) {
        return !one.value() || one.value()->parentNode() == armature;
      });
      cuteKeepJoints();
    });
    all.armatures[armature] = new CuteArmature(armature);
  } else if (auto *skeleton = qobject_cast<QSkeleton *>(node)) {
    if (all.skeletons.contains(skeleton)) return;
    all.skeletons.insert(skeleton);
    QObject::connect(skeleton, &QNode::nodeDestroyed, cuteHearsNodes(),
                     [skeleton] {
      known().skeletons.remove(skeleton);
      cuteKeepJoints();
    });
    QObject::connect(skeleton, &QSkeleton::rootJointChanged,
                     cuteHearsNodes(), [] { cuteKeepJoints(); });
  } else if (auto *joint = qobject_cast<QJoint *>(node)) {
    if (all.joints.contains(joint)) return;
    all.joints.insert(joint);
    QObject::connect(joint, &QNode::nodeDestroyed, cuteHearsNodes(),
                     [joint] { known().joints.remove(joint); });
  } else {
    return;
  }
  cuteKeepJoints();
}

//  Whether a joint is in a skeleton that what draws has read.
extern "C" Q_DECL_EXPORT
bool ritual_cute_joint_was_read(QJoint *joint) {
  for (QSkeleton *skeleton : std::as_const(known().skeletons)) {
    if (!QNodePrivate::get(skeleton)->m_hasBackendNode) continue;
    QSet<QJoint *> owned;
    addAll(skeleton->rootJoint(), &owned);
    if (owned.contains(joint)) return true;
  }
  return false;
}

//  Called as an engine has got its scene, of which no node tells.
extern "C" Q_DECL_EXPORT
void ritual_cute_scene_given() {
  cuteLookAtHeldParts();
  for (QArmature *armature : known().armatures.keys())
    if (auto *one = known().armatures.value(armature)) one->look();
}
