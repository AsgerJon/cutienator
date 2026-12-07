//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qrunnable.h, Qt 6.12.0. Changes made here are lost.
//  Edited by hand on 2026-12-06: ritual_cute_runnable_create, for
//  QRunnable.create.
#include <QtCore/qrunnable.h>
#include <cstring>
#include <memory>

//  A QRunnable that Python can take functions over in. Every QRunnable
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQRunnableCall0)(const void *, int *);
class CuteQRunnable : public QRunnable {
public:
  using QRunnable::QRunnable;
  void *taken[1] = {};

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

//  QRunnable *QRunnable::warnNullCallable()
extern "C" Q_DECL_EXPORT
QRunnable *ritual_ZN9QRunnable16warnNullCallableEv() {
  return QRunnable::warnNullCallable();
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

//  reads the data member bool QRunnable::m_autoDelete
extern "C" Q_DECL_EXPORT
bool ritual_get_9QRunnable12m_autoDelete(QRunnable *self) {
  return self->m_autoDelete;
}

//  writes the data member bool QRunnable::m_autoDelete
extern "C" Q_DECL_EXPORT
void ritual_set_9QRunnable12m_autoDelete(QRunnable *self, bool value) {
  self->m_autoDelete = value;
}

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
//  on 2026-12-06, for QRunnable.create: Qt's template with a functor of C++
//  around two functions of C that Python hands over. 'run' of the runnable
//  Qt makes calls 'call' with 'key', in the thread that runs it. Qt keeps
//  the functor inside the runnable, and Python its function as long: 'drop'
//  is called with 'key' when the last copy of the functor goes, which is
//  when the runnable is removed, run or not. The shared pointer counts the
//  copies, as C++ copies and moves a functor on its way in.
extern "C" Q_DECL_EXPORT
QRunnable *ritual_cute_runnable_create(
    void (*call)(void *),
    void (*drop)(void *),
    void *key) {
  std::shared_ptr<void> held(key, drop);
  return QRunnable::create([call, held]() { call(held.get()); });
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
