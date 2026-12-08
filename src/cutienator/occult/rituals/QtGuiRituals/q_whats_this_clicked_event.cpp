//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qevent.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#if QT_CONFIG(whatsthis)
#include <QtGui/qevent.h>
#include <QtCore/qstring.h>
#include <cstring>
#include <QtCore/qmetatype.h>

//  A QWhatsThisClickedEvent that Python can take functions over in. Every QWhatsThisClickedEvent
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(whatsthis)
typedef void * (*CuteQWhatsThisClickedEventCall0)(const void *, int *);
#endif  // QT_CONFIG(whatsthis)
typedef void (*CuteQWhatsThisClickedEventCall1)(const void *, bool, int *);
class CuteQWhatsThisClickedEvent : public QWhatsThisClickedEvent {
public:
  using QWhatsThisClickedEvent::QWhatsThisClickedEvent;
  CuteQWhatsThisClickedEvent(const QWhatsThisClickedEvent & other) : QWhatsThisClickedEvent(other) {}
  void *taken[2] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(whatsthis)
    if (!std::strcmp(key, "_ZNK6QEvent5cloneEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(whatsthis)
    if (!std::strcmp(key, "_ZN6QEvent11setAcceptedEb")) {
      taken[1] = call;
      return true;
    }
    return false;
  }

#if QT_CONFIG(whatsthis)
  //  QWhatsThisClickedEvent *QWhatsThisClickedEvent::clone() const
  QWhatsThisClickedEvent *clone() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQWhatsThisClickedEventCall0 cuteCall = reinterpret_cast<CuteQWhatsThisClickedEventCall0>(taken[0]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QWhatsThisClickedEvent *>(cuteGiven);
    }
    return QWhatsThisClickedEvent::clone();
  }
#endif  // QT_CONFIG(whatsthis)

  //  void QEvent::setAccepted(bool accepted)
  void setAccepted(bool accepted) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQWhatsThisClickedEventCall1 cuteCall = reinterpret_cast<CuteQWhatsThisClickedEventCall1>(taken[1]);
      cuteCall(this, accepted, &cuteHandled);
      if (cuteHandled) return;
    }
    QEvent::setAccepted(accepted);
  }
};

//  QWhatsThisClickedEvent::QWhatsThisClickedEvent(const
//      QWhatsThisClickedEvent &a0)
extern "C" Q_DECL_EXPORT
QWhatsThisClickedEvent *ritual_ZN22QWhatsThisClickedEventC1ERKS_(
    const QWhatsThisClickedEvent *a0) {
  return new CuteQWhatsThisClickedEvent(*a0);
}

//  QWhatsThisClickedEvent &QWhatsThisClickedEvent::operator=(const
//      QWhatsThisClickedEvent &other)
extern "C" Q_DECL_EXPORT
QWhatsThisClickedEvent *ritual_ZN22QWhatsThisClickedEventaSERKS_(
    QWhatsThisClickedEvent *self,
    const QWhatsThisClickedEvent *other) {
  return &(self->operator=(*other));
}

//  QWhatsThisClickedEvent *QWhatsThisClickedEvent::clone() const
extern "C" Q_DECL_EXPORT
QWhatsThisClickedEvent *ritual_ZNK22QWhatsThisClickedEvent5cloneEv(
    const QWhatsThisClickedEvent *self) {
  return self->clone();
}

//  QWhatsThisClickedEvent::~QWhatsThisClickedEvent()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QWhatsThisClickedEventD1Ev(QWhatsThisClickedEvent *self) {
  delete self;
}

//  QWhatsThisClickedEvent::QWhatsThisClickedEvent(const QString &href)
extern "C" Q_DECL_EXPORT
QWhatsThisClickedEvent *ritual_ZN22QWhatsThisClickedEventC1ERK7QString(
    const QString *href) {
  return new CuteQWhatsThisClickedEvent(*href);
}

//  QString QWhatsThisClickedEvent::href() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK22QWhatsThisClickedEvent4hrefEv(
    const QWhatsThisClickedEvent *self) {
  return new QString(self->href());
}

//  a Python function taken by a CuteQWhatsThisClickedEvent, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QWhatsThisClickedEvent(
    QWhatsThisClickedEvent *self,
    const char *key,
    void *call) {
  return static_cast<CuteQWhatsThisClickedEvent *>(self)->take(key, call);
}

//  the QMetaType of QWhatsThisClickedEvent, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWhatsThisClickedEvent() {
  return new QMetaType(QMetaType::fromType<QWhatsThisClickedEvent>());
}

//  QWhatsThisClickedEvent *QWhatsThisClickedEvent::clone() const
extern "C" Q_DECL_EXPORT
QWhatsThisClickedEvent *ritual_own_ZNK22QWhatsThisClickedEvent5cloneEv(
    const QWhatsThisClickedEvent *self) {
  return self->QWhatsThisClickedEvent::clone();
}

#endif  // QT_CONFIG(whatsthis)
