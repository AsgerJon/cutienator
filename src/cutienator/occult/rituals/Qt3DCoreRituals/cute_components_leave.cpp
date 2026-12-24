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
#include <QtCore/qbasictimer.h>
#include <QtCore/qcoreevent.h>
#include <QtCore/qlist.h>
#include <QtCore/qobject.h>
#include <QtCore/qpointer.h>
#include <QtCore/qset.h>
#include <QtCore/qthread.h>
#include <Qt3DCore/qaspectengine.h>
#include <Qt3DCore/qcomponent.h>
#include <Qt3DCore/qentity.h>
#include <Qt3DCore/qnode.h>
#include <Qt3DCore/private/qchangearbiter_p.h>
#include <Qt3DCore/private/qnode_p.h>
#include <Qt3DCore/private/qscene_p.h>
#include <algorithm>
#include <utility>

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

//  Takes the components in the tree of a node out of each entity outside.
void takeOut(QNode *top) {
  for (QComponent *component : componentsFrom(top)) {
    for (QEntity *entity : component->entities())
      if (!isInside(entity, top)) entity->removeComponent(component);
  }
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
    QNode *up = component->parentNode();
    if (!up || up->thread() != thread() || isInside(entity, up)) return;
    for (; up; up = up->parentNode()) {
      if (m_heard.contains(up)) continue;
      m_heard.insert(up);
      connect(up, &QNode::nodeDestroyed, this, [this, up] {
        m_heard.remove(up);
        goes(up);
      });
    }
  }

  void hearAllFrom(QNode *top) {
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
      m_waiting.append({node, engine, isRemoved});
      if (engine) {
        connect(engine, &QObject::destroyed, this, &CuteLeaving::endScene,
                Qt::UniqueConnection);
      }
    }
    m_pause = 10;
    m_timer.start(m_pause, this);
  }

  bool eventFilter(QObject *object, QEvent *event) override {
    if (event->type() != QEvent::DeferredDelete) return false;
    auto *component = qobject_cast<QComponent *>(object);
    if (!component || !QNodePrivate::get(component)->m_changeArbiter)
      return false;
    takeOut(component);
    if (!awaiting(component)) return false;
    waitFor(component, true);
    return true;
  }

protected:
  void timerEvent(QTimerEvent *event) override {
    if (event->timerId() != m_timer.timerId())
      return QObject::timerEvent(event);
    //  What a program does as one goes may add to the list.
    for (qsizetype i = 0; i < m_waiting.size();) {
      const Waiting one = m_waiting.at(i);
      if (one.node && QNodePrivate::get(one.node)->m_changeArbiter) {
        if (one.isRemoved) takeOut(one.node);
        if (awaiting(one.node)) {
          i++;
          continue;
        }
      }
      m_waiting.removeAt(i);
      if (one.node && one.isRemoved) delete one.node.data();
      else if (one.node) leaveNow(one.node);
    }
    m_pause = std::min(2 * m_pause, 1000);
    if (m_waiting.isEmpty()) m_timer.stop();
    else m_timer.start(m_pause, this);
  }

private:
  struct Waiting {
    QPointer<QNode> node;
    QObject *engine;
    bool isRemoved;
  };

  //  A node ends, with its tree still whole.
  void goes(QNode *top) {
    if (!QNodePrivate::get(top)->m_changeArbiter) return;
    takeOut(top);
    for (QComponent *component : componentsFrom(top)) {
      QEntity *stays = nullptr;
      for (QEntity *entity : notedFor(component))
        if (!isInside(entity, top)) stays = entity;
      if (!stays) continue;
      component->setParent(stays);
      hearAllFrom(component);
      waitFor(component, true);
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
}

//  Called with each component an entity gets or loses.
void cuteHearComponent(QEntity *entity, QComponent *component) {
  if (!component) return;
  CuteLeaving::here()->hear(component);
  CuteLeaving::here()->hearAbove(entity, component);
}

//  In place of 'QNode::setParent'.
void cuteSetParentOfNode(QNode *node, QNode *parent) {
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
    if (!awaiting(node)) {
      if (isOther) {
        //  Out of the one scene first, which Qt leaves out.
        const QSignalBlocker quiet(node);
        node->setParent(static_cast<QNode *>(nullptr));
      }
      node->setParent(parent);
    } else if (node->parentNode() != parent) {
      QNode *before = node->parentNode();
      static_cast<QObject *>(node)->setParent(parent);
      own->m_parentId = parent ? parent->id() : Qt3DCore::QNodeId();
      if (before) QNodePrivate::get(before)->update();
      const bool wasQuiet = node->blockNotifications(true);
      emit node->parentChanged(parent);
      node->blockNotifications(wasQuiet);
      CuteLeaving::here()->waitFor(node, false);
    }
  }
  CuteLeaving::here()->hearAllFrom(node);
}
