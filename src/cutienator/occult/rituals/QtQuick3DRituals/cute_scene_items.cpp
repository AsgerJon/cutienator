//  Written by hand on 2026-12-22, whole, and kept by hand (the ledger's
//  P197 and P209): an object of a 3D scene that Python made leaves the
//  lists it is in as it goes. A View3D of Qt Quick 3D keeps its list
//  'extensions' as addresses, is not told when one of them is removed, and
//  reads it all the same the next time it is drawn.
#include <QtQuick3D/qquick3dobject.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qcoreapplication.h>
#include <QtCore/qpointer.h>
#include <QtCore/qthread.h>
#include <QtGui/qguiapplication.h>
#include <QtQml/qqmllist.h>
#include <QtQuick/qquickitem.h>
#include <QtQuick/qquickwindow.h>
#include <memory>
#include <mutex>
#include <unordered_map>
#include <unordered_set>
#include <vector>

//  Takes an object out of the list 'extensions' of a View3D, by its address
//  alone: it is being removed. The ones after it move up one place each, as
//  a list of QML takes away its last one only. Appending them again would
//  give each a parent.
static void cuteTakeOut(QQuickItem *view, const QObject *object) {
  QQmlListReference list(view, "extensions");
  if (!list.isValid() || !list.canAt() || !list.canCount()) return;
  for (qsizetype place = list.count() - 1; place >= 0; --place) {
    if (list.at(place) != object) continue;
    for (qsizetype next = place + 1; next < list.count(); ++next) {
      list.replace(next - 1, list.at(next));
    }
    list.removeLast();
    view->update();
  }
}

//  What 'cuteFindViews' has to know of a class, asked once for each class it
//  meets: whether it is a View3D, and the property that leads on from it:
//  'scene' of a View3D, the top of its scene, and 'sourceItem' of a
//  ShaderEffectSource or a Texture. Of no other class.
struct CuteClass {
  bool isView = false;
  QMetaProperty leads;
};

static CuteClass cuteClassOf(const QMetaObject *meta) {
  CuteClass out;
  for (; meta; meta = meta->superClass()) {
    const QByteArrayView name(meta->className());
    out.isView = name == "QQuick3DViewport";
    if (out.isView) {
      out.leads = meta->property(meta->indexOfProperty("scene"));
    } else if (name == "QQuickShaderEffectSource"
               || name == "QQuick3DTexture") {
      out.leads = meta->property(meta->indexOfProperty("sourceItem"));
    }
    if (out.isView || out.leads.isValid()) break;
  }
  return out;
}

//  Gives every View3D that hangs together with one of the objects given, or
//  with a window of the program: from each object it goes to what is above
//  and below it, as Qt Core, Qt Quick and Qt Quick 3D have it, and to what
//  is drawn into a texture, which is in a window without being below it. The
//  top of a 3D scene does not lead to its View3D, and what QML declares in
//  the View3D does.
static std::vector<QQuickItem *> cuteFindViews(std::vector<QObject *> left) {
  std::vector<QQuickItem *> found;
  std::unordered_set<const QObject *> seen;
  std::unordered_map<const QMetaObject *, CuteClass> classes;
  const QWindowList windows = QGuiApplication::allWindows();
  for (QWindow *window : windows) {
    QQuickWindow *shown = qobject_cast<QQuickWindow *>(window);
    if (!shown) continue;
    left.push_back(shown);
    left.push_back(shown->contentItem());
  }
  while (!left.empty()) {
    QObject *one = left.back();
    left.pop_back();
    if (!one || !seen.insert(one).second) continue;
    left.push_back(one->parent());
    const QObjectList &within = one->children();
    left.insert(left.end(), within.begin(), within.end());
    QQuickItem *item = qobject_cast<QQuickItem *>(one);
    if (item) {
      left.push_back(item->parentItem());
      const QList<QQuickItem *> below = item->childItems();
      left.insert(left.end(), below.begin(), below.end());
    } else if (auto placed = qobject_cast<QQuick3DObject *>(one)) {
      left.push_back(placed->parentItem());
      const QList<QQuick3DObject *> below = placed->childItems();
      left.insert(left.end(), below.begin(), below.end());
    }
    const QMetaObject *meta = one->metaObject();
    auto known = classes.find(meta);
    if (known == classes.end()) {
      known = classes.emplace(meta, cuteClassOf(meta)).first;
    }
    if (item && known->second.isView) found.push_back(item);
    if (!known->second.leads.isValid()) continue;
    left.push_back(known->second.leads.read(one).value<QObject *>());
  }
  return found;
}

//  Objects the walk above starts from, each while it is there
typedef std::vector<QPointer<QObject>> CuteStarts;

//  Notes one more, and forgets those that are gone
static void cuteNote(CuteStarts &starts, QObject *object) {
  CuteStarts there;
  for (const QPointer<QObject> &one : starts) {
    if (one && one != object) there.push_back(one);
  }
  there.push_back(object);
  starts.swap(there);
}

//  The View3Ds the program has held. Never removed, as an object may go last
//  of all.
struct CuteHeld {
  std::mutex mutex;
  CuteStarts views;
};

static CuteHeld &cuteHeld() {
  static CuteHeld *held = new CuteHeld;
  return *held;
}

//  Notes a View3D the program holds: it may be in no window, with nothing in
//  it that leads to it, and its list be filled all the same.
extern "C" Q_DECL_EXPORT
void ritual_cute_scene_view_note(QQuickItem *view) {
  CuteHeld &held = cuteHeld();
  const std::lock_guard<std::mutex> lock(held.mutex);
  cuteNote(held.views, view);
}

//  Watches an object of a 3D scene Python made. A View3D gives an object it
//  is handed for its list a place in its scene, where it has none, so the
//  top of each scene it gets a place in is noted: as it goes it has no place
//  any more. It may have its place in one scene and be listed in another, so
//  the View3Ds of the windows and those the program held are looked at as
//  well. An object of another thread than the windows is in no list.
extern "C" Q_DECL_EXPORT
void ritual_cute_scene_item_watch(QQuick3DObject *object) {
  const auto tops = std::make_shared<CuteStarts>();
  const auto note = [object, tops]() {
    QQuick3DObject *top = object;
    while (top->parentItem()) top = top->parentItem();
    if (top != object) cuteNote(*tops, top);
  };
  note();
  QObject::connect(object, &QQuick3DObject::parentChanged, object, note);
  QObject::connect(object, &QObject::destroyed, [object, tops] {
    const QCoreApplication *app = QCoreApplication::instance();
    if (!app || app->thread() != QThread::currentThread()) return;
    std::vector<QObject *> from(tops->begin(), tops->end());
    from.push_back(object->parent());
    {
      CuteHeld &held = cuteHeld();
      const std::lock_guard<std::mutex> lock(held.mutex);
      from.insert(from.end(), held.views.begin(), held.views.end());
    }
    for (QQuickItem *view : cuteFindViews(from)) cuteTakeOut(view, object);
  });
}
