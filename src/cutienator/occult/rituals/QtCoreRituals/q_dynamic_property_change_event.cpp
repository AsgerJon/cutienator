//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qcoreevent.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qcoreevent.h>
#include <QtCore/qbytearray.h>
#include <cstring>

//  A QDynamicPropertyChangeEvent that Python can take functions over in. Every QDynamicPropertyChangeEvent
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQDynamicPropertyChangeEventCall0)(const void *, int *);
typedef void (*CuteQDynamicPropertyChangeEventCall1)(const void *, bool, int *);
class CuteQDynamicPropertyChangeEvent : public QDynamicPropertyChangeEvent {
public:
  using QDynamicPropertyChangeEvent::QDynamicPropertyChangeEvent;
  CuteQDynamicPropertyChangeEvent(const QDynamicPropertyChangeEvent & other) : QDynamicPropertyChangeEvent(other) {}
  void *taken[2] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK6QEvent5cloneEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN6QEvent11setAcceptedEb")) {
      taken[1] = call;
      return true;
    }
    return false;
  }

  //  QDynamicPropertyChangeEvent *QDynamicPropertyChangeEvent::clone()
  //      const
  QDynamicPropertyChangeEvent *clone() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQDynamicPropertyChangeEventCall0 call = reinterpret_cast<CuteQDynamicPropertyChangeEventCall0>(taken[0]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QDynamicPropertyChangeEvent *>(given);
    }
    return QDynamicPropertyChangeEvent::clone();
  }

  //  void QEvent::setAccepted(bool accepted)
  void setAccepted(bool accepted) override {
    if (taken[1]) {
      int handled = 0;
      CuteQDynamicPropertyChangeEventCall1 call = reinterpret_cast<CuteQDynamicPropertyChangeEventCall1>(taken[1]);
      call(this, accepted, &handled);
      if (handled) return;
    }
    QEvent::setAccepted(accepted);
  }
};

//  QDynamicPropertyChangeEvent::QDynamicPropertyChangeEvent(const
//      QDynamicPropertyChangeEvent &a0)
extern "C" Q_DECL_EXPORT
QDynamicPropertyChangeEvent *ritual_ZN27QDynamicPropertyChangeEventC1ERKS_(
    const QDynamicPropertyChangeEvent *a0) {
  return new CuteQDynamicPropertyChangeEvent(*a0);
}

//  QDynamicPropertyChangeEvent &QDynamicPropertyChangeEvent::operator=(const
//      QDynamicPropertyChangeEvent &other)
extern "C" Q_DECL_EXPORT
QDynamicPropertyChangeEvent *ritual_ZN27QDynamicPropertyChangeEventaSERKS_(
    QDynamicPropertyChangeEvent *self,
    const QDynamicPropertyChangeEvent *other) {
  return &(self->operator=(*other));
}

//  QDynamicPropertyChangeEvent *QDynamicPropertyChangeEvent::clone() const
extern "C" Q_DECL_EXPORT
QDynamicPropertyChangeEvent *ritual_ZNK27QDynamicPropertyChangeEvent5cloneEv(
    const QDynamicPropertyChangeEvent *self) {
  return self->clone();
}

//  QDynamicPropertyChangeEvent::~QDynamicPropertyChangeEvent()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QDynamicPropertyChangeEventD1Ev(
    QDynamicPropertyChangeEvent *self) {
  delete self;
}

//  QDynamicPropertyChangeEvent::QDynamicPropertyChangeEvent(const QByteArray
//      &name)
extern "C" Q_DECL_EXPORT
QDynamicPropertyChangeEvent *ritual_ZN27QDynamicPropertyChangeEventC1ERK10QByteArray(
    const QByteArray *name) {
  return new CuteQDynamicPropertyChangeEvent(*name);
}

//  QByteArray QDynamicPropertyChangeEvent::propertyName() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK27QDynamicPropertyChangeEvent12propertyNameEv(
    const QDynamicPropertyChangeEvent *self) {
  return new QByteArray(self->propertyName());
}

//  a Python function taken by a CuteQDynamicPropertyChangeEvent, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QDynamicPropertyChangeEvent(
    QDynamicPropertyChangeEvent *self,
    const char *key,
    void *call) {
  return static_cast<CuteQDynamicPropertyChangeEvent *>(self)->take(key, call);
}

//  QDynamicPropertyChangeEvent *QDynamicPropertyChangeEvent::clone() const
extern "C" Q_DECL_EXPORT
QDynamicPropertyChangeEvent *ritual_own_ZNK27QDynamicPropertyChangeEvent5cloneEv(
    const QDynamicPropertyChangeEvent *self) {
  return self->QDynamicPropertyChangeEvent::clone();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QByteArray QDynamicPropertyChangeEvent::n
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_27QDynamicPropertyChangeEvent1n(
    QDynamicPropertyChangeEvent *self) {
  return &self->n;
}

//  writes the data member QByteArray QDynamicPropertyChangeEvent::n
extern "C" Q_DECL_EXPORT
void ritual_set_27QDynamicPropertyChangeEvent1n(
    QDynamicPropertyChangeEvent *self,
    const QByteArray *value) {
  self->n = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QDynamicPropertyChangeEvent, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDynamicPropertyChangeEvent() {
  return new QMetaType(QMetaType::fromType<QDynamicPropertyChangeEvent>());
}
