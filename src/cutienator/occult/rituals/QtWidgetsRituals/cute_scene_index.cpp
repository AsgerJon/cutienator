//  Written by hand on 2026-12-24, whole, and kept by hand (the ledger's
//  P281): a scene goes on naming no item that has left it.
//
//  A QGraphicsScene finds its items by an index, a tree of places, each with
//  the items that touch it. Qt puts an item in by the rectangle it has at
//  that moment, and takes it out by the one it has at another. Where that
//  became smaller without a word, as 'prepareGeometryChange()' is, some
//  places go on naming the item. It leaves the scene, it goes, and the next
//  painting reads freed memory. A program that forgets the word is an
//  everyday thing. And Qt has none for an effect: a shadow is as wide as so
//  many pixels of each view, so that it is another rectangle of the scene
//  with every zoom, and each effect tells of a new radius once it has it.
//
//  An item that is still there may be named in too many places: Qt looks at
//  it before it gives it. So only the leaving matters. An item whose
//  rectangle cannot be trusted is noted here. As it leaves, the scene does
//  without its tree, and gets a new one as the events turn, once for all
//  that left together. A program that says the word keeps the tree it has.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/qgraphicsitem.h>
#include <QtWidgets/qgraphicsscene.h>
#include <QtWidgets/qgraphicseffect.h>
#include <QtCore/qhash.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qpointer.h>
#include <QtCore/qrect.h>

#if QT_CONFIG(graphicsview)

namespace {

//  What is known of an item in a scene.
struct CuteNoted {
  //  What its 'boundingRect' gave last, where the program wrote that, and
  //  what the class of Qt it is built on would have: where that changed, Qt
  //  said the word itself, as 'setRect' does.
  bool isGiven = false;
  QRectF given;
  QRectF base;
  //  Whether the tree may name it where it is not, and the scene of that.
  bool isLoose = false;
  QPointer<QGraphicsScene> scene;
};

//  Neither is ever removed: its end would come after that of Python. Items
//  live in the thread of the application alone.
QHash<const QGraphicsItem *, CuteNoted> &cuteNoted() {
  static auto *const noted = new QHash<const QGraphicsItem *, CuteNoted>;
  return *noted;
}

//  What is known of the tree of a scene: whether it gets it back as the
//  events turn, and how deep the program wants it, or 0.
struct CuteTree {
  QPointer<const QGraphicsScene> scene;
  bool isWaiting = false;
  int depth = 0;
};

CuteTree &cuteTree(const QGraphicsScene *scene) {
  static auto *const trees = new QHash<const QGraphicsScene *, CuteTree>;
  CuteTree &tree = (*trees)[scene];
  if (tree.scene != scene)
    tree = {scene, false, 0};
  return tree;
}

//  To the last bit: '==' of a QRectF takes what is nearly the same for it.
bool cuteIsSame(const QRectF &one, const QRectF &other) {
  return one.x() == other.x() && one.y() == other.y() &&
         one.width() == other.width() && one.height() == other.height();
}

bool cuteHasTree(const QGraphicsScene *scene) {
  return scene && scene->itemIndexMethod() == QGraphicsScene::BspTreeIndex;
}

//  Has a scene forget where its items are.
void cuteBuildAnew(QGraphicsScene *scene) {
  if (!cuteHasTree(scene))
    return;
  scene->setItemIndexMethod(QGraphicsScene::NoIndex);
  cuteTree(scene).isWaiting = true;
  QMetaObject::invokeMethod(
      scene,
      [scene] {
        CuteTree &tree = cuteTree(scene);
        if (!tree.isWaiting)
          return;
        tree.isWaiting = false;
        scene->setItemIndexMethod(QGraphicsScene::BspTreeIndex);
        if (tree.depth > 0)
          scene->setBspTreeDepth(tree.depth);
      },
      Qt::QueuedConnection);
}

#if QT_CONFIG(graphicseffect)
//  Whether the effect of an item may change its rectangle.
bool cuteMayGrow(const QGraphicsItem *item) {
  const QGraphicsEffect *effect = item->graphicsEffect();
  if (!effect)
    return false;
  if (!qobject_cast<const QGraphicsOpacityEffect *>(effect) &&
      !qobject_cast<const QGraphicsColorizeEffect *>(effect))
    return true;
  const QRectF some(0, 0, 8, 8);
  return effect->boundingRectFor(some) != some;
}
#else
bool cuteMayGrow(const QGraphicsItem *) { return false; }
#endif  // QT_CONFIG(graphicseffect)

void cuteMakeLoose(const QGraphicsItem *item) {
  CuteNoted &noted = cuteNoted()[item];
  noted.isLoose = true;
  noted.scene = item->scene();
}

//  An effect widens what is in the item as well.
void cuteNoteEffects(const QGraphicsItem *item, bool isIn) {
  isIn = isIn || cuteMayGrow(item);
  if (isIn)
    cuteMakeLoose(item);
  const auto children = item->childItems();
  for (const QGraphicsItem *each : children)
    cuteNoteEffects(each, isIn);
}

bool cuteIsLoose(const QGraphicsItem *item) {
  if (cuteNoted().value(item).isLoose || cuteMayGrow(item))
    return true;
  const auto children = item->childItems();
  for (const QGraphicsItem *each : children) {
    if (cuteIsLoose(each))
      return true;
  }
  return false;
}

}  // namespace

//  Notes the rectangle of an item whose 'boundingRect' the program wrote,
//  and gives it back: 'now' is what that gave, 'base' what the class of Qt
//  has.
QRectF cuteBounds(const QGraphicsItem *item, const QRectF &now,
                  const QRectF &base) {
  if (!item->scene())
    return now;
  CuteNoted &noted = cuteNoted()[item];
  if (noted.isGiven && cuteIsSame(noted.base, base) &&
      !cuteIsSame(noted.given, now)) {
    noted.isLoose = true;
    noted.scene = item->scene();
  }
  noted.isGiven = true;
  noted.given = now;
  noted.base = base;
  return now;
}

//  The program has said the word: what the item gives next is new.
void cuteSaidWord(const QGraphicsItem *item) {
  auto &noted = cuteNoted();
  if (auto found = noted.find(item); found != noted.end())
    found->isGiven = false;
}

//  An item goes. Where it is in a scene still, Qt goes through the whole
//  tree.
void cuteForgetBounds(const void *item) {
  auto &noted = cuteNoted();
  if (!noted.isEmpty())
    noted.remove(static_cast<const QGraphicsItem *>(item));
}

//  An item has come into a scene, or left one.
void cuteSceneChanged(const QGraphicsItem *item) {
  const CuteNoted before = cuteNoted().take(item);
  if (!item->scene()) {
    if (before.isLoose)
      cuteBuildAnew(before.scene);
    return;
  }
  for (const QGraphicsItem *each = item; each; each = each->parentItem()) {
    if (cuteMayGrow(each)) {
      cuteMakeLoose(item);
      return;
    }
  }
}

//  An item was given an effect, or none, or is of a class that does not say
//  itself that it has come into a scene.
void cuteTakesEffect(const QGraphicsItem *item) {
  if (item && item->scene())
    cuteNoteEffects(item, false);
}

//  Takes an item out of a scene, and what is in it, whatever their classes.
void cuteTakeOut(QGraphicsScene *scene, QGraphicsItem *item) {
  const bool isLoose = item && item->scene() == scene && cuteIsLoose(item);
  scene->removeItem(item);
  if (isLoose)
    cuteBuildAnew(scene);
}

//  What the program says of the tree of a scene, and what it has to hear.
void cuteSetTree(QGraphicsScene *scene,
                 QGraphicsScene::ItemIndexMethod how) {
  cuteTree(scene).isWaiting = false;
  scene->setItemIndexMethod(how);
}

QGraphicsScene::ItemIndexMethod cuteTreeOf(const QGraphicsScene *scene) {
  return cuteTree(scene).isWaiting ? QGraphicsScene::BspTreeIndex
                                   : scene->itemIndexMethod();
}

void cuteSetDepth(QGraphicsScene *scene, int depth) {
  CuteTree &tree = cuteTree(scene);
  if (depth >= 0)
    tree.depth = depth;
  if (!tree.isWaiting)
    scene->setBspTreeDepth(depth);
}

#endif  // QT_CONFIG(graphicsview)
