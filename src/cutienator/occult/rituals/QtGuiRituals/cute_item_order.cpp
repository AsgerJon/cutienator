//  Written by hand on 2026-12-23, whole, and kept by hand (the ledger's
//  P227): the answers of a program while Qt sorts. Qt hands the items to
//  'std::stable_sort', which asks 'operator<' and trusts it: where the same
//  two get another answer the second time, it walks back past the start of
//  its list. An '__lt__' of a program may well answer so, as one that looks
//  at a load a thread goes on measuring. So an answer is remembered, and the
//  same question gets the same answer for as long as one sort may run.
//
//  When is it safe to forget? A sort calls nothing but comparisons, so
//  whatever else runs in its thread runs inside of one: Python in the
//  '__lt__' it called, and all that calls in turn, another sort too. Each
//  comparison that runs has its own answers, for the sorts inside of it, and
//  to forget is to forget those alone. So it is safe at any time.
//
//  And when is it needed? Each sort is to ask anew. Forgotten is
//  - whenever Python calls a ritual, or a function of the program that Qt
//    called has run: 'Rituals.forgetOrders';
//  - before the data of an item of a Cute++ class changes; and
//  - whenever Qt's loop gets to it, as between two clicks on a header.
//
//  The same text stands in the rituals of QtWidgets: a target file sees no
//  function of another that is no ritual.
#include <QtCore/qabstracteventdispatcher.h>
#include <QtCore/qhash.h>
#include <QtCore/qpointer.h>
#include <atomic>
#include <functional>
#include <utility>
#include <vector>

//  The function of Python that is told once an answer is remembered, or null.
typedef void (*CuteOrderCall)();
static std::atomic<void *> cuteOrderCall{nullptr};

namespace {

//  The answers given to the questions of one sort, by the two items. No sort
//  of a C++ library asks a question again after more than some 32 others, so
//  the last few thousand are enough: 'early' goes once 'late' is full.
struct CuteAnswers {
  QHash<std::pair<const void *, const void *>, bool> late, early;
};

//  What one thread remembers: the answers for the sort of each comparison
//  that runs now, and first those for the one outside of all.
struct CuteOrders {
  std::vector<CuteAnswers> running{1};
  //  Whether Python was told, and the loop that is asked to forget.
  bool told = false;
  QPointer<QAbstractEventDispatcher> asked;
};

CuteOrders &cuteOrders() {
  static thread_local CuteOrders orders;
  return orders;
}

}  // namespace

//  Whether the sort that runs now, if any, was given an answer of Python.
bool cuteOrderKept() {
  const CuteAnswers &answers = cuteOrders().running.back();
  return !answers.late.isEmpty() || !answers.early.isEmpty();
}

//  Forgets the answers, for the next sort to ask anew.
void cuteOrderForget() {
  if (cuteOrderKept())
    cuteOrders().running.back() = CuteAnswers();
}

//  Python begins to run in the middle of a sort, and has run.
void cuteOrderEnter() { cuteOrders().running.emplace_back(); }
void cuteOrderLeave() { cuteOrders().running.pop_back(); }

//  Gives whether one item comes before another: what was answered before, or
//  what 'ask' gives.
bool cuteOrderOf(
    const void *mine, const void *other, const std::function<bool()> &ask) {
  const std::pair<const void *, const void *> question(mine, other);
  CuteOrders &orders = cuteOrders();
  for (const auto *known : {
           &orders.running.back().late, &orders.running.back().early}) {
    const auto found = known->constFind(question);
    if (found != known->constEnd())
      return *found;
  }
  cuteOrderEnter();
  const bool less = ask();
  //  Python is told inside of the comparison: its collector may run there.
  if (!orders.told) {
    orders.told = true;
    if (void *call = cuteOrderCall.load())
      reinterpret_cast<CuteOrderCall>(call)();
  }
  cuteOrderLeave();
  CuteAnswers &answers = orders.running.back();
  if (answers.late.size() >= 4096)
    answers.early = std::exchange(answers.late, {});
  answers.late.insert(question, less);
  QAbstractEventDispatcher *loop = QAbstractEventDispatcher::instance();
  if (loop && orders.asked != loop) {
    orders.asked = loop;
    QMetaObject::invokeMethod(loop, [] {
      cuteOrders().asked.clear();
      cuteOrderForget();
    }, Qt::QueuedConnection);
  }
  return less;
}

//  Takes the function of Python to tell, or null for none any more, as
//  Python ends.
extern "C" Q_DECL_EXPORT
void ritual_cute_tell_order(void *call) { cuteOrderCall.store(call); }

//  Forgets the answers, and says whether Python has to be told anew: not
//  inside of a comparison, where a sort goes on that still has some.
extern "C" Q_DECL_EXPORT
bool ritual_cute_forget_order() {
  cuteOrderForget();
  CuteOrders &orders = cuteOrders();
  if (orders.running.size() > 1)
    return false;
  orders.told = false;
  return true;
}
