//  Written by hand on 2026-12-23, whole, and kept by hand (the ledger's
//  P245): an object that keeps the bare address of another lets go of it
//  before that is removed. A QTabWidget has its corner widget so, a scroll
//  area its viewport, a QWizard the widget at its side: Qt tells none of them
//  as 'deleteLater' of that widget comes true, and the next use of the tab
//  widget read freed memory. Once the widget tells of its end by 'destroyed'
//  it is too late to ask Qt to take it out, which hides it first. So this
//  waits for the event that removes it.
#include <QtCore/qcoreevent.h>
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
