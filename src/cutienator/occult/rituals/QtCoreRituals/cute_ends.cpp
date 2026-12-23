//  Written by hand on 2026-12-23, whole, and kept by hand (the ledger's
//  P223): how Python is told that Qt has removed an object that is no
//  QObject, as the scene removes its items and a list its rows. Qt tells
//  nobody. One Python makes is of a Cute++ class, though, whose destructor
//  calls 'cuteEndOfQtCore'; each ritual file of such a class declares that.
//  See 'Ugly.noteEnd'.
#include <QtCore/qglobal.h>
#include <atomic>

//  The function of Python that is told the address of what goes, or null.
typedef void (*CuteEndCall)(const void *);
static std::atomic<void *> cuteEndCall{nullptr};

//  Tells Python that an object goes.
void cuteEndOfQtCore(const void *object) {
  if (void *call = cuteEndCall.load())
    reinterpret_cast<CuteEndCall>(call)(object);
}

//  Takes the function of Python to tell, or null for none any more, as
//  Python ends.
extern "C" Q_DECL_EXPORT
void ritual_cute_tell_ends(void *call) { cuteEndCall.store(call); }
