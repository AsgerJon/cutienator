//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qobject_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qobject_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A QAbstractMetaCallEvent that Python can take functions over in. Every QAbstractMetaCallEvent
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQAbstractMetaCallEventCall0)(const void *, QObject *, int *);
typedef void (*CuteQAbstractMetaCallEventCall1)(const void *, bool, int *);
typedef void * (*CuteQAbstractMetaCallEventCall2)(const void *, int *);
class CuteQAbstractMetaCallEvent : public QAbstractMetaCallEvent {
public:
  using QAbstractMetaCallEvent::QAbstractMetaCallEvent;
  void *taken[3] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN22QAbstractMetaCallEvent13placeMetaCallEP7QObject")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN6QEvent11setAcceptedEb")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK6QEvent5cloneEv")) {
      taken[2] = call;
      return true;
    }
    return false;
  }

  //  void QAbstractMetaCallEvent::placeMetaCall(QObject *object)
  void placeMetaCall(QObject *object) override {
    if (taken[0]) {
      int handled = 0;
      CuteQAbstractMetaCallEventCall0 call = reinterpret_cast<CuteQAbstractMetaCallEventCall0>(taken[0]);
      call(this, object, &handled);
      if (handled) return;
    }
  }

  //  void QEvent::setAccepted(bool accepted)
  void setAccepted(bool accepted) override {
    if (taken[1]) {
      int handled = 0;
      CuteQAbstractMetaCallEventCall1 call = reinterpret_cast<CuteQAbstractMetaCallEventCall1>(taken[1]);
      call(this, accepted, &handled);
      if (handled) return;
    }
    QEvent::setAccepted(accepted);
  }

  //  QEvent *QEvent::clone() const
  QEvent *clone() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQAbstractMetaCallEventCall2 call = reinterpret_cast<CuteQAbstractMetaCallEventCall2>(taken[2]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QEvent *>(given);
    }
    return QEvent::clone();
  }
};

//  QAbstractMetaCallEvent::QAbstractMetaCallEvent(const QObject *sender, int
//      signalId, QLatch *latch)
extern "C" Q_DECL_EXPORT
QAbstractMetaCallEvent *ritual_ZN22QAbstractMetaCallEventC1EPK7QObjectiP6QLatch(
    const QObject *sender,
    int signalId,
    QLatch *latch) {
  return new CuteQAbstractMetaCallEvent(sender, signalId, latch);
}

//  QAbstractMetaCallEvent::~QAbstractMetaCallEvent()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QAbstractMetaCallEventD1Ev(QAbstractMetaCallEvent *self) {
  delete self;
}

//  void QAbstractMetaCallEvent::placeMetaCall(QObject *object)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QAbstractMetaCallEvent13placeMetaCallEP7QObject(
    QAbstractMetaCallEvent *self,
    QObject *object) {
  self->placeMetaCall(object);
}

//  const QObject *QAbstractMetaCallEvent::sender() const
extern "C" Q_DECL_EXPORT
const QObject *ritual_ZNK22QAbstractMetaCallEvent6senderEv(
    const QAbstractMetaCallEvent *self) {
  return self->sender();
}

//  int QAbstractMetaCallEvent::signalId() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK22QAbstractMetaCallEvent8signalIdEv(
    const QAbstractMetaCallEvent *self) {
  return self->signalId();
}

//  a Python function taken by a CuteQAbstractMetaCallEvent, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAbstractMetaCallEvent(
    QAbstractMetaCallEvent *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAbstractMetaCallEvent *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member int QAbstractMetaCallEvent::signalId_
extern "C" Q_DECL_EXPORT
int ritual_get_22QAbstractMetaCallEvent9signalId_(
    QAbstractMetaCallEvent *self) {
  return self->signalId_;
}

//  writes the data member int QAbstractMetaCallEvent::signalId_
extern "C" Q_DECL_EXPORT
void ritual_set_22QAbstractMetaCallEvent9signalId_(
    QAbstractMetaCallEvent *self,
    int value) {
  self->signalId_ = value;
}

//  reads the data member const QObject * QAbstractMetaCallEvent::sender_
extern "C" Q_DECL_EXPORT
const QObject *ritual_get_22QAbstractMetaCallEvent7sender_(
    QAbstractMetaCallEvent *self) {
  return self->sender_;
}

//  writes the data member const QObject * QAbstractMetaCallEvent::sender_
extern "C" Q_DECL_EXPORT
void ritual_set_22QAbstractMetaCallEvent7sender_(
    QAbstractMetaCallEvent *self,
    const QObject *value) {
  self->sender_ = value;
}

//  reads the data member QLatch * QAbstractMetaCallEvent::latch
extern "C" Q_DECL_EXPORT
QLatch *ritual_get_22QAbstractMetaCallEvent5latch(
    QAbstractMetaCallEvent *self) {
  return self->latch;
}

//  writes the data member QLatch * QAbstractMetaCallEvent::latch
extern "C" Q_DECL_EXPORT
void ritual_set_22QAbstractMetaCallEvent5latch(
    QAbstractMetaCallEvent *self,
    QLatch *value) {
  self->latch = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QAbstractMetaCallEvent, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAbstractMetaCallEvent() {
  return new QMetaType(QMetaType::fromType<QAbstractMetaCallEvent>());
}
