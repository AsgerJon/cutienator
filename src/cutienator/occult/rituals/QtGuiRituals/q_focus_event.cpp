//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qevent.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qevent.h>
#include <cstring>
#include <QtCore/qmetatype.h>

//  A QFocusEvent that Python can take functions over in. Every QFocusEvent
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQFocusEventCall0)(const void *, int *);
typedef void (*CuteQFocusEventCall1)(const void *, bool, int *);
class CuteQFocusEvent : public QFocusEvent {
public:
  using QFocusEvent::QFocusEvent;
  CuteQFocusEvent(const QFocusEvent & other) : QFocusEvent(other) {}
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

  //  QFocusEvent *QFocusEvent::clone() const
  QFocusEvent *clone() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQFocusEventCall0 cuteCall = reinterpret_cast<CuteQFocusEventCall0>(taken[0]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QFocusEvent *>(cuteGiven);
    }
    return QFocusEvent::clone();
  }

  //  void QEvent::setAccepted(bool accepted)
  void setAccepted(bool accepted) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQFocusEventCall1 cuteCall = reinterpret_cast<CuteQFocusEventCall1>(taken[1]);
      cuteCall(this, accepted, &cuteHandled);
      if (cuteHandled) return;
    }
    QEvent::setAccepted(accepted);
  }
};

//  QFocusEvent::QFocusEvent(const QFocusEvent &a0)
extern "C" Q_DECL_EXPORT
QFocusEvent *ritual_ZN11QFocusEventC1ERKS_(const QFocusEvent *a0) {
  return new CuteQFocusEvent(*a0);
}

//  QFocusEvent &QFocusEvent::operator=(const QFocusEvent &other)
extern "C" Q_DECL_EXPORT
QFocusEvent *ritual_ZN11QFocusEventaSERKS_(
    QFocusEvent *self,
    const QFocusEvent *other) {
  return &(self->operator=(*other));
}

//  QFocusEvent *QFocusEvent::clone() const
extern "C" Q_DECL_EXPORT
QFocusEvent *ritual_ZNK11QFocusEvent5cloneEv(const QFocusEvent *self) {
  return self->clone();
}

//  QFocusEvent::~QFocusEvent()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QFocusEventD1Ev(QFocusEvent *self) {
  delete self;
}

//  QFocusEvent::QFocusEvent(Type type, Qt::FocusReason reason)
extern "C" Q_DECL_EXPORT
QFocusEvent *ritual_ZN11QFocusEventC1EN6QEvent4TypeEN2Qt11FocusReasonE(
    QEvent::Type type,
    Qt::FocusReason reason) {
  return new CuteQFocusEvent(type, reason);
}

//  bool QFocusEvent::gotFocus() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QFocusEvent8gotFocusEv(const QFocusEvent *self) {
  return self->gotFocus();
}

//  bool QFocusEvent::lostFocus() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QFocusEvent9lostFocusEv(const QFocusEvent *self) {
  return self->lostFocus();
}

//  Qt::FocusReason QFocusEvent::reason() const
extern "C" Q_DECL_EXPORT
Qt::FocusReason ritual_ZNK11QFocusEvent6reasonEv(const QFocusEvent *self) {
  return self->reason();
}

//  a Python function taken by a CuteQFocusEvent, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QFocusEvent(
    QFocusEvent *self,
    const char *key,
    void *call) {
  return static_cast<CuteQFocusEvent *>(self)->take(key, call);
}

//  the QMetaType of QFocusEvent, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QFocusEvent() {
  return new QMetaType(QMetaType::fromType<QFocusEvent>());
}

//  QFocusEvent *QFocusEvent::clone() const
extern "C" Q_DECL_EXPORT
QFocusEvent *ritual_own_ZNK11QFocusEvent5cloneEv(const QFocusEvent *self) {
  return self->QFocusEvent::clone();
}
