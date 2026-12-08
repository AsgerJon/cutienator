//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qaccessible.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#if QT_CONFIG(accessibility)
#include <QtGui/qaccessible.h>
#include <cstring>
#include <QtCore/qmetatype.h>

//  A QAccessibleEvent that Python can take functions over in. Every QAccessibleEvent
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleEventCall0)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
class CuteQAccessibleEvent : public QAccessibleEvent {
public:
  using QAccessibleEvent::QAccessibleEvent;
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
      int cuteHandled = 0;
      CuteQAccessibleEventCall0 cuteCall = reinterpret_cast<CuteQAccessibleEventCall0>(taken[0]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessibleInterface *>(cuteGiven);
    }
    return QAccessibleEvent::accessibleInterface();
  }
#endif  // QT_CONFIG(accessibility)
};

//  QAccessibleEvent::QAccessibleEvent(QObject *obj, QAccessible::Event typ)
extern "C" Q_DECL_EXPORT
QAccessibleEvent *ritual_ZN16QAccessibleEventC1EP7QObjectN11QAccessible5EventE(
    QObject *obj,
    QAccessible::Event typ) {
  return new CuteQAccessibleEvent(obj, typ);
}

//  QAccessibleEvent::QAccessibleEvent(QAccessibleInterface *iface,
//      QAccessible::Event typ)
extern "C" Q_DECL_EXPORT
QAccessibleEvent *ritual_ZN16QAccessibleEventC1EP20QAccessibleInterfaceN11QAccessible5EventE(
    QAccessibleInterface *iface,
    QAccessible::Event typ) {
  return new CuteQAccessibleEvent(iface, typ);
}

//  QAccessibleEvent::~QAccessibleEvent()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QAccessibleEventD1Ev(QAccessibleEvent *self) {
  delete self;
}

//  QAccessible::Event QAccessibleEvent::type() const
extern "C" Q_DECL_EXPORT
QAccessible::Event ritual_ZNK16QAccessibleEvent4typeEv(
    const QAccessibleEvent *self) {
  return self->type();
}

//  QObject *QAccessibleEvent::object() const
extern "C" Q_DECL_EXPORT
QObject *ritual_ZNK16QAccessibleEvent6objectEv(
    const QAccessibleEvent *self) {
  return self->object();
}

//  QAccessible::Id QAccessibleEvent::uniqueId() const
extern "C" Q_DECL_EXPORT
QAccessible::Id ritual_ZNK16QAccessibleEvent8uniqueIdEv(
    const QAccessibleEvent *self) {
  return self->uniqueId();
}

//  void QAccessibleEvent::setChild(int chld)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QAccessibleEvent8setChildEi(
    QAccessibleEvent *self,
    int chld) {
  self->setChild(chld);
}

//  int QAccessibleEvent::child() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QAccessibleEvent5childEv(const QAccessibleEvent *self) {
  return self->child();
}

//  QAccessibleInterface *QAccessibleEvent::accessibleInterface() const
extern "C" Q_DECL_EXPORT
QAccessibleInterface *ritual_ZNK16QAccessibleEvent19accessibleInterfaceEv(
    const QAccessibleEvent *self) {
  return self->accessibleInterface();
}

//  reads the data member QAccessible::Event QAccessibleEvent::m_type
extern "C" Q_DECL_EXPORT
QAccessible::Event ritual_get_16QAccessibleEvent6m_type(
    QAccessibleEvent *self) {
  return self->m_type;
}

//  writes the data member QAccessible::Event QAccessibleEvent::m_type
extern "C" Q_DECL_EXPORT
void ritual_set_16QAccessibleEvent6m_type(
    QAccessibleEvent *self,
    QAccessible::Event value) {
  self->m_type = value;
}

//  reads the data member QObject * QAccessibleEvent::m_object
extern "C" Q_DECL_EXPORT
QObject *ritual_get_16QAccessibleEvent8m_object(QAccessibleEvent *self) {
  return self->m_object;
}

//  writes the data member QObject * QAccessibleEvent::m_object
extern "C" Q_DECL_EXPORT
void ritual_set_16QAccessibleEvent8m_object(
    QAccessibleEvent *self,
    QObject *value) {
  self->m_object = value;
}

//  a Python function taken by a CuteQAccessibleEvent, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAccessibleEvent(
    QAccessibleEvent *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAccessibleEvent *>(self)->take(key, call);
}

//  the QMetaType of QAccessibleEvent, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAccessibleEvent() {
  return new QMetaType(QMetaType::fromType<QAccessibleEvent>());
}

//  QAccessibleInterface *QAccessibleEvent::accessibleInterface() const
extern "C" Q_DECL_EXPORT
QAccessibleInterface *ritual_own_ZNK16QAccessibleEvent19accessibleInterfaceEv(
    const QAccessibleEvent *self) {
  return self->QAccessibleEvent::accessibleInterface();
}

#endif  // QT_CONFIG(accessibility)
