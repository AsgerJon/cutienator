//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qaccessible.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#if QT_CONFIG(accessibility)
#include <QtGui/qaccessible.h>
#include <QtCore/qstring.h>
#include <cstring>

//  A QAccessibleTextUpdateEvent that Python can take functions over in. Every QAccessibleTextUpdateEvent
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleTextUpdateEventCall0)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
class CuteQAccessibleTextUpdateEvent : public QAccessibleTextUpdateEvent {
public:
  using QAccessibleTextUpdateEvent::QAccessibleTextUpdateEvent;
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
      CuteQAccessibleTextUpdateEventCall0 call = reinterpret_cast<CuteQAccessibleTextUpdateEventCall0>(taken[0]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QAccessibleInterface *>(given);
    }
    return QAccessibleEvent::accessibleInterface();
  }
#endif  // QT_CONFIG(accessibility)
};

//  QAccessibleTextUpdateEvent::QAccessibleTextUpdateEvent(QObject *obj, int
//      position, const QString &oldText, const QString &text)
extern "C" Q_DECL_EXPORT
QAccessibleTextUpdateEvent *ritual_ZN26QAccessibleTextUpdateEventC1EP7QObjectiRK7QStringS4_(
    QObject *obj,
    int position,
    const QString *oldText,
    const QString *text) {
  return new CuteQAccessibleTextUpdateEvent(obj, position, *oldText, *text);
}

//  QAccessibleTextUpdateEvent::QAccessibleTextUpdateEvent(QAccessibleInterfa
//      ce *iface, int position, const QString &oldText, const QString &text)
extern "C" Q_DECL_EXPORT
QAccessibleTextUpdateEvent *ritual_ZN26QAccessibleTextUpdateEventC1EP20QAccessibleInterfaceiRK7QStringS4_(
    QAccessibleInterface *iface,
    int position,
    const QString *oldText,
    const QString *text) {
  return new CuteQAccessibleTextUpdateEvent(
      iface,
      position,
      *oldText,
      *text);
}

//  QAccessibleTextUpdateEvent::~QAccessibleTextUpdateEvent()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QAccessibleTextUpdateEventD1Ev(
    QAccessibleTextUpdateEvent *self) {
  delete self;
}

//  QString QAccessibleTextUpdateEvent::textRemoved() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK26QAccessibleTextUpdateEvent11textRemovedEv(
    const QAccessibleTextUpdateEvent *self) {
  return new QString(self->textRemoved());
}

//  QString QAccessibleTextUpdateEvent::textInserted() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK26QAccessibleTextUpdateEvent12textInsertedEv(
    const QAccessibleTextUpdateEvent *self) {
  return new QString(self->textInserted());
}

//  int QAccessibleTextUpdateEvent::changePosition() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK26QAccessibleTextUpdateEvent14changePositionEv(
    const QAccessibleTextUpdateEvent *self) {
  return self->changePosition();
}

//  a Python function taken by a CuteQAccessibleTextUpdateEvent, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAccessibleTextUpdateEvent(
    QAccessibleTextUpdateEvent *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAccessibleTextUpdateEvent *>(self)->take(key, call);
}

#endif  // QT_CONFIG(accessibility)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(accessibility)

//  reads the data member int QAccessibleTextUpdateEvent::m_position
extern "C" Q_DECL_EXPORT
int ritual_get_26QAccessibleTextUpdateEvent10m_position(
    QAccessibleTextUpdateEvent *self) {
  return self->m_position;
}

//  writes the data member int QAccessibleTextUpdateEvent::m_position
extern "C" Q_DECL_EXPORT
void ritual_set_26QAccessibleTextUpdateEvent10m_position(
    QAccessibleTextUpdateEvent *self,
    int value) {
  self->m_position = value;
}

//  reads the data member QString QAccessibleTextUpdateEvent::m_oldText
extern "C" Q_DECL_EXPORT
QString *ritual_get_26QAccessibleTextUpdateEvent9m_oldText(
    QAccessibleTextUpdateEvent *self) {
  return new QString(self->m_oldText);
}

//  writes the data member QString QAccessibleTextUpdateEvent::m_oldText
extern "C" Q_DECL_EXPORT
void ritual_set_26QAccessibleTextUpdateEvent9m_oldText(
    QAccessibleTextUpdateEvent *self,
    const QString *value) {
  self->m_oldText = *value;
}

//  reads the data member QString QAccessibleTextUpdateEvent::m_text
extern "C" Q_DECL_EXPORT
QString *ritual_get_26QAccessibleTextUpdateEvent6m_text(
    QAccessibleTextUpdateEvent *self) {
  return new QString(self->m_text);
}

//  writes the data member QString QAccessibleTextUpdateEvent::m_text
extern "C" Q_DECL_EXPORT
void ritual_set_26QAccessibleTextUpdateEvent6m_text(
    QAccessibleTextUpdateEvent *self,
    const QString *value) {
  self->m_text = *value;
}

#endif  // QT_CONFIG(accessibility)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(accessibility)

//  the QMetaType of QAccessibleTextUpdateEvent, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAccessibleTextUpdateEvent() {
  return new QMetaType(QMetaType::fromType<QAccessibleTextUpdateEvent>());
}

#endif  // QT_CONFIG(accessibility)
