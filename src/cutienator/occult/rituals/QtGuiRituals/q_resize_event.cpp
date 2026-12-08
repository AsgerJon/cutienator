//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qevent.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qevent.h>
#include <QtCore/qsize.h>
#include <cstring>
#include <QtCore/qmetatype.h>

//  A QResizeEvent that Python can take functions over in. Every QResizeEvent
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQResizeEventCall0)(const void *, int *);
typedef void (*CuteQResizeEventCall1)(const void *, bool, int *);
class CuteQResizeEvent : public QResizeEvent {
public:
  using QResizeEvent::QResizeEvent;
  CuteQResizeEvent(const QResizeEvent & other) : QResizeEvent(other) {}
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

  //  QResizeEvent *QResizeEvent::clone() const
  QResizeEvent *clone() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQResizeEventCall0 cuteCall = reinterpret_cast<CuteQResizeEventCall0>(taken[0]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QResizeEvent *>(cuteGiven);
    }
    return QResizeEvent::clone();
  }

  //  void QEvent::setAccepted(bool accepted)
  void setAccepted(bool accepted) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQResizeEventCall1 cuteCall = reinterpret_cast<CuteQResizeEventCall1>(taken[1]);
      cuteCall(this, accepted, &cuteHandled);
      if (cuteHandled) return;
    }
    QEvent::setAccepted(accepted);
  }
};

//  QResizeEvent::QResizeEvent(const QResizeEvent &a0)
extern "C" Q_DECL_EXPORT
QResizeEvent *ritual_ZN12QResizeEventC1ERKS_(const QResizeEvent *a0) {
  return new CuteQResizeEvent(*a0);
}

//  QResizeEvent &QResizeEvent::operator=(const QResizeEvent &other)
extern "C" Q_DECL_EXPORT
QResizeEvent *ritual_ZN12QResizeEventaSERKS_(
    QResizeEvent *self,
    const QResizeEvent *other) {
  return &(self->operator=(*other));
}

//  QResizeEvent *QResizeEvent::clone() const
extern "C" Q_DECL_EXPORT
QResizeEvent *ritual_ZNK12QResizeEvent5cloneEv(const QResizeEvent *self) {
  return self->clone();
}

//  QResizeEvent::~QResizeEvent()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QResizeEventD1Ev(QResizeEvent *self) {
  delete self;
}

//  QResizeEvent::QResizeEvent(const QSize &size, const QSize &oldSize)
extern "C" Q_DECL_EXPORT
QResizeEvent *ritual_ZN12QResizeEventC1ERK5QSizeS2_(
    const QSize *size,
    const QSize *oldSize) {
  return new CuteQResizeEvent(*size, *oldSize);
}

//  const QSize &QResizeEvent::size() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK12QResizeEvent4sizeEv(const QResizeEvent *self) {
  return new QSize(self->size());
}

//  const QSize &QResizeEvent::oldSize() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK12QResizeEvent7oldSizeEv(const QResizeEvent *self) {
  return new QSize(self->oldSize());
}

//  reads the data member QSize QResizeEvent::m_size
extern "C" Q_DECL_EXPORT
QSize *ritual_get_12QResizeEvent6m_size(QResizeEvent *self) {
  return &self->m_size;
}

//  writes the data member QSize QResizeEvent::m_size
extern "C" Q_DECL_EXPORT
void ritual_set_12QResizeEvent6m_size(
    QResizeEvent *self,
    const QSize *value) {
  self->m_size = *value;
}

//  reads the data member QSize QResizeEvent::m_oldSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_12QResizeEvent9m_oldSize(QResizeEvent *self) {
  return &self->m_oldSize;
}

//  writes the data member QSize QResizeEvent::m_oldSize
extern "C" Q_DECL_EXPORT
void ritual_set_12QResizeEvent9m_oldSize(
    QResizeEvent *self,
    const QSize *value) {
  self->m_oldSize = *value;
}

//  a Python function taken by a CuteQResizeEvent, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QResizeEvent(
    QResizeEvent *self,
    const char *key,
    void *call) {
  return static_cast<CuteQResizeEvent *>(self)->take(key, call);
}

//  the QMetaType of QResizeEvent, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QResizeEvent() {
  return new QMetaType(QMetaType::fromType<QResizeEvent>());
}

//  QResizeEvent *QResizeEvent::clone() const
extern "C" Q_DECL_EXPORT
QResizeEvent *ritual_own_ZNK12QResizeEvent5cloneEv(
    const QResizeEvent *self) {
  return self->QResizeEvent::clone();
}
