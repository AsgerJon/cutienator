//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qdbusmenutypes_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if 1 && defined(Q_OS_UNIX) && (QT_CONFIG(xcb) || !defined(Q_OS_MACOS)) && (QT_CONFIG(xcb) || !(defined(Q_OS_IOS) || defined(Q_OS_TVOS) || defined(Q_OS_VISIONOS)))
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qdbusmenutypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qlist.h>

//  QDBusMenuEvent::~QDBusMenuEvent()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QDBusMenuEventD1Ev(QDBusMenuEvent *self) {
  delete self;
}

//  QList<QDBusMenuEvent>::QList()
extern "C" Q_DECL_EXPORT
QList<QDBusMenuEvent> *ritual_list_make_QDBusMenuEvent() {
  return new QList<QDBusMenuEvent>();
}

//  void QList<QDBusMenuEvent>::append(const QDBusMenuEvent &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QDBusMenuEvent(
    QList<QDBusMenuEvent> *self,
    const QDBusMenuEvent *element) {
  self->append(*element);
}

//  qsizetype QList<QDBusMenuEvent>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QDBusMenuEvent(
    const QList<QDBusMenuEvent> *self) {
  return self->size();
}

//  const QDBusMenuEvent &QList<QDBusMenuEvent>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QDBusMenuEvent *ritual_list_at_QDBusMenuEvent(
    const QList<QDBusMenuEvent> *self,
    long long index) {
  return new QDBusMenuEvent(self->at(index));
}

//  QList<QDBusMenuEvent>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QDBusMenuEvent(QList<QDBusMenuEvent> *self) {
  delete self;
}

#endif  // 1 && defined(Q_OS_UNIX) && (QT_CONFIG(xcb) || !defined(Q_OS_MACOS)) && (QT_CONFIG(xcb) || !(defined(Q_OS_IOS) || defined(Q_OS_TVOS) || defined(Q_OS_VISIONOS)))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if 1 && defined(Q_OS_UNIX) && (QT_CONFIG(xcb) || !defined(Q_OS_MACOS)) && (QT_CONFIG(xcb) || !(defined(Q_OS_IOS) || defined(Q_OS_TVOS) || defined(Q_OS_VISIONOS)))
#include <QtCore/qstring.h>
#include <QtDBus/qdbusextratypes.h>

//  QDBusMenuEvent::QDBusMenuEvent()
extern "C" Q_DECL_EXPORT
QDBusMenuEvent *ritual_ZN14QDBusMenuEventC1Ev() {
  return new QDBusMenuEvent();
}

//  QDBusMenuEvent::QDBusMenuEvent(const QDBusMenuEvent &other)
extern "C" Q_DECL_EXPORT
QDBusMenuEvent *ritual_ZN14QDBusMenuEventC1ERKS_(
    const QDBusMenuEvent *other) {
  return new QDBusMenuEvent(*other);
}

//  reads the data member int QDBusMenuEvent::m_id
extern "C" Q_DECL_EXPORT
int ritual_get_14QDBusMenuEvent4m_id(QDBusMenuEvent *self) {
  return self->m_id;
}

//  writes the data member int QDBusMenuEvent::m_id
extern "C" Q_DECL_EXPORT
void ritual_set_14QDBusMenuEvent4m_id(QDBusMenuEvent *self, int value) {
  self->m_id = value;
}

//  reads the data member QString QDBusMenuEvent::m_eventId
extern "C" Q_DECL_EXPORT
QString *ritual_get_14QDBusMenuEvent9m_eventId(QDBusMenuEvent *self) {
  return new QString(self->m_eventId);
}

//  writes the data member QString QDBusMenuEvent::m_eventId
extern "C" Q_DECL_EXPORT
void ritual_set_14QDBusMenuEvent9m_eventId(
    QDBusMenuEvent *self,
    const QString *value) {
  self->m_eventId = *value;
}

//  reads the data member QDBusVariant QDBusMenuEvent::m_data
extern "C" Q_DECL_EXPORT
QDBusVariant *ritual_get_14QDBusMenuEvent6m_data(QDBusMenuEvent *self) {
  return &self->m_data;
}

//  writes the data member QDBusVariant QDBusMenuEvent::m_data
extern "C" Q_DECL_EXPORT
void ritual_set_14QDBusMenuEvent6m_data(
    QDBusMenuEvent *self,
    const QDBusVariant *value) {
  self->m_data = *value;
}

//  reads the data member uint QDBusMenuEvent::m_timestamp
extern "C" Q_DECL_EXPORT
uint ritual_get_14QDBusMenuEvent11m_timestamp(QDBusMenuEvent *self) {
  return self->m_timestamp;
}

//  writes the data member uint QDBusMenuEvent::m_timestamp
extern "C" Q_DECL_EXPORT
void ritual_set_14QDBusMenuEvent11m_timestamp(
    QDBusMenuEvent *self,
    uint value) {
  self->m_timestamp = value;
}

#endif  // 1 && defined(Q_OS_UNIX) && (QT_CONFIG(xcb) || !defined(Q_OS_MACOS)) && (QT_CONFIG(xcb) || !(defined(Q_OS_IOS) || defined(Q_OS_TVOS) || defined(Q_OS_VISIONOS)))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if 1 && defined(Q_OS_UNIX) && (QT_CONFIG(xcb) || !defined(Q_OS_MACOS)) && (QT_CONFIG(xcb) || !(defined(Q_OS_IOS) || defined(Q_OS_TVOS) || defined(Q_OS_VISIONOS)))

//  the QMetaType of QDBusMenuEvent, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDBusMenuEvent() {
  return new QMetaType(QMetaType::fromType<QDBusMenuEvent>());
}

//  the QMetaType of QList<QDBusMenuEvent>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QDBusMenuEvent() {
  return new QMetaType(QMetaType::fromType<QList<QDBusMenuEvent>>());
}

//  the QMetaSequence of QList<QDBusMenuEvent>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QDBusMenuEvent() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QDBusMenuEvent>>());
}

#endif  // 1 && defined(Q_OS_UNIX) && (QT_CONFIG(xcb) || !defined(Q_OS_MACOS)) && (QT_CONFIG(xcb) || !(defined(Q_OS_IOS) || defined(Q_OS_TVOS) || defined(Q_OS_VISIONOS)))
