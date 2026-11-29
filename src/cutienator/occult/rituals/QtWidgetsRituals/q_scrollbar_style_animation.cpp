//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qstyleanimation_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/qglobal.h>
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/6.12.0/QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(animation)
#if QT_CONFIG(animation)
#include <QtWidgets/6.12.0/QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/6.12.0/QtWidgets/private/qstyleanimation_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  const QMetaObject *QScrollbarStyleAnimation::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK24QScrollbarStyleAnimation10metaObjectEv(
    const QScrollbarStyleAnimation *self) {
  return self->metaObject();
}

//  void *QScrollbarStyleAnimation::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN24QScrollbarStyleAnimation11qt_metacastEPKc(
    QScrollbarStyleAnimation *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QScrollbarStyleAnimation::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN24QScrollbarStyleAnimation11qt_metacallEN11QMetaObject4CallEiPPv(
    QScrollbarStyleAnimation *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QScrollbarStyleAnimation::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN24QScrollbarStyleAnimation2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QScrollbarStyleAnimation::tr(s, c, n));
}

//  QScrollbarStyleAnimation::QScrollbarStyleAnimation(Mode mode, QObject
//      *target)
extern "C" Q_DECL_EXPORT
QScrollbarStyleAnimation *ritual_ZN24QScrollbarStyleAnimationC1ENS_4ModeEP7QObject(
    QScrollbarStyleAnimation::Mode mode,
    QObject *target) {
  return new QScrollbarStyleAnimation(mode, target);
}

//  Mode QScrollbarStyleAnimation::mode() const
extern "C" Q_DECL_EXPORT
QScrollbarStyleAnimation::Mode ritual_ZNK24QScrollbarStyleAnimation4modeEv(
    const QScrollbarStyleAnimation *self) {
  return self->mode();
}

//  bool QScrollbarStyleAnimation::wasActive() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK24QScrollbarStyleAnimation9wasActiveEv(
    const QScrollbarStyleAnimation *self) {
  return self->wasActive();
}

//  void QScrollbarStyleAnimation::setActive(bool active)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QScrollbarStyleAnimation9setActiveEb(
    QScrollbarStyleAnimation *self,
    bool active) {
  self->setActive(active);
}

//  void QScrollbarStyleAnimation::updateCurrentTime(int time)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QScrollbarStyleAnimation17updateCurrentTimeEi(
    QScrollbarStyleAnimation *self,
    int time) {
  self->updateCurrentTime(time);
}

//  void QScrollbarStyleAnimation::updateCurrentTime(int time)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN24QScrollbarStyleAnimation17updateCurrentTimeEi(
    QScrollbarStyleAnimation *self,
    int time) {
  self->QScrollbarStyleAnimation::updateCurrentTime(time);
}

#endif  // QT_CONFIG(animation)
#endif  // QT_CONFIG(animation)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(animation)
#if QT_CONFIG(animation)

//  reads the data member Mode QScrollbarStyleAnimation::_mode
extern "C" Q_DECL_EXPORT
QScrollbarStyleAnimation::Mode ritual_get_24QScrollbarStyleAnimation5_mode(
    QScrollbarStyleAnimation *self) {
  return self->_mode;
}

//  writes the data member Mode QScrollbarStyleAnimation::_mode
extern "C" Q_DECL_EXPORT
void ritual_set_24QScrollbarStyleAnimation5_mode(
    QScrollbarStyleAnimation *self,
    QScrollbarStyleAnimation::Mode value) {
  self->_mode = value;
}

//  reads the data member bool QScrollbarStyleAnimation::_active
extern "C" Q_DECL_EXPORT
bool ritual_get_24QScrollbarStyleAnimation7_active(
    QScrollbarStyleAnimation *self) {
  return self->_active;
}

//  writes the data member bool QScrollbarStyleAnimation::_active
extern "C" Q_DECL_EXPORT
void ritual_set_24QScrollbarStyleAnimation7_active(
    QScrollbarStyleAnimation *self,
    bool value) {
  self->_active = value;
}

#endif  // QT_CONFIG(animation)
#endif  // QT_CONFIG(animation)
