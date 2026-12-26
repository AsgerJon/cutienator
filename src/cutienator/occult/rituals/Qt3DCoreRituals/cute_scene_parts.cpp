//  Written by hand on 2026-12-24, whole, and kept by hand (the ledger's
//  P260): parts of a scene of Qt 3D that Qt reads without a look.
//
//  - A QSkeleton without a root joint is read as it comes into a scene, and a
//    QArmature without a skeleton in every frame: both ended the program.
//  - An entity told of a component notes its address for the next frame. A
//    component that goes before that takes itself off the list, but only
//    where it is in the scene itself; one whose parent is outside of it is
//    read after it went.
//
//  Changed by hand on 2026-12-26 (the ledger's P333): what nobody is told of
//  is set with the signals blocked, and what draws is told alone. A program
//  that heard of changes was handed the joint and the skeleton of none.
#include <QtCore/qobject.h>
#include <QtCore/qpointer.h>
#include <Qt3DCore/qabstractskeleton.h>
#include <Qt3DCore/qarmature.h>
#include <Qt3DCore/qcomponent.h>
#include <Qt3DCore/qentity.h>
#include <Qt3DCore/qjoint.h>
#include <Qt3DCore/qskeleton.h>
#include <Qt3DCore/private/qchangearbiter_p.h>
#include <Qt3DCore/private/qnode_p.h>
#include <memory>

//  See cute_held_parts.cpp.
QObject *cuteHearsNodes();

//  The joint of a skeleton that has none, and the skeleton of an armature
//  that has none: nothing hangs on them.
class CuteNoJoint : public Qt3DCore::QJoint {
public:
  using Qt3DCore::QJoint::QJoint;
};

class CuteNoSkeleton : public Qt3DCore::QSkeleton {
public:
  explicit CuteNoSkeleton(Qt3DCore::QNode *parent)
      : Qt3DCore::QSkeleton(parent) {
    setRootJoint(new CuteNoJoint(this));
  }
};

extern "C" Q_DECL_EXPORT
void ritual_cute_skeleton_always(Qt3DCore::QSkeleton *skeleton) {
  const auto none = std::make_shared<QPointer<CuteNoJoint>>();
  const auto fill = [skeleton, none] {
    //  Qt reads the root joint once, as the skeleton comes into a scene. One
    //  put there later is a joint of no skeleton to it.
    if (Qt3DCore::QNodePrivate::get(skeleton)->m_hasBackendNode) return;
    //  What it has, whatever a program says as it emits the signal itself.
    const Qt3DCore::QJoint *joint = skeleton->rootJoint();
    if (!joint) {
      *none = new CuteNoJoint(skeleton);
      const QSignalBlocker quiet(skeleton);
      skeleton->setRootJoint(*none);
      Qt3DCore::QNodePrivate::get(skeleton)->update();
    } else if (*none && *none != joint) {
      //  Qt reads the skeleton of every joint of a scene, which one that is
      //  the root of none has not.
      delete none->data();
    }
  };
  QObject::connect(
      skeleton, &Qt3DCore::QSkeleton::rootJointChanged, cuteHearsNodes(),
      fill);
  fill();
}

extern "C" Q_DECL_EXPORT
void ritual_cute_armature_always(Qt3DCore::QArmature *armature) {
  const auto none = std::make_shared<QPointer<CuteNoSkeleton>>();
  const auto fill = [armature, none] {
    const Qt3DCore::QAbstractSkeleton *skeleton = armature->skeleton();
    if (!skeleton) {
      *none = new CuteNoSkeleton(armature);
      const QSignalBlocker quiet(armature);
      armature->setSkeleton(*none);
      Qt3DCore::QNodePrivate::get(armature)->update();
    } else if (*none && *none != skeleton) {
      delete none->data();
    }
  };
  QObject::connect(
      armature, &Qt3DCore::QArmature::skeletonChanged, cuteHearsNodes(),
      fill);
  fill();
}

//  Whether a part of a scene was read by the engine that draws it.
extern "C" Q_DECL_EXPORT
bool ritual_cute_node_was_read(const Qt3DCore::QNode *node) {
  return Qt3DCore::QNodePrivate::get(node)->m_hasBackendNode;
}

//  What a program is told of them: nothing.
extern "C" Q_DECL_EXPORT
Qt3DCore::QJoint *ritual_cute_joint_told(Qt3DCore::QJoint *joint) {
  return dynamic_cast<CuteNoJoint *>(joint) ? nullptr : joint;
}

extern "C" Q_DECL_EXPORT
Qt3DCore::QAbstractSkeleton *ritual_cute_skeleton_told(
    Qt3DCore::QAbstractSkeleton *skeleton) {
  return dynamic_cast<CuteNoSkeleton *>(skeleton) ? nullptr : skeleton;
}

//  Called behind 'QEntity::addComponent', so that this is asked after what Qt
//  does itself as the component goes, which notes its address once more.
void cuteForgetAsItGoes(
    Qt3DCore::QEntity *entity, Qt3DCore::QComponent *component) {
  if (!component || Qt3DCore::QNodePrivate::get(component)->m_changeArbiter)
    return;
  QObject::connect(
      component, &Qt3DCore::QNode::nodeDestroyed, entity,
      [entity, component] {
        auto *arbiter = Qt3DCore::QNodePrivate::get(entity)->m_changeArbiter;
        if (arbiter) arbiter->removeDirtyFrontEndNode(component);
      });
}
