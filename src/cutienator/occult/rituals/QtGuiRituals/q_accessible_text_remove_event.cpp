//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qaccessible.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#if QT_CONFIG(accessibility)
#include <QtGui/qaccessible.h>
#include <QtCore/qstring.h>
#include <cstring>

//  A QAccessibleTextRemoveEvent that Python can take functions over in. Every QAccessibleTextRemoveEvent
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleTextRemoveEventCall0)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
class CuteQAccessibleTextRemoveEvent : public QAccessibleTextRemoveEvent {
public:
  using QAccessibleTextRemoveEvent::QAccessibleTextRemoveEvent;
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
      CuteQAccessibleTextRemoveEventCall0 call = reinterpret_cast<CuteQAccessibleTextRemoveEventCall0>(taken[0]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QAccessibleInterface *>(given);
    }
    return QAccessibleEvent::accessibleInterface();
  }
#endif  // QT_CONFIG(accessibility)
};

//  QAccessibleTextRemoveEvent::QAccessibleTextRemoveEvent(QObject *obj, int
//      position, const QString &text)
extern "C" Q_DECL_EXPORT
QAccessibleTextRemoveEvent *ritual_ZN26QAccessibleTextRemoveEventC1EP7QObjectiRK7QString(
    QObject *obj,
    int position,
    const QString *text) {
  return new CuteQAccessibleTextRemoveEvent(obj, position, *text);
}

//  QAccessibleTextRemoveEvent::QAccessibleTextRemoveEvent(QAccessibleInterfa
//      ce *iface, int position, const QString &text)
extern "C" Q_DECL_EXPORT
QAccessibleTextRemoveEvent *ritual_ZN26QAccessibleTextRemoveEventC1EP20QAccessibleInterfaceiRK7QString(
    QAccessibleInterface *iface,
    int position,
    const QString *text) {
  return new CuteQAccessibleTextRemoveEvent(iface, position, *text);
}

//  QAccessibleTextRemoveEvent::~QAccessibleTextRemoveEvent()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QAccessibleTextRemoveEventD1Ev(
    QAccessibleTextRemoveEvent *self) {
  delete self;
}

//  QString QAccessibleTextRemoveEvent::textRemoved() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK26QAccessibleTextRemoveEvent11textRemovedEv(
    const QAccessibleTextRemoveEvent *self) {
  return new QString(self->textRemoved());
}

//  int QAccessibleTextRemoveEvent::changePosition() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK26QAccessibleTextRemoveEvent14changePositionEv(
    const QAccessibleTextRemoveEvent *self) {
  return self->changePosition();
}

//  a Python function taken by a CuteQAccessibleTextRemoveEvent, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAccessibleTextRemoveEvent(
    QAccessibleTextRemoveEvent *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAccessibleTextRemoveEvent *>(self)->take(key, call);
}

#endif  // QT_CONFIG(accessibility)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(accessibility)

//  reads the data member int QAccessibleTextRemoveEvent::m_position
extern "C" Q_DECL_EXPORT
int ritual_get_26QAccessibleTextRemoveEvent10m_position(
    QAccessibleTextRemoveEvent *self) {
  return self->m_position;
}

//  writes the data member int QAccessibleTextRemoveEvent::m_position
extern "C" Q_DECL_EXPORT
void ritual_set_26QAccessibleTextRemoveEvent10m_position(
    QAccessibleTextRemoveEvent *self,
    int value) {
  self->m_position = value;
}

//  reads the data member QString QAccessibleTextRemoveEvent::m_text
extern "C" Q_DECL_EXPORT
QString *ritual_get_26QAccessibleTextRemoveEvent6m_text(
    QAccessibleTextRemoveEvent *self) {
  return new QString(self->m_text);
}

//  writes the data member QString QAccessibleTextRemoveEvent::m_text
extern "C" Q_DECL_EXPORT
void ritual_set_26QAccessibleTextRemoveEvent6m_text(
    QAccessibleTextRemoveEvent *self,
    const QString *value) {
  self->m_text = *value;
}

#endif  // QT_CONFIG(accessibility)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(accessibility)

//  the QMetaType of QAccessibleTextRemoveEvent, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAccessibleTextRemoveEvent() {
  return new QMetaType(QMetaType::fromType<QAccessibleTextRemoveEvent>());
}

#endif  // QT_CONFIG(accessibility)
