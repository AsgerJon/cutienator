//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qaccessible.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#if QT_CONFIG(accessibility)
#include <QtGui/qaccessible.h>
#include <cstring>
#include <QtCore/qmetatype.h>

//  A QAccessibleTextCursorEvent that Python can take functions over in. Every QAccessibleTextCursorEvent
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleTextCursorEventCall0)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
class CuteQAccessibleTextCursorEvent : public QAccessibleTextCursorEvent {
public:
  using QAccessibleTextCursorEvent::QAccessibleTextCursorEvent;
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
      int cuteHandled = 0;
      CuteQAccessibleTextCursorEventCall0 cuteCall = reinterpret_cast<CuteQAccessibleTextCursorEventCall0>(taken[0]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessibleInterface *>(cuteGiven);
    }
    return QAccessibleEvent::accessibleInterface();
  }
#endif  // QT_CONFIG(accessibility)
};

//  QAccessibleTextCursorEvent::QAccessibleTextCursorEvent(QObject *obj, int
//      cursorPos)
extern "C" Q_DECL_EXPORT
QAccessibleTextCursorEvent *ritual_ZN26QAccessibleTextCursorEventC1EP7QObjecti(
    QObject *obj,
    int cursorPos) {
  return new CuteQAccessibleTextCursorEvent(obj, cursorPos);
}

//  QAccessibleTextCursorEvent::QAccessibleTextCursorEvent(QAccessibleInterfa
//      ce *iface, int cursorPos)
extern "C" Q_DECL_EXPORT
QAccessibleTextCursorEvent *ritual_ZN26QAccessibleTextCursorEventC1EP20QAccessibleInterfacei(
    QAccessibleInterface *iface,
    int cursorPos) {
  return new CuteQAccessibleTextCursorEvent(iface, cursorPos);
}

//  QAccessibleTextCursorEvent::~QAccessibleTextCursorEvent()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QAccessibleTextCursorEventD1Ev(
    QAccessibleTextCursorEvent *self) {
  delete self;
}

//  void QAccessibleTextCursorEvent::setCursorPosition(int position)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QAccessibleTextCursorEvent17setCursorPositionEi(
    QAccessibleTextCursorEvent *self,
    int position) {
  self->setCursorPosition(position);
}

//  int QAccessibleTextCursorEvent::cursorPosition() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK26QAccessibleTextCursorEvent14cursorPositionEv(
    const QAccessibleTextCursorEvent *self) {
  return self->cursorPosition();
}

//  reads the data member int QAccessibleTextCursorEvent::m_cursorPosition
extern "C" Q_DECL_EXPORT
int ritual_get_26QAccessibleTextCursorEvent16m_cursorPosition(
    QAccessibleTextCursorEvent *self) {
  return self->m_cursorPosition;
}

//  writes the data member int QAccessibleTextCursorEvent::m_cursorPosition
extern "C" Q_DECL_EXPORT
void ritual_set_26QAccessibleTextCursorEvent16m_cursorPosition(
    QAccessibleTextCursorEvent *self,
    int value) {
  self->m_cursorPosition = value;
}

//  a Python function taken by a CuteQAccessibleTextCursorEvent, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAccessibleTextCursorEvent(
    QAccessibleTextCursorEvent *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAccessibleTextCursorEvent *>(self)->take(key, call);
}

//  the QMetaType of QAccessibleTextCursorEvent, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAccessibleTextCursorEvent() {
  return new QMetaType(QMetaType::fromType<QAccessibleTextCursorEvent>());
}

#endif  // QT_CONFIG(accessibility)
