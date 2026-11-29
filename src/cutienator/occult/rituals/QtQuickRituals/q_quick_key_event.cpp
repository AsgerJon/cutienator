//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickevents_p_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/qglobal.h>
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/6.12.0/QtQuick/private/qquickevents_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  const QMetaObject *QQuickKeyEvent::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK14QQuickKeyEvent10metaObjectEv(
    const QQuickKeyEvent *self) {
  return self->metaObject();
}

//  void *QQuickKeyEvent::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN14QQuickKeyEvent11qt_metacastEPKc(
    QQuickKeyEvent *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickKeyEvent::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN14QQuickKeyEvent11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickKeyEvent *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuickKeyEvent::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN14QQuickKeyEvent2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuickKeyEvent::tr(s, c, n));
}

//  void QQuickKeyEvent::qt_qmlMarker_uncreatable()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuickKeyEvent24qt_qmlMarker_uncreatableEv(
    QQuickKeyEvent *self) {
  self->qt_qmlMarker_uncreatable();
}

//  QQuickKeyEvent::QQuickKeyEvent()
extern "C" Q_DECL_EXPORT
QQuickKeyEvent *ritual_ZN14QQuickKeyEventC1Ev() {
  return new QQuickKeyEvent();
}

//  void QQuickKeyEvent::reset(QEvent::Type type, int key,
//      Qt::KeyboardModifiers modifiers, const QString &text, bool autorep,
//      ushort count)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuickKeyEvent5resetEN6QEvent4TypeEi6QFlagsIN2Qt16KeyboardModifierEERK7QStringbt(
    QQuickKeyEvent *self,
    QEvent::Type type,
    int key,
    int modifiers,
    const QString *text,
    bool autorep,
    ushort count) {
  self->reset(
      type,
      key,
      QFlags<Qt::KeyboardModifier>::fromInt(modifiers),
      *text,
      autorep,
      count);
}

//  void QQuickKeyEvent::reset(const QKeyEvent &ke)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuickKeyEvent5resetERK9QKeyEvent(
    QQuickKeyEvent *self,
    const QKeyEvent *ke) {
  self->reset(*ke);
}

//  int QQuickKeyEvent::key() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK14QQuickKeyEvent3keyEv(const QQuickKeyEvent *self) {
  return self->key();
}

//  QString QQuickKeyEvent::text() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK14QQuickKeyEvent4textEv(const QQuickKeyEvent *self) {
  return new QString(self->text());
}

//  int QQuickKeyEvent::modifiers() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK14QQuickKeyEvent9modifiersEv(const QQuickKeyEvent *self) {
  return self->modifiers();
}

//  bool QQuickKeyEvent::isAutoRepeat() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14QQuickKeyEvent12isAutoRepeatEv(const QQuickKeyEvent *self) {
  return self->isAutoRepeat();
}

//  int QQuickKeyEvent::count() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK14QQuickKeyEvent5countEv(const QQuickKeyEvent *self) {
  return self->count();
}

//  quint32 QQuickKeyEvent::nativeScanCode() const
extern "C" Q_DECL_EXPORT
quint32 ritual_ZNK14QQuickKeyEvent14nativeScanCodeEv(
    const QQuickKeyEvent *self) {
  return self->nativeScanCode();
}

//  bool QQuickKeyEvent::isAccepted()
extern "C" Q_DECL_EXPORT
bool ritual_ZN14QQuickKeyEvent10isAcceptedEv(QQuickKeyEvent *self) {
  return self->isAccepted();
}

//  void QQuickKeyEvent::setAccepted(bool accepted)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuickKeyEvent11setAcceptedEb(
    QQuickKeyEvent *self,
    bool accepted) {
  self->setAccepted(accepted);
}

#if QT_CONFIG(shortcut)
//  bool QQuickKeyEvent::matches(QKeySequence::StandardKey key) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14QQuickKeyEvent7matchesEN12QKeySequence11StandardKeyE(
    const QQuickKeyEvent *self,
    QKeySequence::StandardKey key) {
  return self->matches(key);
}
#endif  // QT_CONFIG(shortcut)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QString QQuickKeyEvent::m_text
extern "C" Q_DECL_EXPORT
QString *ritual_get_14QQuickKeyEvent6m_text(QQuickKeyEvent *self) {
  return new QString(self->m_text);
}

//  writes the data member QString QQuickKeyEvent::m_text
extern "C" Q_DECL_EXPORT
void ritual_set_14QQuickKeyEvent6m_text(
    QQuickKeyEvent *self,
    const QString *value) {
  self->m_text = *value;
}

//  reads the data member quint32 QQuickKeyEvent::m_nativeScanCode
extern "C" Q_DECL_EXPORT
quint32 ritual_get_14QQuickKeyEvent16m_nativeScanCode(QQuickKeyEvent *self) {
  return self->m_nativeScanCode;
}

//  writes the data member quint32 QQuickKeyEvent::m_nativeScanCode
extern "C" Q_DECL_EXPORT
void ritual_set_14QQuickKeyEvent16m_nativeScanCode(
    QQuickKeyEvent *self,
    quint32 value) {
  self->m_nativeScanCode = value;
}

//  reads the data member QEvent::Type QQuickKeyEvent::m_type
extern "C" Q_DECL_EXPORT
QEvent::Type ritual_get_14QQuickKeyEvent6m_type(QQuickKeyEvent *self) {
  return self->m_type;
}

//  writes the data member QEvent::Type QQuickKeyEvent::m_type
extern "C" Q_DECL_EXPORT
void ritual_set_14QQuickKeyEvent6m_type(
    QQuickKeyEvent *self,
    QEvent::Type value) {
  self->m_type = value;
}

//  reads the data member int QQuickKeyEvent::m_key
extern "C" Q_DECL_EXPORT
int ritual_get_14QQuickKeyEvent5m_key(QQuickKeyEvent *self) {
  return self->m_key;
}

//  writes the data member int QQuickKeyEvent::m_key
extern "C" Q_DECL_EXPORT
void ritual_set_14QQuickKeyEvent5m_key(QQuickKeyEvent *self, int value) {
  self->m_key = value;
}

//  reads the data member int QQuickKeyEvent::m_modifiers
extern "C" Q_DECL_EXPORT
int ritual_get_14QQuickKeyEvent11m_modifiers(QQuickKeyEvent *self) {
  return self->m_modifiers;
}

//  writes the data member int QQuickKeyEvent::m_modifiers
extern "C" Q_DECL_EXPORT
void ritual_set_14QQuickKeyEvent11m_modifiers(
    QQuickKeyEvent *self,
    int value) {
  self->m_modifiers = value;
}

//  reads the data member int QQuickKeyEvent::m_count
extern "C" Q_DECL_EXPORT
int ritual_get_14QQuickKeyEvent7m_count(QQuickKeyEvent *self) {
  return self->m_count;
}

//  writes the data member int QQuickKeyEvent::m_count
extern "C" Q_DECL_EXPORT
void ritual_set_14QQuickKeyEvent7m_count(QQuickKeyEvent *self, int value) {
  self->m_count = value;
}

//  reads the data member bool QQuickKeyEvent::m_accepted
extern "C" Q_DECL_EXPORT
bool ritual_get_14QQuickKeyEvent10m_accepted(QQuickKeyEvent *self) {
  return self->m_accepted;
}

//  writes the data member bool QQuickKeyEvent::m_accepted
extern "C" Q_DECL_EXPORT
void ritual_set_14QQuickKeyEvent10m_accepted(
    QQuickKeyEvent *self,
    bool value) {
  self->m_accepted = value;
}

//  reads the data member bool QQuickKeyEvent::m_autoRepeat
extern "C" Q_DECL_EXPORT
bool ritual_get_14QQuickKeyEvent12m_autoRepeat(QQuickKeyEvent *self) {
  return self->m_autoRepeat;
}

//  writes the data member bool QQuickKeyEvent::m_autoRepeat
extern "C" Q_DECL_EXPORT
void ritual_set_14QQuickKeyEvent12m_autoRepeat(
    QQuickKeyEvent *self,
    bool value) {
  self->m_autoRepeat = value;
}
