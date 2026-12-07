//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qfutureinterface_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(future)
#if QT_CONFIG(future)
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qfutureinterface_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A QFutureCallOutInterface that Python can take functions over in. Every QFutureCallOutInterface
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(future)
typedef void (*CuteQFutureCallOutInterfaceCall0)(const void *, const QFutureCallOutEvent *, int *);
#endif  // QT_CONFIG(future)
#if QT_CONFIG(future)
typedef void (*CuteQFutureCallOutInterfaceCall1)(const void *, int *);
#endif  // QT_CONFIG(future)
class CuteQFutureCallOutInterface : public QFutureCallOutInterface {
public:
  using QFutureCallOutInterface::QFutureCallOutInterface;
  void *taken[2] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(future)
    if (!std::strcmp(key, "_ZN23QFutureCallOutInterface16postCallOutEventERK19QFutureCallOutEvent")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(future)
#if QT_CONFIG(future)
    if (!std::strcmp(key, "_ZN23QFutureCallOutInterface28callOutInterfaceDisconnectedEv")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(future)
    return false;
  }

#if QT_CONFIG(future)
  //  void QFutureCallOutInterface::postCallOutEvent(const
  //      QFutureCallOutEvent &a0)
  void postCallOutEvent(const QFutureCallOutEvent &a0) override {
    if (taken[0]) {
      int handled = 0;
      CuteQFutureCallOutInterfaceCall0 call = reinterpret_cast<CuteQFutureCallOutInterfaceCall0>(taken[0]);
      call(this, &a0, &handled);
      if (handled) return;
    }
  }
#endif  // QT_CONFIG(future)

#if QT_CONFIG(future)
  //  void QFutureCallOutInterface::callOutInterfaceDisconnected()
  void callOutInterfaceDisconnected() override {
    if (taken[1]) {
      int handled = 0;
      CuteQFutureCallOutInterfaceCall1 call = reinterpret_cast<CuteQFutureCallOutInterfaceCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
  }
#endif  // QT_CONFIG(future)
};

//  QFutureCallOutInterface::~QFutureCallOutInterface()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QFutureCallOutInterfaceD1Ev(QFutureCallOutInterface *self) {
  delete self;
}

//  void QFutureCallOutInterface::postCallOutEvent(const QFutureCallOutEvent
//      &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QFutureCallOutInterface16postCallOutEventERK19QFutureCallOutEvent(
    QFutureCallOutInterface *self,
    const QFutureCallOutEvent *a0) {
  self->postCallOutEvent(*a0);
}

//  void QFutureCallOutInterface::callOutInterfaceDisconnected()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QFutureCallOutInterface28callOutInterfaceDisconnectedEv(
    QFutureCallOutInterface *self) {
  self->callOutInterfaceDisconnected();
}

//  a Python function taken by a CuteQFutureCallOutInterface, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QFutureCallOutInterface(
    QFutureCallOutInterface *self,
    const char *key,
    void *call) {
  return static_cast<CuteQFutureCallOutInterface *>(self)->take(key, call);
}

#endif  // QT_CONFIG(future)
#endif  // QT_CONFIG(future)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(future)
#if QT_CONFIG(future)
#include <QtCore/qlist.h>

//  QList<QFutureCallOutInterface *>::QList()
extern "C" Q_DECL_EXPORT
QList<QFutureCallOutInterface *> *ritual_list_make_QFutureCallOutInterface_ptr() {
  return new QList<QFutureCallOutInterface *>();
}

//  void QList<QFutureCallOutInterface *>::append(const
//      QFutureCallOutInterface * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QFutureCallOutInterface_ptr(
    QList<QFutureCallOutInterface *> *self,
    QFutureCallOutInterface *element) {
  self->append(element);
}

//  qsizetype QList<QFutureCallOutInterface *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QFutureCallOutInterface_ptr(
    const QList<QFutureCallOutInterface *> *self) {
  return self->size();
}

//  const QFutureCallOutInterface * &QList<QFutureCallOutInterface
//      *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QFutureCallOutInterface *ritual_list_at_QFutureCallOutInterface_ptr(
    const QList<QFutureCallOutInterface *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QFutureCallOutInterface *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QFutureCallOutInterface_ptr(
    QList<QFutureCallOutInterface *> *self) {
  delete self;
}

#endif  // QT_CONFIG(future)
#endif  // QT_CONFIG(future)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(future)
#if QT_CONFIG(future)

//  QFutureCallOutInterface::QFutureCallOutInterface()
extern "C" Q_DECL_EXPORT
QFutureCallOutInterface *ritual_ZN23QFutureCallOutInterfaceC1Ev() {
  return new CuteQFutureCallOutInterface();
}

#endif  // QT_CONFIG(future)
#endif  // QT_CONFIG(future)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(future)
#if QT_CONFIG(future)

//  the QMetaType of QFutureCallOutInterface, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QFutureCallOutInterface() {
  return new QMetaType(QMetaType::fromType<QFutureCallOutInterface>());
}

//  the QMetaType of QList<QFutureCallOutInterface *>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QFutureCallOutInterface_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QFutureCallOutInterface *>>());
}

//  the QMetaSequence of QList<QFutureCallOutInterface *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QFutureCallOutInterface_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QFutureCallOutInterface *>>());
}

#endif  // QT_CONFIG(future)
#endif  // QT_CONFIG(future)
