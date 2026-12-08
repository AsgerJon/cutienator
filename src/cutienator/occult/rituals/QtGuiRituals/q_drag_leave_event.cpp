//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qevent.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#if QT_CONFIG(draganddrop)
#include <QtGui/qevent.h>
#include <cstring>
#include <QtCore/qmetatype.h>

//  A QDragLeaveEvent that Python can take functions over in. Every QDragLeaveEvent
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(draganddrop)
typedef void * (*CuteQDragLeaveEventCall0)(const void *, int *);
#endif  // QT_CONFIG(draganddrop)
typedef void (*CuteQDragLeaveEventCall1)(const void *, bool, int *);
class CuteQDragLeaveEvent : public QDragLeaveEvent {
public:
  using QDragLeaveEvent::QDragLeaveEvent;
  CuteQDragLeaveEvent(const QDragLeaveEvent & other) : QDragLeaveEvent(other) {}
  void *taken[2] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZNK6QEvent5cloneEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN6QEvent11setAcceptedEb")) {
      taken[1] = call;
      return true;
    }
    return false;
  }

#if QT_CONFIG(draganddrop)
  //  QDragLeaveEvent *QDragLeaveEvent::clone() const
  QDragLeaveEvent *clone() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQDragLeaveEventCall0 cuteCall = reinterpret_cast<CuteQDragLeaveEventCall0>(taken[0]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QDragLeaveEvent *>(cuteGiven);
    }
    return QDragLeaveEvent::clone();
  }
#endif  // QT_CONFIG(draganddrop)

  //  void QEvent::setAccepted(bool accepted)
  void setAccepted(bool accepted) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQDragLeaveEventCall1 cuteCall = reinterpret_cast<CuteQDragLeaveEventCall1>(taken[1]);
      cuteCall(this, accepted, &cuteHandled);
      if (cuteHandled) return;
    }
    QEvent::setAccepted(accepted);
  }
};

//  QDragLeaveEvent::QDragLeaveEvent(const QDragLeaveEvent &a0)
extern "C" Q_DECL_EXPORT
QDragLeaveEvent *ritual_ZN15QDragLeaveEventC1ERKS_(
    const QDragLeaveEvent *a0) {
  return new CuteQDragLeaveEvent(*a0);
}

//  QDragLeaveEvent &QDragLeaveEvent::operator=(const QDragLeaveEvent &other)
extern "C" Q_DECL_EXPORT
QDragLeaveEvent *ritual_ZN15QDragLeaveEventaSERKS_(
    QDragLeaveEvent *self,
    const QDragLeaveEvent *other) {
  return &(self->operator=(*other));
}

//  QDragLeaveEvent *QDragLeaveEvent::clone() const
extern "C" Q_DECL_EXPORT
QDragLeaveEvent *ritual_ZNK15QDragLeaveEvent5cloneEv(
    const QDragLeaveEvent *self) {
  return self->clone();
}

//  QDragLeaveEvent::~QDragLeaveEvent()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QDragLeaveEventD1Ev(QDragLeaveEvent *self) {
  delete self;
}

//  QDragLeaveEvent::QDragLeaveEvent()
extern "C" Q_DECL_EXPORT
QDragLeaveEvent *ritual_ZN15QDragLeaveEventC1Ev() {
  return new CuteQDragLeaveEvent();
}

//  a Python function taken by a CuteQDragLeaveEvent, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QDragLeaveEvent(
    QDragLeaveEvent *self,
    const char *key,
    void *call) {
  return static_cast<CuteQDragLeaveEvent *>(self)->take(key, call);
}

//  the QMetaType of QDragLeaveEvent, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDragLeaveEvent() {
  return new QMetaType(QMetaType::fromType<QDragLeaveEvent>());
}

//  QDragLeaveEvent *QDragLeaveEvent::clone() const
extern "C" Q_DECL_EXPORT
QDragLeaveEvent *ritual_own_ZNK15QDragLeaveEvent5cloneEv(
    const QDragLeaveEvent *self) {
  return self->QDragLeaveEvent::clone();
}

#endif  // QT_CONFIG(draganddrop)
