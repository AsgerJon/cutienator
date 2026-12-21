//  Written by hand on 2026-12-21 (his order of 2026-12-14) from Qt's
//  private header 'qthread_p.h', Qt 6.12.0: QPostEventList and QPostEvent,
//  the events posted to a thread, which 'QCoreApplication::compressEvent'
//  is handed. Every ritual reading the list takes its lock: the function
//  of Python asked by 'compressEvent' runs with the lock open; see
//  'CuteOpenPosts' in 'q_core_application.cpp'.
#include <QtCore/qobject.h>
#include <QtCore/qthread.h>
#include <QtCore/private/qthread_p.h>

//  How many events wait. One Qt has taken out to send stays in the list with
//  no event until Qt clears the list, and what it was sent to may be gone:
//  it is left out here and below.
extern "C" Q_DECL_EXPORT
long long ritual_cute_q_post_event_list_size(QPostEventList *self) {
  const QMutexLocker lock(&self->mutex);
  long long count = 0;
  for (const QPostEvent &posted : std::as_const(*self)) {
    if (posted.event) ++count;
  }
  return count;
}

//  The events that wait, in the order they will be sent, written into 'room'
//  rows of five numbers each: the address of the receiver, that of the
//  event, the key of the event of the program it stands for (see
//  'cute_posted_events.cpp') or 0, its type and its priority. Gives how many
//  wait, of which no more than 'room' were written.
extern "C" Q_DECL_EXPORT
long long ritual_cute_q_post_event_list_rows(
    QPostEventList *self, void *key, long long *rows, long long room) {
  typedef long long (*KeyOf)(const void *);
  const KeyOf keyOf = reinterpret_cast<KeyOf>(key);
  const QMutexLocker lock(&self->mutex);
  long long count = 0;
  for (const QPostEvent &posted : std::as_const(*self)) {
    if (!posted.event) continue;
    if (count < room) {
      long long *row = rows + 5 * count;
      row[0] = reinterpret_cast<qintptr>(posted.receiver);
      row[1] = reinterpret_cast<qintptr>(posted.event);
      row[2] = keyOf(posted.event);
      row[3] = posted.event->type();
      row[4] = posted.priority;
    }
    ++count;
  }
  return count;
}

//  A copy of an event that waits, by its address and its key, for Python to
//  own: of the class the event is of, as Qt has it now. Nothing where it
//  waits no more. Only for an event 'cute_posted_events.cpp' made, whose
//  class Qt can copy.
extern "C" Q_DECL_EXPORT
QEvent *ritual_cute_q_post_event_list_copy(
    QPostEventList *self, void *key, const QEvent *event, long long wanted) {
  typedef long long (*KeyOf)(const void *);
  const KeyOf keyOf = reinterpret_cast<KeyOf>(key);
  const QMutexLocker lock(&self->mutex);
  for (const QPostEvent &posted : std::as_const(*self)) {
    if (posted.event != event) continue;
    return event && keyOf(event) == wanted ? event->clone() : nullptr;
  }
  return nullptr;
}

//  Whether an object lives in the thread that asks, which alone sends and
//  removes what is posted to it
extern "C" Q_DECL_EXPORT
bool ritual_cute_q_post_event_list_here(const QObject *receiver) {
  return receiver->thread() == QThread::currentThread();
}

//  A QPostEvent of Python's own. It only remembers the two addresses.
extern "C" Q_DECL_EXPORT
QPostEvent *ritual_cute_q_post_event_new(
    QObject *receiver, QEvent *event, int priority) {
  return new QPostEvent(receiver, event, priority);
}

extern "C" Q_DECL_EXPORT
void ritual_cute_q_post_event_delete(QPostEvent *self) {
  delete self;
}

extern "C" Q_DECL_EXPORT
int ritual_cute_q_post_event_priority(const QPostEvent *self) {
  return self->priority;
}
