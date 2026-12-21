//  Written by hand on 2026-12-21 (the ledger's P190): the events a
//  program posts, for 'cute.PostedEvents'. Qt deletes an event it was
//  handed by 'QCoreApplication::postEvent' once it has delivered it. So
//  Qt is handed a copy, and the event of the program stays Python's own.
//  This file makes the copies of the event classes of QtCore, and knows
//  which event of the program each copy still there stands for;
//  'cute_posted_gui_events.cpp' and 'cute_posted_widget_events.cpp' make
//  those of QtGui and QtWidgets.
#include <QtCore/qcoreevent.h>
#include <cstring>
#include <deque>
#include <mutex>
#include <typeinfo>
#include <unordered_map>

//  The copies that are there, by their address, each with the key Python
//  gave it, and the keys of those Qt has deleted that Python has not asked
//  for yet. Never removed: Qt deletes the last of them as the program ends,
//  after everything else.
struct CutePostedCopies {
  std::mutex mutex;
  std::unordered_map<const void *, long long> there;
  std::deque<long long> gone;
};

static CutePostedCopies &cutePostedCopies() {
  static CutePostedCopies *copies = new CutePostedCopies;
  return *copies;
}

//  Told as a copy begins and as Qt deletes it. It runs no Python: Qt also
//  deletes an event while it holds the lock of its list of posted events,
//  where Python's collector, posting the removal of a QObject, would wait
//  for that lock for ever.
static void cutePostedNote(const void *event, long long key, bool there) {
  CutePostedCopies &copies = cutePostedCopies();
  const std::lock_guard<std::mutex> lock(copies.mutex);
  if (there) {
    copies.there[event] = key;
    return;
  }
  copies.there.erase(event);
  copies.gone.push_back(key);
}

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

//  The function each copy tells, which the copies of other target files are
//  handed as well
extern "C" Q_DECL_EXPORT
void *ritual_cute_posted_note() {
  return reinterpret_cast<void *>(&cutePostedNote);
}

//  The key of the copy at an address, or 0 where none is there
extern "C" Q_DECL_EXPORT
long long ritual_cute_posted_key(const void *event) {
  CutePostedCopies &copies = cutePostedCopies();
  const std::lock_guard<std::mutex> lock(copies.mutex);
  const auto found = copies.there.find(event);
  return found == copies.there.end() ? 0 : found->second;
}

//  The function above, for the rituals of 'q_post_event_list.cpp', which ask
//  it while they hold the lock of the list. By its address, so that either
//  file is there without the other.
extern "C" Q_DECL_EXPORT
void *ritual_cute_posted_key_call() {
  return reinterpret_cast<void *>(&ritual_cute_posted_key);
}

//  The key of one copy Qt has deleted, each given once, or 0 for no more
extern "C" Q_DECL_EXPORT
long long ritual_cute_posted_gone() {
  CutePostedCopies &copies = cutePostedCopies();
  const std::lock_guard<std::mutex> lock(copies.mutex);
  if (copies.gone.empty()) return 0;
  const long long key = copies.gone.front();
  copies.gone.pop_front();
  return key;
}

//  The copy of an event to hand Qt, for the cute class of Qt it is built
//  on, by its name in Qt; nothing for a class that is not here.
extern "C" Q_DECL_EXPORT
QEvent *ritual_cute_posted_core_copy(
    const QEvent *event, const char *name, void *note, long long key) {
  if (!std::strcmp(name, "QEvent")) {
    return cutePostedCopy<QEvent>(event, note, key);
  }
  if (!std::strcmp(name, "QTimerEvent")) {
    return cutePostedCopy<QTimerEvent>(event, note, key);
  }
  if (!std::strcmp(name, "QChildEvent")) {
    return cutePostedCopy<QChildEvent>(event, note, key);
  }
  if (!std::strcmp(name, "QDynamicPropertyChangeEvent")) {
    return cutePostedCopy<QDynamicPropertyChangeEvent>(event, note, key);
  }
  return nullptr;
}
