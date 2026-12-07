//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qaccessible.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#if QT_CONFIG(accessibility)
#include <QtGui/qaccessible.h>
#include <cstring>

//  A QAccessibleStateChangeEvent that Python can take functions over in. Every QAccessibleStateChangeEvent
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleStateChangeEventCall0)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
class CuteQAccessibleStateChangeEvent : public QAccessibleStateChangeEvent {
public:
  using QAccessibleStateChangeEvent::QAccessibleStateChangeEvent;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK16QAccessibleEvent19accessibleInterfaceEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
    return false;
  }

#if QT_CONFIG(accessibility)
  //  QAccessibleInterface *QAccessibleEvent::accessibleInterface() const
  QAccessibleInterface *accessibleInterface() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQAccessibleStateChangeEventCall0 call = reinterpret_cast<CuteQAccessibleStateChangeEventCall0>(taken[0]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QAccessibleInterface *>(given);
    }
    return QAccessibleEvent::accessibleInterface();
  }
#endif  // QT_CONFIG(accessibility)
};

//  QAccessibleStateChangeEvent::QAccessibleStateChangeEvent(QObject *obj,
//      QAccessible::State state)
extern "C" Q_DECL_EXPORT
QAccessibleStateChangeEvent *ritual_ZN27QAccessibleStateChangeEventC1EP7QObjectN11QAccessible5StateE(
    QObject *obj,
    const QAccessible::State *state) {
  return new CuteQAccessibleStateChangeEvent(obj, *state);
}

//  QAccessibleStateChangeEvent::QAccessibleStateChangeEvent(QAccessibleInter
//      face *iface, QAccessible::State state)
extern "C" Q_DECL_EXPORT
QAccessibleStateChangeEvent *ritual_ZN27QAccessibleStateChangeEventC1EP20QAccessibleInterfaceN11QAccessible5StateE(
    QAccessibleInterface *iface,
    const QAccessible::State *state) {
  return new CuteQAccessibleStateChangeEvent(iface, *state);
}

//  QAccessibleStateChangeEvent::~QAccessibleStateChangeEvent()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QAccessibleStateChangeEventD1Ev(
    QAccessibleStateChangeEvent *self) {
  delete self;
}

//  QAccessible::State QAccessibleStateChangeEvent::changedStates() const
extern "C" Q_DECL_EXPORT
QAccessible::State *ritual_ZNK27QAccessibleStateChangeEvent13changedStatesEv(
    const QAccessibleStateChangeEvent *self) {
  return new QAccessible::State(self->changedStates());
}

//  a Python function taken by a CuteQAccessibleStateChangeEvent, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAccessibleStateChangeEvent(
    QAccessibleStateChangeEvent *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAccessibleStateChangeEvent *>(self)->take(key, call);
}

#endif  // QT_CONFIG(accessibility)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(accessibility)

//  reads the data member QAccessible::State
//      QAccessibleStateChangeEvent::m_changedStates
extern "C" Q_DECL_EXPORT
QAccessible::State *ritual_get_27QAccessibleStateChangeEvent15m_changedStates(
    QAccessibleStateChangeEvent *self) {
  return &self->m_changedStates;
}

//  writes the data member QAccessible::State
//      QAccessibleStateChangeEvent::m_changedStates
extern "C" Q_DECL_EXPORT
void ritual_set_27QAccessibleStateChangeEvent15m_changedStates(
    QAccessibleStateChangeEvent *self,
    const QAccessible::State *value) {
  self->m_changedStates = *value;
}

#endif  // QT_CONFIG(accessibility)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(accessibility)

//  the QMetaType of QAccessibleStateChangeEvent, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAccessibleStateChangeEvent() {
  return new QMetaType(QMetaType::fromType<QAccessibleStateChangeEvent>());
}

#endif  // QT_CONFIG(accessibility)
