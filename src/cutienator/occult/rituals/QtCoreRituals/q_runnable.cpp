//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qrunnable.h, Qt 6.12.0. Changes made here are lost.
//  Edited by hand on 2026-12-06: ritual_cute_runnable_create, for
//  QRunnable.create.
#include <QtCore/qrunnable.h>
#include <cstring>

//  A QRunnable that Python can take functions over in. Every QRunnable
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQRunnableCall0)(const void *, int *);
//  By hand on 2026-12-23 (the ledger's P223); see cute_ends.cpp.
void cuteEndOfQtCore(const void *object);
class CuteQRunnable : public QRunnable {
public:
  using QRunnable::QRunnable;
  void *taken[1] = {};
  //  By hand on 2026-12-23 (the ledger's P223): Qt tells of its end.
  ~CuteQRunnable() override { cuteEndOfQtCore(this); }

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN9QRunnable3runEv")) {
      taken[0] = call;
      return true;
    }
    return false;
  }

  //  void QRunnable::run()
  void run() override {
    if (taken[0]) {
      int handled = 0;
      CuteQRunnableCall0 call = reinterpret_cast<CuteQRunnableCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
  }
};

//  void QRunnable::run()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QRunnable3runEv(QRunnable *self) {
  self->run();
}

//  QRunnable::QRunnable()
extern "C" Q_DECL_EXPORT
QRunnable *ritual_ZN9QRunnableC1Ev() {
  return new CuteQRunnable();
}

//  QRunnable::~QRunnable()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QRunnableD1Ev(QRunnable *self) {
  delete self;
}

//  bool QRunnable::autoDelete() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QRunnable10autoDeleteEv(const QRunnable *self) {
  return self->autoDelete();
}

//  void QRunnable::setAutoDelete(bool autoDelete)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QRunnable13setAutoDeleteEb(QRunnable *self, bool autoDelete) {
  self->setAutoDelete(autoDelete);
}


//  a Python function taken by a CuteQRunnable, for the function named by the
//      key
extern "C" Q_DECL_EXPORT
bool ritual_take_QRunnable(QRunnable *self, const char *key, void *call) {
  return static_cast<CuteQRunnable *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>



//  QList<QRunnable *>::QList()
extern "C" Q_DECL_EXPORT
QList<QRunnable *> *ritual_list_make_QRunnable_ptr() {
  return new QList<QRunnable *>();
}

//  void QList<QRunnable *>::append(const QRunnable * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QRunnable_ptr(
    QList<QRunnable *> *self,
    QRunnable *element) {
  self->append(element);
}

//  qsizetype QList<QRunnable *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QRunnable_ptr(const QList<QRunnable *> *self) {
  return self->size();
}

//  const QRunnable * &QList<QRunnable *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QRunnable *ritual_list_at_QRunnable_ptr(
    const QList<QRunnable *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QRunnable *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QRunnable_ptr(QList<QRunnable *> *self) {
  delete self;
}

//  QRunnable::create<Callable>(Callable &&functionToRun), written by hand
//  on 2026-12-06, for QRunnable.create, around two functions of C that Python
//  hands over. 'run' of the runnable calls 'call' with 'key', in the thread
//  that runs it. Python holds its function as long: 'drop' is called with
//  'key' when the runnable is removed, run or not. Written anew on 2026-12-23
//  (the ledger's P225) as a class of its own, in the place of Qt's template,
//  whose runnable tells nobody of its end: a QThreadPool removes it once it
//  has run.
namespace {

class CuteFunctionRunnable final : public QRunnable {
public:
  CuteFunctionRunnable(
      void (*toCall)(void *), void (*toDrop)(void *), void *itsKey)
      : call(toCall), drop(toDrop), key(itsKey) {}
  ~CuteFunctionRunnable() override {
    cuteEndOfQtCore(this);
    drop(key);
  }

  void run() override { call(key); }

private:
  void (*call)(void *);
  void (*drop)(void *);
  void *key;
};

}  // namespace

extern "C" Q_DECL_EXPORT
QRunnable *ritual_cute_runnable_create(
    void (*call)(void *),
    void (*drop)(void *),
    void *key) {
  return new CuteFunctionRunnable(call, drop, key);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRunnable, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRunnable() {
  return new QMetaType(QMetaType::fromType<QRunnable>());
}

//  the QMetaType of QList<QRunnable *>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QRunnable_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QRunnable *>>());
}

//  the QMetaSequence of QList<QRunnable *>, as QMetaSequence::fromContainer
//      gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QRunnable_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QRunnable *>>());
}
