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
#include <QtCore/qstring.h>
#include <cstring>

//  A QFutureCallOutEvent that Python can take functions over in. Every QFutureCallOutEvent
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(future)
typedef void * (*CuteQFutureCallOutEventCall0)(const void *, int *);
#endif  // QT_CONFIG(future)
typedef void (*CuteQFutureCallOutEventCall1)(const void *, bool, int *);
class CuteQFutureCallOutEvent : public QFutureCallOutEvent {
public:
  using QFutureCallOutEvent::QFutureCallOutEvent;
  CuteQFutureCallOutEvent(const QFutureCallOutEvent & other) : QFutureCallOutEvent(other) {}
  void *taken[2] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(future)
    if (!std::strcmp(key, "_ZNK6QEvent5cloneEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(future)
    if (!std::strcmp(key, "_ZN6QEvent11setAcceptedEb")) {
      taken[1] = call;
      return true;
    }
    return false;
  }

#if QT_CONFIG(future)
  //  QFutureCallOutEvent *QFutureCallOutEvent::clone() const
  QFutureCallOutEvent *clone() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQFutureCallOutEventCall0 call = reinterpret_cast<CuteQFutureCallOutEventCall0>(taken[0]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QFutureCallOutEvent *>(given);
    }
    return QFutureCallOutEvent::clone();
  }
#endif  // QT_CONFIG(future)

  //  void QEvent::setAccepted(bool accepted)
  void setAccepted(bool accepted) override {
    if (taken[1]) {
      int handled = 0;
      CuteQFutureCallOutEventCall1 call = reinterpret_cast<CuteQFutureCallOutEventCall1>(taken[1]);
      call(this, accepted, &handled);
      if (handled) return;
    }
    QEvent::setAccepted(accepted);
  }
};

//  QFutureCallOutEvent::QFutureCallOutEvent(const QFutureCallOutEvent &a0)
extern "C" Q_DECL_EXPORT
QFutureCallOutEvent *ritual_ZN19QFutureCallOutEventC1ERKS_(
    const QFutureCallOutEvent *a0) {
  return new CuteQFutureCallOutEvent(*a0);
}

//  QFutureCallOutEvent &QFutureCallOutEvent::operator=(const
//      QFutureCallOutEvent &other)
extern "C" Q_DECL_EXPORT
QFutureCallOutEvent *ritual_ZN19QFutureCallOutEventaSERKS_(
    QFutureCallOutEvent *self,
    const QFutureCallOutEvent *other) {
  return &(self->operator=(*other));
}

//  QFutureCallOutEvent *QFutureCallOutEvent::clone() const
extern "C" Q_DECL_EXPORT
QFutureCallOutEvent *ritual_ZNK19QFutureCallOutEvent5cloneEv(
    const QFutureCallOutEvent *self) {
  return self->clone();
}

//  QFutureCallOutEvent::~QFutureCallOutEvent()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QFutureCallOutEventD1Ev(QFutureCallOutEvent *self) {
  delete self;
}

//  QFutureCallOutEvent::QFutureCallOutEvent()
extern "C" Q_DECL_EXPORT
QFutureCallOutEvent *ritual_ZN19QFutureCallOutEventC1Ev() {
  return new CuteQFutureCallOutEvent();
}

//  QFutureCallOutEvent::QFutureCallOutEvent(CallOutType callOutType, int
//      index1)
extern "C" Q_DECL_EXPORT
QFutureCallOutEvent *ritual_ZN19QFutureCallOutEventC1ENS_11CallOutTypeEi(
    QFutureCallOutEvent::CallOutType callOutType,
    int index1) {
  return new CuteQFutureCallOutEvent(callOutType, index1);
}

//  QFutureCallOutEvent::QFutureCallOutEvent(CallOutType callOutType, int
//      index1, int index2)
extern "C" Q_DECL_EXPORT
QFutureCallOutEvent *ritual_ZN19QFutureCallOutEventC1ENS_11CallOutTypeEii(
    QFutureCallOutEvent::CallOutType callOutType,
    int index1,
    int index2) {
  return new CuteQFutureCallOutEvent(callOutType, index1, index2);
}

//  QFutureCallOutEvent::QFutureCallOutEvent(CallOutType callOutType, int
//      index1, const QString &text)
extern "C" Q_DECL_EXPORT
QFutureCallOutEvent *ritual_ZN19QFutureCallOutEventC1ENS_11CallOutTypeEiRK7QString(
    QFutureCallOutEvent::CallOutType callOutType,
    int index1,
    const QString *text) {
  return new CuteQFutureCallOutEvent(callOutType, index1, *text);
}

//  a Python function taken by a CuteQFutureCallOutEvent, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QFutureCallOutEvent(
    QFutureCallOutEvent *self,
    const char *key,
    void *call) {
  return static_cast<CuteQFutureCallOutEvent *>(self)->take(key, call);
}

//  QFutureCallOutEvent *QFutureCallOutEvent::clone() const
extern "C" Q_DECL_EXPORT
QFutureCallOutEvent *ritual_own_ZNK19QFutureCallOutEvent5cloneEv(
    const QFutureCallOutEvent *self) {
  return self->QFutureCallOutEvent::clone();
}

#endif  // QT_CONFIG(future)
#endif  // QT_CONFIG(future)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(future)
#if QT_CONFIG(future)

//  reads the data member CallOutType QFutureCallOutEvent::callOutType
extern "C" Q_DECL_EXPORT
QFutureCallOutEvent::CallOutType ritual_get_19QFutureCallOutEvent11callOutType(
    QFutureCallOutEvent *self) {
  return self->callOutType;
}

//  writes the data member CallOutType QFutureCallOutEvent::callOutType
extern "C" Q_DECL_EXPORT
void ritual_set_19QFutureCallOutEvent11callOutType(
    QFutureCallOutEvent *self,
    QFutureCallOutEvent::CallOutType value) {
  self->callOutType = value;
}

//  reads the data member int QFutureCallOutEvent::index1
extern "C" Q_DECL_EXPORT
int ritual_get_19QFutureCallOutEvent6index1(QFutureCallOutEvent *self) {
  return self->index1;
}

//  writes the data member int QFutureCallOutEvent::index1
extern "C" Q_DECL_EXPORT
void ritual_set_19QFutureCallOutEvent6index1(
    QFutureCallOutEvent *self,
    int value) {
  self->index1 = value;
}

//  reads the data member int QFutureCallOutEvent::index2
extern "C" Q_DECL_EXPORT
int ritual_get_19QFutureCallOutEvent6index2(QFutureCallOutEvent *self) {
  return self->index2;
}

//  writes the data member int QFutureCallOutEvent::index2
extern "C" Q_DECL_EXPORT
void ritual_set_19QFutureCallOutEvent6index2(
    QFutureCallOutEvent *self,
    int value) {
  self->index2 = value;
}

//  reads the data member QString QFutureCallOutEvent::text
extern "C" Q_DECL_EXPORT
QString *ritual_get_19QFutureCallOutEvent4text(QFutureCallOutEvent *self) {
  return new QString(self->text);
}

//  writes the data member QString QFutureCallOutEvent::text
extern "C" Q_DECL_EXPORT
void ritual_set_19QFutureCallOutEvent4text(
    QFutureCallOutEvent *self,
    const QString *value) {
  self->text = *value;
}

#endif  // QT_CONFIG(future)
#endif  // QT_CONFIG(future)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(future)
#if QT_CONFIG(future)

//  the QMetaType of QFutureCallOutEvent, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QFutureCallOutEvent() {
  return new QMetaType(QMetaType::fromType<QFutureCallOutEvent>());
}

#endif  // QT_CONFIG(future)
#endif  // QT_CONFIG(future)
