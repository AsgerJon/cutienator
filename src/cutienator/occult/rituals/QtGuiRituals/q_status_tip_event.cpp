//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qevent.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#if !defined(QT_NO_STATUSTIP)
#include <QtGui/qevent.h>
#include <QtCore/qstring.h>
#include <cstring>

//  A QStatusTipEvent that Python can take functions over in. Every QStatusTipEvent
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_STATUSTIP)
typedef void * (*CuteQStatusTipEventCall0)(const void *, int *);
#endif  // !defined(QT_NO_STATUSTIP)
typedef void (*CuteQStatusTipEventCall1)(const void *, bool, int *);
class CuteQStatusTipEvent : public QStatusTipEvent {
public:
  using QStatusTipEvent::QStatusTipEvent;
  CuteQStatusTipEvent(const QStatusTipEvent & other) : QStatusTipEvent(other) {}
  void *taken[2] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_STATUSTIP)
    if (!std::strcmp(key, "_ZNK6QEvent5cloneEv")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_STATUSTIP)
    if (!std::strcmp(key, "_ZN6QEvent11setAcceptedEb")) {
      taken[1] = call;
      return true;
    }
    return false;
  }

#if !defined(QT_NO_STATUSTIP)
  //  QStatusTipEvent *QStatusTipEvent::clone() const
  QStatusTipEvent *clone() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQStatusTipEventCall0 call = reinterpret_cast<CuteQStatusTipEventCall0>(taken[0]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QStatusTipEvent *>(given);
    }
    return QStatusTipEvent::clone();
  }
#endif  // !defined(QT_NO_STATUSTIP)

  //  void QEvent::setAccepted(bool accepted)
  void setAccepted(bool accepted) override {
    if (taken[1]) {
      int handled = 0;
      CuteQStatusTipEventCall1 call = reinterpret_cast<CuteQStatusTipEventCall1>(taken[1]);
      call(this, accepted, &handled);
      if (handled) return;
    }
    QEvent::setAccepted(accepted);
  }
};

//  QStatusTipEvent::QStatusTipEvent(const QStatusTipEvent &a0)
extern "C" Q_DECL_EXPORT
QStatusTipEvent *ritual_ZN15QStatusTipEventC1ERKS_(
    const QStatusTipEvent *a0) {
  return new CuteQStatusTipEvent(*a0);
}

//  QStatusTipEvent &QStatusTipEvent::operator=(const QStatusTipEvent &other)
extern "C" Q_DECL_EXPORT
QStatusTipEvent *ritual_ZN15QStatusTipEventaSERKS_(
    QStatusTipEvent *self,
    const QStatusTipEvent *other) {
  return &(self->operator=(*other));
}

//  QStatusTipEvent *QStatusTipEvent::clone() const
extern "C" Q_DECL_EXPORT
QStatusTipEvent *ritual_ZNK15QStatusTipEvent5cloneEv(
    const QStatusTipEvent *self) {
  return self->clone();
}

//  QStatusTipEvent::~QStatusTipEvent()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QStatusTipEventD1Ev(QStatusTipEvent *self) {
  delete self;
}

//  QStatusTipEvent::QStatusTipEvent(const QString &tip)
extern "C" Q_DECL_EXPORT
QStatusTipEvent *ritual_ZN15QStatusTipEventC1ERK7QString(
    const QString *tip) {
  return new CuteQStatusTipEvent(*tip);
}

//  QString QStatusTipEvent::tip() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK15QStatusTipEvent3tipEv(const QStatusTipEvent *self) {
  return new QString(self->tip());
}

//  a Python function taken by a CuteQStatusTipEvent, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QStatusTipEvent(
    QStatusTipEvent *self,
    const char *key,
    void *call) {
  return static_cast<CuteQStatusTipEvent *>(self)->take(key, call);
}

//  QStatusTipEvent *QStatusTipEvent::clone() const
extern "C" Q_DECL_EXPORT
QStatusTipEvent *ritual_own_ZNK15QStatusTipEvent5cloneEv(
    const QStatusTipEvent *self) {
  return self->QStatusTipEvent::clone();
}

#endif  // !defined(QT_NO_STATUSTIP)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_STATUSTIP)

//  reads the data member QString QStatusTipEvent::m_tip
extern "C" Q_DECL_EXPORT
QString *ritual_get_15QStatusTipEvent5m_tip(QStatusTipEvent *self) {
  return new QString(self->m_tip);
}

//  writes the data member QString QStatusTipEvent::m_tip
extern "C" Q_DECL_EXPORT
void ritual_set_15QStatusTipEvent5m_tip(
    QStatusTipEvent *self,
    const QString *value) {
  self->m_tip = *value;
}

#endif  // !defined(QT_NO_STATUSTIP)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_STATUSTIP)

//  the QMetaType of QStatusTipEvent, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QStatusTipEvent() {
  return new QMetaType(QMetaType::fromType<QStatusTipEvent>());
}

#endif  // !defined(QT_NO_STATUSTIP)
