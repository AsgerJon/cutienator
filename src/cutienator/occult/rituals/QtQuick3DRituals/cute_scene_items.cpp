//  Written by hand on 2026-12-22, whole, and kept by hand (the ledger's
//  P197): an object of a 3D scene that Python made leaves the lists it is
//  in as it goes. A View3D of Qt Quick 3D keeps its list 'extensions' as
//  addresses, is not told when one of them is removed, and reads it all the
//  same the next time it is drawn.
#include <QtQuick3D/qquick3dobject.h>
#include <QtQuick3D/qquick3drenderextensions.h>
#include <QtCore/qpointer.h>
#include <QtGui/qguiapplication.h>
#include <QtQml/qqmllist.h>
#include <QtQuick/qquickitem.h>
#include <QtQuick/qquickwindow.h>
#include <memory>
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

//  Every View3D of the windows there are
static std::vector<QQuickItem *> cuteFindViews() {
  std::vector<QQuickItem *> found;
  std::vector<QQuickItem *> left;
  const QWindowList windows = QGuiApplication::allWindows();
  for (QWindow *window : windows) {
    const QQuickWindow *shown = qobject_cast<QQuickWindow *>(window);
    if (shown && shown->contentItem()) left.push_back(shown->contentItem());
  }
  while (!left.empty()) {
    QQuickItem *item = left.back();
    left.pop_back();
    if (item->inherits("QQuick3DViewport")) found.push_back(item);
    const QList<QQuickItem *> below = item->childItems();
    left.insert(left.end(), below.begin(), below.end());
  }
  return found;
}

//  Watches an object of a 3D scene Python made. A View3D gives an object it
//  is handed for its list a place in its scene, where it has none, so the
//  View3D above each place it gets is noted. An extension may have its place
//  in one scene and be listed in another, so for one of those every View3D
//  of every window is looked at as well.
extern "C" Q_DECL_EXPORT
void ritual_cute_scene_item_watch(QQuick3DObject *object) {
  typedef std::vector<QPointer<QQuickItem>> CuteViews;
  const auto views = std::make_shared<CuteViews>();
  const auto note = [object, views]() {
    const QQuick3DObject *top = object;
    while (top->parentItem()) top = top->parentItem();
    QQuickItem *view = qobject_cast<QQuickItem *>(top->parent());
    if (!view || !view->inherits("QQuick3DViewport")) return;
    for (const QPointer<QQuickItem> &one : *views) {
      if (one == view) return;
    }
    views->push_back(view);
  };
  note();
  QObject::connect(object, &QQuick3DObject::parentChanged, object, note);
  const bool isExtension =
      qobject_cast<QQuick3DRenderExtension *>(object) != nullptr;
  QObject::connect(object, &QObject::destroyed, [object, views, isExtension] {
    for (const QPointer<QQuickItem> &one : *views) {
      if (one && one->inherits("QQuick3DViewport")) cuteTakeOut(one, object);
    }
    if (!isExtension) return;
    for (QQuickItem *view : cuteFindViews()) cuteTakeOut(view, object);
  });
}
