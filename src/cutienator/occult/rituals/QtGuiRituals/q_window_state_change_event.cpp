//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qevent.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qevent.h>
#include <cstring>

//  A QWindowStateChangeEvent that Python can take functions over in. Every QWindowStateChangeEvent
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQWindowStateChangeEventCall0)(const void *, int *);
typedef void (*CuteQWindowStateChangeEventCall1)(const void *, bool, int *);
class CuteQWindowStateChangeEvent : public QWindowStateChangeEvent {
public:
  using QWindowStateChangeEvent::QWindowStateChangeEvent;
  CuteQWindowStateChangeEvent(const QWindowStateChangeEvent & other) : QWindowStateChangeEvent(other) {}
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

  //  QWindowStateChangeEvent *QWindowStateChangeEvent::clone() const
  QWindowStateChangeEvent *clone() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQWindowStateChangeEventCall0 call = reinterpret_cast<CuteQWindowStateChangeEventCall0>(taken[0]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QWindowStateChangeEvent *>(given);
    }
    return QWindowStateChangeEvent::clone();
  }

  //  void QEvent::setAccepted(bool accepted)
  void setAccepted(bool accepted) override {
    if (taken[1]) {
      int handled = 0;
      CuteQWindowStateChangeEventCall1 call = reinterpret_cast<CuteQWindowStateChangeEventCall1>(taken[1]);
      call(this, accepted, &handled);
      if (handled) return;
    }
    QEvent::setAccepted(accepted);
  }
};

//  QWindowStateChangeEvent::QWindowStateChangeEvent(const
//      QWindowStateChangeEvent &a0)
extern "C" Q_DECL_EXPORT
QWindowStateChangeEvent *ritual_ZN23QWindowStateChangeEventC1ERKS_(
    const QWindowStateChangeEvent *a0) {
  return new CuteQWindowStateChangeEvent(*a0);
}

//  QWindowStateChangeEvent &QWindowStateChangeEvent::operator=(const
//      QWindowStateChangeEvent &other)
extern "C" Q_DECL_EXPORT
QWindowStateChangeEvent *ritual_ZN23QWindowStateChangeEventaSERKS_(
    QWindowStateChangeEvent *self,
    const QWindowStateChangeEvent *other) {
  return &(self->operator=(*other));
}

//  QWindowStateChangeEvent *QWindowStateChangeEvent::clone() const
extern "C" Q_DECL_EXPORT
QWindowStateChangeEvent *ritual_ZNK23QWindowStateChangeEvent5cloneEv(
    const QWindowStateChangeEvent *self) {
  return self->clone();
}

//  QWindowStateChangeEvent::~QWindowStateChangeEvent()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QWindowStateChangeEventD1Ev(QWindowStateChangeEvent *self) {
  delete self;
}

//  QWindowStateChangeEvent::QWindowStateChangeEvent(Qt::WindowStates
//      oldState, bool isOverride)
extern "C" Q_DECL_EXPORT
QWindowStateChangeEvent *ritual_ZN23QWindowStateChangeEventC1E6QFlagsIN2Qt11WindowStateEEb(
    int oldState,
    bool isOverride) {
  return new CuteQWindowStateChangeEvent(
      QFlags<Qt::WindowState>::fromInt(oldState),
      isOverride);
}

//  Qt::WindowStates QWindowStateChangeEvent::oldState() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK23QWindowStateChangeEvent8oldStateEv(
    const QWindowStateChangeEvent *self) {
  return static_cast<int>(self->oldState().toInt());
}

//  bool QWindowStateChangeEvent::isOverride() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK23QWindowStateChangeEvent10isOverrideEv(
    const QWindowStateChangeEvent *self) {
  return self->isOverride();
}

//  a Python function taken by a CuteQWindowStateChangeEvent, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QWindowStateChangeEvent(
    QWindowStateChangeEvent *self,
    const char *key,
    void *call) {
  return static_cast<CuteQWindowStateChangeEvent *>(self)->take(key, call);
}

//  QWindowStateChangeEvent *QWindowStateChangeEvent::clone() const
extern "C" Q_DECL_EXPORT
QWindowStateChangeEvent *ritual_own_ZNK23QWindowStateChangeEvent5cloneEv(
    const QWindowStateChangeEvent *self) {
  return self->QWindowStateChangeEvent::clone();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member Qt::WindowStates
//      QWindowStateChangeEvent::m_oldStates
extern "C" Q_DECL_EXPORT
int ritual_get_23QWindowStateChangeEvent11m_oldStates(
    QWindowStateChangeEvent *self) {
  return static_cast<int>(self->m_oldStates.toInt());
}

//  writes the data member Qt::WindowStates
//      QWindowStateChangeEvent::m_oldStates
extern "C" Q_DECL_EXPORT
void ritual_set_23QWindowStateChangeEvent11m_oldStates(
    QWindowStateChangeEvent *self,
    int value) {
  self->m_oldStates = QFlags<Qt::WindowState>::fromInt(value);
}

//  reads the data member bool QWindowStateChangeEvent::m_override
extern "C" Q_DECL_EXPORT
bool ritual_get_23QWindowStateChangeEvent10m_override(
    QWindowStateChangeEvent *self) {
  return self->m_override;
}

//  writes the data member bool QWindowStateChangeEvent::m_override
extern "C" Q_DECL_EXPORT
void ritual_set_23QWindowStateChangeEvent10m_override(
    QWindowStateChangeEvent *self,
    bool value) {
  self->m_override = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QWindowStateChangeEvent, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWindowStateChangeEvent() {
  return new QMetaType(QMetaType::fromType<QWindowStateChangeEvent>());
}
