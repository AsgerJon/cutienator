//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/6.12.0/QtNetwork/private/qhostinfo_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtNetwork/private/qtnetworkglobal_p.h>
#include <QtNetwork/QtNetwork>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/private/qhostinfo_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A QHostInfoRunnable that Python can take functions over in. Every QHostInfoRunnable
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQHostInfoRunnableCall0)(const void *, int *);
class CuteQHostInfoRunnable : public QHostInfoRunnable {
public:
  using QHostInfoRunnable::QHostInfoRunnable;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN9QRunnable3runEv")) {
      taken[0] = call;
      return true;
    }
    return false;
  }

  //  void QHostInfoRunnable::run()
  void run() override {
    if (taken[0]) {
      int handled = 0;
      CuteQHostInfoRunnableCall0 call = reinterpret_cast<CuteQHostInfoRunnableCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    QHostInfoRunnable::run();
  }
};

//  QHostInfoRunnable::~QHostInfoRunnable()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QHostInfoRunnableD1Ev(QHostInfoRunnable *self) {
  delete self;
}

//  void QHostInfoRunnable::run()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QHostInfoRunnable3runEv(QHostInfoRunnable *self) {
  self->run();
}

//  a Python function taken by a CuteQHostInfoRunnable, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QHostInfoRunnable(
    QHostInfoRunnable *self,
    const char *key,
    void *call) {
  return static_cast<CuteQHostInfoRunnable *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  reads the data member QString QHostInfoRunnable::toBeLookedUp
extern "C" Q_DECL_EXPORT
QString *ritual_get_17QHostInfoRunnable12toBeLookedUp(
    QHostInfoRunnable *self) {
  return new QString(self->toBeLookedUp);
}

//  writes the data member QString QHostInfoRunnable::toBeLookedUp
extern "C" Q_DECL_EXPORT
void ritual_set_17QHostInfoRunnable12toBeLookedUp(
    QHostInfoRunnable *self,
    const QString *value) {
  self->toBeLookedUp = *value;
}

//  reads the data member int QHostInfoRunnable::id
extern "C" Q_DECL_EXPORT
int ritual_get_17QHostInfoRunnable2id(QHostInfoRunnable *self) {
  return self->id;
}

//  writes the data member int QHostInfoRunnable::id
extern "C" Q_DECL_EXPORT
void ritual_set_17QHostInfoRunnable2id(QHostInfoRunnable *self, int value) {
  self->id = value;
}

//  QList<QHostInfoRunnable *>::QList()
extern "C" Q_DECL_EXPORT
QList<QHostInfoRunnable *> *ritual_list_make_QHostInfoRunnable_ptr() {
  return new QList<QHostInfoRunnable *>();
}

//  void QList<QHostInfoRunnable *>::append(const QHostInfoRunnable * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QHostInfoRunnable_ptr(
    QList<QHostInfoRunnable *> *self,
    QHostInfoRunnable *element) {
  self->append(element);
}

//  qsizetype QList<QHostInfoRunnable *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QHostInfoRunnable_ptr(
    const QList<QHostInfoRunnable *> *self) {
  return self->size();
}

//  const QHostInfoRunnable * &QList<QHostInfoRunnable *>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QHostInfoRunnable *ritual_list_at_QHostInfoRunnable_ptr(
    const QList<QHostInfoRunnable *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QHostInfoRunnable *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QHostInfoRunnable_ptr(
    QList<QHostInfoRunnable *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QHostInfoRunnable, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QHostInfoRunnable() {
  return new QMetaType(QMetaType::fromType<QHostInfoRunnable>());
}

//  the QMetaType of QList<QHostInfoRunnable *>, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QHostInfoRunnable_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QHostInfoRunnable *>>());
}

//  the QMetaSequence of QList<QHostInfoRunnable *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QHostInfoRunnable_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QHostInfoRunnable *>>());
}
