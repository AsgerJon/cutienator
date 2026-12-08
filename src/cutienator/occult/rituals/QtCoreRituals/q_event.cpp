//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qcoreevent.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qcoreevent.h>
#include <cstring>
#include <QtCore/qmetatype.h>

//  A QEvent that Python can take functions over in. Every QEvent
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQEventCall0)(const void *, bool, int *);
typedef void * (*CuteQEventCall1)(const void *, int *);
class CuteQEvent : public QEvent {
public:
  using QEvent::QEvent;
  CuteQEvent(const QEvent & other) : QEvent(other) {}
  void *taken[2] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN6QEvent11setAcceptedEb")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK6QEvent5cloneEv")) {
      taken[1] = call;
      return true;
    }
    return false;
  }

  //  void QEvent::setAccepted(bool accepted)
  void setAccepted(bool accepted) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQEventCall0 cuteCall = reinterpret_cast<CuteQEventCall0>(taken[0]);
      cuteCall(this, accepted, &cuteHandled);
      if (cuteHandled) return;
    }
    QEvent::setAccepted(accepted);
  }

  //  QEvent *QEvent::clone() const
  QEvent *clone() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQEventCall1 cuteCall = reinterpret_cast<CuteQEventCall1>(taken[1]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QEvent *>(cuteGiven);
    }
    return QEvent::clone();
  }
};

//  QEvent::QEvent(const QEvent &a0)
extern "C" Q_DECL_EXPORT
QEvent *ritual_ZN6QEventC1ERKS_(const QEvent *a0) {
  return new CuteQEvent(*a0);
}

//  QEvent &QEvent::operator=(const QEvent &other)
extern "C" Q_DECL_EXPORT
QEvent *ritual_ZN6QEventaSERKS_(QEvent *self, const QEvent *other) {
  return &(self->operator=(*other));
}

//  QEvent::QEvent(Type type)
extern "C" Q_DECL_EXPORT
QEvent *ritual_ZN6QEventC1ENS_4TypeE(QEvent::Type type) {
  return new CuteQEvent(type);
}

//  QEvent::~QEvent()
extern "C" Q_DECL_EXPORT
void ritual_ZN6QEventD1Ev(QEvent *self) {
  delete self;
}

//  Type QEvent::type() const
extern "C" Q_DECL_EXPORT
QEvent::Type ritual_ZNK6QEvent4typeEv(const QEvent *self) {
  return self->type();
}

//  bool QEvent::spontaneous() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK6QEvent11spontaneousEv(const QEvent *self) {
  return self->spontaneous();
}

//  void QEvent::setAccepted(bool accepted)
extern "C" Q_DECL_EXPORT
void ritual_ZN6QEvent11setAcceptedEb(QEvent *self, bool accepted) {
  self->setAccepted(accepted);
}

//  bool QEvent::isAccepted() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK6QEvent10isAcceptedEv(const QEvent *self) {
  return self->isAccepted();
}

//  void QEvent::accept()
extern "C" Q_DECL_EXPORT
void ritual_ZN6QEvent6acceptEv(QEvent *self) {
  self->accept();
}

//  void QEvent::ignore()
extern "C" Q_DECL_EXPORT
void ritual_ZN6QEvent6ignoreEv(QEvent *self) {
  self->ignore();
}

//  bool QEvent::isInputEvent() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK6QEvent12isInputEventEv(const QEvent *self) {
  return self->isInputEvent();
}

//  bool QEvent::isPointerEvent() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK6QEvent14isPointerEventEv(const QEvent *self) {
  return self->isPointerEvent();
}

//  bool QEvent::isSinglePointEvent() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK6QEvent18isSinglePointEventEv(const QEvent *self) {
  return self->isSinglePointEvent();
}

//  int QEvent::registerEventType(int hint)
extern "C" Q_DECL_EXPORT
int ritual_ZN6QEvent17registerEventTypeEi(int hint) {
  return QEvent::registerEventType(hint);
}

//  QEvent *QEvent::clone() const
extern "C" Q_DECL_EXPORT
QEvent *ritual_ZNK6QEvent5cloneEv(const QEvent *self) {
  return self->clone();
}

//  QEvent::QEvent(Type type, InputEventTag a1)
extern "C" Q_DECL_EXPORT
QEvent *ritual_ZN6QEventC1ENS_4TypeENS_13InputEventTagE(
    QEvent::Type type,
    const QEvent::InputEventTag *a1) {
  return new CuteQEvent(type, *a1);
}

//  QEvent::QEvent(Type type, PointerEventTag a1)
extern "C" Q_DECL_EXPORT
QEvent *ritual_ZN6QEventC1ENS_4TypeENS_15PointerEventTagE(
    QEvent::Type type,
    const QEvent::PointerEventTag *a1) {
  return new CuteQEvent(type, *a1);
}

//  QEvent::QEvent(Type type, SinglePointEventTag a1)
extern "C" Q_DECL_EXPORT
QEvent *ritual_ZN6QEventC1ENS_4TypeENS_19SinglePointEventTagE(
    QEvent::Type type,
    const QEvent::SinglePointEventTag *a1) {
  return new CuteQEvent(type, *a1);
}

//  reads the data member quint16 QEvent::t
extern "C" Q_DECL_EXPORT
quint16 ritual_get_6QEvent1t(QEvent *self) {
  return self->t;
}

//  writes the data member quint16 QEvent::t
extern "C" Q_DECL_EXPORT
void ritual_set_6QEvent1t(QEvent *self, quint16 value) {
  self->t = value;
}

//  a Python function taken by a CuteQEvent, for the function named by the
//      key
extern "C" Q_DECL_EXPORT
bool ritual_take_QEvent(QEvent *self, const char *key, void *call) {
  return static_cast<CuteQEvent *>(self)->take(key, call);
}

//  the QMetaType of QEvent, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QEvent() {
  return new QMetaType(QMetaType::fromType<QEvent>());
}

//  the meta-object moc wrote for QEvent, which Qt marks Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QEvent() {
  return &QEvent::staticMetaObject;
}

//  void QEvent::setAccepted(bool accepted)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN6QEvent11setAcceptedEb(QEvent *self, bool accepted) {
  self->QEvent::setAccepted(accepted);
}

//  QEvent *QEvent::clone() const
extern "C" Q_DECL_EXPORT
QEvent *ritual_own_ZNK6QEvent5cloneEv(const QEvent *self) {
  return self->QEvent::clone();
}
