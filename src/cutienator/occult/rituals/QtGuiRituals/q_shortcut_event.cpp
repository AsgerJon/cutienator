//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qevent.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#include <QtGui/qtguiglobal.h>
#if QT_CONFIG(shortcut)
#include <QtGui/qevent.h>
#if QT_CONFIG(shortcut)
#include <QtGui/qkeysequence.h>
#endif
#include <cstring>

//  A QShortcutEvent that Python can take functions over in. Every QShortcutEvent
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(shortcut)
typedef void * (*CuteQShortcutEventCall0)(const void *, int *);
#endif  // QT_CONFIG(shortcut)
typedef void (*CuteQShortcutEventCall1)(const void *, bool, int *);
class CuteQShortcutEvent : public QShortcutEvent {
public:
  using QShortcutEvent::QShortcutEvent;
  CuteQShortcutEvent(const QShortcutEvent & other) : QShortcutEvent(other) {}
  void *taken[2] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(shortcut)
    if (!std::strcmp(key, "_ZNK6QEvent5cloneEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(shortcut)
    if (!std::strcmp(key, "_ZN6QEvent11setAcceptedEb")) {
      taken[1] = call;
      return true;
    }
    return false;
  }

#if QT_CONFIG(shortcut)
  //  QShortcutEvent *QShortcutEvent::clone() const
  QShortcutEvent *clone() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQShortcutEventCall0 call = reinterpret_cast<CuteQShortcutEventCall0>(taken[0]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QShortcutEvent *>(given);
    }
    return QShortcutEvent::clone();
  }
#endif  // QT_CONFIG(shortcut)

  //  void QEvent::setAccepted(bool accepted)
  void setAccepted(bool accepted) override {
    if (taken[1]) {
      int handled = 0;
      CuteQShortcutEventCall1 call = reinterpret_cast<CuteQShortcutEventCall1>(taken[1]);
      call(this, accepted, &handled);
      if (handled) return;
    }
    QEvent::setAccepted(accepted);
  }
};

//  QShortcutEvent::QShortcutEvent(const QShortcutEvent &a0)
extern "C" Q_DECL_EXPORT
QShortcutEvent *ritual_ZN14QShortcutEventC1ERKS_(const QShortcutEvent *a0) {
  return new CuteQShortcutEvent(*a0);
}

//  QShortcutEvent &QShortcutEvent::operator=(const QShortcutEvent &other)
extern "C" Q_DECL_EXPORT
QShortcutEvent *ritual_ZN14QShortcutEventaSERKS_(
    QShortcutEvent *self,
    const QShortcutEvent *other) {
  return &(self->operator=(*other));
}

//  QShortcutEvent *QShortcutEvent::clone() const
extern "C" Q_DECL_EXPORT
QShortcutEvent *ritual_ZNK14QShortcutEvent5cloneEv(
    const QShortcutEvent *self) {
  return self->clone();
}

//  QShortcutEvent::~QShortcutEvent()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QShortcutEventD1Ev(QShortcutEvent *self) {
  delete self;
}

//  QShortcutEvent::QShortcutEvent(const QKeySequence &key, int id, bool
//      ambiguous)
extern "C" Q_DECL_EXPORT
QShortcutEvent *ritual_ZN14QShortcutEventC1ERK12QKeySequenceib(
    const QKeySequence *key,
    int id,
    bool ambiguous) {
  return new CuteQShortcutEvent(*key, id, ambiguous);
}

//  QShortcutEvent::QShortcutEvent(const QKeySequence &key, const QShortcut
//      *shortcut, bool ambiguous)
extern "C" Q_DECL_EXPORT
QShortcutEvent *ritual_ZN14QShortcutEventC1ERK12QKeySequencePK9QShortcutb(
    const QKeySequence *key,
    const QShortcut *shortcut,
    bool ambiguous) {
  return new CuteQShortcutEvent(*key, shortcut, ambiguous);
}

//  const QKeySequence &QShortcutEvent::key() const
extern "C" Q_DECL_EXPORT
QKeySequence *ritual_ZNK14QShortcutEvent3keyEv(const QShortcutEvent *self) {
  return new QKeySequence(self->key());
}

//  int QShortcutEvent::shortcutId() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK14QShortcutEvent10shortcutIdEv(const QShortcutEvent *self) {
  return self->shortcutId();
}

//  bool QShortcutEvent::isAmbiguous() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14QShortcutEvent11isAmbiguousEv(const QShortcutEvent *self) {
  return self->isAmbiguous();
}

//  a Python function taken by a CuteQShortcutEvent, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QShortcutEvent(
    QShortcutEvent *self,
    const char *key,
    void *call) {
  return static_cast<CuteQShortcutEvent *>(self)->take(key, call);
}

//  QShortcutEvent *QShortcutEvent::clone() const
extern "C" Q_DECL_EXPORT
QShortcutEvent *ritual_own_ZNK14QShortcutEvent5cloneEv(
    const QShortcutEvent *self) {
  return self->QShortcutEvent::clone();
}

#endif  // QT_CONFIG(shortcut)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(shortcut)

//  reads the data member QKeySequence QShortcutEvent::m_sequence
extern "C" Q_DECL_EXPORT
QKeySequence *ritual_get_14QShortcutEvent10m_sequence(QShortcutEvent *self) {
  return &self->m_sequence;
}

//  writes the data member QKeySequence QShortcutEvent::m_sequence
extern "C" Q_DECL_EXPORT
void ritual_set_14QShortcutEvent10m_sequence(
    QShortcutEvent *self,
    const QKeySequence *value) {
  self->m_sequence = *value;
}

//  reads the data member int QShortcutEvent::m_shortcutId
extern "C" Q_DECL_EXPORT
int ritual_get_14QShortcutEvent12m_shortcutId(QShortcutEvent *self) {
  return self->m_shortcutId;
}

//  writes the data member int QShortcutEvent::m_shortcutId
extern "C" Q_DECL_EXPORT
void ritual_set_14QShortcutEvent12m_shortcutId(
    QShortcutEvent *self,
    int value) {
  self->m_shortcutId = value;
}

//  reads the data member bool QShortcutEvent::m_ambiguous
extern "C" Q_DECL_EXPORT
bool ritual_get_14QShortcutEvent11m_ambiguous(QShortcutEvent *self) {
  return self->m_ambiguous;
}

//  writes the data member bool QShortcutEvent::m_ambiguous
extern "C" Q_DECL_EXPORT
void ritual_set_14QShortcutEvent11m_ambiguous(
    QShortcutEvent *self,
    bool value) {
  self->m_ambiguous = value;
}

#endif  // QT_CONFIG(shortcut)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(shortcut)

//  the QMetaType of QShortcutEvent, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QShortcutEvent() {
  return new QMetaType(QMetaType::fromType<QShortcutEvent>());
}

#endif  // QT_CONFIG(shortcut)
