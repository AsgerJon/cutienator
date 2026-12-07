//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qaccessible.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#if QT_CONFIG(accessibility)
#include <QtGui/qaccessible.h>
#include <cstring>

//  A QAccessibleTextSelectionEvent that Python can take functions over in. Every QAccessibleTextSelectionEvent
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleTextSelectionEventCall0)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
class CuteQAccessibleTextSelectionEvent : public QAccessibleTextSelectionEvent {
public:
  using QAccessibleTextSelectionEvent::QAccessibleTextSelectionEvent;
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
      CuteQAccessibleTextSelectionEventCall0 call = reinterpret_cast<CuteQAccessibleTextSelectionEventCall0>(taken[0]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QAccessibleInterface *>(given);
    }
    return QAccessibleEvent::accessibleInterface();
  }
#endif  // QT_CONFIG(accessibility)
};

//  QAccessibleTextSelectionEvent::QAccessibleTextSelectionEvent(QObject
//      *obj, int start, int end)
extern "C" Q_DECL_EXPORT
QAccessibleTextSelectionEvent *ritual_ZN29QAccessibleTextSelectionEventC1EP7QObjectii(
    QObject *obj,
    int start,
    int end) {
  return new CuteQAccessibleTextSelectionEvent(obj, start, end);
}

//  QAccessibleTextSelectionEvent::QAccessibleTextSelectionEvent(QAccessibleI
//      nterface *iface, int start, int end)
extern "C" Q_DECL_EXPORT
QAccessibleTextSelectionEvent *ritual_ZN29QAccessibleTextSelectionEventC1EP20QAccessibleInterfaceii(
    QAccessibleInterface *iface,
    int start,
    int end) {
  return new CuteQAccessibleTextSelectionEvent(iface, start, end);
}

//  QAccessibleTextSelectionEvent::~QAccessibleTextSelectionEvent()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QAccessibleTextSelectionEventD1Ev(
    QAccessibleTextSelectionEvent *self) {
  delete self;
}

//  void QAccessibleTextSelectionEvent::setSelection(int start, int end)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QAccessibleTextSelectionEvent12setSelectionEii(
    QAccessibleTextSelectionEvent *self,
    int start,
    int end) {
  self->setSelection(start, end);
}

//  int QAccessibleTextSelectionEvent::selectionStart() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK29QAccessibleTextSelectionEvent14selectionStartEv(
    const QAccessibleTextSelectionEvent *self) {
  return self->selectionStart();
}

//  int QAccessibleTextSelectionEvent::selectionEnd() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK29QAccessibleTextSelectionEvent12selectionEndEv(
    const QAccessibleTextSelectionEvent *self) {
  return self->selectionEnd();
}

//  a Python function taken by a CuteQAccessibleTextSelectionEvent, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAccessibleTextSelectionEvent(
    QAccessibleTextSelectionEvent *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAccessibleTextSelectionEvent *>(self)->take(key, call);
}

#endif  // QT_CONFIG(accessibility)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(accessibility)

//  reads the data member int QAccessibleTextSelectionEvent::m_selectionStart
extern "C" Q_DECL_EXPORT
int ritual_get_29QAccessibleTextSelectionEvent16m_selectionStart(
    QAccessibleTextSelectionEvent *self) {
  return self->m_selectionStart;
}

//  writes the data member int
//      QAccessibleTextSelectionEvent::m_selectionStart
extern "C" Q_DECL_EXPORT
void ritual_set_29QAccessibleTextSelectionEvent16m_selectionStart(
    QAccessibleTextSelectionEvent *self,
    int value) {
  self->m_selectionStart = value;
}

//  reads the data member int QAccessibleTextSelectionEvent::m_selectionEnd
extern "C" Q_DECL_EXPORT
int ritual_get_29QAccessibleTextSelectionEvent14m_selectionEnd(
    QAccessibleTextSelectionEvent *self) {
  return self->m_selectionEnd;
}

//  writes the data member int QAccessibleTextSelectionEvent::m_selectionEnd
extern "C" Q_DECL_EXPORT
void ritual_set_29QAccessibleTextSelectionEvent14m_selectionEnd(
    QAccessibleTextSelectionEvent *self,
    int value) {
  self->m_selectionEnd = value;
}

#endif  // QT_CONFIG(accessibility)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(accessibility)

//  the QMetaType of QAccessibleTextSelectionEvent, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAccessibleTextSelectionEvent() {
  return new QMetaType(QMetaType::fromType<QAccessibleTextSelectionEvent>());
}

#endif  // QT_CONFIG(accessibility)
