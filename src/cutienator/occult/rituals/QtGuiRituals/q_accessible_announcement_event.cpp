//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qaccessible.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#if QT_CONFIG(accessibility)
#include <QtGui/qaccessible.h>
#include <QtCore/qstring.h>
#include <cstring>

//  A QAccessibleAnnouncementEvent that Python can take functions over in. Every QAccessibleAnnouncementEvent
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleAnnouncementEventCall0)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
class CuteQAccessibleAnnouncementEvent : public QAccessibleAnnouncementEvent {
public:
  using QAccessibleAnnouncementEvent::QAccessibleAnnouncementEvent;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK16QAccessibleEvent19accessibleInterfaceEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
    return false;
  }

#if QT_CONFIG(accessibility)
  //  QAccessibleInterface *QAccessibleEvent::accessibleInterface() const
  QAccessibleInterface *accessibleInterface() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQAccessibleAnnouncementEventCall0 call = reinterpret_cast<CuteQAccessibleAnnouncementEventCall0>(taken[0]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QAccessibleInterface *>(given);
    }
    return QAccessibleEvent::accessibleInterface();
  }
#endif  // QT_CONFIG(accessibility)
};

//  QAccessibleAnnouncementEvent::QAccessibleAnnouncementEvent(QObject
//      *object, const QString &message)
extern "C" Q_DECL_EXPORT
QAccessibleAnnouncementEvent *ritual_ZN28QAccessibleAnnouncementEventC1EP7QObjectRK7QString(
    QObject *object,
    const QString *message) {
  return new CuteQAccessibleAnnouncementEvent(object, *message);
}

//  QAccessibleAnnouncementEvent::QAccessibleAnnouncementEvent(QAccessibleInt
//      erface *iface, const QString &message)
extern "C" Q_DECL_EXPORT
QAccessibleAnnouncementEvent *ritual_ZN28QAccessibleAnnouncementEventC1EP20QAccessibleInterfaceRK7QString(
    QAccessibleInterface *iface,
    const QString *message) {
  return new CuteQAccessibleAnnouncementEvent(iface, *message);
}

//  QAccessibleAnnouncementEvent::~QAccessibleAnnouncementEvent()
extern "C" Q_DECL_EXPORT
void ritual_ZN28QAccessibleAnnouncementEventD1Ev(
    QAccessibleAnnouncementEvent *self) {
  delete self;
}

//  QString QAccessibleAnnouncementEvent::message() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK28QAccessibleAnnouncementEvent7messageEv(
    const QAccessibleAnnouncementEvent *self) {
  return new QString(self->message());
}

//  QAccessible::AnnouncementPoliteness
//      QAccessibleAnnouncementEvent::politeness() const
extern "C" Q_DECL_EXPORT
QAccessible::AnnouncementPoliteness ritual_ZNK28QAccessibleAnnouncementEvent10politenessEv(
    const QAccessibleAnnouncementEvent *self) {
  return self->politeness();
}

//  void QAccessibleAnnouncementEvent::setPoliteness(QAccessible::Announcemen
//      tPoliteness politeness)
extern "C" Q_DECL_EXPORT
void ritual_ZN28QAccessibleAnnouncementEvent13setPolitenessEN11QAccessible22AnnouncementPolitenessE(
    QAccessibleAnnouncementEvent *self,
    QAccessible::AnnouncementPoliteness politeness) {
  self->setPoliteness(politeness);
}

//  a Python function taken by a CuteQAccessibleAnnouncementEvent, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAccessibleAnnouncementEvent(
    QAccessibleAnnouncementEvent *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAccessibleAnnouncementEvent *>(self)->take(key, call);
}

#endif  // QT_CONFIG(accessibility)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(accessibility)

//  reads the data member QString QAccessibleAnnouncementEvent::m_message
extern "C" Q_DECL_EXPORT
QString *ritual_get_28QAccessibleAnnouncementEvent9m_message(
    QAccessibleAnnouncementEvent *self) {
  return new QString(self->m_message);
}

//  writes the data member QString QAccessibleAnnouncementEvent::m_message
extern "C" Q_DECL_EXPORT
void ritual_set_28QAccessibleAnnouncementEvent9m_message(
    QAccessibleAnnouncementEvent *self,
    const QString *value) {
  self->m_message = *value;
}

//  reads the data member QAccessible::AnnouncementPoliteness
//      QAccessibleAnnouncementEvent::m_politeness
extern "C" Q_DECL_EXPORT
QAccessible::AnnouncementPoliteness ritual_get_28QAccessibleAnnouncementEvent12m_politeness(
    QAccessibleAnnouncementEvent *self) {
  return self->m_politeness;
}

//  writes the data member QAccessible::AnnouncementPoliteness
//      QAccessibleAnnouncementEvent::m_politeness
extern "C" Q_DECL_EXPORT
void ritual_set_28QAccessibleAnnouncementEvent12m_politeness(
    QAccessibleAnnouncementEvent *self,
    QAccessible::AnnouncementPoliteness value) {
  self->m_politeness = value;
}

#endif  // QT_CONFIG(accessibility)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(accessibility)

//  the QMetaType of QAccessibleAnnouncementEvent, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAccessibleAnnouncementEvent() {
  return new QMetaType(QMetaType::fromType<QAccessibleAnnouncementEvent>());
}

#endif  // QT_CONFIG(accessibility)
