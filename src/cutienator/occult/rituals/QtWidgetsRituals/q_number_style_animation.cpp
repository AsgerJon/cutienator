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

//  Only a class built on QNumberStyleAnimation may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQNumberStyleAnimation : QNumberStyleAnimation {
  using QNumberStyleAnimation::isUpdateNeeded;
};

//  const QMetaObject *QNumberStyleAnimation::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK21QNumberStyleAnimation10metaObjectEv(
    const QNumberStyleAnimation *self) {
  return self->metaObject();
}

//  void *QNumberStyleAnimation::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN21QNumberStyleAnimation11qt_metacastEPKc(
    QNumberStyleAnimation *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QNumberStyleAnimation::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN21QNumberStyleAnimation11qt_metacallEN11QMetaObject4CallEiPPv(
    QNumberStyleAnimation *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QNumberStyleAnimation::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN21QNumberStyleAnimation2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QNumberStyleAnimation::tr(s, c, n));
}

//  QNumberStyleAnimation::QNumberStyleAnimation(QObject *target)
extern "C" Q_DECL_EXPORT
QNumberStyleAnimation *ritual_ZN21QNumberStyleAnimationC1EP7QObject(
    QObject *target) {
  return new QNumberStyleAnimation(target);
}

//  qreal QNumberStyleAnimation::startValue() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK21QNumberStyleAnimation10startValueEv(
    const QNumberStyleAnimation *self) {
  return self->startValue();
}

//  void QNumberStyleAnimation::setStartValue(qreal value)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QNumberStyleAnimation13setStartValueEd(
    QNumberStyleAnimation *self,
    qreal value) {
  self->setStartValue(value);
}

//  qreal QNumberStyleAnimation::endValue() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK21QNumberStyleAnimation8endValueEv(
    const QNumberStyleAnimation *self) {
  return self->endValue();
}

//  void QNumberStyleAnimation::setEndValue(qreal value)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QNumberStyleAnimation11setEndValueEd(
    QNumberStyleAnimation *self,
    qreal value) {
  self->setEndValue(value);
}

//  qreal QNumberStyleAnimation::currentValue() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK21QNumberStyleAnimation12currentValueEv(
    const QNumberStyleAnimation *self) {
  return self->currentValue();
}

//  bool QNumberStyleAnimation::isUpdateNeeded() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QNumberStyleAnimation14isUpdateNeededEv(
    const QNumberStyleAnimation *self) {
  return self->isUpdateNeeded();
}

//  bool QNumberStyleAnimation::isUpdateNeeded() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK21QNumberStyleAnimation14isUpdateNeededEv(
    const QNumberStyleAnimation *self) {
  return static_cast<const OwnQNumberStyleAnimation *>(self)->OwnQNumberStyleAnimation::isUpdateNeeded();
}

#endif  // QT_CONFIG(animation)
#endif  // QT_CONFIG(animation)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(animation)
#if QT_CONFIG(animation)

//  reads the data member qreal QNumberStyleAnimation::_start
extern "C" Q_DECL_EXPORT
qreal ritual_get_21QNumberStyleAnimation6_start(
    QNumberStyleAnimation *self) {
  return self->_start;
}

//  writes the data member qreal QNumberStyleAnimation::_start
extern "C" Q_DECL_EXPORT
void ritual_set_21QNumberStyleAnimation6_start(
    QNumberStyleAnimation *self,
    qreal value) {
  self->_start = value;
}

//  reads the data member qreal QNumberStyleAnimation::_end
extern "C" Q_DECL_EXPORT
qreal ritual_get_21QNumberStyleAnimation4_end(QNumberStyleAnimation *self) {
  return self->_end;
}

//  writes the data member qreal QNumberStyleAnimation::_end
extern "C" Q_DECL_EXPORT
void ritual_set_21QNumberStyleAnimation4_end(
    QNumberStyleAnimation *self,
    qreal value) {
  self->_end = value;
}

//  reads the data member qreal QNumberStyleAnimation::_prev
extern "C" Q_DECL_EXPORT
qreal ritual_get_21QNumberStyleAnimation5_prev(QNumberStyleAnimation *self) {
  return self->_prev;
}

//  writes the data member qreal QNumberStyleAnimation::_prev
extern "C" Q_DECL_EXPORT
void ritual_set_21QNumberStyleAnimation5_prev(
    QNumberStyleAnimation *self,
    qreal value) {
  self->_prev = value;
}

#endif  // QT_CONFIG(animation)
#endif  // QT_CONFIG(animation)
