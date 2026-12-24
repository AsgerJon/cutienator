//  Written by hand on 2026-12-24, whole, and kept by hand (the ledger's
//  P275): a component of Qt 3D leaves its entities before it leaves the
//  scene.
//
//  'QEntity::removeComponent' notes for the next frame which component was
//  taken out, and the QChangeArbiter of the scene keeps that note. Where the
//  component itself is gone by then, the note is thrown away or skipped, and
//  what draws the entity goes on looking for a light, a layer or a material
//  that is no more: that ended the program, in C++ alone as well. So a
//  component that is to go waits until a frame has read the note:
//
//  - one removed by 'deleteLater', which is taken out of its entities first,
//  - one in the tree of a node that goes, where an entity outside of that
//    tree has it: it is moved to that entity until then,
//  - one given another parent, or none, that is not in the scene: it has the
//    new parent at once, and what draws it goes a frame later.
//
//  Qt tells nobody when it has read the notes; they are looked for, seldom
//  where no frame comes, as in a window that is hidden.
//
//  A QRenderSettings waits for nothing: no entity is asked for it. All those
//  of a scene are read into one place, where one that stays on would put its
//  frame graph once more.
//
//  A QRenderCapture waits so too (the ledger's P276), until the picture
//  asked for has come: what draws looks it up as that is there, and ended
//  the program where it had gone. How many frames that takes depends on what
//  draws. One that is not drawn gets no picture, and goes after enough
//  frames for any that was on its way.
#include <QtCore/qbasictimer.h>
#include <QtCore/qcoreevent.h>
#include <QtCore/qhash.h>
#include <QtCore/qlist.h>
#include <QtCore/qobject.h>
#include <QtCore/qpointer.h>
#include <QtCore/qset.h>
#include <QtCore/qthread.h>
#include <QtCore/qvariant.h>
#include <Qt3DCore/qaspectengine.h>
#include <Qt3DCore/qcomponent.h>
#include <Qt3DCore/qentity.h>
#include <Qt3DCore/qnode.h>
#include <Qt3DCore/private/qchangearbiter_p.h>
#include <Qt3DCore/private/qnode_p.h>
#include <Qt3DCore/private/qscene_p.h>
#include <algorithm>
#include <utility>

//  Of cute_skeletons.cpp.
void cuteKeepJoints();
//  See cute_held_parts.cpp.
bool cuteKeepHeldParts(Qt3DCore::QNode *node, Qt3DCore::QNode *parent);
extern "C" void ritual_cute_node_used(Qt3DCore::QNode *node);
//  See cute_points.cpp.
void cuteLookAtPoints(Qt3DCore::QNode *node);

namespace {

using Qt3DCore::QChangeArbiter;
using Qt3DCore::QComponent;
using Qt3DCore::QEntity;
using Qt3DCore::QNode;
using Qt3DCore::QNodePrivate;

//  The notes no frame has read yet: which entity got or lost which
//  component.
struct CuteNotes : QChangeArbiter {
  static const QList<Qt3DCore::ComponentRelationshipChange> &of(
      const QChangeArbiter *arbiter) {
    return arbiter->*(&CuteNotes::m_dirtyEntityComponentNodeChanges);
  }

  //  Whether the next frame reads a node anew.
  static bool isToRead(const QChangeArbiter *arbiter, QNode *node) {
    return (arbiter->*(&CuteNotes::m_dirtyFrontEndNodes)).contains(node);
  }
};

bool isInside(const QNode *node, const QNode *top) {
  while (node && node != top) node = node->parentNode();
  return node;
}

QList<QComponent *> componentsFrom(QNode *top) {
  QList<QComponent *> found = top->findChildren<QComponent *>();
  if (auto *own = qobject_cast<QComponent *>(top)) found.prepend(own);
  return found;
}

//  Whether what draws an entity looks for the component.
bool isLookedFor(const QComponent *component) {
  return !component->inherits("Qt3DRender::QRenderSettings");
}

//  Takes the components in the tree of a node out of each entity outside. A
//  program hears of it and may do anything then, so nothing is held bare
//  meanwhile, here and below.
void takeOut(QNode *top) {
  QList<std::pair<QPointer<QEntity>, QPointer<QComponent>>> each;
  for (QComponent *component : componentsFrom(top)) {
    for (QEntity *entity : component->entities())
      if (!isInside(entity, top)) each.append({entity, component});
  }
  for (const auto &[entity, component] : std::as_const(each))
    if (entity && component) entity->removeComponent(component);
}

//  An entity outside of the tree of a node with a note about a component
//  inside of it that no frame has read, or none.
QEntity *awaiting(QNode *top) {
  const QChangeArbiter *arbiter = QNodePrivate::get(top)->m_changeArbiter;
  if (!arbiter || CuteNotes::of(arbiter).isEmpty()) return nullptr;
  const QList<QComponent *> inside = componentsFrom(top);
  for (const auto &note : CuteNotes::of(arbiter)) {
    const bool about = std::any_of(
        inside.begin(), inside.end(),
        [&note](const QComponent *component) {
          return component == note.subNode && isLookedFor(component);
        });
    if (about && !isInside(note.node, top))
      return static_cast<QEntity *>(note.node);
  }
  return nullptr;
}

//  The entities with a note about a component that no frame has read.
QList<QEntity *> notedFor(const QComponent *component) {
  QList<QEntity *> found;
  const auto *arbiter = QNodePrivate::get(component)->m_changeArbiter;
  if (!arbiter || !isLookedFor(component)) return found;
  for (const auto &note : CuteNotes::of(arbiter)) {
    if (note.subNode == component)
      found.append(static_cast<QEntity *>(note.node));
  }
  return found;
}

//  Gives a node another parent, and lets it stay in its scene for now.
void moveAlone(QNode *node, QNode *parent) {
  QNode *before = node->parentNode();
  static_cast<QObject *>(node)->setParent(parent);
  QNodePrivate::get(node)->m_parentId =
      parent ? parent->id() : Qt3DCore::QNodeId();
  if (before) QNodePrivate::get(before)->update();
  const bool wasQuiet = node->blockNotifications(true);
  emit node->parentChanged(parent);
  node->blockNotifications(wasQuiet);
}

//  One for each thread that has nodes, which is never removed.
class CuteLeaving final : public QObject {
public:
  static CuteLeaving *here() {
    static thread_local CuteLeaving *one = nullptr;
    if (!one) one = new CuteLeaving;
    return one;
  }

  //  Hears of the removal of a component.
  void hear(QComponent *component) {
    if (component->thread() == thread()) component->installEventFilter(this);
  }

  //  Hears of the end of each node a component goes with, where an entity
  //  that has it does not go with them.
  void hearAbove(const QEntity *entity, const QComponent *component) {
    if (!isInside(entity, component->parentNode())) hearUp(component);
  }

  void hearUp(const QNode *node) {
    if (node->thread() != thread()) return;
    for (QNode *up = node->parentNode(); up; up = up->parentNode()) {
      if (m_heard.contains(up)) continue;
      m_heard.insert(up);
      connect(up, &QNode::nodeDestroyed, this, [this, up] {
        m_heard.remove(up);
        goes(up);
      });
    }
  }

  //  A node was asked for a picture, which a reply is to get.
  void expect(QNode *node, QObject *reply) {
    if (node->thread() != thread()) return;
    if (!m_expected.contains(node)) {
      node->installEventFilter(this);
      connect(node, &QNode::nodeDestroyed, this,
              [this, node] { m_expected.remove(node); });
    }
    clear(m_expected[node]);
    m_expected[node].append(reply);
    hearUp(node);
  }

  //  Lets go of the replies that have their pictures.
  static void clear(QList<QPointer<QObject>> &replies) {
    replies.removeIf([](const QPointer<QObject> &reply) {
      return !reply || reply->property("complete").toBool();
    });
  }

  //  Those in the tree of a node whose pictures have not come.
  QList<QNode *> expecting(const QNode *top) {
    QList<QNode *> found;
    for (auto one = m_expected.begin(); one != m_expected.end(); ++one) {
      clear(*one);
      if (!one->isEmpty() && isInside(one.key(), top))
        found.append(one.key());
    }
    return found;
  }

  void hearAllFrom(QNode *top) {
    for (const QNode *node : expecting(top)) hearUp(node);
    for (const QComponent *component : componentsFrom(top)) {
      for (const QEntity *entity : component->entities())
        hearAbove(entity, component);
      for (const QEntity *entity : notedFor(component))
        hearAbove(entity, component);
    }
    QList<QEntity *> entities = top->findChildren<QEntity *>();
    if (auto *own = qobject_cast<QEntity *>(top)) entities.append(own);
    for (const QEntity *entity : std::as_const(entities)) {
      for (const QComponent *component : entity->components())
        hearAbove(entity, component);
    }
  }

  void waitFor(QNode *node, bool isRemoved) {
    bool isNew = true;
    for (Waiting &one : m_waiting) {
      if (one.node != node) continue;
      one.isRemoved = one.isRemoved || isRemoved;
      isNew = false;
    }
    if (isNew) {
      const auto *scene = QNodePrivate::get(node)->m_scene;
      QObject *engine = scene ? scene->engine() : nullptr;
      m_waiting.append({node, engine, isRemoved, 0});
      if (engine) {
        connect(engine, &QObject::destroyed, this, &CuteLeaving::endScene,
                Qt::UniqueConnection);
      }
    }
    if (!expecting(node).isEmpty()) QNodePrivate::get(node)->update();
    m_pause = 10;
    m_timer.start(m_pause, this);
  }

  bool eventFilter(QObject *object, QEvent *event) override {
    if (event->type() != QEvent::DeferredDelete) return false;
    auto *node = qobject_cast<QNode *>(object);
    if (!node || !QNodePrivate::get(node)->m_changeArbiter) return false;
    if (qobject_cast<QComponent *>(node)) takeOut(node);
    if (!awaiting(node) && expecting(node).isEmpty()) return false;
    waitFor(node, true);
    return true;
  }

protected:
  void timerEvent(QTimerEvent *event) override {
    if (event->timerId() != m_timer.timerId())
      return QObject::timerEvent(event);
    bool wasRead = false;
    const QList<Waiting> waiting = m_waiting;
    for (const Waiting &one : waiting) {
      if (isToWait(one, &wasRead)) continue;
      bool isRemoved = one.isRemoved;
      m_waiting.removeIf([&one, &isRemoved](const Waiting &other) {
        const bool isSame = other.node == one.node;
        isRemoved = isRemoved || (isSame && other.isRemoved);
        return !other.node || isSame;
      });
      if (one.node && isRemoved) delete one.node.data();
      else if (one.node) leaveNow(one.node);
    }
    m_pause = wasRead ? 10 : std::min(2 * m_pause, 1000);
    if (m_waiting.isEmpty()) m_timer.stop();
    else m_timer.start(m_pause, this);
  }

private:
  struct Waiting {
    QPointer<QNode> node;
    QObject *engine;
    bool isRemoved;
    int frames;
  };

  //  More frames than any picture is on its way.
  static constexpr int enough = 10;

  bool isToWait(const Waiting &one, bool *wasRead) {
    const QPointer<QNode> node = one.node;
    if (!node || !QNodePrivate::get(node)->m_changeArbiter) return false;
    if (one.isRemoved && qobject_cast<QComponent *>(node)) takeOut(node);
    if (!node) return false;
    if (awaiting(node)) return true;
    if (expecting(node).isEmpty()) return false;
    const auto *arbiter = QNodePrivate::get(node)->m_changeArbiter;
    if (arbiter && CuteNotes::isToRead(arbiter, node)) return true;
    //  A frame has read it. It is drawn on for a while, for a picture that
    //  is to come, and then no more, for one that is on its way.
    *wasRead = true;
    for (Waiting &other : m_waiting)
      if (other.node == node) other.frames++;
    if (one.frames + 1 > 2 * enough) return false;
    if (one.frames + 1 == enough && one.isRemoved) node->setEnabled(false);
    if (!node) return false;
    QNodePrivate::get(node)->markDirty(Qt3DCore::QScene::AllDirty);
    QNodePrivate::get(node)->update();
    return true;
  }

  //  A node ends, with its tree still whole.
  void goes(QNode *top) {
    if (!QNodePrivate::get(top)->m_changeArbiter) return;
    takeOut(top);
    QList<QPointer<QComponent>> components;
    for (QComponent *component : componentsFrom(top))
      components.append(component);
    for (const auto &component : std::as_const(components)) {
      if (!component) continue;
      QEntity *stays = nullptr;
      for (QEntity *entity : notedFor(component))
        if (!isInside(entity, top)) stays = entity;
      if (!stays) continue;
      component->setParent(stays);
      if (!component) continue;
      hearAllFrom(component);
      waitFor(component, true);
    }
    QList<QPointer<QNode>> nodes;
    for (QNode *node : expecting(top)) nodes.append(node);
    for (const auto &node : std::as_const(nodes)) {
      if (!node || node == top) continue;
      moveAlone(node, nullptr);
      if (node) waitFor(node, true);
    }
  }

  //  Qt takes a node out of a scene as its parent changes: from one that is
  //  nowhere to none, and then to the one it has got.
  static void leaveNow(QNode *node) {
    QNode *parent = node->parentNode();
    auto *own = QNodePrivate::get(node);
    if (!own->m_hasBackendNode) return;
    if (parent && QNodePrivate::get(parent)->m_hasBackendNode
        && QNodePrivate::get(parent)->m_scene == own->m_scene)
      return;
    const QSignalBlocker quiet(node);
    QNode nowhere;
    static_cast<QObject *>(node)->setParent(&nowhere);
    node->setParent(static_cast<QNode *>(nullptr));
    if (parent) node->setParent(parent);
  }

  //  The scene ended first: what waits outside of its tree forgets it.
  void endScene(QObject *engine) {
    for (Waiting &one : m_waiting) {
      if (one.engine != engine || !one.node) continue;
      one.engine = nullptr;
      QList<QNode *> nodes = one.node->findChildren<QNode *>();
      nodes.append(one.node);
      for (QNode *node : std::as_const(nodes)) {
        auto *own = QNodePrivate::get(node);
        own->setArbiter(nullptr);
        own->setScene(nullptr);
        own->m_hasBackendNode = false;
      }
    }
  }

  QList<Waiting> m_waiting;
  QSet<const QNode *> m_heard;
  QHash<QNode *, QList<QPointer<QObject>>> m_expected;
  QBasicTimer m_timer;
  int m_pause = 10;
};

}  // namespace

//  Called as Python meets a node that C++ or QML made.
extern "C" Q_DECL_EXPORT
void ritual_cute_node_stands(Qt3DCore::QNode *node) {
  if (auto *component = qobject_cast<QComponent *>(node))
    CuteLeaving::here()->hear(component);
  CuteLeaving::here()->hearAllFrom(node);
  ritual_cute_node_used(node);
  cuteLookAtPoints(node);
}

//  Called as a QRenderCapture is asked for a picture.
extern "C" Q_DECL_EXPORT
void ritual_cute_picture_awaited(Qt3DCore::QNode *node, QObject *reply) {
  CuteLeaving::here()->expect(node, reply);
}

//  Called with each component an entity gets or loses.
void cuteHearComponent(QEntity *entity, QComponent *component) {
  if (!component) return;
  CuteLeaving::here()->hear(component);
  CuteLeaving::here()->hearAbove(entity, component);
}

//  In place of 'QNode::setParent'.
void cuteSetParentOfNode(QNode *node, QNode *parent) {
  if (cuteKeepHeldParts(node, parent)) return;
  auto *own = QNodePrivate::get(node);
  auto *above = parent ? QNodePrivate::get(parent) : nullptr;
  if (above && above->m_scene && above->m_scene == own->m_scene)
    above->_q_ensureBackendNodeCreated();
  const bool isDrawn = above && above->m_hasBackendNode;
  const bool isOther = isDrawn && above->m_scene != own->m_scene;
  if (!own->m_hasBackendNode || (isDrawn && !isOther)) {
    node->setParent(parent);
  } else {
    takeOut(node);
    if (!awaiting(node) && CuteLeaving::here()->expecting(node).isEmpty()) {
      if (isOther) {
        //  Out of the one scene first, which Qt leaves out.
        const QSignalBlocker quiet(node);
        node->setParent(static_cast<QNode *>(nullptr));
      }
      node->setParent(parent);
    } else if (node->parentNode() != parent) {
      moveAlone(node, parent);
      CuteLeaving::here()->waitFor(node, false);
    }
  }
  CuteLeaving::here()->hearAllFrom(node);
  cuteKeepJoints();
}
