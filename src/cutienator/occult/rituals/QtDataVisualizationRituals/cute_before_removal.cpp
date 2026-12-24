//  Written by hand on 2026-12-24, whole, and kept by hand (the ledger's
//  P272): the one of QtWidgets once more, as a target file has its own; see
//  QtWidgetsRituals/cute_before_removal.cpp. A graph keeps the bare address
//  of each series, axis, item and input handler, and asks it in every frame.
#include <QtCore/qcoreevent.h>
#include <QtCore/qhash.h>
#include <QtCore/qobject.h>
#include <QtCore/qpointer.h>
#include <functional>
#include <utility>

namespace {

class CuteBeforeRemoval final : public QObject {
public:
  CuteBeforeRemoval(
      QObject *object, QObject *user, std::function<bool()> call)
      : m_user(user), m_call(std::move(call)) {
    object->installEventFilter(this);
    connect(object, &QObject::destroyed, this, &QObject::deleteLater);
    connect(user, &QObject::destroyed, this, &QObject::deleteLater);
  }

  bool eventFilter(QObject *object, QEvent *event) override {
    if (event->type() != QEvent::DeferredDelete || !m_user)
      return false;
    object->removeEventFilter(this);
    return m_call();
  }

private:
  const QPointer<QObject> m_user;
  const std::function<bool()> m_call;
};

}  // namespace

//  Calls something as an object is about to be removed by 'deleteLater',
//  whole as it is still, as long as its user is there. That says whether it
//  has removed the object itself.
void cuteBeforeRemoval(
    QObject *object, QObject *user, std::function<bool()> call) {
  if (object && object != user)
    new CuteBeforeRemoval(object, user, std::move(call));
}

//  The same, once for each object and its user, for what a graph hands out
//  again and again.
void cuteBeforeRemovalOnce(
    QObject *object, QObject *user, std::function<bool()> call) {
  static QHash<const QObject *, QPointer<QObject>> heard;
  if (!object || heard.value(object) == user)
    return;
  if (!heard.contains(object))
    QObject::connect(object, &QObject::destroyed, [](const QObject *gone) {
      heard.remove(gone);
    });
  heard.insert(object, user);
  cuteBeforeRemoval(object, user, std::move(call));
}
