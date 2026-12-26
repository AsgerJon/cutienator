//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qgesture.h, Qt 6.12.0. Changes made here are lost.
//  Edited by hand on 2026-12-26 (the ledger's P343): the types a QDebug asks.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtCore/qdebug.h>
#include <QtCore/qmetatype.h>
#if !defined(QT_NO_GESTURES)
#include <QtWidgets/qgesture.h>
#include <QtCore/qpoint.h>
#include <QtCore/qlist.h>
#include <cstring>
#include <QtCore/qmetatype.h>

//  A QGestureEvent that Python can take functions over in. Every QGestureEvent
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQGestureEventCall0)(const void *, bool, int *);
typedef void * (*CuteQGestureEventCall1)(const void *, int *);
class CuteQGestureEvent : public QGestureEvent {
public:
  using QGestureEvent::QGestureEvent;
  CuteQGestureEvent(const QGestureEvent & other) : QGestureEvent(other) {}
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
      CuteQGestureEventCall0 cuteCall = reinterpret_cast<CuteQGestureEventCall0>(taken[0]);
      cuteCall(this, accepted, &cuteHandled);
      if (cuteHandled) return;
    }
    QEvent::setAccepted(accepted);
  }

  //  QEvent *QEvent::clone() const
  QEvent *clone() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQGestureEventCall1 cuteCall = reinterpret_cast<CuteQGestureEventCall1>(taken[1]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QEvent *>(cuteGiven);
    }
    return QEvent::clone();
  }
};

//  QGestureEvent::QGestureEvent(const QList<QGesture *> &gestures)
extern "C" Q_DECL_EXPORT
QGestureEvent *ritual_ZN13QGestureEventC1ERK5QListIP8QGestureE(
    const QList<QGesture *> *gestures) {
  return new CuteQGestureEvent(*gestures);
}

//  QGestureEvent::~QGestureEvent()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGestureEventD1Ev(QGestureEvent *self) {
  delete self;
}

//  QList<QGesture *> QGestureEvent::gestures() const
extern "C" Q_DECL_EXPORT
QList<QGesture *> *ritual_ZNK13QGestureEvent8gesturesEv(
    const QGestureEvent *self) {
  return new QList<QGesture *>(self->gestures());
}

//  QGesture *QGestureEvent::gesture(Qt::GestureType type) const
extern "C" Q_DECL_EXPORT
QGesture *ritual_ZNK13QGestureEvent7gestureEN2Qt11GestureTypeE(
    const QGestureEvent *self,
    Qt::GestureType type) {
  return self->gesture(type);
}

//  QList<QGesture *> QGestureEvent::activeGestures() const
extern "C" Q_DECL_EXPORT
QList<QGesture *> *ritual_ZNK13QGestureEvent14activeGesturesEv(
    const QGestureEvent *self) {
  return new QList<QGesture *>(self->activeGestures());
}

//  QList<QGesture *> QGestureEvent::canceledGestures() const
extern "C" Q_DECL_EXPORT
QList<QGesture *> *ritual_ZNK13QGestureEvent16canceledGesturesEv(
    const QGestureEvent *self) {
  return new QList<QGesture *>(self->canceledGestures());
}

//  void QGestureEvent::setAccepted(QGesture *a0, bool a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGestureEvent11setAcceptedEP8QGestureb(
    QGestureEvent *self,
    QGesture *a0,
    bool a1) {
  self->setAccepted(a0, a1);
}

//  void QGestureEvent::accept(QGesture *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGestureEvent6acceptEP8QGesture(
    QGestureEvent *self,
    QGesture *a0) {
  self->accept(a0);
}

//  void QGestureEvent::ignore(QGesture *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGestureEvent6ignoreEP8QGesture(
    QGestureEvent *self,
    QGesture *a0) {
  self->ignore(a0);
}

//  bool QGestureEvent::isAccepted(QGesture *a0) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QGestureEvent10isAcceptedEP8QGesture(
    const QGestureEvent *self,
    QGesture *a0) {
  return self->isAccepted(a0);
}

//  void QGestureEvent::setAccepted(Qt::GestureType a0, bool a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGestureEvent11setAcceptedEN2Qt11GestureTypeEb(
    QGestureEvent *self,
    Qt::GestureType a0,
    bool a1) {
  self->setAccepted(a0, a1);
}

//  void QGestureEvent::accept(Qt::GestureType a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGestureEvent6acceptEN2Qt11GestureTypeE(
    QGestureEvent *self,
    Qt::GestureType a0) {
  self->accept(a0);
}

//  void QGestureEvent::ignore(Qt::GestureType a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGestureEvent6ignoreEN2Qt11GestureTypeE(
    QGestureEvent *self,
    Qt::GestureType a0) {
  self->ignore(a0);
}

//  bool QGestureEvent::isAccepted(Qt::GestureType a0) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QGestureEvent10isAcceptedEN2Qt11GestureTypeE(
    const QGestureEvent *self,
    Qt::GestureType a0) {
  return self->isAccepted(a0);
}

//  void QGestureEvent::setWidget(QWidget *widget)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QGestureEvent9setWidgetEP7QWidget(
    QGestureEvent *self,
    QWidget *widget) {
  self->setWidget(widget);
}

//  QWidget *QGestureEvent::widget() const
extern "C" Q_DECL_EXPORT
QWidget *ritual_ZNK13QGestureEvent6widgetEv(const QGestureEvent *self) {
  return self->widget();
}

#if QT_CONFIG(graphicsview)
//  QPointF QGestureEvent::mapToGraphicsScene(const QPointF &gesturePoint)
//      const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK13QGestureEvent18mapToGraphicsSceneERK7QPointF(
    const QGestureEvent *self,
    const QPointF *gesturePoint) {
  return new QPointF(self->mapToGraphicsScene(*gesturePoint));
}
#endif  // QT_CONFIG(graphicsview)

//  QGestureEvent::QGestureEvent(const QGestureEvent &other)
extern "C" Q_DECL_EXPORT
QGestureEvent *ritual_ZN13QGestureEventC1ERKS_(const QGestureEvent *other) {
  return new CuteQGestureEvent(*other);
}

//  a Python function taken by a CuteQGestureEvent, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QGestureEvent(
    QGestureEvent *self,
    const char *key,
    void *call) {
  return static_cast<CuteQGestureEvent *>(self)->take(key, call);
}

//  the QMetaType of QGestureEvent, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGestureEvent() {
  return new QMetaType(QMetaType::fromType<QGestureEvent>());
}

//  An address of a QGestureEvent and its QMetaType, with the operator Qt
//      writes one into a QDebug by: QMetaType knows none for an address
//      itself. By hand on 2026-12-26 (the ledger's P343).
struct CuteSaidQGestureEvent {
  QGestureEvent *one;
};

QDebug operator<<(QDebug debug, const CuteSaidQGestureEvent &said) {
  return debug << said.one;
}

extern "C" Q_DECL_EXPORT
QMetaType *ritual_address_type_QGestureEvent() {
  return new QMetaType(QMetaType::fromType<CuteSaidQGestureEvent>());
}

#endif  // !defined(QT_NO_GESTURES)
