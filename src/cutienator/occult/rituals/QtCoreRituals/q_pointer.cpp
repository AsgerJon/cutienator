//  Written by hand. 'QPointer<QObject>' is a class the compiler makes
//  from Qt's pattern 'QPointer' in QtCore/qpointer.h, and
//  dev_tooling.RitualGenerator writes no rituals for patterns. Each ritual
//  is named as the generator would name it: 'ritual' and then the
//  compiler's own name for the Qt function it calls.
#include <QtCore/qhash.h>
#include <QtCore/qmutex.h>
#include <QtCore/qobject.h>
#include <QtCore/qpointer.h>
#include <utility>

//  The QObjects whose cute side Python keeps until Qt has removed them, by
//  address, each with a QPointer that tells, and which of them one is kept
//  for, as the model of a view. Python asks here what is over: asking for
//  each of them took, with 4000 children in a window, longer than making
//  the children.
struct CuteKeptObjects {
  struct Use {
    QPointer<QObject> used;
    QPointer<QObject> user;
  };
  QMutex lock;
  QHash<void *, QPointer<QObject>> noted;
  QHash<std::pair<void *, void *>, Use> uses;
  //  Where the next look at each begins.
  void *nextNoted = nullptr;
  std::pair<void *, void *> nextUse;

  //  Never removed: an object may go as late as the program ends.
  static CuteKeptObjects &all() {
    static CuteKeptObjects *kept = new CuteKeptObjects;
    return *kept;
  }

  //  Takes out the next entry that is over and gives its key, or an empty
  //  one. It looks at 512 of them at most, and goes on from there in the
  //  next call.
  template <typename Map, typename IsOver>
  static typename Map::key_type take(
      Map &map, typename Map::key_type &next, IsOver isOver) {
    typename Map::key_type over = {};
    auto one = map.find(next);
    qsizetype left = qMin<qsizetype>(map.size(), 512);
    for (bool found = false; left > 0 && !found; --left) {
      if (one == map.end()) one = map.begin();
      found = isOver(one.value());
      if (found) {
        over = one.key();
        one = map.erase(one);
      } else {
        ++one;
      }
    }
    next = one == map.end() ? typename Map::key_type() : one.key();
    return over;
  }
};

//  QPointer<QObject>::QPointer(QObject *p)
extern "C" Q_DECL_EXPORT
QPointer<QObject> *ritual_ZN8QPointerI7QObjectEC1IvEEPS0_(QObject *p) {
  return new QPointer<QObject>(p);
}

//  QPointer<QObject>::~QPointer()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QPointerI7QObjectED1Ev(QPointer<QObject> *self) {
  delete self;
}

//  bool QPointer<QObject>::isNull() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8QPointerI7QObjectE6isNullEv(const QPointer<QObject> *self) {
  return self->isNull();
}

//  Notes a QObject that Python keeps the cute side of. One noted before at
//  the same address, which is gone then, is forgotten.
extern "C" Q_DECL_EXPORT
void ritual_cute_note_kept(QObject *self) {
  CuteKeptObjects &kept = CuteKeptObjects::all();
  QMutexLocker locker(&kept.lock);
  kept.noted.insert(self, QPointer<QObject>(self));
}

//  Gives the address one of the QObjects noted had that Qt has removed
//  since, and forgets it; see 'take'.
extern "C" Q_DECL_EXPORT
void *ritual_cute_next_gone() {
  CuteKeptObjects &kept = CuteKeptObjects::all();
  QMutexLocker locker(&kept.lock);
  return CuteKeptObjects::take(
      kept.noted, kept.nextNoted,
      [](const QPointer<QObject> &one) { return one.isNull(); });
}

//  Notes that Python keeps the cute side of a QObject for another one that
//  goes on using it.
extern "C" Q_DECL_EXPORT
void ritual_cute_note_use(QObject *used, QObject *user) {
  CuteKeptObjects &kept = CuteKeptObjects::all();
  QMutexLocker locker(&kept.lock);
  kept.uses.insert({used, user}, {used, user});
}

//  Gives the address of the user in one of the uses noted that is over, and
//  forgets it; see 'take'. Qt has removed one of the two, or the user is a
//  child of the one used by now, or of its children, and goes with it.
extern "C" Q_DECL_EXPORT
void *ritual_cute_next_use_over() {
  CuteKeptObjects &kept = CuteKeptObjects::all();
  QMutexLocker locker(&kept.lock);
  return CuteKeptObjects::take(
      kept.uses, kept.nextUse,
      [](const CuteKeptObjects::Use &use) {
        const QObject *one = use.used ? use.user.data() : nullptr;
        while (one && one != use.used) one = one->parent();
        return one || !use.used || !use.user;
      }).second;
}
