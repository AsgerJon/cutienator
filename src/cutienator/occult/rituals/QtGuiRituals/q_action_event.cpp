//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qevent.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#if QT_CONFIG(action)
#include <QtGui/qevent.h>
#include <cstring>

//  A QActionEvent that Python can take functions over in. Every QActionEvent
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(action)
typedef void * (*CuteQActionEventCall0)(const void *, int *);
#endif  // QT_CONFIG(action)
typedef void (*CuteQActionEventCall1)(const void *, bool, int *);
class CuteQActionEvent : public QActionEvent {
public:
  using QActionEvent::QActionEvent;
  CuteQActionEvent(const QActionEvent & other) : QActionEvent(other) {}
  void *taken[2] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(action)
    if (!std::strcmp(key, "_ZNK6QEvent5cloneEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(action)
    if (!std::strcmp(key, "_ZN6QEvent11setAcceptedEb")) {
      taken[1] = call;
      return true;
    }
    return false;
  }

#if QT_CONFIG(action)
  //  QActionEvent *QActionEvent::clone() const
  QActionEvent *clone() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQActionEventCall0 call = reinterpret_cast<CuteQActionEventCall0>(taken[0]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QActionEvent *>(given);
    }
    return QActionEvent::clone();
  }
#endif  // QT_CONFIG(action)

  //  void QEvent::setAccepted(bool accepted)
  void setAccepted(bool accepted) override {
    if (taken[1]) {
      int handled = 0;
      CuteQActionEventCall1 call = reinterpret_cast<CuteQActionEventCall1>(taken[1]);
      call(this, accepted, &handled);
      if (handled) return;
    }
    QEvent::setAccepted(accepted);
  }
};

//  QActionEvent::QActionEvent(const QActionEvent &a0)
extern "C" Q_DECL_EXPORT
QActionEvent *ritual_ZN12QActionEventC1ERKS_(const QActionEvent *a0) {
  return new CuteQActionEvent(*a0);
}

//  QActionEvent &QActionEvent::operator=(const QActionEvent &other)
extern "C" Q_DECL_EXPORT
QActionEvent *ritual_ZN12QActionEventaSERKS_(
    QActionEvent *self,
    const QActionEvent *other) {
  return &(self->operator=(*other));
}

//  QActionEvent *QActionEvent::clone() const
extern "C" Q_DECL_EXPORT
QActionEvent *ritual_ZNK12QActionEvent5cloneEv(const QActionEvent *self) {
  return self->clone();
}

//  QActionEvent::~QActionEvent()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QActionEventD1Ev(QActionEvent *self) {
  delete self;
}

//  QActionEvent::QActionEvent(int type, QAction *action, QAction *before)
extern "C" Q_DECL_EXPORT
QActionEvent *ritual_ZN12QActionEventC1EiP7QActionS1_(
    int type,
    QAction *action,
    QAction *before) {
  return new CuteQActionEvent(type, action, before);
}

//  QAction *QActionEvent::action() const
extern "C" Q_DECL_EXPORT
QAction *ritual_ZNK12QActionEvent6actionEv(const QActionEvent *self) {
  return self->action();
}

//  QAction *QActionEvent::before() const
extern "C" Q_DECL_EXPORT
QAction *ritual_ZNK12QActionEvent6beforeEv(const QActionEvent *self) {
  return self->before();
}

//  a Python function taken by a CuteQActionEvent, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QActionEvent(
    QActionEvent *self,
    const char *key,
    void *call) {
  return static_cast<CuteQActionEvent *>(self)->take(key, call);
}

//  QActionEvent *QActionEvent::clone() const
extern "C" Q_DECL_EXPORT
QActionEvent *ritual_own_ZNK12QActionEvent5cloneEv(
    const QActionEvent *self) {
  return self->QActionEvent::clone();
}

#endif  // QT_CONFIG(action)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(action)

//  reads the data member QAction * QActionEvent::m_action
extern "C" Q_DECL_EXPORT
QAction *ritual_get_12QActionEvent8m_action(QActionEvent *self) {
  return self->m_action;
}

//  writes the data member QAction * QActionEvent::m_action
extern "C" Q_DECL_EXPORT
void ritual_set_12QActionEvent8m_action(QActionEvent *self, QAction *value) {
  self->m_action = value;
}

//  reads the data member QAction * QActionEvent::m_before
extern "C" Q_DECL_EXPORT
QAction *ritual_get_12QActionEvent8m_before(QActionEvent *self) {
  return self->m_before;
}

//  writes the data member QAction * QActionEvent::m_before
extern "C" Q_DECL_EXPORT
void ritual_set_12QActionEvent8m_before(QActionEvent *self, QAction *value) {
  self->m_before = value;
}

#endif  // QT_CONFIG(action)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(action)

//  the QMetaType of QActionEvent, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QActionEvent() {
  return new QMetaType(QMetaType::fromType<QActionEvent>());
}

#endif  // QT_CONFIG(action)
