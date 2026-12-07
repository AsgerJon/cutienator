//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qevent.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#if QT_CONFIG(draganddrop)
#include <QtGui/qevent.h>
#include <QtCore/qpoint.h>
#include <cstring>

//  A QDropEvent that Python can take functions over in. Every QDropEvent
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(draganddrop)
typedef void * (*CuteQDropEventCall0)(const void *, int *);
#endif  // QT_CONFIG(draganddrop)
typedef void (*CuteQDropEventCall1)(const void *, bool, int *);
class CuteQDropEvent : public QDropEvent {
public:
  using QDropEvent::QDropEvent;
  CuteQDropEvent(const QDropEvent & other) : QDropEvent(other) {}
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
  //  QDropEvent *QDropEvent::clone() const
  QDropEvent *clone() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQDropEventCall0 call = reinterpret_cast<CuteQDropEventCall0>(taken[0]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QDropEvent *>(given);
    }
    return QDropEvent::clone();
  }
#endif  // QT_CONFIG(draganddrop)

  //  void QEvent::setAccepted(bool accepted)
  void setAccepted(bool accepted) override {
    if (taken[1]) {
      int handled = 0;
      CuteQDropEventCall1 call = reinterpret_cast<CuteQDropEventCall1>(taken[1]);
      call(this, accepted, &handled);
      if (handled) return;
    }
    QEvent::setAccepted(accepted);
  }
};

//  QDropEvent::QDropEvent(const QDropEvent &a0)
extern "C" Q_DECL_EXPORT
QDropEvent *ritual_ZN10QDropEventC1ERKS_(const QDropEvent *a0) {
  return new CuteQDropEvent(*a0);
}

//  QDropEvent &QDropEvent::operator=(const QDropEvent &other)
extern "C" Q_DECL_EXPORT
QDropEvent *ritual_ZN10QDropEventaSERKS_(
    QDropEvent *self,
    const QDropEvent *other) {
  return &(self->operator=(*other));
}

//  QDropEvent *QDropEvent::clone() const
extern "C" Q_DECL_EXPORT
QDropEvent *ritual_ZNK10QDropEvent5cloneEv(const QDropEvent *self) {
  return self->clone();
}

//  QDropEvent::~QDropEvent()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QDropEventD1Ev(QDropEvent *self) {
  delete self;
}

//  QDropEvent::QDropEvent(const QPointF &pos, Qt::DropActions actions, const
//      QMimeData *data, Qt::MouseButtons buttons, Qt::KeyboardModifiers
//      modifiers, Type type)
extern "C" Q_DECL_EXPORT
QDropEvent *ritual_ZN10QDropEventC1ERK7QPointF6QFlagsIN2Qt10DropActionEEPK9QMimeDataS3_INS4_11MouseButtonEES3_INS4_16KeyboardModifierEEN6QEvent4TypeE(
    const QPointF *pos,
    int actions,
    const QMimeData *data,
    int buttons,
    int modifiers,
    QEvent::Type type) {
  return new CuteQDropEvent(
      *pos,
      QFlags<Qt::DropAction>::fromInt(actions),
      data,
      QFlags<Qt::MouseButton>::fromInt(buttons),
      QFlags<Qt::KeyboardModifier>::fromInt(modifiers),
      type);
}

#if QT_DEPRECATED_SINCE(6, 0)
//  QPoint QDropEvent::pos() const
extern "C" Q_DECL_EXPORT
QPoint *ritual_ZNK10QDropEvent3posEv(const QDropEvent *self) {
  return new QPoint(self->pos());
}
#endif  // QT_DEPRECATED_SINCE(6, 0)

#if QT_DEPRECATED_SINCE(6, 0)
//  QPointF QDropEvent::posF() const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK10QDropEvent4posFEv(const QDropEvent *self) {
  return new QPointF(self->posF());
}
#endif  // QT_DEPRECATED_SINCE(6, 0)

#if QT_DEPRECATED_SINCE(6, 0)
//  Qt::MouseButtons QDropEvent::mouseButtons() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10QDropEvent12mouseButtonsEv(const QDropEvent *self) {
  return static_cast<int>(self->mouseButtons().toInt());
}
#endif  // QT_DEPRECATED_SINCE(6, 0)

#if QT_DEPRECATED_SINCE(6, 0)
//  Qt::KeyboardModifiers QDropEvent::keyboardModifiers() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10QDropEvent17keyboardModifiersEv(const QDropEvent *self) {
  return static_cast<int>(self->keyboardModifiers().toInt());
}
#endif  // QT_DEPRECATED_SINCE(6, 0)

//  QPointF QDropEvent::position() const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK10QDropEvent8positionEv(const QDropEvent *self) {
  return new QPointF(self->position());
}

//  Qt::MouseButtons QDropEvent::buttons() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10QDropEvent7buttonsEv(const QDropEvent *self) {
  return static_cast<int>(self->buttons().toInt());
}

//  Qt::KeyboardModifiers QDropEvent::modifiers() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10QDropEvent9modifiersEv(const QDropEvent *self) {
  return static_cast<int>(self->modifiers().toInt());
}

//  Qt::DropActions QDropEvent::possibleActions() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10QDropEvent15possibleActionsEv(const QDropEvent *self) {
  return static_cast<int>(self->possibleActions().toInt());
}

//  Qt::DropAction QDropEvent::proposedAction() const
extern "C" Q_DECL_EXPORT
Qt::DropAction ritual_ZNK10QDropEvent14proposedActionEv(
    const QDropEvent *self) {
  return self->proposedAction();
}

//  void QDropEvent::acceptProposedAction()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QDropEvent20acceptProposedActionEv(QDropEvent *self) {
  self->acceptProposedAction();
}

//  Qt::DropAction QDropEvent::dropAction() const
extern "C" Q_DECL_EXPORT
Qt::DropAction ritual_ZNK10QDropEvent10dropActionEv(const QDropEvent *self) {
  return self->dropAction();
}

//  void QDropEvent::setDropAction(Qt::DropAction action)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QDropEvent13setDropActionEN2Qt10DropActionE(
    QDropEvent *self,
    Qt::DropAction action) {
  self->setDropAction(action);
}

//  QObject *QDropEvent::source() const
extern "C" Q_DECL_EXPORT
QObject *ritual_ZNK10QDropEvent6sourceEv(const QDropEvent *self) {
  return self->source();
}

//  const QMimeData *QDropEvent::mimeData() const
extern "C" Q_DECL_EXPORT
const QMimeData *ritual_ZNK10QDropEvent8mimeDataEv(const QDropEvent *self) {
  return self->mimeData();
}

//  a Python function taken by a CuteQDropEvent, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QDropEvent(QDropEvent *self, const char *key, void *call) {
  return static_cast<CuteQDropEvent *>(self)->take(key, call);
}

//  QDropEvent *QDropEvent::clone() const
extern "C" Q_DECL_EXPORT
QDropEvent *ritual_own_ZNK10QDropEvent5cloneEv(const QDropEvent *self) {
  return self->QDropEvent::clone();
}

#endif  // QT_CONFIG(draganddrop)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(draganddrop)

//  reads the data member QPointF QDropEvent::m_pos
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_10QDropEvent5m_pos(QDropEvent *self) {
  return &self->m_pos;
}

//  writes the data member QPointF QDropEvent::m_pos
extern "C" Q_DECL_EXPORT
void ritual_set_10QDropEvent5m_pos(QDropEvent *self, const QPointF *value) {
  self->m_pos = *value;
}

//  reads the data member Qt::MouseButtons QDropEvent::m_mouseState
extern "C" Q_DECL_EXPORT
int ritual_get_10QDropEvent12m_mouseState(QDropEvent *self) {
  return static_cast<int>(self->m_mouseState.toInt());
}

//  writes the data member Qt::MouseButtons QDropEvent::m_mouseState
extern "C" Q_DECL_EXPORT
void ritual_set_10QDropEvent12m_mouseState(QDropEvent *self, int value) {
  self->m_mouseState = QFlags<Qt::MouseButton>::fromInt(value);
}

//  reads the data member Qt::KeyboardModifiers QDropEvent::m_modState
extern "C" Q_DECL_EXPORT
int ritual_get_10QDropEvent10m_modState(QDropEvent *self) {
  return static_cast<int>(self->m_modState.toInt());
}

//  writes the data member Qt::KeyboardModifiers QDropEvent::m_modState
extern "C" Q_DECL_EXPORT
void ritual_set_10QDropEvent10m_modState(QDropEvent *self, int value) {
  self->m_modState = QFlags<Qt::KeyboardModifier>::fromInt(value);
}

//  reads the data member Qt::DropActions QDropEvent::m_actions
extern "C" Q_DECL_EXPORT
int ritual_get_10QDropEvent9m_actions(QDropEvent *self) {
  return static_cast<int>(self->m_actions.toInt());
}

//  writes the data member Qt::DropActions QDropEvent::m_actions
extern "C" Q_DECL_EXPORT
void ritual_set_10QDropEvent9m_actions(QDropEvent *self, int value) {
  self->m_actions = QFlags<Qt::DropAction>::fromInt(value);
}

//  reads the data member Qt::DropAction QDropEvent::m_dropAction
extern "C" Q_DECL_EXPORT
Qt::DropAction ritual_get_10QDropEvent12m_dropAction(QDropEvent *self) {
  return self->m_dropAction;
}

//  writes the data member Qt::DropAction QDropEvent::m_dropAction
extern "C" Q_DECL_EXPORT
void ritual_set_10QDropEvent12m_dropAction(
    QDropEvent *self,
    Qt::DropAction value) {
  self->m_dropAction = value;
}

//  reads the data member Qt::DropAction QDropEvent::m_defaultAction
extern "C" Q_DECL_EXPORT
Qt::DropAction ritual_get_10QDropEvent15m_defaultAction(QDropEvent *self) {
  return self->m_defaultAction;
}

//  writes the data member Qt::DropAction QDropEvent::m_defaultAction
extern "C" Q_DECL_EXPORT
void ritual_set_10QDropEvent15m_defaultAction(
    QDropEvent *self,
    Qt::DropAction value) {
  self->m_defaultAction = value;
}

//  reads the data member const QMimeData * QDropEvent::m_data
extern "C" Q_DECL_EXPORT
const QMimeData *ritual_get_10QDropEvent6m_data(QDropEvent *self) {
  return self->m_data;
}

//  writes the data member const QMimeData * QDropEvent::m_data
extern "C" Q_DECL_EXPORT
void ritual_set_10QDropEvent6m_data(
    QDropEvent *self,
    const QMimeData *value) {
  self->m_data = value;
}

#endif  // QT_CONFIG(draganddrop)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(draganddrop)

//  the QMetaType of QDropEvent, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDropEvent() {
  return new QMetaType(QMetaType::fromType<QDropEvent>());
}

#endif  // QT_CONFIG(draganddrop)
