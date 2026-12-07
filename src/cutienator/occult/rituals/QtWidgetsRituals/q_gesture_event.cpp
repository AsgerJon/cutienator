//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qgesture.h, Qt 6.12.0. Changes made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#if !defined(QT_NO_GESTURES)
#include <QtWidgets/qgesture.h>
#include <QtCore/qpoint.h>
#include <QtCore/qlist.h>
#include <cstring>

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
      int handled = 0;
      CuteQGestureEventCall0 call = reinterpret_cast<CuteQGestureEventCall0>(taken[0]);
      call(this, accepted, &handled);
      if (handled) return;
    }
    QEvent::setAccepted(accepted);
  }

  //  QEvent *QEvent::clone() const
  QEvent *clone() const override {
    if (taken[1]) {
      int handled = 0;
      CuteQGestureEventCall1 call = reinterpret_cast<CuteQGestureEventCall1>(taken[1]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QEvent *>(given);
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

//  a Python function taken by a CuteQGestureEvent, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QGestureEvent(
    QGestureEvent *self,
    const char *key,
    void *call) {
  return static_cast<CuteQGestureEvent *>(self)->take(key, call);
}

#endif  // !defined(QT_NO_GESTURES)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_GESTURES)

//  QGestureEvent::QGestureEvent(const QGestureEvent &other)
extern "C" Q_DECL_EXPORT
QGestureEvent *ritual_ZN13QGestureEventC1ERKS_(const QGestureEvent *other) {
  return new CuteQGestureEvent(*other);
}

//  reads the data member QList<QGesture *> QGestureEvent::m_gestures
extern "C" Q_DECL_EXPORT
QList<QGesture *> *ritual_get_13QGestureEvent10m_gestures(
    QGestureEvent *self) {
  return &self->m_gestures;
}

//  writes the data member QList<QGesture *> QGestureEvent::m_gestures
extern "C" Q_DECL_EXPORT
void ritual_set_13QGestureEvent10m_gestures(
    QGestureEvent *self,
    const QList<QGesture *> *value) {
  self->m_gestures = *value;
}

//  reads the data member QWidget * QGestureEvent::m_widget
extern "C" Q_DECL_EXPORT
QWidget *ritual_get_13QGestureEvent8m_widget(QGestureEvent *self) {
  return self->m_widget;
}

//  writes the data member QWidget * QGestureEvent::m_widget
extern "C" Q_DECL_EXPORT
void ritual_set_13QGestureEvent8m_widget(
    QGestureEvent *self,
    QWidget *value) {
  self->m_widget = value;
}

#endif  // !defined(QT_NO_GESTURES)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_GESTURES)

//  the QMetaType of QGestureEvent, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGestureEvent() {
  return new QMetaType(QMetaType::fromType<QGestureEvent>());
}

#endif  // !defined(QT_NO_GESTURES)
