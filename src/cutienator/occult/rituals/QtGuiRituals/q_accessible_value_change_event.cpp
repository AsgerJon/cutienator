//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qaccessible.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#if QT_CONFIG(accessibility)
#include <QtGui/qaccessible.h>
#include <QtCore/qvariant.h>
#include <cstring>

//  A QAccessibleValueChangeEvent that Python can take functions over in. Every QAccessibleValueChangeEvent
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleValueChangeEventCall0)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
class CuteQAccessibleValueChangeEvent : public QAccessibleValueChangeEvent {
public:
  using QAccessibleValueChangeEvent::QAccessibleValueChangeEvent;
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
      CuteQAccessibleValueChangeEventCall0 call = reinterpret_cast<CuteQAccessibleValueChangeEventCall0>(taken[0]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QAccessibleInterface *>(given);
    }
    return QAccessibleEvent::accessibleInterface();
  }
#endif  // QT_CONFIG(accessibility)
};

//  QAccessibleValueChangeEvent::QAccessibleValueChangeEvent(QObject *obj,
//      const QVariant &val)
extern "C" Q_DECL_EXPORT
QAccessibleValueChangeEvent *ritual_ZN27QAccessibleValueChangeEventC1EP7QObjectRK8QVariant(
    QObject *obj,
    const QVariant *val) {
  return new CuteQAccessibleValueChangeEvent(obj, *val);
}

//  QAccessibleValueChangeEvent::QAccessibleValueChangeEvent(QAccessibleInter
//      face *iface, const QVariant &val)
extern "C" Q_DECL_EXPORT
QAccessibleValueChangeEvent *ritual_ZN27QAccessibleValueChangeEventC1EP20QAccessibleInterfaceRK8QVariant(
    QAccessibleInterface *iface,
    const QVariant *val) {
  return new CuteQAccessibleValueChangeEvent(iface, *val);
}

//  QAccessibleValueChangeEvent::~QAccessibleValueChangeEvent()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QAccessibleValueChangeEventD1Ev(
    QAccessibleValueChangeEvent *self) {
  delete self;
}

//  void QAccessibleValueChangeEvent::setValue(const QVariant &val)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QAccessibleValueChangeEvent8setValueERK8QVariant(
    QAccessibleValueChangeEvent *self,
    const QVariant *val) {
  self->setValue(*val);
}

//  QVariant QAccessibleValueChangeEvent::value() const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK27QAccessibleValueChangeEvent5valueEv(
    const QAccessibleValueChangeEvent *self) {
  return new QVariant(self->value());
}

//  a Python function taken by a CuteQAccessibleValueChangeEvent, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAccessibleValueChangeEvent(
    QAccessibleValueChangeEvent *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAccessibleValueChangeEvent *>(self)->take(key, call);
}

#endif  // QT_CONFIG(accessibility)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(accessibility)

//  reads the data member QVariant QAccessibleValueChangeEvent::m_value
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_27QAccessibleValueChangeEvent7m_value(
    QAccessibleValueChangeEvent *self) {
  return &self->m_value;
}

//  writes the data member QVariant QAccessibleValueChangeEvent::m_value
extern "C" Q_DECL_EXPORT
void ritual_set_27QAccessibleValueChangeEvent7m_value(
    QAccessibleValueChangeEvent *self,
    const QVariant *value) {
  self->m_value = *value;
}

#endif  // QT_CONFIG(accessibility)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(accessibility)

//  the QMetaType of QAccessibleValueChangeEvent, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAccessibleValueChangeEvent() {
  return new QMetaType(QMetaType::fromType<QAccessibleValueChangeEvent>());
}

#endif  // QT_CONFIG(accessibility)
