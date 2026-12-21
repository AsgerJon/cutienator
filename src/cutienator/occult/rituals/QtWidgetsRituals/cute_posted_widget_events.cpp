//  Written by hand on 2026-12-21 (the ledger's P190): the copy of a
//  QGestureEvent handed to Qt as a program posts one; see
//  'cute_posted_events.cpp' of QtCore. Qt copies no event of the graphics
//  scene: 'QGraphicsSceneEvent' forbids it.
#include <QtWidgets/qgesture.h>
#include <cstring>
#include <typeinfo>

//  What stands for an event of a program in Qt's hands: a C++ copy of it,
//  of the very class a function of Qt casts it to, made by Qt's own copy
//  constructor, and tells as it begins and as Qt deletes it, whichever
//  thread that is in.
typedef void (*CutePostedNote)(const void *, long long, bool);
template <class EventClass>
class CutePostedCopy final : public EventClass {
public:
  CutePostedCopy(const EventClass &other, void *note, long long key)
      : EventClass(other),
        cuteNote(reinterpret_cast<CutePostedNote>(note)),
        cuteKey(key) {
    cuteNote(static_cast<const QEvent *>(this), cuteKey, true);
  }
  ~CutePostedCopy() override {
    cuteNote(static_cast<const QEvent *>(this), cuteKey, false);
  }

private:
  CutePostedNote cuteNote;
  long long cuteKey;
};

//  The copy, or nothing where the C++ event is of another class than its
//  cute object says: one of a class of Qt's own, as the event of a queued
//  signal, handed to Python as a QEvent. A copy of its QEvent alone would
//  be read by Qt as the whole. A Cute++ class is Python's own.
template <class EventClass>
static QEvent *cutePostedCopy(
    const QEvent *event, void *note, long long key) {
  const std::type_info &real = typeid(*event);
  if (real != typeid(EventClass) && !std::strstr(real.name(), "Cute")) {
    return nullptr;
  }
  return new CutePostedCopy<EventClass>(
      *static_cast<const EventClass *>(event), note, key);
}

//  The copy of an event to hand Qt, for the cute class of Qt it is built
//  on, by its name in Qt; nothing for a class that is not here.
extern "C" Q_DECL_EXPORT
QEvent *ritual_cute_posted_widget_copy(
    const QEvent *event, const char *name, void *note, long long key) {
#if !defined(QT_NO_GESTURES)
  if (!std::strcmp(name, "QGestureEvent")) {
    return cutePostedCopy<QGestureEvent>(event, note, key);
  }
#endif  // !defined(QT_NO_GESTURES)
  return nullptr;
}

#if !defined(QT_NO_GESTURES)
//  The assignment C++ writes for QGestureEvent itself, which its own ritual
//  file lacks; 'cute.PostedEvents' makes the event and its copy alike by it
extern "C" Q_DECL_EXPORT
QGestureEvent *ritual_ZN13QGestureEventaSERKS_(
    QGestureEvent *self, const QGestureEvent *other) {
  return &(self->operator=(*other));
}
#endif  // !defined(QT_NO_GESTURES)
